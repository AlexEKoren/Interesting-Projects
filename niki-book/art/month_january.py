"""January: one side beach, one side cold.

The left page is a single warm beach; the right page is the snowy city, with a plane heading back to the sun.
Run from niki-book/:  python3 art/month_january.py [key ...]
"""
import math
import os
import random
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, stroke, solid, wash, ink, path, ellipse, circle, svg, watercolor
from storybook import INKC, PEACH, SKY, BUTTER, SKIN
from fill_a import palm, snowflake, blob  # noqa: E402

W, H = 1536, 440
GUT = 768


def rect(x0, y0, x1, y1):
    return path(f"M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z")


def star(cx, cy, r):
    pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36)
        rr = r if k % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return path("M" + " L".join(pts) + " Z")


def grp(t, *shapes):
    return f'<g transform="{t}">{"".join(shapes)}</g>'


def jan_beach():
    """Left page: one warm beach holding both trips, Mexico (swim, raccoon standoff) and the Florida one (hotel, the run)."""
    W = 768
    b = []
    D = 'dry="0"'
    flags = ((250, 40), (300, 50), (350, 57), (400, 61), (450, 62), (500, 60), (550, 55), (600, 47), (650, 37))
    # ------------------------------------------------ shapes other layers must leave room for
    px, py = 520, 352                                             # the palapa
    roof = path(f"M{px - 66},{py - 44} Q{px - 30},{py - 70} {px},{py - 102} Q{px + 30},{py - 70} {px + 66},{py - 44} "
                f"Q{px},{py - 34} {px - 66},{py - 44} Z")
    HT = "translate(128 328) scale(1.12) translate(-1380 -316)"   # the big hotel
    G = lambda *q: grp(HT, *q)
    hotel = G(rect(1300, 250, 1460, 316), rect(1312, 212, 1350, 250), rect(1410, 212, 1448, 250))
    roofs = G(path("M1306,214 L1331,186 L1356,214 Z"), path("M1404,214 L1429,186 L1454,214 Z"), path("M1294,252 L1466,252 L1456,243 L1304,243 Z"))
    sail = path("M668,252 L668,206 L700,248 Z M662,250 L662,216 L642,250 Z")
    hull = path("M634,254 L710,254 L698,266 L646,266 Z")
    sx, sy = 372, 284                                             # the swimmer
    swim = [circle(sx, sy, 16), stroke(f"M{sx - 20},{sy + 4} Q{sx - 34},{sy - 12} {sx - 32},{sy - 34}", 7), circle(sx - 32, sy - 37, 5)]
    waves = " ".join(f"M{x},{y} q12,-7 24,0 q12,7 24,0" for x, y in
                     ((270, 262), (266, 300), (430, 262), (440, 304), (560, 280), (600, 304), (690, 288), (10, 270), (320, 322)))
    palms = [palm(244, 346, 104, 0.12, 0.8)]
    trunk = path("M4,150 L33,150 L34,376 L3,376 Z")            # the big margin palm stands in front of everything here
    b.append(f'<g reserve="waves">{stroke(waves, 3.4)}</g>')
    b.append(f'<g reserve="swim">{"".join(swim)}</g><g reserve="things">{roof}{hotel}{roofs}{sail}{hull}{trunk}</g><g reserve="roofs">{roofs}</g>')

    # ------------------------------------------------ one sky, warm in the west and morning blue in the east, one sun
    b.append(wash(BUTTER, [blob(330, 160, 330, 150, seed=2, amp=0.1)], d=0.36, soft=0.65, wob=0.5, extra='keepout="things"'))
    b.append(wash(PEACH, [blob(500, 200, 230, 110, seed=5, amp=0.1)], d=0.24, soft=0.65, wob=0.5, extra='keepout="things"'))
    b.append(wash("#f7d779", [circle(330, 158, 62)], d=0.28, soft=0.6, extra=D))
    b.append(wash("#f2b04a", [circle(330, 158, 36)], d=0.78, wob=0.2, edge=1.2, extra=D))
    b.append(solid(ink("#6b6f80", [path("M560,168 q8,-8 16,0 q8,-8 16,0 M606,146 q6,-6 12,0 q6,-6 12,0 M232,176 q7,-7 14,0 q7,-7 14,0")], d=0.5, w=2.2, wob=0.15)))
    # papel picado strung over the Mexican beach
    b.append(solid(ink("#8a6a5a", [path("M226,40 Q450,76 676,34")], d=0.55, w=1.6, wob=0.1)))
    cols = ("#e5508a", "#f2a23c", "#46b0a8", "#8a6fc8", "#e9603c", "#5aa0d8", "#f2cf3c", "#e5508a", "#46b0a8")
    for (x, y), c in zip(flags, cols):
        flag = path(f"M{x - 13},{y} L{x + 13},{y} L{x + 13},{y + 26} L{x + 9},{y + 30} L{x + 4},{y + 26} L{x},{y + 30} "
                    f"L{x - 4},{y + 26} L{x - 9},{y + 30} L{x - 13},{y + 26} Z")
        cut = [circle(x, y + 10, 3.2), path(f"M{x - 8},{y + 18} L{x - 4},{y + 14} L{x},{y + 18} L{x + 4},{y + 14} L{x + 8},{y + 18} "
                                            f"L{x + 4},{y + 22} L{x},{y + 18} L{x - 4},{y + 22} Z")]
        b.append(f'<g reserve="cut{x}">{"".join(cut)}</g>')
        b.append(wash(c, [flag], d=0.8, wob=0.1, extra=f'keepout="cut{x}" dry="0"'))
    # ------------------------------------------------ one sea, one long strip of sand
    sea = "M0,240 Q220,232 480,238 Q640,234 738,242 Q756,270 744,312 Q640,330 520,318 Q400,312 260,334 Q120,342 0,336 Z"
    b.append(wash("#7cc0c6", [path(sea)], d=0.62, edge=1.1, wob=0.35, gran=0.25, extra='keepout="waves,swim,things" dry="0"'))
    b.append(wash("#4f9fb0", [path("M0,242 Q300,234 736,244 Q742,252 744,262 Q300,250 0,260 Z")],
                  d=0.35, soft=0.4, wob=0.3, extra='keepout="swim,things,waves"'))
    sand = "M0,344 Q120,350 260,342 Q400,322 520,328 Q640,340 742,322 Q764,360 752,402 Q744,430 730,440 L0,440 Z"
    b.append(wash("#efd6a2", [path(sand)], d=0.55, edge=0.8, wob=0.35, gran=0.2, extra='keepout="things" dry="0"'))
    b.append(wash("#dcb87c", [blob(230, 418, 190, 12, seed=4), blob(560, 420, 150, 12, seed=6)], d=0.25, soft=0.6, wob=0.4))

    # ------------------------------------------------ Mexico: sailboat, swimmer, agaves, palapa, the snack bag
    b.append(wash("#f4ead8", [sail], d=0.5, edge=1.8, wob=0.1, extra=D))
    b.append(wash("#c0603c", [hull], d=0.8, wob=0.1, extra=D))
    b.append(solid(ink("#6b5248", [path("M665,202 L665,254")], d=0.7, w=2, wob=0.05)))
    b.append(wash(SKIN, swim, d=0.75, wob=0.1, extra=D))
    b.append(wash("#e9877a", [path(f"M{sx - 16},{sy - 2} Q{sx - 15},{sy - 19} {sx},{sy - 18} Q{sx + 15},{sy - 19} {sx + 16},{sy - 2} "
                                   f"Q{sx},{sy - 9} {sx - 16},{sy - 2} Z")], d=0.85, wob=0.1, extra=D))
    b.append(wash("#2a1f1c", [circle(sx - 5, sy + 2, 2.1), circle(sx + 5, sy + 2, 2.1)], d=1.0, wob=0.0, extra=D))
    b.append(wash(BLUSH, [ellipse(sx - 10, sy + 7, 3.5, 2), ellipse(sx + 10, sy + 7, 3.5, 2)], d=0.5, soft=0.3, extra=D))
    b.append(solid(ink(INKC, [path(f"M{sx - 4},{sy + 7} q4,4 8,0")], d=0.8, w=1.6, wob=0.02)))
    b.append(solid(ink("#4f9fb0", [path(f"M{sx - 32},{sy + 17} q10,-6 20,0 q10,6 20,0 q10,-6 20,0 q10,6 20,0")], d=0.6, w=2.4, wob=0.15)))
    b.append(wash("#9aa3b8", [ellipse(px, py + 10, 66, 9)], d=0.3, soft=0.5))
    b.append(wash("#8a6a4a", [stroke(f"M{px},{py - 42} L{px},{py + 10}", 5)], d=0.8, wob=0.1, extra=D))
    b.append(wash("#c79a52", [roof], d=0.9, wob=0.2, gran=0.35, extra=D))
    fringe = " ".join(f"M{x},{py - 40 - (1 - ((x - px) / 66) ** 2) * 4:.1f} l{(x - px) * 0.03:.1f},12" for x in range(px - 62, px + 64, 7))
    b.append(solid(ink("#9a7440", [path(fringe), path(f"M{px - 44},{py - 52} Q{px},{py - 64} {px + 44},{py - 52} M{px - 24},{py - 72} Q{px},{py - 80} {px + 24},{py - 72}")],
                       d=0.55, w=1.9, wob=0.15)))
    b.append(wash("#e9877a", [path(f"M{px - 62},{py + 18} L{px - 8},{py + 12} L{px - 4},{py + 28} L{px - 58},{py + 34} Z")], d=0.6, wob=0.15, extra=D))
    b.append(wash("#7fb3cf", [path(f"M{px + 4},{py + 14} L{px + 58},{py + 18} L{px + 56},{py + 34} L{px + 2},{py + 30} Z")], d=0.6, wob=0.15, extra=D))
    bx, by = 690, 396
    b.append(wash("#9aa3b8", [ellipse(bx - 30, by + 20, 66, 6)], d=0.35, soft=0.4))
    b.append(wash("#f2a23c", [path(f"M{bx - 20},{by + 16} L{bx - 16},{by - 14} L{bx + 16},{by - 14} L{bx + 20},{by + 16} Z")], d=0.75, wob=0.1, extra=D))
    b.append(wash("#46b0a8", [rect(bx - 18, by - 6, bx + 18, by - 1), rect(bx - 19, by + 5, bx + 19, by + 10)], d=0.7, wob=0.05, extra=D))
    b.append(solid(ink("#8a6a4a", [path(f"M{bx - 10},{by - 14} Q{bx},{by - 32} {bx + 10},{by - 14}")], d=0.7, w=2.2, wob=0.1)))
    b.append(wash("#f2cf5b", [circle(bx - 28, by + 14, 4), circle(bx - 36, by + 18, 3.5), circle(bx - 24, by + 20, 3)], d=0.8, wob=0.1, extra=D))

    # ------------------------------------------------ the hotel and the morning run
    b.append(wash("#9aa3b8", [ellipse(128, 331, 108, 7)], d=0.3, soft=0.4))
    b.append(wash("#f4e2c4", [hotel], d=0.65, edge=1.2, wob=0.15, extra='keepout="roofs" dry="0"'))
    b.append(wash("#c9714a", [roofs], d=0.8, wob=0.12, extra=D))
    arch = lambda x, y: path(f"M{x},{y + 10} L{x},{y + 3} Q{x + 4},{y - 2} {x + 8},{y + 3} L{x + 8},{y + 10} Z")
    wins = [arch(x, y) for y in (261, 279) for x in range(1311, 1452, 18)] + [arch(1327, 222), arch(1425, 222)]
    b.append(wash("#8aa6bd", [G(*wins)], d=0.65, wob=0.06, extra=D))
    b.append(wash("#a8613a", [G(path("M1373,316 L1373,303 Q1380,294 1387,303 L1387,316 Z"))], d=0.75, wob=0.06, extra=D))
    for (tr, fr), (x, y, s) in zip(palms, ((244, 346, 0.8),)):
        b.append(wash("#9aa3b8", [ellipse(x, y + 4, 28 * s, 5)], d=0.3, soft=0.4))
        b.append(wash("#a7784e", tr, d=0.75, wob=0.2, extra=D))
        b.append(wash("#5f9a5c", fr, d=0.8, wob=0.25, gran=0.2, extra=D))
    prints = []
    for i in range(30):
        t = i / 29
        prints.append(ellipse(round(40 + t * 330, 1), round(394 - 10 * math.sin(t * math.pi * 2.2) + (5 if i % 2 else -5), 1), 6.2, 3))
    b.append(wash("#a28a74", prints, d=0.55, wob=0.05, extra=D))
    return svg(W, H, "".join(b))


def jan_winter():
    """Right page: the snowy city at dusk, with the wrong J train, the dinner party in the lit window, and a snowman."""
    rnd = random.Random(5)
    W = 768
    b = []
    D = 'dry="0"'
    train = path("M112,262 L112,222 Q112,206 128,206 L330,206 Q346,206 346,222 L346,262 Z")
    track = rect(24, 262, 800, 274)
    win = rect(452, 158, 566, 250)
    tw = (132, 172, 212, 252)
    snow = [circle(rnd.randint(40, 768), rnd.randint(16, 330), round(rnd.uniform(2, 4.6), 1)) for _ in range(90)]
    ground = path("M22,340 Q160,322 330,334 Q520,346 800,322 L800,440 L30,440 Q8,390 22,340 Z")
    mx, my = 640, 396                                             # the snowman
    man = [circle(mx, my, 34), circle(mx, my - 48, 25), circle(mx, my - 84, 18)]
    b.append(f'<g reserve="snow">{"".join(snow)}</g><g reserve="train">{train}{track}</g><g reserve="win">{win}</g>'
             f'<g reserve="twin">{"".join(rect(x, 219, x + 28, 240) for x in tw)}</g><g reserve="ground">{ground}</g><g reserve="man">{"".join(man)}</g>')
    b.append(wash("#b9c0e4", [blob(420, 180, 390, 170, seed=8, amp=0.08)], d=0.5, soft=0.5, wob=0.4, extra='keepout="snow,train,win,man"'))
    b.append(wash("#8f9ad0", [blob(470, 110, 300, 80, seed=11, amp=0.12)], d=0.3, soft=0.6, wob=0.5, extra='keepout="snow,train,win"'))
    bld = [(36, 186, 106, "#b98a7a"), (104, 146, 190, "#8f9cc0"), (188, 172, 266, "#c79a86"), (264, 112, 350, "#8f9cc0"), (348, 160, 424, "#b98a7a"),
           (420, 132, 600, "#c49283"), (598, 168, 676, "#8f9cc0"), (674, 138, 800, "#c79a86")]
    for x0, top, x1, col in bld:
        b.append(wash(col, [rect(x0, top, x1, 344)], d=0.66, edge=1.0, wob=0.2, gran=0.2, extra='keepout="train,win,ground,man,snow" dry="0"'))
    b.append(wash("#8d7b78", [rect(300, 92, 326, 108), path("M296,92 L330,92 L313,74 Z"), rect(206, 154, 216, 170), rect(716, 120, 728, 136)], d=0.65, wob=0.12, extra=D))
    b.append(wash("#eef2f8", [rect(x0 - 3, top - 7, x1 + 3, top + 3) for x0, top, x1, _ in bld], d=0.35, wob=0.2, edge=1.5, extra=D))
    lit = [rect(x, y, x + 12, y + 16) for x0, top, x1, _ in bld for y in range(top + 18, 322, 31) for x in range(x0 + 13, min(x1, 768) - 14, 23)
           if not (430 <= x <= 572 and 136 <= y <= 254) and not 190 <= y <= 278 and rnd.random() < 0.85]
    b.append(wash("#f3cf72", lit, d=0.8, wob=0.08, extra='keepout="ground,man" dry="0"'))
    # the dinner party
    b.append(wash("#f8d985", [win], d=0.55, edge=1.2, wob=0.08, extra=D))
    b.append(wash("#e9877a", [circle(x, 178, 3.2) for x in (466, 484, 502, 520, 538, 554)], d=0.85, wob=0.05, extra=D))
    for x, c in ((476, "#c9714a"), (508, "#6f9c88"), (542, "#6f86b8")):
        b.append(wash(c, [path(f"M{x - 12},230 Q{x - 11},211 {x},210 Q{x + 11},211 {x + 12},230 Z")], d=0.85, wob=0.05, extra=D))
        b.append(wash(SKIN, [circle(x, 201, 8.5)], d=0.85, wob=0.04, extra=D))
        b.append(wash("#2a1f1c", [circle(x - 3, 201, 1.2), circle(x + 3, 201, 1.2)], d=1.0, wob=0.0, extra=D))
    b.append(wash("#a8613a", [rect(460, 228, 560, 236)], d=0.88, wob=0.05, extra=D))
    b.append(wash("#f4f1ea", [rect(490, 216, 494, 228), rect(524, 216, 528, 228)], d=0.5, wob=0.03, extra=D))
    b.append(wash("#f08a3c", [ellipse(492, 211, 2.4, 5), ellipse(526, 211, 2.4, 5)], d=0.9, wob=0.02, extra=D))
    b.append(solid(ink("#7a4a32", [win, path("M454,172 Q482,184 509,172 Q536,184 564,172")], d=0.65, w=2.8, wob=0.06)))
    # the J train along the elevated track
    b.append(wash("#6c6f7e", [track] + [rect(x, 274, x + 10, 346) for x in (66, 186, 306, 426, 546, 706)], d=0.8, wob=0.1, extra='keepout="ground,man" dry="0"'))
    b.append(wash("#9aa6ba", [train], d=0.78, edge=1.1, wob=0.08, extra='keepout="twin" dry="0"'))
    b.append(wash("#f8e3a4", [rect(x, 219, x + 28, 240) for x in tw], d=0.6, wob=0.05, extra=D))
    b.append(wash("#d4704a", [rect(112, 247, 346, 254)], d=0.9, wob=0.05, extra=D))
    b.append('<g reserve="jay"><path d="M320,221 L320,233 Q319,239 311,236" fill="none" stroke="#000" stroke-width="3.2" stroke-linecap="round"/></g>')
    b.append(wash("#9b5a33", [circle(316, 229, 13)], d=0.95, wob=0.04, extra='keepout="jay" dry="0"'))
    b.append(wash("#3e3e4a", [circle(x, 262, 6.5) for x in (140, 162, 296, 318)], d=0.9, wob=0.05, extra=D))
    b.append(solid(ink("#b7bdc9", [path("M60,218 L98,218 M50,232 L98,232 M66,246 L98,246")], d=0.7, w=2.6, wob=0.15)))
    # snow on the ground, little pines, the snowman
    b.append(wash("#c7d4e6", [ground], d=0.36, edge=1.0, wob=0.3, extra='keepout="man" dry="0"'))
    b.append(wash("#b3c3de", [blob(220, 408, 150, 16, seed=4), blob(560, 420, 170, 12, seed=6)], d=0.35, soft=0.6, wob=0.4, extra='keepout="man"'))
    pines = [(84, 384, 1.1), (126, 400, 0.8), (392, 372, 0.9), (730, 392, 1.25)]
    b.append(wash("#5f9a7c", [path(f"M{x},{y - 60 * k} L{x + 14 * k},{y - 36 * k} L{x + 8 * k},{y - 36 * k} L{x + 20 * k},{y - 14 * k} L{x + 12 * k},{y - 14 * k} "
                                   f"L{x + 25 * k},{y + 8 * k} L{x - 25 * k},{y + 8 * k} L{x - 12 * k},{y - 14 * k} L{x - 20 * k},{y - 14 * k} L{x - 8 * k},{y - 36 * k} "
                                   f"L{x - 14 * k},{y - 36 * k} Z") for x, y, k in pines], d=0.75, wob=0.15, gran=0.2, extra=D))
    b.append(wash("#9aa3b8", [ellipse(mx, my + 32, 50, 7)], d=0.4, soft=0.4))
    b.append(wash("#dbe4f1", man, d=0.3, edge=1.8, wob=0.1, extra=D))
    b.append(wash("#d9534f", [path(f"M{mx - 20},{my - 72} Q{mx},{my - 60} {mx + 20},{my - 72} L{mx + 20},{my - 63} Q{mx},{my - 52} {mx - 20},{my - 63} Z "
                                   f"M{mx + 8},{my - 60} L{mx + 18},{my - 62} L{mx + 22},{my - 32} L{mx + 11},{my - 31} Z")], d=0.85, wob=0.08, extra=D))
    b.append(wash("#3a3f55", [rect(mx - 22, my - 101, mx + 22, my - 96), rect(mx - 13, my - 122, mx + 13, my - 98)], d=0.88, wob=0.08, extra=D))
    b.append(wash("#2a1f1c", [circle(mx - 6, my - 87, 2.2), circle(mx + 6, my - 87, 2.2), circle(mx, my - 42, 2.4), circle(mx, my - 6, 2.6), circle(mx, my + 8, 2.6)],
                  d=0.95, wob=0.0, extra=D))
    b.append(wash("#ef8a3c", [path(f"M{mx - 1},{my - 84} L{mx - 17},{my - 79} L{mx - 1},{my - 79} Z")], d=0.9, wob=0.03, extra=D))
    b.append(solid(ink("#7a5a44", [path(f"M{mx - 24},{my - 50} L{mx - 48},{my - 66} M{mx - 42},{my - 62} L{mx - 46},{my - 74} M{mx + 24},{my - 50} L{mx + 46},{my - 60}")],
                       d=0.8, w=2.8, wob=0.1)))
    return svg(W, H, "".join(b))


def jan_plane():
    """A little plane leaving the snow behind, flying left toward the beach with a looping dotted trail."""
    pts = [(92, 78), (180, 66), (262, 62), (330, 78), (366, 46), (336, 20), (304, 44), (330, 82), (410, 92), (500, 80), (580, 60)]
    from people import np
    d = np.array([(2 * pts[0][0] - pts[1][0], 2 * pts[0][1] - pts[1][1])] + pts + [(2 * pts[-1][0] - pts[-2][0], 2 * pts[-1][1] - pts[-2][1])], float)
    c = []
    for i in range(1, len(d) - 2):
        for f in np.linspace(0, 1, 40, endpoint=False):
            p0, p1, p2, p3 = d[i - 1:i + 3]
            c.append(0.5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3))
    c = np.array(c)
    u = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))])
    dots = " ".join(f"M{np.interp(q, u, c[:, 0]):.1f},{np.interp(q, u, c[:, 1]):.1f} l0.5,0" for q in np.arange(8, u[-1], 13))
    body = path("M8,82 Q14,68 40,66 L72,64 L88,42 L98,42 L92,66 Q96,72 92,78 Q60,92 26,92 Q8,92 8,82 Z")
    wing = path("M40,80 L68,78 L84,112 L72,113 Z")
    b = [f'<g reserve="pw">{"".join(circle(x, 75, 2.6) for x in (32, 44, 56, 68))}</g><g reserve="wing">{wing}</g>',
         solid(ink("#a8765e", [path(dots)], d=0.75, w=5, wob=0.04)),
         wash("#eef1f6", [body], d=0.35, edge=1.6, wob=0.06, extra='keepout="pw,wing" dry="0"'),
         wash("#d9534f", [path("M74,64 L88,42 L98,42 L92,66 Z"), path("M10,84 Q50,90 92,77 Q60,93 26,92 Q12,92 10,84 Z"), wing], d=0.82, wob=0.05, extra='dry="0"'),
         wash("#5a7fae", [circle(x, 75, 2.6) for x in (32, 44, 56, 68)], d=0.85, wob=0.02, extra='dry="0"'),
         solid(ink("#7c86a0", [body], d=0.55, w=1.8, wob=0.05))]
    return svg(600, 120, "".join(b))


def jan_palm():
    """A tall palm growing up the left margin, from the beach to the top of the page."""
    D = 'dry="0"'
    trunk = path("M96,700 Q112,520 92,360 Q84,250 112,160 L128,164 Q108,260 116,360 Q134,520 130,700 Z")
    tx, ty = 120, 160
    fr, ribs = [], []
    for dx, dy, dr in ((-116, 60, -46), (-112, -10, -52), (-70, -78, -38), (10, -112, -26), (86, -80, -40), (134, -14, -52), (128, 66, -46), (66, 116, -20), (-58, 112, -20)):
        ex, ey = tx + dx, ty + dy
        mx, my = tx + dx * 0.5, ty + dy * 0.5 + dr
        n = 9
        pt = lambda t: ((1 - t) ** 2 * tx + 2 * (1 - t) * t * mx + t * t * ex, (1 - t) ** 2 * ty + 2 * (1 - t) * t * my + t * t * ey)
        up = [pt(k / n) for k in range(n + 1)]
        low = []
        for k in range(n, 0, -1):
            x, y = pt(k / n)
            x0, y0 = pt((k - 0.5) / n)
            g = 30 * math.sin(math.pi * min(1, 0.15 + k / n * 0.8)) + 4
            low += [(x + (0.25 if dx > 0 else -0.25) * g, y + g), (x0, y0 + g * 0.35)]
        fr.append(path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in up + low) + " Z"))
        ribs.append(f"M{tx},{ty} Q{mx:.1f},{my:.1f} {ex:.1f},{ey:.1f}")
    nuts = [circle(106, 178, 11), circle(128, 184, 12), circle(142, 170, 10)]
    b = [f'<g reserve="nuts">{"".join(nuts)}</g>',
         wash("#b5885a", [trunk], d=0.8, edge=1.1, wob=0.15, gran=0.3, extra='keepout="nuts" dry="0"'),
         solid(ink("#7d5a38", [path(" ".join(f"M{x0 + 2},{y} q{10 + k % 3},7 {20 + k % 4},-1" for k, (x0, y) in enumerate(
             (97 + 12 * math.sin((y - 160) / 170), y) for y in range(206, 690, 26))))], d=0.5, w=2.4, wob=0.15)),
         wash("#7fb06a", fr[::2], d=0.75, wob=0.2, gran=0.2, extra='keepout="nuts" dry="0"'),
         wash("#4f9468", fr[1::2], d=0.72, wob=0.2, gran=0.2, extra='keepout="nuts" dry="0"'),
         solid(ink("#3f7a52", [path(" ".join(ribs))], d=0.5, w=2.2, wob=0.1)).replace("<g ", '<g keepout="nuts" ', 1),
         wash("#8a5a38", nuts, d=0.88, edge=1.1, wob=0.1, extra=D)]
    return svg(270, 720, "".join(b))


def jan_mitten_string():
    """A giant mitten dangling on a length of red yarn from the top of the page."""
    m = path("M100,650 L100,540 Q100,460 160,460 Q210,462 212,530 L214,560 Q240,530 262,550 Q276,570 246,600 L214,632 L214,650 Z")
    cuff = path("M92,636 L222,636 L222,676 L92,676 Z")
    return svg(300, 700, "".join([
        ink("#c9473f", [path("M196,0 Q178,120 200,240 Q222,360 196,470")], d=0.7, w=3, wob=0.3),
        wash("#d9534f", [m], d=0.8, edge=1.1, wob=0.25, gran=0.15),
        wash("#f4efe6", [cuff], d=0.45, edge=1.5, wob=0.25),
        wash("#f4efe6", [circle(130, 550, 9), circle(170, 520, 9), circle(160, 590, 9)], d=0.55, wob=0.1)]))


WIDTH = int(os.environ.get("WIDTH", 2400))
PIECES = {"jan_mitten_string": (jan_mitten_string, 700), "jan_beach": (jan_beach, WIDTH), "jan_winter": (jan_winter, WIDTH),
          "jan_plane": (jan_plane, 1500), "jan_palm": (jan_palm, 900)}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
