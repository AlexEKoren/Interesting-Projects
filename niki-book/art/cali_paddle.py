"""August: Cali paddling after her ball. June's portrait recipe (see photo_dogs.cali_photo), applied to her head turned and tilted.

Run from niki-book/:  [WIDTH=700] python3 art/cali_paddle.py PHOTO [out.png]
"""
import base64
import os
import sys

import cv2
import numpy as np
from scipy.ndimage import distance_transform_edt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import traced_dogs as td  # noqa: E402
from cali_turned import turned  # noqa: E402
from photo_dogs import ramp, SC as GRID  # noqa: E402
from storybook import HERE, stroke, solid, wash, ink, path, ellipse, circle, svg, watercolor, BLUSH, INKC  # noqa: E402

W, H, WL = 660, 480, 330
YAW, PITCH, ROLL, S = 16, 6, np.radians(-7), 0.52
PLACE = (420, 205, S, ROLL)                                  # where the middle of the head goes, its size and its tilt
CALM = 'hue="0.25" uneven="0.6" dry="0"'

# outline of the turned head, traced by hand
HEAD = [(256, 330), (276, 250), (330, 186), (400, 148), (470, 134), (540, 138), (604, 142), (660, 158), (710, 194), (748, 246), (770, 330),
        (786, 420), (800, 520), (800, 620), (760, 720), (640, 770), (480, 775), (340, 760), (250, 720), (240, 580), (246, 450)]
NEAR = [(290, 290), (308, 350), (300, 440), (286, 540), (272, 640), (262, 760), (180, 780), (90, 760), (36, 700), (20, 610), (40, 520),
        (88, 430), (150, 350), (220, 298)]
FAR = [(740, 300), (790, 350), (826, 440), (840, 540), (838, 650), (812, 740), (770, 730), (770, 560)]


# everything that depends on which way she is looking; another pose passes its own (see cali_walk.py)
VIEW = dict(yaw=YAW, pitch=PITCH, head=HEAD, near=NEAR, far=FAR, crown=HEAD[1:12], near_rim=[NEAR[k] for k in (13, 12, 11, 10, 9, 8)],
            far_rim=FAR[:6], near_fold=NEAR[:6], far_eye=1, glint=(5.5, 4), blush=(606, 336), smile=False,
            ear_lines=([(230, 310), (150, 420), (104, 540), (96, 690)], [(266, 330), (200, 460), (170, 580), (168, 720)],
                       [(290, 380), (252, 520), (228, 700)]))


def curve(pts, n=700):
    d = np.array(pts, float)
    t = np.linspace(0, len(d), n, endpoint=False)
    i = t.astype(int)
    f = (t - i)[:, None]
    p0, p1, p2, p3 = (d[(i + k) % len(d)] for k in (-1, 0, 1, 2))
    return 0.5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)


def fill(pts, shape):
    m = np.zeros(shape, np.uint8)
    cv2.fillPoly(m, [curve(pts).astype(np.int32)], 1)
    return m


def portrait(photo, place, wrap=lambda s: s, v=VIEW):
    """June's portrait, turned: her head at `place` in the viewBox. Returns (eyes, shape, hairs, rng, washes): the first three go in the
    reserves "eyes", "dog" and "grizzle"; the washes are painted after whatever body belongs behind the head."""
    cx, cy, s, roll = place
    C, SN = s * np.cos(roll), s * np.sin(roll)
    E, F = cx - (C * 420 - SN * 450), cy - (SN * 420 + C * 450)
    k = 1 if s == S else s / S
    T = lambda x, y: (C * x - SN * y + E, SN * x + C * y + F)      # turned-photo px -> viewBox

    def pic(dens):
        """density map in turned-photo pixels -> embedded image placed in the viewBox"""
        a = np.clip(dens, 0, 1).astype(np.float32)
        rgba = np.zeros(a.shape + (4,), np.uint8)
        rgba[..., 3] = (a * 255).astype(np.uint8)
        buf = cv2.imencode(".png", rgba)[1]
        return (f'<image transform="matrix({C} {SN} {-SN} {C} {E} {F})" x="0" y="0" width="{a.shape[1]}" height="{a.shape[0]}" '
                f'href="data:image/png;base64,{base64.b64encode(buf.tobytes()).decode()}"/>')

    img, valid, proj = turned(cv2.imread(photo), v["yaw"], v["pitch"])
    G = lambda gx, gy: T(*proj(gx / GRID, gy / GRID))          # June's own trace coordinates -> this pose
    sh = img.shape[:2]
    head, near, far = fill(v["head"], sh), fill(v["near"], sh), fill(v["far"], sh)
    m = np.maximum(np.maximum(head, near), far).astype(np.float32)
    size = float(np.sqrt(m.sum()))
    inner = cv2.erode((valid & (m > 0)).astype(np.uint8), np.ones((31, 31), np.uint8)) > 0
    iy, ix = distance_transform_edt(~inner, return_distances=False, return_indices=True)
    L = cv2.cvtColor(img[iy, ix], cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) / 255
    L = cv2.bilateralFilter(L, 0, 0.12, size * 0.012)
    sig = size * 0.036
    Lb = cv2.GaussianBlur(L * m, (0, 0), sig) / np.maximum(cv2.GaussianBlur(m, (0, 0), sig), 1e-3)
    soft = cv2.GaussianBlur(m, (0, 0), size * 0.004)
    P = lambda a: wrap(pic(a))

    # grizzle, exactly as in June: light hairs fanning from the bridge of the nose, plus a few on the crown and ears
    rng = np.random.default_rng(23)
    grizzle = []
    for _ in range(70):
        brow = rng.random() < 0.3
        a = rng.uniform(-2.35, -0.8) if brow else rng.uniform(0.25, 2.9)
        r0 = rng.uniform(30, 75 if brow else 120)
        x0, y0 = 700 + r0 * np.cos(a), 290 + r0 * np.sin(a) * 0.9
        ln, bend = rng.uniform(26, 60), rng.uniform(-0.35, 0.35) * (0.4 if brow else 1)
        x1, y1 = x0 + ln * np.cos(a + bend), y0 + ln * np.sin(a + bend) + 14
        grizzle.append([(x0, y0), (x1, y1), (x1 + ln * 0.6 * np.cos(a + 2 * bend), y1 + ln * 0.6 * np.sin(a + 2 * bend) + 18)])
    for x0 in (574, 592, 606, 628, 700, 722, 741, 762, 778):      # a few combed strokes on the crown
        y0 = rng.uniform(160, 186)
        grizzle.append([(x0, y0), (x0 + (x0 - 680) * 0.22, y0 + 30)])
    for x0, y0 in ((506, 268), (489, 312), (472, 284), (458, 336)):
        grizzle.append([(x0, y0), (x0 - 9, y0 + 60), (x0 - 14, y0 + 120)])
    hairs = "".join(stroke(td.smooth_open(g, G), rng.uniform(2.3, 3.8) * k) for g in grizzle)
    (x1, y1), (x2, y2) = G(608, 246), G(781, 241)
    r1, r2 = 19.5 * k, 19.5 * k
    eyes = circle(x1 + v["glint"][0] * k, y1 - 6.5 * k, 5.4 * k) + circle(x2 + v["glint"][1] * k, y2 - 6.5 * k, 5 * k)
    b = []
    mouth = ""
    if v["smile"]:                                                # open mouth and a pink tongue, hung from under her nose
        nose = np.array([G(x, y) for x, y in td.CALI_NOSE])
        sx, sy = (nose[:, 0].min() + nose[:, 0].max()) / 2, nose[:, 1].max() - 1
        at = lambda d: f'<g transform="translate({sx} {sy}) scale({k})">{path(d)}</g>'
        gape, tongue = at("M-27,17 Q0,12 27,17 Q25,52 0,54 Q-25,52 -27,17 Z"), at("M-13,34 Q0,26 13,34 Q19,60 12,74 Q0,88 -12,74 Q-19,60 -13,34 Z")
        mouth = gape + tongue
        b.append(f'<g reserve="mouth">{mouth}</g><g reserve="tongue">{tongue}</g>')
    K = lambda names="": (f'keepout="{",".join(x for x in (names, "mouth" if mouth else "") if x)}" ' if names or mouth else "") + CALM
    # coat: caramel base, then the photo's own light and shade as smooth glazes
    b.append(wash("#dfbb84", [P(soft)], d=0.7, edge=0.6, wob=0.3, gran=0.1, extra=K()))
    b.append(wash("#a2683a", [P(ramp(Lb, 0.56, 0.3) * soft)], d=0.55, wob=0.2, gran=0.1, edge=0.4, extra=K("eyes")))
    b.append(wash("#b07d49", [P(soft)], d=0.22, wob=0.3, gran=0.1, edge=0.4, extra=K("grizzle,eyes")))
    ears = cv2.GaussianBlur(np.maximum(near, far * (1 - head)).astype(np.float32), (0, 0), 14) * soft
    b.append(wash("#6b3b22", [P(ears)], d=0.42, wob=0.35, gran=0.12, extra=K("grizzle")))
    b.append(wash("#572f1a", [P(ramp(Lb, 0.3, 0.12) * soft)], d=0.45, wob=0.2, gran=0.12, edge=0.4, extra=K("grizzle,eyes")))
    U = lambda p: wrap(path(td.smooth_open(p, T)))
    b.append(ink("#6a321c", [U(p) for p in v["ear_lines"]], d=0.4, w=2.2 * k, wob=0.5))
    b.append(ink("#a7694a", [U(p) for p in (v["crown"], v["near_rim"], v["far_rim"])], d=0.5, w=2.4 * k, wob=0.35))
    b.append(ink("#5a2817", [U(v["near_fold"])], d=0.4, w=2.4 * k, wob=0.4))
    # eyes, nose, mouth: June's, carried through the turn
    b.append(wash("#1c0f0a", [circle(x1, y1, r1), ellipse(x2, y2, r2 * 0.84, r2)] if v["far_eye"] else [ellipse(x1, y1, r1 * 0.84, r1), circle(x2, y2, r2)], d=1.0, wob=0.05, edge=0.3, extra=K("eyes")))
    b.append(wash("#2b1d1c", [path(td.smooth(td.CALI_NOSE, G))], d=0.95, wob=0.06, extra=CALM))
    b.append(wash(BLUSH, [ellipse(*G(*v["blush"]), 16 * k, 9 * k)], d=0.4, soft=0.5, extra=CALM))
    if mouth:
        b.append(wash("#4a2320", [gape], d=0.95, wob=0.05, edge=0.4, extra=f'keepout="tongue" {CALM}'))
        b.append(wash("#ee8f95", [tongue], d=0.85, wob=0.06, edge=0.8, extra=CALM))
        b.append(solid(ink("#c9606c", [at("M0,42 L0,66")], d=0.6, w=2.4 * k, wob=0.05)))
        b.append(solid(ink(INKC, [at("M0,2 L0,14 M-40,6 Q-22,24 0,14 Q22,24 40,6")], d=0.8, w=3 * k, wob=0.05)))
        return eyes, P(soft), hairs, rng, b
    mx, my = G(730, 380)
    b.append(solid(ink(INKC, [path(f"M{mx},{my} L{mx + 1 * k},{my + 14 * k} M{mx - 16 * k},{my + 20 * k} Q{mx - 8 * k},{my + 28 * k} {mx + 1 * k},{my + 14 * k} "
                                   f"Q{mx + 9 * k},{my + 26 * k} {mx + 16 * k},{my + 16 * k}")], d=0.8, w=2.8 * k, wob=0.05)))
    return eyes, P(soft), hairs, rng, b


def cali_paddle(photo):
    ws = [(x, WL + 2 + 4.5 * np.sin(x / 19.0) + 2 * np.sin(x / 7.3)) for x in range(0, W + 1, 6)]
    above = path("M0,0 " + " ".join(f"L{x},{y:.1f}" for x, y in ws) + f" L{W},0 Z")
    clip = lambda s: f'<clipPath id="c">{above}</clipPath><g clip-path="url(#c)">{s}</g>'
    back = path(f"M330,{WL + 12} L330,262 Q240,264 176,288 Q130,304 108,{WL + 12} Z")
    plume = [(150, 344), (104, 340), (74, 312), (48, 290), (34, 254), (38, 214), (62, 186), (94, 180), (110, 192), (102, 214), (116, 236),
             (114, 262), (134, 288)]
    rear = back + path(td.smooth(plume, lambda x, y: (x, y)))

    eyes, shape, hairs, rng, washes = portrait(photo, PLACE, clip)
    for _ in range(11):
        x, y = rng.uniform(140, 218), rng.uniform(290, 314)
        hairs += stroke(f"M{x:.0f},{y:.0f} q-12,2 -22,12", 2.6)
    for x, y in ((58, 222), (72, 240), (60, 258), (84, 262), (80, 284), (70, 206)):
        hairs += stroke(f"M{x},{y} q-4,14 4,26", 2.6)

    bx, by, R = 612, WL + 34, 22
    rip = " ".join(f"M{x},{WL + dy} q{w / 2},-7 {w},0" for x, dy, w in
                   ((40, 36, 62), (150, 62, 54), (250, 36, 60), (372, 62, 64), (462, 36, 50), (90, 92, 60), (300, 98, 70), (500, 92, 52),
                    (bx - 50, 46, 22), (bx + 26, 46, 16)))
    b = [f'<g reserve="eyes">{eyes}</g>',
         f'<g reserve="dog">{shape}</g>', f'<g reserve="rear">{clip(rear)}</g>',
         f'<g reserve="ball">{circle(bx, by, R)}</g>', f'<g reserve="rip">{stroke(rip, 3.4)}</g>', f'<g reserve="grizzle">{hairs}</g>']
    water = path(f"M8,{WL + 2} Q50,{WL - 9} 92,{WL} T176,{WL} T260,{WL + 2} T344,{WL} T428,{WL + 2} T512,{WL} T652,{WL} "
                 f"Q662,{WL + 70} 600,{WL + 104} Q330,{WL + 142} 66,{WL + 104} Q0,{WL + 66} 8,{WL + 2} Z")
    b.append(wash("#86c1dc", [water], d=0.62, edge=1.0, wob=0.3, gran=0.25, extra='keepout="dog,rear,ball,rip"'))
    b.append(wash("#3f86b3", [ellipse(330, WL + 92, 250, 30)], d=0.28, soft=0.6, extra='keepout="rip,ball"'))
    # rear, in the same caramel glazes
    k = f'keepout="dog" {CALM}'
    b.append(wash("#dfbb84", [clip(rear)], d=0.7, edge=0.6, wob=0.3, gran=0.1, extra=k))
    b.append(wash("#b07d49", [clip(rear)], d=0.4, wob=0.3, gran=0.1, edge=0.4, extra=f'keepout="dog,grizzle" {CALM}'))
    b.append(wash("#a2683a", [clip(path(f"M330,{WL + 12} L330,300 Q220,296 112,{WL + 12} Z"))], d=0.4, soft=0.5,
                  extra=f'keepout="dog,grizzle" {CALM}'))
    b.append(ink("#a7694a", [clip(path(td.smooth_open(plume[1:], lambda x, y: (x, y))))], d=0.5, w=2.2, wob=0.35)
             .replace("<g ", '<g keepout="dog" ', 1))
    b += washes
    b.append(wash("#d3de45", [circle(bx, by, R)], d=0.88, wob=0.08, edge=1.1, extra='dry="0"'))
    b.append(solid(ink("#8f9a2a", [path(f"M{bx - 15},{by - 14} Q{bx + 2},{by - 2} {bx - 1},{by + 20}")], d=0.6, w=2.4)))
    return svg(W, H, "".join(b))


if __name__ == "__main__":
    p = os.path.join(HERE, "svg", "sb_ag_cali_paddle.svg")
    with open(p, "w") as f:
        f.write(cali_paddle(sys.argv[1]))
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "png", "sb_ag_cali_paddle.png")
    watercolor.render(p, out, int(os.environ.get("WIDTH", 1200)), seed=5)
    print("ok", out)
