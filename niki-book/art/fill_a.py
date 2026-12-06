"""Filler vignettes and small motifs for the sparser months, January through March.

Wide scenes sit in the empty space under a text column; motifs are sprinkled around the page.
Run from niki-book/:  python3 art/fill_a.py [key ...]
"""
import math
import os
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, stroke, solid, wash, ink, path, ellipse, circle, svg, watercolor
from storybook import INKC, SOFTINK, PEACH, MINT, SKY, BUTTER, ROSE

sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from svgkit import leaf  # noqa: E402

SHADOW = "#9aa3b8"
LILAC = "#e3dcf0"


def blob(cx, cy, rx, ry, seed=1, amp=0.12, n=9):
    """Irregular soft closed shape: an ellipse whose radius wanders a little."""
    rng = [math.sin(seed * 12.9898 + k * 78.233) * 43758.5453 % 1 for k in range(2 * n)]
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        r = 1 + amp * (2 * rng[i] - 1)
        pts.append((cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)))
    mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    d = f"M{mids[-1][0]:.1f},{mids[-1][1]:.1f}"
    for p, m in zip(pts, mids):
        d += f" Q{p[0]:.1f},{p[1]:.1f} {m[0]:.1f},{m[1]:.1f}"
    return path(d + " Z")


def soft_ground(color, shapes, d=0.34):
    return wash(color, shapes, d=d, soft=0.55, wob=0.6)


def shadow(cx, cy, rx, ry=10, d=0.35):
    return wash(SHADOW, [ellipse(cx, cy, rx, ry)], d=d, soft=0.4)


def heart(cx, cy, s=1.0):
    return path(f"M{cx},{cy} c{-8 * s},{-14 * s} {-28 * s},{-6 * s} {-20 * s},{10 * s} l{20 * s},{18 * s} "
                f"l{20 * s},{-18 * s} c{8 * s},{-16 * s} {-12 * s},{-24 * s} {-20 * s},{-10 * s} Z")


def note(x, y, s=1.0):
    return [ellipse(x, y, 9 * s, 7 * s, rot=-20), stroke(f"M{x + 8 * s},{y - 2 * s} L{x + 8 * s},{y - 38 * s} "
                                                      f"Q{x + 18 * s},{y - 30 * s} {x + 24 * s},{y - 22 * s}", 4 * s)]


def palm(x, y, h, lean=0.0, s=1.0):
    """Trunk from (x,y) up h px; returns (trunk shapes, frond shapes)."""
    tx, ty = x + lean * h, y - h
    trunk = [stroke(f"M{x},{y} Q{x + lean * h * 0.2},{y - h * 0.5} {tx},{ty}", 11 * s)]
    fronds = []
    for a, ln in ((-160, 70), (-130, 62), (-95, 50), (-50, 62), (-20, 70), (180, 52), (5, 52)):
        r = math.radians(a)
        ex, ey = tx + math.cos(r) * ln * s, ty + math.sin(r) * ln * s + 18 * s
        cx, cy = tx + math.cos(r) * ln * s * 0.5, ty + math.sin(r) * ln * s * 0.5 - 14 * s
        fronds.append(path(f"M{tx},{ty} Q{cx},{cy - 10 * s} {ex},{ey} Q{cx},{cy + 8 * s} {tx},{ty + 4 * s} Z"))
    return trunk, fronds


def snowflake(cx, cy, r):
    d = ""
    for k in range(6):
        a = math.radians(k * 60 - 90)
        ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
        d += f"M{cx},{cy} L{ex:.1f},{ey:.1f} "
        for t in (0.55,):
            bx, by = cx + r * t * math.cos(a), cy + r * t * math.sin(a)
            for da in (-40, 40):
                b2 = a + math.radians(da)
                d += f"M{bx:.1f},{by:.1f} L{bx + r * 0.32 * math.cos(b2):.1f},{by + r * 0.32 * math.sin(b2):.1f} "
    return d


# ======================================================================= January
def fill_jan_l():
    """Sunday dinner party: a long table under string lights."""
    W, H = 700, 500
    b = [soft_ground(BUTTER, [blob(350, 250, 320, 210, seed=3)], d=0.3),
         soft_ground(PEACH, [blob(560, 140, 110, 80, seed=5)], d=0.25)]
    # string lights
    b.append(ink(SOFTINK, [path("M40,70 Q190,150 350,80 Q510,150 660,70")], d=0.55, w=2.5, wob=0.3))
    bulbs = []
    for t in [i / 10 for i in range(1, 10)]:
        if t < 0.5:
            u = t * 2
            x = (1 - u) ** 2 * 40 + 2 * (1 - u) * u * 190 + u ** 2 * 350
            y = (1 - u) ** 2 * 70 + 2 * (1 - u) * u * 150 + u ** 2 * 80
        else:
            u = (t - 0.5) * 2
            x = (1 - u) ** 2 * 350 + 2 * (1 - u) * u * 510 + u ** 2 * 660
            y = (1 - u) ** 2 * 80 + 2 * (1 - u) * u * 150 + u ** 2 * 70
        bulbs.append(ellipse(x, y + 12, 7, 10))
    b.append(wash("#f6c75a", bulbs, d=0.85, wob=0.2))
    b.append(wash("#f6e3a8", [circle(float(e.split('cx="')[1].split('"')[0]), float(e.split('cy="')[1].split('"')[0]), 22)
                              for e in bulbs], d=0.35, soft=0.6))
    # table
    b.append(shadow(350, 452, 290, 14))
    top = path("M70,300 L630,300 L660,390 L40,390 Z")
    cloth = path("M40,390 L660,390 L656,440 Q350,452 44,440 Z")
    b.append(wash("#e6cfae", [top], d=0.6, edge=1.2, wob=0.3, gran=0.12))
    b.append(wash("#e7a0a4", [cloth], d=0.7, edge=1.1, wob=0.35, gran=0.15))
    b.append(ink("#c97b80", [path("M90,398 L86,440 M170,398 L168,444 M250,398 L250,446 M330,398 L330,448 "
                                  "M410,398 L410,448 M490,398 L492,446 M570,398 L574,444")], d=0.35, w=2, wob=0.3))
    b.append(wash("#d98f94", [path("M50,384 L650,384 L660,392 L40,392 Z")], d=0.6, wob=0.2))
    # plates, food, glasses, candles
    plates = [(150, 352), (290, 340), (420, 340), (560, 352)]
    b.append(wash("#7f9fbf", [path(f"M{x - 46},{y} a46,15 0 1,0 92,0 a46,15 0 1,0 -92,0 Z M{x - 34},{y} a34,10 0 1,0 68,0 a34,10 0 1,0 -68,0 Z",
                                   'fill-rule="evenodd"') for x, y in plates], d=0.6, wob=0.2))
    b.append(wash("#e0874f", [ellipse(150, 348, 22, 7), ellipse(560, 348, 22, 7)], d=0.65, wob=0.3))
    b.append(wash("#7fae5c", [ellipse(290, 336, 20, 7), ellipse(420, 336, 20, 7)], d=0.65, wob=0.3))
    # big bowl in the middle
    b.append(wash("#7aa6c2", [path("M310,318 Q355,350 400,318 Z")], d=0.75, wob=0.2))
    b.append(wash("#f2c14e", [path("M314,318 Q330,296 356,304 Q380,296 396,318 Z")], d=0.75, wob=0.3))
    for x in (230, 480):
        b.append(wash("#c9a24a", [ellipse(x, 320, 18, 6)], d=0.75, wob=0.15))
        b.append(wash("#eadfc8", [path(f"M{x - 8},{318} L{x + 8},{318} L{x + 8},{250} L{x - 8},{250} Z")], d=0.75, edge=1.2, wob=0.2))
        b.append(wash("#f6a640", [path(f"M{x},{244} Q{x - 9},{232} {x},{214} Q{x + 9},{232} {x},{244} Z")], d=0.85, wob=0.15))
        b.append(wash("#f6e3a8", [circle(x, 232, 26)], d=0.35, soft=0.6))
    glasses = [(205, 318), (370, 306), (520, 318)]
    for x, y in glasses:
        b.append(wash("#b8455a", [path(f"M{x - 12},{y - 36} Q{x},{y - 26} {x + 12},{y - 36} Q{x + 12},{y - 22} {x},{y - 18} "
                                       f"Q{x - 12},{y - 22} {x - 12},{y - 36} Z")], d=0.75, wob=0.2))
        b.append(ink("#a9a4b8", [path(f"M{x - 15},{y - 52} Q{x - 16},{y - 20} {x},{y - 16} Q{x + 16},{y - 20} {x + 15},{y - 52} "
                                      f"M{x},{y - 16} L{x},{y} M{x - 10},{y} L{x + 10},{y}")], d=0.6, w=2.4, wob=0.15))
    # a few sparkles
    b.append(ink("#e0a640", [path("M110,190 l0,16 M102,198 l16,0 M600,210 l0,14 M593,217 l14,0 M350,170 l0,12 M344,176 l12,0")],
                 d=0.6, w=2.5, wob=0.1))
    return svg(W, H, "".join(b))


def fill_jan_r():
    """Palm Beach: a grand pink-and-cream hotel by the sea, palms out front."""
    W, H = 600, 572
    b = [wash(SKY, [blob(300, 250, 280, 230, seed=7)], d=0.36, soft=0.55, wob=0.6, extra='keepout="hotel"'),
         soft_ground(BUTTER, [blob(470, 110, 70, 60, seed=2)], d=0.4)]
    b.append(wash("#f2c14e", [circle(470, 108, 34)], d=0.6, wob=0.2))
    b.append('<g reserve="hotel">' + path("M150,252 L450,252 L450,374 L150,374 Z") + path("M140,252 L300,214 L460,252 Z")
             + path("M180,160 L250,160 L250,252 L180,252 Z") + path("M350,160 L420,160 L420,252 L350,252 Z")
             + path("M172,162 L215,118 L258,162 Z") + path("M342,162 L385,118 L428,162 Z") + '</g>')
    # sea + sand
    b.append(wash("#7fb3cf", [path("M24,360 Q300,344 576,360 L576,410 Q300,398 24,410 Z")], d=0.55, wob=0.35, soft=0.05,
                  extra='keepout="hotel"'))
    b.append(ink("#ffffff", [path("M80,380 q10,-5 20,0 M260,372 q10,-5 20,0 M440,384 q10,-5 20,0")], d=0.0, w=2))
    b.append(wash("#ecd29e", [path("M20,404 Q300,392 580,404 Q570,520 300,530 Q40,522 20,404 Z")], d=0.5, soft=0.15, wob=0.4))
    # hotel: centre block with two towers
    walls = [path("M150,250 L450,250 L450,372 L150,372 Z"), path("M180,160 L250,160 L250,252 L180,252 Z"),
             path("M350,160 L420,160 L420,252 L350,252 Z")]
    b.append(wash("#f6e7d2", walls, d=0.6, edge=1.3, wob=0.25, gran=0.1))
    b.append(wash("#efc7b4", [path("M150,250 L450,250 L450,266 L150,266 Z")], d=0.5, wob=0.2))
    roofs = [path("M172,162 L215,118 L258,162 Z"), path("M342,162 L385,118 L428,162 Z"),
             path("M140,252 L300,214 L460,252 Z")]
    b.append(wash("#d07a52", roofs, d=0.8, edge=1.1, wob=0.25))
    wins = []
    for x in range(176, 440, 34):
        wins.append(path(f"M{x},{330} L{x},{306} Q{x + 9},{294} {x + 18},{306} L{x + 18},{330} Z"))
        wins.append(path(f"M{x},{290} L{x},{276} L{x + 18},{276} L{x + 18},{290} Z"))
    for x in (198, 368):
        wins.append(path(f"M{x},{230} L{x},{200} Q{x + 17},{184} {x + 34},{200} L{x + 34},{230} Z"))
    b.append(wash("#7f9fbf", wins, d=0.6, wob=0.15))
    b.append(wash("#c8826a", [path("M282,372 L282,330 Q300,312 318,330 L318,372 Z")], d=0.7, wob=0.15))
    b.append(shadow(300, 376, 170, 8))
    # palms in front
    for x, h, lean in ((92, 250, 0.12), (520, 230, -0.14), (470, 160, 0.1)):
        tr, fr = palm(x, 430, h, lean)
        b.append(wash("#b7895a", tr, d=0.7, wob=0.3))
        b.append(wash("#5f9e5a", fr, d=0.75, edge=1.1, wob=0.35))
        b.append(shadow(x, 432, 34, 6))
    # beach umbrella
    b.append(ink("#8a6a52", [path("M250,470 L262,412")], d=0.8, w=4, wob=0.1))
    b.append(wash("#ef7f9a", [path("M214,420 Q262,368 312,404 Q262,400 214,420 Z")], d=0.8, wob=0.2))
    b.append(ink("#3f6f9a", [path("M44,190 q8,-8 16,0 q8,-8 16,0 M520,250 q7,-7 14,0 q7,-7 14,0")], d=0.5, w=2.5, wob=0.2))
    return svg(W, H, "".join(b))


# ======================================================================= February
def fill_feb_l():
    """The snowy drive: a little van on a winding road past white hills and a crater."""
    W, H = 1000, 400
    b = [soft_ground(SKY, [blob(500, 190, 480, 175, seed=11, amp=0.08)], d=0.33),
         soft_ground(LILAC, [blob(800, 110, 150, 70, seed=4)], d=0.3)]
    # far mountains
    b.append(wash("#a9b7cc", [path("M40,250 L150,150 L230,215 L330,120 L430,210 L520,160 L640,240 L40,250 Z"),
                              path("M600,250 L700,170 L760,205 L860,140 L960,250 Z")], d=0.5, edge=1.0, wob=0.4, gran=0.2))
    b.append(wash("#ffffff", [], d=0))
    # crater cone
    b.append(wash("#6d5a5e", [path("M680,262 Q730,196 760,188 L820,188 Q850,196 900,262 Z")], d=0.65, edge=1.1, wob=0.35, gran=0.3))
    b.append(wash("#3f3338", [ellipse(790, 190, 30, 6)], d=0.7, wob=0.2))
    b.append(wash("#eef2f8", [path("M760,190 Q770,206 784,198 Q796,212 808,200 Q818,210 820,190 Z")], d=0.0))
    # snow fields
    b.append(wash("#dfe6ef", [path("M20,262 Q250,232 500,258 Q760,232 980,256 L980,330 Q500,360 20,330 Z")], d=0.45, edge=1.3, wob=0.4))
    # road
    road = path("M60,352 Q260,300 470,318 Q690,336 940,284 L948,300 Q700,356 470,338 Q270,322 70,372 Z")
    b.append(wash("#8b8f9c", [road], d=0.55, wob=0.3, gran=0.2))
    b.append(ink("#f2c14e", [path("M120,348 l30,-8 M240,322 l30,-5 M380,318 l30,1 M520,330 l30,2 M660,330 l30,-3 M800,312 l30,-6")],
                 d=0.7, w=3, wob=0.1))
    # van
    vx, vy = 400, 300
    b.append(shadow(vx + 20, vy + 26, 70, 7))
    body = path(f"M{vx - 50},{vy + 18} L{vx - 50},{vy - 26} Q{vx - 48},{vy - 44} {vx - 28},{vy - 44} L{vx + 50},{vy - 44} "
                f"Q{vx + 66},{vy - 44} {vx + 76},{vy - 20} L{vx + 90},{vy - 6} L{vx + 90},{vy + 18} Z")
    b.append(wash("#e9845a", [body], d=0.8, edge=1.1, wob=0.25))
    b.append(wash("#f7f1e8", [path(f"M{vx - 50},{vy - 2} L{vx + 90},{vy - 2} L{vx + 90},{vy + 6} L{vx - 50},{vy + 6} Z")], d=0.5, wob=0.2))
    b.append(wash("#9cc4dc", [path(f"M{vx - 38},{vy - 34} L{vx - 6},{vy - 34} L{vx - 6},{vy - 12} L{vx - 38},{vy - 12} Z"),
                              path(f"M{vx + 2},{vy - 34} L{vx + 40},{vy - 34} L{vx + 40},{vy - 12} L{vx + 2},{vy - 12} Z"),
                              path(f"M{vx + 50},{vy - 34} L{vx + 64},{vy - 34} L{vx + 76},{vy - 12} L{vx + 50},{vy - 12} Z")],
                  d=0.7, wob=0.15))
    b.append(wash("#f4f6fa", [path(f"M{vx - 52},{vy - 44} Q{vx + 10},{vy - 62} {vx + 66},{vy - 44} Z")], d=0.4, edge=1.6, wob=0.3))
    b.append(wash("#3a3438", [circle(vx - 24, vy + 20, 13), circle(vx + 60, vy + 20, 13)], d=0.85, wob=0.1))
    b.append(wash("#c9c3c0", [circle(vx - 24, vy + 20, 5), circle(vx + 60, vy + 20, 5)], d=0.6))
    b.append(wash("#f6e3a8", [path(f"M{vx + 90},{vy + 2} L{vx + 160},{vy - 12} L{vx + 160},{vy + 26} Z")], d=0.35, soft=0.5))
    # little pines dusted with snow
    for x, y, s in ((130, 300, 1.0), (170, 296, 0.75), (600, 290, 0.9), (640, 300, 1.1), (880, 300, 0.85)):
        b.append(wash("#4f7f6a", [path(f"M{x},{y - 70 * s} L{x + 24 * s},{y - 18 * s} L{x - 24 * s},{y - 18 * s} Z"),
                                  path(f"M{x},{y - 50 * s} L{x + 30 * s},{y} L{x - 30 * s},{y} Z")], d=0.75, wob=0.25))
        b.append(wash("#8a6a52", [path(f"M{x - 4 * s},{y} L{x + 4 * s},{y} L{x + 4 * s},{y + 10 * s} L{x - 4 * s},{y + 10 * s} Z")], d=0.6))
    # falling snow
    rng = [(math.sin(k * 3.7) * 0.5 + 0.5, math.cos(k * 5.3) * 0.5 + 0.5) for k in range(40)]
    flakes = [circle(40 + u * 920, 30 + v * 280, 3 + (k % 3)) for k, (u, v) in enumerate(rng)]
    b.append(wash("#b9c6da", flakes, d=0.45, wob=0.2, edge=1.5))
    return svg(W, H, "".join(b))


# ======================================================================= March
def fill_mar_l():
    """Dancing on the rooftop on the first nice spring day."""
    W, H = 700, 500
    b = [soft_ground(MINT, [blob(350, 240, 320, 210, seed=9)], d=0.34),
         soft_ground(BUTTER, [blob(120, 110, 80, 70, seed=6)], d=0.4)]
    b.append(wash("#f2c14e", [circle(120, 108, 36)], d=0.6, wob=0.2))
    b.append(ink("#e8b43e", [path("M120,52 l0,-16 M66,108 l-16,0 M80,68 l-11,-11 M160,68 l11,-11")], d=0.6, w=3, wob=0.1))
    # skyline behind
    b.append(wash("#b9c0cf", [path("M300,300 L300,180 L350,180 L350,300 Z"), path("M360,300 L360,140 L410,140 L410,300 Z"),
                              path("M560,300 L560,200 L620,200 L620,300 Z"), path("M420,300 L420,220 L470,220 L470,300 Z")],
                  d=0.4, wob=0.3, soft=0.05))
    # water tower
    b.append(wash("#9b6a4a", [path("M170,170 L250,170 L246,262 L174,262 Z")], d=0.7, edge=1.1, wob=0.3, gran=0.3))
    b.append(ink("#6e4630", [path("M172,196 L248,196 M172,226 L248,226 M180,262 L170,330 M240,262 L250,330 M182,300 L238,300 "
                                  "M178,262 L242,320 M242,262 L178,320")], d=0.65, w=3, wob=0.2))
    b.append(wash("#6e4630", [path("M162,172 L210,126 L258,172 Z")], d=0.75, wob=0.25))
    # bunting
    b.append(ink(SOFTINK, [path("M260,120 Q440,190 660,110")], d=0.5, w=2.2, wob=0.3))
    cols = ["#ef7f9a", "#f2c14e", "#7fb3cf", "#a7d08c", "#c9a3e0", "#f29a5a"]
    flags = []
    for i, t in enumerate([0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92]):
        x = (1 - t) ** 2 * 260 + 2 * (1 - t) * t * 440 + t * t * 660
        y = (1 - t) ** 2 * 120 + 2 * (1 - t) * t * 190 + t * t * 110
        flags.append((cols[i % len(cols)], path(f"M{x - 14},{y} L{x + 14},{y} L{x},{y + 30} Z")))
    for c, f in flags:
        b.append(wash(c, [f], d=0.75, wob=0.2))
    # roof deck + parapet
    b.append(wash("#d9c3a8", [path("M30,360 L670,360 L670,470 Q350,486 30,470 Z")], d=0.55, edge=1.2, wob=0.35, gran=0.15))
    b.append(wash("#c47a5a", [path("M30,330 L670,330 L670,362 L30,362 Z")], d=0.7, edge=1.1, wob=0.3, gran=0.25))
    b.append(ink("#a05a3e", [path("M30,346 L670,346 M80,330 L80,346 M160,346 L160,362 M240,330 L240,346 M320,346 L320,362 "
                                  "M400,330 L400,346 M480,346 L480,362 M560,330 L560,346 M640,346 L640,362")], d=0.4, w=2, wob=0.2))
    # pots of spring flowers
    for x, c in ((90, "#ef7f9a"), (600, "#f2c14e"), (540, "#c9a3e0")):
        b.append(shadow(x, 434, 34, 6))
        b.append(wash("#d07a52", [path(f"M{x - 26},{390} L{x + 26},{390} L{x + 20},{432} L{x - 20},{432} Z")], d=0.8, wob=0.2))
        b.append(wash("#6f9f55", [stroke(f"M{x},{390} Q{x - 6},{366} {x - 14},{350}", 4), stroke(f"M{x},{390} L{x + 2},{344}", 4),
                                  stroke(f"M{x},{390} Q{x + 8},{364} {x + 16},{352}", 4), leaf(x - 12, 376, 26, 9, rot=-50),
                                  leaf(x + 12, 374, 26, 9, rot=50)], d=0.75, wob=0.2))
        b.append(wash(c, [circle(x - 14, 346, 10), circle(x + 2, 338, 11), circle(x + 16, 348, 10)], d=0.8, wob=0.25))
    # boombox and music notes
    bx, by = 330, 420
    b.append(shadow(bx, by + 26, 70, 7))
    b.append(wash("#7fb3cf", [path(f"M{bx - 62},{by - 28} L{bx + 62},{by - 28} Q{bx + 70},{by - 28} {bx + 70},{by - 18} "
                                   f"L{bx + 70},{by + 22} L{bx - 70},{by + 22} L{bx - 70},{by - 18} Q{bx - 70},{by - 28} {bx - 62},{by - 28} Z")],
                  d=0.8, edge=1.1, wob=0.2))
    b.append(ink("#4f6f8a", [path(f"M{bx - 40},{by - 28} Q{bx},{by - 62} {bx + 40},{by - 28}")], d=0.8, w=5, wob=0.1))
    b.append(wash("#34415c", [circle(bx - 38, by, 17), circle(bx + 38, by, 17)], d=0.8, wob=0.1))
    b.append(wash("#cfdff0", [circle(bx - 38, by, 6), circle(bx + 38, by, 6)], d=0.6))
    b.append(wash("#f2c14e", [path(f"M{bx - 12},{by - 16} L{bx + 12},{by - 16} L{bx + 12},{by - 6} L{bx - 12},{by - 6} Z")], d=0.8))
    b.append(wash("#5a5a8a", note(400, 330, 1.1) + note(452, 286, 0.9) + note(250, 300, 1.0) + note(510, 250, 0.8),
                  d=0.75, wob=0.2))
    b.append(ink("#e08aa0", [path("M300,268 q6,-8 12,0 M360,250 q6,-8 12,0 M480,320 q6,-8 12,0")], d=0.6, w=2.5, wob=0.2))
    return svg(W, H, "".join(b))


def fill_mar_r():
    """Santa Barbara day trip: mission bell tower, palms, the wharf and a sailboat."""
    W, H = 800, 400
    b = [wash(SKY, [blob(400, 190, 380, 175, seed=13, amp=0.08)], d=0.33, soft=0.55, wob=0.6, extra='keepout="mission"'),
         soft_ground(PEACH, [blob(640, 90, 110, 60, seed=8)], d=0.3)]
    b.append('<g reserve="mission">' + path("M88,316 L88,244 L292,244 L292,316 Z") + path("M228,316 L228,174 L292,174 L292,316 Z")
             + path("M224,174 L260,140 L296,174 Z")
             + path("M80,244 L190,206 L300,244 Z") + '</g>')
    # mountains
    b.append(wash("#9fb68a", [path("M30,230 Q120,120 230,170 Q330,90 440,160 Q560,100 660,170 Q730,140 780,200 L780,240 L30,240 Z")],
                  d=0.5, edge=1.0, wob=0.4, gran=0.25, extra='keepout="mission"'))
    b.append(wash("#7e9a6e", [path("M30,236 Q200,190 380,220 Q560,190 780,226 L780,246 L30,246 Z")], d=0.4, soft=0.2, wob=0.3,
                  extra='keepout="mission"'))
    # sea
    b.append(wash("#7fb3cf", [path("M20,250 Q400,236 780,250 L780,316 Q400,304 20,316 Z")], d=0.55, wob=0.3, soft=0.05,
                  extra='keepout="mission"'))
    b.append(wash("#ecd29e", [path("M20,312 Q400,298 780,312 Q770,380 400,386 Q30,380 20,312 Z")], d=0.5, soft=0.15, wob=0.4))
    # wharf on stilts
    b.append(wash("#9b7a5e", [path("M440,262 L740,248 L740,256 L440,270 Z")], d=0.8, wob=0.2))
    b.append(ink("#7a5a44", [path(" ".join(f"M{x},{262 - (x - 440) * 0.047 + 4} L{x},{290 - (x - 440) * 0.03}" for x in range(450, 740, 26)))],
                 d=0.7, w=3, wob=0.15))
    # sailboat
    b.append(wash("#f7f1e8", [path("M600,236 L600,170 L640,232 Z"), path("M594,236 L594,186 L566,232 Z")], d=0.35, edge=1.8, wob=0.2))
    b.append(wash("#d07a52", [path("M560,238 L650,238 L640,252 L570,252 Z")], d=0.8, wob=0.15))
    b.append(ink("#7a5a44", [path("M598,170 L598,240")], d=0.8, w=2.5))
    # mission with bell tower
    b.append(shadow(200, 318, 130, 8))
    b.append(wash("#f6efe2", [path("M90,316 L90,240 L290,240 L290,316 Z"), path("M230,316 L230,170 L290,170 L290,316 Z")],
                  d=0.55, edge=1.4, wob=0.25, gran=0.08))
    b.append(wash("#d07a52", [path("M80,244 L190,206 L300,244 Z"), path("M224,174 L260,140 L296,174 Z")], d=0.85, edge=1.1, wob=0.25))
    b.append(wash("#c9a24a", [path("M250,200 L250,186 Q260,176 270,186 L270,200 Z")], d=0.6, wob=0.15))
    b.append(wash("#8a6a52", [path("M108,316 L108,276 Q122,262 136,276 L136,316 Z"), path("M150,316 L150,276 Q164,262 178,276 L178,316 Z"),
                              path("M192,316 L192,276 Q206,262 220,276 L220,316 Z")], d=0.55, wob=0.15))
    b.append(ink("#a08a76", [path("M258,190 L262,190 M260,186 L260,196")], d=0.6, w=2))
    # palms
    for x, h, lean in ((340, 200, 0.08), (390, 160, -0.1), (40, 170, 0.12)):
        tr, fr = palm(x, 330, h, lean, s=0.9)
        b.append(wash("#b7895a", tr, d=0.7, wob=0.3))
        b.append(wash("#5f9e5a", fr, d=0.75, edge=1.1, wob=0.35))
    b.append(ink("#3f6f9a", [path("M480,120 q7,-7 14,0 q7,-7 14,0 M560,80 q6,-6 12,0 q6,-6 12,0")], d=0.5, w=2.5, wob=0.2))
    return svg(W, H, "".join(b))


# ======================================================================= motifs
def _motif(body):
    return svg(300, 300, "".join(body))


def motif_jan_1():  # snowflake
    return _motif([ink("#7fa6cc", [path(snowflake(150, 150, 110))], d=0.85, w=14, wob=0.15),
                   wash("#7fa6cc", [circle(150, 150, 18)], d=0.7, wob=0.1)])


def motif_jan_2():  # mitten
    m = path("M100,250 L100,140 Q100,60 160,60 Q210,62 212,130 L214,160 Q240,130 262,150 Q276,170 246,200 L214,232 L214,250 Z")
    cuff = path("M92,236 L222,236 L222,276 L92,276 Z")
    return _motif([wash("#d9534f", [m], d=0.8, edge=1.1, wob=0.25, gran=0.15),
                   wash("#f4efe6", [cuff], d=0.45, edge=1.5, wob=0.25),
                   ink("#ffffff", [], d=0),
                   wash("#f4efe6", [circle(130, 150, 9), circle(170, 120, 9), circle(160, 190, 9)], d=0.55, wob=0.1)])


def motif_jan_3():  # star
    pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36)
        r = 120 if k % 2 == 0 else 52
        pts.append(f"{150 + r * math.cos(a):.1f},{158 + r * math.sin(a):.1f}")
    return _motif([wash("#f2c14e", [path("M" + " L".join(pts) + " Z")], d=0.8, edge=1.1, wob=0.25)])


def motif_feb_1():  # heart
    return _motif([wash("#e05a6a", [heart(150, 110, 5.2)], d=0.8, edge=1.1, wob=0.25)])


def motif_feb_2():  # love letter
    env = path("M40,90 L260,90 L260,240 L40,240 Z")
    return _motif([wash("#f4e6d8", [env], d=0.55, edge=1.4, wob=0.25),
                   ink("#c9a48a", [path("M40,90 L150,180 L260,90 M40,240 L120,166 M260,240 L180,166")], d=0.7, w=6, wob=0.15),
                   wash("#e05a6a", [heart(150, 168, 1.8)], d=0.85, wob=0.15)])


def motif_feb_3():  # little green aurora star
    return _motif([wash("#78c9a4", [path("M150,30 Q166,134 270,150 Q166,166 150,270 Q134,166 30,150 Q134,134 150,30 Z")],
                        d=0.8, edge=1.1, wob=0.2),
                   wash("#c3e9d6", [circle(150, 150, 30)], d=0.5, soft=0.3)])


def motif_mar_1():  # tulip
    cup = path("M100,150 Q92,80 120,70 L150,104 L180,70 Q208,80 200,150 Q150,186 100,150 Z")
    return _motif([wash("#6f9f55", [stroke("M150,160 Q148,220 150,280", 12), leaf(118, 236, 110, 30, rot=-60),
                                    leaf(184, 246, 96, 28, rot=60)], d=0.8, wob=0.2),
                   wash("#ef7f9a", [cup], d=0.85, edge=1.1, wob=0.25)])


def motif_mar_2():  # raindrop
    return _motif([wash("#7fb3cf", [path("M150,30 Q230,150 230,190 Q230,270 150,270 Q70,270 70,190 Q70,150 150,30 Z")],
                        d=0.75, edge=1.2, wob=0.2),
                   wash("#ffffff", [], d=0)])


def motif_mar_3():  # four-leaf clover
    lv = [heart(150, 150 - 18 * 3.0, 3.0).replace('<path ', f'<path transform="rotate({a} 150 150)" ') for a in (0, 90, 180, 270)]
    return _motif([wash("#6f9f55", [stroke("M150,170 Q170,230 200,276", 12)], d=0.8, wob=0.2),
                   wash("#7fb36a", lv, d=0.8, edge=1.1, wob=0.25)])


PIECES = {
    "fill_jan_l": (fill_jan_l, 1000), "fill_jan_r": (fill_jan_r, 1000), "fill_feb_l": (fill_feb_l, 1000),
    "fill_mar_l": (fill_mar_l, 1000), "fill_mar_r": (fill_mar_r, 1000),
}
for _m in ("jan", "feb", "mar"):
    for _i in (1, 2, 3):
        _k = f"motif_{_m}_{_i}"
        PIECES[_k] = (globals()[_k], 300)

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name)
