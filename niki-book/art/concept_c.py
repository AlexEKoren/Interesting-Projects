"""Layout concept C: the month as a hand-drawn storybook map spanning the whole spread.

One wide map painting (1536 x 960, the spread in page px) is laid under both pages; the month's own
drawings are dropped onto it at its stops. Run from niki-book/:  python3 art/concept_c.py
"""
import math
import os
import random
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, stroke, solid, wash, ink, path, ellipse, circle, svg, watercolor
from storybook import SKIN, INKC, PEACH, MINT, SKY, BUTTER, ROSE

W, H = 1536, 960
SEA, SEA_D = "#9ccbe0", "#5f9fc2"
PATH_C = "#c0603a"


def smooth_open(pts):
    d = f"M{pts[0][0]},{pts[0][1]}"
    for i in range(1, len(pts) - 1):
        m = ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
        d += f" Q{pts[i][0]},{pts[i][1]} {m[0]:.1f},{m[1]:.1f}"
    return d + f" L{pts[-1][0]},{pts[-1][1]}"


def tree(x, y, s=1.0, c="#7fae6e"):
    return (path(f"M{x},{y - 30 * s} L{x + 12 * s},{y} L{x - 12 * s},{y} Z"),
            path(f"M{x - 1.6 * s},{y} L{x + 1.6 * s},{y} L{x + 1.6 * s},{y + 7 * s} L{x - 1.6 * s},{y + 7 * s} Z"))


def jan_map():
    rnd = random.Random(3)
    b = []
    # --- the Mexican sea, bottom-left, and a sliver of Atlantic, bottom-right
    sea_l = ("M0,388 Q92,366 160,414 Q214,456 204,540 Q194,624 244,690 Q294,758 274,846 Q262,914 300,960 L0,960 Z")
    sea_r = ("M1536,860 Q1470,850 1430,890 Q1400,930 1360,960 L1536,960 Z")
    b.append(wash(SEA, [path(sea_l), path(sea_r)], d=0.5, edge=1.3, wob=0.7, gran=0.15, extra='dry="0"'))
    b.append(wash(SEA_D, [path("M0,520 Q80,500 130,560 Q170,640 150,720 Q140,800 200,880 Q230,930 220,960 L0,960 Z")],
                  d=0.2, soft=0.7, wob=0.7, extra='dry="0"'))
    waves = " ".join(f"M{x},{y} q8,-7 16,0 q8,7 16,0" for x, y in
                     ((40, 470), (110, 500), (30, 640), (120, 780), (60, 900), (190, 920), (1460, 920), (1500, 895)))
    b.append(ink("#4f8fb4", [path(waves)], d=0.55, w=2.4, wob=0.3))
    # little sailboat with a dashed wake, and a whale tail
    b.append(ink("#4f8fb4", [path("M150,720 Q120,740 80,742 Q50,742 30,756")], d=0.5, w=2.2, wob=0.2)
             .replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="7 8"'))
    b.append(wash("#c0603a", [path("M148,706 L196,706 L186,722 L156,722 Z")], d=0.75, wob=0.15))
    b.append(wash("#fbf3e4", [path("M172,704 L172,664 L196,700 Z")], d=0.3, edge=1.6, wob=0.1))
    b.append(ink("#8a6a52", [path("M172,706 L172,660 L196,700 L172,700")], d=0.6, w=2, wob=0.1))
    b.append(wash("#5e7f99", [path("M78,872 Q74,846 62,832 Q38,826 24,808 Q52,806 74,820 Q80,826 82,834 "
                                   "Q86,826 92,820 Q114,806 142,808 Q128,826 104,832 Q90,846 88,872 Z")], d=0.8, wob=0.15))
    b.append(ink("#4f8fb4", [path("M46,880 q18,-9 36,0 q18,9 36,0 M70,894 q14,-6 28,0")], d=0.6, w=2.4, wob=0.2))
    # a swimmer (head, ponytail, waving arm) bobbing in the sea
    sx, sy = 92, 600
    b.append(wash(SKIN, [circle(sx, sy, 15), path(f"M{sx + 14},{sy + 2} Q{sx + 22},{sy - 20} {sx + 30},{sy - 40} "
                                                  f"Q{sx + 36},{sy - 44} {sx + 37},{sy - 36} Q{sx + 30},{sy - 16} {sx + 24},{sy + 4} Z")],
                  d=0.7, wob=0.15))
    b.append(wash("#b98a52", [path(f"M{sx - 14},{sy - 2} Q{sx - 12},{sy - 16} {sx},{sy - 15} Q{sx + 12},{sy - 14} {sx + 13},{sy - 4} "
                                   f"Q{sx},{sy - 10} {sx - 14},{sy - 2} Z"),
                              path(f"M{sx - 12},{sy - 6} Q{sx - 30},{sy - 6} {sx - 32},{sy + 6} Q{sx - 22},{sy} {sx - 12},{sy}")],
                  d=0.8, wob=0.15))
    b.append(wash("#2a1f1c", [circle(sx - 4, sy + 1, 1.8), circle(sx + 4, sy + 1, 1.8)], d=1.0, wob=0.02, extra='dry="0"'))
    b.append(ink("#e9f3f8", [path(f"M{sx - 26},{sy + 10} q13,-7 26,0 q13,7 26,0")], d=0.8, w=3, wob=0.2))
    b.append(ink("#4f8fb4", [path(f"M{sx - 30},{sy + 14} q15,-8 30,0 q15,8 30,0")], d=0.6, w=2.2, wob=0.2))
    # sun over Mexico
    b.append(wash("#f4c84a", [circle(52, 336, 24)], d=0.8, wob=0.15))
    rays = " ".join(f"M{52 + 32 * math.cos(a):.0f},{336 + 32 * math.sin(a):.0f} L{52 + 42 * math.cos(a):.0f},{336 + 42 * math.sin(a):.0f}"
                    for a in [i * math.pi / 4 for i in range(8)])
    b.append(ink("#e5a92e", [path(rays)], d=0.7, w=2.6, wob=0.15))
    # --- compass rose, top-left
    cx, cy, r = 128, 128, 64
    b.append(wash("#f3e3c2", [circle(cx, cy, r + 6)], d=0.35, soft=0.4))
    b.append(ink("#a77a56", [circle(cx, cy, r), circle(cx, cy, r - 9)], d=0.45, w=2, wob=0.2))
    star_a = [path(f"M{cx},{cy - r - 14} L{cx + 13},{cy} L{cx},{cy + r + 14} L{cx - 13},{cy} Z"),
              path(f"M{cx - r - 14},{cy} L{cx},{cy - 13} L{cx + r + 14},{cy} L{cx},{cy + 13} Z")]
    b.append(wash("#c0603a", [path(f"M{cx},{cy - r - 14} L{cx + 13},{cy} L{cx},{cy} Z"), path(f"M{cx},{cy + r + 14} L{cx - 13},{cy} L{cx},{cy} Z"),
                              path(f"M{cx - r - 14},{cy} L{cx},{cy - 13} L{cx},{cy} Z"), path(f"M{cx + r + 14},{cy} L{cx},{cy + 13} L{cx},{cy} Z")],
                  d=0.75, wob=0.12))
    b.append(wash("#e9b98e", [path(f"M{cx},{cy - r - 14} L{cx - 13},{cy} L{cx},{cy} Z"), path(f"M{cx},{cy + r + 14} L{cx + 13},{cy} L{cx},{cy} Z"),
                              path(f"M{cx - r - 14},{cy} L{cx},{cy + 13} L{cx},{cy} Z"), path(f"M{cx + r + 14},{cy} L{cx},{cy - 13} L{cx},{cy} Z")],
                  d=0.6, wob=0.12))
    diag = [path(f"M{cx + 44 * math.cos(a):.1f},{cy + 44 * math.sin(a):.1f} L{cx + 7 * math.cos(a + 1.2):.1f},{cy + 7 * math.sin(a + 1.2):.1f} "
                 f"L{cx + 7 * math.cos(a - 1.2):.1f},{cy + 7 * math.sin(a - 1.2):.1f} Z") for a in [math.pi / 4 + i * math.pi / 2 for i in range(4)]]
    b.append(wash("#7fa6c0", diag, d=0.6, wob=0.12))
    b.append(wash("#c0603a", [circle(cx, cy, 5)], d=0.9, wob=0.05))
    # --- snow cloud, top middle, over the gutter-side of the left page
    b.append(wash("#c7cfdc", [path("M604,84 Q596,56 626,52 Q634,24 668,30 Q690,10 716,30 Q748,26 750,54 Q776,62 764,84 Z")],
                  d=0.6, edge=1.3, wob=0.4))
    flakes = []
    for x, y, s in ((626, 108, 6), (664, 128, 5), (706, 112, 7), (744, 134, 5), (686, 162, 6), (640, 172, 4), (730, 186, 5),
                    (600, 136, 4), (760, 104, 4)):
        flakes.append(" ".join(f"M{x - s * math.cos(a):.1f},{y - s * math.sin(a):.1f} L{x + s * math.cos(a):.1f},{y + s * math.sin(a):.1f}"
                               for a in (0, math.pi / 3, 2 * math.pi / 3)))
    b.append(ink("#8fa9c8", [path(" ".join(flakes))], d=0.7, w=2, wob=0.1))
    # --- New York: little skyline with an elevated track, right page bottom-left
    bx0, base = 852, 708
    blds = []
    rows = [(0, 52, 84), (56, 44, 124), (104, 58, 76), (166, 40, 150), (210, 54, 100), (268, 40, 118)]
    for dx, w, h in rows:
        x = bx0 + dx
        blds.append(path(f"M{x},{base} L{x},{base - h} L{x + w},{base - h} L{x + w},{base} Z"))
    cols = ["#c98b6e", "#9fb0c8", "#e2c08a", "#b9a3c9", "#d59c8a", "#a9bfa8"]
    for bl, c in zip(blds, cols):
        b.append(wash(c, [bl], d=0.62, edge=1.2, wob=0.3, gran=0.2))
    wins = []
    for dx, w, h in rows:
        for yy in range(base - h + 14, base - 10, 18):
            for xx in range(bx0 + dx + 8, bx0 + dx + w - 8, 14):
                if rnd.random() < 0.7:
                    wins.append(path(f"M{xx},{yy} L{xx + 6},{yy} L{xx + 6},{yy + 8} L{xx},{yy + 8} Z"))
    b.append(wash("#f4d98a", wins, d=0.6, wob=0.08))
    # the J line: an elevated track sweeping in from the gutter
    track = [(770, 846), (880, 812), (1000, 790), (1130, 790), (1200, 800)]
    tr = smooth_open(track)
    b.append(ink("#7b6f80", [path(tr), path(smooth_open([(x, y + 12) for x, y in track]))], d=0.65, w=2.4, wob=0.15))
    posts = " ".join(f"M{x},{y + 12} L{x},{y + 46}" for x, y in ((820, 832), (920, 803), (1030, 790), (1140, 792)))
    b.append(ink("#7b6f80", [path(posts)], d=0.55, w=3, wob=0.15))
    # --- the trail: a dotted path in date order, from the title to February
    route = [(566, 150), (560, 196), (470, 206), (330, 206), (268, 222), (262, 290), (256, 360), (244, 430), (252, 500),
             (262, 570), (278, 640), (300, 720), (306, 800), (318, 880), (380, 924), (520, 934), (660, 928), (760, 912),
             (840, 892), (900, 872), (980, 860), (1100, 858), (1170, 820), (1200, 740), (1210, 640), (1250, 560),
             (1300, 500), (1312, 420), (1308, 330), (1316, 270), (1340, 230), (1400, 216), (1470, 236), (1500, 290),
             (1494, 360), (1500, 430), (1480, 500), (1440, 540)]
    trail = ink(PATH_C, [path(smooth_open(route))], d=0.8, w=5, wob=0.15)
    b.append(trail.replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="0.1 13"'))
    route2 = [(1336, 852), (1380, 892), (1430, 914)]
    b.append(ink(PATH_C, [path(smooth_open(route2))], d=0.8, w=5, wob=0.15)
             .replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="0.1 13"'))
    # start flag and the X for February
    b.append(ink("#6b4a36", [path("M566,152 L566,102")], d=0.8, w=2.6, wob=0.05))
    b.append(wash("#c0603a", [path("M567,102 L596,112 L567,124 Z")], d=0.85, wob=0.1))
    b.append(ink("#c0603a", [path("M1450,904 L1478,932 M1478,904 L1450,932")], d=0.9, w=5, wob=0.1))
    # stop markers: little rings where the trail passes each day's place
    rings = [(262, 300), (258, 548), (318, 880), (1100, 858), (1316, 270), (1440, 540)]
    b.append(ink(PATH_C, [circle(x, y, 7) for x, y in rings], d=0.75, w=2.6, wob=0.1))
    # tiny matcha cup at the Jan 6 stop
    mx, my = 222, 548
    b.append(wash("#f2ede4", [path(f"M{mx - 12},{my - 10} L{mx + 12},{my - 10} L{mx + 9},{my + 10} L{mx - 9},{my + 10} Z")],
                  d=0.4, edge=1.5, wob=0.1))
    b.append(wash("#9cc26a", [ellipse(mx, my - 9, 11, 3.5)], d=0.8, wob=0.08))
    b.append(ink("#a89c95", [path(f"M{mx - 12},{my - 10} L{mx - 9},{my + 10} L{mx + 9},{my + 10} L{mx + 12},{my - 10}"),
                             path(f"M{mx - 6},{my - 18} q3,-6 0,-10 M{mx + 3},{my - 18} q3,-6 0,-10")], d=0.5, w=1.8, wob=0.15))
    # trees scattered along the way (kept off the text)
    spots = [(212, 238, 0.9), (232, 252, 0.7), (40, 268, 0.6), (318, 610, 0.8), (334, 628, 0.6), (726, 640, 0.9), (744, 660, 0.7),
             (708, 300, 0.7), (735, 470, 0.8), (752, 488, 0.6), (790, 260, 0.7), (806, 280, 0.9), (796, 520, 0.8),
             (1236, 470, 0.8), (1258, 488, 0.6), (1270, 230, 0.7), (1390, 300, 0.8), (1410, 318, 0.6), (1360, 480, 0.7),
             (812, 912, 0.6), (430, 900, 0.7), (450, 912, 0.5), (1160, 912, 0.7), (1180, 930, 0.5)]
    tops, trunks = [], []
    for x, y, s in spots:
        t, k = tree(x, y, s * 1.2)
        tops.append(t)
        trunks.append(k)
    b.append(wash("#86b373", tops, d=0.6, wob=0.2, gran=0.15))
    b.append(wash("#8a6a52", trunks, d=0.7, wob=0.1))
    # a hot-air balloon drifting over, and a few birds
    hx, hy = 960, 520
    b.append(wash("#e0816a", [path(f"M{hx},{hy + 44} Q{hx - 42},{hy + 10} {hx - 40},{hy - 18} Q{hx - 36},{hy - 54} {hx},{hy - 56} "
                                    f"Q{hx + 36},{hy - 54} {hx + 40},{hy - 18} Q{hx + 42},{hy + 10} {hx},{hy + 44} Z")], d=0.7, wob=0.2))
    b.append(wash("#f4d27a", [path(f"M{hx},{hy + 44} Q{hx - 16},{hy + 10} {hx - 14},{hy - 18} Q{hx - 10},{hy - 54} {hx},{hy - 56} "
                                    f"Q{hx + 10},{hy - 54} {hx + 14},{hy - 18} Q{hx + 16},{hy + 10} {hx},{hy + 44} Z")], d=0.7, wob=0.2))
    b.append(ink("#8a6a52", [path(f"M{hx - 20},{hy + 30} L{hx - 9},{hy + 58} M{hx + 20},{hy + 30} L{hx + 9},{hy + 58}")], d=0.6, w=1.8, wob=0.1))
    b.append(wash("#a9794e", [path(f"M{hx - 10},{hy + 56} L{hx + 10},{hy + 56} L{hx + 8},{hy + 72} L{hx - 8},{hy + 72} Z")], d=0.8, wob=0.1))
    birds = " ".join(f"M{x - 8},{y} q4,-6 8,0 q4,-6 8,0" for x, y in ((1060, 486), (1082, 500), (1050, 512), (860, 430)))
    b.append(ink("#6b5a52", [path(birds)], d=0.6, w=2, wob=0.15))
    # a couple of soft hills for ground
    b.append(wash("#cfe0b8", [path("M1180,560 Q1240,520 1300,548 Q1340,520 1380,552 L1380,566 L1180,566 Z"),
                              path("M690,700 Q730,670 770,696 L770,708 L690,708 Z")], d=0.35, soft=0.4))
    return svg(W, H, "".join(b))


PIECES = {"concept_c_map": (jan_map, 3072)}

if __name__ == "__main__":
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
