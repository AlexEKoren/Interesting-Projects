"""Trace a subject in a photo into simple tonal shapes, then paint them in the storybook watercolor style.

usage:
  python3 tools/trace_wc.py PHOTO OUT.png --poly "x,y x,y ..." --scale S [--k 4] [--eyes "x,y,r x,y,r"]
                            [--backdrop #hex] [--width 900] [--seed 7] [--warm 0.0]

--poly is a rough outline of the subject and --eyes are eye centres/radii, both in coordinates of a copy
of the photo scaled by S (e.g. a 1000px-wide gridded preview). The outline seeds GrabCut; the subject is then
split into k tone levels (k-means in Lab, mode-filtered into blobs). Each level becomes nested washes, darkest
on top, so the painting keeps the real proportions and markings but is made of a few flat, soft shapes.
"""
import argparse
import os

import cv2
import numpy as np
from scipy.ndimage import gaussian_filter1d, binary_fill_holes

import watercolor


def parse_pts(s, scale):
    return np.array([[float(v) / scale for v in p.split(",")] for p in s.split()], np.float32)


def grabcut(img, poly):
    h, w = img.shape[:2]
    inside = np.zeros((h, w), np.uint8)
    cv2.fillPoly(inside, [poly.astype(np.int32)], 1)
    size = np.sqrt(inside.sum())
    k = max(3, int(size * 0.05))
    sure_fg = cv2.erode(inside, np.ones((k, k), np.uint8))
    maybe = cv2.dilate(inside, np.ones((k, k), np.uint8))
    mask = np.full((h, w), cv2.GC_BGD, np.uint8)
    mask[maybe > 0] = cv2.GC_PR_BGD
    mask[inside > 0] = cv2.GC_PR_FGD
    mask[sure_fg > 0] = cv2.GC_FGD
    bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(cv2.cvtColor(img, cv2.COLOR_RGB2BGR), mask, None, bg, fg, 6, cv2.GC_INIT_WITH_MASK)
    m = ((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD)).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), size * 0.012) > 0.5
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8))
    if n > 1:
        m = lab == (1 + np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    return binary_fill_holes(m)


def tone_levels(img, mask, k, size, seed=3):
    lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB).astype(np.float32)
    samp = lab[mask]
    rng = np.random.default_rng(seed)
    if len(samp) > 80000:
        samp = samp[rng.choice(len(samp), 80000, replace=False)]
    cv2.setRNGSeed(seed)
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 40, 0.3)
    _, _, centers = cv2.kmeans(samp, k, None, crit, 4, cv2.KMEANS_PP_CENTERS)
    order = np.argsort(-centers[:, 0])          # lightest first
    centers = centers[order]
    d = ((lab[..., None, :] - centers[None, None]) ** 2).sum(-1)
    labels = d.argmin(-1)
    # mode filter into soft blobs
    r = max(3, int(size * 0.022)) | 1
    votes = np.stack([cv2.GaussianBlur((labels == i).astype(np.float32), (0, 0), r / 2.5) for i in range(k)])
    labels = votes.argmax(0)
    labels[~mask] = -1
    rgb = cv2.cvtColor(centers[None].astype(np.uint8), cv2.COLOR_LAB2RGB)[0].astype(np.float32) / 255
    return labels, rgb


def contour_paths(m, sx, sy, size, smooth=0.010, eps=0.004, min_area=0.0004):
    m8 = (m > 0).astype(np.uint8)
    cs, hier = cv2.findContours(m8, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    parts = []
    for c in cs:
        if cv2.contourArea(c) < min_area * size * size:
            continue
        p = c[:, 0, :].astype(np.float32)
        sig = max(1.0, size * smooth)
        p = np.stack([gaussian_filter1d(p[:, 0], sig, mode="wrap"), gaussian_filter1d(p[:, 1], sig, mode="wrap")], 1)
        p = cv2.approxPolyDP(p.reshape(-1, 1, 2), size * eps, True)[:, 0, :]
        if len(p) < 3:
            continue
        p = p * [sx, sy]
        mids = (p + np.roll(p, -1, 0)) / 2
        d = f"M{mids[-1][0]:.1f},{mids[-1][1]:.1f}"
        for v, mm in zip(p, mids):
            d += f" Q{v[0]:.1f},{v[1]:.1f} {mm[0]:.1f},{mm[1]:.1f}"
        parts.append(d + " Z")
    return " ".join(parts)


def hexc(c):
    c = np.clip(c, 0, 1)
    return "#%02x%02x%02x" % tuple(int(round(v * 255)) for v in c)


def stylize(c, warm=0.0, lift=0.0):
    """Nudge a photo colour toward a storybook palette: a touch more saturated, optionally warmer/lighter."""
    hsv = cv2.cvtColor(np.array([[c]], np.float32), cv2.COLOR_RGB2HSV)[0, 0]
    hsv[1] = min(1, hsv[1] * 1.15)
    rgb = cv2.cvtColor(np.array([[hsv]], np.float32), cv2.COLOR_HSV2RGB)[0, 0]
    rgb = rgb + (1 - rgb) * lift
    rgb = rgb * np.array([1 + warm * 0.05, 1, 1 - warm * 0.05])
    return np.clip(rgb, 0, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("photo")
    ap.add_argument("out")
    ap.add_argument("--poly", required=True)
    ap.add_argument("--scale", type=float, required=True)
    ap.add_argument("--k", type=int, default=4)
    ap.add_argument("--eyes", default="")
    ap.add_argument("--backdrop", default="#f6cfd2")
    ap.add_argument("--width", type=int, default=900)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--warm", type=float, default=0.0)
    ap.add_argument("--lift", type=float, default=0.12)
    ap.add_argument("--outline", default="#b0a69f")
    ap.add_argument("--extra", default="", help="raw SVG layers appended on top (in output viewBox coords)")
    a = ap.parse_args()

    img = cv2.cvtColor(cv2.imread(a.photo), cv2.COLOR_BGR2RGB)
    poly = parse_pts(a.poly, a.scale)
    x0, y0 = poly.min(0)
    x1, y1 = poly.max(0)
    pad = 0.08 * max(x1 - x0, y1 - y0)
    x0, y0 = int(max(0, x0 - pad)), int(max(0, y0 - pad))
    x1, y1 = int(min(img.shape[1], x1 + pad)), int(min(img.shape[0], y1 + pad))
    crop = img[y0:y1, x0:x1]
    poly = poly - [x0, y0]
    # work at ~900px
    f = 900 / max(crop.shape[:2])
    crop = cv2.resize(crop, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)
    poly = poly * f
    h, w = crop.shape[:2]
    size = np.sqrt(h * w)

    mask = grabcut(crop, poly)
    labels, cols = tone_levels(crop, mask, a.k, size)

    # output viewBox: 600 wide, with margin for the backdrop
    W = 600
    s = W * 0.8 / w
    H = int(h * s / 0.8)
    ox, oy = W * 0.1, H * 0.06
    sx = sy = s

    def P(d):
        # shift path coordinates by the margin
        import re
        out, xturn = [], True
        for tok in re.findall(r"[A-Za-z]|-?\d*\.?\d+", d):
            if tok.isalpha():
                out.append(tok); xturn = True; continue
            v = float(tok)
            out.append(f"{v + (ox if xturn else oy):.1f}"); xturn = not xturn
        return " ".join(out)

    sil = P(contour_paths(mask, sx, sy, size, smooth=0.008))
    L = []
    eyes = parse_pts(a.eyes, a.scale) if a.eyes else np.zeros((0, 2))
    eye_r = [float(p.split(",")[2]) / a.scale for p in a.eyes.split()] if a.eyes else []
    cl = ""
    for (ex, ey), r in zip(eyes[:, :2], eye_r):
        cx = (ex - x0) * f * sx + ox
        cy = (ey - y0) * f * sy + oy
        rr = r * f * sx
        cl += f'<circle cx="{cx + rr * 0.3:.1f}" cy="{cy - rr * 0.32:.1f}" r="{rr * 0.3:.1f}"/>'
    L.append(f'<g reserve="sil"><path d="{sil}"/></g>')
    if cl:
        L.append(f'<g reserve="eyes">{cl}</g>')
    bx0, by0 = ox, oy
    bw, bh = w * sx, h * sy
    L.append(f'<g wc="{a.backdrop}" d="0.36" edge="1" wob="1" gran="0.3" soft="0.55" keepout="sil">'
             f'<ellipse cx="{bx0 + bw / 2:.0f}" cy="{by0 + bh * 0.48:.0f}" rx="{bw * 0.56:.0f}" ry="{bh * 0.52:.0f}"/></g>')
    L.append(f'<g wc="#9aa3b8" d="0.4" edge="1" wob="1" gran="0.3" soft="0.4">'
             f'<ellipse cx="{bx0 + bw / 2:.0f}" cy="{by0 + bh * 0.985:.0f}" rx="{bw * 0.42:.0f}" ry="{bh * 0.025:.0f}"/></g>')

    # nested tone washes: level t covers every pixel at least as dark as cluster t
    styl = [stylize(c, a.warm, a.lift) for c in cols]
    prev = np.ones(3, np.float32)
    for t in range(a.k):
        region = (labels >= t) & mask
        if t == 0:
            region = mask
        target = styl[t]
        ratio = np.clip(target / np.maximum(prev, 1e-3), 0, 1)
        dens = 0.85
        col = 1 - (1 - ratio) / dens
        col = np.clip(col, 0, 1)
        d = P(contour_paths(region, sx, sy, size))
        dry = 'dry="0"' if t == a.k - 1 else ""
        if d:
            L.append(f'<g wc="{hexc(col)}" d="{dens}" edge="{1.1 if t else 1.3}" wob="0.35" gran="{0.08 + 0.04 * t}" '
                     f'soft="{0.02 if t < a.k - 1 else 0.0}" keepout="eyes" {dry}>'
                     f'<path d="{d}" fill-rule="evenodd"/></g>')
        prev = target
    L.append(f'<g ink="{a.outline}" d="0.5" wob="0.35" fill="none" stroke="#000" stroke-width="2.4" '
             f'stroke-linecap="round" stroke-linejoin="round"><path d="{sil}"/></g>')
    L.append(a.extra)
    svgtxt = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'
              + "\n".join(L) + "\n</svg>\n")
    svg_path = os.path.splitext(a.out)[0] + ".svg"
    with open(svg_path, "w") as fh:
        fh.write(svgtxt)
    watercolor.render(svg_path, a.out, a.width, seed=a.seed)
    print("ok", a.out, W, H)


if __name__ == "__main__":
    main()
