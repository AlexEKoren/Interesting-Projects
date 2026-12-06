"""Filler vignettes and little motifs for April, September and October (placed in a page's empty space).

Run from niki-book/:  python3 art/fill_b.py [piece ...]
"""
import math
import os
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, watercolor, svg, wash, ink, path, ellipse, circle, maple, maple_veins  # noqa
from svgkit import leaf  # noqa: E402

KO = 'keepout="1"'
SHADOW = "#9aa3b8"


def reserve(shapes):
    return f'<g reserve="1">{"".join(shapes)}</g>\n'


def blob(x0, y0, x1, y1, seed=1, n=14, jit=0.12):
    """An irregular soft rounded shape filling roughly the box (x0,y0)-(x1,y1)."""
    rng = __import__("random").Random(seed)
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + rng.uniform(-jit, jit)
        # squarer than an ellipse so a wide strip reads as a smear, not a lozenge
        c, s = math.cos(a), math.sin(a)
        e = 0.6
        px = cx + rx * k * math.copysign(abs(c) ** e, c)
        py = cy + ry * k * math.copysign(abs(s) ** e, s)
        pts.append((px, py))
    mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    d = f"M{mids[-1][0]:.1f},{mids[-1][1]:.1f}"
    for p, m in zip(pts, mids):
        d += f" Q{p[0]:.1f},{p[1]:.1f} {m[0]:.1f},{m[1]:.1f}"
    return path(d + " Z")


def rrect(x0, y0, x1, y1, r):
    return path(f"M{x0+r},{y0} L{x1-r},{y0} Q{x1},{y0} {x1},{y0+r} L{x1},{y1-r} Q{x1},{y1} {x1-r},{y1} "
                f"L{x0+r},{y1} Q{x0},{y1} {x0},{y1-r} L{x0},{y0+r} Q{x0},{y0} {x0+r},{y0} Z")


def sparkle(x, y, r):
    return path(f"M{x},{y-r} Q{x},{y} {x+r},{y} Q{x},{y} {x},{y+r} Q{x},{y} {x-r},{y} Q{x},{y} {x},{y-r} Z")


def bird(x, y, s):
    return path(f"M{x - s},{y} Q{x - s / 2},{y - s * 0.6} {x},{y} Q{x + s / 2},{y - s * 0.6} {x + s},{y}")


def sag(x0, y0, x1, y1, dip, t):
    """Point at t on a sagging string (quadratic) from (x0,y0) to (x1,y1)."""
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + dip * 2
    x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t ** 2 * x1
    y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t ** 2 * y1
    dx = 2 * (1 - t) * (cx - x0) + 2 * t * (x1 - cx)
    dy = 2 * (1 - t) * (cy - y0) + 2 * t * (y1 - cy)
    return x, y, math.degrees(math.atan2(dy, dx))


def rot(pts, ox, oy, deg):
    a = math.radians(deg)
    return [(ox + x * math.cos(a) - y * math.sin(a), oy + x * math.sin(a) + y * math.cos(a)) for x, y in pts]


def poly(pts):
    return path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z")


# ============================================================ APRIL
def fill_apr_l():
    """Cold Spring: a little train along the Hudson under the hills, blossom tree, village roofs."""
    W, H = 1100, 500
    b = []
    train = [rrect(470, 300, 560, 352, 12), rrect(570, 304, 660, 352, 10), rrect(670, 304, 760, 352, 10)]
    houses = [poly([(840, 330), (840, 280), (870, 250), (900, 280), (900, 330)]),
              poly([(905, 330), (905, 270), (945, 236), (985, 270), (985, 330)]),
              poly([(990, 330), (990, 290), (1015, 266), (1040, 290), (1040, 330)])]
    tree = [circle(170, 200, 72), circle(110, 230, 52), circle(230, 236, 54), circle(160, 262, 50)]
    b.append(reserve(train + houses + tree))
    b.append(wash(SKY, [blob(40, 30, 1060, 470, seed=3)], d=0.32, soft=0.55, extra=KO))
    b.append(wash(BUTTER, [circle(930, 120, 46)], d=0.4, soft=0.5, extra=KO))
    # Storm King and the far ridge
    b.append(wash("#a9b3d6", [path("M300,330 Q380,170 470,190 Q560,200 620,150 Q700,110 780,180 Q850,240 900,330 Z")],
                  d=0.5, edge=1.1, wob=0.5, gran=0.2, extra=KO))
    # river
    b.append(wash("#86b6d8", [path("M60,346 Q300,322 560,334 Q820,346 1050,332 L1050,392 Q800,404 560,394 Q300,384 60,404 Z")],
                  d=0.55, edge=1.2, wob=0.4, gran=0.15, extra=KO))
    b.append(ink("#5a8fb8", [path("M150,372 q30,-6 60,0 M380,362 q40,-6 80,0 M640,382 q40,-6 80,0 M900,366 q30,-5 60,0")],
                  d=0.4, w=2.5, wob=0.3))
    # near bank, hills
    b.append(wash("#a9cf8e", [path("M40,330 Q200,270 330,300 Q420,320 470,342 L470,352 L40,352 Z"),
                              path("M770,350 Q860,300 1000,310 Q1050,316 1070,330 L1070,352 Z")],
                  d=0.55, edge=1.1, wob=0.5, gran=0.2, extra=KO))
    b.append(wash("#8fbf73", [path("M50,404 Q300,380 560,396 Q820,408 1060,392 Q1060,450 980,464 Q560,480 120,462 Q50,450 50,404 Z")],
                  d=0.6, edge=1.1, wob=0.5, gran=0.25))
    # track
    b.append(ink("#7a5a44", [path("M300,354 L1000,354")], d=0.55, w=3, wob=0.2))
    # train: red engine, cream cars
    b.append(wash("#d65a4a", [train[0], rrect(540, 286, 556, 304, 4)], d=0.78, edge=1.1, wob=0.25))
    b.append(wash("#efd9a8", train[1:], d=0.7, edge=1.1, wob=0.25))
    b.append(wash("#6e8fb6", [rrect(x, 314, x + 24, 330, 4) for x in (480, 512, 584, 618, 684, 718)], d=0.65, wob=0.15))
    b.append(wash("#3a2b25", [circle(x, 356, 9) for x in (490, 540, 592, 640, 692, 740)], d=0.85, wob=0.1))
    b.append(wash("#d8dde6", [circle(560, 268, 14), circle(580, 246, 18), circle(608, 230, 22)], d=0.4, soft=0.3))
    # village
    b.append(wash("#f2dcc0", houses, d=0.6, edge=1.1, wob=0.25))
    b.append(wash("#b05a3c", [poly([(832, 284), (870, 246), (908, 284), (900, 284), (870, 256), (840, 284)]),
                              poly([(897, 274), (945, 230), (993, 274), (984, 274), (945, 240), (906, 274)]),
                              poly([(982, 294), (1015, 260), (1048, 294), (1040, 294), (1015, 270), (990, 294)])],
                  d=0.75, wob=0.2))
    b.append(wash("#6e8fb6", [rrect(856, 292, 876, 310, 3), rrect(935, 284, 955, 304, 3), rrect(1005, 300, 1025, 318, 3),
                              rrect(930, 312, 960, 330, 2)], d=0.6, wob=0.1))
    # blossom tree
    b.append(wash("#8a5a40", [path("M160,400 Q166,330 158,276 L176,276 Q172,330 182,400 Z"),
                              path("M166,300 Q140,276 120,262 L126,256 Q150,268 172,290 Z")], d=0.75, wob=0.2))
    b.append(wash("#f4b8c8", tree, d=0.6, edge=1.2, wob=0.5, gran=0.15))
    b.append(wash("#e88aa6", [circle(x, y, 5) for x, y in ((140, 190), (200, 172), (230, 230), (120, 236), (170, 250),
                                                          (196, 212), (150, 222), (100, 256))], d=0.6, wob=0.1))
    b.append(wash("#f4b8c8", [ellipse(x, y, 5, 3, rot=r) for x, y, r in ((290, 260, 20), (330, 290, -30), (260, 330, 50))],
                  d=0.6, wob=0.1))
    b.append(ink("#4a4a5a", [bird(700, 90, 12), bird(740, 70, 9), bird(770, 100, 8)], d=0.55, w=2.5, wob=0.2))
    return svg(W, H, "".join(b))


def fill_apr_r():
    """Dinner at the Mexican restaurant: tacos, salsa, limes, papel picado overhead."""
    W, H = 810, 600
    b = []
    plate = ellipse(410, 430, 240, 70)
    bowl = path("M650,400 Q650,456 704,462 Q758,456 758,400 Z")
    flags = []
    cols = ["#e0607a", "#f2b84a", "#5fb8a8", "#8a7ad0", "#e88a4a", "#6aa8e0"]
    for i in range(6):
        x, y, a = sag(70, 110, 740, 110, 34, (i + 0.5) / 6)
        pts = rot([(-46, 0), (46, 0), (46, 70), (34, 80), (23, 70), (11, 80), (0, 70), (-11, 80), (-23, 70), (-34, 80), (-46, 70)],
                  x, y, a)
        flags.append((cols[i], poly(pts), x, y, a))
    holes = []
    for _, _, x, y, a in flags:
        for hx, hy in ((-20, 26), (20, 26), (0, 46)):
            p = rot([(hx, hy)], x, y, a)[0]
            holes.append(circle(p[0], p[1], 7))
    b.append(reserve([plate, bowl] + holes))
    b.append(wash(PEACH, [blob(30, 200, 780, 580, seed=7)], d=0.36, soft=0.55, extra=KO))
    # tablecloth band
    b.append(wash("#f0c9a0", [path("M20,470 Q400,440 790,470 L790,560 Q400,590 20,560 Z")], d=0.45, soft=0.25, extra=KO))
    b.append(ink("#d9785a", [path("M20,500 Q400,472 790,500 M20,530 Q400,504 790,530")], d=0.4, w=4, wob=0.3))
    # papel picado
    b.append(ink("#7a5a44", [path("M70,110 Q405,178 740,110")], d=0.6, w=2.5, wob=0.2))
    for col, f, *_ in flags:
        b.append(wash(col, [f], d=0.62, edge=1.1, wob=0.3, extra=KO))
    # plate
    b.append(wash("#c9cfdc", [plate], d=0.3, edge=1.5, wob=0.3))
    b.append(wash("#eef0f5", [ellipse(410, 430, 200, 52)], d=0.3, soft=0.3))
    # tacos, side on: a half-moon tortilla with lettuce, tomato and cheese spilling over the top
    for cx, cy, r in ((290, 392, -6), (410, 380, 0), (530, 392, 6)):
        tf = f'transform="rotate({r} {cx} {cy})"'
        bump = " ".join(f"Q{cx - 60 + 15 * i + 7.5:.0f},{cy - 34 - 6 * (i % 2)} {cx - 60 + 15 * (i + 1):.0f},{cy - 14}"
                        for i in range(8))
        b.append(wash("#6cb04a", [path(f"M{cx - 60},{cy - 10} {bump} L{cx + 60},{cy} L{cx - 60},{cy} Z", tf)], d=0.72, wob=0.4))
        b.append(wash("#d84a3a", [path(f"M{cx + dx - 8},{cy - 18} a8,8 0 1,0 16,0 a8,8 0 1,0 -16,0 Z", tf) for dx in (-34, 2, 32)],
                      d=0.75, wob=0.1))
        b.append(wash("#f2c14a", [path(f"M{cx - 44},{cy - 14} l10,-12 M{cx - 12},{cy - 14} l8,-14 M{cx + 18},{cy - 14} l-6,-12",
                                       tf + ' fill="none" stroke="#000" stroke-width="5" stroke-linecap="round"')],
                      d=0.7, wob=0.1))
        shell = path(f"M{cx - 68},{cy - 14} A68,64 0 0,0 {cx + 68},{cy - 14} Q{cx},{cy + 4} {cx - 68},{cy - 14} Z", tf)
        b.append(wash("#f0c870", [shell], d=0.78, edge=1.2, wob=0.3, gran=0.2))
        b.append(ink("#b07a38", [shell], d=0.35, w=2.5, wob=0.3))
    # salsa
    b.append(wash("#d65a4a", [ellipse(704, 400, 54, 12)], d=0.8, wob=0.2))
    b.append(wash("#e9a24a", [bowl], d=0.7, edge=1.2, wob=0.3))
    b.append(ink("#b8602a", [path("M660,432 Q704,442 748,432")], d=0.5, w=3, wob=0.2))
    # limes
    for x, y, a in ((150, 470, -20), (190, 486, 15)):
        b.append(wash("#9cc84a", [path(f"M{x - 30},{y} A30,30 0 0,0 {x + 30},{y} Z", f'transform="rotate({a} {x} {y})"')],
                      d=0.75, edge=1.2, wob=0.2))
        b.append(wash("#e2f0b0", [path(f"M{x - 22},{y} A22,22 0 0,0 {x + 22},{y} Z", f'transform="rotate({a} {x} {y})"')],
                      d=0.5, wob=0.1))
    b.append(wash("#f2b84a", [sparkle(720, 270, 14), sparkle(90, 300, 10)], d=0.6, wob=0.1))
    return svg(W, H, "".join(b))


# ============================================================ SEPTEMBER
def fill_sep_r():
    """Birthday week: bunting strung between two balloon bunches, confetti."""
    W, H = 1200, 400
    b = []
    cols = ["#e8708a", "#f2c14a", "#6cc0b0", "#8a8ad8", "#f09a5a", "#7ab4e8", "#e8708a", "#f2c14a", "#6cc0b0"]
    flags = []
    n = len(cols)
    for i in range(n):
        x, y, a = sag(170, 90, 1030, 90, 50, (i + 0.5) / n)
        flags.append((cols[i], poly(rot([(-40, 0), (40, 0), (0, 86)], x, y, a))))
    balloons = [("#e8708a", 96, 120, 48), ("#f2c14a", 150, 160, 40), ("#7ab4e8", 60, 196, 36),
                ("#6cc0b0", 1104, 118, 46), ("#8a8ad8", 1052, 162, 40), ("#f09a5a", 1140, 196, 34)]
    hl = [ellipse(x - r * 0.38, y - r * 0.38, r * 0.16, r * 0.26, rot=30) for _, x, y, r in balloons]
    b.append(f'<g reserve="hl">{"".join(hl)}</g>')
    b.append(wash(BUTTER, [blob(40, 40, 1160, 370, seed=11, jit=0.08)], d=0.3, soft=0.6, extra='keepout="hl"'))
    b.append(ink("#7a5a44", [path("M170,90 Q600,190 1030,90")], d=0.6, w=2.5, wob=0.2))
    for c, f in flags:
        b.append(wash(c, [f], d=0.66, edge=1.1, wob=0.3))
    # balloon strings
    strings = []
    for c, x, y, r in balloons:
        bx = 110 if x < 600 else 1090
        strings.append(path(f"M{x},{y + r * 1.15} Q{(x + bx) / 2 + 10},{y + r + 60} {bx},{360}"))
    b.append(ink("#9a8a80", strings, d=0.5, w=2, wob=0.3))
    for c, x, y, r in balloons:
        b.append(wash(c, [path(f"M{x},{y - r} C{x + r * 1.3},{y - r} {x + r * 1.1},{y + r * 0.9} {x},{y + r * 1.1} "
                               f"C{x - r * 1.1},{y + r * 0.9} {x - r * 1.3},{y - r} {x},{y - r} Z"),
                           path(f"M{x - 6},{y + r * 1.22} L{x + 6},{y + r * 1.22} L{x},{y + r * 1.08} Z")],
                      d=0.7, edge=1.2, wob=0.3, gran=0.1, extra='keepout="hl"'))
    # confetti
    import random
    rng = random.Random(5)
    conf = []
    for _ in range(26):
        x, y = rng.uniform(220, 980), rng.uniform(200, 350)
        conf.append((rng.choice(cols), x, y, rng.uniform(0, 180)))
    for c, x, y, a in conf:
        b.append(wash(c, [rrect(x - 8, y - 3, x + 8, y + 3, 2).replace("/>", f' transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>')],
                      d=0.7, wob=0.1, gran=0.0))
    b.append(wash("#f2c14a", [sparkle(600, 300, 16), sparkle(380, 250, 10), sparkle(830, 270, 12)], d=0.6, wob=0.1))
    return svg(W, H, "".join(b))


# ============================================================ OCTOBER
def fill_oct_l():
    """A garland of fall leaves with little charms: an acorn, a running shoe, a sammich."""
    W, H = 1260, 360
    b = []
    b.append(wash(PEACH, [blob(30, 30, 1230, 340, seed=21, jit=0.08)], d=0.28, soft=0.6))
    b.append(ink("#8a6a50", [path("M40,70 Q630,250 1220,70")], d=0.6, w=3, wob=0.3))
    lc = ["#e07a45", "#e8b04a", "#c95a4a", "#d9963a", "#b8a24a"]
    items = []
    for i in range(15):
        t = (i + 0.5) / 15
        x, y, a = sag(40, 70, 1220, 70, 90, t)
        items.append((i, x, y, a))
    for i, x, y, a in items:
        c = lc[i % len(lc)]
        if i in (3, 7, 11):
            continue
        if i % 2 == 0:
            sz = 46
            r = a + (30 if i % 4 == 0 else -30)
            ox, oy = x + 30 * math.sin(math.radians(r)) * -1, y + 30 * math.cos(math.radians(r))
            b.append(wash(c, [maple(ox, oy, sz, rot=r)], d=0.72, edge=1.1, wob=0.35, gran=0.15))
            b.append(ink("#8a3e22", [maple_veins(ox, oy, sz, rot=r)], d=0.3, w=2, wob=0.2))
        else:
            r = a + 180 + (25 if i % 3 else -25)
            dx, dy = -math.sin(math.radians(r)) * 40, math.cos(math.radians(r)) * 40
            b.append(wash(c, [leaf(x - dx, y - dy, 90, 40, rot=r)], d=0.72, edge=1.1, wob=0.35, gran=0.15))
    # charms hanging below the string
    def hang(i, L):
        _, x, y, _ = items[i]
        return x, y, x, y + L
    x0, y0, x, y = hang(3, 60)
    b.append(ink("#8a6a50", [path(f"M{x0},{y0} L{x},{y}")], d=0.5, w=2, wob=0.1))
    # acorn
    b.append(wash("#c98a4a", [path(f"M{x - 24},{y + 18} Q{x - 26},{y + 62} {x},{y + 74} Q{x + 26},{y + 62} {x + 24},{y + 18} Z")],
                  d=0.75, edge=1.2, wob=0.25))
    b.append(wash("#7a5030", [path(f"M{x - 30},{y + 22} Q{x - 30},{y} {x},{y} Q{x + 30},{y} {x + 30},{y + 22} Z")],
                  d=0.8, wob=0.2, gran=0.3))
    b.append(ink("#5a3820", [path(f"M{x - 22},{y + 10} l44,0 M{x - 26},{y + 17} l52,0")], d=0.35, w=2, wob=0.2))
    # running shoe
    x0, y0, x, y = hang(7, 46)
    b.append(ink("#8a6a50", [path(f"M{x0},{y0} L{x},{y}")], d=0.5, w=2, wob=0.1))
    shoe = path(f"M{x - 52},{y + 8} Q{x - 52},{y - 12} {x - 34},{y - 12} L{x - 8},{y + 2} Q{x + 26},{y + 8} {x + 52},{y + 28} "
                f"Q{x + 64},{y + 44} {x + 52},{y + 52} L{x - 52},{y + 52} Z")
    b.append(wash("#7ab4e8", [shoe], d=0.72, edge=1.2, wob=0.25))
    b.append(wash("#e8708a", [path(f"M{x - 54},{y + 42} L{x + 58},{y + 42} L{x + 54},{y + 54} L{x - 54},{y + 54} Z")],
                  d=0.7, wob=0.15))
    b.append(ink("#3a5a88", [path(f"M{x - 20},{y + 4} l8,10 M{x - 10},{y + 8} l8,10 M{x},{y + 11} l8,10")], d=0.5, w=2.2, wob=0.1))
    # sammich
    x0, y0, x, y = hang(11, 50)
    b.append(ink("#8a6a50", [path(f"M{x0},{y0} L{x},{y}")], d=0.5, w=2, wob=0.1))
    bread = path(f"M{x - 44},{y + 60} L{x},{y} L{x + 44},{y + 60} Z")
    b.append(wash("#e9c48a", [bread], d=0.7, edge=1.3, wob=0.25))
    b.append(wash("#6cb04a", [path(f"M{x - 38},{y + 50} q10,-8 19,0 q10,-8 19,0 q10,-8 19,0 q10,-8 19,0 l0,6 l-76,0 Z")],
                  d=0.75, wob=0.25))
    b.append(wash("#e88a8a", [path(f"M{x - 34},{y + 44} L{x + 34},{y + 44} L{x + 30},{y + 50} L{x - 30},{y + 50} Z")],
                  d=0.7, wob=0.2))
    b.append(ink("#b07a38", [bread], d=0.4, w=2.5, wob=0.2))
    return svg(W, H, "".join(b))


def fill_oct_r():
    """Lunch on the roof: a bistro table, a water tower, the skyline, a string of lights."""
    W, H = 870, 600
    b = []
    table = [ellipse(470, 380, 170, 40), path("M462,412 L478,412 L482,486 L458,486 Z"), ellipse(470, 490, 46, 10)]
    tower = [path("M120,170 Q120,150 175,150 Q230,150 230,170 L230,300 L120,300 Z"),
             path("M108,170 L175,110 L242,170 Z")]
    windows = [rrect(x, y, x + 10, y + 14, 2) for x, y in ((604, 200), (622, 200), (604, 228), (622, 228),
                                                          (300, 250), (310, 280), (770, 270), (790, 300))]
    b.append(reserve(table + tower + windows))
    b.append(f'<g reserve="plate">{ellipse(400, 370, 44, 11)}{ellipse(540, 370, 44, 11)}</g>')
    b.append(wash(SKY, [blob(30, 40, 840, 570, seed=31)], d=0.34, soft=0.55, extra=KO))
    # skyline
    sky = ("M40,420 L40,300 L90,300 L90,250 L130,250 L130,320 L250,320 L250,230 L290,230 L290,200 L310,170 L330,200 "
           "L330,230 L370,230 L370,330 L560,330 L560,270 L600,270 L600,180 L640,180 L640,270 L690,270 L690,300 "
           "L760,300 L760,250 L820,250 L820,420 Z")
    b.append(wash("#aab6cc", [path(sky)], d=0.5, edge=1.1, wob=0.3, gran=0.2, extra=KO))
    # rooftop floor + parapet
    b.append(wash("#d9a88a", [path("M30,430 Q430,410 840,430 L840,560 Q430,580 30,560 Z")], d=0.5, edge=1.1, wob=0.3, gran=0.25))
    b.append(wash("#b8785a", [rrect(30, 412, 840, 438, 6)], d=0.55, wob=0.2))
    # water tower
    b.append(ink("#6a4a30", [path("M134,300 L122,420 M216,300 L228,420 M130,350 L220,350 M126,390 L224,390")], d=0.7, w=5, wob=0.2))
    b.append(wash("#b98552", tower[:1], d=0.72, edge=1.2, wob=0.3, gran=0.25))
    b.append(wash("#7a5030", tower[1:], d=0.75, wob=0.2))
    b.append(ink("#7a5030", [path("M120,200 L230,200 M120,250 L230,250")], d=0.6, w=3, wob=0.2))
    # string lights
    b.append(ink("#6a5a50", [path("M260,110 Q540,190 830,100")], d=0.55, w=2, wob=0.2))
    bulbs = []
    for i in range(9):
        t = (i + 0.5) / 9
        x, y, _ = sag(260, 110, 830, 100, 40, t)
        bulbs.append(ellipse(x, y + 12, 8, 11))
    b.append(wash("#f6d46a", bulbs, d=0.75, wob=0.1))
    b.append(wash(BUTTER, [circle(float(bb.split('cx="')[1].split('"')[0]), float(bb.split('cy="')[1].split('"')[0]), 22)
                           for bb in bulbs], d=0.3, soft=0.6))
    # table and lunch
    b.append(wash("#5a7a9a", table[1:], d=0.75, wob=0.2))
    b.append(wash("#7aa0c0", table[:1], d=0.7, edge=1.2, wob=0.25, extra='keepout="plate"'))
    for cx in (400, 540):
        b.append(wash("#c9cfdc", [ellipse(cx, 370, 52, 15)], d=0.3, edge=1.5, wob=0.2))
    # sandwich and wrap
    b.append(wash("#e9c48a", [path("M370,366 L400,340 L430,366 Z")], d=0.75, edge=1.2, wob=0.2))
    b.append(wash("#6cb04a", [path("M374,364 q7,-5 13,0 q7,-5 13,0 q7,-5 13,0 q7,-5 13,0 l0,4 l-52,0 Z")], d=0.75, wob=0.2))
    b.append(wash("#efd9a8", [path("M510,368 Q514,346 540,346 Q566,346 570,368 Z")], d=0.75, edge=1.2, wob=0.2))
    b.append(wash("#6cb04a", [ellipse(540, 350, 18, 5)], d=0.7, wob=0.2))
    # cups
    for x in (330, 610):
        b.append(wash("#e8708a", [path(f"M{x - 14},{336} L{x + 14},{336} L{x + 10},{376} L{x - 10},{376} Z")], d=0.75, wob=0.2))
        b.append(ink("#8a8a8a", [path(f"M{x + 4},{336} L{x + 12},{312}")], d=0.6, w=3, wob=0.1))
    b.append(ink("#4a4a5a", [bird(700, 160, 12), bird(735, 140, 9)], d=0.55, w=2.5, wob=0.2))
    return svg(W, H, "".join(b))


# ============================================================ MOTIFS
def motif_apr_1():   # raindrop
    b = [wash("#7ab4e8", [path("M150,40 Q150,40 210,160 Q240,230 190,262 Q150,286 110,262 Q60,230 90,160 Z")],
              d=0.72, edge=1.3, wob=0.3)]
    b.append(wash("#cfe2f4", [ellipse(122, 200, 14, 28, rot=20)], d=0.5, wob=0.1))
    return svg(300, 300, "".join(b))


def motif_apr_2():   # cherry blossom
    petals = [ellipse(150 + 56 * math.cos(math.radians(a)), 150 + 56 * math.sin(math.radians(a)), 48, 38, rot=a)
              for a in range(-90, 270, 72)]
    b = [wash("#f4b0c4", petals, d=0.6, edge=1.2, wob=0.35)]
    b.append(wash("#f2c14a", [circle(150, 150, 22)], d=0.75, wob=0.2))
    b.append(ink("#d9708a", [path(" ".join(f"M150,150 L{150 + 40 * math.cos(math.radians(a)):.0f},"
                                         f"{150 + 40 * math.sin(math.radians(a)):.0f}" for a in range(-90, 270, 72)))],
                 d=0.4, w=3, wob=0.2))
    return svg(300, 300, "".join(b))


def motif_apr_3():   # sprout
    b = [wash("#8a5a40", [ellipse(150, 250, 80, 18)], d=0.6, wob=0.3, gran=0.3)]
    b.append(ink("#5a8a3a", [path("M150,250 Q148,190 152,140")], d=0.8, w=8, wob=0.2))
    b.append(wash("#7cbf5a", [leaf(108, 132, 120, 62, rot=-60), leaf(196, 116, 130, 66, rot=60)], d=0.72, edge=1.2, wob=0.3))
    return svg(300, 300, "".join(b))


def motif_sep_1():   # apple
    b = [wash("#d8463a", [path("M150,96 Q190,70 230,96 Q270,140 250,200 Q232,262 186,266 Q166,268 150,256 "
                                "Q134,268 114,266 Q68,262 50,200 Q30,140 70,96 Q110,70 150,96 Z")],
              d=0.75, edge=1.2, wob=0.3, gran=0.15)]
    b.append(wash("#f4a89a", [ellipse(100, 140, 16, 30, rot=20)], d=0.4, wob=0.1))
    b.append(ink("#6a4a30", [path("M150,100 Q148,70 160,44")], d=0.8, w=8, wob=0.2))
    b.append(wash("#6cb04a", [leaf(194, 56, 80, 40, rot=70)], d=0.75, wob=0.3))
    return svg(300, 300, "".join(b))


def motif_sep_2():   # scallop shell
    ribs = [f"M150,250 L{150 + 110 * math.cos(math.radians(a)):.0f},{170 - 110 * math.sin(math.radians(a)):.0f}"
            for a in range(25, 160, 22)]
    shell = path("M150,250 L60,190 Q50,120 90,80 Q150,40 210,80 Q250,120 240,190 Z")
    b = [wash("#f2b89a", [shell, path("M118,252 L182,252 L170,226 L130,226 Z")], d=0.65, edge=1.3, wob=0.3, gran=0.15)]
    b.append(ink("#c9785a", [path(" ".join(ribs))], d=0.5, w=3.5, wob=0.2))
    return svg(300, 300, "".join(b))


def motif_sep_3():   # birthday balloon
    x, y, r = 150, 120, 80
    b = [ink("#9a8a80", [path("M150,222 Q130,250 156,290")], d=0.6, w=3, wob=0.3)]
    b.append(wash("#e8708a", [path(f"M{x},{y - r} C{x + r * 1.3},{y - r} {x + r * 1.1},{y + r * 0.9} {x},{y + r * 1.1} "
                                   f"C{x - r * 1.1},{y + r * 0.9} {x - r * 1.3},{y - r} {x},{y - r} Z"),
                              path("M140,212 L160,212 L150,198 Z")], d=0.72, edge=1.2, wob=0.3))
    b.append(wash("#f9c4cf", [ellipse(118, 84, 14, 24, rot=30)], d=0.5, wob=0.1))
    return svg(300, 300, "".join(b))


def motif_oct_1():   # maple leaf
    b = [wash("#e07a45", [maple(150, 140, 120, rot=-12)], d=0.75, edge=1.1, wob=0.35, gran=0.15)]
    b.append(ink("#8a3e22", [maple_veins(150, 140, 120, rot=-12)], d=0.35, w=3, wob=0.2))
    b.append(ink("#8a3e22", [path("M160,184 Q168,240 150,280")], d=0.7, w=5, wob=0.2))
    return svg(300, 300, "".join(b))


def motif_oct_2():   # acorn
    b = [wash("#c98a4a", [path("M88,140 Q84,236 150,270 Q216,236 212,140 Z")], d=0.75, edge=1.2, wob=0.25, gran=0.1)]
    b.append(wash("#7a5030", [path("M72,148 Q70,82 150,78 Q230,82 228,148 Q150,162 72,148 Z")], d=0.8, wob=0.25, gran=0.35))
    b.append(ink("#4a3020", [path("M150,80 Q152,52 170,36")], d=0.8, w=8, wob=0.1))
    b.append(ink("#5a3820", [path("M92,112 Q150,124 208,112 M84,132 Q150,146 216,132")], d=0.35, w=3, wob=0.2))
    return svg(300, 300, "".join(b))


def motif_oct_3():   # toadstool
    b = [wash("#f2e6d2", [path("M124,150 Q118,230 112,262 L188,262 Q182,230 176,150 Z")], d=0.6, edge=1.3, wob=0.25)]
    b.append(ink("#c9b49a", [path("M124,150 Q118,230 112,262 L188,262 Q182,230 176,150")], d=0.4, w=3, wob=0.2))
    b.append(f'<g reserve="spots">{circle(100, 110, 14)}{circle(160, 84, 12)}{circle(210, 124, 13)}{circle(150, 136, 9)}</g>')
    b.append(wash("#d8463a", [path("M40,160 Q46,60 150,52 Q254,60 260,160 Q150,176 40,160 Z")], d=0.75, edge=1.2, wob=0.3,
                  extra='keepout="spots"'))
    return svg(300, 300, "".join(b))


PIECES = {k: (v, 1000 if k.startswith("fill_") else 300) for k, v in list(globals().items())
          if callable(v) and k.split("_")[0] in ("fill", "motif") and k.split("_")[1] in ("apr", "sep", "oct")}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "png"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name)
