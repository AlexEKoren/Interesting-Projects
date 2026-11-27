"""Turn a photo into a loose watercolor painting focused on one subject.

usage:
  python3 tools/photo_wc.py IN.jpg OUT.png --crop x0 y0 x1 y1 --poly "x,y x,y ..." [--width 1500]

--crop is in original photo pixels; --poly traces the subject in crop pixels.
The subject is painted with crisp, layered washes; everything else becomes
soft wet-in-wet washes that dissolve into bare paper with ragged edges.
Output is RGB on white, to be placed on the page with mix-blend-mode: multiply.
"""
import argparse

import cv2
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates

from watercolor import smooth_noise


def lab_kmeans(img, k, mask, seed=1):
    lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB).reshape(-1, 3).astype(np.float32)
    samp = lab[mask.reshape(-1) > 0.5]
    rng = np.random.default_rng(seed)
    if len(samp) > 60000:
        samp = samp[rng.choice(len(samp), 60000, replace=False)]
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5)
    cv2.setRNGSeed(seed)
    _, _, centers = cv2.kmeans(samp, k, None, crit, 3, cv2.KMEANS_PP_CENTERS)
    d = ((lab[:, None, :] - centers[None, :, :]) ** 2).sum(-1)
    return d.argmin(1).reshape(img.shape[:2]).astype(np.int32)


def mode_filter(labels, k):
    n = labels.max() + 1
    votes = np.stack([cv2.blur((labels == i).astype(np.float32), (k, k)) for i in range(n)])
    return votes.argmax(0).astype(np.int32)


def region_flatten(img, labels):
    regions = np.zeros(labels.shape, np.int32)
    nid = 0
    for lab in np.unique(labels):
        n, cc = cv2.connectedComponents((labels == lab).astype(np.uint8), connectivity=4)
        sel = cc > 0
        regions[sel] = cc[sel] + nid
        nid += n
    r = regions.reshape(-1)
    cnt = np.maximum(np.bincount(r, minlength=nid + 1), 1)
    out = np.zeros(img.shape, np.float32)
    for c in range(3):
        out[..., c] = (np.bincount(r, weights=img[..., c].reshape(-1).astype(np.float64), minlength=nid + 1) / cnt)[regions]
    return out, regions


def saturate(dens, k):
    g = dens.mean(-1, keepdims=True)
    return np.clip(g + (dens - g) * k, 0, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--crop", type=int, nargs=4, required=True)
    ap.add_argument("--poly", type=str, required=True)
    ap.add_argument("--width", type=int, default=1500)
    ap.add_argument("--seed", type=int, default=5)
    ap.add_argument("--face", type=float, nargs=4, default=None, help="cx cy rx ry in original pixels")
    a = ap.parse_args()

    src = cv2.cvtColor(cv2.imread(a.src), cv2.COLOR_BGR2RGB)
    x0, y0, x1, y1 = a.crop
    img = src[y0:y1, x0:x1]
    sc = a.width / img.shape[1]
    W, H = a.width, int(round(img.shape[0] * sc))
    img = cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC)
    s = W / 1000.0
    rng = np.random.default_rng(a.seed)
    N = lambda sig: smooth_noise((H, W), sig * s, rng)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

    # ---------------- subject mask
    pts = (np.array([[float(v) for v in p.split(",")] for p in a.poly.split()]) - [x0, y0]) * sc
    fg = np.zeros((H, W), np.float32)
    cv2.fillPoly(fg, [pts.astype(np.int32)], 1.0)
    subj = np.clip(gaussian_filter(fg, 4 * s) * 1.15, 0, 1)
    bx0, by0 = pts.min(0)
    bx1, by1 = pts.max(0)
    cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2

    # ---------------- background: big soft wet-in-wet washes
    small = cv2.resize(img, (W // 5, H // 5), interpolation=cv2.INTER_AREA)
    hole = cv2.resize(fg, (W // 5, H // 5)) > 0.05
    hole = cv2.dilate(hole.astype(np.uint8), np.ones((7, 7), np.uint8))
    small = cv2.inpaint(small, hole, 9, cv2.INPAINT_TELEA)
    small = cv2.pyrMeanShiftFiltering(small, 5, 30)
    bg = cv2.resize(small, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
    amp = 16 * s
    bdx, bdy = N(70) * amp + N(14) * amp * 0.4, N(70) * amp + N(14) * amp * 0.4
    bg = np.stack([map_coordinates(bg[..., c], [yy + bdy, xx + bdx], order=1, mode="nearest") for c in range(3)], -1)
    dens_bg = 1 - bg
    # neutral greys (asphalt, concrete) go pale; colours (barriers, shirts) stay lively
    chroma = dens_bg.max(-1) - dens_bg.min(-1)
    dens_bg = saturate(dens_bg, 1.9)
    dens_bg *= (0.2 + 2.1 * np.clip(chroma, 0, 0.4))[..., None]
    # soft blooms and a few hard-edged backruns
    wet = gaussian_filter(dens_bg, (9 * s, 9 * s, 0))
    hardness = np.clip(N(55) * 2.2, 0, 1)[..., None]
    dens_bg = wet * (1 - hardness) + dens_bg * hardness
    dens_bg *= (1 + 0.35 * N(90) + 0.12 * N(18))[..., None]
    bloom = np.clip(N(40) * 3 - 1.6, 0, 1)
    ring = np.clip(gaussian_filter(bloom, 2 * s) - gaussian_filter(bloom, 7 * s), 0, 1)
    dens_bg *= (1 - 0.45 * bloom + 2.5 * ring)[..., None]

    # ---------------- subject: crisp layered washes
    det = cv2.bilateralFilter(img, int(7 * s) | 1, 35, 7 * s)
    labels = lab_kmeans(det, 12, fg, a.seed)
    labels = mode_filter(labels, int(7 * s) | 1)
    amp = 3.5 * s
    sdx, sdy = N(40) * amp + N(8) * amp * 0.4, N(40) * amp + N(8) * amp * 0.4
    labels = map_coordinates(labels, [yy + sdy, xx + sdx], order=0, mode="nearest").astype(np.int32)
    detw = np.stack([map_coordinates(det[..., c].astype(np.float32) / 255, [yy + sdy, xx + sdx], order=1, mode="nearest")
                     for c in range(3)], -1)
    flat, regions = region_flatten(detw, labels)
    # keep a little modelling inside each wash so skin/fabric isn't paper-flat
    flat = flat * 0.7 + gaussian_filter(detw, (2.5 * s, 2.5 * s, 0)) * 0.3
    dens_s = saturate(1 - flat, 1.25)
    # thin the paint: lift shadows on skin, keep the black top and red shorts strong
    dens_s = dens_s ** 1.18
    dens_s *= 0.9
    # skin: lift and warm it so it glows rather than going muddy
    hsv = cv2.cvtColor((np.clip(flat, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
    skin = ((hsv[..., 0] < 25) | (hsv[..., 0] > 170)) & (hsv[..., 1] > 35) & (hsv[..., 1] < 170) & (hsv[..., 2] > 70)
    skin = gaussian_filter(skin.astype(np.float32), 2 * s)[..., None]
    dens_s = dens_s * (1 - skin) + (dens_s * np.array([0.62, 0.74, 0.82])) * skin
    # blacks become a deep Payne's grey (blue-ish, a little transparent), like a painter would mix
    darkness = np.clip((dens_s.mean(-1) - 0.55) * 3, 0, 1)[..., None]
    dens_s = dens_s * (1 - darkness) + dens_s * np.array([0.9, 0.84, 0.72]) * darkness
    edges = np.zeros((H, W), np.uint8)
    edges[:-1, :] |= (regions[:-1, :] != regions[1:, :])
    edges[:, :-1] |= (regions[:, :-1] != regions[:, 1:])
    dist = cv2.distanceTransform((1 - edges).astype(np.uint8), cv2.DIST_L2, 5)
    # only pool pigment where neighbouring washes really differ (no grubby lines on skin)
    Lf = cv2.cvtColor((np.clip(flat, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2LAB)[..., 0].astype(np.float32) / 255
    contrast = np.clip(gaussian_filter(cv2.morphologyEx(Lf, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)), 2 * s) * 14, 0, 1)
    rim = np.exp(-dist / (3.0 * s)) * contrast * (0.5 + 0.5 * np.clip(N(20) + 0.5, 0, 1))
    dens_s *= (1 + 0.35 * rim)[..., None]
    dens_s *= (1 + 0.16 * N(60) + 0.08 * N(12))[..., None]
    fm = np.zeros((H, W), np.float32)
    if a.face:
        fcx, fcy, frx, fry = a.face
        fcx, fcy, frx, fry = (fcx - x0) * sc, (fcy - y0) * sc, frx * sc, fry * sc
        fm = np.clip((1 - np.sqrt(((xx - fcx) / frx) ** 2 + ((yy - fcy) / fry) ** 2)) * 5, 0, 1)
        fm = gaussian_filter(fm, 4 * s)
        sm = img.copy()
        for _ in range(4):
            sm = cv2.bilateralFilter(sm, int(9 * s) | 1, 28, 6 * s)
        dface = saturate(1 - sm.astype(np.float32) / 255, 1.2)
        dface = dface ** 1.35 * 0.78
        dface *= (1 + 0.08 * N(30))[..., None]
        dens_s = dens_s * (1 - fm[..., None]) + dface * fm[..., None]

    # ---------------- combine, with a "lost-and-found" halo of paper around her
    halo = np.clip(gaussian_filter(fg, 14 * s) * 2.0, 0, 1) * (1 - subj)
    halo *= np.clip(N(25) + 0.7, 0, 1)
    dens = subj[..., None] * dens_s + (1 - subj[..., None]) * dens_bg * (1 - 0.75 * halo[..., None])

    # ---------------- ragged vignette into bare paper
    vr = np.sqrt(((xx - cx) / (W * 0.56)) ** 2 + ((yy - cy) / (H * 0.54)) ** 2)
    vr += 0.2 * N(40) + 0.06 * N(7)
    hard = np.clip((1.0 - vr) * 10, 0, 1)
    soft = np.clip((1.08 - vr) * 2.0, 0, 1)
    mixe = np.clip(N(60) + 0.5, 0, 1)
    # guarantee the wash dissolves before the image border (ragged, never a straight cut)
    border = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy)) / (0.09 * W)
    border = np.clip(border + 0.35 * N(30) - 0.15, 0, 1)
    hard *= border
    soft *= border
    vig = np.maximum(hard * mixe + soft * (1 - mixe), subj)
    vrim = np.clip(hard - gaussian_filter(hard, 5 * s), 0, 1) * mixe * (1 - subj)
    dens *= vig[..., None]
    dens *= (1 + 0.8 * vrim)[..., None]

    # paper tooth / granulation
    paper = N(1.8) * 0.5 + N(6) * 0.5
    dens *= (1 + 0.16 * paper)[..., None]
    out = 1 - np.clip(dens, 0, 1)

    # ---------------- a light, broken pencil line on her only
    g = cv2.cvtColor(det, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    dog = gaussian_filter(g, 1.2 * s) - 0.985 * gaussian_filter(g, 2.2 * s)
    line = np.clip(-dog * 14 - 0.09, 0, 1)
    line = map_coordinates(line, [yy + 2.5 * s, xx - 2 * s], order=1)
    line *= np.clip(N(10) * 2.5 + 0.9, 0, 1) * gaussian_filter(fg, 6 * s) * 0.35 * (1 - 0.7 * fm)
    out *= 1 - line[..., None] * (1 - np.array([0.25, 0.18, 0.15]))

    # ---------------- splatters in her palette
    for col, n in (([0.78, 0.2, 0.18], 16), ([0.86, 0.5, 0.25], 10), ([0.45, 0.58, 0.72], 8)):
        for _ in range(n):
            px, py = rng.normal(cx, W * 0.3), rng.normal(cy, H * 0.32)
            r = abs(rng.normal(0, 3.5 * s)) + 1.2 * s
            al = np.clip((r - np.hypot(xx - px, yy - py)) / (1.2 * s), 0, 1) * 0.5
            out *= 1 - al[..., None] * (1 - np.array(col))

    cv2.imwrite(a.out, cv2.cvtColor((np.clip(out, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
    print("wrote", a.out, out.shape)


if __name__ == "__main__":
    main()
