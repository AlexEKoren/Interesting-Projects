"""Tiny seasonal motifs sprinkled around the spreads (May-August, November).

Each is a single bold object on a 200x200 viewBox, no backdrop, shown at ~40-70px on the page.
Run from niki-book/:  python3 art/fill_c.py [key ...]
"""
import math
import os
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, watercolor, svg, wash, ink, path, ellipse, circle, stroke, solid
from svgkit import maple, maple_veins

V = 200


def S(*layers):
    return svg(V, V, "".join(layers))


def petals(cx, cy, n, r, pr, pw, rot=0):
    out = []
    for i in range(n):
        a = math.radians(rot + i * 360 / n)
        out.append(ellipse(cx + r * math.cos(a), cy + r * math.sin(a), pr, pw, rot=rot + i * 360 / n))
    return out


def star(cx, cy, r1, r2, n=5, rot=-90):
    pts = []
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    mids = [((pts[i][0] + pts[(i + 1) % len(pts)][0]) / 2, (pts[i][1] + pts[(i + 1) % len(pts)][1]) / 2)
            for i in range(len(pts))]
    d = f"M{mids[-1][0]:.1f},{mids[-1][1]:.1f}"
    for p, m in zip(pts, mids):
        d += f" Q{p[0]:.1f},{p[1]:.1f} {m[0]:.1f},{m[1]:.1f}"
    return path(d + " Z")


def eyes(cx, cy, dx=10, r=3.6):
    return wash("#2a1f1c", [ellipse(cx - dx, cy, r, r * 1.2), ellipse(cx + dx, cy, r, r * 1.2)],
                d=1.0, wob=0.05, edge=0.3, extra='dry="0"')


# ------------------------------------------------------------------ May
def motif_may_1():  # ladybug
    body = ellipse(100, 112, 58, 52)
    return S(wash("#d8392f", [body], d=0.85, edge=1.2, wob=0.3, gran=0.15),
             wash("#2b2220", [ellipse(100, 60, 34, 26)], d=0.9, wob=0.15),
             ink("#2b2220", [path("M100,62 L100,162")], d=0.9, w=4, wob=0.15),
             wash("#2b2220", [circle(74, 100, 10), circle(126, 100, 10), circle(70, 136, 8), circle(130, 136, 8),
                              circle(100, 150, 7)], d=0.9, wob=0.15),
             ink("#2b2220", [path("M88,38 Q80,22 70,20 M112,38 Q120,22 130,20")], d=0.8, w=3.5, wob=0.2),
             wash("#f4f1ec", [circle(90, 54, 5), circle(110, 54, 5)], d=0.9, wob=0.05, extra='dry="0"'))


def motif_may_2():  # daisy
    b = [ink("#6f9a4e", [path("M100,112 Q96,150 104,192")], d=0.8, w=6, wob=0.2),
         wash("#7fa35a", [ellipse(124, 160, 20, 9, rot=-30)], d=0.7, wob=0.3),
         '<g reserve="1">' + circle(100, 96, 22) + '</g>',
         wash("#f4f1ec", petals(100, 96, 12, 44, 26, 11), d=0.5, edge=1.6, wob=0.3, extra='keepout="1"'),
         ink("#c9bfb8", petals(100, 96, 12, 44, 26, 11), d=0.55, w=2.2, wob=0.3),
         wash("#f2bf45", [circle(100, 96, 22)], d=0.85, edge=1.2, wob=0.25),
         wash("#d79a28", [circle(106, 102, 11)], d=0.4, soft=0.4)]
    return S(*b)


def motif_may_3():  # guitar pick with a little heart
    pick = path("M100,176 Q52,130 40,84 Q32,40 100,34 Q168,40 160,84 Q148,130 100,176 Z")
    return S(wash("#e8a0b4", [pick], d=0.75, edge=1.3, wob=0.3, gran=0.12),
             wash("#d0748e", [path("M100,176 Q140,134 152,88 Q150,62 128,52 Q150,96 100,176 Z")], d=0.4, soft=0.3),
             wash("#f8eef0", [ellipse(70, 70, 12, 20, rot=30)], d=0.55, soft=0.3),
             wash("#c2465e", [path("M100,98 c-6,-12 -26,-8 -20,8 l20,18 l20,-18 c6,-16 -14,-20 -20,-8 Z")],
                  d=0.85, wob=0.15))


# ------------------------------------------------------------------ June
def motif_jun_1():  # strawberry
    berry = path("M100,182 Q48,150 46,96 Q46,66 74,62 Q100,58 126,62 Q154,66 154,96 Q152,150 100,182 Z")
    seeds = [ellipse(x, y, 2.6, 4.2) for x, y in ((76, 92), (100, 88), (124, 92), (88, 114), (112, 114), (136, 114),
                                                  (64, 114), (100, 138), (78, 136), (122, 136), (90, 158), (110, 158))]
    leaves = [ellipse(100 + 30 * math.cos(math.radians(a)), 58 + 12 * math.sin(math.radians(a)), 24, 10, rot=a)
              for a in (200, 250, 290, 340)]
    return S('<g reserve="1">' + "".join(seeds) + '</g>',
             wash("#e0453c", [berry], d=0.85, edge=1.2, wob=0.3, gran=0.15, extra='keepout="1"'),
             wash("#b02a2a", [path("M100,182 Q140,150 150,100 Q152,80 140,72 Q150,130 100,182 Z")], d=0.35, soft=0.35,
                  extra='keepout="1"'),
             wash("#f6d36a", seeds, d=0.6, wob=0.1),
             wash("#5d9a4a", leaves + [path("M96,56 Q94,34 104,20 L110,24 Q102,38 104,56 Z")], d=0.85, wob=0.3))


def motif_jun_2():  # tennis ball
    ball = circle(100, 102, 72)
    seams = [path("M42,60 Q86,102 42,146"), path("M158,58 Q114,102 158,148")]
    return S('<g reserve="1">' + "".join(stroke(s.split('"')[1], 7) for s in seams) + '</g>',
             wash("#d6e04a", [ball], d=0.85, edge=1.2, wob=0.3, gran=0.2, extra='keepout="1"'),
             wash("#9fb02e", [path("M100,174 A72,72 0 0,0 172,102 Q160,150 100,174 Z")], d=0.4, soft=0.4,
                  extra='keepout="1"'),
             ink("#c9c9a8", seams, d=0.45, w=2, wob=0.2))


def motif_jun_3():  # firefly
    glow = circle(100, 124, 58)
    return S(wash("#f7e68a", [glow], d=0.5, soft=0.7),
             wash("#cfe0f0", [ellipse(70, 72, 30, 18, rot=-35), ellipse(130, 72, 30, 18, rot=35)], d=0.5, edge=1.5, wob=0.3),
             ink("#9aaac0", [ellipse(70, 72, 30, 18, rot=-35), ellipse(130, 72, 30, 18, rot=35)], d=0.4, w=2, wob=0.3),
             wash("#f2c53d", [ellipse(100, 128, 22, 28)], d=0.9, edge=1.2, wob=0.25),
             wash("#5a4a3c", [ellipse(100, 92, 20, 22)], d=0.85, wob=0.2),
             ink("#5a4a3c", [path("M92,74 Q84,56 74,52 M108,74 Q116,56 126,52")], d=0.8, w=3, wob=0.2),
             eyes(100, 92, 7, 3),
             ink("#e8b830", [path("M60,150 L48,158 M140,150 L152,158 M100,172 L100,186")], d=0.6, w=3.5, wob=0.2))


# ------------------------------------------------------------------ July
def motif_jul_1():  # sparkler
    sparks = []
    for i in range(14):
        a = math.radians(i * 360 / 14 + 8)
        r0, r1 = 14, 40 + (i % 3) * 10
        sparks.append(path(f"M{66 + r0 * math.cos(a):.1f},{62 + r0 * math.sin(a):.1f} "
                           f"L{66 + r1 * math.cos(a):.1f},{62 + r1 * math.sin(a):.1f}"))
    return S(wash("#f7e3a0", [circle(66, 62, 44)], d=0.45, soft=0.7),
             ink("#8a8590", [path("M72,70 L166,184")], d=0.85, w=6, wob=0.15),
             ink("#5a4f4a", [path("M72,70 L110,116")], d=0.9, w=8, wob=0.2),
             ink("#f2a23a", sparks, d=0.9, w=3.4, wob=0.3),
             wash("#e0453c", [star(150, 46, 16, 7), star(36, 150, 12, 5)], d=0.8, wob=0.2),
             wash("#5b8bd0", [star(128, 140, 10, 4)], d=0.8, wob=0.2))


def motif_jul_2():  # lavender sprig
    buds = []
    for i in range(9):
        y = 30 + i * 12
        w = 13 - i * 0.6
        buds += [ellipse(100 - w * 0.55, y, w * 0.6, 8, rot=-25), ellipse(100 + w * 0.55, y + 5, w * 0.6, 8, rot=25)]
    return S(ink("#7d9a5a", [path("M100,120 Q98,160 104,192")], d=0.8, w=5, wob=0.2),
             wash("#8fa86a", [ellipse(82, 168, 22, 7, rot=30), ellipse(120, 156, 22, 7, rot=-30)], d=0.7, wob=0.3),
             wash("#9b86c8", buds, d=0.8, edge=1.2, wob=0.3, gran=0.15),
             wash("#6f5aa8", [b for i, b in enumerate(buds) if i % 3 == 0], d=0.35, soft=0.2))


def motif_jul_3():  # glass of red wine
    bowl = path("M62,40 L138,40 Q144,100 100,124 Q56,100 62,40 Z")
    wine = path("M64,70 L136,70 Q138,104 100,122 Q62,104 64,70 Z")
    return S('<g reserve="1">' + ellipse(80, 60, 5, 14, rot=12) + '</g>',
             wash("#dde6ee", [bowl, path("M96,122 L104,122 L104,170 L96,170 Z"), ellipse(100, 174, 36, 9)],
                  d=0.4, edge=1.6, wob=0.3),
             ink("#9aa8b6", [bowl, path("M100,124 L100,170"), ellipse(100, 174, 36, 9)], d=0.5, w=2.4, wob=0.25),
             wash("#8e2240", [wine], d=0.85, edge=1.2, wob=0.25, gran=0.1, extra='keepout="1"'),
             wash("#5e1228", [path("M100,122 Q136,104 136,74 L130,74 Q128,104 100,122 Z")], d=0.4, soft=0.3))


# ------------------------------------------------------------------ August
def motif_aug_1():  # scallop seashell
    fan = path("M100,170 L40,96 Q46,40 100,30 Q154,40 160,96 Z")
    ribs = [path(f"M100,166 L{100 + 64 * math.cos(math.radians(a)):.0f},{100 - 66 * math.sin(math.radians(a)):.0f}")
            for a in (20, 45, 70, 90, 110, 135, 160)]
    return S(wash("#f4c6a8", [fan, path("M100,170 L76,150 Q68,166 78,176 Q94,178 100,170 Z"),
                              path("M100,170 L124,150 Q132,166 122,176 Q106,178 100,170 Z")], d=0.8, edge=1.3, wob=0.3, gran=0.15),
             wash("#e59a7c", [path("M100,170 L160,96 Q156,60 136,44 Q140,110 100,170 Z")], d=0.35, soft=0.35),
             ink("#d07a5e", ribs, d=0.55, w=2.6, wob=0.3))


def motif_aug_2():  # starfish with a face
    st = star(100, 106, 84, 36, rot=-90)
    return S(wash("#f29a5a", [st], d=0.85, edge=1.25, wob=0.3, gran=0.18),
             wash("#d9703a", [star(100, 106, 44, 20, rot=-90)], d=0.3, soft=0.5),
             wash("#f8d9b8", [circle(x, y, 3.2) for x, y in ((100, 50), (100, 66), (54, 92), (146, 92), (70, 150),
                                                             (130, 150), (82, 132), (118, 132))], d=0.7, wob=0.1),
             eyes(100, 104, 11, 4),
             wash(BLUSH, [ellipse(80, 118, 8, 5), ellipse(120, 118, 8, 5)], d=0.45, soft=0.5),
             solid(ink(INKC, [path("M92,118 Q100,126 108,118")], d=0.8, w=2.6, wob=0.05)))


def motif_aug_3():  # smiling sun
    rays = []
    for i in range(10):
        a = math.radians(i * 36)
        x, y = 100 + 70 * math.cos(a), 100 + 70 * math.sin(a)
        rays.append(ellipse(x, y, 16, 8, rot=i * 36))
    return S(wash("#f7c948", rays, d=0.8, edge=1.2, wob=0.35),
             wash("#f5b52e", [circle(100, 100, 46)], d=0.85, edge=1.2, wob=0.25, gran=0.12),
             wash("#e8902a", [path("M100,146 A46,46 0 0,0 146,100 Q140,136 100,146 Z")], d=0.35, soft=0.4),
             eyes(100, 94, 14, 4),
             wash(BLUSH, [ellipse(76, 112, 9, 6), ellipse(124, 112, 9, 6)], d=0.5, soft=0.5),
             solid(ink(INKC, [path("M90,112 Q100,122 110,112")], d=0.8, w=2.8, wob=0.05)))


# ------------------------------------------------------------------ November
def motif_nov_1():  # maple leaf
    return S(wash("#d9643a", [maple(100, 104, 82, rot=-12)], d=0.85, edge=1.2, wob=0.3, gran=0.15),
             wash("#b8432a", [maple(100, 104, 82, rot=-12)], d=0.25, soft=0.6),
             ink("#9a3a22", [maple_veins(100, 104, 82, rot=-12), path("M108,140 Q116,168 112,190")],
                 d=0.55, w=2.6, wob=0.25))


def motif_nov_2():  # acorn
    nut = path("M60,96 Q58,150 100,184 Q142,150 140,96 Z")
    cap = path("M48,98 Q48,52 100,48 Q152,52 152,98 Q100,110 48,98 Z")
    return S(wash("#c98a4a", [nut], d=0.85, edge=1.2, wob=0.3, gran=0.12),
             wash("#9a5e2e", [path("M100,184 Q140,150 140,100 L126,100 Q126,150 100,184 Z")], d=0.4, soft=0.3),
             wash("#f4e4cc", [ellipse(80, 122, 7, 16, rot=10)], d=0.5, soft=0.3),
             wash("#7a5536", [cap], d=0.85, edge=1.2, wob=0.3, gran=0.25),
             ink("#5a3a24", [path("M60,80 Q100,64 140,80 M54,92 Q100,78 146,92"), path("M100,50 Q102,30 116,20")],
                 d=0.6, w=3.4, wob=0.3))


def motif_nov_3():  # slice of pumpkin pie with a dollop of cream
    top = path("M24,112 L156,72 Q170,98 166,128 Z")
    side = path("M24,112 L166,128 L166,154 L30,132 Z")
    crust = path("M150,62 Q182,96 172,136 L176,158 L162,156 L162,128 Q166,98 146,74 Z")
    cream = [ellipse(108, 104, 22, 11), circle(108, 92, 12), circle(112, 82, 6)]
    return S('<g reserve="1">' + "".join(cream) + '</g>',
             wash("#e08a3c", [top], d=0.85, edge=1.2, wob=0.3, gran=0.12, extra='keepout="1"'),
             wash("#f0c27a", [side], d=0.8, edge=1.2, wob=0.3),
             wash("#d9a050", [path("M30,124 L166,140 L166,154 L30,132 Z")], d=0.45, soft=0.2),
             wash("#d9a050", [crust], d=0.85, edge=1.2, wob=0.3, gran=0.15),
             ink("#a8662e", [path("M154,82 Q164,100 160,124 M24,112 L166,128")], d=0.45, w=2.4, wob=0.3),
             wash("#f6eee4", cream, d=0.55, edge=1.6, wob=0.25),
             ink("#d6c9bc", [path("M88,106 Q108,118 128,106 M98,94 Q108,100 120,94")], d=0.5, w=2, wob=0.3))


PIECES = {k: v for k, v in globals().items() if k.startswith("motif_")}

if __name__ == "__main__":
    for name in sys.argv[1:] or list(PIECES):
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(PIECES[name]())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), 300, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name)
