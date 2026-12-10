"""October spread (the moving month): a dollhouse cutaway apartment across the bottom of the right page,
leaves drifting across the left page, keys dangling from the top edge, and the running thread.
Run from niki-book/:  python3 art/month_october.py [key ...]
"""
import math
import re
import os
import random
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import HERE, watercolor, svg, wash, ink, path, ellipse, circle, stroke, text, maple  # noqa: E402
from storybook import PEACH, MINT, SKY, BUTTER, ROSE  # noqa: E402,F401
from fill_b import rot, poly, blob, rrect, sparkle, bird  # noqa: E402,F401
from concept_b import trail  # noqa: E402
import importlib.util  # noqa: E402
_spec = importlib.util.spec_from_file_location("art_month_september", os.path.join(os.path.dirname(os.path.abspath(__file__)), "month_september.py"))
_sep = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_sep)
hires, crop = _sep.hires, _sep.crop

AUTUMN = ["#d9622b", "#e8923a", "#c4442e", "#e9b43c", "#b8642a", "#9b2d3a"]
BROWN = "#6e5244"


def _maple_leaves(rng, spots):
    out = []
    for x, y, s in spots:
        c = rng.choice(AUTUMN)
        r = rng.uniform(-60, 60)
        if rng.random() < 0.7:
            out.append(wash(c, [maple(x, y, s, rot=r)], d=0.72, edge=0.9, wob=0.3, gran=0.15, extra='dry="0"'))
            out.append(ink(c, [path(f"M{x:.0f},{y + s * 0.36:.0f} l{s * 0.1 * math.sin(math.radians(-r)):.1f},{s * 0.5:.1f}")],
                           d=0.7, w=max(1.6, s / 30), wob=0.2))
        else:
            rr = math.radians(r)
            L, Wd = s * 1.5, s * 0.6
            ca, sa = math.cos(rr), math.sin(rr)
            tip = (x + sa * L / 2, y - ca * L / 2)
            bot = (x - sa * L / 2, y + ca * L / 2)
            side = lambda k: (x + ca * Wd / 2 * k, y + sa * Wd / 2 * k)
            a, b_ = side(1), side(-1)
            out.append(wash(c, [path(f"M{bot[0]:.1f},{bot[1]:.1f} Q{a[0]:.1f},{a[1]:.1f} {tip[0]:.1f},{tip[1]:.1f} "
                                     f"Q{b_[0]:.1f},{b_[1]:.1f} {bot[0]:.1f},{bot[1]:.1f} Z")], d=0.7, edge=0.9, wob=0.25, extra='dry="0"'))
            out.append(ink(c, [path(f"M{bot[0]:.1f},{bot[1]:.1f} L{tip[0]:.1f},{tip[1]:.1f}")], d=0.6, w=1.4, wob=0.1))
    return out


def leaves_l():
    """Leaves blowing across the left page (768x960), big ones in the margin, small ones drifting over to the gutter."""
    rng = random.Random(7)
    spots = [(120, 140, 88), (200, 330, 54), (70, 460, 70), (210, 560, 36), (120, 690, 104), (250, 760, 30),
             (40, 300, 30), (260, 130, 34), (160, 860, 46), (40, 600, 26), (730, 180, 30), (735, 420, 24),
             (720, 640, 34), (330, 830, 20), (250, 470, 22)]
    b = _maple_leaves(rng, spots)
    # the wind: a few loose breezy strokes the leaves ride on
    b.append(ink("#b8a898", [path("M20,230 q60,-30 120,0 t120,-6 M60,520 q50,-24 100,0 t90,0 M160,780 q40,-20 80,0 t70,0")],
                 d=0.35, w=2.2, wob=0.4))
    return svg(768, 960, "".join(b))


def leaves_r():
    """A few leaves that blew over onto the right page, kept out of the text."""
    rng = random.Random(19)
    spots = [(40, 120, 22), (560, 40, 30), (700, 520, 26), (40, 470, 20)]
    return svg(768, 960, "".join(_maple_leaves(rng, spots)))


def keys_ribbon():
    """Keys on a ribbon, dangling from the top edge of the page."""
    W, H = 200, 520
    b = []
    b.append(wash("#e07a8a", [path("M96,0 Q84,90 104,180 Q120,260 98,330 L108,332 Q130,260 114,180 Q94,90 106,0 Z")],
                  d=0.75, edge=1.0, wob=0.2))
    ring = stroke("M102,370 m-34,0 a34,34 0 1,0 68,0 a34,34 0 1,0 -68,0", 7)
    b.append(wash("#8a93a3", [ring, stroke("M103,330 L103,338", 5)], d=0.75, wob=0.12))

    def key(x, y, ang, col, big):
        r = 16 if big else 12
        L = 92 if big else 70
        bow = f"M{x - r},{y} a{r},{r} 0 1,0 {2 * r},0 a{r},{r} 0 1,0 {-2 * r},0 Z M{x - 6},{y} a6,6 0 1,1 12,0 a6,6 0 1,1 -12,0 Z"
        shaft = f"M{x - 4},{y + r - 2} L{x + 4},{y + r - 2} L{x + 4},{y + L} L{x - 4},{y + L} Z"
        bits = f"M{x + 4},{y + L - 22} l14,0 l0,8 l-6,0 l0,6 l6,0 l0,8 l-14,0 Z"
        g = f'<g transform="rotate({ang} {x} {y - r})"><path d="{bow} {shaft} {bits}" fill-rule="evenodd"/></g>'
        return wash(col, [g], d=0.8, edge=0.8, wob=0.15)
    b.append(key(84, 418, 18, "#d9a94a", True))
    b.append(key(124, 416, -14, "#b7bec9", False))
    b.append(wash("#7ab4e8", [path("M100,404 l-10,6 l0,30 q10,10 20,0 l0,-30 Z")], d=0.75, wob=0.15))
    b.append(wash("#ef8fa0", [path("M150,396 c-10,-14 -30,-2 -18,14 l18,16 l18,-16 c12,-16 -8,-28 -18,-14 Z")],
                  d=0.8, wob=0.15))
    return svg(W, H, "".join(b))


def dollhouse():
    """A cutaway brick walk-up: rooftop lunch under string lights, a pasta kitchen, a half-packed room,
    and the front hall with keys by the door and a pumpkin on the stoop."""
    W, H = 760, 440
    X0, X1 = 104, 674           # building outer walls
    T = 110                    # top of the roof slab
    F3, F2, F1 = (124, 222), (232, 330), (340, 440)
    b = []
    # --- a tree beside the house, and the sky glow behind the roof
    b.append(wash("#f4dcc0", [blob(70, 0, 700, 140, seed=4, n=16, jit=0.1)], d=0.25, soft=0.8))
    b.append(wash("#8a6a50", [path("M40,440 L44,330 Q30,300 14,286 L20,282 Q38,296 48,312 Q54,280 74,262 L80,268 "
                                   "Q62,290 58,330 L62,440 Z")], d=0.7, wob=0.2))
    crown = [ellipse(36, 236, 52, 46), ellipse(60, 196, 40, 38), ellipse(20, 190, 34, 32), ellipse(70, 256, 30, 28)]
    b.append(wash("#eba04a", crown, d=0.55, edge=1.2, wob=0.35, gran=0.25))
    rng = random.Random(5)
    dots = [ellipse(rng.uniform(0, 96), rng.uniform(160, 290), 6, 4.5, rot=rng.uniform(0, 180)) for _ in range(26)]
    b.append(wash("#c4442e", dots[:13], d=0.6, wob=0.2))
    b.append(wash("#e9b43c", dots[13:], d=0.6, wob=0.2))
    # --- brick shell and floor slabs
    shell = path(f"M{X0},{T} L{X1},{T} L{X1},{H} L{X0},{H} Z "
                 f"M{X0 + 14},{F3[0]} L{X1 - 14},{F3[0]} L{X1 - 14},{F3[1]} L{X0 + 14},{F3[1]} Z "
                 f"M{X0 + 14},{F2[0]} L{X1 - 14},{F2[0]} L{X1 - 14},{F2[1]} L{X0 + 14},{F2[1]} Z "
                 f"M{X0 + 14},{F1[0]} L{X1 - 14},{F1[0]} L{X1 - 14},{H} L{X0 + 14},{H} Z", 'fill-rule="evenodd"')
    b.append(wash("#c97a5c", [shell], d=0.72, edge=0.9, wob=0.15, gran=0.25))
    bricks = []
    for y in range(T + 6, H, 9):
        for x in (X0 + 4, X1 - 10):
            bricks.append(f"M{x + (3 if (y // 9) % 2 else 0)},{y} l5,0")
    b.append(ink("#8a4a36", [path(" ".join(bricks))], d=0.45, w=1.6, wob=0.2))
    b.append(wash("#7a5a4c", [path(f"M{X0 - 8},{T - 8} L{X1 + 8},{T - 8} L{X1 + 8},{T + 2} L{X0 - 8},{T + 2} Z")],
                  d=0.8, wob=0.1))
    # --- room walls (light), floors (wood)
    xa, xb = X0 + 14, X1 - 14
    b.append(wash("#f5dc9c", [path(f"M{xa},{F3[0]} L{xb},{F3[0]} L{xb},{F3[1]} L{xa},{F3[1]} Z")], d=0.3, wob=0.1))
    b.append(wash("#bcdbe2", [path(f"M{xa},{F2[0]} L{xb},{F2[0]} L{xb},{F2[1]} L{xa},{F2[1]} Z")], d=0.3, wob=0.1))
    b.append(wash("#f2c8b4", [path(f"M{xa},{F1[0]} L{xb},{F1[0]} L{xb},{H} L{xa},{H} Z")], d=0.28, wob=0.1))
    floors = [path(f"M{xa},{f[1] - 8} L{xb},{f[1] - 8} L{xb},{f[1]} L{xa},{f[1]} Z") for f in (F3, F2)]
    b.append(wash("#b98a5a", floors, d=0.55, wob=0.1))
    # --- ROOF: string lights, bistro table, plants, water tower
    for px in (120, 420):
        b.append(ink(BROWN, [path(f"M{px},{T - 8} L{px},{T - 84}")], d=0.8, w=3, wob=0.05))
    cord = []
    bulbs = []
    for i in range(41):
        t = i / 40
        x = 120 + 300 * t
        y = T - 82 + 26 * math.sin(math.pi * t * 2) ** 2 * (1 if t < 0.5 else 0.8)
        cord.append((x, y))
        if i % 3 == 1:
            bulbs.append((x, y + 7))
    b.append(ink(BROWN, [path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in cord))], d=0.7, w=1.6, wob=0.1))
    b.append(wash("#f6d36a", [ellipse(x, y + 2, 14, 12) for x, y in bulbs], d=0.35, soft=0.7))
    cols = ["#f2c14a", "#e8708a", "#6cc0b0", "#f09a5a", "#7ab4e8"]
    for i, (x, y) in enumerate(bulbs):
        b.append(wash(cols[i % len(cols)], [ellipse(x, y, 3.6, 5)], d=0.85, wob=0.05, extra='dry="0"'))
    # table and chairs
    b.append(wash("#6cc0b0", [path(f"M226,{T - 44} L314,{T - 44} L310,{T - 37} L230,{T - 37} Z")], d=0.75, wob=0.08))
    b.append(ink("#3f7a70", [path(f"M270,{T - 37} L270,{T - 10} M256,{T - 9} Q270,{T - 14} 284,{T - 9}")], d=0.8, w=2.8, wob=0.05))
    chairs = (f"M196,{T - 30} L222,{T - 30} M200,{T - 30} L196,{T - 9} M218,{T - 30} L222,{T - 9} "
              f"M200,{T - 30} Q190,{T - 50} 196,{T - 64} Q204,{T - 70} 206,{T - 58} L202,{T - 30} "
              f"M318,{T - 30} L344,{T - 30} M340,{T - 30} L344,{T - 9} M322,{T - 30} L318,{T - 9} "
              f"M340,{T - 30} Q350,{T - 50} 344,{T - 64} Q336,{T - 70} 334,{T - 58} L338,{T - 30}")
    b.append(ink("#d9622b", [path(chairs)], d=0.8, w=2.6, wob=0.08))
    b.append(wash("#e3b06a", [path(f"M236,{T - 50} Q238,{T - 62} 254,{T - 62} Q270,{T - 62} 272,{T - 50} Z")], d=0.75, wob=0.1))
    b.append(wash("#7fb06a", [path(f"M236,{T - 51} L272,{T - 51} L270,{T - 45} L238,{T - 45} Z")], d=0.75, wob=0.1))
    b.append(wash("#f2c14a", [path(f"M290,{T - 45} l3,-13 l8,0 l3,13 Z")], d=0.6, wob=0.1))
    b.append(wash("#e8708a", [path(f"M296,{T - 64} l2,6 l6,0 l2,-6 Z")], d=0.7, wob=0.1))
    # potted plants on the parapet
    for px, c in ((150, "#7fb06a"), (380, "#6a9a5a")):
        b.append(wash("#c8784e", [path(f"M{px - 12},{T - 24} L{px + 12},{T - 24} L{px + 9},{T - 8} L{px - 9},{T - 8} Z")], d=0.75))
        b.append(wash(c, [ellipse(px, T - 38, 16, 15), ellipse(px - 10, T - 30, 9, 8), ellipse(px + 11, T - 31, 9, 8)], d=0.6, edge=1.1, wob=0.3))
    # water tower
    wx = 560
    b.append(ink(BROWN, [path(f"M{wx - 30},{T - 8} L{wx - 24},{T - 52} M{wx + 30},{T - 8} L{wx + 24},{T - 52} "
                              f"M{wx},{T - 8} L{wx},{T - 52} M{wx - 28},{T - 24} L{wx + 28},{T - 40} "
                              f"M{wx + 28},{T - 24} L{wx - 28},{T - 40}")], d=0.75, w=2.4, wob=0.1))
    b.append(wash("#a07850", [path(f"M{wx - 34},{T - 52} L{wx + 34},{T - 52} L{wx + 32},{T - 104} L{wx - 32},{T - 104} Z")],
                  d=0.7, edge=1.0, wob=0.15, gran=0.3))
    b.append(ink("#5e4030", [path(" ".join(f"M{wx - 33},{T - 62 - 14 * k} L{wx + 33},{T - 62 - 14 * k}" for k in range(3)))],
                 d=0.6, w=2, wob=0.1))
    b.append(wash("#7a5a4c", [path(f"M{wx - 38},{T - 102} L{wx},{T - 134} L{wx + 38},{T - 102} Z")], d=0.8, wob=0.1))
    b.append(ink(BROWN, [path(f"M{wx},{T - 134} L{wx},{T - 146}")], d=0.8, w=2, wob=0.05))
    b.append(ink("#6a7a86", [bird(470, 24, 9), bird(500, 12, 6)], d=0.5, w=2, wob=0.2))
    # --- 3RD FLOOR: the pasta kitchen
    y0, y1 = F3
    fl = y1 - 8
    win = (530, y0 + 18, 600, y0 + 66)
    b.append(wash("#cfe6f0", [rrect(*win, 4)], d=0.35, wob=0.05))
    b.append(ink("#8a6a58", [path(f"M{win[0]},{win[1]} L{win[2]},{win[1]} L{win[2]},{win[3]} L{win[0]},{win[3]} Z "
                                  f"M{(win[0] + win[2]) / 2},{win[1]} L{(win[0] + win[2]) / 2},{win[3]} "
                                  f"M{win[0]},{(win[1] + win[3]) / 2} L{win[2]},{(win[1] + win[3]) / 2}")], d=0.7, w=2.2, wob=0.05))
    b.append(wash("#f6d36a", [circle(584, y0 + 30, 7)], d=0.5, wob=0.05))
    # counter with stove
    b.append(wash("#7fb0a8", [path(f"M120,{y0 + 50} L300,{y0 + 50} L300,{fl} L120,{fl} Z")], d=0.6, wob=0.1))
    b.append(wash("#d8c8b0", [path(f"M116,{y0 + 44} L304,{y0 + 44} L304,{y0 + 52} L116,{y0 + 52} Z")], d=0.6, wob=0.05))
    b.append(ink("#4f7a74", [path(f"M180,{y0 + 54} L180,{fl - 2} M240,{y0 + 54} L240,{fl - 2} "
                                  f"M168,{y0 + 70} l6,0 M228,{y0 + 70} l6,0 M288,{y0 + 70} l6,0")], d=0.6, w=1.8, wob=0.05))
    b.append(wash("#5a6a78", [path(f"M136,{y0 + 22} L172,{y0 + 22} L170,{y0 + 44} L138,{y0 + 44} Z")], d=0.7, wob=0.1))
    b.append(ink("#b8b0a8", [path(f"M146,{y0 + 18} q-6,-8 0,-14 t0,-12 M160,{y0 + 18} q-6,-8 0,-14 t0,-12")], d=0.45, w=2, wob=0.3))
    b.append(wash("#f2c14a", [ellipse(210, y0 + 40, 14, 5)], d=0.6, wob=0.1))      # a nest of fettuccine
    b.append(wash("#c9955a", [path(f"M236,{y0 + 40} L292,{y0 + 34} L293,{y0 + 39} L237,{y0 + 45} Z")], d=0.75, wob=0.1))
    # the drying rack, hung with noodles
    rx0, rx1, ry = 340, 470, y0 + 26
    b.append(ink("#8a6a58", [path(f"M{rx0},{ry} L{rx1},{ry} M{rx0 + 10},{ry} L{rx0},{fl - 40} M{rx1 - 10},{ry} L{rx1},{fl - 40} "
                                  f"M{rx0 + 4},{fl - 40} L{rx1 - 4},{fl - 40}")], d=0.75, w=2.6, wob=0.05))
    noodles = []
    for k in range(17):
        x = rx0 + 8 + k * 7.2
        dl = 28 + 10 * math.sin(k * 1.7)
        noodles.append(f"M{x - 2},{ry + 1} q-3,{dl * 0.6:.0f} 1,{dl:.0f} M{x + 2},{ry + 1} q3,{dl * 0.6:.0f} -1,{dl:.0f}")
    b.append(ink("#e0b040", [path(" ".join(noodles))], d=0.85, w=2.2, wob=0.2))
    b.append(wash("#c8b088", [path(f"M{rx0 - 6},{fl - 40} L{rx1 + 6},{fl - 40} L{rx1 + 2},{fl} L{rx0 - 2},{fl} Z")], d=0.5, wob=0.1))
    b.append(wash("#ece4d4", [path(f"M380,{fl - 40} Q400,{fl - 54} 420,{fl - 40} Z")], d=0.45, wob=0.2))  # flour hill
    b.append(wash("#f2c14a", [circle(400, fl - 44, 4)], d=0.8, wob=0.05))
    # fridge with a magnet
    b.append(wash("#e6e2da", [rrect(490, y0 + 20, 520, fl, 5)], d=0.4, wob=0.05))
    b.append(ink("#9a948c", [path(f"M490,{y0 + 46} L520,{y0 + 46} M494,{y0 + 30} l0,10 M494,{y0 + 52} l0,12")], d=0.6, w=1.8))
    b.append(wash("#e8708a", [circle(510, y0 + 60, 4)], d=0.8))
    b.append(wash("#7fb06a", [blob(610, y0 + 40, 632, fl - 18, seed=31)], d=0.6, wob=0.3))
    b.append(wash("#c8784e", [path(f"M612,{fl - 20} L632,{fl - 20} L630,{fl} L614,{fl} Z")], d=0.75))
    # --- 2ND FLOOR: half-packed
    y0, y1 = F2
    fl = y1 - 8
    box = "#d4a66a"
    bx = [(120, fl - 40, 186, fl), (128, fl - 66, 180, fl - 40), (196, fl - 34, 250, fl), (270, fl - 46, 340, fl),
          (520, fl - 38, 580, fl), (528, fl - 70, 574, fl - 38)]
    b.append(wash(box, [rrect(*r, 2) for r in bx], d=0.7, edge=0.9, wob=0.1, gran=0.2))
    b.append(wash("#efe2c4", [path(f"M{(r[0] + r[2]) / 2 - 6},{r[1]} L{(r[0] + r[2]) / 2 + 6},{r[1]} "
                                   f"L{(r[0] + r[2]) / 2 + 6},{r[1] + 14} L{(r[0] + r[2]) / 2 - 6},{r[1] + 14} Z") for r in bx],
                  d=0.55, wob=0.05))
    b.append(ink("#9a6a3a", [path(f"M270,{fl - 46} L252,{fl - 60} M340,{fl - 46} L358,{fl - 58}")], d=0.7, w=3, wob=0.05))
    # things poking out of the open box: a lamp shade, a rolled poster, a plant
    b.append(wash("#e8708a", [path(f"M286,{fl - 46} L280,{fl - 70} L300,{fl - 70} L306,{fl - 46} Z")], d=0.55, wob=0.1))
    b.append(wash("#7ab4e8", [path(f"M318,{fl - 46} L326,{fl - 86} L332,{fl - 85} L324,{fl - 46} Z")], d=0.6, wob=0.1))
    b.append(wash("#7fb06a", [ellipse(153, fl - 82, 14, 11)], d=0.65, wob=0.35))
    b.append(wash("#c8784e", [path(f"M144,{fl - 76} L162,{fl - 76} L160,{fl - 66} L146,{fl - 66} Z")], d=0.75))
    # rolled rug, frames leaning on the wall, tape
    b.append(wash("#c4572a", [path(f"M372,{fl - 18} L470,{fl - 18} L470,{fl} L372,{fl} Z")], d=0.6, wob=0.1))
    b.append(wash("#e8923a", [ellipse(470, fl - 9, 7, 9)], d=0.7))
    b.append(wash("#c9955a", [path(f"M600,{fl} L614,{fl - 56} L640,{fl - 52} L630,{fl} Z")], d=0.6, wob=0.1))
    b.append(wash("#bfe0d4", [path(f"M607,{fl - 6} L617,{fl - 48} L633,{fl - 46} L624,{fl - 6} Z")], d=0.35, wob=0.1))
    b.append(ink(BROWN, [path(f"M208,{fl - 36} m-8,0 a8,6 0 1,0 16,0 a8,6 0 1,0 -16,0")], d=0.7, w=3))
    # a frame-shaped clean patch where a picture used to hang
    b.append(ink("#9ab8c0", [path(f"M392,{y0 + 18} L440,{y0 + 18} L440,{y0 + 52} L392,{y0 + 52} Z")], d=0.5, w=2, wob=0.15))
    b.append(ink(BROWN, [circle(416, y0 + 12, 2)], d=0.8, w=2))
    # the cat, supervising from the top box
    cx, cy = 551, fl - 70
    b.append(wash("#4a4248", [path(f"M{cx - 13},{cy} Q{cx - 15},{cy - 16} {cx - 8},{cy - 20} L{cx - 9},{cy - 30} L{cx - 3},{cy - 23} "
                                   f"Q{cx},{cy - 25} {cx + 3},{cy - 23} L{cx + 9},{cy - 30} L{cx + 8},{cy - 20} "
                                   f"Q{cx + 15},{cy - 16} {cx + 13},{cy} Z")], d=0.8, wob=0.1))
    b.append(ink("#4a4248", [path(f"M{cx + 12},{cy - 2} q16,2 12,-18")], d=0.8, w=3, wob=0.15))
    b.append(wash("#f2c14a", [circle(cx - 4, cy - 16, 1.8), circle(cx + 4, cy - 16, 1.8)], d=0.9, extra='dry="0"'))
    # --- GROUND FLOOR: the front hall
    y0 = F1[0]
    fl = H - 4
    b.append(wash("#5a7a9a", [rrect(118, y0 + 22, 168, fl, 3)], d=0.7, edge=0.9, wob=0.08))
    b.append(wash("#cfe6f0", [rrect(128, y0 + 30, 158, y0 + 50, 3)], d=0.4))
    b.append(wash("#f2c14a", [circle(160, y0 + 66, 3)], d=0.9))
    b.append(wash("#c4572a", [rrect(112, fl - 4, 174, fl + 2, 2)], d=0.6))
    # key hooks by the door, with keys
    b.append(wash("#b98a5a", [rrect(186, y0 + 34, 230, y0 + 42, 2)], d=0.7))
    b.append(ink(BROWN, [path(f"M196,{y0 + 42} l0,6 M208,{y0 + 42} l0,6 M220,{y0 + 42} l0,6")], d=0.8, w=1.8))
    for kx, kc in ((196, "#d9a94a"), (208, "#b7bec9"), (220, "#d9a94a")):
        b.append(ink("#8a93a3", [path(f"M{kx},{y0 + 54} m-4,0 a4,4 0 1,0 8,0 a4,4 0 1,0 -8,0")], d=0.75, w=1.6))
        b.append(wash(kc, [path(f"M{kx - 1.6},{y0 + 58} L{kx + 1.6},{y0 + 58} L{kx + 1.6},{y0 + 74} L{kx - 1.6},{y0 + 74} Z "
                                f"M{kx + 1.6},{y0 + 68} l4,0 l0,3 l-4,0 Z")], d=0.85))
    b.append(wash("#e8708a", [path(f"M206,{y0 + 54} c-2,-4 -8,-1 -5,3 l5,5 l5,-5 c3,-4 -3,-7 -5,-3 Z")], d=0.8))
    # coat on a peg, umbrella, mail on the floor
    b.append(wash("#d4a66a", [rrect(296, fl - 30, 340, fl - 4, 2), rrect(300, fl - 54, 336, fl - 30, 2)], d=0.7, edge=0.9, wob=0.1))
    b.append(ink("#4a5560", [path(f"M290,{fl - 70} L294,{fl - 2} L344,{fl - 2} M286,{fl - 70} l8,0")], d=0.8, w=2.6, wob=0.05))
    b.append(ink("#4a5560", [path(f"M300,{fl - 2} m-5,0 a5,5 0 1,0 10,0 a5,5 0 1,0 -10,0")], d=0.8, w=2.4))
    b.append(wash("#9a6ab8", [path(f"M250,{y0 + 30} Q238,{y0 + 40} 242,{y0 + 76} L258,{y0 + 76} Q262,{y0 + 40} 250,{y0 + 30} Z")],
                  d=0.6, wob=0.15))
    b.append(wash("#c4572a", [path(f"M200,{fl - 1} Q240,{fl - 5} 280,{fl - 1} L280,{fl + 3} L200,{fl + 3} Z")], d=0.5))
    b.append(wash("#f2f0ea", [path(f"M262,{fl} l14,-4 l10,4 Z"), path(f"M280,{fl} l12,-5 l12,5 Z")], d=0.4))
    # the stairs
    steps = []
    sx, sy = 400, fl
    for k in range(9):
        steps.append(f"M{sx + k * 26},{sy - k * 10} L{sx + k * 26},{sy - (k + 1) * 10} L{sx + (k + 1) * 26},{sy - (k + 1) * 10}")
    b.append(wash("#b98a5a", [path(f"M{sx},{fl} L{sx},{fl - 10} " + " ".join(f"L{sx + k * 26},{sy - (k + 1) * 10} L{sx + (k + 1) * 26},{sy - (k + 1) * 10}" for k in range(1, 9)) + f" L{sx + 234},{fl} Z")],
                  d=0.55, wob=0.1, gran=0.2))
    b.append(ink("#8a6a58", [path(" ".join(steps))], d=0.7, w=2, wob=0.05))
    b.append(ink(BROWN, [path(f"M{sx + 6},{fl - 40} L{sx + 228},{fl - 128} " +
                              " ".join(f"M{sx + 6 + k * 27},{fl - 40 - k * 10.6} L{sx + 6 + k * 27},{fl - 10 - k * 10}" for k in range(9)))],
                 d=0.6, w=2, wob=0.05))
    b.append(wash("#f6d36a", [ellipse(330, y0 + 10, 26, 16)], d=0.3, soft=0.7))
    b.append(ink(BROWN, [path(f"M330,{y0} L330,{y0 + 8}")], d=0.7, w=1.6))
    b.append(wash("#f2c14a", [path(f"M322,{y0 + 8} L338,{y0 + 8} L334,{y0 + 16} L326,{y0 + 16} Z")], d=0.7))
    # stoop and pumpkins outside
    b.append(wash("#b0a8a0", [path(f"M{X0 - 28},{H - 12} L{X0},{H - 12} L{X0},{H} L{X0 - 40},{H} Z")], d=0.5))
    for px, py, r, c in ((72, H - 22, 16, "#e8823a"), (52, H - 14, 10, "#f0b25a")):
        b.append(wash(c, [ellipse(px - r * 0.45, py, r * 0.7, r * 0.85), ellipse(px + r * 0.45, py, r * 0.7, r * 0.85),
                          ellipse(px, py, r * 0.8, r * 0.9)], d=0.75, wob=0.2))
        b.append(wash("#6b8a4a", [path(f"M{px - 2},{py - r * 0.8} l1,-7 l4,1 l-1,6 Z")], d=0.8))
    b.append(ink("#b85a24", [path("M72,426 Q66,418 72,404 M72,426 Q78,418 72,404")], d=0.4, w=1.6))
    # a leaf on the roof and one on the stoop
    b.append(wash("#d9622b", [maple(470, T - 14, 12, rot=30)], d=0.7))
    b.append(wash("#e9b43c", [maple(694, H - 10, 14, rot=-40)], d=0.7))
    body = "".join(b)
    body = re.sub(r'<g (?![^>]*dry=)([^>]*\bwc=)', r'<g dry="0" \1', body)
    return svg(W + 20, H + 50, body).replace(f'viewBox="0 0 {W + 20} {H + 50}"', f'viewBox="0 -50 {W + 20} {H + 50}"')


def run_trail():
    """The final long run: dotted from the bottom-left of the left page, along the bottom, to the sammich."""
    return trail([(40, 930), (110, 900), (180, 920), (220, 890), (190, 862), (160, 880), (200, 910), (290, 925),
                  (370, 900), (440, 912), (500, 896)])



# ====================================================================== the countdown map (taper month)
_nspec = importlib.util.spec_from_file_location("art_month_november", os.path.join(os.path.dirname(os.path.abspath(__file__)), "month_november.py"))
_nov = importlib.util.module_from_spec(_nspec)
_nspec.loader.exec_module(_nov)
quad_points, dots = _nov.quad_points, _nov.dots
DOT = "#c0603a"
NOODLE, NOODLE_D = "#efc35c", "#c98f2e"

# spread coordinates: left page 0-768, right page 768-1536
TRAIL = [(250, 236), (214, 282), (130, 318), (56, 360), (36, 450), (64, 530), (44, 610), (52, 720), (100, 800),
         (180, 860), (290, 900), (420, 906), (560, 906), (700, 902), (800, 912), (940, 940), (1080, 944), (1220, 940),
         (1330, 930), (1410, 880), (1430, 780), (1408, 680), (1384, 600), (1336, 520), (1334, 420), (1350, 300),
         (1344, 220), (1360, 120), (1400, 64), (1450, 60), (1480, 110), (1486, 220), (1478, 330), (1484, 440),
         (1480, 540), (1500, 610), (1540, 650)]
FLAGS = [(250, 236, DOT), (424, 906, "#e0b83c"), (1400, 64, "#6fa8c8"), (1484, 290, DOT), (1482, 494, "#e0b83c")]
NOODLE_PATH = [(150, 300), (236, 360), (226, 430), (130, 470), (92, 530), (140, 590), (228, 640), (250, 712),
               (214, 770), (300, 806), (420, 796), (540, 808), (660, 798), (770, 806), (880, 792), (960, 750),
               (1030, 704), (1110, 720), (1150, 772), (1196, 790)]


def ribbon(pts, w0=7.2, amp=2.4, per=96.0):
    """A wavy flat noodle: a polygon whose width breathes along the path (so it looks like it twists)."""
    q = quad_points(pts, 1.0)
    q = q[::3]
    left, right, mids = [], [], []
    for i in range(1, len(q) - 1):
        (x0, y0), (x1, y1) = q[i - 1], q[i + 1]
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = w0 + amp * math.sin(i * 3 / per * 2 * math.pi)
        x, y = q[i]
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
        mids.append((x, y, w))
    poly = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in left + right[::-1]) + " Z"
    edge = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in left)
    # twist marks where the width pinches
    twists = []
    for i in range(2, len(mids) - 2):
        if mids[i][2] < mids[i - 1][2] and mids[i][2] <= mids[i + 1][2]:
            twists.append(f"M{left[i][0]:.1f},{left[i][1]:.1f} L{right[i][0]:.1f},{right[i][1]:.1f}")
    return path(poly), path(edge), path(" ".join(twists))


def oct_map():
    rng = random.Random(10)
    b = []
    # ---- leaves as light texture, small and few
    spots = [(70, 120, 34), (700, 70, 26), (40, 930, 26), (1300, 40, 22),
             (1500, 930, 28), (620, 160, 18)]
    b += _maple_leaves(rng, spots)
    # ---- the noodle ribbon
    poly_, edge, tw = ribbon(NOODLE_PATH)
    b.append(wash(NOODLE, [poly_], d=0.78, edge=0.9, wob=0.25, gran=0.15, extra='dry="0"'))
    b.append(ink(NOODLE_D, [edge], d=0.45, w=1.6, wob=0.3))
    b.append(ink(NOODLE_D, [tw], d=0.4, w=1.4, wob=0.2))
    # ---- the countdown trail (November's red-orange dots)
    pts = dots(quad_points(TRAIL), 15.5)
    b.append(wash(DOT, [circle(x, y, 3.6) for x, y in pts if x < 1532], d=0.8, wob=0.1, gran=0.05, extra='dry="0"'))
    for x, y, c in FLAGS:
        b.append(wash(c, [path(f"M{x + 1},{y - 34} L{x + 22},{y - 28} L{x + 1},{y - 21} Z")], d=0.8, wob=0.15))
        b.append(ink("#6b5446", [path(f"M{x},{y - 36} L{x},{y - 4}")], d=0.7, w=2, wob=0.05))

    # ---- Oct 5: lunch on the roof, the moldy tortilla (on a little plate, one shy green spot)
    tx, ty = 128, 232
    b.append(wash("#dfe6ec", [ellipse(tx, ty + 8, 82, 29)], d=0.5, edge=1.0, wob=0.2))
    b.append(wash("#efd9a6", [ellipse(tx, ty, 70, 25)], d=0.85, edge=0.8, wob=0.35, gran=0.25, extra='dry="0"'))
    toast = []
    while len(toast) < 14:
        x_, y_ = tx + rng.uniform(-54, 40), ty + rng.uniform(-15, 15)
        if ((x_ - tx) / 60) ** 2 + ((y_ - ty) / 21) ** 2 < 1 and not (x_ > tx + 8 and y_ < ty + 8):
            toast.append(ellipse(round(x_, 1), round(y_, 1), round(rng.uniform(2.4, 4.2), 1), round(rng.uniform(1.6, 2.8), 1)))
    b.append(wash("#c79656", toast, d=0.5, wob=0.15, extra='dry="0"'))
    b.append(wash("#a9cf7a", [blob(tx + 18, ty - 12, tx + 42, ty + 3, seed=3)], d=0.7, edge=1.2, wob=0.35, gran=0.4, extra='dry="0"'))
    b.append(ink("#6f9444", [path(f"M{tx + 26},{ty - 5} l0,1.4 M{tx + 34},{ty - 5} l0,1.4 M{tx + 28},{ty - 1} q2,2 4,0")],
                 d=0.85, w=1.6, wob=0.02))

    # ---- Oct 13: cooking club, a red pot with steam and a wooden spoon
    px, py = 150, 660
    b.append(wash("#c9473a", [path(f"M{px - 46},{py - 16} L{px + 46},{py - 16} L{px + 40},{py + 30} Q{px},{py + 40} {px - 40},{py + 30} Z")],
                  d=0.85, edge=1.0, wob=0.2, gran=0.15))
    b.append(wash("#8e2c26", [ellipse(px, py - 16, 46, 9)], d=0.8, wob=0.15))
    b.append(wash("#c9473a", [path(f"M{px - 58},{py - 10} q-6,0 -6,6 q0,6 8,6 L{px - 44},{py - 2}"),
                              path(f"M{px + 58},{py - 10} q6,0 6,6 q0,6 -8,6 L{px + 44},{py - 2}")], d=0.8, wob=0.1))
    b.append(wash("#b88a5a", [path(f"M{px + 10},{py - 18} L{px + 46},{py - 74} L{px + 52},{py - 70} L{px + 16},{py - 14} Z"),
                              ellipse(px + 52, py - 80, 9, 13, rot=33)], d=0.8, wob=0.15))
    b.append(ink("#d9cfc4", [path(f"M{px - 20},{py - 30} q-8,-12 0,-24 q8,-12 0,-24 M{px - 2},{py - 32} q-8,-12 0,-24")],
                 d=0.55, w=2.6, wob=0.3))
    b.append(wash("#f3e6c9", [ellipse(px - 22, py + 8, 12, 4)], d=0.5, soft=0.4))

    # ---- Oct 22: Good Time Country Buffet, a lattice pie on a little cake stand
    bx, by = 1352, 168
    b.append(wash("#b5c3cf", [path(f"M{bx - 58},{by + 14} L{bx + 58},{by + 14} L{bx + 50},{by + 24} L{bx - 50},{by + 24} Z"),
                              path(f"M{bx - 7},{by + 24} L{bx + 7},{by + 24} L{bx + 12},{by + 48} L{bx - 12},{by + 48} Z"),
                              ellipse(bx, by + 50, 26, 6)], d=0.65, wob=0.15))
    b.append(wash("#c98f4a", [path(f"M{bx - 54},{by - 2} L{bx + 54},{by - 2} L{bx + 48},{by + 14} L{bx - 48},{by + 14} Z")], d=0.85, wob=0.2, gran=0.2))
    b.append(ink("#a8723a", [path(" ".join(f"M{bx - 48 + 8 * k},{by - 1} l2,14" for k in range(13)))], d=0.5, w=1.4, wob=0.15))
    b.append(wash("#e3b46a", [ellipse(bx, by - 4, 55, 15)], d=0.85, edge=0.9, wob=0.25, gran=0.2))
    b.append(wash("#a83f2f", [ellipse(bx, by - 5, 44, 10)], d=0.8, wob=0.2))
    lat = " ".join([f"M{bx - 32 + 13 * k},{by - 14} L{bx - 38 + 13 * k},{by + 4}" for k in range(6)] +
                   [f"M{bx - 42},{by - 10} L{bx + 42},{by - 10} M{bx - 44},{by - 4} L{bx + 44},{by - 4} M{bx - 40},{by + 2} L{bx + 40},{by + 2}"])
    b.append(ink("#f0cc86", [path(lat)], d=0.85, w=3.4, wob=0.15))
    b.append(ink("#d8d2c8", [path(f"M{bx - 14},{by - 24} q-6,-10 0,-20 M{bx + 10},{by - 24} q-6,-10 0,-20")], d=0.5, w=2.2, wob=0.3))

    # ---- Oct 27: nervous about getting sick, a tiny tissue box
    kx, ky = 1412, 356
    b.append(wash("#eea6b6", [path(f"M{kx - 22},{ky - 10} L{kx + 22},{ky - 10} L{kx + 22},{ky + 16} L{kx - 22},{ky + 16} Z")], d=0.9, edge=1.1, wob=0.1))
    b.append(ink("#c46f84", [path(f"M{kx - 22},{ky - 10} L{kx + 22},{ky - 10} L{kx + 22},{ky + 16} L{kx - 22},{ky + 16} Z")], d=0.6, w=1.6, wob=0.1))
    b.append(wash("#d0607e", [circle(kx - 12, ky + 4, 3), circle(kx + 2, ky + 9, 3), circle(kx + 14, ky + 1, 3)], d=0.6, wob=0.05))
    b.append(wash("#eef2f6", [path(f"M{kx - 8},{ky - 10} Q{kx - 10},{ky - 30} {kx + 2},{ky - 34} Q{kx + 4},{ky - 22} {kx + 10},{ky - 10} Z")],
                  d=0.6, edge=1.6, wob=0.3))
    b.append(ink("#9aa6b4", [path(f"M{kx - 8},{ky - 10} Q{kx - 10},{ky - 30} {kx + 2},{ky - 34} Q{kx + 4},{ky - 22} {kx + 10},{ky - 10}")],
                 d=0.5, w=1.4, wob=0.2))

    # ---- Oct 27: pasta at the quarterly event: a flour well with an egg, a rolling pin, a nest the noodle curls into
    fx, fy = 1050, 836
    egg_w = blob(fx - 24, fy - 30, fx + 26, fy - 14, seed=5)
    b.append(f'<g reserve="eggw">{egg_w}</g>')
    mound = (f"M{fx - 100},{fy + 26} Q{fx - 84},{fy - 6} {fx - 50},{fy - 26} Q{fx - 30},{fy - 38} {fx},{fy - 38} "
             f"Q{fx + 30},{fy - 38} {fx + 50},{fy - 26} Q{fx + 86},{fy - 6} {fx + 102},{fy + 26} Q{fx},{fy + 36} {fx - 100},{fy + 26} Z")
    b.append(wash("#e9e0cd", [path(mound)], d=0.8, edge=1.4, wob=0.35, gran=0.35, extra='keepout="eggw"'))
    b.append(wash("#c9bba1", [path(f"M{fx + 36},{fy - 28} Q{fx + 84},{fy - 6} {fx + 102},{fy + 26} Q{fx + 70},{fy + 32} {fx + 44},{fy + 30} "
                                   f"Q{fx + 60},{fy} {fx + 36},{fy - 28} Z")], d=0.55, soft=0.5, wob=0.3))
    # the well: a shadowed crater rim around the egg
    b.append(wash("#cdbfa4", [ellipse(fx + 1, fy - 22, 42, 14)], d=0.75, wob=0.2, extra='keepout="eggw"'))
    b.append(ink("#b8a98d", [egg_w], d=0.5, w=1.4, wob=0.2).replace("<g ink=", '<g solid="1" ink=', 1))
    b.append(wash("#f2a52a", [circle(fx + 2, fy - 22, 8.5)], d=0.92, edge=1.1, wob=0.1))
    b.append(wash("#fff4c8", [circle(fx - 1, fy - 25, 2.4)], d=0.8, wob=0.05))
    b.append(wash("#d8d0c2", [ellipse(fx - 110 + rng.uniform(0, 220), fy + 40 + rng.uniform(-4, 6), 2.2, 1.4) for _ in range(16)],
                  d=0.55, wob=0.2))
    # a fork resting by the flour
    b.append(ink("#7f8894", [path(f"M{fx - 150},{fy + 20} L{fx - 104},{fy - 6} M{fx - 104},{fy - 6} l8,-10 M{fx - 104},{fy - 6} l11,-6 "
                                  f"M{fx - 104},{fy - 6} l12,-1 M{fx - 104},{fy - 6} l4,-12")], d=0.9, w=3.6, wob=0.1).replace("<g ink=", '<g solid="1" ink=', 1))
    # rolling pin, at an angle
    rx_, ry_ = 1250, 680
    b.append(wash("#d7a46a", [path(f"M{rx_ - 70},{ry_ + 22} L{rx_ + 56},{ry_ - 20} L{rx_ + 62},{ry_ - 6} L{rx_ - 64},{ry_ + 36} Z")],
                  d=0.85, edge=1.0, wob=0.15, gran=0.25))
    b.append(wash("#b47c44", [path(f"M{rx_ - 70},{ry_ + 22} l-22,7 l5,13 l23,-6 Z"), path(f"M{rx_ + 56},{ry_ - 20} l22,-7 l5,13 l-21,7 Z")],
                  d=0.85, wob=0.1))
    # the nest at the end of the noodle: a coil of ribbons
    nx_, ny_ = 1216, 800
    b.append(wash("#ebb44e", [ellipse(nx_, ny_, 40, 24)], d=0.85, edge=0.9, wob=0.25, gran=0.15, extra='dry="0"'))
    sp = []
    for k in range(0, 260):
        t = k / 259
        a = t * 4.4 * math.pi
        r1, r2 = 36 * (1 - 0.82 * t), 21 * (1 - 0.82 * t)
        sp.append(f"{nx_ + r1 * math.cos(a):.1f},{ny_ + r2 * math.sin(a):.1f}")
    b.append(ink("#b07a22", [path("M" + " L".join(sp))], d=0.8, w=2.4, wob=0.15).replace("<g ink=", '<g solid="1" ink=', 1))
    b.append(wash("#a9763a", [ellipse(nx_ + 4, ny_ + 3, 8, 4)], d=0.4, soft=0.5))
    # loose cut ribbons beside it
    for k, (lx, ly) in enumerate(((1286, 836), (1300, 852), (1290, 868))):
        pp, ee, _ = ribbon([(lx, ly), (lx + 18, ly - 8), (lx + 36, ly - 2), (lx + 54, ly - 10)], w0=4.2, amp=1.0)
        b.append(wash(NOODLE, [pp], d=0.8, wob=0.2))
        b.append(ink(NOODLE_D, [ee], d=0.45, w=1.2, wob=0.2))
    # a few loose cut ribbons
    return svg(W_SP, H_SP, "".join(b))


W_SP, H_SP = 1536, 960

PIECES = {
    "octm_leaves_l": (leaves_l, 1920, False),
    "octm_leaves_r": (leaves_r, 1920, False),
    "octm_keys": (keys_ribbon, 520, True),
    "octm_house": (dollhouse, 2200, True),
    "octm_trail": (run_trail, 1920, False),
    "oct_map": (oct_map, int(os.environ.get("WIDTH", 3840)), False),
}
HIRES = {"oct_sandwich": 1000}

if __name__ == "__main__":
    import shutil
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "png", "bare"), exist_ok=True)
    want = sys.argv[1:] or list(PIECES) + list(HIRES)
    for name in want:
        if name in HIRES:
            hires(name, HIRES[name])
            print("ok", name, flush=True)
            continue
        fn, w, bare = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        out = os.path.join(HERE, "png", f"sb_{name}.png")
        watercolor.render(p, out, w, seed=zlib.crc32(name.encode()) % 1000)
        if bare:
            shutil.copy(out, os.path.join(HERE, "png", "bare", f"sb_{name}.png"))
            crop(os.path.join(HERE, "png", "bare", f"sb_{name}.png"))
        print("ok", name, flush=True)
