"""August: Cali paddling after her ball, three-quarter view, painted from her turned photo (see cali_turned.py).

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
from cali_turned import turned, X0, Y0, K  # noqa: E402
from photo_dogs import ramp  # noqa: E402
from storybook import HERE, stroke, solid, wash, ink, path, ellipse, circle, svg, watercolor, BLUSH, INKC  # noqa: E402

SX, OX, OY = 0.5, 400, -40
T = lambda x, y: ((x + OX) * SX, (y + OY) * SX)
W, H = 660, 480
WL = T(0, 700)[1]

HEAD = [(455, 162), (520, 146), (600, 146), (670, 162), (728, 205), (765, 265), (786, 340), (796, 430), (800, 510), (788, 585),
        (745, 650), (680, 705), (600, 742), (520, 750), (440, 738), (370, 716), (318, 690), (290, 600), (285, 480), (292, 380),
        (318, 295), (355, 225), (405, 183)]
EAR = [(330, 318), (262, 352), (196, 400), (138, 462), (98, 540), (70, 625), (72, 690), (104, 716), (132, 704), (150, 742),
       (192, 764), (226, 742), (252, 752), (292, 715), (312, 640), (318, 540), (322, 430)]
FAR = [(740, 290), (790, 312), (826, 380), (846, 470), (846, 560), (822, 612), (790, 600), (760, 480)]


def pic(dens):
    """density map in turned-photo pixels -> embedded image in the viewBox"""
    a = cv2.GaussianBlur(np.clip(dens, 0, 1).astype(np.float32), (0, 0), 0.8)
    rgba = np.zeros(a.shape + (4,), np.uint8)
    rgba[..., 3] = (a * 255).astype(np.uint8)
    buf = cv2.imencode(".png", rgba)[1]
    x, y = T(0, 0)
    return (f'<image x="{x}" y="{y}" width="{a.shape[1] * SX}" height="{a.shape[0] * SX}" preserveAspectRatio="none" '
            f'href="data:image/png;base64,{base64.b64encode(buf.tobytes()).decode()}"/>')


def poly(pts, shape):
    m = np.zeros(shape, np.uint8)
    d = np.array(pts, np.float32)
    # smooth the hand outline
    t = np.linspace(0, len(d), 900, endpoint=False)
    i = t.astype(int)
    f = (t - i)[:, None]
    p0, p1, p2, p3 = (d[(i + k) % len(d)] for k in (-1, 0, 1, 2))
    c = 0.5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)
    cv2.fillPoly(m, [c.astype(np.int32)], 1)
    return m


def cali_paddle(photo):
    img, valid, proj = turned(cv2.imread(photo), 28, 10)
    sh = img.shape[:2]
    head, ear = poly(HEAD, sh), poly(EAR, sh)
    m = np.maximum(head, ear).astype(np.float32)
    # fill anything the photo never saw with neighbouring fur
    inner = cv2.erode((valid & (m > 0)).astype(np.uint8), np.ones((23, 23), np.uint8)) > 0
    iy, ix = distance_transform_edt(~inner, return_distances=False, return_indices=True)
    img = img[iy, ix]
    L = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) / 255
    e = ear.astype(np.float32) * (1 - cv2.GaussianBlur(head.astype(np.float32), (0, 0), 10))
    nb = lambda s: cv2.GaussianBlur(L * m, (0, 0), s) / np.maximum(cv2.GaussianBlur(m, (0, 0), s), 1e-3)
    broad, fine = nb(15), nb(5)
    yy, xx = np.mgrid[0:sh[0], 0:sh[1]]
    rg = np.random.default_rng(8)
    cs = cv2.findContours((m > 0).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]
    c = max(cs, key=cv2.contourArea)[:, 0, :].astype(float)
    for k in range(0, len(c), 7):            # little locks of fur breaking the outline
        x, y = c[k]
        t = c[(k + 8) % len(c)] - c[k - 8]
        t /= np.hypot(*t) + 1e-6
        n = np.array([t[1], -t[0]])
        if n @ (c[k] - (540, 440)) < 0:
            n = -n
        fall = np.array([-0.55 if x < 560 else 0.5, 0.75])
        d = n * rg.uniform(5, 15) + fall * rg.uniform(6, 20)
        q = (np.array([x, y]) - n * 10 + d * 0.5 + n * 3, np.array([x, y]) - n * 4 + d)
        cv2.polylines(m, [np.array([[x - n[0] * 12, y - n[1] * 12], q[0], q[1]], np.int32)], False, 1.0, int(rg.integers(3, 8)))
    soft = cv2.GaussianBlur(m, (0, 0), 1.8)
    hair = cv2.GaussianBlur(L, (0, 0), 1.6) - cv2.GaussianBlur(L, (0, 0), 9)
    notear = 1 - cv2.GaussianBlur(ear.astype(np.float32) * (xx < 300), (0, 0), 8)
    ewide = cv2.GaussianBlur(cv2.dilate(ear, np.ones((45, 45), np.uint8)).astype(np.float32), (0, 0), 4) * soft * (1 - cv2.GaussianBlur(head.astype(np.float32), (0, 0), 8))
    light = ramp(hair, 0.035, 0.10) * soft * notear
    darkh = ramp(hair, -0.035, -0.11) * soft * notear

    wl = WL
    ws = [(x, wl + 2 + 4.5 * np.sin(x / 19.0) + 2 * np.sin(x / 7.3)) for x in range(0, W + 1, 6)]
    above = path("M0,0 " + " ".join(f"L{x},{y:.1f}" for x, y in ws) + f" L{W},0 Z")
    # ---- her wet back and plumed tail behind the head
    back = path(f"M{T(330, 0)[0]},{wl - 6} L{T(300, 0)[0]},{wl - 60} Q{T(120, 0)[0]},{wl - 72} {T(10, 0)[0]},{wl - 52} "
                f"Q{T(-90, 0)[0]},{wl - 40} {T(-150, 0)[0]},{wl + 12} L{T(330, 0)[0]},{wl + 12} Z")
    tx, ty = T(-128, 0)[0], wl - 8
    plume = [(40, 4), (22, -8), (8, -26), (0, -48), (0, -72), (10, -94), (28, -110), (50, -117), (44, -106), (58, -102), (47, -92),
             (60, -84), (48, -76), (58, -66), (47, -60), (56, -48), (50, -42), (62, -32), (62, -22), (84, -10), (90, 4)]
    tail = path(td.smooth(plume, lambda x, y: (tx + x, ty + y)))
    far = path(td.smooth(FAR, T))
    ball = (T(945, 0)[0] - 40, wl + 10)
    R = 21
    foam = " ".join(f"M{x},{wl + 10 + dy} q{w / 2},{-5} {w},0" for x, dy, w in ((T(330, 0)[0], 1, 60), (T(560, 0)[0], 2, 74), (T(720, 0)[0], 0, 44),
                                                                          (T(120, 0)[0], 1, 48), (T(-60, 0)[0], 0, 40)))
    rip = foam + " " + " ".join(f"M{x},{wl + dy} q{w / 2},-7 {w},0" for x, dy, w in
                   ((40, 34, 62), (150, 62, 54), (262, 40, 60), (378, 66, 64), (470, 40, 50), (90, 92, 60), (300, 98, 70), (500, 92, 52),
                    (ball[0] - 46, 22, 24), (ball[0] + 24, 22, 24), (210, 22, 40)))
    b = [f'<g reserve="dog">{pic(soft)}</g>', f'<g reserve="rear"><clipPath id="r">{above}</clipPath><g clip-path="url(#r)">{back}{tail}{far}</g></g>',
         f'<g reserve="ball">{circle(*ball, R)}</g>', f'<g reserve="rip">{stroke(rip, 3.4)}</g>',
         f'<g reserve="light">{pic(light)}</g>']
    # the waterline cuts across her chin, ears and back in soft scallops
    water = path(f"M8,{wl + 2} Q50,{wl - 9} 92,{wl} T176,{wl} T260,{wl + 2} T344,{wl} T428,{wl + 2} T512,{wl} T652,{wl} "
                 f"Q662,{wl + 70} 600,{wl + 104} Q330,{wl + 142} 66,{wl + 104} Q0,{wl + 66} 8,{wl + 2} Z")
    b[0] = f'<g reserve="dog"><clipPath id="above">{above}</clipPath><g clip-path="url(#above)">{pic(soft)}</g></g>'
    clip = lambda s: (f'<clipPath id="c">{above}</clipPath><g clip-path="url(#c)">{s}</g>')
    b.append(wash("#86c1dc", [water], d=0.62, edge=1.0, wob=0.3, gran=0.25, extra='keepout="dog,ball,rip,rear"'))
    b.append(wash("#3f86b3", [ellipse(330, wl + 92, 250, 30)], d=0.3, soft=0.6, extra='keepout="rip"'))
    b.append(wash("#3f7ea8", [ellipse(T(500, 0)[0], wl + 14, 170, 12), ellipse(T(60, 0)[0], wl + 12, 110, 8)], d=0.3, soft=0.4,
                  extra='keepout="dog,rip,ball"'))
    # paddling paws, seen dimly through the water
    b.append(wash("#8a5a3c", [stroke(f"M{T(420, 0)[0]},{wl + 18} q10,26 42,34", 24), stroke(f"M{T(610, 0)[0]},{wl + 18} q20,18 50,14", 24)],
                  d=0.3, soft=0.45, wob=0.3, extra='keepout="rip"'))
    # ---- rear: wet, so a little darker
    b.append(wash("#b9764a", [clip(back + tail)], d=0.95, wob=0.15, edge=0.7, gran=0.12, extra='keepout="dog" dry="0"'))
    b.append(wash("#8a4e2e", [clip(back)], d=0.35, wob=0.15, edge=0.3, extra='keepout="dog" dry="0"'))
    b.append(wash("#6b3b24", [path(f"M{T(310, 0)[0]},{wl} L{T(300, 0)[0]},{wl - 24} Q{T(80, 0)[0]},{wl - 34} {T(-120, 0)[0]},{wl} Z")],
                  d=0.4, soft=0.45, wob=0.2, extra='keepout="dog"'))
    rng = np.random.default_rng(3)
    tuft = []
    for k in range(46):
        x = rng.uniform(T(-105, 0)[0], T(290, 0)[0])
        tuft.append(f"M{x:.0f},{wl - rng.uniform(16, 50):.0f} q-5,4 {-rng.uniform(8, 15):.0f},{rng.uniform(5, 10):.0f}")
    for k in range(9):
        y = ty - 18 - k * 8
        tuft.append(f"M{tx + 24 + rng.uniform(-10, 14):.0f},{y:.0f} q-1,-9 8,-15")
    b.append(ink("#6a3a22", [path(" ".join(tuft))], d=0.4, w=1.8, wob=0.2).replace("<g ", '<g keepout="dog" ', 1))
    b.append(wash("#5c3020", [far], d=0.85, wob=0.15, gran=0.15, extra='keepout="dog" dry="0"'))
    # ---- head: pale caramel paper tone, then her own light and shade
    C = lambda a: clip(pic(a))
    q = 'dry="0"'
    b.append(wash("#d8a473", [C(soft)], d=0.82, edge=0.5, wob=0.08, gran=0.1, extra=q))
    b.append(wash("#b87243", [C(ramp(broad, 0.74, 0.40) * soft)], d=0.55, edge=0.2, wob=0.06, gran=0.1, extra='keepout="eyes" dry="0"'))
    b.append(wash("#96562f", [C(ramp(fine, 0.52, 0.24) * soft)], d=0.42, edge=0.2, wob=0.06, gran=0.1, extra='keepout="light,eyes" dry="0"'))
    b.append(wash("#4b291c", [C(np.maximum(ewide * 0.9, ramp(fine, 0.30, 0.12) * soft * notear))], d=0.62, edge=0.3, wob=0.06, gran=0.15,
                  extra='keepout="eyes" dry="0"'))
    b.append(solid(ink("#6a3a22", [C(darkh)], d=0.36, w=1, wob=0.04)))
    # ear: long wavy locks
    locks = [[(312, 350), (250, 400), (190, 480), (150, 580), (140, 690)], [(318, 400), (270, 470), (232, 560), (214, 650), (206, 740)],
             [(300, 345), (215, 400), (140, 490), (102, 590), (92, 690)], [(322, 480), (290, 560), (270, 650), (262, 730)],
             [(316, 372), (262, 430), (210, 520), (180, 620), (172, 735)]]
    b.append(solid(ink("#2f1710", [clip(path(" ".join(td.smooth_open(l, T) for l in locks)))], d=0.32, w=1.8, wob=0.35)))
    hairs = []
    for k in range(120):
        t = rg.uniform(0.05, 0.95); a = rg.uniform(0.04, 0.96)
        x = (1 - t) * (300 - 60 * a) + t * (290 - 215 * a) ; y = 350 + 60 * a + t * 360
        hairs.append(f"M{T(x, y)[0]:.0f},{T(x, y)[1]:.0f} q{-6 + 5 * t:.0f},12 {-7 + 8 * t + rg.uniform(-3, 3):.0f},{rg.uniform(18, 34):.0f}")
    b.append(solid(ink("#27120c", [clip(path(" ".join(hairs)))], d=0.28, w=1.5, wob=0.1)))
    # ---- eyes, nose, mouth at their turned positions
    G = lambda cx, cy: T(*proj(cx / K + X0, cy / K + Y0))
    (x1, y1), (x2, y2), (nx, ny) = G(377, 246), G(666, 236), G(582, 392)
    b.insert(0, f'<g reserve="eyes">{circle(x1 + 4, y1 - 5, 3.6)}{circle(x2 + 2.5, y2 - 5, 3)}</g>')
    b.append(wash("#4a2a1c", [ellipse(x1, y1 + 1, 18.5, 18), ellipse(x2, y2 + 1, 12.5, 17)], d=0.5, soft=0.15, extra='keepout="eyes"'))
    b.append(wash("#160c09", [ellipse(x1, y1, 14.5, 15), ellipse(x2, y2, 9.5, 14.5)], d=1.0, wob=0.03, edge=0.3, extra='keepout="eyes" dry="0"'))
    b.append(wash("#241a1b", [path(f"M{nx - 27},{ny - 14} Q{nx - 18},{ny - 29} {nx + 4},{ny - 28} Q{nx + 23},{ny - 27} {nx + 23},{ny - 10} "
                                   f"Q{nx + 22},{ny + 12} {nx + 6},{ny + 24} Q{nx - 14},{ny + 20} {nx - 25},{ny + 4} Q{nx - 30},{ny - 4} {nx - 27},{ny - 14} Z")],
                  d=0.93, wob=0.04, extra='dry="0"'))
    b.append(wash(BLUSH, [ellipse(x1 - 14, y1 + 46, 14, 8)], d=0.35, soft=0.5))
    mx, my = G(570, 500)
    b.append(solid(ink(INKC, [path(f"M{nx + 5},{ny + 24} L{mx + 4},{my - 4} M{mx - 46},{my + 2} Q{mx - 20},{my + 14} {mx + 4},{my - 4} Q{mx + 14},{my + 8} {mx + 24},{my - 2}")],
                       d=0.75, w=2.6, wob=0.04)))
    # ball, splashes
    bx, by = ball
    b.append(wash("#d3de45", [circle(bx, by, R)], d=0.88, wob=0.08, edge=1.1))
    b.append(solid(ink("#f7f8ea", [path(f"M{bx - 15},{by - 13} Q{bx + 2},{by - 2} {bx + 1},{by + 20}")], d=0.0, w=3)))
    b.append(ink("#5b9bc8", [path(f"M{bx - 26},{by - 24} l-8,-10 M{bx},{by - 32} l0,-12 M{bx + 26},{by - 24} l8,-10")], d=0.6, w=2.6, wob=0.2))
    return svg(W, H, "".join(b))


if __name__ == "__main__":
    p = os.path.join(HERE, "svg", "sb_ag_cali_paddle.svg")
    with open(p, "w") as f:
        f.write(cali_paddle(sys.argv[1]))
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "png", "sb_ag_cali_paddle.png")
    watercolor.render(p, out, int(os.environ.get("WIDTH", 1200)), seed=5)
    print("ok", out)
