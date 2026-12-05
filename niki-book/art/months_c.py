"""Storybook vignettes for August, September and October.

Run from niki-book/:  python3 art/months_c.py [piece ...]
"""
import math
import os
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, watercolor, svg, wash, ink, path, ellipse, circle, maple  # noqa

KO = 'keepout="1"'
SHADOW = "#9aa3b8"


def reserve(shapes):
    return f'<g reserve="1">{"".join(shapes)}</g>\n'


def shadow(cx, cy, rx, ry=14, d=0.36):
    return wash(SHADOW, [ellipse(cx, cy, rx, ry)], d=d, soft=0.4)


def bd(color, cx=300, cy=300, r=228, extra=(), keepout=False):
    out = [wash(color, [ellipse(cx, cy, r, r * 0.96)], d=0.34, soft=0.55, extra=KO if keepout else "")]
    for c, x, y, rr in extra:
        out.append(wash(c, [ellipse(x, y, rr, rr * 0.85)], d=0.25, soft=0.6, extra=KO if keepout else ""))
    return out


def sparkle(x, y, r):
    return path(f"M{x},{y-r} Q{x},{y} {x+r},{y} Q{x},{y} {x},{y+r} Q{x},{y} {x-r},{y} Q{x},{y} {x},{y-r} Z")


def heart(x, y, s):
    """Heart whose top dip is at (x, y); s ~ half-width."""
    return path(f"M{x},{y} C{x-0.2*s},{y-0.7*s} {x-1.1*s},{y-0.7*s} {x-1.0*s},{y+0.1*s} "
                f"C{x-0.9*s},{y+0.6*s} {x-0.3*s},{y+0.9*s} {x},{y+1.3*s} "
                f"C{x+0.3*s},{y+0.9*s} {x+0.9*s},{y+0.6*s} {x+1.0*s},{y+0.1*s} "
                f"C{x+1.1*s},{y-0.7*s} {x+0.2*s},{y-0.7*s} {x},{y} Z")


def rrect(x0, y0, x1, y1, r):
    return path(f"M{x0+r},{y0} L{x1-r},{y0} Q{x1},{y0} {x1},{y0+r} L{x1},{y1-r} Q{x1},{y1} {x1-r},{y1} "
                f"L{x0+r},{y1} Q{x0},{y1} {x0},{y1-r} L{x0},{y0+r} Q{x0},{y0} {x0+r},{y0} Z")


# ============================================================ AUGUST
def aug_icecream():
    b = bd(PEACH, extra=[(SKY, 470, 170, 55)])
    b.append(shadow(300, 540, 60, 10))
    drip = path("M262,300 Q262,336 270,340 Q278,336 278,304 Z")
    b.append(reserve([drip]))
    cone = path("M236,302 L364,302 L304,528 Q300,536 296,528 Z")
    b.append(wash("#e0a860", [cone], d=0.7, edge=1.1, wob=0.3, gran=0.2, extra=KO))
    clip = '<clipPath id="cone"><path d="M236,302 L364,302 L304,528 Q300,536 296,528 Z"/></clipPath>'
    lines = " ".join(f"M{x},300 L{x+160},540 M{x+160},300 L{x},540" for x in range(140, 380, 30))
    b.append(ink("#b07a38", [clip + f'<g clip-path="url(#cone)">{path(lines)}</g>'], d=0.45, w=2.5, wob=0.3))
    # caramel-banana scoop, its top edge hugging the scoop above
    low = path("M226,304 Q206,290 224,262 Q232,236 250,216.7 A62,62 0 0,0 350,216.7 Q368,236 376,262 "
               "Q394,290 374,304 Q352,316 334,302 Q316,316 300,304 Q284,316 266,302 Q248,316 226,304 Z")
    b.append(wash("#e9b56a", [low, drip], d=0.72, edge=1.1, wob=0.35, gran=0.1))
    b.append(wash("#f6e08a", [ellipse(264, 262, 14, 10), ellipse(330, 276, 13, 9), ellipse(300, 248, 11, 8)], d=0.5, wob=0.2))
    b.append(ink("#b3742e", [path("M236,270 Q262,252 288,272 Q312,290 342,262 Q356,250 366,268")], d=0.5, w=4, wob=0.3))
    top = circle(300, 180, 62)
    b.append(wash("#f2a3b2", [top], d=0.68, edge=1.1, wob=0.35, gran=0.1))
    sprinkles = [("#5aa0d8", "M270,150 l10,-4"), ("#f2c14a", "M310,140 l9,5"), ("#6cbf8a", "M330,176 l-4,10"),
                 ("#5aa0d8", "M286,196 l10,3"), ("#f2c14a", "M262,182 l3,-10"), ("#6cbf8a", "M300,160 l-8,6"),
                 ("#c95a6a", "M326,206 l8,-6")]
    for col, d in sprinkles:
        b.append(solid(ink(col, [path(d)], d=0.75, w=5, wob=0.05)))
    b.append(wash("#d0342c", [circle(304, 112, 13)], d=0.8, wob=0.2))
    b.append(ink("#6b8a4a", [path("M304,100 Q310,84 322,80")], d=0.7, w=3, wob=0.2))
    return svg(600, 600, "".join(b))


def aug_waymo():
    body = path("M150,440 L150,362 Q150,330 182,322 L218,322 L242,240 Q248,222 268,222 L332,222 "
                "Q352,222 358,240 L382,322 L418,322 Q450,330 450,362 L450,440 Q450,460 430,460 "
                "L170,460 Q150,460 150,440 Z")
    b = [reserve([body])]
    b += bd(SKY, extra=[(PEACH, 470, 160, 60)], keepout=True)
    b.append(wash(SHADOW, [ellipse(300, 508, 180, 14)], d=0.36, soft=0.4))
    b.append(wash("#3b3f4a", [rrect(170, 446, 232, 502, 14), rrect(368, 446, 430, 502, 14)], d=0.85, wob=0.2, extra=KO))
    b.append(wash("#dfe4ec", [body], d=0.35, edge=1.2, wob=0.3, gran=0.05))
    b.append(wash("#c3cad6", [path("M150,420 L450,420 L450,440 Q450,460 430,460 L170,460 Q150,460 150,440 Z")],
                  d=0.5, wob=0.2))
    b.append(wash("#8fb4d6", [path("M206,318 L244,248 Q250,236 266,236 L334,236 Q350,236 356,248 L394,318 Z")],
                  d=0.6, edge=1.1, wob=0.25))
    b.append(wash("#5d6573", [path("M276,222 L278,196 Q300,186 322,196 L324,222 Z"),
                              ellipse(158, 344, 10, 16), ellipse(442, 344, 10, 16)], d=0.8, wob=0.2, extra='dry="0"'))
    b.append(wash("#8a93a3", [ellipse(300, 194, 22, 6)], d=0.6, wob=0.15))
    b.append(wash("#f6dc8a", [ellipse(194, 370, 24, 15), ellipse(406, 370, 24, 15)], d=0.75, wob=0.2))
    b += face_kit(300, 360, sc=0.95)
    b.append(ink("#8a93a3", [body], d=0.4, w=2.5, wob=0.25))
    b.append(ink(SOFTINK, [path("M296,170 Q300,160 304,170 M282,158 Q300,138 318,158 M268,146 Q300,116 332,146")],
                 d=0.45, w=3, wob=0.4))
    return svg(600, 600, "".join(b))


def aug_boat():
    cap = path("M330,168 L346,196 L338,192 L330,202 L320,192 L312,198 Z")
    hull = path("M216,404 L388,404 Q382,432 356,440 L246,440 Q226,432 216,404 Z")
    cabin = path("M256,404 L266,374 L316,374 L332,404 Z")
    wake = [stroke("M392,420 Q430,412 466,400", 7), stroke("M392,428 Q430,438 466,446", 7),
            stroke("M150,470 Q180,466 210,470 M380,480 Q410,476 440,480", 5)]
    b = [reserve([cap, hull, cabin] + wake)]
    b += bd(SKY, extra=[(BUTTER, 150, 150, 50)])
    b.append(wash("#b6c3da", [path("M150,346 L300,186 Q330,160 360,186 L490,346 Z")], d=0.6, edge=1.0, wob=0.35, extra=KO))
    b.append(wash("#7fb0d6", [path("M82,350 L518,350 Q512,470 300,520 Q88,470 82,350 Z")], d=0.62, edge=0.9, wob=0.35, extra=KO))
    trees = []
    for x, y, s in ((120, 352, 1.0), (152, 356, 1.3), (186, 352, 0.9), (418, 354, 1.1), (452, 350, 1.4), (486, 354, 0.9)):
        trees.append(path(f"M{x},{y-110*s} L{x+16*s},{y-70*s} L{x+9*s},{y-70*s} L{x+24*s},{y-32*s} L{x+14*s},{y-32*s} "
                          f"L{x+30*s},{y} L{x-30*s},{y} L{x-14*s},{y-32*s} L{x-24*s},{y-32*s} L{x-9*s},{y-70*s} "
                          f"L{x-16*s},{y-70*s} Z"))
    b.append(wash("#4f7d62", trees, d=0.75, edge=1.0, wob=0.3, extra=KO))
    b.append(wash("#e6eaf0", [hull, cabin], d=0.3, edge=1.2, wob=0.25))
    b.append(wash("#d0342c", [path("M220,416 L384,416 Q382,426 378,428 L224,428 Q221,422 220,416 Z")], d=0.8, wob=0.2))
    b.append(wash("#8fb4d6", [path("M272,396 L278,382 L306,382 L314,396 Z")], d=0.6, wob=0.2))
    b.append(ink("#8a93a3", [hull, cabin], d=0.4, w=2.2, wob=0.2))
    b.append(ink("#5b86ad", [path("M120,400 Q140,394 160,400 M440,380 Q460,374 480,380 M200,470 Q220,464 240,470")],
                 d=0.4, w=3, wob=0.4))
    return svg(600, 600, "".join(b))


def aug_picnic():
    basket = path("M156,350 L290,350 L280,440 Q278,452 266,452 L180,452 Q168,452 166,440 Z")
    handle = stroke("M178,352 Q222,280 268,352", 10)
    bread_t = path("M340,392 Q344,350 400,348 Q456,350 460,392 Z")
    sandwich = path("M334,388 L466,388 L466,440 Q466,452 454,452 L346,452 Q334,452 334,440 Z")
    b = [reserve([basket, handle, bread_t, sandwich])]
    b += bd(MINT, extra=[(BUTTER, 470, 150, 55)])
    b.append(wash("#b8c4d6", [path("M110,380 L110,330 L140,330 L140,300 L170,300 L170,340 L200,340 L200,270 L236,270 "
                                   "L236,320 L300,320 L300,250 L330,250 L330,310 L380,310 L380,286 L420,286 L420,334 "
                                   "L460,334 L460,310 L490,310 L490,380 Z")], d=0.45, wob=0.3, extra=KO))
    b.append(ink("#9aa9be", [path("M60,344 Q170,300 280,344 Q390,300 540,344"), path("M60,354 L540,354")], d=0.4, w=3, wob=0.3))
    blanket = path("M150,380 L450,380 L520,510 L80,510 Z")
    b.append(wash("#f6c9c7", [blanket], d=0.55, edge=1.0, wob=0.35, extra=KO))
    clip = '<clipPath id="bl"><path d="M150,380 L450,380 L520,510 L80,510 Z"/></clipPath>'
    st = [path(f"M{150 + i*50 - 12},380 L{150 + i*50 + 12},380 L{80 + i*73.3 + 18},510 L{80 + i*73.3 - 18},510 Z") for i in range(7)]
    st += [path(f"M60,{y} L540,{y} L540,{y+13} L60,{y+13} Z") for y in (392, 424, 458, 494)]
    b.append(wash("#d9545a", [clip + f'<g clip-path="url(#bl)">{"".join(st)}</g>'], d=0.4, wob=0.25, extra=KO))
    b.append(wash("#c98f4f", [basket, handle], d=0.75, edge=1.1, wob=0.3))
    b.append(ink("#8f5f2e", [path("M162,374 L286,374 M164,398 L284,398 M166,422 L282,422 M190,352 L194,450 M222,352 L222,450 "
                                  "M254,352 L250,450")], d=0.45, w=2.5, wob=0.3))
    b.append(wash("#f6cfd2", [path("M170,350 Q200,334 222,350 Q246,334 276,350 Z")], d=0.6, wob=0.2))
    b.append(wash("#e9be78", [bread_t, path("M334,428 L466,428 L466,440 Q466,452 454,452 L346,452 Q334,452 334,440 Z")],
                  d=0.75, wob=0.25))
    b.append(wash("#8fc05a", [path("M334,390 Q350,404 366,392 Q382,406 398,392 Q414,406 430,392 Q446,406 466,392 L466,402 L334,402 Z")],
                  d=0.75, wob=0.2))
    b.append(wash("#e9a5a0", [path("M336,402 L464,402 L464,414 L336,414 Z")], d=0.7, wob=0.2))
    b.append(wash("#d9544a", [path("M336,414 L464,414 L464,428 L336,428 Z")], d=0.75, wob=0.2))
    b.append(ink("#b07a38", [path("M370,366 l6,-3 M400,360 l6,2 M428,368 l5,-4 M386,376 l6,1")], d=0.6, w=3, wob=0.1))
    return svg(600, 600, "".join(b))


def aug_cowboyhat():
    b = bd(BUTTER, extra=[(ROSE, 130, 160, 50)])
    b.append(shadow(300, 470, 190, 16))
    hat = path("M96,372 Q118,414 200,402 Q300,432 400,402 Q482,414 504,372 Q478,338 426,356 L408,350 "
               "Q414,240 382,206 Q350,222 324,214 Q300,232 276,214 Q250,222 218,206 Q186,240 192,350 L174,356 "
               "Q122,338 96,372 Z")
    b.append(wash("#f08cb0", [hat], d=0.7, edge=1.1, wob=0.35, gran=0.12))
    b.append(wash("#c95a86", [path("M174,362 Q300,404 426,362 Q300,392 174,362 Z"), path("M282,226 Q300,250 318,226 Q300,236 282,226 Z")],
                  d=0.35, soft=0.25))
    band = path("M192,318 Q300,346 408,318 L408,346 Q300,374 192,346 Z")
    b.append(reserve([circle(x, 334 + 0.0016 * (x - 300) ** 2 * -1 + 12, 5) for x in range(214, 400, 26)]))
    b.append(wash("#9b2d5a", [band], d=0.8, wob=0.25, extra=KO))
    for x, y, r, c in ((120, 230, 22, "#e8b53e"), (480, 210, 26, "#e8b53e"), (420, 130, 16, "#f08cb0"),
                       (170, 140, 14, "#8fc0e0"), (520, 300, 12, "#f08cb0")):
        b.append(wash(c, [sparkle(x, y, r)], d=0.8, wob=0.15))
    b.append(ink("#c95a86", [path("M214,300 Q206,260 222,226 M386,300 Q394,260 378,226")], d=0.3, w=3, wob=0.4))
    return svg(600, 600, "".join(b))


# ============================================================ SEPTEMBER
def _umbrella(cx, top, r, col):
    canopy = (f"M{cx-r},{top+r*0.55} Q{cx-r*0.95},{top} {cx},{top-r*0.08} Q{cx+r*0.95},{top} {cx+r},{top+r*0.55} "
              + " ".join(f"Q{cx - r + (i+0.5)*2*r/6},{top+r*0.72} {cx - r + (i+1)*2*r/6},{top+r*0.55}" for i in range(6)) + " Z")
    cid = f"u{cx}"
    clip = f'<clipPath id="{cid}"><path d="{canopy}"/></clipPath>'
    wedges = []
    for i in range(0, 6, 2):
        x0, x1 = cx - r + i * 2 * r / 6, cx - r + (i + 1) * 2 * r / 6
        wedges.append(path(f"M{cx},{top-r*0.2} L{x0 - 10},{top+r*0.8} L{x1 + 0},{top+r*0.8} Z"))
    pole = stroke(f"M{cx},{top} L{cx},{top + r*1.9}", 6)
    return [wash("#9a8f86", [pole], d=0.6, wob=0.15),
            wash(col, [clip + f'<g clip-path="url(#{cid})">{"".join(wedges)}</g>'], d=0.8, wob=0.2),
            ink("#b8aca0", [path(canopy)], d=0.35, w=2, wob=0.2),
            shadow(cx, top + r * 1.9, r * 0.75, 9, d=0.3)]


def sep_umbrella():
    b = bd(SKY, extra=[(PEACH, 140, 170, 50)])
    b.append(wash("#ece2d0", [path("M80,420 L520,420 Q510,480 300,520 Q90,480 80,420 Z")], d=0.6, edge=0.9, wob=0.3))
    b.append(ink("#cbbca6", [path("M120,450 L480,450 M150,480 L450,480 M200,420 L170,510 M300,420 L300,520 M400,420 L430,510")],
                 d=0.35, w=2, wob=0.2))
    b.append(wash("#e9dcc3", [path("M96,420 L96,250 L504,250 L504,420 Z")], d=0.45, wob=0.3))
    b.append(wash("#7fa86a", [ellipse(130, 404, 46, 30), ellipse(470, 404, 46, 30), ellipse(300, 410, 60, 22)],
                  d=0.6, edge=1.0, wob=0.4))
    b.append(wash("#5f8f5a", [ellipse(130, 300, 22, 70), ellipse(470, 300, 22, 70)], d=0.6, wob=0.35))
    b += _umbrella(206, 268, 74, "#e07a5a")
    b += _umbrella(394, 262, 80, "#5a8fc9")
    b += _umbrella(300, 300, 64, "#e8b53e")
    return svg(600, 600, "".join(b))


def sep_cake():
    frost = path("M170,300 A130,30 0 0,1 430,300 L430,318 Q420,340 410,318 Q396,346 382,318 Q366,338 350,320 "
                 "Q334,348 318,322 Q300,340 284,322 Q268,348 252,320 Q236,338 220,318 Q204,346 190,318 "
                 "Q180,340 170,318 Z")
    b = [reserve([frost])]
    b += bd(ROSE, extra=[(BUTTER, 470, 170, 60)])
    b.append(wash(SHADOW, [ellipse(300, 492, 190, 14)], d=0.34, soft=0.4))
    b.append(wash("#c8d3e0", [path("M122,452 Q128,488 300,488 Q472,488 478,452 Q470,436 430,434 L430,450 "
                                   "Q300,480 170,450 L170,434 Q130,436 122,452 Z")], d=0.55, wob=0.25))
    b.append(wash("#f3a9bc", [path("M170,300 L430,300 L430,450 Q300,480 170,450 Z")], d=0.62, edge=1.1, wob=0.3, extra=KO))
    b.append(wash("#fbefe0", [frost], d=0.35, edge=1.3, wob=0.25))
    for x, c in ((200, "#5aa0d8"), (248, "#f2c14a"), (300, "#6cbf8a"), (352, "#c95a86"), (400, "#5aa0d8")):
        y = 300 + (1 - ((x - 300) / 130) ** 2) ** 0.5 * 8
        b.append(wash(c, [rrect(x - 7, y - 72, x + 7, y, 4)], d=0.6, wob=0.15))
        b.append(wash("#ffe08a", [ellipse(x, y - 96, 18, 22)], d=0.4, soft=0.6))
        b.append(wash("#f29a3a", [path(f"M{x},{y-112} Q{x+10},{y-92} {x},{y-82} Q{x-10},{y-92} {x},{y-112} Z")],
                      d=0.8, wob=0.1, extra='dry="0"'))
        b.append(ink(INKC, [path(f"M{x},{y-72} L{x},{y-80}")], d=0.6, w=2, wob=0.05))
    for x, y, c in ((200, 380, "#5aa0d8"), (240, 410, "#f2c14a"), (290, 370, "#6cbf8a"), (340, 420, "#c95a86"),
                    (380, 376, "#5aa0d8"), (410, 410, "#f2c14a"), (260, 440, "#c95a86")):
        b.append(solid(ink(c, [path(f"M{x},{y} l8,-4")], d=0.7, w=5, wob=0.05)))
    return svg(600, 600, "".join(b))


def sep_clocktower():
    face = circle(300, 262, 36)
    wins = [path(f"M{x},{y+30} L{x},{y+8} Q{x+10},{y-4} {x+20},{y+8} L{x+20},{y+30} Z") for x, y in ((262, 334), (318, 334), (290, 404))]
    b = [reserve([face])]
    b += bd("#dcc8e6", extra=[(PEACH, 150, 470, 70), (ROSE, 470, 420, 60)])
    b.append(wash("#f3dc8a", [path("M440,110 A50,50 0 1,0 440,210 A30,50 0 1,1 440,110 Z")], d=0.75, wob=0.2))
    for x, y, r in ((150, 160, 12), (200, 110, 8), (500, 250, 9), (380, 90, 7)):
        b.append(wash("#f3dc8a", [sparkle(x, y, r)], d=0.8, wob=0.1))
    b.append(wash("#8a7aa8", [path("M90,500 Q180,450 300,462 Q420,450 510,500 Q470,530 300,532 Q130,530 90,500 Z")],
                  d=0.5, edge=0.9, wob=0.35))
    b.append(wash("#d7a77e", [path("M246,200 L354,200 L354,474 L246,474 Z")], d=0.7, edge=1.0, wob=0.3, extra=KO))
    b.append(wash("#a9785a", [path("M246,200 L354,200 L354,214 L246,214 Z"), path("M240,312 L360,312 L360,322 L240,322 Z")],
                  d=0.6, wob=0.2))
    b.append(wash("#5f4f86", [path("M226,202 L300,84 L374,202 Z")], d=0.8, edge=1.1, wob=0.3))
    b.append(wash("#5f4f86", [path("M298,84 L298,56 L320,64 L298,72")], d=0.8, wob=0.1))
    b.append(wash("#fbefe0", [face], d=0.25, edge=1.4, wob=0.15))
    b.append(solid(ink(INKC, [path("M300,262 L300,240 M300,262 L316,270")], d=0.8, w=3.5, wob=0.05)))
    b.append(ink("#8a6a4a", [face], d=0.5, w=3, wob=0.1))
    b.append(wash("#f3cf6a", wins, d=0.8, wob=0.15))
    b.append(wash("#6a4a3a", [path("M284,474 L284,446 Q300,430 316,446 L316,474 Z")], d=0.8, wob=0.15))
    return svg(600, 600, "".join(b))


def sep_ring():
    hi = stroke("M246,338 Q262,316 296,312", 4)
    b = [reserve([hi])]
    b += bd(ROSE, extra=[(MINT, 470, 160, 55)])
    b.append(shadow(300, 458, 200, 16))
    dish_rim = path("M110,380 A190,78 0 1,0 490,380 A190,78 0 1,0 110,380 Z "
                    "M150,374 A150,56 0 1,0 450,374 A150,56 0 1,0 150,374 Z", 'fill-rule="evenodd"')
    b.append(wash("#8fb4cf", [dish_rim], d=0.65, edge=1.1, wob=0.3))
    b.append(wash("#d8e6ef", [ellipse(300, 374, 150, 56)], d=0.45, edge=0.9, wob=0.25))
    b.append(ink("#5b86ad", [path("M180,420 Q200,432 222,426 M380,428 Q402,432 420,420")], d=0.35, w=3, wob=0.4))
    ring = path("M222,350 A78,40 0 1,0 378,350 A78,40 0 1,0 222,350 Z M240,352 A60,28 0 1,0 360,352 A60,28 0 1,0 240,352 Z",
                'fill-rule="evenodd"')
    b.append(wash("#a3abb8", [ring], d=0.7, edge=1.2, wob=0.25, extra=KO))
    b.append(ink("#7b8494", [path("M232,366 l6,-3 M260,384 l6,-2 M330,386 l6,-1 M362,370 l5,-3 M300,390 l6,0")],
                 d=0.5, w=2.5, wob=0.2))
    b.append(wash("#a3abb8", [path("M286,318 L292,300 L308,300 L314,318 Z")], d=0.75, wob=0.15))
    gem = path("M282,296 a18,16 0 1,0 36,0 a18,16 0 1,0 -36,0 Z M290,290 a4,4 0 1,1 8,0 a4,4 0 1,1 -8,0 Z", 'fill-rule="evenodd"')
    b.append(wash("#4fa8a0", [gem], d=0.85, wob=0.1, extra='dry="0"'))
    for x, y, r in ((400, 250, 18), (196, 240, 12), (430, 310, 9)):
        b.append(wash("#e8b53e", [sparkle(x, y, r)], d=0.75, wob=0.1))
    return svg(600, 600, "".join(b))


def sep_beach():
    foam = stroke("M80,342 Q120,334 160,342 Q200,350 240,342 Q280,334 320,342 Q360,350 400,342 Q440,334 480,342 Q500,346 520,342", 8)
    b = [reserve([foam])]
    b += bd(SKY, extra=[(BUTTER, 160, 150, 55)])
    b.append(wash("#6fa6cf", [path("M80,290 L520,290 L520,350 L80,350 Z")], d=0.6, edge=0.9, wob=0.35, extra=KO))
    dune = path("M76,500 L76,380 Q130,300 230,330 Q330,356 420,340 Q500,330 524,360 L524,500 Q300,540 76,500 Z")
    b.append(wash("#ecd29a", [dune], d=0.6, edge=1.0, wob=0.35, gran=0.25))
    grass = " ".join(f"M{x},{y} Q{x + dx*0.3},{y-40} {x+dx},{y-60}" for x, y, dx in
                     ((110, 380, -10), (120, 378, 6), (130, 372, 18), (176, 344, -8), (186, 342, 10), (196, 342, 22),
                      (440, 356, -14), (452, 354, 4), (462, 354, 18), (480, 356, 26)))
    b.append(ink("#8a9a4a", [path(grass)], d=0.7, w=4, wob=0.3))
    board = path("M318,518 L418,518 L338,360 L314,360 Z")
    b.append(wash("#b98a5c", [board], d=0.7, edge=1.0, wob=0.3))
    planks = " ".join(f"M{318 + (314-318)*t:.0f},{518 + (360-518)*t:.0f} L{418 + (338-418)*t:.0f},{518 + (360-518)*t:.0f}"
                      for t in (0.1, 0.22, 0.34, 0.46, 0.58, 0.7, 0.82))
    b.append(ink("#8a5f3a", [path(planks)], d=0.5, w=2.5, wob=0.2))
    b.append(ink("#8a5f3a", [path("M326,500 L326,470 M410,500 L410,470 M326,476 L338,400 M410,476 L364,400 "
                                  "M338,406 L338,388 M364,406 L364,388")], d=0.5, w=3, wob=0.2))
    b.append(ink("#7a8494", [path("M180,180 q10,-10 20,0 q10,-10 20,0 M260,140 q7,-7 14,0 q7,-7 14,0")], d=0.6, w=3, wob=0.2))
    return svg(600, 600, "".join(b))


# ============================================================ OCTOBER
def oct_boxes():
    tapes = [path("M282,392 L318,392 L318,440 L282,440 Z"), path("M272,292 L308,292 L308,330 L272,330 Z")]
    b = [reserve(tapes)]
    b += bd(PEACH, extra=[(SKY, 470, 170, 55)])
    b.append(shadow(300, 516, 170, 14))
    box1, box2 = rrect(156, 390, 444, 510, 6), rrect(196, 290, 384, 390, 6)
    b.append(wash("#d4a46a", [box1, box2], d=0.68, edge=1.1, wob=0.3, gran=0.2, extra=KO))
    b.append(wash("#b9824a", [path("M156,390 L444,390 L444,404 L156,404 Z"), path("M196,290 L384,290 L384,302 L196,302 Z")],
                  d=0.5, wob=0.2))
    b.append(wash("#efe0c4", tapes, d=0.4, wob=0.15, edge=1.3))
    b.append(ink("#8a5f3a", [path("M186,470 L186,440 M176,450 L186,438 L196,450 M206,470 L206,440 M196,450 L206,438 L216,450")],
                 d=0.55, w=3, wob=0.2))
    b.append(wash("#c96a4f", [path("M262,290 L250,236 L330,236 L318,290 Z")], d=0.75, wob=0.25))
    b.append(wash("#a8553e", [path("M246,236 L334,236 L334,248 L246,248 Z")], d=0.6, wob=0.2))
    leaves = [ellipse(270, 196, 22, 44, rot=-35), ellipse(312, 180, 22, 52, rot=8), ellipse(346, 206, 20, 40, rot=48),
              ellipse(290, 214, 16, 30, rot=-10)]
    b.append(wash("#6aa36a", leaves, d=0.7, edge=1.0, wob=0.3))
    b.append(ink("#3f6e55", [path("M270,234 Q266,210 256,170 M296,234 Q306,200 316,140 M322,234 Q340,216 366,184")],
                 d=0.4, w=2.5, wob=0.3))
    return svg(600, 600, "".join(b))


def _key(cx, cy, rot, col):
    shapes = path("M-34,0 a34,34 0 1,0 68,0 a34,34 0 1,0 -68,0 Z M-10,-12 a10,10 0 1,0 20,0 a10,10 0 1,0 -20,0 Z",
                  'fill-rule="evenodd"') + \
        path("M-10,30 L10,30 L10,170 L-10,176 Z") + \
        path("M10,122 L30,122 L30,134 L22,134 L22,146 L30,146 L30,160 L10,160 Z")
    return wash(col, [f'<g transform="translate({cx},{cy}) rotate({rot})">{shapes}</g>'], d=0.75, edge=1.1, wob=0.25)


def oct_keys():
    b = bd(BUTTER, extra=[(ROSE, 140, 440, 55)])
    b.append(shadow(300, 520, 150, 12, d=0.3))
    b.append(_key(250, 286, 18, "#d9a94a"))
    b.append(_key(352, 280, -22, "#b7bec9"))
    b.append(wash("#8a93a3", [stroke("M300,160 m-62,0 a62,62 0 1,0 124,0 a62,62 0 1,0 -124,0", 9)], d=0.75, wob=0.2))
    b.append(wash("#8a93a3", [stroke("M300,222 L300,256", 4), stroke("M300,264 m-8,0 a8,8 0 1,0 16,0 a8,8 0 1,0 -16,0", 3)],
                  d=0.7, wob=0.1))
    b.append(wash("#ef8fa0", [heart(300, 286, 34)], d=0.8, edge=1.1, wob=0.2))
    b.append(ink(SOFTINK, [path("M180,120 L196,132 M420,120 L404,132 M168,170 L188,172 M432,170 L412,172")], d=0.45, w=3, wob=0.3))
    return svg(600, 600, "".join(b))


def oct_pasta():
    flour = path("M130,440 Q150,382 220,376 Q290,382 310,440 Q220,458 130,440 Z")
    nest = ellipse(400, 420, 78, 44)
    pin = f'<g transform="rotate(-12 300 300)">{rrect(150, 284, 450, 324, 18)}{rrect(100, 294, 160, 314, 9)}{rrect(440, 294, 500, 314, 9)}</g>'
    b = [reserve([flour, nest, pin])]
    b += bd(BUTTER, extra=[(MINT, 470, 150, 55)])
    b.append(shadow(300, 510, 200, 14))
    b.append(wash("#d8b27e", [rrect(100, 340, 500, 496, 26)], d=0.65, edge=1.0, wob=0.3, gran=0.25, extra=KO))
    b.append(ink("#b48a56", [path("M130,380 Q300,372 470,384 M126,468 Q300,460 474,470")], d=0.3, w=2.5, wob=0.5))
    b.append(wash("#e6dfd2", [flour], d=0.35, edge=1.3, wob=0.3))
    b.append(wash("#f2c14a", [ellipse(220, 414, 20, 14)], d=0.85, wob=0.15))
    b.append(wash("#f0cf73", [nest], d=0.7, edge=1.1, wob=0.3))
    swirls = " ".join(f"M{400 - 60 + i*8},{420 + 30 - i*4} Q{400 + i*6},{420 - 50 + i*6} {400 + 64 - i*6},{420 - 6 + i*3}"
                      for i in range(7))
    b.append(ink("#c99a3a", [path(swirls)], d=0.55, w=2.5, wob=0.3))
    b.append(wash("#c9955a", [pin], d=0.72, edge=1.1, wob=0.25))
    b.append(ink(SOFTINK, [path("M150,250 l6,-4 M178,236 l4,-6 M438,226 l6,-2 M466,244 l2,-6")], d=0.5, w=4, wob=0.2))
    return svg(600, 600, "".join(b))


def oct_pumpkin():
    small = path("M370,470 Q350,410 404,404 Q460,404 452,470 Q412,486 370,470 Z")
    b = [reserve([small])]
    b += bd(PEACH, extra=[(BUTTER, 470, 160, 55)])
    b.append(shadow(300, 488, 190, 15))
    big = [ellipse(204, 402, 64, 80), ellipse(298, 402, 64, 80), ellipse(250, 400, 76, 86)]
    b.append(wash("#e8823a", big, d=0.75, edge=1.1, wob=0.3, gran=0.15, extra=KO))
    b.append(ink("#b85a24", [path("M250,322 Q218,400 248,484 M250,322 Q284,400 252,484 M214,334 Q160,400 210,478 M286,334 Q340,400 290,478")],
                 d=0.4, w=3, wob=0.3))
    b.append(wash("#6b8a4a", [path("M242,326 Q236,296 250,280 L262,286 Q252,300 258,326 Z")], d=0.8, wob=0.2))
    b.append(ink("#6b8a4a", [path("M262,300 Q296,280 300,300 Q304,316 286,312")], d=0.6, w=3, wob=0.3))
    b.append(wash("#f0d9a8", [small], d=0.7, edge=1.1, wob=0.3))
    b.append(ink("#c9a46a", [path("M410,408 Q394,440 408,480 M410,408 Q430,440 416,480")], d=0.45, w=2.5, wob=0.3))
    b.append(wash("#6b8a4a", [path("M406,410 Q404,392 412,384 L418,388 Q412,398 414,410 Z")], d=0.8, wob=0.15))
    b.append(wash("#c4572a", [maple(150, 210, 60, rot=-20)], d=0.7, wob=0.35))
    b.append(wash("#dc9a2e", [maple(450, 250, 50, rot=24)], d=0.7, wob=0.35))
    b.append(wash("#9b2d3a", [ellipse(470, 480, 12, 28, rot=60)], d=0.65, wob=0.3))
    b.append(wash("#dc9a2e", [ellipse(130, 470, 12, 26, rot=-50)], d=0.65, wob=0.3))
    return svg(600, 600, "".join(b))


def oct_sandwich():
    label = rrect(440, 330, 512, 400, 8)
    b = [reserve([label])]
    b += bd(MINT, extra=[(PEACH, 140, 150, 55)])
    b.append(shadow(290, 486, 210, 14))
    b.append(wash("#e3b06a", [path("M100,380 Q104,300 240,296 Q376,300 380,380 Z"),
                              path("M100,438 L380,438 L380,456 Q380,474 362,474 L118,474 Q100,474 100,456 Z")],
                  d=0.75, edge=1.1, wob=0.3))
    b.append(wash("#f2cf5a", [path("M100,378 L380,378 L380,388 L350,408 L330,388 L180,388 L160,408 L140,388 L100,388 Z")],
                  d=0.8, wob=0.2))
    b.append(wash("#e9a5a0", [path("M102,388 L378,388 Q382,400 378,408 L102,408 Q98,398 102,388 Z")], d=0.7, wob=0.2))
    b.append(wash("#8fc05a", [path("M96,408 Q112,424 128,410 Q146,426 164,410 Q182,426 200,410 Q218,426 236,410 "
                                   "Q254,426 272,410 Q290,426 308,410 Q326,426 344,410 Q362,426 384,410 L384,422 L96,422 Z")],
                  d=0.75, wob=0.2))
    b.append(wash("#d9544a", [path("M102,422 L378,422 L378,438 L102,438 Z")], d=0.75, wob=0.2))
    b.append(ink("#a8722e", [path("M160,330 l6,-3 M200,316 l6,2 M246,312 l6,-3 M290,318 l6,2 M330,334 l5,-3 M226,340 l6,1 M276,344 l5,-3")],
                 d=0.6, w=3, wob=0.1))
    b.append(ink("#8a6a4a", [path("M240,300 L240,240")], d=0.6, w=3, wob=0.1))
    b.append(wash("#d0342c", [path("M240,240 L276,252 L240,264 Z")], d=0.8, wob=0.15))
    bottle = path("M430,300 Q430,280 450,278 L502,278 Q522,280 522,300 L522,462 Q522,478 506,478 L446,478 Q430,478 430,462 Z")
    b.append(wash("#7fb0e0", [bottle], d=0.6, edge=1.1, wob=0.3, extra=KO))
    b.append(wash("#4a77a8", [rrect(446, 232, 506, 280, 8), rrect(466, 206, 486, 234, 5)], d=0.8, wob=0.2))
    b.append(solid(ink("#2b3a63", [text(476, 378, "26.2", 34)], d=0.8, wob=0.05)))
    return svg(600, 600, "".join(b))


PIECES = {k: (v, 700) for k, v in globals().items()
          if callable(v) and k.split("_")[0] in ("aug", "sep", "oct")}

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
