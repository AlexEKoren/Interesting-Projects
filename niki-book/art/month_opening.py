"""Opening spread: a little map legend. A compass rose, a "you are here" flag and the start of the running trail.

Run from niki-book/:  python3 art/month_opening.py [key ...]
"""
import math
import os
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, stroke, wash, ink, path, circle, svg, watercolor
from fill_a import heart  # noqa: E402

RUST = "#b4502a"
SOFT = "#8a7f74"


def op_compass():
    """A small compass rose: four long points, four short ones, a ring and an N."""
    cx, cy = 150, 160
    long_pts, short_pts = [], []
    for k in range(4):
        a = k * math.pi / 2 - math.pi / 2
        for r, w, bucket in ((112, 22, long_pts), (60, 14, short_pts)):
            aa = a + (math.pi / 4 if bucket is short_pts else 0)
            tip = (cx + r * math.cos(aa), cy + r * math.sin(aa))
            l = (cx + w * math.cos(aa - math.pi / 2), cy + w * math.sin(aa - math.pi / 2))
            rr = (cx + w * math.cos(aa + math.pi / 2), cy + w * math.sin(aa + math.pi / 2))
            # each point is two halves: one lit, one shaded
            bucket.append((path(f"M{cx},{cy} L{l[0]:.1f},{l[1]:.1f} L{tip[0]:.1f},{tip[1]:.1f} Z"),
                           path(f"M{cx},{cy} L{rr[0]:.1f},{rr[1]:.1f} L{tip[0]:.1f},{tip[1]:.1f} Z")))
    b = [wash("#f3dcc4", [circle(cx, cy, 78)], d=0.45, soft=0.5, wob=0.4),
         ink("#c98a55", [circle(cx, cy, 80), circle(cx, cy, 70)], d=0.6, w=2.2, wob=0.15),
         wash("#d9b48a", [p for p, _ in short_pts], d=0.6, wob=0.08),
         wash("#a8794e", [q for _, q in short_pts], d=0.65, wob=0.08),
         wash("#e9a58a", [p for p, _ in long_pts], d=0.7, wob=0.08),
         wash(RUST, [q for _, q in long_pts], d=0.85, wob=0.08),
         wash("#f6e7c8", [circle(cx, cy, 9)], d=0.8, wob=0.05),
         ink(RUST, [path(f"M{cx - 9},{cy - 128} L{cx - 9},{cy - 148} L{cx + 9},{cy - 128} L{cx + 9},{cy - 148}")],
             d=0.85, w=4, wob=0.05)]
    return svg(300, 300, "".join(b))


def op_flag():
    """A little pennant on a pole, planted in a tuft of grass, with a heart on it."""
    b = [ink("#6b5b4e", [path("M60,40 L64,240")], d=0.85, w=5, wob=0.1),
         wash("#d9534f", [path("M62,42 Q110,52 160,66 Q112,84 64,104 Z")], d=0.8, edge=1.1, wob=0.2),
         wash("#b23a3a", [path("M62,42 Q110,52 160,66 Q120,62 64,60 Z")], d=0.4, soft=0.3, wob=0.2),
         wash("#fff1e8", [heart(98, 72, 0.34)], d=0.7, wob=0.05),
         wash("#e8b04a", [circle(60, 36, 7)], d=0.85, wob=0.05),
         wash("#9cc98a", [path("M20,246 Q40,222 52,238 Q60,214 70,236 Q84,216 92,240 Q106,228 112,248 Z")], d=0.7, wob=0.3),
         wash("#d8cfc2", [path("M10,248 Q64,236 124,248 Q64,258 10,248 Z")], d=0.4, soft=0.5)]
    return svg(180, 260, "".join(b))


def op_trail():
    """A dotted running trail that wanders across the bottom of the page and off the right edge."""
    W, H = 768, 200
    pts = []
    for i in range(70):
        t = i / 69
        x = 40 + t * 760
        y = 120 + 34 * math.sin(t * math.pi * 1.4 + 0.4) - 40 * t
        pts.append((x, y))
    dots = [circle(round(x, 1), round(y, 1), 3.3) for i, (x, y) in enumerate(pts) if i % 2 == 0]
    tufts = [path(f"M{x - 12},{y + 28} Q{x - 6},{y + 12} {x},{y + 26} Q{x + 6},{y + 10} {x + 12},{y + 28} Z")
             for x, y in ((160, 140), (420, 150), (600, 92))]
    b = [wash("#c98a55", dots, d=0.7, wob=0.1),
         wash("#b9d6a6", tufts, d=0.55, wob=0.3),
         wash("#f2c46a", [circle(300, 50, 3.2), circle(520, 40, 2.4), circle(700, 150, 2.8)], d=0.7, wob=0.05)]
    return svg(W, H, "".join(b))


PIECES = {"op_compass": (op_compass, 360), "op_flag": (op_flag, 260), "op_trail": (op_trail, 2000)}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
