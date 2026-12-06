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
    if os.environ.get("BARE"):
        return []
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
def sundae_shapes():
    from svgkit import scallop, mirror
    head = path(scallop(300, 236, 110, 98, 0, 360, 18, 9) + " Z")
    body = path(scallop(306, 432, 112, 108, 0, 360, 20, 8) + " Z")
    hip = path(scallop(378, 478, 66, 54, 0, 360, 12, 7) + " Z")
    legs = [stroke("M262,450 L258,532", 50), stroke("M342,450 L346,532", 50)]
    paws = [path(scallop(256, 540, 34, 20, 0, 360, 10, 5) + " Z"), path(scallop(350, 540, 34, 20, 0, 360, 10, 5) + " Z")]
    tail = [stroke("M430,482 Q470,476 492,444", 26)]
    return head, body, hip, legs, paws, tail


def sundae():
    from svgkit import mirror
    head, body, hip, legs, paws, tail = sundae_shapes()
    dog = [head, body, hip, ellipse(498, 434, 22, 18)] + legs + paws + tail
    b = [f'<g reserve="1">{"".join(dog)}</g>']
    b.append(wash(ROSE, [ellipse(300, 330, 240, 232)], d=0.4, soft=0.5, extra='keepout="1"'))
    b.append(wash(PEACH, [ellipse(490, 160, 56, 48), ellipse(118, 470, 50, 42)], d=0.28, soft=0.6, extra='keepout="1"'))
    b.append(wash("#9aa3b8", [ellipse(318, 556, 150, 14)], d=0.4, soft=0.4))
    # white fluff, defined by cool grey shading
    b.append(wash("#f3f0ec", dog, d=0.35, edge=1.4, wob=0.35, gran=0.05))
    b.append(wash("#c3c8d4", [ellipse(300, 340, 74, 14), ellipse(300, 520, 14, 26),
                              ellipse(256, 556, 30, 6), ellipse(350, 556, 30, 6), ellipse(410, 520, 40, 10)], d=0.35, soft=0.5))
    muzzle = ellipse(300, 296, 54, 42)
    b.append(f'<g reserve="1">{muzzle}<path d="M288,140 Q300,130 312,140 L314,240 Q300,250 286,240 Z"/></g>')
    # long wavy chocolate ears, eye patches joining them, saddle and tail base
    lear = ("M224,188 Q186,190 178,232 Q166,256 176,280 Q162,304 174,328 Q164,354 182,372 "
            "Q198,392 222,380 Q246,366 242,334 Q250,302 240,272 Q248,240 236,204 Z")
    rear = mirror(lear, 600)
    lpatch = "M220,196 Q262,182 290,210 Q298,234 292,256 Q278,266 260,266 Q238,266 228,260 Q214,232 220,196 Z"
    b.append(wash("#5e3628", [path(lpatch), path(mirror(lpatch, 600))], d=0.8, edge=1.0, wob=0.25))
    b.append(wash("#3f2219", [path(lear), path(rear),
                              path("M378,418 Q424,408 440,450 Q446,492 414,506 Q384,498 376,462 Q372,436 378,418 Z"),
                              stroke("M430,482 Q458,480 476,462", 26)], d=0.88, edge=1.1, wob=0.35))
    b.append(ink("#c9bfb8", [head, body, hip] + paws + [ellipse(498, 434, 22, 18)], d=0.55, w=2.5, wob=0.3))
    b.append(ink("#6b4232", [path("M190,250 q8,10 0,20 M186,300 q8,10 0,20 M410,250 q-8,10 0,20 M414,300 q-8,10 0,20")],
                 d=0.45, w=3, wob=0.3))
    # eyes: deep blue-grey with a catchlight
    eye = lambda x, y: path(f"M{x-10},{y} a10,12 0 1,0 20,0 a10,12 0 1,0 -20,0 Z "
                            f"M{x-1},{y-7} a4,4 0 1,1 8,0 a4,4 0 1,1 -8,0 Z", 'fill-rule="evenodd"')
    b.append(wash("#101016", [eye(262, 240), eye(338, 240)], d=1.0, wob=0.05, edge=0.3, extra='dry="0"'))
    b.append(wash("#4a2724", [path("M280,282 Q300,270 320,282 Q322,300 300,308 Q278,300 280,282 Z")],
                  d=0.95, wob=0.08, extra='dry="0"'))
    b.append(wash(BLUSH, [ellipse(250, 310, 13, 8), ellipse(350, 310, 13, 8)], d=0.4, soft=0.5))
    b.append(solid(ink(INKC, [path("M300,308 L300,316 M288,318 Q294,326 300,316 Q306,326 312,318")], d=0.75, w=3, wob=0.06)))
    # curly fur marks
    curls = []
    for x, y in ((276, 156), (300, 146), (324, 156), (288, 172), (312, 172), (262, 380), (300, 392), (338, 380),
                 (280, 420), (320, 424), (300, 456), (250, 546), (262, 546), (344, 546), (356, 546), (490, 430)):
        curls.append(f"M{x-6},{y} q6,-9 12,0")
    b.append(ink("#b0a69f", [path(" ".join(curls))], d=0.5, w=2.5, wob=0.35))
    return svg(600, 600, "".join(b))


def cali(scene="kiss"):
    """Sundae's big sister: a grown-up red labradoodle. Her domed head flows straight down into long ears."""
    from svgkit import scallop
    # one continuous head shape: dome on top, sides falling into the ears, chin/beard between them
    headmass = ("M300,112 C372,112 414,156 414,206 C416,246 428,290 420,326 C414,354 382,360 370,340 "
                "C360,316 362,292 354,262 C346,300 326,322 300,322 C274,322 254,300 246,262 "
                "C238,292 240,318 230,340 C218,360 186,354 180,326 C172,290 184,246 186,206 C186,156 228,112 300,112 Z")
    face_win = ("M300,160 C340,160 356,190 356,224 C356,250 346,268 334,286 C324,300 314,306 300,306 "
                "C286,306 276,300 266,286 C254,268 244,250 244,224 C244,190 260,160 300,160 Z")
    body = path(scallop(300, 450, 116, 112, 0, 360, 20, 8) + " Z")
    neck = ellipse(300, 362, 70, 40)
    haunch = [ellipse(194, 508, 44, 44), ellipse(406, 508, 44, 44)]
    legs = [stroke("M266,450 L262,540", 46), stroke("M334,450 L338,540", 46)]
    paws = [path(scallop(258, 550, 30, 17, 0, 360, 9, 5) + " Z"), path(scallop(342, 550, 30, 17, 0, 360, 9, 5) + " Z")]
    tail = ellipse(446, 462, 28, 54, rot=28)
    dog = [path(headmass), body, neck, tail] + haunch + legs + paws
    b = [f'<g reserve="1">{"".join(dog)}</g>']
    if scene == "beach":
        b.append(wash(SKY, [ellipse(300, 320, 240, 232)], d=0.4, soft=0.5, extra='keepout="1"'))
        b.append(wash("#7fb3cf", [path("M70,330 Q300,300 530,330 L540,430 Q300,410 60,430 Z")], d=0.5, soft=0.15, extra='keepout="1"'))
        b.append(wash("#ecd29e", [path("M56,430 Q300,404 544,430 Q520,560 300,566 Q80,560 56,430 Z")], d=0.5, soft=0.15, extra='keepout="1"'))
        b.append(ink("#5f93b3", [path("M100,372 q20,-8 40,0 M440,362 q20,-8 40,0 M480,402 q16,-6 32,0")], d=0.45, w=3, wob=0.4))
    else:
        b.append(wash(ROSE, [ellipse(300, 330, 240, 232)], d=0.4, soft=0.5, extra='keepout="1"'))
        b.append(wash(BUTTER, [ellipse(118, 160, 52, 44), ellipse(500, 500, 46, 40)], d=0.3, soft=0.6, extra='keepout="1"'))
    b.append(wash("#9aa3b8", [ellipse(300, 566, 160, 14)], d=0.4, soft=0.4))
    # coat: one warm brown over everything, deeper on the dome/ears and body, lighter grizzled face
    b.append(wash("#c9976c", dog, d=0.65, edge=1.2, wob=0.35, gran=0.08))
    b.append(wash("#a8613a", [path(headmass + " " + face_win, 'fill-rule="evenodd"'), body, neck, tail] + haunch + legs,
                  d=0.5, soft=0.12, wob=0.35, gran=0.1))
    b.append(wash("#b07a52", [path(face_win)], d=0.35, soft=0.45, wob=0.3))
    b.append(wash("#6e3c22", [ellipse(204, 322, 24, 34), ellipse(396, 322, 24, 34)], d=0.4, soft=0.45))
    b.append(wash("#94532e", [ellipse(300, 556, 14, 20), ellipse(194, 548, 34, 8), ellipse(406, 548, 34, 8),
                              ellipse(258, 564, 28, 5), ellipse(342, 564, 28, 5)], d=0.35, soft=0.5))
    # hair falling from the dome down the ears, shaggy brows and beard
    strands = ("M236,140 Q206,200 204,270 Q200,310 208,336 M222,170 Q194,240 196,300 "
               "M364,140 Q394,200 396,270 Q400,310 392,336 M378,170 Q406,240 404,300 "
               "M270,128 Q284,142 300,136 Q316,142 330,128 "
               "M252,194 Q268,184 286,192 M314,192 Q332,184 348,194 M258,164 q6,14 2,30 M276,158 q4,12 2,24 M324,158 q-4,12 -2,24 "
               "M342,164 q-6,14 -2,30 M246,232 q8,12 6,28 M354,232 q-8,12 -6,28 "
               "M272,288 q-2,10 4,18 M288,296 q0,10 2,14 M312,296 q0,10 -2,14 M328,288 q2,10 -4,18 "
               "M268,412 q6,10 0,20 M332,412 q-6,10 0,20 M300,440 q6,10 0,20")
    b.append(ink("#8f4e2a", [path(strands)], d=0.45, w=2.4, wob=0.45))
    b.append(ink("#b0714c", [path(headmass), path(scallop(300, 450, 116, 112, 20, 160, 10, 8))] + paws, d=0.45, w=2.2, wob=0.3))
    # collar between the ears
    b.append(wash("#4a3550", [path("M262,338 Q300,352 338,338 L340,354 Q300,370 260,354 Z")], d=0.85, wob=0.2, extra='dry="0"'))
    b.append(wash("#d8a640", [circle(300, 378, 9)], d=0.75, wob=0.1))
    eye = lambda x, y: path(f"M{x-11},{y} a11,12 0 1,0 22,0 a11,12 0 1,0 -22,0 Z "
                            f"M{x-1},{y-7} a4,4 0 1,1 8,0 a4,4 0 1,1 -8,0 Z", 'fill-rule="evenodd"')
    b.append(wash("#2a160e", [eye(270, 212), eye(330, 212)], d=1.0, wob=0.05, edge=0.3, extra='dry="0"'))
    b.append(wash("#3a1e1a", [path("M278,244 Q300,232 322,244 Q324,264 300,272 Q276,264 278,244 Z")],
                  d=0.95, wob=0.08, extra='dry="0"'))
    b.append(wash(BLUSH, [ellipse(256, 260, 12, 7), ellipse(344, 260, 12, 7)], d=0.4, soft=0.5))
    b.append(solid(ink(INKC, [path("M300,272 L300,279 M289,283 Q295,290 300,279 Q305,290 311,283")], d=0.75, w=2.8, wob=0.06)))
    if scene == "beach":
        b.append(wash("#d8e04a", [circle(140, 540, 30)], d=0.8, wob=0.2))
        b.append(solid(ink("#8f9a2a", [path("M118,524 Q138,540 118,558 M162,522 Q142,540 162,560")], d=0.5, w=2.5, wob=0.1)))
    else:
        heart = lambda x, y, s: path(f"M{x},{y} c{-8*s},{-14*s} {-28*s},{-6*s} {-20*s},{10*s} l{20*s},{18*s} "
                                     f"l{20*s},{-18*s} c{8*s},{-16*s} {-12*s},{-24*s} {-20*s},{-10*s} Z")
        b.append(wash("#e05a6a", [heart(460, 140, 1.4), heart(502, 96, 0.9), heart(130, 290, 0.8)], d=0.7, wob=0.25))
    return svg(600, 600, "".join(b))


def puppy(cx, cy, sc=1.0):
    """Little Sundae for carrying: white fluff, chocolate ears and eye patches. Returns (silhouette, layers)."""
    from svgkit import scallop
    T = lambda x, y: (cx + (x - 300) * sc, cy + (y - 300) * sc)
    hx, hy = T(300, 270)
    bx, by = T(300, 350)
    head = path(scallop(hx, hy, 50 * sc, 44 * sc, 0, 360, 12, 5 * sc) + " Z")
    body = path(scallop(bx, by, 52 * sc, 50 * sc, 0, 360, 12, 5 * sc) + " Z")
    sil = [head, body]
    L = []
    L.append(wash("#f3f0ec", sil, d=0.35, edge=1.4, wob=0.3, gran=0.05))
    L.append(wash("#c3c8d4", [ellipse(*T(300, 316), 34 * sc, 7 * sc)], d=0.35, soft=0.5))
    ex1, ey1 = T(252, 262)
    ex2, ey2 = T(348, 262)
    ear = lambda x, y, s: ellipse(x, y + 30 * sc, 15 * sc, 36 * sc, rot=s * 12)
    L.append(wash("#3f2219", [ear(ex1, ey1, 1), ear(ex2, ey2, -1), ellipse(*T(332, 372), 18 * sc, 14 * sc)], d=0.88, wob=0.3))
    L.append(wash("#5e3628", [ellipse(*T(276, 258), 18 * sc, 14 * sc), ellipse(*T(324, 258), 18 * sc, 14 * sc)], d=0.8, wob=0.2))
    e = lambda x, y: path(f"M{x-6*sc},{y} a{6*sc},{7*sc} 0 1,0 {12*sc},0 a{6*sc},{7*sc} 0 1,0 {-12*sc},0 Z "
                          f"M{x},{y-4*sc} a{2.4*sc},{2.4*sc} 0 1,1 {4.8*sc},0 a{2.4*sc},{2.4*sc} 0 1,1 {-4.8*sc},0 Z", 'fill-rule="evenodd"')
    L.append(wash("#101016", [e(*T(278, 260)), e(*T(322, 260))], d=1.0, wob=0.05, edge=0.3, extra='dry="0"'))
    nx, ny = T(300, 284)
    L.append(wash("#4a2724", [ellipse(nx, ny, 10 * sc, 7 * sc)], d=0.95, wob=0.05, extra='dry="0"'))
    L.append(ink("#c9bfb8", sil, d=0.55, w=2, wob=0.3))
    return sil, L


def niki_sundae():
    """Niki sitting cross-legged on the floor, holding puppy Sundae."""
    b = []
    face = ellipse(300, 172, 45, 51)
    pup_sil, pup = puppy(300, 340, 0.92)
    b.append(f'<g reserve="1">{face}{"".join(pup_sil)}</g>')
    b.append(wash(PEACH, [ellipse(300, 320, 250, 236)], d=0.32, soft=0.55, extra='keepout="1"'))
    b.append(wash(SKY, [ellipse(480, 150, 54, 46), ellipse(110, 220, 44, 38)], d=0.25, soft=0.6, extra='keepout="1"'))
    b.append(wash("#9aa3b8", [ellipse(300, 544, 200, 16)], d=0.38, soft=0.4))
    # crossed legs: shins first, thighs over them so the overlap reads
    b.append(wash(SKIN, [stroke("M140,476 Q230,526 362,514", 46), stroke("M460,476 Q370,526 238,514", 46)],
                  d=0.6, edge=1.0, wob=0.3, gran=0.1, extra='keepout="1"'))
    b.append(wash(SKIN, [stroke("M262,450 L142,476", 56), stroke("M338,450 L458,476", 56)],
                  d=0.6, edge=1.0, wob=0.3, gran=0.1, extra='keepout="1"'))
    b.append(wash(SKIN_SH, [ellipse(146, 476, 20, 14), ellipse(454, 476, 20, 14)], d=0.3, soft=0.4))
    b.append(wash("#eeeae2", [ellipse(370, 514, 18, 18), ellipse(230, 514, 18, 18)], d=0.4, wob=0.3))
    shoes = [path("M378,498 Q430,492 448,514 Q446,534 400,534 Q376,532 378,498 Z"),
             path("M222,498 Q170,492 152,514 Q154,534 200,534 Q224,532 222,498 Z")]
    b.append(wash("#26262c", shoes, d=0.9, wob=0.25, extra='dry="0"'))
    b.append(solid(ink("#f2f2f4", [path("M394,504 L412,524 M406,502 L424,522 M206,504 L188,524 M194,502 L176,522")], d=0.0)))
    # grey marathon hoodie, sleeves wrapped around the puppy (one wash, so no muddy overlaps)
    hoodie = "M206,300 Q214,250 262,238 L338,238 Q386,250 394,300 L408,454 Q300,476 192,454 Z"
    sleeves = [stroke("M224,276 Q190,360 228,414 Q252,438 282,432", 40), stroke("M376,276 Q410,360 372,414 Q348,438 318,432", 40)]
    b.append(wash("#b9bec6", [path(hoodie)] + sleeves, d=0.6, edge=1.0, wob=0.35, gran=0.15, extra='keepout="1"'))
    b.append(ink("#98a0ab", [path("M226,300 Q206,360 232,406 Q254,428 280,428 M374,300 Q394,360 368,406 Q346,428 320,428 "
                                  "M262,240 Q300,262 338,240")], d=0.45, w=2.5, wob=0.3))
    b.append(solid(ink("#3d6fb6", [text(380, 300, "NYC", 14, family="DejaVu Sans", weight="bold")], d=0.75)))
    # long light-brown hair with a middle part, falling over the shoulders
    hair = ("M242,140 Q244,86 300,84 Q356,86 358,140 Q362,190 366,240 Q378,286 372,320 Q362,336 352,322 "
            "Q350,330 342,318 Q340,290 336,240 L264,240 Q260,290 258,318 Q250,330 248,322 Q238,336 228,320 "
            "Q222,286 234,240 Q244,190 250,140 Z")
    b.append(wash("#b07a4c", [path(hair)], d=0.72, edge=1.0, wob=0.35, extra='keepout="1"'))
    b.append(ink("#8a5a32", [path("M300,86 L300,112 M258,170 Q252,220 248,270 M342,170 Q348,220 352,270 M238,250 Q232,290 238,316 M362,250 Q368,290 362,316")],
                 d=0.4, w=2.5, wob=0.4))
    b.append(wash(SKIN, [face, path("M287,212 L313,212 L315,242 L285,242 Z")], d=0.68, edge=0.9, wob=0.3, gran=0.1))
    b += face_kit(300, 176, sc=0.82, cheek_dx=34)
    b.append(wash("#d8a640", [circle(256, 186, 3.5), circle(344, 186, 3.5)], d=0.8, wob=0.05))
    b += pup
    b.append(wash(SKIN, [ellipse(288, 430, 16, 11), ellipse(312, 430, 16, 11)], d=0.65, wob=0.2))
    return svg(600, 600, "".join(b))


def nightstand():
    """The nightstand Alex built: a bamboo-slat column, a round tray top, and a water dispenser coming up through it."""
    import random
    rnd = random.Random(5)
    b = backdrop(BUTTER, 300, 360, 255, [(SKY, 486, 150, 46), (PEACH, 110, 560, 40)])
    b.append(wash("#9aa3b8", [ellipse(300, 628, 160, 16)], d=0.4, soft=0.4))
    cx, rx, top, bot, ry = 300, 112, 262, 606, 26
    tx, ty, trx, tryy, th = 300, 236, 158, 54, 18
    tray = path(f"M{tx - trx},{ty} L{tx - trx},{ty + th} A{trx},{tryy} 0 0,0 {tx + trx},{ty + th} "
                f"L{tx + trx},{ty} A{trx},{tryy} 0 0,1 {tx - trx},{ty} Z")
    disp_shape = ("M250,234 Q282,246 314,234 L314,108 Q282,96 250,108 L250,118 L214,118 Q204,120 204,132 "
                  "Q204,146 216,146 L250,146 Z")
    b.insert(0, f'<g reserve="tray">{tray}{ellipse(tx, ty, trx, tryy)}</g><g reserve="disp"><path d="{disp_shape}"/></g>')
    body = path(f"M{cx - rx},{top} L{cx - rx},{bot} A{rx},{ry} 0 0,0 {cx + rx},{bot} L{cx + rx},{top} Z")
    b.append(wash("#dcc38c", [body], d=0.62, edge=1.1, wob=0.3, gran=0.2, extra='keepout="tray"'))
    # roundness: shade toward both sides
    b.append(wash("#b59658", [path(f"M{cx - rx},{top} L{cx - rx},{bot} A{rx},{ry} 0 0,0 {cx - rx + 34},{bot + 18} L{cx - rx + 30},{top} Z"),
                              path(f"M{cx + rx},{top} L{cx + rx},{bot} A{rx},{ry} 0 0,1 {cx + rx - 50},{bot + 22} L{cx + rx - 46},{top} Z")],
                  d=0.35, soft=0.5, wob=0.2, extra='keepout="tray"'))
    # slats, closer together toward the edges, with bamboo nodes
    slats, nodes = [], []
    for i in range(1, 22):
        t = -math.pi / 2 + math.pi * i / 22
        x = cx + rx * math.sin(t)
        yb = bot + ry * math.cos(t)
        slats.append(f"M{x:.1f},{top + 4} L{x:.1f},{yb - 2:.1f}")
        for _ in range(2):
            y = rnd.uniform(top + 30, bot - 20)
            w = 2 + 3 * math.cos(t)
            nodes.append(f"M{x - w:.1f},{y:.0f} L{x + w:.1f},{y + 1:.0f}")
    b.append(wash("#a88a52", [stroke(" ".join(slats), 1.6)], d=0.35, wob=0.2, gran=0.1, extra='keepout="tray"'))
    b.append(wash("#8e6f3e", [stroke(" ".join(nodes), 2.2)], d=0.4, wob=0.2, extra='keepout="tray"'))
    # tray top: a lipped round tray, wider than the column
    b.append(wash("#e8c99c", [tray, ellipse(tx, ty, trx, tryy)], d=0.55, edge=1.2, wob=0.25, gran=0.2, extra='keepout="disp"'))
    b.append(wash("#b98a58", [path(f"M{tx - trx},{ty} L{tx - trx},{ty + th} A{trx},{tryy} 0 0,0 {tx + trx},{ty + th} "
                                   f"L{tx + trx},{ty} A{trx},{tryy} 0 0,0 {tx - trx},{ty} Z")], d=0.45, wob=0.2, gran=0.2))
    b.append(wash("#b88a58", [stroke(f"M{tx - trx + 12},{ty + 2} A{trx - 12},{tryy - 9} 0 1,0 {tx + trx - 12},{ty + 2} "
                                     f"A{trx - 12},{tryy - 9} 0 1,0 {tx - trx + 12},{ty + 2}", 2)], d=0.4, wob=0.2, extra='keepout="disp"'))
    b.append(wash("#c79c6a", [stroke("M190,232 Q260,224 330,238 M220,254 Q300,248 380,258 M330,212 Q370,210 410,224", 1.5)],
                  d=0.3, wob=0.3, extra='keepout="disp"'))
    # a glass of water on the tray
    b.append(wash("#eef4f8", [path("M368,186 L404,186 L400,236 L372,236 Z")], d=0.35, edge=1.6, wob=0.15))
    b.append(wash("#8cc4e2", [path("M370,204 L402,204 L400,236 L372,236 Z")], d=0.55, wob=0.15))
    b.append(ink("#8a8f98", [path("M368,186 L372,236 L400,236 L404,186")], d=0.4, w=1.8, wob=0.2))
    # the dispenser: hole in the tray, white column, cap with a spout and a rose-gold ring
    b.append(wash("#5a4636", [ellipse(282, 234, 42, 13)], d=0.8, wob=0.1, extra='keepout="disp"'))
    b.append(wash("#e4e2de", [path(disp_shape)], d=0.3, edge=1.6, wob=0.12))
    b.append(wash("#c4c8d0", [path("M300,112 L314,108 L314,234 L300,238 Z"), path("M206,138 L250,138 L250,146 L214,146 Q206,146 206,138 Z")],
                  d=0.35, soft=0.4, wob=0.1))
    b.append(wash("#cf8f6a", [path("M248,106 A34,10 0 1,0 316,106 A34,10 0 1,0 248,106 Z M256,106 A26,7 0 1,0 308,106 A26,7 0 1,0 256,106 Z",
                                   'fill-rule="evenodd"')], d=0.8, wob=0.08))
    b.append(wash("#f6f4f0", [ellipse(282, 106, 26, 7)], d=0.3, wob=0.05))
    b.append(wash("#9fd0ea", [path("M214,152 q-5,8 0,12 q5,-4 0,-12 Z")], d=0.7, wob=0.05))
    b.append(ink("#a9a6a2", [path("M250,232 L250,146 M314,108 L314,234 M250,118 L216,118 Q204,120 204,132 Q204,146 216,146 L250,146")],
                 d=0.4, w=1.8, wob=0.15))
    return svg(600, 680, "".join(b))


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
    "niki_run": (niki_run, 1100), "sundae": (sundae, 900), "cali_kiss": (lambda: cali("kiss"), 800), "cali_beach": (lambda: cali("beach"), 800), "niki_sundae": (niki_sundae, 900), "nightstand": (nightstand, 800), "us": (us, 800), "matcha": (matcha, 700),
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
