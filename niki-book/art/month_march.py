"""March spread: a storybook travel map. A dotted route runs from Ghent to a New York rooftop, takes off
up the middle of the spread, flies over the top to Seattle, and comes down the coast to Santa Barbara.

The map painting spans the whole spread (1536 x 960 page px); spot drawings are placed on top by
tools/month_march.py.  Run from niki-book/:  python3 art/month_march.py [key ...]   (WIDTH=1536 for a preview)
"""
import math
import os
import random
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, stroke, wash, ink, path, ellipse, circle, svg, watercolor

W, H = 1536, 960
SEA, SEA_D = "#9ccbe0", "#5f9fc2"
PATH_C = "#c0603a"


def smooth_open(pts):
    d = f"M{pts[0][0]},{pts[0][1]}"
    for i in range(1, len(pts) - 1):
        m = ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
        d += f" Q{pts[i][0]},{pts[i][1]} {m[0]:.1f},{m[1]:.1f}"
    return d + f" L{pts[-1][0]},{pts[-1][1]}"


def dotted(layer, dash="0.1 13"):
    return layer.replace('stroke-linecap="round"', f'stroke-linecap="round" stroke-dasharray="{dash}"')


def tree(x, y, s=1.0):
    return (path(f"M{x},{y - 30 * s} L{x + 12 * s},{y} L{x - 12 * s},{y} Z"),
            path(f"M{x - 1.6 * s},{y} L{x + 1.6 * s},{y} L{x + 1.6 * s},{y + 7 * s} L{x - 1.6 * s},{y + 7 * s} Z"))


def gable(x, base, w, h, steps=3):
    """A Flemish stepped-gable house front."""
    top = base - h
    sw, sh = w / (2 * steps + 1), 14
    pts = [(x, base), (x, top + steps * sh)]
    for i in range(steps):
        y = top + (steps - i) * sh
        pts += [(x + i * sw, y - sh), (x + (i + 1) * sw, y - sh)]
    pts += [(x + w - steps * sw, top)]
    for i in reversed(range(steps)):
        y = top + (steps - i) * sh
        pts += [(x + w - (i + 1) * sw, y), (x + w - (i + 1) * sw, y - sh)][:1] + [(x + w - i * sw, y - sh)]
    pts += [(x + w, top + steps * sh), (x + w, base)]
    # build a clean staircase: up the left side, flat top, down the right side
    left = [(x, base)]
    yy = top + steps * sh
    for i in range(steps):
        left += [(x + i * sw, yy), (x + i * sw, yy - sh)]
        yy -= sh
    left += [(x + steps * sw, yy)]
    right = [(w + 2 * x - px, py) for px, py in reversed(left)]
    pts = left + right
    return path("M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts) + " Z")


def march_map():
    rnd = random.Random(8)
    b = []
    # ---------------------------------------------------------------- compass rose, top-left
    cx, cy, r = 112, 108, 54
    b.append(wash("#f3e3c2", [circle(cx, cy, r + 6)], d=0.35, soft=0.4))
    b.append(ink("#a77a56", [circle(cx, cy, r), circle(cx, cy, r - 8)], d=0.45, w=2, wob=0.2))
    b.append(wash("#c0603a", [path(f"M{cx},{cy - r - 14} L{cx + 12},{cy} L{cx},{cy} Z"), path(f"M{cx},{cy + r + 14} L{cx - 12},{cy} L{cx},{cy} Z"),
                              path(f"M{cx - r - 14},{cy} L{cx},{cy - 12} L{cx},{cy} Z"), path(f"M{cx + r + 14},{cy} L{cx},{cy + 12} L{cx},{cy} Z")],
                  d=0.75, wob=0.12))
    b.append(wash("#e9b98e", [path(f"M{cx},{cy - r - 14} L{cx - 12},{cy} L{cx},{cy} Z"), path(f"M{cx},{cy + r + 14} L{cx + 12},{cy} L{cx},{cy} Z"),
                              path(f"M{cx - r - 14},{cy} L{cx},{cy + 12} L{cx},{cy} Z"), path(f"M{cx + r + 14},{cy} L{cx},{cy - 12} L{cx},{cy} Z")],
                  d=0.6, wob=0.12))
    diag = [path(f"M{cx + 38 * math.cos(a):.1f},{cy + 38 * math.sin(a):.1f} L{cx + 7 * math.cos(a + 1.2):.1f},{cy + 7 * math.sin(a + 1.2):.1f} "
                 f"L{cx + 7 * math.cos(a - 1.2):.1f},{cy + 7 * math.sin(a - 1.2):.1f} Z") for a in [math.pi / 4 + i * math.pi / 2 for i in range(4)]]
    b.append(wash("#7fa6c0", diag, d=0.6, wob=0.12))
    b.append(wash("#c0603a", [circle(cx, cy, 5)], d=0.9, wob=0.05))
    # ---------------------------------------------------------------- Ghent: a row of stepped gables on a canal
    b.append(wash("#d6e4c4", [path("M14,452 Q120,432 270,448 L276,476 Q140,470 14,480 Z")], d=0.4, soft=0.4))
    houses = [(28, 452, 52, 96, "#d9a07a"), (82, 452, 46, 118, "#e6c78e"), (130, 452, 54, 104, "#b9c4d6"),
              (186, 452, 46, 128, "#d89a8c"), (234, 452, 40, 92, "#e2cfa8")]
    for x, base, w, h, c in houses:
        b.append(wash(c, [gable(x, base, w, h, 3 if w > 44 else 2)], d=0.68, edge=1.2, wob=0.12, gran=0.2))
        b.append(ink("#7a5a4a", [gable(x, base, w, h, 3 if w > 44 else 2)], d=0.45, w=1.6, wob=0.12))
    wins, doors = [], []
    for i, (x, base, w, h, c) in enumerate(houses):
        n = 3 if w > 44 else 2
        for row, yy in enumerate(range(int(base - h + 50), int(base - 34), 20)):
            for k in range(n):
                xx = x + w * (k + 0.5) / n
                wins.append(path(f"M{xx - 3.5},{yy} L{xx + 3.5},{yy} L{xx + 3.5},{yy + 10} L{xx - 3.5},{yy + 10} Z"))
        dx = x + w * (0.3 if i % 2 else 0.7)
        doors.append(path(f"M{dx - 6},{base} L{dx - 6},{base - 16} Q{dx},{base - 22} {dx + 6},{base - 16} L{dx + 6},{base} Z"))
    b.append(wash("#7d8ca2", wins, d=0.5, wob=0.08))
    b.append(wash("#8a5a3e", doors, d=0.7, wob=0.08))
    b.append(ink("#9a7a62", [path("M14,454 L276,454")], d=0.5, w=2.2, wob=0.3))
    # canal under the houses
    b.append(wash(SEA, [path("M10,462 Q140,456 280,464 L282,490 Q140,484 10,492 Z")], d=0.5, wob=0.4, extra='dry="0"'))
    b.append(ink("#4f8fb4", [path("M40,476 q8,-6 16,0 M120,478 q8,-6 16,0 M200,474 q8,-6 16,0")], d=0.55, w=2.2, wob=0.3))
    # a peppermint for the horse
    px, py = 100, 516
    b.append(wash("#fbf3ee", [circle(px, py, 12)], d=0.3, edge=1.6, wob=0.1))
    b.append(wash("#d9433b", [path(f"M{px},{py} L{px + 12 * math.cos(a):.1f},{py + 12 * math.sin(a):.1f} "
                                   f"A12,12 0 0,1 {px + 12 * math.cos(a + 0.6):.1f},{py + 12 * math.sin(a + 0.6):.1f} Z")
                              for a in [i * math.pi / 3 for i in range(6)]], d=0.8, wob=0.08))
    b.append(wash("#f0d7d4", [path(f"M{px - 12},{py} L{px - 22},{py - 7} L{px - 20},{py + 7} Z"),
                              path(f"M{px + 12},{py} L{px + 22},{py - 7} L{px + 20},{py + 7} Z")], d=0.5, wob=0.1))
    b.append(ink("#8a5a50", [circle(px, py, 12),
                             path(f"M{px - 12},{py} L{px - 22},{py - 7} L{px - 20},{py + 7} Z"),
                             path(f"M{px + 12},{py} L{px + 22},{py - 7} L{px + 20},{py + 7} Z")], d=0.5, w=1.4, wob=0.1))
    # ---------------------------------------------------------------- the New York harbour, bottom-left corner
    sea = "M0,790 Q70,770 150,800 Q240,832 300,880 Q330,912 318,960 L0,960 Z"
    b.append(wash(SEA, [path(sea)], d=0.5, edge=1.3, wob=0.7, gran=0.15, extra='dry="0"'))
    b.append(wash(SEA_D, [path("M0,860 Q90,840 170,880 Q230,910 240,960 L0,960 Z")], d=0.2, soft=0.7, wob=0.7, extra='dry="0"'))
    waves = " ".join(f"M{x},{y} q8,-7 16,0 q8,7 16,0" for x, y in ((24, 820), (210, 852), (40, 930), (150, 940), (262, 920)))
    b.append(ink("#4f8fb4", [path(waves)], d=0.55, w=2.4, wob=0.3))
    # ---------------------------------------------------------------- Seattle: hills, evergreens, a needle tower, rain
    b.append(wash("#cfe0c4", [path("M1300,330 Q1350,270 1410,300 Q1460,250 1530,284 L1536,340 L1300,340 Z")], d=0.45, soft=0.35))
    b.append(wash("#b8c7dc", [path("M1320,300 L1370,232 L1404,268 L1440,214 L1500,290 Z")], d=0.45, wob=0.3))  # the mountain
    b.append(wash("#fbfbfd", [path("M1430,226 L1440,214 L1452,230 L1446,236 L1438,228 Z")], d=0.2, wob=0.1))
    nx, ny = 1482, 334
    needle = (f"M{nx - 3},{ny} L{nx - 8},{ny - 130} L{nx - 22},{ny - 140} Q{nx},{ny - 156} {nx + 22},{ny - 140} "
              f"L{nx + 8},{ny - 130} L{nx + 3},{ny} Z M{nx - 1.5},{ny - 154} L{nx},{ny - 186} L{nx + 1.5},{ny - 154} Z")
    b.append(wash("#aab2c2", [path(needle)], d=0.75, wob=0.1, edge=1.3))
    b.append(ink("#6a6f80", [path(f"M{nx - 3},{ny} L{nx - 8},{ny - 130} M{nx + 3},{ny} L{nx + 8},{ny - 130} "
                                  f"M{nx - 7},{ny - 60} L{nx + 7},{ny - 60} M{nx},{ny - 156} L{nx},{ny - 186}")], d=0.5, w=1.6, wob=0.1))
    b.append(wash("#e08a5e", [path(f"M{nx - 22},{ny - 140} Q{nx},{ny - 156} {nx + 22},{ny - 140} Q{nx},{ny - 134} {nx - 22},{ny - 140} Z")],
                  d=0.7, wob=0.1))
    # rain cloud over Seattle
    b.append(wash("#c7cfdc", [path("M1314,96 Q1306,70 1334,66 Q1342,40 1374,46 Q1394,28 1418,46 Q1448,44 1448,70 Q1470,78 1460,96 Z")],
                  d=0.6, edge=1.3, wob=0.4))
    drops = [path(f"M{x},{y} q-4,8 0,11 q4,-3 0,-11 Z") for x, y in
             ((1334, 112), (1356, 128), (1380, 110), (1402, 132), (1424, 114), (1346, 150), (1392, 158), (1440, 146))]
    b.append(wash("#7fb0d2", drops, d=0.75, wob=0.05))
    # ---------------------------------------------------------------- the route
    walk1 = [(262, 476), (272, 520), (300, 580), (318, 640), (322, 672)]                          # Ghent -> the rooftop
    flight = [(704, 642), (746, 610), (770, 520), (782, 380), (790, 240), (806, 120), (850, 54), (960, 30), (1100, 26),
              (1230, 34), (1320, 52), (1372, 84)]                                                    # take off, fly over the top
    # (the flight lands in the rain cloud, then the walk resumes below Seattle)
    walk2 = [(1414, 344), (1452, 400), (1500, 470), (1496, 560), (1470, 640), (1400, 700), (1316, 742), (1290, 760)]  # down the coast
    b.append(dotted(ink(PATH_C, [path(smooth_open(walk1)), path(smooth_open(walk2))], d=0.8, w=5, wob=0.15)))
    b.append(dotted(ink(PATH_C, [path(smooth_open(flight))], d=0.75, w=3.4, wob=0.15), dash="12 10"))
    # stop rings
    rings = [(262, 476), (322, 672), (1414, 344), (1290, 760)]
    b.append(ink(PATH_C, [circle(x, y, 7) for x, y in rings], d=0.75, w=2.6, wob=0.1))
    # half-marathon loop beside the title: 13.1 miles round and round
    loop = [(520, 176)] + [(630 + 76 * math.cos(t), 132 + 44 * math.sin(t)) for t in [math.pi * (0.9 + i * 0.18) for i in range(12)]]
    b.append(dotted(ink("#b89a86", [path(smooth_open(loop))], d=0.8, w=4.5, wob=0.15)))
    b.append(ink("#6b4a36", [path("M700,150 L700,108")], d=0.8, w=2.4, wob=0.05))
    b.append(wash("#c0603a", [path("M701,108 L726,116 L701,126 Z")], d=0.85, wob=0.1))
    # ---------------------------------------------------------------- trees, birds, soft ground
    spots = [(48, 560, 0.7), (64, 578, 0.5), (226, 640, 0.7), (244, 656, 0.5), (720, 760, 0.8), (736, 780, 0.6),
             (1316, 380, 0.9), (1336, 396, 0.7), (1356, 372, 0.6), (1516, 360, 0.7), (1324, 620, 0.7), (1344, 636, 0.5),
             (1520, 640, 0.6), (1500, 900, 0.7), (1520, 920, 0.5), (812, 930, 0.6), (300, 360, 0.6), (210, 230, 0.6)]
    tops, trunks = [], []
    for x, y, s in spots:
        t, k = tree(x, y, s * 1.2)
        tops.append(t)
        trunks.append(k)
    b.append(wash("#86b373", tops, d=0.6, wob=0.2, gran=0.15))
    b.append(wash("#8a6a52", trunks, d=0.7, wob=0.1))
    birds = " ".join(f"M{x - 8},{y} q4,-6 8,0 q4,-6 8,0" for x, y in ((420, 40), (442, 54), (1250, 120), (1272, 108), (238, 300)))
    b.append(ink("#6b5a52", [path(birds)], d=0.6, w=2, wob=0.15))
    return svg(W, H, "".join(b))


def ma_cali():
    """A tiny reddish-brown shaggy dog trotting on a leash (side view)."""
    b = []
    coat, dark = "#c98656", "#8a4a2c"
    body = ("M70,120 Q66,92 92,86 L150,84 Q176,84 182,104 Q186,126 172,132 L176,168 L164,170 L160,136 L104,138 L100,170 "
            "L88,172 L86,136 Q72,134 70,120 Z")
    head = "M150,96 Q140,60 168,48 Q198,40 212,62 Q224,80 214,98 Q198,110 176,106 Q158,106 150,96 Z"
    tail = "M74,108 Q50,96 46,74 Q58,84 72,94 Z"
    b.append(wash(coat, [path(body), path(head), path(tail)], d=0.72, edge=1.2, wob=0.35, gran=0.15))
    b.append(wash(dark, [path("M170,58 Q160,64 158,86 Q160,104 170,108 Q178,96 176,74 Z")], d=0.5, soft=0.2, wob=0.3))   # ear
    b.append(wash("#e7b98e", [path("M196,74 Q214,72 220,84 Q214,96 198,94 Z")], d=0.5, soft=0.3, wob=0.2))   # lighter muzzle
    b.append(wash("#2a1a14", [circle(222, 84, 5.5), circle(196, 70, 4)], d=1.0, wob=0.03, extra='dry="0"'))
    b.append(ink(dark, [path("M80,112 q6,-8 12,-2 M110,98 q6,-8 12,-2 M136,100 q6,-8 12,-2 M100,150 l-2,14 M168,148 l2,14")],
                 d=0.4, w=2, wob=0.3))
    b.append(wash("#5c4a7a", [path("M160,100 Q170,110 186,106 L188,112 Q170,118 158,106 Z")], d=0.8, wob=0.1))   # collar
    b.append(ink("#7a5a44", [path("M176,108 Q206,40 260,6")], d=0.7, w=2.6, wob=0.2))                           # leash
    b.append(wash("#9aa3b8", [ellipse(130, 176, 66, 6)], d=0.35, soft=0.4))
    return svg(270, 190, "".join(b))


def ma_plane():
    """A little plane, no backdrop, nosing right and a touch up."""
    b = []
    body = "M20,70 Q40,56 120,54 L196,52 Q222,54 226,66 Q222,78 196,80 L60,82 Q30,82 20,70 Z"
    b.append(wash("#f4f2ee", [path(body)], d=0.35, edge=1.6, wob=0.15))
    b.append(wash("#e07a5a", [path("M24,68 L18,30 L40,32 L64,62 Z"), path("M60,76 L190,72 L190,76 L60,80 Z")], d=0.75, wob=0.12))
    b.append(wash("#7f9fc0", [path("M104,72 L74,116 L96,116 L146,72 Z"), path("M110,58 L94,30 L108,30 L134,56 Z")], d=0.6, wob=0.12))
    b.append(wash("#5f7f9f", [circle(x, 64, 3.2) for x in range(80, 190, 14)] + [path("M204,58 Q218,60 220,66 L204,66 Z")],
                  d=0.8, wob=0.05))
    b.append(ink("#a89c95", [path(body)], d=0.35, w=1.8, wob=0.15))
    b.append(ink("#c9d6e2", [path("M10,60 L-30,58 M12,72 L-40,72 M14,84 L-22,86")], d=0.6, w=2.4, wob=0.2))
    return svg(240, 130, "".join(b))


PIECES = {"ma_map": (march_map, int(os.environ.get("WIDTH", 3840))), "ma_cali": (ma_cali, 500), "ma_plane": (ma_plane, 600)}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
