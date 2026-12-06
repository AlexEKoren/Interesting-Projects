"""Sundae and Cali traced from a photo, then painted in the storybook watercolor style.

The trace is automatic where a photo is reliable and by hand where it is not:
  * silhouette  - GrabCut seeded by the rough hand outlines in traced_dogs.py
  * markings    - the photo's own light/dark map, blurred hard and cut into 2-3 flat tone shapes
  * features    - eyes, nose, mouth, collar placed at their traced positions, drawn storybook-style
Run from niki-book/:  python3 art/photo_dogs.py PHOTO [names...]
"""
import os
import sys
import zlib

import cv2
import numpy as np
from scipy.ndimage import binary_fill_holes, gaussian_filter1d

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import traced_dogs as td  # noqa: E402
from storybook import *  # noqa: F401,F403,E402

HERE = os.path.dirname(os.path.abspath(__file__))
SC = 0.4723665564478035  # grid units -> photo px is  / SC
PHOTO = None


def load():
    global PHOTO
    if PHOTO is None:
        PHOTO = cv2.imread(sys.argv[1])
    return PHOTO


def gpoly(pts):
    return (np.array(pts, np.float32) / SC).astype(np.int32)


def grabcut(img, seeds, avoid, clip=None):
    H, W = img.shape[:2]
    inside = np.zeros((H, W), np.uint8)
    for p in seeds:
        cv2.fillPoly(inside, [gpoly(p)], 1)
    mask = np.full((H, W), cv2.GC_BGD, np.uint8)
    mask[cv2.dilate(inside, np.ones((61, 61), np.uint8)) > 0] = cv2.GC_PR_BGD
    mask[inside > 0] = cv2.GC_PR_FGD
    mask[cv2.erode(inside, np.ones((51, 51), np.uint8)) > 0] = cv2.GC_FGD
    for p in avoid:
        o = np.zeros((H, W), np.uint8)
        cv2.fillPoly(o, [gpoly(p)], 1)
        mask[cv2.erode(o, np.ones((31, 31), np.uint8)) > 0] = cv2.GC_BGD
    bg, fg = np.zeros((1, 65)), np.zeros((1, 65))
    cv2.grabCut(img, mask, None, bg, fg, 8, cv2.GC_INIT_WITH_MASK)
    m = ((mask == 1) | (mask == 3)).astype(np.float32)
    if clip is not None:
        c = np.zeros((H, W), np.uint8)
        cv2.fillPoly(c, [gpoly(clip)], 1)
        m *= c
    m = (cv2.GaussianBlur(m, (0, 0), 6) > 0.5).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    m = lab == 1 + np.argmax(st[1:, 4])
    return binary_fill_holes(m)


class Frame:
    """Maps photo px to a 600-wide viewBox around a mask."""

    def __init__(self, mask, W=600, margin=70, top=60):
        ys, xs = np.nonzero(mask)
        self.x0, self.y0, x1, y1 = xs.min(), ys.min(), xs.max(), ys.max()
        self.s = (W - 2 * margin) / (x1 - self.x0)
        self.margin, self.top = margin, top
        self.H = int(2 * top + (y1 - self.y0) * self.s)
        self.size = np.sqrt(mask.sum())

    def g(self, gx, gy):  # grid coordinate -> viewBox
        return self.p(gx / SC, gy / SC)

    def p(self, x, y):
        return self.margin + (x - self.x0) * self.s, self.top + (y - self.y0) * self.s


def contours(F, m, smooth=0.012, eps=0.003, min_area=0.002):
    m8 = m.astype(np.uint8)
    cs, _ = cv2.findContours(m8, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    out = []
    for c in cs:
        if abs(cv2.contourArea(c)) < min_area * F.size ** 2:
            continue
        p = c[:, 0, :].astype(np.float32)
        sig = max(1.0, F.size * smooth)
        p = np.stack([gaussian_filter1d(p[:, 0], sig, mode="wrap"), gaussian_filter1d(p[:, 1], sig, mode="wrap")], 1)
        p = cv2.approxPolyDP(p.reshape(-1, 1, 2), F.size * eps, True)[:, 0, :]
        if len(p) < 3:
            continue
        p = np.array([F.p(x, y) for x, y in p])
        mids = (p + np.roll(p, -1, 0)) / 2
        d = f"M{mids[-1][0]:.1f},{mids[-1][1]:.1f}"
        for v, mm in zip(p, mids):
            d += f" Q{v[0]:.1f},{v[1]:.1f} {mm[0]:.1f},{mm[1]:.1f}"
        out.append(d + " Z")
    return " ".join(out)


def tone(img, mask, F, blur=0.03):
    """Photo lightness inside the dog, blurred into broad masses (0 dark .. 1 light)."""
    L = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) / 255
    L = cv2.bilateralFilter(L, 0, 0.12, F.size * 0.012)
    m = mask.astype(np.float32)
    sig = F.size * blur
    Lb = cv2.GaussianBlur(L * m, (0, 0), sig) / np.maximum(cv2.GaussianBlur(m, (0, 0), sig), 1e-3)
    return Lb


def density(F, dens, mask=None):
    """A smooth pigment-density map from the photo as an embedded image (alpha = density): soft modelling, no blobs."""
    import base64
    a = np.clip(dens, 0, 1)
    if mask is not None:
        a = a * mask
    h, w = a.shape
    f = 0.5
    a = cv2.resize(a, (int(w * f), int(h * f)), interpolation=cv2.INTER_AREA)
    rgba = np.zeros(a.shape + (4,), np.uint8)
    rgba[..., 3] = (a * 255).astype(np.uint8)
    ok, buf = cv2.imencode(".png", rgba)
    x, y = F.p(0, 0)
    return (f'<image x="{x:.1f}" y="{y:.1f}" width="{w * F.s:.1f}" height="{h * F.s:.1f}" preserveAspectRatio="none" '
            f'href="data:image/png;base64,{base64.b64encode(buf.tobytes()).decode()}"/>')


def ramp(v, a, b):
    """0 at a, 1 at b, smooth in between (a > b allowed for 'darker than')."""
    t = np.clip((v - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def P(d, extra=""):
    return path(d, extra) if extra else path(d)


def sundae_photo():
    img = load()
    mask = grabcut(img, [td.SUN_HEAD, td.SUN_BODY], [td.CALI_HEAD, td.CALI_BODY, td.CALI_LEAR])
    # notches between the paws so the legs read as legs
    for notch in ([(300, 628), (312, 628), (316, 720), (294, 720)], [(392, 640), (402, 636), (414, 720), (388, 720)]):
        n8 = np.zeros(mask.shape, np.uint8)
        cv2.fillPoly(n8, [gpoly(notch)], 1)
        mask &= ~cv2.GaussianBlur(n8.astype(np.float32), (0, 0), 6).__gt__(0.5)
    F = Frame(mask)
    L = tone(img, mask, F, blur=0.012)
    Lm = tone(img, mask, F, blur=0.025)
    sil = contours(F, mask, smooth=0.006)
    dark = ((L < 0.42) & mask).astype(np.uint8)
    # dark that is shadow, not fur: under the chin, between the front legs, the far hind paw -> grey instead
    n, lab, st, cen = cv2.connectedComponentsWithStats(dark)
    shade = np.zeros_like(dark, bool)
    for i in range(1, n):
        gx, gy = cen[i] * SC
        if (gy > 400 and gx < 300) or (gy > 560 and gx > 420):
            dark[lab == i] = 0
            shade |= (lab == i) & (gy > 500)
    yy, xx = np.mgrid[0:dark.shape[0], 0:dark.shape[1]] * SC
    low = (dark > 0) & ((yy > 545) | (xx > 414))   # floor shadow and Cali's fur along the right edge
    shade |= low & (yy > 545)
    dark = (dark > 0) & ~low
    k = int(F.size * 0.05) | 1
    dark = cv2.morphologyEx(dark.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))) > 0
    dark &= mask
    mid = ((Lm < 0.56) & mask) | shade
    eyes_g = [(176, 330, 10), (266, 336, 10)]
    b = [f'<g reserve="dog"><path d="{sil}"/></g>']
    cx, cy = F.g(290, 450)
    b.append(wash(MINT, [ellipse(cx, cy, 250, F.H * 0.42)], d=0.36, soft=0.55, extra='keepout="dog"'))
    b.append(wash(PEACH, [ellipse(*F.g(450, 280), 44, 38)],
                  d=0.25, soft=0.6, extra='keepout="dog"'))
    gx, gy = F.p(*np.array(np.nonzero(mask)[::-1]).mean(1))
    b.append(wash("#9aa3b8", [ellipse(gx, F.H - F.top + 4, 190, 13)], d=0.4, soft=0.4))
    b.append(wash("#f4efe9", [P(sil)], d=0.35, edge=1.4, wob=0.35, gran=0.05))
    soft_mask = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), F.size * 0.004)
    shade_d = np.maximum(ramp(Lm, 0.72, 0.45), cv2.GaussianBlur(shade.astype(np.float32), (0, 0), F.size * 0.01))
    b.append(wash("#aeb6c8", [density(F, shade_d, soft_mask)], d=0.4, wob=0.2, gran=0.08, edge=0.4, extra='dry="0"'))
    b.append(wash("#3d2219", [P(contours(F, dark, smooth=0.008, min_area=0.0015), 'fill-rule="evenodd"')],
                  d=0.88, edge=1.15, wob=0.3, gran=0.12, extra='keepout="eyes"'))
    for x, y, r in eyes_g:
        X, Y = F.g(x, y)
        b.append(f'<g reserve="eyes"><circle cx="{X + r * F.s / SC * 0.3:.1f}" cy="{Y - r * F.s / SC * 0.35:.1f}" '
                 f'r="{r * F.s / SC * 0.32:.1f}"/></g>')
    b.append(wash("#0c0a0e", [circle(*F.g(x, y), r * F.s / SC) for x, y, r in eyes_g], d=1.0, wob=0.05, edge=0.3,
                  extra='dry="0" keepout="eyes"'))
    nx, ny = F.g(208, 418)
    w = 15 * F.s / SC
    b.append(wash("#4a2724", [path(f"M{nx - w},{ny - w * .4} Q{nx},{ny - w} {nx + w},{ny - w * .4} Q{nx + w},{ny + w * .4} "
                                   f"{nx},{ny + w * .7} Q{nx - w},{ny + w * .4} {nx - w},{ny - w * .4} Z")],
                  d=0.95, wob=0.06, extra='dry="0"'))
    mx, my = F.g(208, 455)
    b.append(wash("#ef8f9a", [ellipse(mx, my + 4, w * 0.55, w * 0.3)], d=0.5, soft=0.2))
    b.append(solid(ink(INKC, [path(f"M{nx},{ny + w * .7} L{nx},{ny + w * 1.05} M{nx - w * .55},{ny + w * 1.15} "
                                   f"Q{nx - w * .25},{ny + w * 1.5} {nx},{ny + w * 1.05} Q{nx + w * .25},{ny + w * 1.5} "
                                   f"{nx + w * .55},{ny + w * 1.15}")], d=0.7, w=2.6, wob=0.05)))
    b.append(wash(BLUSH, [ellipse(*F.g(156, 392), 15, 8), ellipse(*F.g(262, 392), 15, 8)], d=0.4, soft=0.5))
    b.append(ink("#b8ada6", [P(sil)], d=0.55, w=2.4, wob=0.35))
    T = F.g
    lines = [[(146, 448), (172, 470), (206, 480), (250, 474), (290, 452)],          # jaw
             [(296, 580), (300, 610), (302, 632)], [(386, 584), (392, 616), (396, 640)]]   # between the legs
    b.append(wash("#b9c0cf", [ellipse(*T(222, 486), 70, 14), ellipse(*T(303, 610), 9, 34), ellipse(*T(394, 616), 8, 30)],
                  d=0.35, soft=0.65))
    b.append(ink("#a89c95", [path(td.smooth_open(l, T)) for l in lines], d=0.5, w=2.3, wob=0.3))
    toes = [(256, 660), (272, 660), (336, 672), (352, 672), (430, 656), (444, 656)]
    b.append(ink("#a89c95", [path(" ".join(f"M{T(x, y - 10)[0]:.0f},{T(x, y - 10)[1]:.0f} L{T(x, y)[0]:.0f},{T(x, y)[1]:.0f}"
                                           for x, y in toes))], d=0.5, w=2.2, wob=0.2))
    ex = [(294, 300), (296, 350), (304, 400), (318, 424)]
    b.append(ink("#2a140e", [path(td.smooth_open(ex, T))], d=0.55, w=2.6, wob=0.3))
    # curls on the white coat, kept off the chocolate and the face
    rng = np.random.default_rng(4)
    ys, xs = np.nonzero(mask & ~cv2.dilate(dark.astype(np.uint8), np.ones((25, 25), np.uint8)).astype(bool))
    curls, placed = [], []
    for k in rng.permutation(len(xs)):
        x, y = xs[k], ys[k]
        gx, gy = x * SC, y * SC
        if 150 < gx < 270 and 300 < gy < 480:
            continue
        X, Y = F.p(x, y)
        if all((X - a) ** 2 + (Y - c) ** 2 > 34 ** 2 for a, c in placed):
            placed.append((X, Y))
            r = rng.uniform(4, 7)
            curls.append(f"M{X - r:.0f},{Y:.0f} q{r:.0f},{-1.5 * r:.0f} {2 * r:.0f},0")
        if len(placed) > 46:
            break
    b.append(ink("#b8ada6", [path(" ".join(curls))], d=0.5, w=2.3, wob=0.35))
    return svg(600, F.H, "".join(b))


# head-and-shoulders: the photo looks down on her, so the body is foreshortened into a lump; end at the chest
CALI_CLIP = [(400, 100), (980, 100), (900, 330), (895, 600), (860, 668), (760, 690), (660, 692), (570, 676), (510, 640),
             (470, 580), (440, 480), (400, 440)]


def open_contour(F, m, keep, smooth=0.006):
    """Outline of a mask, only where keep(grid_x, grid_y) holds, as open paths."""
    cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea)[:, 0, :].astype(np.float32)
    sig = max(1.0, F.size * smooth)
    c = np.stack([gaussian_filter1d(c[:, 0], sig, mode="wrap"), gaussian_filter1d(c[:, 1], sig, mode="wrap")], 1)
    ok = np.array([keep(x * SC, y * SC) for x, y in c])
    i0 = int(np.argmin(ok)) if not ok.all() else 0
    c, ok = np.roll(c, -i0, 0), np.roll(ok, -i0)
    runs, cur = [], []
    for v, k in zip(c[::6], ok[::6]):
        if k:
            cur.append(F.p(*v))
        elif cur:
            runs.append(cur); cur = []
    if cur:
        runs.append(cur)
    return [path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in r)) for r in runs if len(r) > 3]


def cali_photo(scene="kiss", debug=False):
    img = load()
    mask = grabcut(img, [td.CALI_HEAD, td.CALI_BODY, td.CALI_LEAR, td.CALI_REAR, td.CALI_TAIL],
                   [td.SUN_HEAD, td.SUN_BODY], clip=CALI_CLIP)
    # her crown is a soft dome running straight into the ears: round off the top corners of the trace
    yy, xx = np.mgrid[0:mask.shape[0], 0:mask.shape[1]] * SC
    dome = ((xx - 676) / 240) ** 2 + ((yy - 330) / 195) ** 2 < 1
    mask = np.where(yy < 250, mask & dome, mask)
    mask = cv2.morphologyEx(mask.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8)) > 0
    # a portrait: the chest melts away below the collar instead of ending in a hard edge
    mask &= yy < 690
    if scene == "swim":   # paddling: just her head above a wavy waterline
        mask &= yy < 468 + 9 * np.sin(xx / 34.0)
    F = Frame(mask, top=50)
    fade = ramp(yy, 680, 520).astype(np.float32) if scene != "swim" else np.ones_like(yy, np.float32)
    soft_mask = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), F.size * 0.004) * fade
    Lb = tone(img, mask, F, blur=0.03)
    if debug:
        return mask, Lb, F
    T = F.g
    if scene == "swim":
        F.H += 150
    H = F.H
    b = [f'<g reserve="dog">{density(F, soft_mask)}</g>']
    cx, cy = T(676, 420)
    if scene == "swim":
        wl = T(0, 468)[1]
        bx, by = 112, wl + 64
        rip = " ".join(f"M{x0},{wl + dy} q{w / 2},-9 {w},0" for x0, dy, w in
                       ((190, 34, 90), (400, 30, 80), (310, 70, 70), (440, 100, 70), (210, 120, 60), (60, 112, 50),
                        (bx - 60, by + 14, 36), (bx + 22, by + 14, 36)))
        b.append(f'<g reserve="ball"><circle cx="{bx}" cy="{by}" r="34"/></g>')
        b.append('<g reserve="rip">' + stroke(rip, 4) + '</g>')
        b.append(wash(SKY, [ellipse(300, wl - 60, 280, 170)], d=0.3, soft=0.6, extra='keepout="dog"'))
        water = (f"M14,{wl - 4} Q80,{wl - 18} 150,{wl - 4} T290,{wl - 4} T430,{wl - 4} T586,{wl - 4} "
                 f"Q596,{wl + 90} 560,{H - 40} Q300,{H + 6} 40,{H - 40} Q4,{wl + 90} 14,{wl - 4} Z")
        b.append(wash("#7db4d2", [path(water)], d=0.55, soft=0.1, wob=0.8, gran=0.25, extra='keepout="dog,ball,rip"'))
        b.append(wash("#4f8fb4", [ellipse(300, wl + 110, 230, 60)], d=0.3, soft=0.6, wob=0.6, extra='keepout="ball,rip"'))
    elif scene == "beach":
        b.append(wash(SKY, [ellipse(cx, cy, 275, H * 0.46)], d=0.4, soft=0.5, extra='keepout="dog"'))
        hz = T(0, 520)[1]
        b.append(wash("#7fb3cf", [path(f"M30,{hz - 30} Q300,{hz - 60} 570,{hz - 30} L570,{hz + 60} Q300,{hz + 40} 30,{hz + 60} Z")],
                      d=0.5, soft=0.15, extra='keepout="dog"'))
        b.append(wash("#ecd29e", [path(f"M26,{hz + 60} Q300,{hz + 34} 574,{hz + 60} Q560,{H - 20} 300,{H - 10} Q40,{H - 20} 26,{hz + 60} Z")],
                      d=0.5, soft=0.15, extra='keepout="dog"'))
    else:
        b.append(wash(ROSE, [ellipse(cx, cy, 275, H * 0.46)], d=0.4, soft=0.5, extra='keepout="dog"'))
        b.append(wash(BUTTER, [ellipse(66, 86, 44, 38)], d=0.3, soft=0.6, extra='keepout="dog"'))
    LEAR = [(525, 200), (500, 225), (470, 260), (445, 300), (432, 350), (430, 400), (438, 440), (455, 470), (480, 485),
            (510, 480), (530, 460), (538, 420), (535, 360), (530, 300), (535, 240)]
    REAR = [(790, 195), (815, 220), (835, 260), (855, 310), (872, 360), (880, 410), (872, 445), (850, 460), (825, 450),
            (812, 420), (806, 370), (800, 310), (795, 250)]
    ears = [path(td.smooth(LEAR, T)), path(td.smooth(REAR, T))]
    # grizzle: light hairs fanning out from the bridge of the nose, plus a few on the crown and ears (left as paper)
    rng = np.random.default_rng(11)
    grizzle = []
    for _ in range(70):
        a = rng.uniform(-2.6, -0.5) if rng.random() < 0.3 else rng.uniform(0.25, 2.9)
        r0 = rng.uniform(30, 120)
        x0, y0 = 700 + r0 * np.cos(a), 290 + r0 * np.sin(a) * 0.9
        ln = rng.uniform(26, 60)
        bend = rng.uniform(-0.35, 0.35)
        x1, y1 = x0 + ln * np.cos(a + bend), y0 + ln * np.sin(a + bend) + 14
        x2, y2 = x1 + ln * 0.6 * np.cos(a + 2 * bend), y1 + ln * 0.6 * np.sin(a + 2 * bend) + 18
        grizzle.append([(x0, y0), (x1, y1), (x2, y2)])
    for _ in range(18):
        x0, y0 = rng.uniform(560, 800), rng.uniform(150, 200)
        grizzle.append([(x0, y0), (x0 + (x0 - 680) * 0.25, y0 + 30)])
    for ex in (480, 852):
        for _ in range(5):
            x0, y0 = ex + rng.uniform(-30, 20), rng.uniform(260, 330)
            grizzle.append([(x0, y0), (x0 + (ex - 660) * 0.05, y0 + 60), (x0 + (ex - 660) * 0.08, y0 + 120)])
    b.append('<g reserve="grizzle">' + "".join(stroke(td.smooth_open(g, T), rng.uniform(2.6, 4.2)) for g in grizzle) + '</g>')
    # coat: caramel base, then the photo's own light and shade as smooth glazes
    b.append(wash("#dfb085", [density(F, soft_mask)], d=0.7, edge=0.6, wob=0.3, gran=0.1, extra='dry="0"'))
    b.append(wash("#ad6238", [density(F, ramp(Lb, 0.56, 0.3), soft_mask)], d=0.55, wob=0.2, gran=0.1, edge=0.4,
                  extra='keepout="eyes" dry="0"'))
    b.append(wash("#b8774c", [density(F, soft_mask)], d=0.22, wob=0.3, gran=0.1, edge=0.4, extra='keepout="grizzle,eyes" dry="0"'))
    b.append(wash("#6f3520", ears, d=0.3, soft=0.5, wob=0.35, gran=0.12, extra='keepout="grizzle"'))
    b.append(wash("#5e2a18", [density(F, ramp(Lb, 0.3, 0.12), soft_mask)], d=0.45, wob=0.2, gran=0.12, edge=0.4,
                  extra='keepout="grizzle,eyes" dry="0"'))
    strands = [[(512, 230), (476, 300), (458, 400), (470, 462)], [(522, 270), (504, 350), (500, 440)],
               [(812, 236), (846, 300), (860, 400), (848, 440)], [(806, 290), (830, 360), (836, 420)]]
    b.append(ink("#6a321c", [path(td.smooth_open(st, T)) for st in strands], d=0.35, w=2.2, wob=0.5))
    b.append(ink("#a7694a", open_contour(F, mask, lambda x, y: y < 560), d=0.5, w=2.4, wob=0.35))
    ear_edges = [[(532, 250), (536, 330), (540, 420), (528, 466), (500, 484), (470, 478)],
                 [(798, 250), (804, 330), (812, 420), (830, 452), (856, 458), (874, 440)]]
    b.append(ink("#5a2817", [path(td.smooth_open(e, T)) for e in ear_edges], d=0.4, w=2.4, wob=0.4))
    # collar: the strap shows either side of the beard, tags hang below
    k = F.s / SC
    if scene != "swim":
      b.append(wash("#56406c", [stroke(td.smooth_open([(544, 488), (570, 514), (606, 534)], T), 12 * k),
                              stroke(td.smooth_open([(700, 534), (728, 520), (750, 502)], T), 12 * k)],
                  d=0.85, wob=0.2, extra='dry="0"'))
      b.append(wash("#c9a24a", [ellipse(*T(608, 568), 7 * k, 17 * k)], d=0.7, wob=0.1))
      b.append(ink("#8d8a90", [circle(*T(642, 598), 15 * k), path(td.smooth_open([(616, 540), (634, 584)], T))],
                   d=0.7, w=3, wob=0.1))
    # eyes, nose, mouth
    eyes_g = [(608, 246, 20), (781, 241, 20)]
    for x, y, r in eyes_g:
        X, Y = T(x, y)
        b.append(f'<g reserve="eyes"><circle cx="{X + r * k * 0.3:.1f}" cy="{Y - r * k * 0.35:.1f}" r="{r * k * 0.3:.1f}"/></g>')
    b.append(wash("#1c0f0a", [circle(*T(x, y), r * k) for x, y, r in eyes_g], d=1.0, wob=0.05, edge=0.3,
                  extra='dry="0" keepout="eyes"'))
    b.append(wash("#2b1d1c", [path(td.smooth(td.CALI_NOSE, T))], d=0.95, wob=0.06, extra='dry="0"'))
    b.append(wash(BLUSH, [ellipse(*T(612, 340), 16, 9), ellipse(*T(812, 330), 16, 9)], d=0.35, soft=0.5))
    mx, my = T(730, 380)
    b.append(solid(ink(INKC, [path(f"M{mx},{my} L{mx},{my + 14} M{mx - 16},{my + 18} Q{mx - 8},{my + 27} {mx},{my + 14} "
                                   f"Q{mx + 8},{my + 27} {mx + 16},{my + 18}")], d=0.7, w=2.6, wob=0.05)))
    if scene == "swim":
        wl = T(0, 468)[1]
        bx, by = 112, wl + 64
        b.append(wash("#d8e04a", [circle(bx, by, 34)], d=0.85, wob=0.2))
        b.append(wash("#a9b23a", [path(f"M{bx - 34},{by} Q{bx},{by + 16} {bx + 34},{by}")], d=0.5, soft=0.3))
        b.append(ink("#f4f4ee", [path(f"M{bx - 26},{by - 18} Q{bx},{by - 38} {bx + 26},{by - 18}")], d=0.6, w=3, wob=0.2))
        b.append(ink("#3d7ea6", [path(f"M{T(520, 0)[0]:.0f},{wl + 8} q60,-10 120,0 M{T(820, 0)[0] - 40:.0f},{wl + 10} q50,-10 100,0")],
                     d=0.5, w=2.4, wob=0.3))
    elif scene == "beach":
        b.append(wash("#d8e04a", [circle(70, H - 70, 30)], d=0.8, wob=0.2))
    else:
        heart = lambda x, y, k: path(f"M{x},{y} c{-8*k},{-14*k} {-28*k},{-6*k} {-20*k},{10*k} l{20*k},{18*k} "
                                     f"l{20*k},{-18*k} c{8*k},{-16*k} {-12*k},{-24*k} {-20*k},{-10*k} Z")
        b.append(wash("#e05a6a", [heart(530, 120, 1.4), heart(562, 72, 0.9)], d=0.7, wob=0.25))
    return svg(600, H, "".join(b))


PIECES = {"sundae": (sundae_photo, 900), "cali_kiss": (lambda: cali_photo("kiss"), 900),
          "cali_beach": (lambda: cali_photo("beach"), 900), "cali_swim": (lambda: cali_photo("swim"), 900)}

if __name__ == "__main__":
    out = os.environ.get("OUT", os.path.join(HERE, "png"))
    for name in sys.argv[2:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(out, f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name)
