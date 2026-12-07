"""November: the marathon as a storybook course map spanning the whole spread.

One painting (1536 x 960, the spread in page px) runs under both pages: a dotted 26.2 route that starts at
a suspension bridge top-left, winds down the left margin, under the left page, across the bottom of the
right page over a bridge and river, up the right margin, back along the top and down into a finish arch
in a park on the left page. Mile flags, tiny cheering supporters and confetti sit along the way; the
month's own drawings are placed on top in the page HTML.
Run from niki-book/:  python3 art/month_november.py   (WIDTH=1800 for a quick preview)
"""
import math
import os
import random
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, stroke, solid, wash, ink, path, ellipse, circle, svg, watercolor, text
from storybook import SKIN, INKC, PEACH, MINT, SKY, BUTTER, ROSE, NAVY

W, H = 1536, 960
RIVER, RIVER_D = "#a9d0e3", "#5f9fc2"
DOT = "#c0603a"
STEEL = "#7d8fa6"

# the course, in spread coordinates (left page 0-768, right page 768-1536)
ROUTE = [(236, 104), (150, 150), (60, 196), (30, 300), (26, 420), (34, 540), (70, 600), (170, 618), (280, 626),
         (330, 666), (336, 760), (332, 860), (368, 930), (470, 942), (600, 940), (700, 938), (800, 940),
         (900, 942), (1000, 936), (1100, 938), (1200, 934), (1268, 920), (1300, 870), (1304, 760), (1298, 640),
         (1306, 520), (1300, 400), (1306, 300), (1302, 180), (1298, 90), (1270, 40), (1180, 30), (1040, 34),
         (900, 30), (800, 34), (748, 44), (728, 110), (734, 220), (726, 330), (732, 430), (722, 500), (690, 548),
         (640, 580), (598, 612)]

# mile flags: (index of route sample fraction is fiddly, so give positions directly) x, y, colour
FLAGS = [(236, 104, DOT), (28, 330, "#e0b83c"), (226, 622, "#6fa8c8"), (600, 940, DOT), (1200, 934, "#e0b83c"),
         (1302, 700, "#6fa8c8"), (1304, 470, DOT), (1300, 200, "#e0b83c"), (1000, 33, "#6fa8c8"), (730, 300, DOT)]


def quad_points(pts, step=1.0):
    """Points along the midpoint-quadratic smoothing of a polyline, roughly `step` px apart."""
    segs = [(pts[0], pts[0], ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2))]
    for i in range(1, len(pts) - 1):
        a = ((pts[i - 1][0] + pts[i][0]) / 2, (pts[i - 1][1] + pts[i][1]) / 2)
        c = ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
        segs.append((a, pts[i], c))
    segs.append((segs[-1][2], pts[-1], pts[-1]))
    out = []
    for a, b, c in segs:
        n = max(2, int(math.dist(a, b) + math.dist(b, c)) // 1)
        for k in range(n):
            t = k / n
            out.append(((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * b[0] + t * t * c[0],
                        (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * b[1] + t * t * c[1]))
    return out


def dots(pts, every=15.0):
    out, acc = [pts[0]], 0.0
    for p, q in zip(pts, pts[1:]):
        acc += math.dist(p, q)
        if acc >= every:
            out.append(q)
            acc = 0.0
    return out


def tree(x, y, s=1.0):
    return circle(x, y - 14 * s, 12 * s), path(f"M{x - 1.6 * s},{y - 4 * s} L{x + 1.6 * s},{y - 4 * s} L{x + 1.6 * s},{y + 6 * s} L{x - 1.6 * s},{y + 6 * s} Z")


def supporter(x, y, shirt, arms_up=True, sign=None):
    """A tiny cheering person (~26px tall). Returns (washes, inks)."""
    w = [(SKIN, circle(x, y - 19, 5.2)), (shirt, path(f"M{x - 6},{y - 12} Q{x},{y - 15} {x + 6},{y - 12} L{x + 5},{y + 2} L{x - 5},{y + 2} Z"))]
    k = []
    if arms_up:
        k.append(f"M{x - 5},{y - 10} L{x - 10},{y - 22} M{x + 5},{y - 10} L{x + 10},{y - 22}")
    else:
        k.append(f"M{x - 5},{y - 10} L{x - 9},{y - 2} M{x + 5},{y - 10} L{x + 9},{y - 2}")
    k.append(f"M{x - 2.5},{y + 2} L{x - 3},{y + 9} M{x + 2.5},{y + 2} L{x + 3},{y + 9}")
    if sign:
        sx, sy, sc = sign
        w.append((sc, path(f"M{sx - 13},{sy - 9} L{sx + 13},{sy - 10} L{sx + 13},{sy + 7} L{sx - 13},{sy + 8} Z")))
        k.append(f"M{sx},{sy + 8} L{sx},{sy + 20}")
    return w, k


def nov_map():
    rnd = random.Random(26)
    b = []
    # ---- water: the narrows under the start bridge, the river under the right-page bridge, a river top-right
    narrows = "M0,112 Q70,100 140,114 Q200,126 262,116 L262,150 Q200,160 140,150 Q70,138 0,150 Z"
    east = "M1006,896 Q1018,920 1012,960 L1064,960 Q1070,924 1058,896 Q1032,888 1006,896 Z"
    harlem = "M1286,248 Q1380,236 1450,252 Q1500,262 1536,256 L1536,286 Q1490,294 1446,284 Q1376,270 1286,280 Z"
    b.append(wash(RIVER, [path(narrows), path(east), path(harlem)], d=0.55, edge=1.2, wob=0.6, gran=0.15, extra='dry="0"'))
    b.append(ink(RIVER_D, [path("M20,134 q8,-6 16,0 q8,6 16,0 M120,138 q8,-6 16,0 q8,6 16,0 M200,140 q8,-6 16,0 "
                                "M1022,940 q6,-5 12,0 q6,5 12,0 M1400,268 q8,-6 16,0 q8,6 16,0 M1480,274 q8,-6 16,0")],
                 d=0.5, w=2, wob=0.25))
    # ---- central park: soft green around the finish and down the left page's right edge
    b.append(wash("#d6e8cc", [path("M380,560 Q420,500 520,506 Q640,498 700,470 Q752,470 744,560 Q752,700 720,770 "
                                   "Q600,800 470,790 Q380,780 370,700 Q360,620 380,560 Z")], d=0.32, soft=0.7, wob=0.6, extra='dry="0"'))
    trees = [(398, 576, 1.0), (384, 650, 1.1), (402, 726, 0.9), (712, 470, 0.9), (740, 410, 0.8), (708, 360, 0.75),
             (742, 250, 0.7), (712, 180, 0.7), (744, 120, 0.65), (430, 770, 0.8), (712, 772, 0.95), (680, 790, 0.7)]
    t_c, t_s = [], []
    for x, y, s in trees:
        c, st = tree(x, y, s)
        t_c.append(c)
        t_s.append(st)
    b.append(wash("#8fbf7a", t_c, d=0.7, wob=0.3, gran=0.15))
    b.append(wash("#8a6a52", t_s, d=0.7, wob=0.1))
    # ---- start: a suspension bridge over the narrows, and the cannon's puff
    b.append(wash(STEEL, [path("M64,40 L76,40 L78,124 L62,124 Z"), path("M184,40 L196,40 L198,124 L182,124 Z"),
                          path("M10,100 L258,100 L258,108 L10,108 Z")], d=0.75, wob=0.15))
    b.append(ink(STEEL, [path("M10,100 Q40,62 70,44 Q130,96 190,44 Q222,64 258,100")], d=0.6, w=2.2, wob=0.15))
    hang = []
    for x in range(84, 184, 12):
        yc = 44 + (96 - 44) * (1 - ((x - 130) / 60) ** 2)
        hang.append(f"M{x},{yc:.0f} L{x},100")
    for x in range(20, 64, 12):
        hang.append(f"M{x},{100 - (x - 10) * 56 / 60:.0f} L{x},100")
    for x in range(204, 254, 12):
        hang.append(f"M{x},{44 + (x - 190) * 56 / 68:.0f} L{x},100")
    b.append(ink(STEEL, [path(" ".join(hang))], d=0.4, w=1.2, wob=0.1))
    b.append(wash("#f2f0ea", [path("M262,62 Q252,40 272,36 Q280,20 300,28 Q318,18 328,36 Q346,38 340,56 Q344,72 324,72 "
                                   "Q312,84 294,74 Q276,82 266,72 Q252,72 262,62 Z")], d=0.35, edge=1.6, wob=0.4))
    b.append(ink("#e0b83c", [path("M236,46 L248,54 M232,30 L238,40 M252,34 L254,44")], d=0.7, w=2.4, wob=0.2))
    # ---- a little bridge on the right page (cantilever truss) over the river, and one top-right
    truss = ("M960,930 L1110,930 M960,930 L985,904 L1010,930 L1035,904 L1060,930 L1085,904 L1110,930 "
             "M985,904 L1085,904 M972,930 L972,912 M1098,930 L1098,912")
    b.append(ink(STEEL, [path(truss)], d=0.7, w=2.6, wob=0.15))
    b.append(ink(STEEL, [path("M1284,268 L1330,268 M1288,268 L1300,256 L1314,268 L1326,256 L1330,268")], d=0.7, w=2.4, wob=0.15))
    # ---- the route: watercolor dots
    pts = dots(quad_points(ROUTE), 15.5)
    b.append(wash(DOT, [circle(x, y, 3.6) for x, y in pts[:-1]], d=0.8, wob=0.1, gran=0.05, extra='dry="0"'))
    # ---- mile flags
    for x, y, c in FLAGS:
        b.append(wash(c, [path(f"M{x + 1},{y - 34} L{x + 22},{y - 28} L{x + 1},{y - 21} Z")], d=0.8, wob=0.15))
        b.append(ink("#6b5446", [path(f"M{x},{y - 36} L{x},{y - 4}")], d=0.7, w=2, wob=0.05))
    # ---- the wall that wasn't: a few bricks tumbling off the route by mile 20
    bricks = [(1318, 486, -10), (1334, 494, 18), (1326, 474, 6), (1346, 482, -24), (1340, 468, 32)]
    b.append(wash("#c97a5a", [path(f"M{x - 7},{y - 4} L{x + 7},{y - 4} L{x + 7},{y + 4} L{x - 7},{y + 4} Z",
                                   f'transform="rotate({r} {x} {y})"') for x, y, r in bricks], d=0.75, wob=0.15))
    # ---- tiny supporters with signs
    crowd = [(570, 926, "#6fa8c8", True, (548, 906, BUTTER)), (596, 926, "#e58d7e", True, None),
             (622, 926, "#8fbf7a", False, (650, 906, ROSE)), (676, 926, NAVY, True, None),
             (814, 926, "#e0b83c", True, (838, 904, "#cfe5da")), (856, 926, "#c0603a", True, None),
             (1320, 806, "#6fa8c8", True, None), (1340, 812, ROSE, True, (1362, 790, BUTTER)),
             (1180, 64, "#8fbf7a", True, None), (1206, 64, "#e58d7e", False, (1230, 56, "#cfdff0")),
             (686, 812, "#e0b83c", True, None), (668, 816, NAVY, True, None)]
    cw, ck = {}, []
    for x, y, shirt, up, sign in crowd:
        ws, ks = supporter(x, y, shirt, up, sign)
        for c, s in ws:
            cw.setdefault(c, []).append(s)
        ck += ks
    for c, shapes in cw.items():
        b.append(wash(c, shapes, d=0.75, wob=0.12))
    b.append(ink("#5a463c", [path(" ".join(ck))], d=0.65, w=1.8, wob=0.1))
    # tiny hearts on the signs
    hearts = []
    for x, y, shirt, up, sign in crowd:
        if sign:
            sx, sy, _ = sign
            hearts.append(path(f"M{sx},{sy + 2} c-2,-3 -7,-2 -5,2 l5,4 l5,-4 c2,-4 -3,-5 -5,-2 Z"))
    b.append(wash("#d64f5e", hearts, d=0.85, wob=0.05))
    # ---- the finish: an arch with a banner, balloons and confetti
    b.append(wash("#d9c9b6", [path("M452,532 L466,532 L468,770 L450,770 Z"), path("M716,532 L730,532 L732,770 L714,770 Z")],
                  d=0.7, wob=0.15, gran=0.1))
    # the FINISH lettering is set in the page HTML on top of the banner
    b.append(wash(DOT, [path("M440,524 Q592,504 742,524 L740,570 Q592,552 442,570 Z")], d=0.8, wob=0.2, gran=0.05,
                  extra='dry="0"'))
    ck = []
    for i in range(9):
        x = 450 + i * 34
        ck.append(path(f"M{x},{772} L{x + 17},{772} L{x + 17},{780} L{x},{780} Z") if i % 2 == 0 else "")
    b.append(wash("#3a2b25", [c for c in ck if c], d=0.6, wob=0.05))
    balloons = [(318, 480, "#e58d7e"), (344, 462, BUTTER), (326, 446, "#6fa8c8"), (712, 498, "#8fbf7a"), (732, 482, "#e58d7e")]
    b.append(ink("#8a7a70", [path(" ".join(f"M{x},{y + 14} Q{x + 4},{y + 36} {450 if x < 600 else 732},{532}" for x, y, _ in balloons))],
                 d=0.5, w=1.4, wob=0.2))
    for x, y, c in balloons:
        b.append(wash(c, [ellipse(x, y, 12, 15)], d=0.75, edge=1.3, wob=0.15))
    conf_c = ["#e58d7e", "#e0b83c", "#6fa8c8", "#8fbf7a", "#c0603a"]
    conf = {c: [] for c in conf_c}
    for _ in range(70):
        x, y = rnd.uniform(400, 760), rnd.uniform(420, 800)
        if (470 < x < 712 and 570 < y < 768) or (y < 520 and x < 700) or (360 < x < 460 and 590 < y < 660):  # keep the arch opening clear for the medal
            continue
        c = rnd.choice(conf_c)
        a = rnd.uniform(0, 180)
        conf[c].append(path(f"M{x - 4},{y - 1.6} L{x + 4},{y - 1.6} L{x + 4},{y + 1.6} L{x - 4},{y + 1.6} Z",
                            f'transform="rotate({a:.0f} {x:.0f} {y:.0f})"'))
    for c, shapes in conf.items():
        b.append(wash(c, shapes, d=0.75, wob=0.05))
    # ---- a few autumn leaves drifting at the corners
    leaves = [(30, 900, "#d9783a", 20), (1510, 40, "#e0a83c", -30), (1500, 930, "#c0603a", 50), (300, 20, "#e0a83c", 10)]
    for x, y, c, r in leaves:
        b.append(wash(c, [path(f"M{x},{y - 14} Q{x + 12},{y - 4} {x},{y + 14} Q{x - 12},{y - 4} {x},{y - 14} Z",
                               f'transform="rotate({r} {x} {y})"')], d=0.7, wob=0.25))
    return svg(W, H, "".join(b))


PIECES = {"nov_map": (nov_map, int(os.environ.get("WIDTH", 3840)))}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
