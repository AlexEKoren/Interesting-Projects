"""Storybook-style illustrations: soft pastel backdrops, rounded shapes, dot eyes.

Run from niki-book/:  python3 art/storybook.py [piece ...]
Personal strings (e.g. a race bib) are read from art/private.json, which stays local.
"""
import json
import math
import os
import sys
import zlib

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from svgkit import svg, wash, ink, path, ellipse, circle, maple, maple_veins  # noqa
import watercolor

HERE = os.path.dirname(os.path.abspath(__file__))
try:
    PRIVATE = json.load(open(os.path.join(HERE, "private.json")))
except FileNotFoundError:
    PRIVATE = {}

SKIN, SKIN_SH, BLUSH = "#f3c6a5", "#c98b6a", "#ee8b82"
NAVY, RED = "#34415c", "#d0342c"
CAP, PONY, HAIR = "#2e3442", "#c8955a", "#9a6a44"
GINGER = "#d9783a"
SHOE, SHOE_D = "#c3c9d6", "#8790a3"
CHOC, CHOC_L = "#5f3626", "#8a5a40"
INKC, SOFTINK = "#3a2b25", "#b98d74"
PEACH, MINT, SKY, BUTTER, ROSE = "#f7d6b8", "#cfe5da", "#cfdff0", "#f6e3a8", "#f6cfd2"


def stroke(d, w):
    return f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def text(x, y, s, size, family="Caveat SemiBold", weight="normal"):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{family}" font-weight="{weight}" '
            f'font-size="{size}" stroke="none" fill="#000">{s}</text>')


def solid(layer):
    return layer.replace("<g ", '<g solid="1" ', 1)


def backdrop(color, cx, cy, r, extra=()):
    out = [wash(color, [ellipse(cx, cy, r, r * 0.96)], d=0.34, soft=0.55)]
    for c, x, y, rr in extra:
        out.append(wash(c, [ellipse(x, y, rr, rr * 0.85)], d=0.25, soft=0.6))
    return out


def face_kit(cx, cy, sc=1.0, smile=1.0, blush=True, cheek_dx=36):
    """Dot eyes with catchlights, rosy cheeks, a small closed smile."""
    ex, ey, rx, ry = 21 * sc, 4 * sc, 5 * sc, 7 * sc
    eye = lambda x: path(f"M{x-rx},{cy+ey} a{rx},{ry} 0 1,0 {2*rx},0 a{rx},{ry} 0 1,0 {-2*rx},0 Z "
                         f"M{x},{cy+ey-3*sc} a{1.8*sc},{1.8*sc} 0 1,1 {3.6*sc},0 a{1.8*sc},{1.8*sc} 0 1,1 {-3.6*sc},0 Z",
                         'fill-rule="evenodd"')
    out = []
    if blush:
        out.append(wash(BLUSH, [ellipse(cx - cheek_dx * sc, cy + 26 * sc, 12 * sc, 8 * sc),
                                ellipse(cx + cheek_dx * sc, cy + 26 * sc, 12 * sc, 8 * sc)], d=0.5, soft=0.5))
    out.append(wash("#2a1f1c", [eye(cx - ex), eye(cx + ex)], d=1.0, wob=0.06, edge=0.3, extra='dry="0"'))
    w = 13 * sc * smile
    out.append(solid(ink(INKC, [path(f"M{cx-w},{cy+33*sc} Q{cx},{cy+(33+12*smile)*sc} {cx+w},{cy+33*sc}")],
                         d=0.8, w=3 * sc, wob=0.06)))
    return out


# ======================================================================= Niki running
def niki_run():
    b = backdrop(PEACH, 300, 360, 235, [(SKY, 470, 250, 70), (SKY, 140, 520, 60)])
    b.append(wash("#9aa3b8", [ellipse(296, 690, 112, 13)], d=0.4, soft=0.4))
    face = ellipse(300, 196, 60, 64)
    neck = path("M288,250 L312,250 L314,272 L286,272 Z")
    arms = [stroke("M246,292 Q226,330 222,362", 22), stroke("M222,362 Q240,354 260,340", 19),
            stroke("M354,292 Q378,320 386,350", 22), stroke("M386,350 Q386,380 374,402", 19),
            circle(263, 338, 12), circle(372, 405, 12)]
    legs = [stroke("M270,470 Q265,560 268,640", 30), stroke("M330,470 Q338,500 335,532", 30),
            stroke("M335,532 Q332,566 336,594", 26)]
    b.append(wash(SKIN, [face, neck] + arms + legs, d=0.7, edge=0.9, wob=0.35, gran=0.15))
    b.append(wash(SKIN_SH, [ellipse(300, 268, 10, 3), ellipse(268, 486, 14, 6), ellipse(332, 488, 14, 6)],
                  d=0.3, soft=0.4, wob=0.3))
    b.append(wash(HAIR, [path("M245,176 Q238,212 246,248 Q251,262 259,256 Q252,226 257,184 Z"),
                         path("M355,176 Q362,212 354,248 Q349,262 341,256 Q348,226 343,184 Z")], d=0.6, wob=0.3, soft=0.03))
    b.append(wash(PONY, [path("M350,170 C392,156 432,168 454,198 C462,210 472,212 482,206 "
                              "C474,226 452,228 440,214 C420,194 392,190 354,198 Z")], d=0.7, edge=1.1, wob=0.35))
    b.append(ink("#8c6238", [path("M360,184 Q410,176 446,204 M362,192 Q404,186 438,212")], d=0.4, w=2, wob=0.3))
    tee = ("M238,282 Q246,262 286,259 L314,259 Q354,262 362,282 L374,330 L352,336 L350,420 Q300,428 250,420 "
           "L248,336 L226,330 Z M285,268 a15,8 0 1,0 30,0 a15,8 0 1,0 -30,0 Z M270,330 L330,330 L330,388 L270,388 Z")
    b.append(wash(NAVY, [path(tee, 'fill-rule="evenodd"')], d=0.82, edge=1.0, wob=0.4, gran=0.3))
    b.append(wash("#e9ecf2", [path("M270,330 L330,330 L330,388 L270,388 Z")], d=0.15, wob=0.3, edge=1.5))
    b.append(wash("#3d5a9e", [path("M270,330 L330,330 L330,342 L270,342 Z")], d=0.7, wob=0.3, extra='dry="0"'))
    b.append(wash(RED, [path("M250,416 L350,416 L357,480 L304,480 L300,458 L296,480 L243,480 Z")], d=0.82, edge=1.1, wob=0.4))
    b.append(wash(CAP, [path("M240,176 Q238,120 300,116 Q362,120 360,176 Q300,166 240,176 Z")], d=0.82, wob=0.3, extra='dry="0"'))
    b.append(wash("#1f2430", [path("M234,179 Q300,198 366,179 Q300,170 234,179 Z")], d=0.85, wob=0.25, extra='dry="0"'))
    b.append(wash(SHOE, [path("M244,660 Q242,634 268,632 Q294,634 296,660 Q270,674 244,660 Z"),
                         path("M312,598 Q312,576 336,576 Q360,578 362,600 Q336,614 312,598 Z")], d=0.65, edge=1.2, wob=0.3))
    b.append(wash("#ec8a7a", [path("M252,652 Q268,644 286,652"), path("M320,592 Q336,586 352,592")], d=0.6, wob=0.2)
             .replace("<g ", '<g fill="none" stroke="#000" stroke-width="5" ', 1))
    b.append(wash(SHOE_D, [ellipse(270, 664, 24, 5), ellipse(337, 604, 22, 5)], d=0.5, soft=0.2))
    b += face_kit(300, 196)
    if PRIVATE.get("bib"):
        b.append(solid(ink("#2b3a63", [text(300, 374, PRIVATE["bib"], 15, family="DejaVu Sans", weight="bold")], d=0.8, wob=0.05)))
    b.append(ink(SOFTINK, [path("M150,300 Q180,295 206,300 M138,338 Q172,333 200,338 M156,376 Q182,372 204,376"),
                           path("M420,560 Q440,566 452,580 M408,590 Q426,598 434,612")], d=0.5, w=3, wob=0.6))
    return svg(600, 800, "".join(b))


# ======================================================================= Sundae
def sundae():
    b = backdrop(MINT, 300, 320, 225, [(PEACH, 470, 170, 55)])
    b.append(wash("#9aa3b8", [ellipse(300, 528, 130, 13)], d=0.38, soft=0.4))
    body = path("M218,508 Q206,410 256,368 L344,368 Q394,410 382,508 Q300,526 218,508 Z")
    paws = [ellipse(266, 510, 28, 17), ellipse(334, 510, 28, 17)]
    head = ellipse(300, 268, 104, 92)
    tail = path("M380,470 Q420,450 418,412 Q436,440 424,470 Q410,490 384,492 Z")
    b.append(wash("#e6d3bd", [body, head, tail] + paws, d=0.6, edge=1.1, wob=0.35, gran=0.12))
    b.append(wash("#b7a48f", [ellipse(300, 366, 66, 12), ellipse(300, 498, 24, 10), ellipse(244, 466, 9, 30)],
                  d=0.3, soft=0.45))
    lear = "M222,214 Q180,232 182,312 Q186,372 226,368 Q254,356 248,298 Q244,240 222,214 Z"
    rear = "M378,214 Q420,232 418,312 Q414,372 374,368 Q346,356 352,298 Q356,240 378,214 Z"
    b.append(wash(CHOC, [path(lear), path(rear), ellipse(352, 430, 30, 22, rot=-20)], d=0.85, edge=1.1, wob=0.35))
    b.append(wash(CHOC_L, [ellipse(262, 262, 34, 30, rot=-12), ellipse(338, 262, 34, 30, rot=12)], d=0.7, wob=0.3))
    eye = lambda x, y: path(f"M{x-9},{y} a9,11 0 1,0 18,0 a9,11 0 1,0 -18,0 Z "
                            f"M{x-1},{y-5} a3,3 0 1,1 6,0 a3,3 0 1,1 -6,0 Z", 'fill-rule="evenodd"')
    b.append(wash("#1f1410", [eye(266, 268), eye(334, 268)], d=1.0, wob=0.06, edge=0.3, extra='dry="0"'))
    b.append(wash("#4a2a26", [path("M286,298 Q300,290 314,298 Q314,312 300,318 Q286,312 286,298 Z")], d=0.95, wob=0.1, extra='dry="0"'))
    b.append(wash("#ef8f9a", [ellipse(300, 336, 7, 6)], d=0.6, soft=0.1))
    b.append(wash(BLUSH, [ellipse(238, 308, 13, 8), ellipse(362, 308, 13, 8)], d=0.45, soft=0.5))
    b.append(solid(ink(INKC, [path("M300,318 L300,326 M286,322 Q293,332 300,326 Q307,332 314,322")], d=0.8, w=3, wob=0.06)))
    b.append(ink("#a48c76", [path("M270,180 Q280,168 292,178 Q300,164 310,178 Q322,168 330,180"),
                             path("M276,420 Q286,430 296,420 M300,444 Q310,454 320,444"),
                             path("M254,512 L254,522 M266,514 L266,524 M334,514 L334,524 M346,512 L346,522")],
                 d=0.55, w=2.5, wob=0.4))
    return svg(600, 600, "".join(b))


# ======================================================================= the two of us
def us():
    b = backdrop(ROSE, 300, 300, 230, [(PEACH, 120, 140, 50), (SKY, 480, 470, 55)])
    AF, NF = (222, 252), (372, 262)
    alex_face = ellipse(*AF, 62, 68)
    niki_face = ellipse(*NF, 56, 62, rot=-6)
    b.append(f'<g reserve="1">{alex_face}{niki_face}</g>')
    # Niki's long wavy hair, behind her face
    b.append(wash("#c98a55", [path("M304,262 Q296,190 350,180 Q420,172 436,236 Q446,290 452,340 Q462,380 448,420 "
                                   "Q456,450 434,470 Q420,454 424,430 Q400,440 396,410 L350,410 Q340,440 316,430 "
                                   "Q320,454 300,462 Q284,440 296,410 Q282,380 292,340 Q298,300 304,262 Z")],
                  d=0.68, edge=1.0, wob=0.35, extra='keepout="1"'))
    b.append(ink("#a8743f", [path("M440,300 Q452,350 444,400 M300,300 Q290,350 300,400 M428,330 Q436,370 430,410")],
                 d=0.35, w=3, wob=0.4))
    # shoulders, rounded bottoms so they float like a vignette
    b.append(wash(NAVY, [path("M116,520 Q112,410 168,378 Q222,358 276,380 Q306,400 304,470 Q294,540 214,548 Q134,546 116,520 Z")],
                  d=0.8, edge=1.0, wob=0.4, gran=0.2))
    b.append(wash("#efe3cc", [path("M314,520 Q314,420 342,396 Q372,382 402,396 Q446,416 448,500 Q436,548 380,552 Q326,548 314,520 Z")],
                  d=0.62, edge=1.1, wob=0.4))
    b.append(wash(SKIN, [alex_face, niki_face, ellipse(160, 262, 11, 17), path("M202,312 L242,312 L244,362 L200,362 Z"),
                         path("M356,318 L388,318 L390,392 L354,392 Z")], d=0.7, edge=0.9, wob=0.3, gran=0.1))
    b.append(wash(SKIN_SH, [ellipse(222, 324, 22, 5), ellipse(372, 330, 18, 5)], d=0.28, soft=0.4))
    # Alex: big soft ginger curls
    curls = []
    for cx, cy, r in ((168, 228, 26), (190, 200, 28), (222, 188, 30), (256, 198, 28), (278, 226, 24),
                      (162, 252, 16), (282, 250, 14), (206, 212, 22), (242, 214, 22)):
        curls.append(circle(cx, cy, r))
    b.append(wash(GINGER, curls, d=0.78, edge=1.1, wob=0.4))
    b.append(ink("#b85a24", [path("M180,206 q10,-12 20,0 M220,194 q10,-12 20,0 M252,206 q10,-12 20,0 M200,226 q8,-8 16,0 M236,228 q8,-8 16,0")],
                 d=0.5, w=3, wob=0.3))
    # Niki: fringe and headband
    b.append(wash("#c98a55", [path("M314,250 Q318,202 368,198 Q418,198 428,246 Q404,220 368,226 Q336,232 314,250 Z")],
                  d=0.7, wob=0.3))
    b.append(wash("#5a3a2a", [path("M312,224 Q366,184 430,220 L426,234 Q366,200 318,238 Z")], d=0.85, wob=0.25, extra='dry="0"'))
    b += face_kit(222, 252, smile=1.25)
    b += face_kit(372, 266, sc=0.92)
    b.append(solid(ink("#c9a24a", [path("M352,396 Q373,420 396,396"), circle(374, 410, 2.5)], d=0.6, w=1.8, wob=0.1)))
    b.append(wash("#e05a6a", [path("M298,118 c-8,-14 -28,-6 -20,10 l20,18 l20,-18 c8,-16 -12,-24 -20,-10 Z")], d=0.7, wob=0.3))
    return svg(600, 600, "".join(b))


# ======================================================================= matcha
def matcha():
    b = backdrop(MINT, 300, 310, 225)
    b.append(wash("#9aa3b8", [ellipse(300, 520, 100, 12)], d=0.35, soft=0.4))
    cup = path("M200,170 L400,170 L374,500 Q372,520 352,520 L248,520 Q228,520 226,500 Z")
    b.append(wash("#e9e3d6", [cup], d=0.3, edge=1.0, wob=0.35))
    b.append(wash("#f3ead6", [path("M206,250 L394,250 L386,350 Q300,330 214,350 Z")], d=0.45, soft=0.1))
    b.append(wash("#8db54b", [path("M214,346 Q300,326 386,346 L374,500 Q372,520 352,520 L248,520 Q228,520 226,500 Z")],
                  d=0.75, edge=1.0, wob=0.35))
    b.append(wash("#cfe0a0", [path("M214,346 Q300,326 386,346 Q300,366 214,346 Z")], d=0.6, soft=0.3))
    b.append(wash("#e3eef2", [path("M250,380 L284,374 L290,406 L256,412 Z"), path("M312,420 L344,414 L350,446 L318,452 Z")],
                  d=0.4, edge=1.6, wob=0.25))
    b.append(wash("#4e8a54", [path("M318,70 L334,70 L320,470 L304,470 Z")], d=0.7, wob=0.25))
    b.append(wash("#dfe6ea", [path("M188,150 L412,150 L408,172 L192,172 Z")], d=0.45, wob=0.25, edge=1.3))
    b.append(ink("#8a8378", [path("M200,172 L226,500 Q228,520 248,520 L352,520 Q372,520 374,500 L400,172"),
                             path("M188,150 L412,150 L408,172 L192,172 Z")], d=0.45, w=2.5, wob=0.3))
    b += face_kit(300, 410, sc=0.9, cheek_dx=40) if PRIVATE.get("cute_objects") else []
    b.append(ink(SOFTINK, [path("M150,140 Q160,120 150,100 M450,140 Q440,120 450,100")], d=0.45, w=3, wob=0.5))
    return svg(600, 600, "".join(b))


# ======================================================================= Dumbo
def dumbo():
    b = backdrop(SKY, 300, 300, 235)
    # the tower, with Manhattan peeking through the arch
    tower = path("M232,96 Q300,84 368,96 L372,520 L334,520 L334,300 Q300,250 266,300 L266,520 L228,520 Z")
    b.append(wash("#bcc6d6", [path("M286,300 L286,250 L296,236 L298,210 L302,210 L304,236 L314,250 L314,300 Z"),
                              path("M270,300 L330,300 L330,360 L270,360 Z")], d=0.55, wob=0.25))
    b.append(wash("#5b7c9c", [tower], d=0.8, edge=1.1, wob=0.35))
    b.append(wash("#4a6684", [path("M240,140 L360,140 L360,156 L240,156 Z"), path("M246,200 L354,200 L354,212 L246,212 Z")], d=0.5, wob=0.2))
    b.append(wash("#6d8aa8", [path("M200,250 L400,250 L400,272 L200,272 Z")], d=0.75, wob=0.3))
    b.append(ink("#4a5f78", [path("M232,100 Q214,190 200,250 M368,100 Q386,190 400,250")], d=0.5, w=2.5, wob=0.3))
    # brick buildings framing the view
    b.append(wash("#c96a4f", [path("M100,520 L100,190 Q100,160 130,160 L206,160 L206,520 Z")], d=0.78, edge=1.0, wob=0.35))
    b.append(wash("#d98a64", [path("M500,520 L500,190 Q500,160 470,160 L394,160 L394,520 Z")], d=0.78, edge=1.0, wob=0.35))
    wins = []
    for x0 in (120, 162, 414, 456):
        for k in range(6):
            wins.append(path(f"M{x0},{196 + k*50} L{x0+22},{196 + k*50} L{x0+22},{226 + k*50} L{x0},{226 + k*50} Z"))
    b.append(wash("#7d3a28", wins, d=0.5, wob=0.25))
    b.append(wash("#c7c3cc", [path("M72,520 L528,520 L528,546 Q300,558 72,546 Z")], d=0.5, wob=0.4))
    # two friends walking, from behind
    b.append(wash("#3d4a66", [path("M270,490 Q282,472 294,490 L294,520 L270,520 Z")], d=0.75, wob=0.2))
    b.append(wash("#d9a54a", [path("M306,490 Q318,472 330,490 L330,520 L306,520 Z")], d=0.75, wob=0.2))
    b.append(wash(PONY, [circle(282, 464, 12)], d=0.75, wob=0.2))
    b.append(wash("#5a3a2a", [circle(318, 464, 12)], d=0.75, wob=0.2))
    b.append(wash("#e05a6a", [path("M300,424 c-5,-9 -18,-4 -13,6 l13,12 l13,-12 c5,-10 -8,-15 -13,-6 Z")], d=0.7, wob=0.2))
    return svg(600, 600, "".join(b))


# ======================================================================= pie
def pie():
    b = backdrop(BUTTER, 300, 300, 230)
    b.append(wash("#9aa3b8", [ellipse(300, 470, 210, 22)], d=0.32, soft=0.4))
    b.append(wash("#b9c9d8", [ellipse(300, 330, 230, 140)], d=0.5, edge=1.0, wob=0.3))
    clip = '<clipPath id="pc"><ellipse cx="300" cy="318" rx="176" ry="104"/></clipPath>'
    strips = [stroke(f"M{x},200 L{x - 30},440", 22) for x in (190, 250, 310, 370, 430)]
    strips += [stroke(f"M120,{y} L480,{y + 16}", 20) for y in (250, 300, 350, 400)]
    lattice = clip + '<g clip-path="url(#pc)">' + "".join(strips) + "</g>"
    b.append(f'<g reserve="1">{lattice}</g>')
    b.append(wash("#b8303f", [ellipse(300, 318, 172, 102)], d=0.82, edge=1.0, wob=0.3, extra='keepout="1"'))
    b.append(wash("#e8b26a", [lattice], d=0.75, edge=1.1, wob=0.3))
    rim = []
    for a in range(0, 360, 15):
        r = math.radians(a)
        rim.append(circle(300 + math.cos(r) * 186, 318 + math.sin(r) * 110, 20))
    b.append(wash("#dea05a", rim, d=0.8, edge=1.1, wob=0.3))
    b.append(ink(SOFTINK, [path("M250,170 Q240,140 254,116 M300,160 Q290,128 304,100 M350,170 Q340,140 354,116")],
                 d=0.45, w=3, wob=0.5))
    return svg(600, 600, "".join(b))


# ======================================================================= backgammon
def backgammon():
    b = backdrop(PEACH, 300, 300, 230)
    b.append(wash("#9aa3b8", [ellipse(300, 470, 220, 18)], d=0.3, soft=0.4))
    b.append(wash("#b07a45", [path("M90,150 Q90,130 110,130 L490,130 Q510,130 510,150 L510,450 Q510,470 490,470 L110,470 Q90,470 90,450 Z")],
                  d=0.78, edge=1.1, wob=0.3))
    b.append(wash("#f4e6c8", [path("M118,158 L288,158 L288,442 L118,442 Z"), path("M312,158 L482,158 L482,442 L312,442 Z")], d=0.5, wob=0.25))
    ta, tb = [], []
    for x0 in (118, 312):
        for i in range(5):
            x = x0 + i * 34
            top = path(f"M{x+2},158 L{x+32},158 L{x+17},280 Z")
            bot = path(f"M{x+2},442 L{x+32},442 L{x+17},320 Z")
            (ta if i % 2 == 0 else tb).append(top)
            (tb if i % 2 == 0 else ta).append(bot)
    b.append(wash("#d0593a", ta, d=0.7, wob=0.25))
    b.append(wash("#4f7d62", tb, d=0.7, wob=0.25))
    b.append(wash("#f2eee6", [circle(135, 178, 15), circle(135, 208, 15), circle(465, 422, 15), circle(431, 422, 15)],
                  d=0.35, edge=1.6, wob=0.2))
    b.append(wash("#3a2a24", [circle(465, 178, 15), circle(465, 208, 15), circle(169, 422, 15)], d=0.85, wob=0.2, extra='dry="0"'))
    b.append(wash("#fbf7f0", [path("M346,260 L388,252 L396,294 L354,302 Z"), path("M404,290 L442,300 L432,340 L394,330 Z")],
                  d=0.2, edge=1.8, wob=0.2))
    b.append(solid(ink("#3a2b25", [circle(364, 270, 3), circle(378, 284, 3), circle(418, 314, 3), circle(422, 304, 3), circle(414, 324, 3)],
                       d=0.85, w=3, wob=0.05)))
    b.append(ink("#7a5232", [path("M300,130 L300,470")], d=0.5, w=3, wob=0.2))
    return svg(600, 600, "".join(b))


# ======================================================================= medal
def medal():
    b = backdrop(BUTTER, 300, 330, 210)
    b.append(wash("#4a77a8", [path("M220,60 L300,60 L300,280 L262,290 Z")], d=0.8, wob=0.3))
    b.append(wash("#e07a3a", [path("M300,60 L380,60 L338,290 L300,280 Z")], d=0.8, wob=0.3))
    b.append(wash("#e8b53e", [circle(300, 380, 112)], d=0.8, edge=1.3, wob=0.3))
    b.append(wash("#b88a24", [circle(300, 380, 84)], d=0.3, edge=1.1, wob=0.3))
    b.append(solid(ink("#7a5618", [text(300, 410, "26.2", 76)], d=0.7, wob=0.05)))
    b.append(ink(SOFTINK, [path("M150,300 L168,310 M140,350 L162,352 M450,300 L432,310 M460,350 L438,352")], d=0.5, w=3, wob=0.4))
    return svg(600, 600, "".join(b))


# ======================================================================= leaves (softer, rounder)
def leaves():
    from svgkit import leaf
    b = []
    for col, cx, cy, sz, rot in (("#e07a45", 260, 240, 170, -25), ("#e8b04a", 520, 180, 130, 20)):
        b.append(wash(col, [maple(cx, cy, sz, rot=rot)], d=0.7, edge=1.0, wob=0.4))
        b.append(ink("#9a4a2a", [maple_veins(cx, cy, sz, rot=rot)], d=0.3, w=3, wob=0.3))
    for col, cx, cy, rot in (("#c95a6a", 390, 470, 55), ("#9aa65a", 690, 340, -60), ("#e8b04a", 120, 520, -20)):
        b.append(wash(col, [leaf(cx, cy, 160, 70, rot=rot)], d=0.7, edge=1.0, wob=0.4))
        a = math.radians(rot)
        dx, dy = -math.sin(a) * 80, math.cos(a) * 80
        b.append(ink("#7a4a30", [path(f"M{cx - dx*1.25:.0f},{cy - dy*1.25:.0f} L{cx + dx*0.9:.0f},{cy + dy*0.9:.0f}")],
                     d=0.35, w=3, wob=0.3))
    return svg(900, 700, "".join(b))


PIECES = {
    "niki_run": (niki_run, 1100), "sundae": (sundae, 900), "us": (us, 800), "matcha": (matcha, 700),
    "dumbo": (dumbo, 700), "pie": (pie, 700), "backgammon": (backgammon, 700), "medal": (medal, 600),
    "leaves": (leaves, 1200),
}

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
