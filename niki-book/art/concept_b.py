"""Concept B pieces for the January spread: things that play with the page (garland, loose tiles, a swimmer
bobbing under a line of text, a dotted running trail, a peeking raccoon).
Run from niki-book/:  python3 art/concept_b.py [key ...]
"""
import math
import os
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, stroke, solid, wash, ink, path, ellipse, circle, svg, watercolor, text, face_kit
from storybook import SKIN, INKC
from months_a import PONY, fill_text, dot_eye, smile  # noqa: E402
from fill_a import snowflake  # noqa: E402

SNOW = "#7fa6cc"


def bulb(x, y, color, rot=0):
    dx = rot * 0.5   # lean: the glass tip swings a little sideways
    return (wash(color, [path(f"M{x - 7},{y + 8} Q{x - 9 + dx},{y + 26} {x + dx},{y + 32} Q{x + 9 + dx},{y + 26} {x + 7},{y + 8} Z")],
                             d=0.75, edge=1.2, wob=0.15)
            + wash("#7d7f86", [path(f"M{x - 6},{y} L{x + 6},{y} L{x + 7},{y + 9} L{x - 7},{y + 9} Z")], d=0.75, wob=0.1)
            + wash(color, [ellipse(x + dx, y + 22, 16, 18)], d=0.22, soft=0.7))


def cb_garland():
    """A drooping string of lights with snowflakes and a mitten clipped on, to hang off the month title."""
    W, H = 640, 260
    b = []
    sag = lambda t: 18 + 70 * math.sin(math.pi * t) + 6 * t   # y of the wire at fraction t
    wire = "M6,18 " + " ".join(f"L{6 + 628 * k / 40:.1f},{sag(k / 40):.1f}" for k in range(1, 41))
    b.append(ink("#6b5a4e", [path(wire)], d=0.8, w=3.4, wob=0.2))
    cols = ["#f2c14e", "#e86f6a", "#7cc4a8", "#7fa6cc", "#f2a7c3"]
    hangs = []
    for i, t in enumerate([0.06, 0.16, 0.26, 0.36, 0.46, 0.56, 0.66, 0.79, 0.9, 0.97]):
        x, y = 6 + 628 * t, sag(t)
        hangs.append((x, y, i))
    for x, y, i in hangs:
        if i in (6, 7, 8):
            ln = (40, 70, 30)[i - 6]
            b.append(ink("#8f8279", [path(f"M{x:.1f},{y:.1f} L{x:.1f},{y + ln:.1f}")], d=0.6, w=1.6, wob=0.2))
            r = (20, 28, 16)[i - 6]
            b.append(ink(SNOW, [path(snowflake(x, y + ln + r, r))], d=0.85, w=4.5, wob=0.12))
            b.append(wash(SNOW, [circle(x, y + ln + r, r * 0.18)], d=0.7, wob=0.1))
        else:
            b.append(bulb(x, y + 2, cols[i % len(cols)], rot=(-12 + 24 * ((i * 37) % 10) / 10)))
    # a red mitten pegged to the wire
    mx, my = 6 + 628 * 0.73, sag(0.73)
    m = path(f"M{mx - 20},{my + 70} L{mx - 20},{my + 34} Q{mx - 20},{my + 8} {mx},{my + 8} Q{mx + 17},{my + 9} {mx + 18},{my + 30} "
             f"L{mx + 18},{my + 38} Q{mx + 28},{my + 30} {mx + 34},{my + 38} Q{mx + 38},{my + 46} {mx + 28},{my + 56} L{mx + 18},{my + 66} "
             f"L{mx + 18},{my + 70} Z")
    b.append(wash("#d9534f", [m], d=0.8, edge=1.1, wob=0.25, gran=0.15))
    b.append(wash("#f4efe6", [path(f"M{mx - 23},{my + 64} L{mx + 21},{my + 64} L{mx + 21},{my + 78} L{mx - 23},{my + 78} Z")], d=0.5, edge=1.5, wob=0.2))
    b.append(wash("#c9a66b", [path(f"M{mx - 4},{my - 6} L{mx + 4},{my - 6} L{mx + 4},{my + 16} L{mx - 4},{my + 16} Z")], d=0.8, wob=0.1))
    return svg(W, H, "".join(b))


def tile(n, color, face=False):
    b = []
    t = path("M14,12 Q14,4 24,4 L96,4 Q106,4 106,12 L106,140 Q106,148 96,148 L24,148 Q14,148 14,140 Z")
    b.append(wash("#9aa3b8", [ellipse(62, 152, 46, 6)], d=0.3, soft=0.4))
    b.append(wash("#efe2c4", [t], d=0.6, edge=1.6, wob=0.2))
    b.append(ink("#bfa57a", [t], d=0.55, w=3, wob=0.15))
    if face:
        b.append(wash(color, [circle(60, 70, 30)], d=0.7, wob=0.15))
        b.append(dot_eye(50, 64, r=4))
        b.append(dot_eye(70, 64, r=4))
        b.append(smile(60, 80, w=10, h=8, sw=3))
    else:
        b.append(fill_text(color, 60, 96, n, 84 if len(n) == 1 else 66))
    b.append(wash(color, [circle(60, 122, 6)], d=0.7, wob=0.1, extra='dry="0"'))
    return svg(120, 160, "".join(b))


def cb_swimmer():
    """A little swimmer bobbing in a curl of wave, waving hello."""
    b = []
    face = ellipse(150, 98, 30, 31)
    arm = [stroke("M104,128 Q98,106 94,88", 11), circle(93, 82, 9)]
    b.append(f'<g reserve="1">{face}{"".join(arm)}</g>')
    foam = ("M18,128 q10,-10 22,-4 q8,-12 22,-4 q10,-10 22,-2 M200,124 q10,-10 22,-4 q8,-12 22,-4 q8,-8 18,0")
    b.append(f'<g reserve="foam">{stroke(foam, 7)}</g>')
    sea = path("M10,126 Q40,110 70,124 Q110,140 150,126 Q190,110 230,124 Q262,136 290,120 L292,146 "
               "Q260,172 150,170 Q40,172 8,146 Z")
    b.append(wash("#4fb3bd", [sea], d=0.7, edge=1.1, wob=0.35, extra='keepout="1"'))
    # curling wave crest on the right
    b.append(wash("#4fb3bd", [path("M226,124 Q236,82 270,78 Q292,80 290,102 Q276,90 262,98 Q250,108 258,124 Z")],
                  d=0.6, edge=1.2, wob=0.3, extra='keepout="foam"'))
    b.append(wash(SKIN, [face] + arm, d=0.7, edge=0.9, wob=0.3, gran=0.1))
    hair = path("M120,100 Q116,64 150,62 Q184,64 180,100 Q172,78 150,79 Q128,79 120,100 Z")
    pony = path("M176,80 Q200,72 214,88 Q222,100 218,116 Q212,104 200,100 Q188,96 178,94 Z")
    b.append(wash(PONY, [hair, pony], d=0.75, edge=1.0, wob=0.3))
    b.append(wash("#8fd3d8", [path("M122,124 Q150,134 178,124 Q150,116 122,124 Z")], d=0.5, soft=0.2))
    b += face_kit(150, 92, sc=0.5, cheek_dx=19)
    b.append(wash("#9fdde2", [circle(60, 100, 4), circle(244, 62, 5), circle(232, 74, 3)], d=0.6, wob=0.2))
    b.append(ink("#2f8f98", [path("M40,150 q14,-7 28,0 M220,154 q14,-7 28,0")], d=0.5, w=2.4, wob=0.3))
    return svg(300, 180, "".join(b))


def trail(points, W=768, H=960, color="#b89a86"):
    """A dotted path through the given points (page coordinates), smooth."""
    p = points
    d = f"M{p[0][0]},{p[0][1]}"
    for i in range(1, len(p) - 1):
        m = ((p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2)
        d += f" Q{p[i][0]},{p[i][1]} {m[0]},{m[1]}"
    d += f" L{p[-1][0]},{p[-1][1]}"
    g = (f'<g ink="{color}" d="0.8" wob="0.25" fill="none" stroke="#000" stroke-width="4.5" stroke-linecap="round" '
         f'stroke-dasharray="0.1 13"><path d="{d}"/></g>')
    return svg(W, H, g)


# the run: from the Jan 17 entry, a loop around, down to the beach
TRAIL_R = [(226, 424), (300, 440), (330, 480), (290, 510), (240, 490), (250, 458), (300, 470), (330, 530), (270, 572),
           (190, 590), (150, 630)]


def cb_trail_r():
    return trail(TRAIL_R)


def cb_bigflake():
    """A huge, airy snowflake to drift off a page corner, drawn with fine lines."""
    b = [ink("#9dbbd8", [path(snowflake(300, 300, 270))], d=0.7, w=7, wob=0.25),
         ink("#9dbbd8", [path(snowflake(300, 300, 120))], d=0.5, w=4, wob=0.25),
         wash("#c9dcec", [circle(300, 300, 40)], d=0.5, wob=0.3)]
    return svg(600, 600, "".join(b))


PIECES = {
    "cb_bigflake": (cb_bigflake, 900),
    "cb_garland": (cb_garland, 900),
    "cb_tile_7": (lambda: tile("7", "#d0342c"), 220),
    "cb_tile_8": (lambda: tile("8", "#3d5a9e"), 220),
    "cb_tile_9": (lambda: tile("9", "#e08a1e"), 220),
    "cb_tile_11": (lambda: tile("11", "#2a2a2a"), 220),
    "cb_tile_joker": (lambda: tile("", "#d0342c", face=True), 220),
    "cb_swimmer": (cb_swimmer, 500),
    "cb_trail_r": (cb_trail_r, 768),
}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
