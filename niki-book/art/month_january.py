"""January: "a little world", one panorama that runs along the bottom of the whole spread.

The month's moments live inside one landscape at tiny scale (warm sea on the left, a beach town in the
middle, a snowy city at dusk on the right), so the spread reads as a single picture-book page.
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
    rnd = random.Random(3)
    b = []
    # ------------------------------------------------ paper kept white: snow, train, waves, window glow
    snow = []
    for _ in range(70):
        x, y = rnd.uniform(900, 1530), rnd.uniform(40, 300)
        snow.append(circle(round(x), round(y), round(rnd.uniform(2.2, 4.2), 1)))
    train = rect(1126, 188, 1330, 238)
    b.append(f'<g reserve="snow">{"".join(snow)}</g>')
    b.append('<g reserve="twin">' + "".join(rect(x, 197, x + 22, 212) for x in range(1142, 1290, 32)) + '</g>')
    b.append(f'<g reserve="train">{train}{rect(880, 236, 1536, 246)}{rect(1352, 182, 1450, 266)}</g>')
    waves = " ".join(f"M{x},{y} q12,-7 24,0 q12,7 24,0" for x, y in
                     ((40, 262), (150, 252), (300, 258), (90, 296), (340, 284), (200, 306), (390, 302), (330, 314)))
    b.append(f'<g reserve="waves">{stroke(waves, 3.4)}</g>')

    # ------------------------------------------------ sky: warm on the left, dusk over the city
    b.append(wash(BUTTER, [blob(230, 170, 300, 150, seed=2, amp=0.1)], d=0.32, soft=0.65, wob=0.5))
    b.append(wash(PEACH, [blob(560, 210, 260, 110, seed=5, amp=0.12)], d=0.22, soft=0.65, wob=0.5))
    b.append(wash("#c9cbe6", [blob(1230, 190, 330, 160, seed=8, amp=0.1)], d=0.42, soft=0.6, wob=0.5,
                  extra='keepout="snow,train"'))
    b.append(wash("#9fa8d4", [blob(1290, 140, 230, 100, seed=11, amp=0.14)], d=0.3, soft=0.6, wob=0.5,
                  extra='keepout="snow,train"'))
    b.append(wash("#f2b04a", [circle(140, 120, 34)], d=0.75, wob=0.2, edge=1.2))
    b.append(wash("#f7d779", [circle(140, 120, 60)], d=0.25, soft=0.6))
    b.append(wash("#f2cf5b", [star(x, y, r) for x, y, r in ((1010, 80, 9), (1180, 60, 7), (1420, 86, 10), (1500, 150, 6),
                                                            (1330, 50, 6), (1090, 140, 5))], d=0.85, wob=0.1))

    # a crescent moon over the city, gulls over the sea
    b.append(wash("#f2cf5b", [path("M1010,70 A34,34 0 1,0 1052,124 A28,28 0 1,1 1010,70 Z")], d=0.8, wob=0.1))
    b.append(ink("#6b6f80", [path("M300,150 q8,-8 16,0 q8,-8 16,0 M350,120 q6,-6 12,0 q6,-6 12,0 M600,110 q7,-7 14,0 q7,-7 14,0")],
                 d=0.55, w=2.2, wob=0.15))

    # ------------------------------------------------ ground: sand turning to snow
    b.append(wash("#7cc0c6", [path("M0,236 Q220,224 420,240 Q462,262 470,300 Q380,322 260,320 Q120,334 0,336 Z")],
                  d=0.6, edge=1.2, wob=0.4, gran=0.25, extra='keepout="waves,swim" dry="0"'))
    b.append(wash("#4f9fb0", [path("M0,240 Q220,230 410,244 Q420,252 420,258 Q220,248 0,262 Z")], d=0.35, soft=0.4, wob=0.4))
    b.append(wash("#efd6a2", [path(f"M0,336 Q120,330 260,320 Q380,322 470,300 Q700,296 860,316 Q900,360 850,400 Q800,430 760,440 L0,440 Z")],
                  d=0.55, edge=1.0, wob=0.5, gran=0.2, extra='dry="0"'))
    b.append(wash("#c7d4e6", [path("M820,330 Q1100,300 1536,312 L1536,440 L740,440 Q830,400 820,330 Z")], d=0.42, soft=0.35, wob=0.6, extra='dry="0"'))
    b.append(wash("#c7d4e6", [blob(1000, 404, 160, 26, seed=4), blob(1300, 380, 180, 22, seed=6), blob(1480, 420, 90, 18, seed=9)],
                  d=0.3, soft=0.5, wob=0.5))

    # ------------------------------------------------ the warm sea: a sailboat, the little swimmer waving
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
    # a little cactus and an agave on the Mexican shore
    b.append(wash("#7ca870", [stroke("M70,372 L70,330", 12), stroke("M70,352 Q56,352 56,338", 8),
                              stroke("M70,346 Q84,346 84,332", 8)], d=0.75, wob=0.2))
    b.append(wash("#9aa3b8", [ellipse(72, 376, 22, 5)], d=0.35, soft=0.4))

    # ------------------------------------------------ the beach town: palms, the grand hotel, a striped umbrella
    hotel = rect(500, 250, 660, 314)
    b.append(wash("#f4e6cc", [hotel, rect(512, 212, 550, 250), rect(610, 212, 648, 250)], d=0.6, edge=1.2, wob=0.25))
    b.append(wash("#c9714a", [path("M506,214 L531,186 L556,214 Z"), path("M604,214 L629,186 L654,214 Z"),
                              path("M494,252 L666,252 L656,244 L504,244 Z")], d=0.8, wob=0.2))
    wins = [path(f"M{x},{y + 10} L{x},{y + 3} Q{x + 4},{y - 2} {x + 8},{y + 3} L{x + 8},{y + 10} Z")
            for y in (262, 284) for x in range(512, 652, 18)]
    wins += [path(f"M{x},{y + 10} L{x},{y + 3} Q{x + 4},{y - 2} {x + 8},{y + 3} L{x + 8},{y + 10} Z")
             for x, y in ((527, 222), (625, 222))]
    b.append(wash("#8aa6bd", wins, d=0.6, wob=0.1))
    b.append(wash("#9aa3b8", [ellipse(580, 318, 96, 7)], d=0.3, soft=0.4))
    for x, y, h, lean, s in ((470, 332, 118, -0.12, 0.9), (696, 330, 96, 0.1, 0.75), (846, 334, 128, 0.15, 0.95)):
        tr, fr = palm(x, y, h, lean, s)
        b.append(wash("#a7784e", tr, d=0.7, wob=0.25))
        b.append(wash("#5f9a5c", fr, d=0.75, wob=0.3, gran=0.2))
        b.append(wash("#9aa3b8", [ellipse(x, y + 4, 26 * s, 5)], d=0.3, soft=0.4))
    # umbrella and towel
    b.append(wash("#e9877a", [path("M372,356 Q412,322 452,356 Z")], d=0.75, wob=0.15))
    b.append(wash("#f4f1ea", [path("M398,356 Q405,334 412,326 Q419,334 426,356 Z")], d=0.6, wob=0.1))
    b.append(wash("#6b5248", [stroke("M412,334 L412,396", 3.5)], d=0.7, wob=0.1))
    b.append(wash("#7fb3cf", [path("M426,388 L480,382 L486,398 L432,404 Z")], d=0.6, wob=0.15))

    # ------------------------------------------------ the snowy city at dusk
    bld = [(880, 186, 960, "#b98a7a"), (956, 150, 1040, "#a8b4c8"), (1036, 176, 1110, "#c79a86"),
           (1106, 120, 1180, "#9ea7c0"), (1176, 162, 1262, "#b98a7a"), (1258, 132, 1340, "#a6b0c4"),
           (1336, 158, 1468, "#c49283"), (1464, 110, 1536, "#9ea7c0")]
    for x0, top, x1, col in bld:
        b.append(wash(col, [rect(x0, top, x1, 330)], d=0.55, edge=1.1, wob=0.25, gran=0.2, extra='keepout="snow,train"'))
    # snow on the roofs
    b.append(wash("#dde5ef", [rect(x0 - 2, top - 5, x1 + 2, top + 3) for x0, top, x1, _ in bld], d=0.4, wob=0.3))
    lit = []
    for x0, top, x1, _ in bld:
        for y in range(top + 18, 312, 30):
            for x in range(x0 + 12, x1 - 14, 22):
                if (x0 <= 1360 <= x1 and 180 <= y <= 270) or 228 <= y <= 252:
                    continue
                lit.append(rect(x, y, x + 10, y + 14))
    b.append(wash("#f3cf72", lit, d=0.75, wob=0.1))
    # the dinner-party window: a big glowing window with string lights, candles, a little table
    b.append(wash("#f8d985", [rect(1356, 186, 1446, 262)], d=0.5, edge=1.3, wob=0.15))
    b.append(ink("#7a4a32", [rect(1356, 186, 1446, 262), path("M1401,186 L1401,262")], d=0.6, w=2.6, wob=0.1))
    b.append(ink("#7a4a32", [path("M1360,196 Q1380,206 1400,196 Q1420,206 1442,196")], d=0.5, w=1.4, wob=0.1))
    b.append(wash("#e9877a", [circle(x, y, 2.6) for x, y in ((1370, 201), (1386, 202), (1414, 202), (1430, 201))],
                  d=0.85, wob=0.05))
    b.append(wash("#a8613a", [rect(1366, 240, 1436, 246)], d=0.8, wob=0.05))
    b.append(wash("#f4f1ea", [rect(1378, 226, 1382, 240), rect(1418, 226, 1422, 240)], d=0.6, wob=0.05))
    b.append(wash("#f08a3c", [ellipse(1380, 222, 2, 4), ellipse(1420, 222, 2, 4)], d=0.9, wob=0.02))
    b.append(wash("#c0603c", [circle(1392, 236, 4), circle(1408, 236, 4)], d=0.7, wob=0.05))
    # stoops and a lamppost
    b.append(wash("#8d7b78", [path("M960,330 L1000,330 L1000,316 L990,316 L990,304 L970,304 Z")], d=0.6, wob=0.15))
    b.append(ink("#4a4a58", [path("M1066,332 L1066,262 Q1066,254 1074,254")], d=0.8, w=3, wob=0.1))
    b.append(wash("#fbe3a0", [circle(1078, 258, 16)], d=0.45, soft=0.6))
    b.append(wash("#f3cf72", [circle(1076, 258, 5)], d=0.9, wob=0.05))

    # the elevated track and the J train
    b.append(wash("#6c6f7e", [rect(880, 236, 1536, 246)], d=0.8, wob=0.15))
    b.append(wash("#6c6f7e", [rect(x, 246, x + 8, 330) for x in range(900, 1536, 120)] +
                  [path(f"M{x},250 L{x + 30},270 L{x + 30},274 L{x + 4},258 Z") for x in range(908, 1520, 120)],
                  d=0.65, wob=0.15, extra='keepout="train"'))
    b.append(wash("#8f9bb0", [path("M1130,236 L1130,200 Q1130,190 1140,190 L1318,190 Q1328,190 1328,200 L1328,236 Z")],
                  d=0.8, edge=1.2, wob=0.15, extra='keepout="twin"'))
    b.append(wash("#d4704a", [rect(1130, 222, 1328, 229)], d=0.9, wob=0.08))
    b.append(wash("#9b5a33", [circle(1304, 210, 9)], d=0.9, wob=0.05))
    b.append(wash("#3e3e4a", [circle(x, 238, 5) for x in (1156, 1172, 1286, 1302)], d=0.9, wob=0.05, extra='dry="0"'))
    b.append(ink("#b7bdc9", [path("M1112,206 L1126,206 M1106,216 L1126,216 M1114,226 L1126,226")], d=0.6, w=2.2, wob=0.2))

    rx, ry = 990, 368
    # the bin it is facing down
    bx = rx + 78
    b.append(wash("#7f8a8a", [path(f"M{bx - 16},{ry + 18} L{bx - 18},{ry - 14} L{bx + 18},{ry - 14} L{bx + 16},{ry + 18} Z")], d=0.6, wob=0.1))
    b.append(wash("#5c6464", [path(f"M{bx - 21},{ry - 14} L{bx + 21},{ry - 14} L{bx + 18},{ry - 21} L{bx - 18},{ry - 21} Z")], d=0.75, wob=0.05))
    b.append(ink("#5c6464", [path(f"M{bx - 8},{ry - 8} L{bx - 8},{ry + 14} M{bx},{ry - 8} L{bx},{ry + 14} M{bx + 8},{ry - 8} L{bx + 8},{ry + 14}")],
                 d=0.4, w=1.6, wob=0.1))
    b.append(wash("#9aa3b8", [ellipse(rx + 60, ry + 22, 70, 6)], d=0.35, soft=0.4))

    # ------------------------------------------------ a dotted trail of running footprints, beach to city
    prints = []
    for i in range(46):
        t = i / 45
        x = 330 + t * 1080
        y = 410 - 22 * math.sin(t * math.pi * 3.2) - 18 * t
        side = 1 if i % 2 else -1
        ang = math.degrees(math.atan2(-22 * math.cos(t * math.pi * 3.2) * math.pi * 3.2 / 1120, 1))
        prints.append(ellipse(round(x, 1), round(y + side * 5, 1), 6.5, 3.2, rot=round(ang, 1)))
    b.append(wash("#a28a74", prints[:20], d=0.55, wob=0.05))
    b.append(wash("#8c97b0", prints[20:], d=0.6, wob=0.05))

    # falling snowflakes in ink over the city
    flakes = [snowflake(x, y, r) for x, y, r in ((960, 60, 9), (1250, 92, 7), (1480, 210, 8), (1120, 30, 6),
                                                 (1380, 140, 6), (1520, 40, 9))]
    b.append(ink("#9cb2cc", [path(" ".join(flakes))], d=0.6, w=1.8, wob=0.1))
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


PIECES = {"jan_mitten_string": (jan_mitten_string, 700), "jan_world2": (jan_world, int(os.environ.get("WIDTH", 4000)))}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
