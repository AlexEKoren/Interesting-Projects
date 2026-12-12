"""August: Cali paddling after her ball, three-quarter view, in the book's flat storybook style.

Run from niki-book/:  [WIDTH=700] python3 art/cali_paddle.py [out.png]
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import HERE, stroke, solid, wash, ink, path, ellipse, circle, svg, watercolor, BLUSH, INKC  # noqa: E402

W, H, WL = 660, 480, 330
COAT, COAT_SH, MUZZLE, EAR, EAR_D = "#c27c4c", "#95552f", "#d9a06a", "#7d472e", "#4f2b1e"
CALM = 'hue="0.15" uneven="0.5" dry="0"'


def curve(pts, n=600):
    d = np.array(pts, float)
    t = np.linspace(0, len(d), n, endpoint=False)
    i = t.astype(int)
    f = (t - i)[:, None]
    p0, p1, p2, p3 = (d[(i + k) % len(d)] for k in (-1, 0, 1, 2))
    return 0.5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)


def fluffy(pts, step=20, bump=4.5):
    """Closed clockwise outline made of soft scallops, like the curls on the other dogs."""
    c = curve(pts)
    seg = np.hypot(*(np.roll(c, -1, 0) - c).T)
    s = np.concatenate([[0], np.cumsum(seg)])
    n = max(6, int(round(s[-1] / step)))
    at = lambda u: np.array([np.interp(u, s, np.append(c[:, k], c[0, k])) for k in (0, 1)])
    p = [at(s[-1] * k / n) for k in range(n)]
    d = f"M{p[0][0]:.1f},{p[0][1]:.1f}"
    for k in range(n):
        a, b = p[k], p[(k + 1) % n]
        t = (b - a) / (np.hypot(*(b - a)) + 1e-6)
        m = at(s[-1] * (k + 0.5) / n) + np.array([t[1], -t[0]]) * bump * 1.6
        d += f" Q{m[0]:.1f},{m[1]:.1f} {b[0]:.1f},{b[1]:.1f}"
    return d + " Z"


HEAD = [(352, 190), (368, 120), (412, 74), (470, 58), (530, 70), (572, 110), (592, 168), (612, 226), (608, 288), (582, 336), (520, 360),
        (440, 360), (382, 336), (354, 268)]
# shaggy moustache, with a fan of pale hair rising between the eyes
SNOUT = ("M498,196 Q520,184 544,186 Q586,186 606,210 Q624,236 617,262 Q628,276 614,290 "
         "Q622,306 604,314 Q602,334 584,344 L446,344 Q440,330 420,336 Q430,318 406,314 Q422,300 404,286 Q428,280 430,258 "
         "Q450,216 498,196 Z")
FAN = ("M478,214 Q484,182 466,152 Q486,164 494,182 Q496,150 484,124 Q504,142 508,172 Q514,142 512,114 Q526,140 522,172 "
       "Q530,154 532,134 Q542,160 532,196 Q506,214 478,214 Z")
NEAR = ("M382,106 Q404,112 406,146 Q416,176 406,208 Q410,240 394,266 Q400,296 382,318 L376,352 L290,352 Q288,334 270,334 Q280,316 262,304 "
        "Q276,292 272,268 Q286,252 286,230 Q302,212 306,186 Q326,166 334,140 Q354,112 382,106 Z")
FAR = [(574, 112), (604, 128), (628, 176), (636, 232), (624, 268), (602, 250), (588, 190)]
TAIL = [(104, 340), (84, 306), (52, 284), (38, 240), (46, 196), (78, 168), (112, 166), (106, 190), (126, 214), (124, 250), (142, 284), (158, 336)]


def cali_paddle():
    ws = [(x, WL + 2 + 4.5 * np.sin(x / 19.0) + 2 * np.sin(x / 7.3)) for x in range(0, W + 1, 6)]
    above = path("M0,0 " + " ".join(f"L{x},{y:.1f}" for x, y in ws) + f" L{W},0 Z")
    clip = lambda s: f'<clipPath id="c">{above}</clipPath><g clip-path="url(#c)">{s}</g>'
    head, far, tail = (path(fluffy(p, s, b)) for p, s, b in ((HEAD, 26, 4), (FAR, 24, 4), (TAIL, 24, 5)))
    snout, near = path(SNOUT), path(NEAR)
    back = path(f"M350,{WL + 12} L350,268 Q250,262 170,288 Q112,304 88,{WL + 12} Z")
    bx, by, R = 626, WL + 14, 22
    rip = " ".join(f"M{x},{WL + dy} q{w / 2},-7 {w},0" for x, dy, w in
                   ((40, 36, 62), (150, 62, 54), (256, 38, 60), (378, 64, 64), (476, 38, 50), (90, 92, 60), (300, 98, 70), (500, 92, 52)))
    ex1, ey1, ex2, ey2, nx, ny = 444, 180, 552, 166, 578, 232
    b = [f'<g reserve="eyes">{circle(ex1 + 5, ey1 - 6, 4.6)}{circle(ex2 + 4, ey2 - 6, 4)}</g>',
         f'<g reserve="head">{clip(head + snout)}</g>', f'<g reserve="snout">{clip(snout)}{path(FAN)}</g>', f'<g reserve="near">{clip(near)}</g>',
         f'<g reserve="rear">{clip(back + tail + far)}</g>', f'<g reserve="ball">{circle(bx, by, R)}</g>',
         f'<g reserve="rip">{stroke(rip, 3.4)}</g>']
    water = path(f"M8,{WL + 2} Q50,{WL - 9} 92,{WL} T176,{WL} T260,{WL + 2} T344,{WL} T428,{WL + 2} T512,{WL} T652,{WL} "
                 f"Q662,{WL + 70} 600,{WL + 104} Q330,{WL + 142} 66,{WL + 104} Q0,{WL + 66} 8,{WL + 2} Z")
    b.append(wash("#86c1dc", [water], d=0.62, edge=1.0, wob=0.3, gran=0.25, extra='keepout="head,near,rear,ball,rip"'))
    b.append(wash("#3f86b3", [ellipse(330, WL + 92, 250, 30)], d=0.28, soft=0.6, extra='keepout="rip"'))
    # body, tail, far ear
    b.append(wash(COAT, [clip(back + tail)], d=0.85, edge=0.8, wob=0.15, gran=0.15, extra=f'keepout="head,near" {CALM}'))
    b.append(wash(COAT_SH, [clip(path(f"M350,{WL + 12} L350,306 Q220,296 110,{WL + 12} Z"))], d=0.4, soft=0.3,
                  extra=f'keepout="head,near" {CALM}'))
    b.append(wash(EAR, [clip(far)], d=0.85, edge=0.8, wob=0.15, gran=0.15, extra=f'keepout="head" {CALM}'))
    # face: one flat coat colour, pale muzzle, two brow patches
    b.append(wash(COAT, [clip(head)], d=0.85, edge=0.8, wob=0.15, gran=0.15, extra=f'keepout="snout,near,eyes" {CALM}'))
    b.append(wash(MUZZLE, [clip(snout), path(FAN)], d=0.75, edge=0.6, wob=0.15, gran=0.1, extra=f'{CALM}'))
    b.append(wash(COAT_SH, [ellipse(438, 156, 32, 26),
                            ellipse(556, 142, 23, 24)],
                  d=0.4, soft=0.5, wob=0.2, extra=f'keepout="snout,near,eyes" {CALM}'))
    # near ear
    b.append(wash(EAR, [clip(near)], d=0.9, edge=0.9, wob=0.15, gran=0.2, extra=CALM))
    b.append(wash(EAR_D, [f'<clipPath id="n">{near}</clipPath><g clip-path="url(#n)">{clip(ellipse(330, 322, 70, 50))}</g>'], d=0.45, soft=0.7, extra=CALM))
    b.append(solid(ink(EAR_D, [path("M356,158 Q340,188 332,216 Q318,240 310,272 Q306,290 298,304 M378,168 Q368,204 356,232 Q352,262 340,284 Q338,300 330,314 M392,206 Q388,236 378,256 Q378,278 366,300")], d=0.6, w=2.6, wob=0.2)))
    # a few curls, the same marks used on Sundae
    b.append(solid(ink(COAT_SH, [path("M446,84 q9,-9 18,0 M488,92 q9,-9 18,0 M420,108 q8,-8 16,0 "
                                      "M172,304 q8,-8 17,0 M214,292 q8,-8 17,0 M252,304 q8,-8 17,0 "
                                      "M62,214 q8,-8 16,0 M84,240 q8,-8 16,0 M66,264 q8,-8 16,0")], d=0.75, w=2.5, wob=0.15)))
    b.append(solid(ink("#9a5c34", [path("M470,236 Q448,262 444,296 M494,252 Q474,278 468,312 M526,272 Q508,290 500,318")], d=0.6, w=2.6, wob=0.2)))
    # face kit: dot eyes, cheeks, nose, smile
    b.append(wash("#2a1f1c", [ellipse(ex1, ey1, 14, 16), ellipse(ex2, ey2, 12, 15)], d=1.0, wob=0.05, edge=0.3,
                  extra=f'keepout="eyes" {CALM}'))
    b.append(wash(BLUSH, [ellipse(424, 224, 16, 10)], d=0.5, soft=0.45, extra='dry="0"'))
    b.append(wash("#2f2322", [path(f"M{nx - 31},{ny - 9} Q{nx - 25},{ny - 25} {nx + 2},{ny - 25} Q{nx + 28},{ny - 25} {nx + 30},{ny - 7} "
                                   f"Q{nx + 25},{ny + 17} {nx + 2},{ny + 21} Q{nx - 23},{ny + 17} {nx - 31},{ny - 9} Z")],
                  d=1.0, wob=0.06, edge=0.3, extra=CALM))
    b.append(solid(ink(INKC, [path(f"M{nx + 1},{ny + 21} L{nx - 1},{ny + 36} M{nx - 42},{ny + 34} Q{nx - 24},{ny + 56} {nx - 1},{ny + 36} "
                                   f"Q{nx + 12},{ny + 52} {nx + 25},{ny + 36}")], d=0.85, w=3.2, wob=0.06)))
    # ball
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
