"""January: "a little world", one panorama that runs along the bottom of the whole spread.

The month's moments live inside one landscape at tiny scale, in the order they happened: a Mexican beach on
the left, the snowy city at dusk around the gutter, and West Palm Beach on the far right.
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


def jan_world():
    """Left to right in the order it happened: a Mexican beach (swim, raccoon standoff), the snowy city
    (wrong J train, dinner party), then West Palm Beach (the Breakers, the morning run)."""
    rnd = random.Random(3)
    b = []
    # ------------------------------------------------ paper kept white: snow, train, waves, window glow
    snow = []
    for _ in range(46):
        x, y = rnd.uniform(830, 1220), rnd.uniform(40, 300)
        snow.append(circle(round(x), round(y), round(rnd.uniform(2.2, 4.2), 1)))
    train = rect(906, 188, 1086, 238)
    win = rect(1126, 186, 1214, 262)
    b.append(f'<g reserve="snow">{"".join(snow)}</g>')
    b.append('<g reserve="twin">' + "".join(rect(x, 197, x + 22, 212) for x in range(922, 1060, 32)) + '</g>')
    b.append(f'<g reserve="train">{train}{rect(820, 236, 1240, 246)}{rect(1122, 182, 1218, 266)}</g>')
    waves = " ".join(f"M{x},{y} q12,-7 24,0 q12,7 24,0" for x, y in
                     ((40, 262), (150, 252), (300, 258), (90, 296), (340, 284), (200, 306), (390, 302), (330, 314)))
    waves2 = " ".join(f"M{x},{y} q10,-6 20,0 q10,6 20,0" for x, y in ((1262, 290), (1360, 286), (1470, 292)))
    b.append(f'<g reserve="waves">{stroke(waves, 3.4)}{stroke(waves2, 3)}</g>')
    b.append(f'<g reserve="picado">' + "".join(
        rect(x - 13, y, x + 13, y + 30) for x, y in ((250, 40), (300, 50), (350, 57), (400, 61), (450, 62),
                                                     (500, 60), (550, 55), (600, 47), (650, 37))) + '</g>')

    # ------------------------------------------------ sky: hot sun over Mexico, dusk over the city, Florida morning
    b.append(wash(BUTTER, [blob(260, 170, 330, 150, seed=2, amp=0.1)], d=0.34, soft=0.65, wob=0.5))
    b.append(wash(PEACH, [blob(580, 200, 220, 110, seed=5, amp=0.12)], d=0.22, soft=0.65, wob=0.5,
                  extra='keepout="picado"'))
    b.append(wash("#c9cbe6", [blob(1030, 190, 230, 160, seed=8, amp=0.1)], d=0.45, soft=0.55, wob=0.5,
                  extra='keepout="snow,train"'))
    b.append(wash("#9fa8d4", [blob(1060, 130, 170, 90, seed=11, amp=0.14)], d=0.3, soft=0.6, wob=0.5,
                  extra='keepout="snow,train"'))
    b.append(wash("#bfe0ea", [blob(1410, 180, 150, 130, seed=13, amp=0.1)], d=0.35, soft=0.6, wob=0.5))
    b.append(wash(PEACH, [blob(1420, 240, 140, 60, seed=14, amp=0.1)], d=0.2, soft=0.6, wob=0.5))
    b.append(wash("#f2b04a", [circle(140, 120, 34)], d=0.75, wob=0.2, edge=1.2))
    b.append(wash("#f7d779", [circle(140, 120, 60)], d=0.25, soft=0.6))
    b.append(wash("#f7c25a", [circle(1490, 70, 20)], d=0.7, wob=0.15, edge=1.1))
    b.append(wash("#f2cf5b", [star(x, y, r) for x, y, r in ((900, 80, 8), (1130, 50, 7), (1210, 120, 6), (980, 140, 5))],
                  d=0.85, wob=0.1))
    b.append(wash("#f2cf5b", [path("M840,70 A30,30 0 1,0 878,118 A25,25 0 1,1 840,70 Z")], d=0.8, wob=0.1))
    b.append(ink("#6b6f80", [path("M300,150 q8,-8 16,0 q8,-8 16,0 M350,122 q6,-6 12,0 q6,-6 12,0 "
                                  "M1330,120 q7,-7 14,0 q7,-7 14,0")], d=0.55, w=2.2, wob=0.15))

    # papel picado strung over the Mexican beach
    b.append(ink("#8a6a5a", [path("M226,40 Q450,76 676,34")], d=0.55, w=1.6, wob=0.1))
    cols = ("#e5508a", "#f2a23c", "#46b0a8", "#8a6fc8", "#e9603c", "#5aa0d8", "#f2cf3c", "#e5508a", "#46b0a8")
    for (x, y), c in zip(((250, 40), (300, 50), (350, 57), (400, 61), (450, 62), (500, 60), (550, 55), (600, 47), (650, 37)), cols):
        flag = path(f"M{x - 13},{y} L{x + 13},{y} L{x + 13},{y + 26} L{x + 9},{y + 30} L{x + 4},{y + 26} L{x},{y + 30} "
                    f"L{x - 4},{y + 26} L{x - 9},{y + 30} L{x - 13},{y + 26} Z")
        cut = [circle(x, y + 10, 3.2), path(f"M{x - 8},{y + 18} L{x - 4},{y + 14} L{x},{y + 18} L{x + 4},{y + 14} L{x + 8},{y + 18} "
                                            f"L{x + 4},{y + 22} L{x},{y + 18} L{x - 4},{y + 22} Z")]
        b.append(f'<g reserve="cut{x}">{"".join(cut)}</g>')
        b.append(wash(c, [flag], d=0.8, wob=0.1, extra=f'keepout="cut{x}" dry="0"'))

    # a dotted travel line over the whole panorama: mexico -> home -> florida
    dots = []
    for (x0, y0), (cx, cy), (x1, y1), n in (((330, 138), (560, 96), (800, 116), 30), ((1200, 86), (1300, 40), (1384, 96), 12)):
        for k in range(n + 1):
            t = k / n
            x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1
            y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y1
            dots.append(f"M{x:.1f},{y:.1f} l0.5,0")
    b.append(ink("#a8765e", [path(" ".join(dots))], d=0.75, w=5.5, wob=0.05))
    b.append(wash("#7a8aa8", [path("M1296,62 L1318,58 L1324,52 L1328,57 L1340,56 L1328,62 L1332,70 L1326,68 L1318,64 L1298,66 Z")],
                  d=0.8, wob=0.05))

    # ------------------------------------------------ ground: warm sand, the snowy city, Florida sand
    b.append(wash("#7cc0c6", [path("M0,236 Q220,224 420,240 Q462,262 470,300 Q380,322 260,320 Q120,334 0,336 Z")],
                  d=0.6, edge=1.2, wob=0.4, gran=0.25, extra='keepout="waves,swim" dry="0"'))
    b.append(wash("#4f9fb0", [path("M0,240 Q220,230 410,244 Q420,252 420,258 Q220,248 0,262 Z")], d=0.35, soft=0.4, wob=0.4))
    b.append(wash("#efd6a2", [path("M0,336 Q120,330 260,320 Q380,322 470,300 Q640,296 760,312 Q800,360 780,400 Q760,430 740,440 L0,440 Z")],
                  d=0.55, edge=1.0, wob=0.5, gran=0.2, extra='dry="0"'))
    b.append(wash("#c7d4e6", [path("M800,330 Q1000,306 1236,316 Q1250,380 1236,440 L740,440 Q810,400 800,330 Z")],
                  d=0.42, soft=0.35, wob=0.6, extra='dry="0"'))
    b.append(wash("#c7d4e6", [blob(960, 404, 120, 24, seed=4), blob(1150, 384, 80, 20, seed=6)], d=0.3, soft=0.5, wob=0.5))
    # Florida: a strip of Atlantic behind the hotel, sand in front
    b.append(f'<g reserve="hotel">{rect(1300, 244, 1460, 314)}{rect(1312, 206, 1350, 250)}{rect(1410, 206, 1448, 250)}</g>')
    b.append(wash("#7cc0c6", [path("M1262,272 Q1400,262 1536,268 L1536,304 Q1400,300 1256,310 Q1246,290 1262,272 Z")],
                  d=0.6, edge=1.1, wob=0.35, gran=0.2, extra='keepout="waves,hotel" dry="0"'))
    b.append(wash("#f3dfb0", [path("M1256,306 Q1400,298 1536,302 L1536,440 L1290,440 Q1250,420 1244,380 Q1240,330 1256,306 Z")],
                  d=0.55, edge=0.9, wob=0.5, gran=0.2, extra='dry="0"'))

    # ------------------------------------------------ Mexico: a sailboat, the little swimmer waving
    b.append(wash("#f4f1ea", [path("M392,228 L392,196 L412,226 Z")], d=0.35, edge=1.6, wob=0.15))
    b.append(wash("#c0603c", [path("M378,230 L420,230 L414,238 L384,238 Z")], d=0.75, wob=0.15))
    b.append(ink("#6b5248", [path("M392,196 L392,232")], d=0.6, w=1.6, wob=0.1))
    sx, sy = 236, 274
    b.append(f'<g reserve="swim">{circle(sx, sy, 15)}</g>')
    b.append(wash(SKIN, [circle(sx, sy, 15), stroke(f"M{sx + 20},{sy + 2} Q{sx + 32},{sy - 14} {sx + 30},{sy - 34}", 7),
                         circle(sx + 30, sy - 37, 5)], d=0.75, wob=0.1))
    b.append(wash("#e9877a", [path(f"M{sx - 15},{sy - 2} Q{sx - 14},{sy - 18} {sx},{sy - 17} Q{sx + 14},{sy - 18} {sx + 15},{sy - 2} "
                                   f"Q{sx},{sy - 9} {sx - 15},{sy - 2} Z")], d=0.85, wob=0.1))
    b.append(wash("#2a1f1c", [circle(sx - 5, sy + 1, 2), circle(sx + 5, sy + 1, 2)], d=1.0, wob=0.0, extra='dry="0"'))
    b.append(wash(BLUSH, [ellipse(sx - 9, sy + 6, 3.5, 2), ellipse(sx + 9, sy + 6, 3.5, 2)], d=0.5, soft=0.3))
    b.append(ink("#4f9fb0", [path(f"M{sx - 30},{sy + 14} q10,-6 20,0 q10,6 20,0 q10,-6 20,0 q10,6 20,0")], d=0.6, w=2.4, wob=0.2))
    # agaves on the shore
    for ax, ay, s in ((70, 380, 1.0), (118, 396, 0.7)):
        leaves = [path(f"M{ax - 5},{ay} Q{ax + dx * 0.3 * s - 4},{ay - h * 0.6 * s} {ax + dx * s},{ay - h * s} "
                       f"Q{ax + dx * 0.3 * s + 4},{ay - h * 0.5 * s} {ax + 5},{ay} Z")
                  for dx, h in ((-36, 30), (-22, 46), (-4, 56), (14, 48), (30, 34), (40, 16), (-42, 12))]
        b.append(wash("#6f9c88", leaves, d=0.75, wob=0.15, gran=0.2))
        b.append(wash("#9aa3b8", [ellipse(ax, ay + 3, 30 * s, 5)], d=0.3, soft=0.4))
    # a palapa (thatched beach umbrella) with two towels and a beach bag
    px, py = 520, 352
    b.append(wash("#8a6a4a", [stroke(f"M{px},{py - 76} L{px},{py + 10}", 5)], d=0.75, wob=0.1))
    b.append(wash("#c79a52", [path(f"M{px - 66},{py - 44} Q{px - 30},{py - 70} {px},{py - 102} Q{px + 30},{py - 70} {px + 66},{py - 44} "
                                   f"Q{px},{py - 34} {px - 66},{py - 44} Z")], d=0.9, wob=0.25, gran=0.35))
    fringe = " ".join(f"M{x},{py - 40 - (1 - ((x - px) / 66) ** 2) * 4:.1f} l{(x - px) * 0.03:.1f},12" for x in range(px - 62, px + 64, 7))
    b.append(ink("#9a7440", [path(fringe)], d=0.6, w=2, wob=0.2))
    b.append(ink("#9a7440", [path(f"M{px - 44},{py - 52} Q{px},{py - 64} {px + 44},{py - 52} M{px - 24},{py - 72} Q{px},{py - 80} {px + 24},{py - 72}")],
                 d=0.45, w=1.6, wob=0.2))
    b.append(wash("#9aa3b8", [ellipse(px, py + 10, 66, 9)], d=0.3, soft=0.5))
    b.append(wash("#e9877a", [path(f"M{px - 62},{py + 18} L{px - 8},{py + 12} L{px - 4},{py + 28} L{px - 58},{py + 34} Z")], d=0.6, wob=0.15))
    b.append(wash("#7fb3cf", [path(f"M{px + 4},{py + 14} L{px + 58},{py + 18} L{px + 56},{py + 34} L{px + 2},{py + 30} Z")], d=0.6, wob=0.15))
    # the snack the raccoon wants: a striped beach bag spilling chips
    bx, by = 676, 392
    b.append(wash("#f2a23c", [path(f"M{bx - 20},{by + 16} L{bx - 16},{by - 14} L{bx + 16},{by - 14} L{bx + 20},{by + 16} Z")], d=0.75, wob=0.1))
    b.append(wash("#46b0a8", [rect(bx - 18, by - 6, bx + 18, by - 1), rect(bx - 19, by + 5, bx + 19, by + 10)], d=0.7, wob=0.05))
    b.append(ink("#8a6a4a", [path(f"M{bx - 10},{by - 14} Q{bx},{by - 32} {bx + 10},{by - 14}")], d=0.7, w=2.2, wob=0.1))
    b.append(wash("#f2cf5b", [circle(bx - 28, by + 14, 4), circle(bx - 36, by + 18, 3.5), circle(bx - 24, by + 20, 3)], d=0.8, wob=0.1))
    b.append(wash("#9aa3b8", [ellipse(bx - 40, by + 20, 66, 6)], d=0.35, soft=0.4))

    # ------------------------------------------------ the snowy city at dusk
    bld = [(820, 186, 890, "#b98a7a"), (886, 150, 960, "#a8b4c8"), (956, 176, 1024, "#c79a86"),
           (1020, 124, 1090, "#9ea7c0"), (1086, 162, 1120, "#b98a7a"), (1116, 140, 1236, "#c49283")]
    for x0, top, x1, col in bld:
        b.append(wash(col, [rect(x0, top, x1, 330)], d=0.55, edge=1.1, wob=0.25, gran=0.2, extra='keepout="snow,train"'))
    b.append(wash("#dde5ef", [rect(x0 - 2, top - 5, x1 + 2, top + 3) for x0, top, x1, _ in bld], d=0.4, wob=0.3))
    lit = []
    for x0, top, x1, _ in bld:
        for y in range(top + 18, 312, 30):
            for x in range(x0 + 12, x1 - 14, 22):
                if (x0 <= 1170 <= x1 and 176 <= y <= 270) or 228 <= y <= 252:
                    continue
                lit.append(rect(x, y, x + 10, y + 14))
    b.append(wash("#f3cf72", lit, d=0.75, wob=0.1))
    # the dinner-party window: string lights, candles, a little table
    b.append(wash("#f8d985", [win], d=0.5, edge=1.3, wob=0.15))
    b.append(ink("#7a4a32", [win, path("M1170,186 L1170,262")], d=0.6, w=2.6, wob=0.1))
    b.append(ink("#7a4a32", [path("M1130,196 Q1150,206 1170,196 Q1190,206 1210,196")], d=0.5, w=1.4, wob=0.1))
    b.append(wash("#e9877a", [circle(x, 201, 2.6) for x in (1140, 1156, 1184, 1200)], d=0.85, wob=0.05))
    b.append(wash("#a8613a", [rect(1136, 240, 1204, 246)], d=0.8, wob=0.05))
    b.append(wash("#f4f1ea", [rect(1148, 226, 1152, 240), rect(1188, 226, 1192, 240)], d=0.6, wob=0.05))
    b.append(wash("#f08a3c", [ellipse(1150, 222, 2, 4), ellipse(1190, 222, 2, 4)], d=0.9, wob=0.02))
    b.append(wash("#c0603c", [circle(1162, 236, 4), circle(1178, 236, 4)], d=0.7, wob=0.05))
    # stoop and a lamppost
    b.append(wash("#8d7b78", [path("M900,330 L940,330 L940,316 L930,316 L930,304 L910,304 Z")], d=0.6, wob=0.15))
    b.append(ink("#4a4a58", [path("M1000,332 L1000,262 Q1000,254 1008,254")], d=0.8, w=3, wob=0.1))
    b.append(wash("#fbe3a0", [circle(1012, 258, 16)], d=0.45, soft=0.6))
    b.append(wash("#f3cf72", [circle(1010, 258, 5)], d=0.9, wob=0.05))
    # the elevated track and the J train
    b.append(wash("#6c6f7e", [rect(820, 236, 1240, 246)], d=0.8, wob=0.15))
    b.append(wash("#6c6f7e", [rect(x, 246, x + 8, 330) for x in range(840, 1240, 110)] +
                  [path(f"M{x},250 L{x + 30},270 L{x + 30},274 L{x + 4},258 Z") for x in range(848, 1220, 110)],
                  d=0.65, wob=0.15, extra='keepout="train"'))
    b.append(wash("#8f9bb0", [path("M910,236 L910,200 Q910,190 920,190 L1074,190 Q1084,190 1084,200 L1084,236 Z")],
                  d=0.8, edge=1.2, wob=0.15, extra='keepout="twin"'))
    b.append(wash("#d4704a", [rect(910, 222, 1084, 229)], d=0.9, wob=0.08))
    b.append(wash("#9b5a33", [circle(1062, 210, 9)], d=0.9, wob=0.05))
    b.append(wash("#3e3e4a", [circle(x, 238, 5) for x in (936, 952, 1042, 1058)], d=0.9, wob=0.05, extra='dry="0"'))
    b.append(ink("#b7bdc9", [path("M892,206 L906,206 M886,216 L906,216 M894,226 L906,226")], d=0.6, w=2.2, wob=0.2))
    flakes = [snowflake(x, y, r) for x, y, r in ((860, 50, 8), (1020, 92, 7), (1190, 40, 7), (950, 26, 6), (1230, 150, 6))]
    b.append(ink("#9cb2cc", [path(" ".join(flakes))], d=0.6, w=1.8, wob=0.1))

    # ------------------------------------------------ West Palm Beach: the Breakers, palms, the morning run
    hotel = rect(1300, 250, 1460, 314)
    b.append(wash("#f4e6cc", [hotel, rect(1312, 212, 1350, 250), rect(1410, 212, 1448, 250)], d=0.6, edge=1.2, wob=0.25))
    b.append(wash("#c9714a", [path("M1306,214 L1331,186 L1356,214 Z"), path("M1404,214 L1429,186 L1454,214 Z"),
                              path("M1294,252 L1466,252 L1456,244 L1304,244 Z")], d=0.8, wob=0.2))
    wins = [path(f"M{x},{y + 10} L{x},{y + 3} Q{x + 4},{y - 2} {x + 8},{y + 3} L{x + 8},{y + 10} Z")
            for y in (262, 284) for x in range(1312, 1452, 18)]
    wins += [path(f"M{x},{y + 10} L{x},{y + 3} Q{x + 4},{y - 2} {x + 8},{y + 3} L{x + 8},{y + 10} Z")
             for x, y in ((1327, 222), (1425, 222))]
    b.append(wash("#8aa6bd", wins, d=0.6, wob=0.1))
    b.append(wash("#9aa3b8", [ellipse(1380, 318, 96, 7)], d=0.3, soft=0.4))
    for x, y, h, lean, s in ((1270, 334, 112, -0.1, 0.85), (1494, 332, 120, 0.12, 0.9)):
        tr, fr = palm(x, y, h, lean, s)
        b.append(wash("#a7784e", tr, d=0.7, wob=0.25))
        b.append(wash("#5f9a5c", fr, d=0.75, wob=0.3, gran=0.2))
        b.append(wash("#9aa3b8", [ellipse(x, y + 4, 26 * s, 5)], d=0.3, soft=0.4))
    # footprints of the run along the sand
    prints = []
    for i in range(18):
        t = i / 17
        x = 1262 + t * 190
        y = 408 - 14 * math.sin(t * math.pi * 1.6)
        side = 1 if i % 2 else -1
        prints.append(ellipse(round(x, 1), round(y + side * 5, 1), 6.5, 3.2))
    b.append(wash("#a28a74", prints, d=0.55, wob=0.05))
    return svg(W, H, "".join(b))


def jan_mitten_string():
    """A giant mitten dangling on a length of red yarn from the top of the page."""
    m = path("M100,650 L100,540 Q100,460 160,460 Q210,462 212,530 L214,560 Q240,530 262,550 Q276,570 246,600 L214,632 L214,650 Z")
    cuff = path("M92,636 L222,636 L222,676 L92,676 Z")
    return svg(300, 700, "".join([
        ink("#c9473f", [path("M196,0 Q178,120 200,240 Q222,360 196,470")], d=0.7, w=3, wob=0.3),
        wash("#d9534f", [m], d=0.8, edge=1.1, wob=0.25, gran=0.15),
        wash("#f4efe6", [cuff], d=0.45, edge=1.5, wob=0.25),
        wash("#f4efe6", [circle(130, 550, 9), circle(170, 520, 9), circle(160, 590, 9)], d=0.55, wob=0.1)]))


PIECES = {"jan_mitten_string": (jan_mitten_string, 700), "jan_world3": (jan_world, int(os.environ.get("WIDTH", 4000)))}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
