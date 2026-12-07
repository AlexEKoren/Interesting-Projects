"""September spread (the birthday month): bunting across both pages, balloons up the margin, confetti,
a big cake, a tall clocktower, a little beach corner, and hi-res loose versions of the month's pieces.
Run from niki-book/:  python3 art/month_september.py [key ...]
"""
import math
import os
import random
import sys
import zlib

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, watercolor, svg, wash, ink, path, ellipse, circle, stroke, text, solid, INKC
from storybook import PEACH, MINT, SKY, BUTTER, ROSE
from fill_b import sag, rot, poly, blob, rrect, sparkle, bird  # noqa: E402
from concept_b import trail  # noqa: E402

PARTY = ["#e8708a", "#f2c14a", "#6cc0b0", "#8a8ad8", "#f09a5a", "#7ab4e8"]


def _balloon(x, y, r, col, tilt=0):
    a = math.radians(tilt)
    pts = []
    for i in range(48):
        t = 2 * math.pi * i / 48
        px, py = math.sin(t) * r, -math.cos(t) * r * 1.18
        if py > 0:
            px *= 1 - 0.28 * (py / (r * 1.18)) ** 1.6   # a little narrower toward the knot
        pts.append((x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a)))
    kx, ky = x - math.sin(a) * r * 1.2, y + math.cos(a) * r * 1.2
    knot = path(f"M{kx - 7},{ky + 9} L{kx + 7},{ky + 9} L{kx},{ky - 2} Z")
    return poly(pts), knot, (kx, ky + 9)


def balloons_l():
    """A bunch of balloons of very different sizes, strings gathered into a bow."""
    W, H = 300, 620
    b = []
    spec = [(120, 120, 74, PARTY[0], -8), (215, 92, 52, PARTY[1], 14), (70, 250, 50, PARTY[3], -16),
            (205, 225, 62, PARTY[2], 10), (150, 330, 34, PARTY[4], 4), (250, 330, 26, PARTY[5], 20)]
    hl = []
    shapes = []
    for x, y, r, c, t in spec:
        body, knot, end = _balloon(x, y, r, c, t)
        shapes.append((c, body, knot, end))
        hl.append(ellipse(x - r * 0.36, y - r * 0.5, r * 0.15, r * 0.3, rot=25 + t))
    b.append(f'<g reserve="hl">{"".join(hl)}</g>')
    bow = (150, 520)
    strings = [path(f"M{e[0]:.1f},{e[1]:.1f} Q{(e[0] + bow[0]) / 2 + 18},{(e[1] + bow[1]) / 2 + 10} {bow[0]},{bow[1]}")
               for _, _, _, e in shapes]
    b.append(ink("#9a8a80", strings + [path(f"M{bow[0]},{bow[1]} q-14,40 6,90")], d=0.55, w=2.2, wob=0.35))
    for c, body, knot, _ in shapes:
        b.append(wash(c, [body, knot], d=0.68, edge=1.25, wob=0.3, gran=0.12, extra='keepout="hl"'))
    bx, by = bow
    b.append(wash("#e8708a", [path(f"M{bx},{by} q-28,-22 -30,-2 q2,18 30,2 Z"), path(f"M{bx},{by} q28,-22 30,-2 q-2,18 -30,2 Z"),
                              path(f"M{bx - 3},{by} l-14,34 l8,-2 l9,-30 Z"), path(f"M{bx + 3},{by} l14,34 l-8,-2 l-9,-30 Z")],
                  d=0.75, wob=0.2))
    return svg(W, H, "".join(b))


def balloon_one():
    """One balloon on a long, loopy string (to tie to a line of text)."""
    W, H = 160, 520
    body, knot, end = _balloon(80, 90, 56, PARTY[2], 8)
    b = [f'<g reserve="hl">{ellipse(60, 60, 9, 18, rot=30)}</g>']
    b.append(ink("#9a8a80", [path(f"M{end[0]:.1f},{end[1]:.1f} C120,260 20,300 80,380 S60,470 72,512")], d=0.55, w=2.2, wob=0.3))
    b.append(wash(PARTY[2], [body, knot], d=0.7, edge=1.25, wob=0.3, gran=0.12, extra='keepout="hl"'))
    return svg(W, H, "".join(b))


def bunting():
    """Two swags of flags across the top of the spread: HAPPY on the left page, BIRTHDAY on the right."""
    W, H = 1536, 200
    b = []
    swags = [((18, 10), (742, 14), 26, "  HAPPY  "), ((794, 14), (1520, 8), 30, "BIRTHDAY")]
    letters, flags, cords, ties = [], [], [], []
    for (x0, y0), (x1, y1), dip, word in swags:
        cords.append(path(f"M{x0},{y0} Q{(x0 + x1) / 2},{(y0 + y1) / 2 + dip * 2} {x1},{y1}"))
        n = len(word) + (3 if word.strip() == "HAPPY" else 1)
        word = word.center(n)
        for i, ch in enumerate(word):
            x, y, a = sag(x0, y0, x1, y1, dip, (i + 0.5) / n)
            c = PARTY[(i + len(word)) % len(PARTY)]
            flags.append((c, poly(rot([(-30, -2), (30, -2), (0, 72)], x, y, a))))
            ties.append(path(" ".join(f"M{px - 3:.1f},{py - 1:.1f} q3,5 6,0" for px, py in rot([(-24, 0), (24, 0)], x, y, a))))
            if ch.strip():
                cx, cy = rot([(0, 26)], x, y, a)[0]
                letters.append(f'<g transform="rotate({a:.1f} {cx:.1f} {cy:.1f})">'
                               f'{text(cx, cy + 13, ch, 42, family="Caveat", weight="bold")}</g>')
    for c, f in flags:
        b.append(wash(c, [f], d=0.5, edge=0.7, wob=0.18, gran=0.08, extra='dry="0"'))
    b.append(wash("#5a3a4a", letters, d=0.82, wob=0.02, edge=0.3, extra='dry="0"'))
    b.append(ink("#7a5a44", cords, d=0.75, w=2.4, wob=0.15))
    b.append(ink("#7a5a44", ties, d=0.6, w=1.6, wob=0.1))
    return svg(W, H, "".join(b))


def confetti(boxes, seed, n=70):
    """Page-size confetti (768x960), kept out of the given text boxes [(x0,y0,x1,y1)]."""
    rng = random.Random(seed)
    b = []
    placed = 0
    while placed < n:
        x, y = rng.uniform(10, 758), rng.uniform(150, 950)
        if any(x0 - 6 < x < x1 + 6 and y0 - 6 < y < y1 + 6 for x0, y0, x1, y1 in boxes):
            continue
        c = rng.choice(PARTY)
        a = rng.uniform(0, 180)
        k = rng.random()
        if k < 0.45:
            s = rrect(x - 6, y - 2.4, x + 6, y + 2.4, 1.5).replace("/>", f' transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>')
        elif k < 0.8:
            s = circle(x, y, rng.uniform(2.4, 4.2))
        else:   # a little curly streamer
            s = stroke(f"M{x - 10},{y} q5,-7 10,0 t10,0", 2.4).replace("/>", f' transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>')
        b.append(wash(c, [s], d=0.7, wob=0.1, gran=0.0, extra='dry="0"'))
        placed += 1
    return svg(768, 960, "".join(b))


def beach_corner():
    """Fire Island in the bottom-left corner: sea, dunes and beach grass, the boardwalk, the striped lighthouse."""
    W, H = 320, 340
    b = []
    b.append(wash(SKY, [path("M0,90 Q80,40 200,70 Q290,90 312,150 Q318,190 300,200 L0,200 Z")], d=0.3, soft=0.8))
    b.append(wash("#7fb3cf", [path("M0,178 Q160,168 300,182 Q322,200 300,230 L0,236 Z")], d=0.55, wob=0.5, gran=0.15))
    b.append(wash("#ecd29e", [path("M0,222 Q80,206 170,214 Q260,220 305,240 Q322,290 290,340 L0,340 Z")], d=0.6, wob=0.4, gran=0.25))
    b.append(wash("#d9b97c", [path("M0,262 Q70,224 150,250 Q200,264 230,300 L230,340 L0,340 Z")], d=0.45, soft=0.3, wob=0.4))
    # the striped lighthouse on the dune
    lx = 250
    tower = path(f"M{lx - 14},100 L{lx + 14},100 L{lx + 20},226 L{lx - 20},226 Z")
    b.append(wash("#f4efe6", [tower], d=0.3, edge=1.5, wob=0.15))
    b.append(wash("#3d3a40", [path(f"M{lx - 15.5},128 L{lx + 15.5},128 L{lx + 17},160 L{lx - 17},160 Z"),
                              path(f"M{lx - 18},190 L{lx + 18},190 L{lx + 19.5},222 L{lx - 19.5},222 Z")], d=0.75, wob=0.1))
    b.append(wash("#3d3a40", [path(f"M{lx - 10},84 L{lx + 10},84 L{lx + 12},100 L{lx - 12},100 Z"),
                              path(f"M{lx - 8},84 Q{lx},70 {lx + 8},84 Z")], d=0.8, wob=0.1))
    b.append(wash("#f6e08a", [ellipse(lx, 92, 26, 12)], d=0.4, soft=0.6))
    # boardwalk winding up the dune
    planks = []
    for i in range(14):
        t = i / 13
        x = 40 + 120 * t + 30 * math.sin(t * 3)
        y = 336 - 110 * t
        w = 34 - 20 * t
        planks.append(path(f"M{x - w},{y} L{x + w},{y - 2} L{x + w},{y + 5 - 3 * t} L{x - w},{y + 7 - 3 * t} Z"))
    b.append(wash("#b98a5a", planks, d=0.65, wob=0.15))
    grass = []
    rng = random.Random(3)
    for _ in range(34):
        x = rng.uniform(0, 230)
        y = 250 + rng.uniform(-14, 60)
        h = rng.uniform(22, 50)
        lean = rng.uniform(-14, 14)
        grass.append(f"M{x:.0f},{y:.0f} q{lean / 2:.0f},{-h / 2:.0f} {lean:.0f},{-h:.0f}")
    b.append(ink("#7f9a52", [path(" ".join(grass))], d=0.6, w=2.4, wob=0.3))
    b.append(ink("#6a7a86", [bird(110, 70, 9), bird(140, 56, 6)], d=0.5, w=2, wob=0.2))
    b.append(ink("#f4f8fa", [path("M30,196 q14,-6 28,0 M140,200 q14,-6 28,0")], d=0.5, w=2.4, wob=0.2))
    return svg(W, H, "".join(b))


def tuna():
    """A happy little fish."""
    b = [wash("#7a9cc0", [path("M40,100 Q90,40 170,70 Q200,82 214,100 Q200,118 170,130 Q90,160 40,100 Z"),
                          path("M214,100 L260,66 Q248,100 260,134 Z")], d=0.7, edge=1.2, wob=0.25),
         wash("#d9e3ec", [path("M60,108 Q110,140 180,118 Q140,130 60,108 Z")], d=0.5, wob=0.2),
         wash("#1c1a20", [circle(76, 92, 6)], d=1.0, wob=0.02, extra='dry="0"'),
         ink("#4a6a90", [path("M120,74 q14,26 0,52 M150,76 q12,24 0,48")], d=0.4, w=2.4, wob=0.2)]
    return svg(300, 200, "".join(b))


def honey():
    """An apple and a little honey pot (for the new year lunch)."""
    b = [wash("#f2b84a", [path("M150,60 L230,60 L238,80 Q262,110 246,150 Q236,176 190,176 Q144,176 134,150 Q118,110 142,80 Z")],
              d=0.65, edge=1.2, wob=0.2),
         wash("#c98a3a", [path("M144,60 L236,60 L236,74 L144,74 Z")], d=0.7, wob=0.1),
         wash("#b07a38", [path("M236,30 L244,30 L238,100 L232,100 Z"), ellipse(234, 106, 12, 6)], d=0.7, wob=0.1),
         wash("#d9433f", [path("M70,90 Q40,90 36,124 Q36,170 72,176 Q84,170 90,176 Q126,170 126,124 Q122,90 92,90 Q82,96 70,90 Z")],
              d=0.72, edge=1.1, wob=0.2),
         wash("#6cb04a", [path("M84,88 Q96,60 120,62 Q108,84 84,88 Z")], d=0.75, wob=0.15),
         ink("#7a4a2a", [path("M81,92 L79,72")], d=0.7, w=3, wob=0.05)]
    return svg(300, 200, "".join(b))


def run_trail():
    """The running thread: a dotted loop along the bottom of the right page."""
    return trail([(70, 905), (150, 880), (240, 900), (300, 930), (360, 900), (330, 870), (300, 895), (380, 915),
                  (470, 890), (520, 870)])


def spooky_tower():
    """Blood on the Clocktower: a crooked slate tower under a full moon, clock near midnight, bats, a raven, fog."""
    W, H = 300, 560
    b = []
    tx = 150
    body = path(f"M{tx - 46},200 L{tx + 46},204 L{tx + 54},470 L{tx - 56},468 Z")
    belfry = path(f"M{tx - 54},176 L{tx + 54},180 L{tx + 50},208 L{tx - 50},204 Z")
    spire = path(f"M{tx - 58},180 Q{tx - 30},134 {tx - 16},96 Q{tx - 4},60 {tx + 22},44 Q{tx + 34},38 {tx + 32},52 "
                 f"Q{tx + 14},74 {tx + 18},112 Q{tx + 28},150 {tx + 60},182 Z")
    clock = circle(tx, 262, 30)
    wins = [rrect(tx - 30, 330, tx - 12, 356, 8), rrect(tx + 12, 332, tx + 30, 358, 8),
            rrect(tx - 10, 386, tx + 10, 414, 9), rrect(tx - 34, 186, tx - 22, 200, 5), rrect(tx + 22, 188, tx + 34, 202, 5)]
    door = path(f"M{tx - 16},470 L{tx - 16},440 Q{tx},420 {tx + 16},440 L{tx + 16},470 Z")
    b.append(f'<g reserve="clock">{clock}</g>')
    b.append(f'<g reserve="win">{"".join(wins)}{door}</g>')
    # the moon behind, a soft violet night glow around the tower
    b.append(wash("#cfc6e8", [ellipse(150, 270, 136, 246)], d=0.2, soft=1.0, wob=0.5, extra='dry="0"'))
    b.append(wash("#f6e7a6", [circle(214, 112, 62)], d=0.7, soft=0.15, wob=0.08, extra='dry="0"'))
    b.append(wash("#e8d48a", [circle(196, 98, 9), circle(232, 128, 7), circle(222, 92, 5)], d=0.35, wob=0.1))
    # the tower: slate purple stone, darker spire, a slight lean
    b.append(wash("#5a5274", [body], d=0.85, edge=1.1, wob=0.18, gran=0.3, extra='keepout="clock,win"'))
    b.append(wash("#3d3654", [path(f"M{tx + 18},204 L{tx + 46},204 L{tx + 54},470 L{tx + 24},470 Z")], d=0.45, soft=0.3,
                  extra='keepout="clock,win"'))
    b.append(wash("#4a4262", [belfry], d=0.85, wob=0.12, extra='keepout="win"'))
    b.append(wash("#3b2f52", [spire], d=0.9, edge=1.1, wob=0.15, gran=0.2))
    stones = " ".join(f"M{tx - 44 + (i % 3) * 30 + (j % 2) * 12},{226 + j * 26} l14,0" for j in range(9) for i in range(3)
                      if not (230 <= 226 + j * 26 <= 296 and i == 1))
    b.append(ink("#2e2840", [path(stones)], d=0.35, w=2, wob=0.2))
    # the glowing clock, hands at five to midnight; warm little windows
    b.append(wash("#fbe6a0", [clock], d=0.75, wob=0.03, extra='dry="0"'))
    b.append(wash("#f2c45a", [circle(tx, 262, 30)], d=0.25, soft=0.4))
    ticks = " ".join(f"M{tx + 24 * math.sin(math.radians(a)):.1f},{262 - 24 * math.cos(math.radians(a)):.1f} "
                     f"L{tx + 27 * math.sin(math.radians(a)):.1f},{262 - 27 * math.cos(math.radians(a)):.1f}" for a in range(0, 360, 30))
    b.append(ink("#3b2f52", [path(ticks)], d=0.8, w=2.2, wob=0.05))
    b.append(ink("#3b2f52", [path(f"M{tx},262 L{tx - 3},242 M{tx},262 L{tx - 6},244")], d=0.95, w=3, wob=0.02))
    b.append(ink("#3b2f52", [ellipse(tx, 262, 31, 31, extra='fill="none" stroke="#000" stroke-width="3"')], d=0.7, w=2, wob=0.05))
    b.append(wash("#f6c95a", wins, d=0.8, wob=0.05, extra='dry="0"'))
    b.append(wash("#e89a3a", [door], d=0.6, wob=0.05))
    # weathervane flag on the crooked tip and a raven on the belfry ledge
    b.append(ink("#2e2840", [path(f"M{tx + 30},44 L{tx + 34},16")], d=0.9, w=2.4, wob=0.05))
    b.append(wash("#c0485a", [path(f"M{tx + 34},16 L{tx + 54},22 L{tx + 34},28 Z")], d=0.8, wob=0.05))
    raven = path(f"M{tx - 74},184 Q{tx - 70},168 {tx - 60},168 Q{tx - 52},166 {tx - 50},172 L{tx - 42},174 L{tx - 50},177 "
                 f"Q{tx - 52},188 {tx - 62},190 L{tx - 78},196 Z")
    b.append(wash("#231d30", [raven], d=0.92, wob=0.05))
    b.append(wash("#f6c95a", [circle(tx - 56, 172, 1.8)], d=1.0, wob=0))
    # bats
    def bat(x, y, s):
        half = lambda k: (f"Q{x + k * 6 * s},{y - 9 * s} {x + k * 16 * s},{y - 7 * s} Q{x + k * 15 * s},{y - 2 * s} {x + k * 19 * s},{y + 2 * s} "
                          f"Q{x + k * 13 * s},{y - 1 * s} {x + k * 11 * s},{y + 4 * s} Q{x + k * 7 * s},{y} {x + k * 4 * s},{y + 4 * s} "
                          f"Q{x + k * 2 * s},{y + 2 * s} {x},{y + 3 * s}")
        body = (f"M{x - 2.4 * s},{y - 3 * s} L{x - 2 * s},{y - 7 * s} L{x - 0.6 * s},{y - 4.6 * s} L{x + 0.6 * s},{y - 4.6 * s} "
                f"L{x + 2 * s},{y - 7 * s} L{x + 2.4 * s},{y - 3 * s} Q{x + 3 * s},{y + 3 * s} {x},{y + 5 * s} Q{x - 3 * s},{y + 3 * s} {x - 2.4 * s},{y - 3 * s} Z")
        return path(f"M{x},{y - 3 * s} {half(-1)} Z M{x},{y - 3 * s} {half(1)} Z {body}")
    b.append(wash("#2e2840", [bat(70, 80, 1.6), bat(250, 40, 1.1), bat(40, 150, 1.0), bat(268, 210, 1.3)], d=0.9, wob=0.08))
    # ground and a thin wisp of fog curling round the foot
    b.append(wash("#9a8fbf", [path("M8,470 Q150,440 292,472 Q300,500 260,512 Q150,526 30,510 Q0,494 8,470 Z")], d=0.6, wob=0.3, gran=0.2))
    b.append(wash("#e9e4f4", [path("M0,452 Q60,430 120,448 Q180,466 230,446 Q270,430 300,446 L300,470 Q250,462 210,476 "
                                   "Q150,492 100,472 Q50,456 0,476 Z")], d=0.55, soft=0.8, wob=0.5, extra='dry="0"'))
    b.append(ink("#8a80aa", [path("M20,530 Q80,516 140,532 Q200,546 270,528")], d=0.3, w=5, wob=0.4))
    b.append(wash("#fff2b0", [sparkle(40, 40, 6), sparkle(110, 20, 4), sparkle(280, 300, 5), sparkle(18, 300, 4)], d=0.6, wob=0.05))
    return svg(W, H, "".join(b))


def fire_island():
    """Fire Island in the bottom-left corner: the ferry on the bay, dunes, the boardwalk winding into the Sunken
    Forest's twisted trees, and the black-and-white banded lighthouse."""
    W, H = 380, 420
    b = []
    lx = 300
    tower = path(f"M{lx - 13},96 L{lx + 13},96 L{lx + 19},262 L{lx - 19},262 Z")
    lamp = path(f"M{lx - 11},70 L{lx + 11},70 L{lx + 12},96 L{lx - 12},96 Z")
    ferry = path("M70,196 L170,196 L160,214 L80,214 Z") + path("M92,180 L148,180 L150,196 L90,196 Z")
    b.append(f'<g reserve="lh">{tower}{lamp}</g>')
    b.append(f'<g reserve="ferry">{ferry}</g>')
    # soft sky, the bay, and sand; every edge melts out to the right instead of stopping square
    b.append(wash(SKY, [path("M0,80 Q90,30 200,52 Q290,66 318,120 Q334,170 310,200 L0,206 Z")], d=0.26, soft=0.9,
                  extra='keepout="lh" dry="0"'))
    b.append(wash("#7fb3cf", [path("M0,196 Q120,186 240,192 Q300,194 334,206 Q350,222 320,240 Q200,254 0,250 Z")], d=0.6,
                  wob=0.5, gran=0.15, extra='keepout="lh,ferry"'))
    b.append(ink("#f4f8fa", [path("M24,232 q14,-6 28,0 M196,236 q14,-6 28,0 M172,212 q20,4 44,2")], d=0.55, w=2.4, wob=0.2))
    b.append(wash("#ecd29e", [path("M0,244 Q100,232 200,240 Q300,246 352,266 Q378,300 350,360 Q320,410 260,420 L0,420 Z")],
                  d=0.6, wob=0.4, gran=0.25, extra='keepout="lh"'))
    b.append(wash("#d9b97c", [path("M0,300 Q60,262 130,282 Q190,298 230,350 Q250,390 240,420 L0,420 Z")], d=0.4, soft=0.4, wob=0.4))
    # the ferry
    b.append(wash("#f4f1ea", [ferry], d=0.25, wob=0.05))
    b.append(wash("#3a6ea5", [path("M74,202 L166,202 L164,207 L76,207 Z")], d=0.85, wob=0.03))
    b.append(wash("#3d3a40", [path(f"M{100 + i * 12},185 L{108 + i * 12},185 L{108 + i * 12},192 L{100 + i * 12},192 Z") for i in range(4)],
                  d=0.7, wob=0.03))
    b.append(wash("#c0485a", [path("M136,166 L142,166 L142,180 L136,180 Z")], d=0.8, wob=0.03))
    # the lighthouse: four black bands, black lantern, a warm beam
    bands = []
    for i, (y0, y1) in enumerate(((96, 128), (160, 194), (226, 262))):
        k0, k1 = (y0 - 96) / 166, (y1 - 96) / 166
        bands.append(path(f"M{lx - 13 - 6 * k0},{y0} L{lx + 13 + 6 * k0},{y0} L{lx + 13 + 6 * k1},{y1} L{lx - 13 - 6 * k1},{y1} Z"))
    b.append(wash("#f4efe6", [tower], d=0.2, edge=1.4, wob=0.1))
    b.append(wash("#2f2c34", bands, d=0.85, wob=0.06))
    b.append(wash("#2f2c34", [lamp, path(f"M{lx - 9},70 Q{lx},54 {lx + 9},70 Z"), path(f"M{lx - 16},96 L{lx + 16},96 L{lx + 16},101 L{lx - 16},101 Z")],
                  d=0.85, wob=0.05))
    b.append(wash("#f6e08a", [ellipse(lx, 82, 30, 14)], d=0.35, soft=0.8))
    b.append(wash("#f6d36a", [path(f"M{lx - 6},76 L{lx + 6},76 L{lx + 6},88 L{lx - 6},88 Z")], d=0.8, wob=0.03))
    # the Sunken Forest: low twisted holly and sassafras arching over the boardwalk
    trunks = []
    canopy = []
    for cx, cy, s, sd in ((90, 296, 1.05, 1), (160, 280, 0.9, 2), (32, 316, 0.95, 3), (214, 292, 0.72, 4)):
        trunks.append(f"M{cx - 6 * s},{cy + 70 * s} q{-12 * s},{-22 * s} {2 * s},{-38 * s} q{14 * s},{-16 * s} {-4 * s},{-34 * s} "
                      f"M{cx - 2 * s},{cy + 28 * s} q{18 * s},{-4 * s} {26 * s},{-30 * s} M{cx - 6 * s},{cy + 12 * s} q{-14 * s},{-4 * s} {-24 * s},{-16 * s}")
        canopy.append(blob(cx - 50 * s, cy - 36 * s, cx + 50 * s, cy + 8 * s, seed=sd, n=14, jit=0.22))
    b.append(wash("#5f7d4a", canopy, d=0.75, edge=0.9, wob=0.35, gran=0.25))
    b.append(wash("#3f5a36", [blob(70, 300, 130, 316, seed=8), blob(140, 288, 186, 300, seed=9)], d=0.45, soft=0.4))
    b.append(ink("#6a4a34", [path(" ".join(trunks))], d=0.85, w=5.5, wob=0.3))
    b.append(wash("#c0485a", [circle(70, 296, 3), circle(110, 284, 3), circle(150, 278, 2.6), circle(176, 292, 3), circle(30, 312, 2.6)],
                  d=0.85, wob=0.05))
    # boardwalk winding from the corner up through the trees toward the lighthouse
    planks = []
    for i in range(18):
        t = i / 17
        x = 30 + 230 * t + 26 * math.sin(t * 4)
        y = 414 - 140 * t
        w = 36 - 24 * t
        planks.append(path(f"M{x - w},{y} L{x + w},{y - 2} L{x + w},{y + 6 - 3 * t} L{x - w},{y + 8 - 3 * t} Z"))
    b.append(wash("#b98a5a", planks, d=0.7, wob=0.12))
    grass = []
    rng = random.Random(3)
    for _ in range(40):
        x = rng.uniform(190, 340)
        y = 270 + rng.uniform(-10, 70)
        h = rng.uniform(18, 40)
        lean = rng.uniform(-12, 12)
        grass.append(f"M{x:.0f},{y:.0f} q{lean / 2:.0f},{-h / 2:.0f} {lean:.0f},{-h:.0f}")
    b.append(ink("#7f9a52", [path(" ".join(grass))], d=0.6, w=2.2, wob=0.3))
    b.append(ink("#6a7a86", [bird(60, 100, 9), bird(92, 84, 6), bird(220, 70, 7)], d=0.5, w=2, wob=0.2))
    return svg(W, H, "".join(b))


def hires(key, width, mod="months_c"):
    """Render an existing piece without its backdrop at print resolution, cropped tight -> bare/sb_<key>_hi.png."""
    import importlib
    os.environ["BARE"] = "1"
    m = importlib.import_module(mod)
    p = os.path.join(HERE, "svg", f"sb_{key}_hi.svg")
    with open(p, "w") as f:
        f.write(m.PIECES[key]() if not isinstance(m.PIECES[key], tuple) else m.PIECES[key][0]())
    del os.environ["BARE"]
    out = os.path.join(HERE, "png", "bare", f"sb_{key}_hi.png")
    watercolor.render(p, out, width, seed=zlib.crc32(key.encode()) % 1000)
    crop(out)
    return out


def crop(path_, pad=14):
    from scipy.ndimage import binary_opening
    im = Image.open(path_).convert("RGB")
    a = np.asarray(im).astype(int)
    ink_ = binary_opening((255 * 3 - a.sum(2)) > 40, iterations=2)
    ys, xs = np.nonzero(ink_)
    if len(xs):
        im = im.crop((max(0, xs.min() - pad), max(0, ys.min() - pad), min(im.width, xs.max() + pad), min(im.height, ys.max() + pad)))
    im.save(path_)


# text boxes on the spread (page coords) kept clear of confetti
BOX_L = [(300, 120, 704, 880)]
BOX_R = [(84, 120, 520, 820), (530, 120, 768, 760)]

PIECES = {
    "sepm_bunting": (bunting, 3840, False),
    "sepm_balloons": (balloons_l, 800, True),
    "sepm_balloon": (balloon_one, 420, True),
    "sepm_confetti_l": (lambda: confetti(BOX_L + [(0, 140, 290, 960)], 11, 46), 1920, False),
    "sepm_confetti_r": (lambda: confetti(BOX_R, 23, 40), 1920, False),
    "sepm_beach": (beach_corner, 900, True),
    "sepm_fireisland": (fire_island, 1200, True),
    "sepm_tower": (spooky_tower, 900, True),
    "sepm_tuna": (tuna, 400, True),
    "sepm_honey": (honey, 400, True),
    "sepm_trail": (run_trail, 1920, False),
}
HIRES = {"sep_cake": 1500, "sep_clocktower": 1500, "sep_umbrella": 900, "sep_ring": 600}

if __name__ == "__main__":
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
            import shutil
            shutil.copy(out, os.path.join(HERE, "png", "bare", f"sb_{name}.png"))
            crop(os.path.join(HERE, "png", "bare", f"sb_{name}.png"))
        print("ok", name, flush=True)
