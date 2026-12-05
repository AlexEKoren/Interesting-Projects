"""Storybook-style margin vignettes, April through July.

Run from niki-book/:  python3 art/months_b.py [key ...]
"""
import math
import os
import random
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, watercolor, svg, wash, ink, path, ellipse, circle, stroke, text, solid, backdrop

LILAC = "#e2dcf0"
GRASS = "#7fa35a"
WOOD = "#c99a62"
SHADE = "#9aa3b8"


def shadow(cx, cy, rx, ry=13, d=0.35):
    return wash(SHADE, [ellipse(cx, cy, rx, ry)], d=d, soft=0.4)


def G(shapes, tf):
    return f'<g transform="{tf}">{"".join(shapes)}</g>'


def reserve(shapes):
    return f'<g reserve="1">{"".join(shapes)}</g>'


def heart(x, y, s=1.0):
    return path(f"M{x},{y} c{-5*s},{-9*s} {-18*s},{-4*s} {-13*s},{6*s} l{13*s},{12*s} l{13*s},{-12*s} "
                f"c{5*s},{-10*s} {-8*s},{-15*s} {-13*s},{-6*s} Z")


def rrect(x0, y0, x1, y1, r):
    return path(f"M{x0+r},{y0} L{x1-r},{y0} Q{x1},{y0} {x1},{y0+r} L{x1},{y1-r} Q{x1},{y1} {x1-r},{y1} "
                f"L{x0+r},{y1} Q{x0},{y1} {x0},{y1-r} L{x0},{y0+r} Q{x0},{y0} {x0+r},{y0} Z")


# ======================================================================= April
def apr_chess():
    b = backdrop(ROSE, 300, 300, 225, [(SKY, 470, 160, 50)])
    b.append(shadow(330, 492, 200, 14))
    knight = [path("M196,432 Q186,330 214,270 Q232,228 250,214 L258,178 L278,212 Q322,222 350,262 Q370,290 362,308 "
                   "Q352,320 330,312 Q312,306 300,318 Q298,362 324,432 Z"),
              path("M168,474 Q168,444 198,432 L322,432 Q352,444 352,474 Q352,490 336,490 L184,490 Q168,490 168,474 Z")]
    b.append(wash("#a8714c", knight, d=0.78, edge=1.1, wob=0.35, gran=0.15))
    b.append(wash("#7a4c32", [path("M214,276 Q206,330 214,400 L232,400 Q222,330 232,270 Z")], d=0.45, soft=0.15))
    b.append(ink("#6a4028", [path("M244,236 Q226,260 218,300 M238,250 Q224,290 222,330")], d=0.45, w=3, wob=0.3))
    b.append(wash("#2a1f1c", [ellipse(300, 252, 6, 7)], d=1.0, wob=0.05, extra='dry="0"'))
    b.append(wash(BLUSH, [ellipse(322, 286, 11, 7)], d=0.5, soft=0.5))
    b.append(ink("#6a4028", [path("M346,300 Q352,296 356,300")], d=0.6, w=3, wob=0.1))
    pawn = [circle(442, 322, 32), ellipse(442, 362, 42, 10),
            path("M416,368 Q422,418 398,450 L486,450 Q462,418 468,368 Z"),
            path("M380,474 Q380,448 404,448 L480,448 Q504,448 504,474 Q504,490 488,490 L396,490 Q380,490 380,474 Z")]
    b.append(wash("#efdcb8", pawn, d=0.75, edge=1.4, wob=0.35, gran=0.1))
    b.append(wash("#c9a878", [ellipse(456, 330, 14, 20), path("M452,372 Q458,420 478,450 L486,450 Q462,418 468,368 Z")],
                  d=0.35, soft=0.2))
    return svg(600, 600, "".join(b))


def apr_cheese():
    b = backdrop(BUTTER, 300, 300, 225, [(MINT, 130, 150, 50)])
    b.append(shadow(310, 470, 220, 16))
    board = [rrect(96, 256, 470, 456, 30), rrect(456, 332, 540, 380, 22)]
    grapes = [circle(x, y, 19) for x, y in ((160, 296), (194, 288), (176, 322), (212, 318), (146, 330), (192, 350), (228, 346))]
    cheddar = path("M150,420 Q148,408 160,402 L298,330 Q312,326 314,340 L322,414 Q322,426 310,426 L160,428 Q150,428 150,420 Z")
    brie = path("M350,300 L452,300 Q452,360 404,404 Z")
    crackers = [circle(400, 428, 24), circle(436, 414, 24), circle(372, 440, 22)]
    b.append(reserve(grapes + [cheddar, brie] + crackers))
    b.append(wash(WOOD, board, d=0.72, edge=1.1, wob=0.35, extra='keepout="1"'))
    b.append(ink("#9a6a3a", [path("M120,300 Q260,290 440,306 M118,380 Q240,372 330,384"), circle(512, 356, 9)],
                 d=0.35, w=2.5, wob=0.4))
    b.append(wash("#f2bf45", [cheddar], d=0.8, edge=1.1, wob=0.3))
    b.append(wash("#d79a28", [ellipse(250, 386, 11, 7), ellipse(286, 404, 7, 5), ellipse(212, 408, 8, 5), ellipse(296, 362, 6, 5)],
                  d=0.6, wob=0.2))
    b.append(wash("#f5ecd6", [brie], d=0.55, edge=1.5, wob=0.3))
    b.append(ink("#d8c49a", [path("M350,300 L452,300 Q452,360 404,404")], d=0.6, w=7, wob=0.3))
    b.append(wash("#8e5c9a", grapes, d=0.75, edge=1.2, wob=0.3))
    b.append(wash("#efe2f2", [ellipse(x - 6, y - 7, 5, 4) for x, y in ((160, 296), (194, 288), (176, 322), (212, 318), (192, 350))],
                  d=0.3, soft=0.2))
    b.append(ink("#6a7a3a", [path("M196,270 Q200,250 214,244 M200,262 Q222,258 230,268")], d=0.6, w=3, wob=0.3))
    b.append(wash("#e2b26a", crackers, d=0.72, edge=1.2, wob=0.3))
    b.append(solid(ink("#a8752e", [circle(x, y, 1.6) for cx, cy in ((400, 428), (436, 414), (372, 440))
                                   for x, y in ((cx - 8, cy - 6), (cx + 8, cy - 6), (cx, cy + 6))], d=0.8, w=3, wob=0.05)))
    return svg(600, 600, "".join(b))


def apr_lighthouse():
    b = backdrop(SKY, 300, 290, 228, [(PEACH, 140, 150, 48)])
    tower = path("M262,470 L276,212 L324,212 L338,470 Z")
    lantern = [path("M272,176 L328,176 L328,212 L272,212 Z"), path("M262,212 L338,212 L338,222 L262,222 Z")]
    b.append(reserve([tower] + lantern))
    b.append(wash("#efd39a", [path("M70,470 Q160,416 260,430 Q360,410 450,432 Q510,440 534,470 Q520,520 300,528 Q90,520 70,470 Z")],
                  d=0.6, edge=1.0, wob=0.4, extra='keepout="1"'))
    b.append(wash("#f7f2e8", [tower], d=0.2, edge=1.6, wob=0.3))
    b.append(wash("#cf4a3c", [path("M269,340 L276,212 L324,212 L331,340 Z")], d=0.8, edge=1.1, wob=0.3))
    b.append(wash("#f8e9a0", [path("M272,178 L328,178 L328,210 L272,210 Z"), ellipse(300, 194, 70, 22)], d=0.45, soft=0.35))
    b.append(wash("#3d4a66", [path("M270,212 L330,212 L332,222 L268,222 Z"), path("M268,178 Q300,138 332,178 Z"),
                              path("M296,140 L304,140 L302,128 L298,128 Z")], d=0.85, wob=0.2, extra='dry="0"'))
    b.append(ink("#3d4a66", [path("M276,178 L276,212 M300,178 L300,212 M324,178 L324,212")], d=0.6, w=2.5, wob=0.1))
    b.append(wash("#3d4a66", [path("M290,470 L290,440 Q300,430 310,440 L310,470 Z"), rrect(292, 280, 308, 304, 4)], d=0.6, wob=0.2))
    b.append(ink(GRASS, [path(f"M{x},{y} Q{x + dx * 0.4},{y - 30} {x + dx},{y - 52}")
                         for x, y, dx in ((120, 462, -10), (132, 460, 8), (146, 456, -4), (380, 444, 6), (396, 446, -8),
                                          (410, 444, 12), (452, 452, -6), (470, 456, 6), (214, 444, 6), (228, 444, -6))],
                 d=0.65, w=3.5, wob=0.4))
    b.append(ink("#7d8aa0", [path("M150,230 q12,-12 24,0 q12,-12 24,0 M420,170 q9,-9 18,0 q9,-9 18,0")], d=0.6, w=3, wob=0.3))
    return svg(600, 600, "".join(b))


def apr_bridge():
    b = backdrop(SKY, 300, 300, 230, [(PEACH, 470, 150, 52)])
    b.append(wash("#5c8a6a", [path("M440,420 Q450,320 500,300 Q540,300 548,360 L548,440 Z")], d=0.5, wob=0.4))
    b.append(wash("#8fb3cf", [path("M60,430 Q300,412 540,430 Q540,500 300,506 Q60,500 60,430 Z")], d=0.6, edge=1.0, wob=0.4))
    b.append(ink("#5b7c9c", [path("M120,456 Q150,452 180,456 M300,470 Q340,466 380,470 M220,488 Q250,484 280,488 M420,454 Q440,450 460,454")],
                 d=0.4, w=3, wob=0.4))

    def tower(x):
        return [path(f"M{x-22},404 L{x-18},160 L{x-8},160 L{x-10},404 Z"), path(f"M{x+10},404 L{x+8},160 L{x+18},160 L{x+22},404 Z"),
                path(f"M{x-18},170 L{x+18},170 L{x+18},182 L{x-18},182 Z"), path(f"M{x-19},270 L{x+19},270 L{x+19},280 L{x-19},280 Z")]
    b.append(wash("#7f8da0", tower(190) + tower(410) + [path("M40,392 L560,392 L560,408 L40,408 Z")], d=0.8, edge=1.1, wob=0.3))
    b.append(ink("#5c6878", [path("M172,190 L208,260 M208,190 L172,260 M392,190 L428,260 M428,190 L392,260 M172,290 L208,380 "
                                  "M208,290 L172,380 M392,290 L428,380 M428,290 L392,380")], d=0.35, w=2, wob=0.2))
    cable = "M40,330 Q120,270 190,166 Q300,420 410,166 Q480,270 560,330"
    b.append(ink("#6a7890", [path(cable)], d=0.75, w=4, wob=0.2))
    sus = []
    for i in range(1, 12):
        x = 190 + i * 220 / 12
        t = (x - 190) / 220
        y = (1 - t) ** 2 * 166 + 2 * (1 - t) * t * 420 + t * t * 166
        sus.append(f"M{x:.0f},{y:.0f} L{x:.0f},392")
    b.append(ink("#6a7890", [path(" ".join(sus))], d=0.4, w=1.6, wob=0.1))
    b.append(ink("#b8c4d4", [path("M230,120 q10,-10 20,0 M262,104 q8,-8 16,0")], d=0.7, w=3, wob=0.3))
    return svg(600, 600, "".join(b))


def apr_coldspring():
    b = backdrop(MINT, 300, 300, 230, [(PEACH, 150, 140, 46)])
    b.append(wash("#f4dca0", [circle(420, 150, 34)], d=0.55, soft=0.3))
    b.append(wash("#a9b4d4", [path("M70,360 Q140,220 250,240 Q330,170 420,230 Q490,250 532,340 L532,380 L70,380 Z")],
                  d=0.5, edge=1.0, wob=0.4))
    b.append(wash("#86b07a", [path("M70,380 Q170,300 290,330 Q400,280 532,360 L532,410 L70,410 Z")], d=0.6, edge=1.0, wob=0.4))
    b.append(wash("#9cc6e0", [path("M70,410 Q300,392 532,410 Q532,470 300,474 Q70,470 70,410 Z")], d=0.55, wob=0.4))
    b.append(ink("#6f97b6", [path("M140,432 Q170,428 200,432 M330,446 Q360,442 390,446 M240,456 Q260,452 280,456")], d=0.4, w=3, wob=0.4))
    b.append(wash("#b6d48a", [path("M70,470 Q200,450 340,470 Q450,460 532,480 Q520,530 300,534 Q90,530 70,470 Z")], d=0.6, wob=0.4))
    trees = [(150, 452, "#f2a7b8"), (196, 446, "#a6cf7a"), (420, 456, "#f2a7b8"), (466, 462, "#a6cf7a"), (380, 466, "#f6cf6a")]
    b.append(ink("#8a6a4a", [path(" ".join(f"M{x},{y} L{x},{y + 30}" for x, y, _ in trees))], d=0.6, w=4, wob=0.2))
    for col in {c for _, _, c in trees}:
        b.append(wash(col, [circle(x, y - 6, 22) for x, y, c in trees if c == col], d=0.75, edge=1.1, wob=0.35))
    b.append(wash("#f7f2e8", [path("M270,424 L320,424 L312,436 L278,436 Z")], d=0.3, edge=1.6))
    b.append(ink("#c0503a", [path("M294,424 L294,404 L310,420")], d=0.6, w=2, wob=0.1))
    return svg(600, 600, "".join(b))


# ======================================================================= May
def may_ladybug():
    b = backdrop(BUTTER, 300, 300, 228)
    b.append(wash("#f6c85a", [circle(140, 140, 42)], d=0.7, edge=1.0, wob=0.3))
    b.append(ink("#e0a63a", [path(" ".join(f"M{140 + 56*math.cos(a):.0f},{140 + 56*math.sin(a):.0f} "
                                            f"L{140 + 74*math.cos(a):.0f},{140 + 74*math.sin(a):.0f}"
                                            for a in [i * math.pi / 4 for i in range(8)]))], d=0.6, w=4, wob=0.3))
    blanket = "M90,330 L470,262 L540,476 L120,540 Z"
    left = path("M168,394 Q236,360 300,384 L300,474 Q236,452 168,484 Z")
    right = path("M300,384 Q364,360 432,380 L432,470 Q364,452 300,474 Z")
    b.append(reserve([left, right]))
    clip = f'<clipPath id="bl"><path d="{blanket}"/></clipPath>'
    stripes = [f'<path d="M{x},200 L{x + 60},600 L{x + 90},600 L{x + 30},200 Z"/>' for x in range(40, 600, 60)]
    stripes += [f'<path d="M0,{y} L600,{y - 80} L600,{y - 52} L0,{y + 28} Z"/>' for y in range(300, 680, 56)]
    b.append(wash("#e9858a", [path(blanket)], d=0.35, wob=0.4, extra='keepout="1"'))
    b.append(wash("#e9858a", [clip + '<g clip-path="url(#bl)">' + "".join(stripes) + "</g>"], d=0.35, wob=0.3,
                  extra='keepout="1"'))
    b.append(wash("#efe6d4", [left, right], d=0.3, edge=1.6, wob=0.3))
    b.append(wash("#c9bba0", [path("M290,384 Q300,380 310,384 L310,474 Q300,470 290,474 Z")], d=0.35, soft=0.2))
    b.append(ink("#a9b4c8", [path(" ".join(f"M{186},{404 + k*14 - k*2} Q236,{386 + k*14} 284,{400 + k*14}" for k in range(5)))],
                 d=0.5, w=2, wob=0.3))
    b.append(wash("#d63a34", [path("M354,412 a24,20 0 1,1 48,0 Z")], d=0.85, edge=1.0, wob=0.25))
    b.append(wash("#2a1f1c", [path("M346,412 a10,10 0 1,1 16,-4 Z"), circle(366, 400, 4), circle(388, 398, 4), circle(384, 410, 3.5)],
                  d=0.9, wob=0.1, extra='dry="0"'))
    b.append(ink("#2a1f1c", [path("M378,392 L378,412 M346,400 Q340,390 344,384 M352,398 Q352,388 358,384")], d=0.7, w=2, wob=0.1))
    return svg(600, 600, "".join(b))


def may_jar():
    b = backdrop(ROSE, 300, 300, 225, [(BUTTER, 470, 160, 50)])
    b.append(shadow(300, 506, 130, 13))
    jar = path("M206,210 L394,210 Q412,228 410,262 L410,470 Q410,500 380,500 L220,500 Q190,500 190,470 L190,262 Q188,228 206,210 Z")
    b.append(wash("#dbe6ee", [jar], d=0.3, edge=1.6, wob=0.3))
    rng = random.Random(5)
    cols = ["#f4a7b4", "#f6d36a", "#9ec8ea", "#a6d4a8", "#f2b77a", "#c9b2e6"]
    notes = {c: [] for c in cols}
    for row in range(7):
        y = 478 - row * 30
        for k in range(5):
            x = 222 + k * 40 + (row % 2) * 18 + rng.uniform(-6, 6)
            if x > 384:
                continue
            notes[rng.choice(cols)].append(G([rrect(-16, -10, 16, 10, 4)], f"translate({x:.0f},{y + rng.uniform(-4, 4):.0f}) "
                                                                             f"rotate({rng.uniform(-35, 35):.0f})"))
    for c, shapes in notes.items():
        b.append(wash(c, shapes, d=0.7, edge=1.2, wob=0.25))
    b.append(wash("#e05a6a", [heart(250, 260, 0.9), heart(340, 248, 0.8), heart(300, 232, 0.6)], d=0.75, wob=0.2))
    b.append(wash("#d6b04a", [rrect(200, 172, 400, 212, 8)], d=0.8, edge=1.1, wob=0.25))
    b.append(ink("#a88428", [path("M206,184 L394,184 M206,198 L394,198")], d=0.4, w=2, wob=0.2))
    b.append(wash("#e88aa0", [path("M300,192 Q262,160 250,186 Q262,206 300,192 Z"), path("M300,192 Q338,160 350,186 Q338,206 300,192 Z"),
                              path("M296,194 Q284,226 272,236 L282,240 Q296,222 300,198 Z"),
                              path("M304,194 Q316,226 328,236 L318,240 Q304,222 300,198 Z")], d=0.8, wob=0.3))
    b.append(wash("#c95a74", [circle(300, 192, 9)], d=0.8, wob=0.2))
    b.append(ink("#b9c7d4", [path("M214,280 L214,440 M226,300 L226,360")], d=0.5, w=5, wob=0.3))
    return svg(600, 600, "".join(b))


def may_grill():
    b = backdrop(PEACH, 300, 300, 230)
    b.append(ink("#8a7a6a", [path("M60,120 Q300,190 540,120")], d=0.5, w=2, wob=0.3))
    b.append(wash("#f6d36a", [circle(60 + i * 60, 120 + 70 * (1 - ((i * 60 - 240) / 240) ** 2) * 0.55, 9) for i in range(1, 8)],
                  d=0.75, soft=0.1))
    b.append(shadow(290, 500, 210, 14))
    b.append(ink("#4a4a52", [path("M210,380 L178,494 M290,388 L290,494 M262,384 L322,476")], d=0.8, w=6, wob=0.15))
    b.append(wash("#4a4a52", [circle(178, 494, 10), circle(322, 482, 10)], d=0.8, wob=0.1))
    b.append(wash("#d0453a", [path("M150,306 L330,306 Q330,396 240,396 Q150,396 150,306 Z")], d=0.82, edge=1.1, wob=0.3))
    b.append(wash("#f2a090", [ellipse(206, 334, 20, 9, rot=-20)], d=0.4, soft=0.3))
    b.append(ink("#3a3a42", [path("M142,304 L338,304")], d=0.85, w=5, wob=0.1))
    b.append(wash("#c47a3a", [rrect(170, 280, 206, 300, 9), rrect(214, 282, 250, 300, 9), rrect(260, 278, 304, 300, 10)],
                  d=0.8, edge=1.1, wob=0.3))
    b.append(ink("#7a3a1a", [path("M178,290 L196,290 M222,292 L240,292 M270,288 L294,288")], d=0.5, w=3, wob=0.2))
    b.append(ink("#a9a3b0", [path("M200,262 Q186,240 204,222 Q220,204 206,182 M256,256 Q244,232 262,212 Q278,194 264,170")],
                 d=0.45, w=4, wob=0.5))
    b.append(wash("#6fae5a", [circle(400, 404, 24), circle(432, 398, 26), circle(462, 404, 22), circle(418, 388, 18),
                              circle(448, 386, 18)], d=0.7, edge=1.1, wob=0.35))
    b.append(wash("#e04a3c", [circle(414, 400, 9), circle(452, 396, 9), circle(434, 410, 8)], d=0.85, wob=0.15))
    b.append(wash("#e9c64a", [ellipse(400, 392, 6, 4), ellipse(470, 398, 6, 4)], d=0.6, wob=0.15))
    b.append(wash("#b8c8d8", [path("M370,410 L494,410 Q494,476 432,476 Q370,476 370,410 Z")], d=0.6, edge=1.2, wob=0.3))
    b.append(ink("#7f8da0", [path("M380,424 Q432,436 484,424")], d=0.4, w=2, wob=0.2))
    return svg(600, 600, "".join(b))


def may_stage():
    b = backdrop(BUTTER, 300, 300, 230)
    beam = path("M276,100 L324,100 L404,430 Q300,456 196,430 Z")
    b.append(reserve([beam]))
    b.append(wash("#3d4a66", [rrect(140, 150, 460, 420, 6)], d=0.75, edge=1.0, wob=0.35, extra='keepout="1"'))
    b.append(wash("#c08a5a", [path("M100,420 L500,420 L530,480 Q300,500 70,480 Z")], d=0.75, edge=1.0, wob=0.3, extra='keepout="1"'))
    b.append(ink("#8a5a3a", [path("M110,440 L490,440 M96,460 L506,460")], d=0.35, w=2, wob=0.2))
    b.append(wash("#f9eaa8", [beam], d=0.4, soft=0.25))
    b.append(wash("#f6d36a", [ellipse(300, 436, 104, 20)], d=0.5, soft=0.3))
    b.append(wash("#3a3f4a", [path("M264,72 L336,72 L330,104 L270,104 Z")], d=0.85, wob=0.2, extra='dry="0"'))
    curtains = [path("M100,130 L210,130 Q206,230 178,300 Q150,360 172,430 L100,430 Z"),
                path("M500,130 L390,130 Q394,230 422,300 Q450,360 428,430 L500,430 Z")]
    b.append(wash("#c7303c", curtains, d=0.85, edge=1.1, wob=0.35))
    b.append(ink("#8f1f2a", [path("M124,150 Q130,300 120,420 M150,150 Q152,260 140,420 M476,150 Q470,300 480,420 M450,150 Q448,260 460,420")],
                 d=0.45, w=3, wob=0.4))
    swag = "M92,120 L508,120 L508,150 " + " ".join(f"Q{508 - 52*i - 26},{186} {508 - 52*(i+1)},150" for i in range(8)) + " Z"
    b.append(wash("#a5222e", [path(swag)], d=0.85, edge=1.1, wob=0.3))
    b.append(wash("#e6b84a", [circle(178, 300, 9), circle(422, 300, 9)], d=0.85, wob=0.15))
    b.append(wash("#f6d36a", [circle(x, 478, 6) for x in range(130, 480, 44)], d=0.8, soft=0.1))
    b.append(wash("#f0b94a", [path("M300,236 L310,262 L338,262 L316,278 L324,304 L300,288 L276,304 L284,278 L262,262 L290,262 Z")],
                  d=0.75, wob=0.2))
    return svg(600, 600, "".join(b))


def may_guitar():
    b = backdrop(SKY, 300, 300, 228, [(PEACH, 140, 460, 50)])
    tf = "rotate(-32 300 320)"
    body = [circle(300, 410, 92), circle(300, 290, 70), path("M236,330 L364,330 L364,380 L236,380 Z")]
    b.append(wash("#e0a058", [G(body, tf)], d=0.78, edge=1.2, wob=0.3, gran=0.15))
    b.append(wash("#7a4a2a", [G([rrect(284, 60, 316, 300, 6), rrect(276, 28, 324, 76, 10)], tf)], d=0.82, edge=1.1, wob=0.25))
    b.append(wash("#3a2618", [G([circle(300, 336, 32), rrect(270, 432, 330, 446, 5)], tf)], d=0.85, wob=0.15, extra='dry="0"'))
    b.append(ink("#e8dcc8", [G([path("M292,80 L292,440 M300,80 L300,440 M308,80 L308,440")], tf)], d=0.7, w=1.5, wob=0.05))
    b.append(ink("#d8c8a8", [G([circle(286, 42, 3), circle(314, 42, 3), circle(286, 60, 3), circle(314, 60, 3)], tf)], d=0.8, w=3))
    notes = [(430, 170, "#d0453a"), (470, 240, "#4a77a8"), (140, 210, "#8e5c9a")]
    for x, y, c in notes:
        b.append(wash(c, [ellipse(x, y, 13, 10, rot=-20)], d=0.85, wob=0.15, extra='dry="0"'))
        b.append(ink(c, [path(f"M{x + 11},{y - 3} L{x + 11},{y - 52} Q{x + 26},{y - 40} {x + 30},{y - 28}")], d=0.85, w=4, wob=0.1))
    return svg(600, 600, "".join(b))


# ======================================================================= June
def jun_pickles():
    b = backdrop(BUTTER, 300, 300, 225, [(MINT, 460, 450, 52)])
    b.append(shadow(300, 506, 130, 13))
    jar = path("M206,210 L394,210 Q412,228 410,262 L410,470 Q410,500 380,500 L220,500 Q190,500 190,470 L190,262 Q188,228 206,210 Z")
    b.append(wash("#dbe6ee", [jar], d=0.3, edge=1.6, wob=0.3))
    b.append(wash("#e2e6a8", [path("M196,262 Q300,252 404,262 L404,470 Q404,494 380,494 L220,494 Q196,494 196,470 Z")],
                  d=0.45, wob=0.3))
    pk = [(234, 424, -3, 72), (280, 416, 2, 80), (326, 426, -2, 70), (370, 420, 3, 76)]
    b.append(wash("#7fa042", [G([rrect(-19, -h, 19, h, 19)], f"translate({x},{y}) rotate({r})") for x, y, r, h in pk],
                  d=0.78, edge=1.2, wob=0.3, gran=0.2))
    b.append(solid(ink("#5a7a2a", [circle(x + dx, y + dy, 2.2) for x, y, _, _ in pk for dx, dy in ((-7, -44), (6, -16), (-6, 12), (7, 40))],
                       d=0.7, w=3, wob=0.05)))
    b.append(ink("#4f7a3a", [path("M300,300 L284,272 M300,300 L316,274 M300,300 L302,266 M300,300 L276,290 M300,300 L326,290"),
                             path("M300,300 Q304,320 302,336")], d=0.7, w=2.5, wob=0.3))
    b.append(wash("#f5eee0", [ellipse(302, 300, 10, 13), ellipse(314, 302, 8, 11)], d=0.45, edge=1.5))
    b.append(wash("#9aa3b0", [rrect(200, 190, 400, 214, 6)], d=0.75, wob=0.25))
    cloth = path("M196,194 Q190,150 230,138 Q300,124 370,138 Q410,150 404,194 Q300,206 196,194 Z")
    b.append(wash("#e05a5a", [cloth], d=0.35, wob=0.3))
    clip = '<clipPath id="ck"><path d="M196,194 Q190,150 230,138 Q300,124 370,138 Q410,150 404,194 Q300,206 196,194 Z"/></clipPath>'
    chk = [f'<rect x="{x}" y="120" width="16" height="90"/>' for x in range(196, 410, 32)]
    chk += [f'<rect x="180" y="{y}" width="240" height="14"/>' for y in range(132, 210, 28)]
    b.append(wash("#e05a5a", [clip + '<g clip-path="url(#ck)">' + "".join(chk) + "</g>"], d=0.45, wob=0.2))
    b.append(ink("#c9a24a", [path("M196,196 Q300,210 404,196")], d=0.8, w=4, wob=0.2))
    return svg(600, 600, "".join(b))


def jun_froyo():
    b = backdrop(MINT, 300, 300, 225, [(ROSE, 140, 160, 46)])
    b.append(shadow(300, 504, 110, 12))
    cup = path("M200,318 L400,318 L370,496 Q368,504 358,504 L242,504 Q232,504 230,496 Z")
    b.append(wash("#f2a7b8", [cup], d=0.7, edge=1.1, wob=0.3))
    clip = '<clipPath id="cp"><path d="M200,318 L400,318 L370,496 Q368,504 358,504 L242,504 Q232,504 230,496 Z"/></clipPath>'
    b.append(wash("#e05a7a", [clip + '<g clip-path="url(#cp)">' + "".join(
        f'<path d="M{x},310 L{x + 14},310 L{x + 4},510 L{x - 10},510 Z"/>' for x in range(210, 410, 40)) + "</g>"], d=0.45, wob=0.2))
    b.append(wash("#f8e8ec", [path("M206,320 Q196,276 236,270 Q226,226 270,222 Q266,180 300,168 Q318,150 314,130 "
                                   "Q344,160 334,186 Q374,196 362,232 Q402,246 394,282 Q410,300 394,320 Z")],
                  d=0.45, edge=1.5, wob=0.35))
    b.append(ink("#e3b6c0", [path("M236,272 Q300,290 362,262 M270,224 Q310,238 336,214 M220,304 Q300,320 386,300")],
                 d=0.6, w=3, wob=0.3))
    rng = random.Random(11)
    sprinkles = {c: [] for c in ("#e04a5a", "#4a90d0", "#f0b94a", "#6fae5a")}
    for _ in range(22):
        x, y = rng.uniform(232, 372), rng.uniform(196, 306)
        if (x - 300) ** 2 / 90 ** 2 + (y - 290) ** 2 / 120 ** 2 > 1:
            continue
        a = rng.uniform(0, math.pi)
        sprinkles[rng.choice(list(sprinkles))].append(f"M{x:.0f},{y:.0f} l{8*math.cos(a):.1f},{8*math.sin(a):.1f}")
    for c, ds in sprinkles.items():
        b.append(solid(ink(c, [path(" ".join(ds))], d=0.85, w=4.5, wob=0.05)))
    b.append(wash("#e03a4a", [path("M340,244 Q356,226 372,244 Q372,266 356,276 Q340,266 340,244 Z"),
                              path("M226,286 Q240,270 254,286 Q254,304 240,312 Q226,304 226,286 Z")], d=0.82, wob=0.2))
    b.append(wash("#4a5a9a", [circle(286, 210, 9), circle(300, 262, 9), circle(318, 280, 8)], d=0.85, wob=0.1))
    b.append(wash("#f7c8d4", [G([rrect(-9, -90, 9, 0, 9), ellipse(0, -96, 18, 22)], "translate(372,300) rotate(28)")],
                  d=0.6, edge=1.4, wob=0.25))
    return svg(600, 600, "".join(b))


def jun_tennis():
    b = backdrop(SKY, 300, 300, 228, [(BUTTER, 150, 450, 52)])
    tf = "rotate(-35 300 300)"
    b.append(ink("#3f7fb0", [G([ellipse(300, 230, 98, 128)], tf)], d=0.85, w=20, wob=0.15))
    clip = '<clipPath id="rk"><ellipse cx="300" cy="230" rx="90" ry="120"/></clipPath>'
    grid = [f'<path d="M{x},90 L{x},370"/>' for x in range(222, 380, 20)] + [f'<path d="M200,{y} L400,{y}"/>' for y in range(118, 352, 20)]
    b.append(ink("#9aa8b8", [G([clip, '<g clip-path="url(#rk)">' + "".join(grid) + "</g>"], tf)], d=0.6, w=2, wob=0.05))
    b.append(wash("#3f7fb0", [G([path("M286,356 L314,356 L310,420 L290,420 Z")], tf)], d=0.8, wob=0.2))
    b.append(wash("#f2eee6", [G([rrect(284, 416, 316, 540, 10)], tf)], d=0.35, edge=1.5, wob=0.2))
    b.append(ink("#c8b8a0", [G([path(" ".join(f"M286,{y} L314,{y + 12}" for y in range(426, 530, 16)))], tf)], d=0.6, w=2, wob=0.1))
    seam = [stroke("M384,400 Q420,440 466,428", 8), stroke("M382,470 Q412,448 452,476", 8)]
    b.append(reserve(seam))
    b.append(shadow(430, 512, 60, 10))
    b.append(wash("#d6e04a", [circle(424, 444, 52)], d=0.85, edge=1.1, wob=0.3, extra='keepout="1"'))
    b.append(wash("#a8b030", [ellipse(442, 466, 26, 18)], d=0.3, soft=0.3, extra='keepout="1"'))
    return svg(600, 600, "".join(b))


def jun_popcorn():
    b = backdrop(SKY, 300, 300, 225, [(ROSE, 470, 160, 48)])
    b.append(shadow(300, 506, 130, 13))
    box = path("M196,262 L404,262 L376,500 L224,500 Z")
    clip = '<clipPath id="pb"><path d="M196,262 L404,262 L376,500 L224,500 Z"/></clipPath>'
    stripes = [f'<path d="M{x},250 L{x + 28},250 L{x + 22},510 L{x + 2},510 Z"/>' for x in range(196, 410, 52)]
    b.append(wash("#d84a40", [clip + '<g clip-path="url(#pb)">' + "".join(stripes) + "</g>"], d=0.82, wob=0.25))
    b.append(ink("#c8a8a0", [path("M196,262 L224,500 L376,500 L404,262")], d=0.35, w=2.5, wob=0.2))
    rng = random.Random(3)
    pops = []
    for _ in range(26):
        x, y = rng.uniform(206, 394), rng.uniform(186, 262)
        if abs(x - 300) > 100 - (262 - y) * 0.35:
            continue
        pops.append((x, y))
    pops += [(150, 486), (440, 492), (470, 470), (178, 470)]
    kernels = [G([circle(0, 0, 15), circle(12, -6, 12), circle(-10, -10, 11), circle(4, 10, 11)],
                 f"translate({x:.0f},{y:.0f}) rotate({rng.uniform(0, 360):.0f})") for x, y in pops]
    b.append(wash("#f7eccc", kernels, d=0.55, edge=1.6, wob=0.3))
    b.append(wash("#f0c050", [ellipse(x + 4, y + 4, 6, 4) for x, y in pops[::2]], d=0.5, soft=0.2))
    b.append(ink("#d8b878", [G([path("M-6,0 q6,-8 12,0 M4,8 q4,-4 8,0")], f"translate({x:.0f},{y:.0f})") for x, y in pops[1::3]],
                 d=0.5, w=2, wob=0.2))
    return svg(600, 600, "".join(b))


def jun_gift():
    b = backdrop(BUTTER, 300, 300, 228, [(ROSE, 130, 160, 46)])
    b.append(shadow(300, 506, 170, 14))
    ribbon = [path("M282,252 L318,252 L318,500 L282,500 Z"), path("M150,330 L450,330 L450,362 L150,362 Z"),
              path("M300,244 Q236,170 218,214 Q212,254 300,250 Z"), path("M300,244 Q364,170 382,214 Q388,254 300,250 Z"),
              circle(300, 246, 16)]
    b.append(reserve(ribbon))
    b.append(wash("#7fbdb4", [rrect(170, 290, 430, 500, 8)], d=0.78, edge=1.1, wob=0.3, extra='keepout="1"'))
    b.append(wash("#5f9e96", [rrect(156, 252, 444, 300, 8)], d=0.82, edge=1.1, wob=0.3, extra='keepout="1"'))
    b.append(wash("#e9708a", ribbon[:2], d=0.82, edge=1.1, wob=0.25))
    b.append(wash("#e9708a", ribbon[2:4], d=0.82, edge=1.2, wob=0.3))
    b.append(wash("#c94a68", [circle(300, 246, 16), ellipse(256, 222, 14, 8, rot=30), ellipse(344, 222, 14, 8, rot=-30)], d=0.7, wob=0.2))
    b.append(wash("#e9708a", [path("M292,256 Q270,290 256,306 L270,312 Q290,292 300,262 Z"),
                              path("M308,256 Q330,290 344,306 L330,312 Q310,292 300,262 Z")], d=0.75, wob=0.2, extra='keepout="1"'))
    conf = [(120, 300, "#4a90d0"), (480, 290, "#f0b94a"), (150, 420, "#e04a5a"), (470, 410, "#6fae5a"), (200, 170, "#f0b94a"),
            (420, 150, "#8e5c9a"), (110, 230, "#e9708a"), (490, 220, "#4a90d0")]
    for x, y, c in conf:
        b.append(wash(c, [G([rrect(-6, -3, 6, 3, 2)], f"translate({x},{y}) rotate({(x * 7) % 90})")], d=0.8, wob=0.1, extra='dry="0"'))
    return svg(600, 600, "".join(b))


# ======================================================================= July
def jul_lavender():
    b = backdrop(LILAC, 300, 300, 230, [(PEACH, 470, 450, 48)])
    tops = [(200, 120), (236, 100), (272, 92), (308, 92), (344, 100), (380, 116), (412, 140), (176, 150)]
    tie = (300, 380)
    stems = " ".join(f"M{tie[0] + (x - 300) * 0.08:.0f},{tie[1]} Q{(x + 300) / 2:.0f},{(y + 380) / 2 + 20:.0f} {x},{y + 70}"
                     for x, y in tops)
    stems += " M300,380 L280,520 M300,380 L296,524 M300,380 L314,522 M300,380 L330,516 M300,380 L264,512"
    b.append(ink("#7a9a5a", [path(stems)], d=0.7, w=3.5, wob=0.3))
    buds = []
    for x, y in tops:
        for k in range(7):
            yy = y + k * 11
            buds.append(ellipse(x - 6 + (k % 2) * 12, yy, 6.5, 8, rot=(-25 if k % 2 else 25)))
        buds.append(ellipse(x, y - 8, 5, 7))
    b.append(wash("#8e72c4", buds, d=0.75, edge=1.1, wob=0.25, gran=0.15))
    b.append(wash("#b9a2e0", [ellipse(x, y + 30, 10, 36) for x, y in tops], d=0.3, soft=0.3))
    b.append(wash("#f2cf6a", [path("M282,372 L318,372 L320,396 L280,396 Z"),
                              path("M300,384 Q256,340 244,372 Q246,404 300,388 Z"), path("M300,384 Q344,340 356,372 Q354,404 300,388 Z"),
                              path("M292,394 Q280,430 262,452 L274,458 Q294,432 302,398 Z"),
                              path("M308,394 Q322,428 342,448 L330,456 Q310,432 298,398 Z")], d=0.75, edge=1.1, wob=0.25))
    b.append(wash("#d4a63a", [circle(300, 384, 10)], d=0.7, wob=0.2))
    return svg(600, 600, "".join(b))


def jul_tube():
    b = backdrop(MINT, 300, 300, 230, [(SKY, 470, 150, 46)])
    b.append(wash("#6fae5a", [circle(x, y, r) for x, y, r in ((110, 210, 44), (170, 186, 52), (240, 200, 46), (380, 196, 50),
                                                               (450, 180, 54), (510, 212, 40), (310, 214, 40))],
                  d=0.62, edge=1.0, wob=0.35))
    b.append(ink("#7a5a3a", [path("M170,230 L170,262 M380,240 L380,262 M450,226 L450,262")], d=0.6, w=5, wob=0.2))
    b.append(wash("#c7b48a", [path("M70,262 Q300,246 532,262 L532,280 Q300,270 70,280 Z")], d=0.6, wob=0.4))
    t1 = path("M160,400 a96,44 0 1,0 192,0 a96,44 0 1,0 -192,0 Z M212,396 a44,18 0 1,0 88,0 a44,18 0 1,0 -88,0 Z",
              'fill-rule="evenodd"')
    t2 = path("M336,336 a78,36 0 1,0 156,0 a78,36 0 1,0 -156,0 Z M378,332 a36,14 0 1,0 72,0 a36,14 0 1,0 -72,0 Z",
              'fill-rule="evenodd"')
    b.append(reserve([t1, t2]))
    b.append(wash("#8cc4d8", [path("M60,280 Q300,268 540,280 Q548,420 520,470 Q300,530 80,470 Q52,420 60,280 Z")],
                  d=0.6, edge=1.0, wob=0.4, extra='keepout="1"'))
    b.append(ink("#5a9ab8", [path("M140,452 Q256,476 370,452 M190,470 Q256,486 320,470 M330,376 Q414,396 500,376 M100,320 Q130,316 160,320 "
                                  "M440,440 Q470,436 500,440")], d=0.45, w=3, wob=0.4))
    b.append(wash("#ec7a5c", [t1], d=0.85, edge=1.1, wob=0.25))
    b.append(wash("#f2c64a", [t2], d=0.85, edge=1.1, wob=0.25))
    return svg(600, 600, "".join(b))


def jul_wine():
    b = backdrop(PEACH, 300, 300, 230, [(BUTTER, 160, 150, 50)])
    b.append(wash("#a9b4d4", [path("M70,330 Q170,250 280,282 Q390,230 532,300 L532,360 L70,360 Z")], d=0.45, wob=0.4))
    b.append(wash("#9cc27a", [path("M70,350 Q200,310 320,334 Q430,312 532,346 Q540,450 470,500 Q300,540 130,500 Q60,450 70,350 Z")],
                  d=0.55, edge=1.0, wob=0.4))
    hill = "M70,350 Q200,310 320,334 Q430,312 532,346 Q540,450 470,500 Q300,540 130,500 Q60,450 70,350 Z"
    b.append(ink("#5f8a4a", [f'<clipPath id="vh"><path d="{hill}"/></clipPath><g clip-path="url(#vh)">'
                             + path(" ".join(f"M60,{y} Q300,{y - 20} 540,{y}" for y in (378, 402, 430, 464, 504))) + "</g>"],
                 d=0.45, w=3, wob=0.4))

    def glass(tf):
        return G([path("M-50,-130 Q-56,-40 0,-20 Q56,-40 50,-130 Z"), path("M-4,-22 L4,-22 L4,60 L-4,60 Z"),
                  ellipse(0, 64, 40, 9)], tf)

    gl, gr = "translate(252,330) rotate(-12)", "translate(348,330) rotate(12)"
    b.append(wash("#e6ecf2", [glass(gl), glass(gr)], d=0.35, edge=1.6, wob=0.25))
    wine = lambda tf: G([path("M-53,-80 Q-48,-34 0,-22 Q48,-34 53,-80 Q0,-70 -53,-80 Z")], tf)
    b.append(wash("#9b2d3a", [wine(gl), wine(gr)], d=0.8, edge=1.1, wob=0.25))
    b.append(ink("#8a94a6", [glass(gl), glass(gr)], d=0.5, w=2.5, wob=0.15))
    b.append(ink("#e0a63a", [path("M300,180 L300,154 M276,190 L262,170 M324,190 L338,170")], d=0.75, w=4, wob=0.2))
    return svg(600, 600, "".join(b))


def jul_filmreel():
    b = backdrop(ROSE, 300, 300, 228, [(SKY, 470, 450, 50)])
    b.append(shadow(290, 480, 170, 13))
    holes = " ".join(f"M{250 + 62*math.cos(a) - 26:.1f},{250 + 62*math.sin(a):.1f} a26,26 0 1,0 52,0 a26,26 0 1,0 -52,0 Z"
                     for a in [math.radians(-90 + 72 * i) for i in range(5)])
    reel = path(f"M110,250 a140,140 0 1,0 280,0 a140,140 0 1,0 -280,0 Z {holes} M240,250 a10,10 0 1,0 20,0 a10,10 0 1,0 -20,0 Z",
                'fill-rule="evenodd"')
    b.append(wash("#6a7488", [reel], d=0.82, edge=1.1, wob=0.25, gran=0.2))
    b.append(ink("#4a5262", [circle(250, 250, 118), circle(250, 250, 28)], d=0.4, w=3, wob=0.2))
    sprock = " ".join(f"M{x},{-30} l12,0 l0,9 l-12,0 Z M{x},{21} l12,0 l0,9 l-12,0 Z" for x in range(8, 236, 26))
    strip = path(f"M0,-36 L240,-36 L240,36 L0,36 Z {sprock}", 'fill-rule="evenodd"')
    b.append(wash("#4a3b2e", [G([strip], "translate(330,350) rotate(18)")], d=0.75, wob=0.25))
    b.append(wash("#f2c46a", [G([rrect(16 + 52 * k, -16, 58 + 52 * k, 16, 3) for k in range(4)], "translate(330,350) rotate(18)")],
                  d=0.5, wob=0.2))
    tk = path("M80,420 L230,420 Q230,434 240,438 L240,466 Q230,470 230,484 L80,484 Q80,470 70,466 L70,438 Q80,434 80,420 Z")
    b.append(wash("#f2b46a", [G([tk], "rotate(-10 155 452)")], d=0.78, edge=1.1, wob=0.25))
    b.append(ink("#b06a2a", [G([path("M96,428 L96,476"), path("M210,428 L210,476")], "rotate(-10 155 452)")], d=0.5, w=2, wob=0.1))
    b.append(solid(ink("#7a3a1a", [G([text(154, 462, "ADMIT ONE", 26)], "rotate(-10 155 452)")], d=0.8, wob=0.05)))
    return svg(600, 600, "".join(b))


def jul_burrito():
    b = backdrop(BUTTER, 300, 300, 228, [(MINT, 470, 160, 48)])
    b.append(shadow(300, 506, 150, 14))
    inner = ellipse(300, 236, 66, 28)
    b.append(reserve([inner]))
    tortilla = path("M220,236 a80,36 0 1,0 160,0 a80,36 0 1,0 -160,0 Z M220,236 L220,320 L380,320 L380,236 Z")
    b.append(wash("#eccf94", [ellipse(300, 236, 80, 36), path("M220,236 L220,316 L380,316 L380,236 Z")], d=0.72, edge=1.1, wob=0.3,
                  extra='keepout="1"'))
    b.append(wash("#f2ead2", [inner], d=0.5, wob=0.25))
    rng = random.Random(9)
    fill = {"#5a3a2a": [], "#d84a3a": [], "#7fae4a": [], "#f2c64a": []}
    for _ in range(40):
        a, r = rng.uniform(0, 2 * math.pi), rng.uniform(0, 0.88) ** 0.5
        x, y = 300 + 60 * r * math.cos(a), 236 + 24 * r * math.sin(a)
        c = rng.choice(list(fill))
        fill[c].append(ellipse(round(x), round(y), 7 if c != "#5a3a2a" else 5, 5 if c != "#5a3a2a" else 4))
    for c, s in fill.items():
        b.append(wash(c, s, d=0.8, wob=0.15, extra='dry="0"'))
    foil = path("M212,300 L232,286 L250,302 L270,284 L290,300 L310,284 L330,302 L350,286 L370,300 L390,288 "
                "L392,478 Q392,500 370,500 L230,500 Q208,500 208,478 Z")
    b.append(wash("#bcc4d2", [foil], d=0.7, edge=1.3, wob=0.3, gran=0.2))
    b.append(ink("#8790a3", [path("M230,330 L262,360 L240,400 M300,320 L320,372 L298,430 M350,330 L372,372 M260,440 L300,470 L350,452")],
                 d=0.45, w=2, wob=0.3))
    b.append(wash("#9cc44a", [path("M420,460 a46,46 0 0,1 92,0 Z")], d=0.8, edge=1.1, wob=0.25))
    b.append(wash("#e6f0b0", [path("M430,458 a36,36 0 0,1 72,0 Z")], d=0.6, wob=0.2))
    b.append(ink("#9cc44a", [path("M466,458 L466,426 M466,458 L442,436 M466,458 L490,436")], d=0.6, w=2, wob=0.1))
    return svg(600, 600, "".join(b))


PIECES = {k: (v, 700) for k, v in list(globals().items()) if k[:4] in ("apr_", "may_", "jun_", "jul_") and callable(v)}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "png"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
