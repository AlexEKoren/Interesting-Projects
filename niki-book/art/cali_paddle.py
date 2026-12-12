"""August: Cali paddling after her ball. Shapes are hand-traced from her real proportions, painted as flat storybook washes.

Run from niki-book/:  [WIDTH=700] python3 art/cali_paddle.py [out.png]
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import HERE, stroke, solid, wash, ink, path, ellipse, circle, svg, watercolor, BLUSH, INKC  # noqa: E402

W, H, WL = 660, 480, 330
LIGHT, COAT, DEEP, EAR, EAR_D = "#e2bd94", "#ae7446", "#7a482b", "#694432", "#40261c"
CALM = 'hue="0.15" uneven="0.5" dry="0"'
SC = 0.52
T = lambda x, y: (SC * x + 200, SC * y - 29)      # traced head coordinates -> viewBox


def curve(pts, n=800, closed=True):
    d = np.array([T(*p) for p in pts], float)
    if not closed:
        d = np.vstack([2 * d[0] - d[1], d, 2 * d[-1] - d[-2]])
        t = np.linspace(1, len(d) - 2 - 1e-6, n)
    else:
        t = np.linspace(0, len(d), n, endpoint=False)
    i = t.astype(int)
    f = (t - i)[:, None]
    p0, p1, p2, p3 = (d[(i + k) % len(d)] for k in (-1, 0, 1, 2))
    return 0.5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)


def shaggy(pts, step=20, out=5, fall=(0, 6), seed=1):
    """Closed clockwise outline whose edge breaks into soft pointed locks of hair, all falling the same way."""
    rg = np.random.default_rng(seed)
    c = curve(pts)
    s = np.concatenate([[0], np.cumsum(np.hypot(*(np.roll(c, -1, 0) - c).T))])
    c1 = np.vstack([c, c[:1]])
    at = lambda u: np.array([np.interp(u % s[-1], s, c1[:, k]) for k in (0, 1)])
    u = [0.0]
    while u[-1] < s[-1] - step * 1.2:
        u.append(u[-1] + step * rg.uniform(0.75, 1.3))
    u.append(s[-1])
    fall = np.array(fall, float)
    d = "M%.1f,%.1f" % tuple(at(0))
    for a, b in zip(u, u[1:]):
        p, q = at(a), at(b)
        t = (q - p) / (np.hypot(*(q - p)) + 1e-6)
        n = np.array([t[1], -t[0]])
        k = rg.uniform(0.7, 1.25)
        tip = (q if t @ fall > 0 else p) + (n * out + fall) * k
        m = (p + q) / 2 + n * out * 0.8
        if t @ fall > 0:
            d += " Q%.1f,%.1f %.1f,%.1f Q%.1f,%.1f %.1f,%.1f" % (*m, *tip, *(q + (tip - q) * 0.35 - t * 1.5), *q)
        else:
            d += " Q%.1f,%.1f %.1f,%.1f Q%.1f,%.1f %.1f,%.1f" % (*(p + (tip - p) * 0.35 + t * 1.5), *tip, *m, *q)
    return d + " Z"


def line(pts):
    c = curve(pts, 40, closed=False)
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in c)


def lock(pts, w):
    """A tapered lock of hair along a curve."""
    c = curve(pts, 30, closed=False)
    t = np.gradient(c, axis=0)
    n = np.stack([-t[:, 1], t[:, 0]], 1) / np.hypot(*t.T)[:, None]
    r = w * np.sin(np.linspace(0.25, np.pi, 30))[:, None] ** 0.8
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in np.vstack([c + n * r, (c - n * r)[::-1]])) + " Z"


# ---- her outline: fringe parted in the middle, broad cheeks, a beard wider than the skull
HEAD = [(256, 330), (276, 250), (330, 186), (400, 146), (455, 132), (510, 142), (552, 146), (596, 134), (652, 138), (708, 176), (748, 246),
        (770, 330), (786, 420), (808, 510), (812, 610), (770, 700), (640, 750), (480, 755), (340, 730), (262, 670), (236, 580), (246, 450)]
NEAR = [(284, 286), (292, 350), (276, 440), (256, 540), (246, 640), (240, 720), (180, 740), (90, 730), (36, 690), (20, 610), (40, 520),
        (88, 430), (150, 350), (220, 298)]
FAR = [(740, 300), (790, 350), (830, 440), (852, 540), (850, 650), (820, 730), (770, 720), (770, 560)]


def combed(n, seed):
    """Locks combed the way hers grow: a fan up the brow, then sweeping out and down over the moustache."""
    rg = np.random.default_rng(seed)
    out = []
    for k in range(n):
        a = k / (n - 1)
        if a < 0.36:                     # fan between the eyes
            v = a / 0.36
            g = np.radians(-176 + 158 * v + rg.uniform(-5, 5))
            up = np.sin(np.pi * v) ** 2          # long up the brow, shorter out under the eyes
            p0 = np.array([640, 432]) + rg.uniform(4, 46 + 60 * up) * np.array([np.cos(g), 0.8 * np.sin(g)])
            ln = rg.uniform(70, 100) * (0.8 + 1.0 * up)
            bend = 0.35 * np.cos(g)
            q = p0 + ln * 0.5 * np.array([np.cos(g), np.sin(g)])
            out.append([p0, q, q + ln * 0.5 * np.array([np.cos(g + bend), np.sin(g + bend)])])
        elif a < 0.80:                   # near side of the moustache: out from the nose, then falling
            u = (a - 0.36) / 0.44
            g0 = np.radians(196 - 62 * u + rg.uniform(-5, 5))
            st = np.array([618, 470]) + rg.uniform(70, 250) * np.array([np.cos(g0), 0.8 * np.sin(g0)])
            drop = np.clip((600 - st[0]) / 330, 0, 1)
            g = g0 - np.radians(10 + 40 * drop)
            ln = rg.uniform(100, 170)
            q = st + ln * 0.5 * np.array([np.cos(g), np.sin(g)])
            out.append([st, q, q + ln * 0.5 * np.array([np.cos(g - 0.45), np.sin(g - 0.45)])])
        elif a < 0.90:                   # far side
            u = (a - 0.80) / 0.10
            st = np.array([738 + 8 * u, 420 + 130 * u])
            out.append([st, st + (24, 40), st + (28, 100)])
        else:                            # chin
            u = (a - 0.90) / 0.10
            if rg.random() < 0.4:
                continue
            st = np.array([540 + 190 * u, 662 - 14 * u + rg.uniform(-10, 22)])
            out.append([st, st + (-14 + 22 * u, 34), st + (-40 + 64 * u, 84)])
    return out


def cali_paddle():
    ws = [(x, WL + 2 + 4.5 * np.sin(x / 19.0) + 2 * np.sin(x / 7.3)) for x in range(0, W + 1, 6)]
    above = path("M0,0 " + " ".join(f"L{x},{y:.1f}" for x, y in ws) + f" L{W},0 Z")
    clip = lambda s: f'<clipPath id="c">{above}</clipPath><g clip-path="url(#c)">{s}</g>'
    head_d = shaggy(HEAD, 21, 7, (1, 8))
    head, near, far = path(head_d), path(shaggy(NEAR, 18, 3, (-3, 8), 2)), path(shaggy(FAR, 18, 3, (3, 8), 3))
    U = lambda x, y: ((x - 200) / SC, (y + 29) / SC)
    tail = path(shaggy([U(*p) for p in ((122, 340), (84, 312), (52, 286), (36, 246), (44, 206), (74, 182), (104, 186), (96, 214), (112, 240),
                                        (116, 268), (140, 292), (176, 340))], 17, 4, (-3, 6), 6))
    back = path(f"M330,{WL + 12} L330,262 Q240,266 180,288 Q136,304 112,{WL + 12} Z")
    inhead = lambda s: f'<clipPath id="h">{head}</clipPath><g clip-path="url(#h)">{clip(s)}</g>'
    bx, by, R = 612, WL + 34, 22
    rip = " ".join(f"M{x},{WL + dy} q{w / 2},-7 {w},0" for x, dy, w in
                   ((40, 36, 62), (150, 62, 54), (250, 36, 60), (372, 62, 64), (462, 36, 50), (90, 92, 60), (300, 98, 70), (500, 92, 52),
                    (bx - 50, 46, 22), (bx + 26, 46, 16)))
    (x1, y1), (x2, y2), (nx, ny) = T(420, 338), T(690, 328), T(652, 496)
    # pale locks: the blaze fanning up from the nose, brows, and the sweep of the moustache
    rg = np.random.default_rng(9)
    pale = "".join(path(lock(q, rg.uniform(2.0, 4.0))) for q in combed(86, 4))
    dark = "".join(path(lock(q, rg.uniform(1.2, 2.4))) for q in combed(44, 12)[16:])
    def eye(cx, cy, w, h):
        q = lambda x, y: f"{cx + w * x:.1f},{cy + h * y:.1f}"
        return f"M{q(-1, .1)} Q{q(-.8, -.95)} {q(.1, -.95)} Q{q(1, -.85)} {q(.97, .15)} Q{q(.75, 1)} {q(0, 1)} Q{q(-.85, .9)} {q(-1, .1)} Z"

    eyes = eye(x1, y1, 21, 21), eye(x2, y2, 15.5, 21)
    Z = lambda x, y: f"{nx + 1.24 * x:.1f},{ny + 1.16 * y:.1f}"
    nose = (f"M{Z(-36, -12)} Q{Z(-32, -35)} {Z(0, -36)} Q{Z(32, -35)} {Z(37, -10)} Q{Z(38, 14)} {Z(18, 28)} Q{Z(6, 40)} {Z(-8, 34)} "
            f"Q{Z(-34, 18)} {Z(-36, -12)} Z")
    b = [f'<g reserve="eyes">{circle(x1 - 6, y1 - 8, 5.4)}{circle(x1 + 7, y1 + 9, 2.2)}{circle(x2 - 4, y2 - 8, 4.4)}{circle(x2 + 5, y2 + 9, 1.8)}{path(f"M{nx - 22},{ny - 27} q18,-10 38,-3 q-18,0 -37,10 Z")}</g>',
         f'<g reserve="head">{clip(head)}</g>', f'<g reserve="near">{clip(near)}</g>', f'<g reserve="rear">{clip(back + tail + far)}</g>',
         f'<g reserve="ball">{circle(bx, by, R)}</g>', f'<g reserve="rip">{stroke(rip, 3.4)}</g>', f'<g reserve="pale">{pale}</g>']
    water = path(f"M8,{WL + 2} Q50,{WL - 9} 92,{WL} T176,{WL} T260,{WL + 2} T344,{WL} T428,{WL + 2} T512,{WL} T652,{WL} "
                 f"Q662,{WL + 70} 600,{WL + 104} Q330,{WL + 142} 66,{WL + 104} Q0,{WL + 66} 8,{WL + 2} Z")
    b.append(wash("#86c1dc", [water], d=0.62, edge=1.0, wob=0.3, gran=0.25, extra='keepout="head,near,rear,ball,rip"'))
    b.append(wash("#3f86b3", [ellipse(330, WL + 92, 250, 30)], d=0.28, soft=0.6, extra='keepout="rip,ball"'))
    # back, tail, far ear
    b.append(wash(COAT, [clip(back + tail)], d=0.85, edge=0.7, wob=0.1, gran=0.15, extra=f'keepout="head,near" {CALM}'))
    b.append(wash(DEEP, [clip(path(f"M330,{WL + 12} L330,304 Q220,298 124,{WL + 12} Z"))], d=0.4, soft=0.3, extra=f'keepout="head,near" {CALM}'))
    b.append(wash(EAR, [clip(far)], d=0.9, edge=0.7, wob=0.1, gran=0.15, extra=f'keepout="head" {CALM}'))
    # face: pale all over, then the darker coat either side of the blaze
    k = f'keepout="near,eyes" {CALM}'
    b.append(wash(LIGHT, [clip(head)], d=0.85, edge=0.5, wob=0.1, gran=0.1, extra=k))
    ell = lambda x, y, rx, ry: ellipse(*T(x, y), rx * SC, ry * SC)
    crown = [ell(400, 225, 190, 130), ell(690, 215, 110, 130), ell(290, 430, 80, 190), ell(545, 160, 120, 50)]
    b.append(wash(COAT, [inhead(path(head_d))], d=0.3, edge=0.3, wob=0.1, gran=0.12, extra=f'keepout="near,eyes,pale" {CALM}'))
    b.append(wash(COAT, [inhead("".join(crown))], d=0.75, soft=1.0, wob=0.1, extra=f'keepout="near,eyes,pale" {CALM}'))
    b.append(wash(COAT, [inhead(ell(530, 700, 300, 85))], d=0.6, soft=1.0, wob=0.1, extra=f'keepout="near,pale" {CALM}'))
    # soft shadow: round the eyes and under the lip
    b.append(wash(DEEP, [ellipse(x1 + 1, y1 - 3, 28, 25), ellipse(x2, y2 - 3, 20, 25)], d=0.5, soft=0.35, extra=f'keepout="eyes,near,pale" {CALM}'))
    b.append(wash(DEEP, [inhead(path(lock([(470, 668), (560, 648), (660, 624), (752, 636)], 14)))], d=0.5, soft=0.4, extra=f'keepout="near" {CALM}'))
    b.append(wash(DEEP, [inhead(path(lock([(470, 388), (390, 420), (318, 490), (276, 590)], 20)))], d=0.45, soft=0.6,
                  extra=f'keepout="near,eyes,pale" {CALM}'))
    b.append(wash(DEEP, [inhead(dark)], d=0.42, wob=0.1, extra=f'keepout="near,eyes,pale" {CALM}'))
    # near ear: dark, long, feathered
    b.append(wash(EAR, [clip(near)], d=0.95, edge=0.8, wob=0.1, gran=0.2, extra=CALM))
    b.append(wash(EAR_D, [clip(path(lock(p, w))) for p, w in (([(262, 330), (222, 450), (200, 560), (206, 720)], 13), ([(220, 350), (130, 460), (84, 580), (84, 720)], 12))],
                  d=0.45, soft=0.7, wob=0.1, extra=CALM))
    b.append(solid(ink(EAR_D, [clip(path(" ".join(line(p) for p in ([(240, 320), (170, 420), (136, 540), (140, 690)], [(278, 360), (258, 480), (244, 600), (238, 700)],
                                                                    [(170, 360), (90, 470), (54, 580), (50, 670)]))))], d=0.6, w=2.2, wob=0.15)))
    # loose brush lines following the way her hair falls
    hair = ([(530, 150), (470, 176), (410, 232)], [(500, 144), (410, 172), (340, 244)], [(560, 152), (548, 186), (524, 222)],
            [(590, 146), (640, 172), (690, 226)], [(318, 330), (296, 420), (290, 500)], [(350, 400), (326, 470), (310, 530)])
    b.append(solid(ink(DEEP, [inhead(path(" ".join(line(p) for p in hair)))], d=0.6, w=2.2, wob=0.15).replace("<g ", '<g keepout="near" ', 1)))
    b.append(solid(ink(DEEP, [path("M60,226 q6,-9 16,-6 M62,258 q8,-8 18,-3 M90,284 q8,-7 17,0 M182,304 q9,-7 18,0")], d=0.55, w=2.2, wob=0.15)))
    # eyes looking up, big nose, quiet closed mouth
    b.append(wash("#1f1310", [path(e) for e in eyes], d=1.0, wob=0.04, edge=0.2, extra=f'keepout="eyes" {CALM}'))
    b.append(wash("#3a2a28", [path(nose)], d=1.0, wob=0.04, edge=0.4, extra=f'keepout="eyes" {CALM}'))
    b.append(wash("#120b0b", [ellipse(nx - 21, ny + 4, 11, 8), ellipse(nx + 23, ny + 3, 9, 8)], d=0.85, soft=0.15, extra=CALM))
    b.append(wash(BLUSH, [ellipse(*T(362, 440), 15, 9)], d=0.45, soft=0.5, extra=CALM))
    b.append(solid(ink(INKC, [path(f"M{nx + 2},{ny + 38} L{nx + 3},{ny + 53} " + line([(540, 616), (566, 630), (606, 631), (638, 618), (657, 600), (680, 616), (708, 618), (730, 602)]))],
                       d=0.85, w=3, wob=0.06)))
    b.append(wash("#d3de45", [circle(bx, by, R)], d=0.88, wob=0.08, edge=1.1, extra='dry="0"'))
    b.append(solid(ink("#8f9a2a", [path(f"M{bx - 15},{by - 14} Q{bx + 2},{by - 2} {bx - 1},{by + 20}")], d=0.6, w=2.4)))
    return svg(W, H, "".join(b))


if __name__ == "__main__":
    p = os.path.join(HERE, "svg", "sb_ag_cali_paddle.svg")
    with open(p, "w") as f:
        f.write(cali_paddle())
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "png", "sb_ag_cali_paddle.png")
    watercolor.render(p, out, int(os.environ.get("WIDTH", 1200)), seed=5)
    print("ok", out)
