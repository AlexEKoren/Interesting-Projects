"""Concept D, "one big moment": a near full-page painting of the month's best day, plus tiny spot drawings.

Run from niki-book/:  python3 art/concept_d.py [key ...]
"""
import math
import os
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, stroke, solid, wash, ink, path, ellipse, circle, svg, watercolor, face_kit
from storybook import INKC, PEACH, SKY, BUTTER, SKIN, PONY

SHADOW = "#9aa3b8"


def ragged(x0, y0, x1, y1, seed=3, amp=10, step=26):
    """A rectangle whose right edge (the gutter side) and bottom wander, so the painting fades out loosely."""
    import random
    r = random.Random(seed)
    pts = [(x0, y0), (x1 + r.uniform(-amp, amp), y0)]
    y = y0
    while y < y1 - step:
        y += step
        pts.append((x1 + r.uniform(-amp, amp), y))
    pts.append((x0, y1))
    return path("M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts) + " Z")


def palm(x, y, h, lean, s=1.0):
    tx, ty = x + lean * h, y - h
    trunk = stroke(f"M{x},{y} Q{x + lean * h * 0.15},{y - h * 0.55} {tx},{ty}", 20 * s)
    fronds = []
    for a, ln in ((-170, 150), (-140, 135), (-105, 110), (-65, 125), (-30, 150), (-5, 135), (200, 120), (165, 125)):
        r = math.radians(a)
        ex, ey = tx + math.cos(r) * ln * s, ty + math.sin(r) * ln * s + 40 * s
        cx, cy = tx + math.cos(r) * ln * s * 0.5, ty + math.sin(r) * ln * s * 0.5 - 22 * s
        fronds.append(path(f"M{tx},{ty} Q{cx},{cy - 16 * s} {ex},{ey} Q{cx},{cy + 14 * s} {tx},{ty + 6 * s} Z"))
    rings = " ".join(f"M{x + lean * h * k - 9 * s:.0f},{y - h * k:.0f} q9,5 18,0" for k in (0.12, 0.26, 0.4, 0.54, 0.68, 0.82))
    return trunk, fronds, rings, (tx, ty)


def cd_big():
    """Jan 2 in Mexico: a swim in a huge turquoise sea, and a raccoon-sized standoff brewing on the sand."""
    W, H = 768, 960
    b = []
    HZ, SHORE = 500, 742
    # swimmer reserves so the sea flows around her
    sx, sy, sc = 300, 600, 0.62
    face = ellipse(sx, sy, 56 * sc, 58 * sc)
    arm = [stroke(f"M{sx - 82 * sc},{sy + 50 * sc} Q{sx - 98 * sc},{sy - 4 * sc} {sx - 104 * sc},{sy - 50 * sc}", 20 * sc),
           circle(sx - 106 * sc, sy - 64 * sc, 15 * sc)]
    hair = path(f"M{sx - 56 * sc},{sy + 2 * sc} Q{sx - 64 * sc},{sy - 64 * sc} {sx},{sy - 68 * sc} "
                f"Q{sx + 64 * sc},{sy - 64 * sc} {sx + 56 * sc},{sy + 2 * sc} Q{sx + 40 * sc},{sy - 40 * sc} {sx},{sy - 38 * sc} "
                f"Q{sx - 38 * sc},{sy - 38 * sc} {sx - 56 * sc},{sy + 2 * sc} Z")
    pony = path(f"M{sx + 50 * sc},{sy - 40 * sc} Q{sx + 92 * sc},{sy - 54 * sc} {sx + 120 * sc},{sy - 28 * sc} "
                f"Q{sx + 136 * sc},{sy - 8 * sc} {sx + 128 * sc},{sy + 22 * sc} Q{sx + 116 * sc},{sy + 2 * sc} {sx + 96 * sc},{sy - 6 * sc} "
                f"Q{sx + 74 * sc},{sy - 14 * sc} {sx + 52 * sc},{sy - 14 * sc} Z")
    b.append(f'<g reserve="swim">{face}{"".join(arm)}{hair}{pony}</g>')
    b.append(f'<g reserve="sun">{circle(560, 250, 74)}</g>')
    trunk, fronds, rings, top = palm(40, 1000, 520, 0.22, s=1.05)
    b.append(f'<g reserve="palm">{trunk}{"".join(fronds)}</g>')
    clouds = []
    for cx, cy, s in ((170, 300, 1.0), (650, 420, 0.7), (420, 140, 0.6)):
        clouds += [ellipse(cx, cy, 90 * s, 24 * s), ellipse(cx - 40 * s, cy - 16 * s, 46 * s, 26 * s),
                   ellipse(cx + 34 * s, cy - 20 * s, 54 * s, 32 * s)]
    b.append(f'<g reserve="cloud">{"".join(clouds)}</g>')
    # sky: pale wash, warm glow low near the horizon, a big soft sun
    b.append(wash("#d6e8f1", [path(f"M-20,-20 L800,-20 L800,{HZ + 10} L-20,{HZ + 10} Z")], d=0.5, soft=0.4, wob=0.5,
                  extra='keepout="sun,palm,cloud" dry="0"'))
    b.append(wash("#f8dcc0", [ellipse(470, HZ - 10, 520, 90)], d=0.3, soft=0.85, extra='keepout="sun,palm,cloud" dry="0"'))
    b.append(wash("#f6d36b", [circle(560, 250, 74)], d=0.75, edge=1.2, wob=0.25, extra='dry="0"'))
    b.append(wash("#fbe7a8", [circle(560, 250, 130)], d=0.25, soft=0.7, extra='keepout="sun"'))
    for cx, cy, s in ((170, 300, 1.0), (650, 420, 0.7), (420, 140, 0.6)):
        b.append(wash("#c9cde6", [ellipse(cx, cy + 4 * s, 88 * s, 14 * s)], d=0.3, soft=0.5, wob=0.3, extra='dry="0"'))
    b.append(ink("#7a8590", [path("M120,404 q10,-9 20,0 q10,-9 20,0 M200,372 q7,-6 14,0 q7,-6 14,0 M650,170 q8,-7 16,0 q8,-7 16,0")],
                 d=0.55, w=2.4, wob=0.3))
    # a little sailboat far out
    b.append(wash("#f4efe6", [path("M640,486 L640,438 L668,486 Z")], d=0.5, edge=1.5, wob=0.1))
    b.append(wash("#c96a4a", [path("M626,488 L676,488 L668,498 L634,498 Z")], d=0.7, wob=0.1))
    # sea: deep at the horizon, clearer toward the shore
    sea = f"M-20,{HZ} " + " ".join(f"Q{x + 32},{HZ - 6} {x + 64},{HZ}" for x in range(-20, 800, 64)) + \
          f" L800,{HZ} L800,{SHORE} " + " ".join(f"Q{x - 30},{SHORE + 16} {x - 60},{SHORE}" for x in range(800, -40, -60)) + " Z"
    b.append(wash("#56b8c4", [path(sea)], d=0.72, edge=1.0, wob=0.4, gran=0.2, extra='keepout="swim,palm" dry="0"'))
    b.append(wash("#2f8fa6", [path(f"M-20,{HZ} L800,{HZ} L800,{HZ + 70} Q380,{HZ + 96} -20,{HZ + 70} Z")], d=0.45, soft=0.5,
                  extra='keepout="swim,palm" dry="0"'))
    b.append(wash("#9fe0e0", [ellipse(380, SHORE - 30, 460, 48)], d=0.3, soft=0.6, extra='keepout="swim,palm" dry="0"'))
    # swimmer
    b.append(wash(SKIN, [face] + arm, d=0.7, edge=0.9, wob=0.3, gran=0.1))
    b.append(wash(PONY, [hair, pony], d=0.75, edge=1.0, wob=0.3))
    b.append(wash("#8fd3d8", [path(f"M{sx - 60 * sc},{sy + 44 * sc} Q{sx},{sy + 66 * sc} {sx + 60 * sc},{sy + 44 * sc} "
                                   f"Q{sx},{sy + 30 * sc} {sx - 60 * sc},{sy + 44 * sc} Z")], d=0.5, soft=0.2))
    b += face_kit(sx, sy - 10 * sc, sc=0.9 * sc, cheek_dx=34)
    rip = " ".join(f"M{sx + dx},{sy + dy} q{w / 2},-8 {w},0" for dx, dy, w in
                   ((-120, 52, 50), (60, 50, 56), (-60, 80, 44), (30, 84, 60), (-150, 16, 34), (90, 20, 36)))
    b.append(ink("#e9f6f6", [path(rip)], d=0.8, w=3, wob=0.3))
    waves = " ".join(f"M{x},{y} q14,-9 28,0 q14,-9 28,0" for x, y in
                     ((60, 560), (520, 556), (600, 620), (120, 660), (460, 690), (640, 700), (40, 720), (230, 520), (380, 540)))
    b.append(ink("#2f8f98", [path(waves)], d=0.45, w=2.6, wob=0.35))
    b.append(wash("#c9f0ee", [circle(sx - 130, sy - 20, 6), circle(sx + 120, sy - 30, 5), circle(sx - 112, sy - 40, 4)], d=0.6))
    # sand with a foamy edge, a striped towel, footprints
    sand = f"M-20,{SHORE - 4} " + " ".join(f"Q{x + 30},{SHORE + 14} {x + 60},{SHORE - 2}" for x in range(-20, 800, 60)) + \
           f" L800,{H + 20} L-20,{H + 20} Z"
    b.append(wash("#efd7a6", [path(sand)], d=0.62, edge=1.1, wob=0.35, gran=0.35, extra='keepout="palm" dry="0"'))
    b.append(wash("#d9b77c", [ellipse(560, 950, 320, 46), ellipse(120, 930, 200, 36)], d=0.3, soft=0.6, extra='keepout="palm"'))
    b.append(ink("#f4fbfb", [path(f"M-20,{SHORE + 2} " + " ".join(f"Q{x + 30},{SHORE + 18} {x + 60},{SHORE + 2}" for x in range(-20, 800, 60)))],
                 d=0.6, w=4, wob=0.4))
    towel = path("M86,858 L282,836 L300,910 L104,934 Z")
    b.append(wash("#f2ece2", [towel], d=0.45, edge=1.3, wob=0.2))
    b.append(wash("#e4877a", [path("M110,855 L134,852 L152,928 L128,931 Z"), path("M170,848 L194,845 L212,921 L188,924 Z"),
                              path("M230,841 L254,838 L272,914 L248,917 Z")], d=0.6, wob=0.15))
    # a snack tin on the towel - the bone of contention
    b.append(wash("#5e8fc8", [path("M256,846 L298,842 L300,874 L258,878 Z")], d=0.75, wob=0.1))
    b.append(wash("#c79a52", [ellipse(278, 842, 22, 7)], d=0.7, wob=0.1))
    b.append(wash("#b88250", [circle(240, 892, 8), circle(222, 902, 6)], d=0.7, wob=0.1))
    feet = " ".join(f"M{x},{y} a5,8 0 1,0 0.1,0" for x, y in ((360, 790), (384, 812), (372, 838), (398, 860), (386, 886)))
    b.append(wash("#c9a46c", [path(feet)], d=0.4, wob=0.1))
    # a palm on the left edge, leaning into the page
    b.append(wash("#a7774a", [trunk], d=0.7, wob=0.3, gran=0.3))
    b.append(ink("#7a5232", [path(rings)], d=0.45, w=2.4, wob=0.3))
    b.append(wash("#5fa06a", fronds, d=0.7, edge=1.1, wob=0.35, gran=0.15))
    b.append(wash("#3f7a4c", fronds[:4], d=0.25, soft=0.4))
    b.append(wash("#8a5a30", [circle(top[0] - 6, top[1] + 14, 10), circle(top[0] + 12, top[1] + 18, 9)], d=0.75))
    return svg(W, H, "".join(b))


def cd_tile(num, color):
    def f():
        b = [wash("#f6efdf", [path("M60,40 Q60,30 70,30 L150,30 Q160,30 160,40 L160,190 Q160,200 150,200 L70,200 Q60,200 60,190 Z")],
                  d=0.55, edge=1.4, wob=0.15),
             wash("#d4c4a2", [path("M60,170 L160,170 L160,190 Q160,200 150,200 L70,200 Q60,200 60,190 Z")], d=0.35, soft=0.2)]
        if num == "joker":
            b.append(wash("#e05a6a", [circle(110, 100, 30)], d=0.8, wob=0.1))
            b += face_kit(110, 82, sc=0.7, blush=False)
        else:
            b.append(solid(ink(color, [f'<text x="110" y="135" text-anchor="middle" font-family="Caveat SemiBold" '
                                       f'font-size="110" stroke="none" fill="#000">{num}</text>'], d=0.9, w=1)))
            b.append(wash(color, [circle(110, 158, 5)], d=0.8))
        return svg(220, 230, "".join(b))
    return f


def cd_track():
    b = [ink("#8a7f76", [path("M10,40 L590,40 M10,52 L590,52")], d=0.6, w=3, wob=0.2),
         ink("#a89e94", [path(" ".join(f"M{x},34 L{x + 4},58" for x in range(20, 590, 26)))], d=0.5, w=3, wob=0.2)]
    return svg(600, 90, "".join(b))


def cd_trail():
    dots = []
    for i in range(18):
        t = i / 17
        x = 20 + 560 * t
        y = 60 + 30 * math.sin(t * math.pi * 2.2)
        dots.append(circle(x, y, 4.5 - 2 * t))
    return svg(600, 120, wash("#b9a79a", dots, d=0.7, wob=0.1))


def cd_steam():
    """A little matcha cup with a curl of steam."""
    b = [wash("#f2ece2", [path("M60,90 L160,90 Q156,170 110,176 Q64,170 60,90 Z")], d=0.5, edge=1.4, wob=0.2),
         wash("#8fbf6a", [ellipse(110, 92, 50, 12)], d=0.8, wob=0.1),
         ink("#b9a79a", [path("M96,70 q-12,-18 0,-32 q12,-14 0,-30 M126,70 q-10,-16 0,-28")], d=0.6, w=4, wob=0.3),
         wash(SHADOW, [ellipse(110, 186, 56, 8)], d=0.35, soft=0.4)]
    return svg(220, 200, "".join(b))


PIECES = {"cd_big": (cd_big, 1800), "cd_tile_7": (cd_tile("7", "#2f6fb0"), 300), "cd_tile_11": (cd_tile("11", "#d0453a"), 300),
          "cd_tile_joker": (cd_tile("joker", "#000"), 300), "cd_track": (cd_track, 600), "cd_trail": (cd_trail, 600),
          "cd_matcha": (cd_steam, 300)}

if __name__ == "__main__":
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
