"""Storybook vignettes, December through March.

Run from niki-book/:  python3 art/months_a.py [key ...]
"""
import math
import os
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, backdrop, face_kit, stroke, text, solid, wash, ink, path, ellipse, circle, svg, watercolor
from storybook import SKIN, BLUSH, PONY, HAIR, INKC, SOFTINK, PEACH, MINT, SKY, BUTTER, ROSE, NAVY, RED

sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from svgkit import leaf  # noqa: E402

SHADOW = "#9aa3b8"
LILAC = "#e3dcf0"


def shadow(cx, cy, rx, ry=13, d=0.35):
    return wash(SHADOW, [ellipse(cx, cy, rx, ry)], d=d, soft=0.4)


def reserve(shapes):
    return f'<g reserve="1">{"".join(shapes)}</g>\n'


def oval(cx, cy, rx, ry):
    """Ellipse as a path subpath (usable inside evenodd compounds)."""
    return f"M{cx - rx},{cy} a{rx},{ry} 0 1,0 {2 * rx},0 a{rx},{ry} 0 1,0 {-2 * rx},0 Z"


def ring(cx, cy, rx, ry, rx2, ry2):
    return path(oval(cx, cy, rx, ry) + " " + oval(cx, cy, rx2, ry2), 'fill-rule="evenodd"')


def fill_text(color, x, y, s, size, family="Caveat SemiBold", weight="normal", d=0.9):
    return wash(color, [text(x, y, s, size, family=family, weight=weight)], d=d, wob=0.05, edge=0.3, extra='dry="0"')


def dot_eye(x, y, r=6, d=1.0):
    e = path(f"M{x - r},{y} a{r},{r * 1.2} 0 1,0 {2 * r},0 a{r},{r * 1.2} 0 1,0 {-2 * r},0 Z "
             f"M{x - r * 0.1},{y - r * 0.5} a{r * 0.33},{r * 0.33} 0 1,1 {r * 0.66},0 a{r * 0.33},{r * 0.33} 0 1,1 {-r * 0.66},0 Z",
             'fill-rule="evenodd"')
    return wash("#2a1f1c", [e], d=d, wob=0.06, edge=0.3, extra='dry="0"')


def smile(cx, cy, w=10, h=8, sw=3):
    return solid(ink(INKC, [path(f"M{cx - w},{cy} Q{cx},{cy + h} {cx + w},{cy}")], d=0.8, w=sw, wob=0.06))


def cloud(cx, cy, s=1.0):
    return path(f"M{cx - 70 * s},{cy} Q{cx - 76 * s},{cy - 34 * s} {cx - 40 * s},{cy - 34 * s} "
                f"Q{cx - 30 * s},{cy - 70 * s} {cx + 6 * s},{cy - 60 * s} Q{cx + 30 * s},{cy - 82 * s} {cx + 50 * s},{cy - 44 * s} "
                f"Q{cx + 82 * s},{cy - 40 * s} {cx + 74 * s},{cy} Z")


def heart(cx, cy, s=1.0):
    return path(f"M{cx},{cy} c{-8 * s},{-14 * s} {-28 * s},{-6 * s} {-20 * s},{10 * s} l{20 * s},{18 * s} "
                f"l{20 * s},{-18 * s} c{8 * s},{-16 * s} {-12 * s},{-24 * s} {-20 * s},{-10 * s} Z")


# ======================================================================= December
def dec_mug():
    b = backdrop(BUTTER, 300, 310, 225, [(PEACH, 470, 160, 50)])
    b.append(shadow(300, 500, 130))
    mug = path("M188,250 L412,250 L402,456 Q398,492 362,492 L238,492 Q202,492 198,456 Z")
    b.append(reserve([heart(300, 360, 1.5)]))
    b.append(wash("#79b0ad", [mug, stroke("M408,296 Q474,294 470,360 Q466,424 400,424", 28)],
                  d=0.72, edge=1.0, wob=0.35, gran=0.15, extra='keepout="1"'))
    b.append(wash("#f19a9a", [heart(300, 360, 1.5)], d=0.6, wob=0.2))
    b.append(wash("#c98a3e", [ellipse(300, 252, 106, 16)], d=0.75, wob=0.25))
    b.append(wash("#5c9592", [ellipse(300, 250, 114, 20)], d=0.25, edge=1.6, wob=0.2))
    b.append(ink("#a07850", [path("M318,252 Q326,300 340,330")], d=0.55, w=2, wob=0.2))
    b.append(wash("#f2c14e", [path("M326,328 L356,324 L360,364 L330,368 Z")], d=0.75, wob=0.2))
    b.append(ink(SOFTINK, [path("M250,226 Q232,196 252,170 Q272,144 254,112"),
                           path("M300,222 Q282,188 302,160 Q322,132 304,96"),
                           path("M350,226 Q332,196 352,170 Q372,144 354,112")], d=0.5, w=3.5, wob=0.5))
    return svg(600, 600, "".join(b))


def dec_sandwich():
    b = backdrop(PEACH, 300, 300, 225, [(MINT, 130, 150, 50)])
    b.append(shadow(300, 470, 190, 16))
    b.append(wash("#e2b071", [path("M120,418 Q120,396 150,396 L450,396 Q480,396 480,418 Q480,452 450,452 L150,452 Q120,452 120,418 Z")],
                  d=0.75, edge=1.0, wob=0.35))
    lettuce = "M108,392 " + " ".join(f"Q{116 + i * 32},{410 if i % 2 == 0 else 372} {132 + i * 32},392" for i in range(12)) + \
              " L492,392 L492,380 L108,380 Z"
    b.append(wash("#8fbf5a", [path(lettuce)], d=0.75, wob=0.35))
    b.append(wash("#e0574a", [ellipse(190, 368, 52, 14), ellipse(300, 368, 52, 14), ellipse(410, 368, 52, 14)], d=0.8, wob=0.3))
    b.append(wash("#f2c94c", [path("M126,344 L474,344 L474,356 L420,356 L404,380 L388,356 L250,356 L232,384 L214,356 L126,356 Z")],
                  d=0.8, wob=0.3))
    b.append(wash("#f0a3a3", [path("M118,334 Q300,312 482,334 Q486,346 470,344 Q300,326 130,344 Q114,346 118,334 Z")], d=0.75, wob=0.3))
    b.append(wash("#d99a55", [path("M116,318 Q120,212 300,206 Q480,212 484,318 Q484,330 470,330 L130,330 Q116,330 116,318 Z")],
                  d=0.78, edge=1.1, wob=0.35))
    b.append(wash("#f3d9a6", [path("M170,250 Q230,226 290,226")], d=0.6, wob=0.2)
             .replace("<g ", '<g fill="none" stroke="#000" stroke-width="10" stroke-linecap="round" ', 1))
    seeds = [ellipse(x, y, 5, 3, rot=r) for x, y, r in ((210, 262, -20), (250, 238, 10), (300, 250, -10), (350, 236, 25),
                                                         (390, 262, -15), (330, 280, 5), (260, 284, 20), (420, 290, -30))]
    b.append(wash("#f7ecd2", seeds, d=0.0))
    b.append(solid(ink("#a8692a", seeds, d=0.6, w=2.5, wob=0.1)))
    b.append(wash("#b58a5a", [path("M298,212 L302,212 L304,120 L296,120 Z")], d=0.7, wob=0.15))
    b.append(wash("#6f8f3a", [ellipse(300, 116, 16, 13)], d=0.8, wob=0.15))
    b.append(wash("#e0574a", [ellipse(300, 116, 5, 4)], d=0.8, wob=0.1, extra='dry="0"'))
    return svg(600, 600, "".join(b))


def dec_palm():
    b = []
    sea = path("M100,386 L500,386 Q492,468 300,500 Q108,468 100,386 Z")
    island = ellipse(214, 478, 92, 22)
    b.append(reserve([island]))
    b.append(wash("#f6c8b8", [path("M100,386 A204,204 0 0,1 500,386 Z")], d=0.45, soft=0.35, wob=0.3))
    b.append(wash("#f3a86b", [path("M232,386 A68,68 0 0,1 368,386 Z")], d=0.75, wob=0.2, soft=0.05))
    b.append(wash("#7fb6cc", [sea], d=0.7, edge=1.0, wob=0.35, extra='keepout="1"'))
    b.append(ink("#f6c79a", [path("M250,404 L350,404 M268,422 L332,422 M284,440 L316,440")], d=0.7, w=5, wob=0.2))
    b.append(wash("#f0d6a0", [island], d=0.7, wob=0.3))
    b.append(wash("#a5764a", [stroke("M206,470 Q196,340 256,214", 22)], d=0.75, wob=0.3))
    b.append(ink("#7d5233", [path("M200,440 l14,-4 M198,410 l14,-4 M200,380 l14,-6 M206,350 l14,-6 M214,320 l14,-6 M226,290 l14,-6 M238,262 l14,-6")],
                 d=0.5, w=2.5, wob=0.2))
    crown = (258, 210)
    fronds = []
    for a, L in ((-112, 150), (-70, 140), (-28, 120), (24, 130), (66, 150), (112, 140)):
        r = math.radians(a)
        cx = crown[0] + math.sin(r) * L * 0.45
        cy = crown[1] - math.cos(r) * L * 0.45 + (abs(a) > 60) * 18
        fronds.append(leaf(cx, cy, L, 44, rot=a + (12 if a > 0 else -12), serr=0.25))
    b.append(wash("#5f9a5a", fronds, d=0.78, edge=1.0, wob=0.35))
    b.append(wash("#7a5232", [circle(248, 226, 12), circle(268, 230, 12), circle(258, 214, 11)], d=0.8, wob=0.2))
    b.append(ink("#c98e80", [path("M380,150 q10,-8 20,0 q10,-8 20,0 M420,190 q8,-6 16,0 q8,-6 16,0")], d=0.5, w=3, wob=0.2))
    return svg(600, 600, "".join(b))


def dec_whale():
    b = []
    body = path("M140,400 Q150,318 250,314 Q340,316 372,400 Z")
    tail = path("M412,400 Q420,360 428,330 L440,330 Q446,364 456,400 Z M434,336 Q398,312 372,276 Q408,282 434,306 "
                "Q460,282 496,276 Q470,312 434,336 Z")
    b.append(reserve([body, tail]))
    b.append(wash("#f8d7c0", [path("M96,396 A206,206 0 0,1 504,396 Z")], d=0.5, soft=0.35, wob=0.3))
    b.append(wash("#f6b77c", [path("M300,396 A58,58 0 0,1 416,396 Z")], d=0.6, wob=0.2, soft=0.08, extra='keepout="1"'))
    b.append(wash("#7cb0cc", [path("M96,396 L504,396 Q494,470 300,502 Q106,470 96,396 Z")], d=0.72, edge=1.0, wob=0.35, extra='keepout="1"'))
    b.append(wash("#5d7c9e", [body, path("M412,400 Q420,360 428,330 L440,330 Q446,364 456,400 Z"),
                              path("M434,336 Q398,312 372,276 Q408,282 434,306 Q460,282 496,276 Q470,312 434,336 Z")],
                  d=0.8, edge=1.0, wob=0.35))
    b.append(wash("#c4d8e6", [path("M180,398 Q200,370 250,366 Q310,368 340,398 Z")], d=0.4, soft=0.15))
    b.append(dot_eye(198, 360, r=6))
    b.append(wash(BLUSH, [ellipse(186, 380, 11, 7)], d=0.5, soft=0.5))
    b.append(smile(166, 382, w=9, h=7))
    b.append(ink("#8cc3e0", [path("M248,312 Q236,270 214,250 M252,312 Q256,264 252,236 M256,312 Q272,272 294,252")], d=0.75, w=5, wob=0.3))
    b.append(wash("#9ccbe6", [circle(210, 240, 7), circle(252, 224, 8), circle(298, 242, 7), circle(232, 222, 5), circle(276, 222, 5)],
                  d=0.6, wob=0.2))
    waves = "M110,400 " + " ".join(f"q{17},-14 {34},0" for _ in range(11))
    b.append(ink("#4f86a8", [path(waves)], d=0.5, w=3, wob=0.3))
    b.append(ink("#9cc4da", [path("M160,440 q15,-10 30,0 q15,-10 30,0 M330,460 q15,-10 30,0 q15,-10 30,0")], d=0.6, w=3, wob=0.3))
    return svg(600, 600, "".join(b))


def dec_scorpion():
    b = backdrop(LILAC, 300, 310, 220, [(PEACH, 470, 450, 50)])
    b.append(shadow(290, 468, 150))
    col = "#f2a07b"
    tail = [circle(372, 400, 30), circle(408, 370, 27), circle(428, 330, 24), circle(432, 288, 22), circle(418, 252, 20)]
    sting = path("M404,240 Q380,214 372,236 Q366,254 392,258 Z")
    legs = [stroke(f"M{x},{430} Q{x + dx},{452} {x + dx * 2},{462}", 9) for x, dx in
            ((230, -14), (262, -8), (300, 8), (334, 14))]
    b.append(wash("#e48a6a", legs, d=0.7, wob=0.3))
    claws = [stroke("M214,388 Q176,372 158,340", 16), stroke("M228,410 Q188,418 160,410", 16),
             path("M152,342 Q120,318 130,292 Q146,300 150,316 Q160,300 176,304 Q174,334 152,342 Z"),
             path("M156,412 Q122,424 112,400 Q128,392 142,398 Q140,380 156,376 Q170,398 156,412 Z")]
    b.append(wash(col, [ellipse(290, 400, 96, 52)] + tail + claws, d=0.75, edge=1.0, wob=0.35, gran=0.1))
    b.append(wash("#d97a5f", [sting], d=0.7, wob=0.2))
    b.append(ink("#d97a5f", [path("M300,352 Q306,400 300,448 M340,358 Q346,400 340,444")], d=0.4, w=3, wob=0.3))
    b += face_kit(242, 384, sc=0.75, cheek_dx=32)
    b.append(wash("#e05a6a", [heart(470, 180, 0.9)], d=0.6, wob=0.2))
    return svg(600, 600, "".join(b))


# ======================================================================= January
def jan_swim():
    b = []
    face = ellipse(300, 290, 56, 58)
    arm = [stroke("M168,370 Q160,320 150,280", 20), circle(148, 266, 15)]
    b.append(reserve([face] + arm))
    b.append(wash("#cfeef0", [ellipse(300, 300, 222, 214)], d=0.34, soft=0.55))
    b.append(wash("#f6e3a8", [circle(470, 150, 40)], d=0.6, soft=0.1))
    sea = path("M82,330 " + " ".join(f"q{18},-14 {36},0" for _ in range(12)) + " L514,330 Q500,470 300,512 Q100,470 82,330 Z")
    b.append(wash("#4fb3bd", [sea], d=0.7, edge=1.0, wob=0.35, extra='keepout="1"'))
    b.append(wash(SKIN, [face] + arm, d=0.7, edge=0.9, wob=0.3, gran=0.1))
    hair = path("M244,292 Q236,226 300,222 Q364,226 356,292 Q340,250 300,252 Q262,252 244,292 Z")
    pony = path("M350,250 Q392,236 420,262 Q436,282 428,312 Q416,292 396,284 Q374,276 352,276 Z")
    b.append(wash(PONY, [hair, pony], d=0.75, edge=1.0, wob=0.3))
    b.append(wash("#8fd3d8", [path("M246,334 Q300,352 354,334 Q300,322 246,334 Z")], d=0.5, soft=0.2))
    b += face_kit(300, 280, sc=0.9, cheek_dx=34)
    b.append(ink("#2f8f98", [path("M200,360 q20,-10 40,0 M360,360 q20,-10 40,0 M150,420 q20,-10 40,0 q20,-10 40,0 "
                                  "M340,440 q20,-10 40,0 q20,-10 40,0")], d=0.5, w=3, wob=0.3))
    b.append(wash("#9fdde2", [circle(190, 300, 6), circle(410, 320, 5), circle(214, 316, 4)], d=0.6, wob=0.2))
    return svg(600, 600, "".join(b))


def jan_raccoon():
    b = backdrop(LILAC, 300, 300, 225, [(MINT, 130, 450, 50)])
    b.append(shadow(300, 478, 120))
    GR, DK = "#9aa0aa", "#4a4d57"
    head = ellipse(300, 222, 84, 68)
    ears = [path("M226,190 Q218,138 252,150 Q262,166 258,180 Z"), path("M374,190 Q382,138 348,150 Q338,166 342,180 Z")]
    body = path("M232,456 Q220,336 272,292 L328,292 Q380,336 368,456 Q300,474 232,456 Z")
    belly = ellipse(300, 392, 46, 58)
    muzzle = path("M262,250 Q300,232 338,250 Q336,282 300,290 Q264,282 262,250 Z")
    whites = [circle(270, 224, 12), circle(330, 224, 12)]
    brows = [ellipse(268, 192, 18, 7, rot=-10), ellipse(332, 192, 18, 7, rot=10)]
    b.append(reserve([belly, muzzle] + whites + brows))
    tail_pts = [(372, 430), (402, 410), (428, 384), (448, 352), (460, 318), (464, 284)]
    tail = [circle(x, y, 26 - i * 1.5) for i, (x, y) in enumerate(tail_pts)]
    b.append(wash(GR, [head, body] + ears + tail, d=0.72, edge=1.0, wob=0.35, gran=0.12, extra='keepout="1"'))
    b.append(wash(DK, [circle(x, y, 26 - i * 1.5) for i, (x, y) in enumerate(tail_pts) if i % 2 == 1] +
                  [path("M232,206 Q270,196 300,214 Q330,196 368,206 Q372,246 336,248 Q312,246 300,232 Q288,246 264,248 Q228,246 232,206 Z")],
                  d=0.8, wob=0.3, extra='keepout="1"'))
    b.append(wash("#efe8f0", [belly, muzzle], d=0.25, edge=1.3, wob=0.3))
    b.append(wash("#e7a2a6", [ellipse(238, 166, 9, 12, rot=-20), ellipse(362, 166, 9, 12, rot=20)], d=0.5, wob=0.2))
    b.append(dot_eye(272, 226, r=6))
    b.append(dot_eye(332, 226, r=6))
    b.append(wash("#2a1f1c", [path("M288,252 Q300,244 312,252 Q310,264 300,266 Q290,264 288,252 Z")], d=0.9, wob=0.1, extra='dry="0"'))
    b.append(wash(BLUSH, [ellipse(254, 262, 10, 7), ellipse(346, 262, 10, 7)], d=0.5, soft=0.5))
    b.append(solid(ink(INKC, [path("M300,266 L300,272 M288,272 Q294,280 300,272 Q306,280 312,272")], d=0.8, w=2.5, wob=0.06)))
    b.append(wash(DK, [stroke("M260,320 Q262,350 286,362", 18), stroke("M340,320 Q338,350 314,362", 18),
                       ellipse(266, 462, 24, 12), ellipse(334, 462, 24, 12)], d=0.75, wob=0.3))
    b.append(wash("#d9a35a", [circle(300, 360, 22)], d=0.8, wob=0.25))
    b.append(wash("#6b4226", [circle(292, 354, 3.5), circle(308, 362, 3.5), circle(298, 370, 3)], d=0.85, wob=0.1, extra='dry="0"'))
    b.append(wash("#d9a35a", [circle(196, 470, 5), circle(214, 476, 4)], d=0.7, wob=0.1))
    return svg(600, 600, "".join(b))


def jan_rummikub():
    b = backdrop(BUTTER, 300, 300, 225, [(SKY, 470, 150, 50)])
    b.append(shadow(300, 478, 200, 14))
    tiles = [(118, "7", "#d0342c"), (192, "8", "#3d5a9e"), (266, "9", "#e08a1e"), (340, "10", "#2a2a2a"), (414, "11", "#d0342c")]
    tshapes = [path(f"M{x},{262} Q{x},{252} {x + 10},{252} L{x + 58},{252} Q{x + 68},{252} {x + 68},{262} L{x + 68},{350} "
                    f"L{x},{350} Z") for x, _, _ in tiles]
    b.append(wash("#efe2c4", tshapes, d=0.55, edge=1.6, wob=0.25))
    b.append(ink("#bfa57a", tshapes, d=0.5, w=2.5, wob=0.2))
    for x, n, c in tiles:
        b.append(fill_text(c, x + 34, 320, n, 64 if len(n) == 1 else 54))
        b.append(wash(c, [circle(x + 34, 334, 4)], d=0.7, wob=0.1, extra='dry="0"'))
    b.append(wash("#c98f55", [path("M96,352 L504,352 Q516,352 512,366 L500,404 Q496,414 484,414 L116,414 Q104,414 100,404 L88,366 "
                                   "Q84,352 96,352 Z")], d=0.78, edge=1.0, wob=0.3))
    b.append(wash("#a26a38", [path("M104,396 L496,396 L492,410 L108,410 Z")], d=0.4, soft=0.2))
    flat = [path("M196,440 L262,430 L272,470 L204,480 Z"), path("M330,436 L394,442 L390,482 L324,476 Z")]
    b.append(wash("#efe2c4", flat, d=0.55, edge=1.6, wob=0.25))
    b.append(ink("#bfa57a", flat, d=0.5, w=2.5, wob=0.2))
    b.append(fill_text("#3d5a9e", 237, 472, "3", 44))
    b.append(wash("#d0342c", [circle(358, 456, 13)], d=0.6, wob=0.2))
    b.append(dot_eye(353, 454, r=2.2))
    b.append(dot_eye(363, 454, r=2.2))
    b.append(smile(358, 461, w=5, h=4, sw=2))
    return svg(600, 600, "".join(b))


def jan_jtrain():
    b = []
    car = path("M96,262 Q96,226 136,224 L464,224 Q504,226 504,262 L504,410 Q504,424 490,424 L110,424 Q96,424 96,410 Z")
    wins = [path(f"M{x},258 Q{x},250 {x + 8},250 L{x + 62},250 Q{x + 70},250 {x + 70},258 L{x + 70},306 L{x},306 Z")
            for x in (120, 204, 390)]
    door = path("M292,252 L368,252 L368,404 L292,404 Z")
    doorwins = [path("M300,262 L326,262 L326,320 L300,320 Z"), path("M334,262 L360,262 L360,320 L334,320 Z")]
    bullet_j = text(450, 382, "J", 44, family="DejaVu Sans", weight="bold")
    b.append(reserve(wins + doorwins + [bullet_j]))
    b.append(wash(SKY, [ellipse(300, 300, 225, 216)], d=0.34, soft=0.55, extra='keepout="1"'))
    b.append(shadow(300, 470, 210, 12))
    b.append(wash("#c6ced9", [car], d=0.6, edge=1.1, wob=0.35, extra='keepout="1"'))
    b.append(wash("#aab4c4", [door], d=0.4, wob=0.25, extra='keepout="1"'))
    b.append(wash("#bcd6ea", wins + doorwins, d=0.45, wob=0.25))
    b.append(wash("#f6e3a8", [path("M128,296 L182,262 L188,262 L134,300 Z"), path("M212,296 L266,262 L272,262 L218,300 Z")], d=0.5, soft=0.1))
    b.append(wash("#e07a3a", [path("M98,322 L502,322 L502,336 L98,336 Z")], d=0.7, wob=0.25))
    b.append(wash("#9a6534", [circle(450, 366, 30)], d=0.85, wob=0.2, extra='keepout="1" dry="0"'))
    b.append(wash("#5c6474", [circle(156, 432, 18), circle(206, 432, 18), circle(394, 432, 18), circle(444, 432, 18)], d=0.8, wob=0.2))
    b.append(ink("#7d8595", [path("M80,452 L520,452")], d=0.6, w=4, wob=0.2))
    b.append(ink(SOFTINK, [path("M40,280 L76,280 M30,320 L72,320 M44,360 L78,360")], d=0.5, w=3, wob=0.5))
    b.append(ink("#7d8595", [path("M300,230 L300,224 M240,224 L250,206 L320,206 L330,224")], d=0.5, w=3, wob=0.2))
    return svg(600, 600, "".join(b))


SHOE_UP = ("M130,396 L132,302 Q134,280 158,280 L204,282 Q222,302 248,302 Q264,302 270,288 L300,318 "
           "Q332,336 384,344 Q444,354 458,384 L460,396 Z")
SHOE_SOLE = "M116,390 L468,390 Q478,420 452,430 L134,430 Q110,426 116,390 Z"


def _T(d, dx, dy, sc):
    return f'<g transform="translate({dx},{dy}) scale({sc})">{d}</g>'


def _shoe(dx, dy, sc, upper, accent, keep=False):
    k = 'keepout="1"' if keep else ""
    out = [wash(upper, [_T(path(SHOE_UP), dx, dy, sc)], d=0.75, edge=1.0, wob=0.35, extra=k)]
    out.append(wash("#c3c9d6", [_T(path(SHOE_SOLE), dx, dy, sc)], d=0.4, edge=1.6, wob=0.3, extra=k))
    out.append(wash(accent, [_T(path("M150,380 Q240,330 330,356 Q400,372 452,380 L454,390 L150,392 Z"), dx, dy, sc)],
                    d=0.7, wob=0.25, extra=k))
    out.append(wash("#f2eee6", [_T(path("M240,300 Q246,262 272,266 L280,296 Z"), dx, dy, sc)], d=0.45, wob=0.2, extra=k))
    out.append(wash(accent, [_T(path("M132,300 Q132,268 150,262 L156,300 Z"), dx, dy, sc)], d=0.7, wob=0.2, extra=k))
    out.append(solid(ink("#4a3a33", [_T(path("M272,300 L286,318 M290,306 L300,326 M262,312 Q284,300 306,312 "
                                             "M278,322 Q298,312 318,330"), dx, dy, sc)], d=0.6, w=3 / sc, wob=0.1)))
    return out


def jan_sneakers():
    b = backdrop(PEACH, 300, 300, 225, [(SKY, 130, 460, 50)])
    b.append(shadow(300, 470, 190, 12))
    b.append(reserve([_T(path(SHOE_UP), -20, 60, 0.82), _T(path(SHOE_SOLE), -20, 60, 0.82)]))
    b += _shoe(150, -10, 0.78, "#5fa8a0", "#f2c14e", keep=True)
    b += _shoe(-20, 60, 0.82, "#ee7a5f", "#f6e3a8")
    b.append(ink(SOFTINK, [path("M48,330 L84,334 M40,370 L80,372")], d=0.5, w=3, wob=0.5))
    return svg(600, 600, "".join(b))


# ======================================================================= February
def feb_aurora():
    b = []
    sky = path("M104,400 A220,220 0 1,1 496,400 L450,318 L410,356 L320,246 L238,346 L192,298 Z")
    mtn = path("M104,400 L192,298 L238,346 L320,246 L410,356 L450,318 L496,400 Z")
    caps = [path("M192,298 L174,320 L188,316 L198,328 L210,318 Z"), path("M320,246 L294,278 L310,272 L322,286 L336,274 L350,282 Z"),
            path("M450,318 L436,334 L448,332 L458,340 L462,330 Z")]
    g1 = path("M118,262 Q200,180 300,224 Q400,268 488,196 L492,236 Q400,312 300,266 Q200,222 120,300 Z")
    g2 = path("M150,176 Q240,118 330,154 Q420,190 466,140 L468,166 Q420,220 330,182 Q240,146 150,200 Z")
    stars = [circle(x, y, r) for x, y, r in ((200, 140, 3), (390, 120, 2.5), (300, 110, 2), (450, 250, 2.5), (160, 230, 2),
                                             (250, 190, 2), (420, 210, 2), (350, 205, 2.2))]
    cabin = path("M352,412 L376,388 L400,412 L400,446 L352,446 Z")
    b.append(reserve([g1, g2, cabin] + stars + caps))
    b.append(wash("#3f568a", [sky], d=0.82, edge=0.9, wob=0.35, gran=0.15, extra='keepout="1"'))
    b.append(wash("#7fdcae", [g1], d=0.55, wob=0.4, soft=0.15))
    b.append(wash("#f19ac0", [g2], d=0.45, wob=0.4, soft=0.15))
    b.append(ink("#6fcf9e", [path("M170,262 L176,232 M220,240 L224,206 M270,234 L272,200 M330,240 L330,212 M390,250 L392,222")],
                 d=0.35, w=4, wob=0.4))
    b.append(wash("#8fa3c8", [mtn], d=0.6, edge=1.0, wob=0.3, extra='keepout="1"'))
    b.append(wash("#dfe8f3", [path("M104,400 L496,400 Q490,470 300,506 Q110,470 104,400 Z")], d=0.5, soft=0.2, extra='keepout="1"'))
    b.append(wash("#a5603e", [path("M356,414 L396,414 L396,446 L356,446 Z")], d=0.75, wob=0.2))
    b.append(wash("#6f3f2a", [path("M348,414 L376,386 L404,414 L398,416 L376,394 L354,416 Z")], d=0.75, wob=0.2))
    b.append(wash("#f5c84a", [path("M366,424 L380,424 L380,436 L366,436 Z")], d=0.85, wob=0.1, extra='dry="0"'))
    b.append(wash("#f6e3a8", [ellipse(373, 430, 20, 14)], d=0.3, soft=0.5))
    b.append(ink("#9fb2cf", [path("M140,460 q30,-8 60,0 M260,470 q30,-8 60,0 M420,456 q24,-6 48,0")], d=0.5, w=3, wob=0.4))
    return svg(600, 600, "".join(b))


def feb_horse():
    b = backdrop(MINT, 300, 300, 225, [(PEACH, 480, 140, 50)])
    b.append(shadow(320, 484, 170, 14))
    BODY, MANE = "#c08356", "#f1d79a"
    mane = path("M188,206 Q214,168 250,178 Q286,190 296,232 Q306,272 312,306 Q298,320 284,306 Q282,276 270,256 "
                "Q256,240 236,228 Q214,222 196,226 Z")
    forelock = path("M194,212 Q178,232 186,254 Q200,244 210,222 Z")
    tail = path("M432,334 Q470,330 482,372 Q492,420 470,460 Q456,440 452,410 Q440,440 424,446 Q432,404 424,360 Z")
    b.append(reserve([mane, forelock, tail]))
    parts = [ellipse(330, 364, 118, 66), path("M206,322 Q192,262 206,220 L270,232 Q282,294 304,330 Z"),
             ellipse(198, 250, 52, 40, rot=-28), ellipse(166, 282, 34, 28, rot=-10),
             path("M210,206 Q206,180 222,174 Q232,190 230,210 Z"), path("M234,212 Q236,186 252,184 Q258,202 250,220 Z"),
             stroke("M246,400 L242,468", 32), stroke("M290,404 L292,468", 30), stroke("M380,404 L384,468", 30),
             stroke("M420,396 L424,466", 32)]
    b.append(wash(BODY, parts, d=0.72, edge=1.0, wob=0.35, gran=0.12, extra='keepout="1"'))
    b.append(wash("#e7c49a", [ellipse(162, 290, 26, 18, rot=-10)], d=0.5, soft=0.3))
    b.append(wash(MANE, [mane, forelock, tail], d=0.75, edge=1.0, wob=0.4))
    b.append(ink("#cfa85e", [path("M220,196 Q250,200 270,230 M232,214 Q262,224 280,262 M432,350 Q456,392 462,436")], d=0.5, w=3, wob=0.4))
    b.append(wash("#5a4030", [ellipse(242, 472, 20, 9), ellipse(292, 472, 19, 9), ellipse(384, 472, 19, 9), ellipse(424, 470, 20, 9)],
                  d=0.8, wob=0.2))
    b.append(dot_eye(200, 246, r=7))
    b.append(wash(BLUSH, [ellipse(188, 274, 12, 8)], d=0.5, soft=0.5))
    b.append(ink(INKC, [path("M146,282 q4,-4 8,0")], d=0.7, w=3, wob=0.1))
    b.append(smile(156, 300, w=10, h=7))
    return svg(600, 600, "".join(b))


def feb_icecave():
    b = backdrop(SKY, 300, 300, 225)
    b.append(shadow(300, 488, 200, 14, d=0.25))
    arch = path("M96,480 Q92,160 300,128 Q508,160 504,480 L404,480 Q404,292 300,276 Q196,292 196,480 Z")
    b.append(wash("#5fa3d4", [arch], d=0.8, edge=1.0, wob=0.4, gran=0.15))
    b.append(wash("#3f7fb8", [path("M120,470 Q118,200 300,160 Q482,200 480,470 L460,470 Q458,220 300,186 Q142,220 140,470 Z")],
                  d=0.35, soft=0.15))
    b.append(ink("#a9d6f0", [path("M110,420 Q112,230 300,150 M150,460 Q150,280 300,210 Q450,280 450,460 M490,420 Q488,230 300,150")],
                 d=0.7, w=6, wob=0.4))
    b.append(wash("#5fa3d4", [path(f"M{x},{y} l10,0 l-5,{h} Z") for x, y, h in
                              ((210, 330, 26), (232, 304, 22), (262, 288, 30), (300, 282, 22), (330, 288, 28), (360, 300, 22),
                               (382, 326, 26))], d=0.7, wob=0.2))
    b.append(wash("#eaf4fa", [path("M196,480 Q196,292 300,276 Q404,292 404,480 Z")], d=0.3, soft=0.3))
    b.append(wash("#e9edf3", [ellipse(300, 484, 210, 18)], d=0.3, soft=0.3))
    for x, coat, hat in ((282, "#e0574a", "#f2c14e"), (318, "#34415c", "#7fb6a0")):
        b.append(wash(coat, [path(f"M{x - 11},{474} Q{x - 12},{448} {x},{444} Q{x + 12},{448} {x + 11},{474} Z")], d=0.8, wob=0.2))
        b.append(wash(SKIN, [circle(x, 434, 9)], d=0.7, wob=0.15))
        b.append(wash(hat, [path(f"M{x - 10},{432} Q{x},{414} {x + 10},{432} Z")], d=0.85, wob=0.15))
    b.append(wash("#e05a6a", [heart(300, 404, 0.45)], d=0.7, wob=0.15))
    return svg(600, 600, "".join(b))


def feb_curling():
    b = backdrop("#dfeaf5", 300, 300, 225, [(ROSE, 120, 150, 45)])
    b.append(wash("#e6eef7", [ellipse(300, 400, 220, 110)], d=0.35, soft=0.3))
    b.append(wash("#6f9fd6", [ring(340, 230, 120, 34, 84, 24)], d=0.6, wob=0.3))
    b.append(wash("#e0574a", [ring(340, 230, 54, 15, 22, 6)], d=0.65, wob=0.3))
    b.append(shadow(230, 452, 100, 14))
    stone = path("M136,410 Q136,362 230,356 Q324,362 324,410 Q324,450 230,456 Q136,450 136,410 Z")
    b.append(wash("#8a909c", [stone], d=0.75, edge=1.0, wob=0.35, gran=0.3))
    b.append(wash("#c7ccd6", [ellipse(230, 372, 84, 18)], d=0.5, wob=0.25))
    b.append(wash("#5d6370", [path("M136,412 Q230,428 324,412 L324,422 Q230,440 136,422 Z")], d=0.5, wob=0.25))
    b.append(wash("#d0342c", [path("M196,378 L196,350 Q198,334 216,334 L284,334 Q298,334 298,346 L298,354 L216,354 L216,378 Z")],
                  d=0.85, wob=0.2))
    b.append(wash("#b58a5a", [stroke("M486,130 L420,420", 10)], d=0.7, wob=0.2))
    b.append(wash(NAVY, [ellipse(414, 432, 52, 16, rot=-6)], d=0.82, wob=0.25))
    b.append(wash("#8a909c", [path("M462,126 L462,198")], d=0.0))
    b.append(ink("#8a909c", [path("M150,190 L150,120")], d=0.7, w=3, wob=0.1))
    b.append(wash("#d0342c", [path("M152,122 L200,122 L200,128 L152,128 Z M152,134 L200,134 L200,140 L152,140 Z M152,146 L200,146 L200,152 L152,152 Z")],
                  d=0.75, wob=0.1))
    b.append(wash("#3d5a9e", [path("M152,120 L172,120 L172,140 L152,140 Z")], d=0.8, wob=0.1))
    b.append(ink("#b7c7da", [path("M80,470 q30,-6 60,0 M380,500 q30,-6 60,0 M110,330 q20,-4 40,0")], d=0.5, w=3, wob=0.4))
    return svg(600, 600, "".join(b))


def feb_cheesecake():
    b = backdrop(ROSE, 300, 300, 225, [(BUTTER, 480, 160, 45)])
    b.append(wash("#c7d6e6", [ellipse(310, 418, 210, 62)], d=0.45, edge=1.1, wob=0.3))
    top = path("M126,342 L420,262 Q474,278 484,330 Z")
    side = path("M126,342 L484,330 L484,396 L126,410 Z")
    b.append(wash("#f8ebcc", [top], d=0.6, wob=0.3, edge=1.2))
    b.append(wash("#f1d7a6", [side], d=0.65, wob=0.3, edge=1.0))
    b.append(wash("#d39a55", [path("M126,396 L484,384 L484,404 Q480,412 470,412 L136,422 Q124,420 126,410 Z")], d=0.8, wob=0.3))
    b.append(wash("#b8303f", [path("M300,300 Q380,280 440,272 Q470,284 480,322 L470,330 Q466,352 458,334 L420,334 Q414,358 406,336 "
                                   "L350,338 Q344,368 336,340 L300,340 Q240,330 300,300 Z")], d=0.75, wob=0.3))
    b.append(wash("#d64560", [circle(360, 296, 16), circle(396, 290, 15), circle(430, 296, 14)], d=0.8, wob=0.2))
    b.append(ink("#a8303f", [path("M354,290 l3,3 M364,300 l3,3 M392,286 l3,3 M400,296 l3,3 M426,292 l3,3")], d=0.6, w=2.5, wob=0.1))
    b.append(wash("#4a5a9e", [circle(330, 312, 10), circle(452, 306, 9)], d=0.8, wob=0.15))
    b.append(wash("#7fb06a", [ellipse(410, 270, 14, 6, rot=-30), ellipse(424, 266, 14, 6, rot=30)], d=0.75, wob=0.2))
    return svg(600, 600, "".join(b))


# ======================================================================= March
def mar_sushiboat():
    b = backdrop(PEACH, 300, 300, 225, [(MINT, 120, 160, 50)])
    b.append(shadow(300, 440, 210, 14))
    rice = [ellipse(186, 268, 38, 18), ellipse(262, 262, 38, 18)]
    rolls = [ellipse(338, 266, 24, 18), ellipse(390, 264, 24, 18)]
    b.append(reserve(rice + rolls))
    hull = path("M82,348 Q112,300 150,300 L452,300 Q496,296 528,240 Q526,334 470,404 L156,404 Q104,398 82,348 Z")
    b.append(wash("#c99a62", [hull], d=0.75, edge=1.0, wob=0.35, extra='keepout="1"'))
    b.append(wash("#e3bf86", [path("M142,302 L452,302 Q470,284 442,274 L166,274 Q128,282 142,302 Z")], d=0.6, wob=0.3, extra='keepout="1"'))
    b.append(ink("#9a6a3a", [path("M110,340 L490,340 M130,372 L474,372 M520,254 Q500,300 470,330")], d=0.4, w=3, wob=0.3))
    b.append(wash("#f3efe6", rice + rolls, d=0.3, edge=1.6, wob=0.25))
    b.append(wash("#f4906a", [path("M146,262 Q186,236 226,258 Q220,270 186,270 Q152,270 146,262 Z")], d=0.8, wob=0.25))
    b.append(ink("#fbd3c0", [path("M168,254 l8,10 M186,250 l8,12 M204,252 l8,10")], d=0.8, w=3, wob=0.1))
    b.append(wash("#d6485a", [path("M222,256 Q262,230 302,252 Q296,264 262,264 Q228,264 222,256 Z")], d=0.8, wob=0.25))
    b.append(wash("#2e3a33", [ring(338, 266, 24, 18, 17, 12), ring(390, 264, 24, 18, 17, 12)], d=0.85, wob=0.15, extra='dry="0"'))
    b.append(wash("#f29a3a", [ellipse(338, 266, 6, 5)], d=0.8, wob=0.1))
    b.append(wash("#7fb06a", [ellipse(390, 264, 6, 5)], d=0.8, wob=0.1))
    b.append(wash("#7fb06a", [path("M418,276 Q440,230 470,250 Q452,270 418,276 Z")], d=0.75, wob=0.2))
    b.append(wash("#a6c86a", [circle(436, 284, 8)], d=0.7, wob=0.2))
    b.append(wash("#f3a6a0", [ellipse(470, 286, 12, 6)], d=0.6, wob=0.2))
    return svg(600, 600, "".join(b))


def mar_sketchbook():
    b = backdrop(BUTTER, 300, 290, 225, [(ROSE, 470, 450, 45)])
    b.append(shadow(300, 470, 200, 12))
    lp = path("M112,222 Q200,204 296,234 L296,440 Q200,414 112,432 Z")
    rp = path("M488,222 Q400,204 304,234 L304,440 Q400,414 488,432 Z")
    b.append(reserve([lp, rp]))
    b.append(wash("#4f7f86", [path("M96,230 Q200,206 300,240 Q400,206 504,230 L504,446 Q400,428 300,456 Q200,428 96,446 Z")],
                  d=0.8, edge=1.0, wob=0.3, extra='keepout="1"'))
    b.append(wash("#f5efe2", [lp, rp], d=0.35, edge=1.5, wob=0.25))
    b.append(wash("#c8b9a0", [ellipse(300, 336, 10, 100)], d=0.35, soft=0.4))
    b.append(ink("#9a9aa3", [path("M140,262 L260,272 M140,290 L270,298 M140,318 L250,324 M140,346 L268,352 M140,374 L230,378")],
                 d=0.5, w=2.5, wob=0.5))
    b.append(wash("#9fc7e6", [ellipse(400, 286, 54, 30)], d=0.5, soft=0.3))
    b.append(wash("#f19a9a", [circle(390, 300, 14), circle(414, 292, 12)], d=0.7, wob=0.3))
    b.append(wash("#8fbf5a", [path("M350,398 Q380,354 400,330 Q412,354 450,398 Z")], d=0.6, wob=0.3))
    b.append(ink("#6f6f78", [path("M350,398 Q380,354 400,330 Q412,354 450,398 M392,312 L400,330 M414,304 L408,326 M340,400 L460,400")],
                 d=0.55, w=2.5, wob=0.4))
    pencil = path("M140,486 L440,474 L440,496 L140,508 Z")
    b.append(wash("#f2c14e", [pencil], d=0.8, wob=0.2))
    b.append(wash("#f0a3a3", [path("M118,488 L140,486 L140,508 L118,509 Q110,498 118,488 Z")], d=0.75, wob=0.2))
    b.append(wash("#e9c9a0", [path("M440,474 L480,484 L440,496 Z")], d=0.7, wob=0.2))
    b.append(wash("#3a3a42", [path("M466,480 L480,484 L466,488 Z")], d=0.85, wob=0.1))
    return svg(600, 600, "".join(b))


def mar_plane():
    b = []
    fus = path("M118,300 Q116,268 160,264 L418,260 Q478,260 500,290 Q500,312 468,318 L160,322 Q118,322 118,300 Z")
    clouds = [cloud(160, 438, 1.1), cloud(440, 190, 0.9), cloud(460, 440, 0.8)]
    b.append(reserve([fus] + clouds))
    b.append(wash(SKY, [ellipse(300, 300, 225, 216)], d=0.45, soft=0.5, extra='keepout="1"'))
    b.append(wash("#c9d7e8", [path("M90,438 Q160,452 236,438 L236,430 L90,430 Z"), path("M376,190 Q440,204 506,190 L506,182 L376,182 Z"),
                              path("M404,440 Q460,452 518,440 L518,432 L404,432 Z")], d=0.5, soft=0.3))
    b.append(ink("#d8e4ef", [path("M40,276 L110,282 M50,300 L112,302")], d=0.6, w=5, wob=0.3))
    b.append(wash("#eef2f6", [fus], d=0.5, edge=1.5, wob=0.3))
    b.append(wash("#ee7a5f", [path("M138,270 L106,196 Q108,186 122,190 L200,264 Z"), path("M150,302 L490,298 L484,308 L156,312 Z")],
                  d=0.78, wob=0.25))
    b.append(wash("#8ca3c4", [path("M266,306 L330,306 L246,388 L218,388 Z"), path("M128,276 L96,262 L104,256 L150,268 Z")], d=0.75, wob=0.25))
    b.append(wash("#9aa5b5", [ellipse(284, 330, 28, 11)], d=0.7, wob=0.2))
    b.append(wash("#5d7fa8", [circle(x, 284, 6) for x in range(200, 420, 24)] +
                  [path("M452,272 Q474,272 488,288 L456,288 Z")], d=0.8, wob=0.1, extra='dry="0"'))
    b.append(ink("#9aa5b5", [path("M120,302 Q116,268 160,264 L418,260 Q478,260 500,290 Q500,312 468,318 L160,322 Q118,322 120,302")],
                 d=0.4, w=2.5, wob=0.3))
    b.append(wash("#f6e3a8", [circle(150, 160, 34)], d=0.6, soft=0.1))
    return svg(600, 600, "".join(b))


def mar_tulips():
    b = backdrop(MINT, 300, 300, 225, [(ROSE, 120, 450, 45)])
    b.append(shadow(300, 520, 70, 10))
    blooms = [(220, 210, "#ef7f9a", -14), (296, 176, "#e0574a", 0), (370, 206, "#f2c14e", 12), (258, 252, "#a77fcf", -6),
              (338, 248, "#f29a5a", 8)]
    stems = [stroke(f"M{x},{y} Q{(x + 300) / 2},{(y + 300) / 2 + 10} {300 + (x - 300) * 0.3},300", 7) for x, y, _, _ in blooms]
    lv = [leaf(204, 262, 120, 34, rot=-36), leaf(398, 262, 120, 34, rot=38)]
    b.append(wash("#6f9f55", stems + lv, d=0.75, wob=0.3))
    for x, y, c, r in blooms:
        cup = path(f"M{x - 24},{y} Q{x - 28},{y - 42} {x - 10},{y - 48} L{x},{y - 32} L{x + 10},{y - 48} "
                   f"Q{x + 28},{y - 42} {x + 24},{y} Q{x},{y + 18} {x - 24},{y} Z",
                   f'transform="rotate({r} {x} {y})"')
        b.append(wash(c, [cup], d=0.8, edge=1.1, wob=0.3))
    cone = path("M176,296 L424,296 L316,520 L284,520 Z")
    b.append(wash("#d9b98a", [cone], d=0.7, edge=1.0, wob=0.35))
    b.append(wash("#c49a62", [path("M300,296 L424,296 L316,520 Z")], d=0.3, soft=0.1))
    b.append(ink("#a06a3a", [path("M254,380 Q300,396 346,380 M262,388 Q250,412 238,418 M338,388 Q352,410 366,414")], d=0.7, w=3.5, wob=0.2))
    return svg(600, 600, "".join(b))


def mar_spa():
    b = backdrop(MINT, 300, 300, 225, [(PEACH, 470, 150, 45)])
    b.append(shadow(300, 482, 150, 14))
    b.append(wash("#b58a5a", [stroke("M340,316 L448,178", 12)], d=0.75, wob=0.2))
    bucket = path("M206,316 L394,316 L372,468 Q300,486 228,468 Z")
    b.append(wash("#c4935a", [bucket], d=0.75, edge=1.0, wob=0.35))
    b.append(ink("#9a6a3a", [path("M246,326 L254,474 M284,328 L288,480 M318,328 L314,480 M354,326 L346,474")], d=0.4, w=2.5, wob=0.3))
    b.append(wash("#7c8088", [path("M212,350 Q300,364 388,350 L386,364 Q300,378 214,364 Z"),
                              path("M222,436 Q300,450 378,436 L376,450 Q300,464 224,450 Z")], d=0.7, wob=0.25))
    b.append(wash("#8fbfcf", [ellipse(300, 318, 92, 18)], d=0.65, wob=0.25))
    b.append(wash("#7c5a3a", [ellipse(300, 318, 96, 21)], d=0.0))
    b.append(ink("#9a6a3a", [path("M204,318 a96,20 0 1,0 192,0 a96,20 0 1,0 -192,0")], d=0.6, w=4, wob=0.2))
    b.append(ink(SOFTINK, [path("M250,292 Q232,262 252,236 Q272,210 254,180"), path("M300,290 Q282,256 302,228 Q322,200 304,166"),
                           path("M350,292 Q332,262 352,236 Q372,210 354,180")], d=0.45, w=3.5, wob=0.5))
    sprig = [(130, 470), (150, 450), (168, 432), (186, 416), (204, 402)]
    b.append(ink("#7a8f6a", [path("M118,486 Q160,440 214,396")], d=0.6, w=3, wob=0.2))
    leaves_ = []
    for i, (x, y) in enumerate(sprig):
        leaves_.append(circle(x - 12, y - 12, 13 - i))
        leaves_.append(circle(x + 12, y + 10, 13 - i))
    b.append(wash("#8fb39a", leaves_, d=0.7, wob=0.25))
    return svg(600, 600, "".join(b))


PIECES = {k: v for k, v in globals().items() if k[:4] in ("dec_", "jan_", "feb_", "mar_") and callable(v)}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "png"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(PIECES[name]())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), 700, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
