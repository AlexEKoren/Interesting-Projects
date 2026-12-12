"""The cover couple, full length: storybook faces, but true-to-life builds, heights and hair.

Run from niki-book/:  [WIDTH=700] python3 art/cover_us.py
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import HERE, stroke, solid, wash, ink, path, ellipse, circle, svg, watercolor, backdrop
from storybook import PEACH, SKY, ROSE
from people import lock, simple_face, calm, FACE, CAP, CAP_LINES, HONEY, HONEY_D

SKIN_A, SKIN_B = "#f5c9ac", "#f5c9ac"
COPPER, COPPER_D = "#c56a38", "#86391a"
GREY, GREY_D = "#868d99", "#59606c"
COCOA = "#6b4336"


def grp(t, shapes):
    return f'<g transform="{t}">{"".join(shapes)}</g>'


def us_full():
    W, H = 600, 860
    ta = "rotate(-5 365 180)"      # the taller one tips toward the shorter one
    tb = "rotate(11 262 268) translate(262 268) scale(1.1) translate(-262 -268)"      # who leans in, head on a shoulder
    A = lambda *s: grp(ta, s)
    B = lambda *s: grp(tb, s)

    # ------------------------------------------------ taller: broad shoulders, short copper waves, strong jaw
    a_face = A(path("M321,96 Q319,130 326,150 Q332,168 350,177 Q365,183 380,177 Q398,168 404,150 Q411,130 409,96 "
                    "Q400,62 365,60 Q330,62 321,96 Z"))
    a_ears = A(ellipse(317, 122, 8, 13), ellipse(413, 122, 8, 13))
    a_hair = A(path("M318,114 Q307,94 312,76 Q308,58 326,50 Q334,34 352,38 Q366,24 384,34 Q404,34 408,52 Q424,62 418,84 "
                    "Q422,100 412,114 Q411,98 404,86 Q392,78 380,82 Q366,72 352,82 Q338,76 328,88 Q320,98 318,114 Z"))
    a_neck = path("M342,164 L390,164 L393,212 L370,232 L345,212 Z")
    shirt = path("M344,200 L370,226 L396,200 L406,300 L414,436 L330,436 L338,300 Z")
    jacket = path("M344,198 L304,214 Q272,222 268,256 L284,340 L284,470 Q304,478 326,470 L340,330 L336,236 Z "
                  "M396,198 L440,214 Q478,222 484,258 L468,340 L472,462 Q446,480 418,466 L404,330 L404,236 Z")
    sleeve = path("M446,220 Q480,222 490,256 Q508,306 514,352 Q512,392 474,444 L444,426 Q466,386 470,354 Q458,316 448,284 Z")
    trousers = path("M318,434 L436,434 Q452,560 440,784 L394,784 Q396,620 380,506 Q372,620 352,784 L306,784 Q304,600 318,434 Z")
    a_shoes = [path("M298,806 Q296,784 314,780 L346,780 Q356,788 354,806 Q326,814 298,806 Z"),
               path("M392,780 L430,780 Q440,788 456,794 Q462,802 460,808 Q424,814 392,808 Q388,794 392,780 Z")]

    # ------------------------------------------------ shorter: slim, long honey-brown waves, dotted midi dress
    b_face = B(FACE)
    b_cap = B(CAP)
    b_back = path("M250,176 Q226,196 226,228 Q214,250 216,276 Q206,296 210,316 Q212,332 220,338 L300,338 Q318,330 317,306 Q326,282 318,258 Q322,230 306,206 Z")
    b_lock = "".join(lock(q, w, 0.35) for q, w in (
        ([(230, 214), (220, 242), (227, 268), (212, 296), (221, 324), (211, 350), (219, 374)], 23),
        ([(234, 226), (234, 252), (241, 276), (230, 302), (238, 328), (229, 352), (234, 368)], 15),
        ([(222, 232), (208, 258), (212, 286), (199, 310), (206, 336), (200, 354)], 15),
        ([(316, 218), (320, 244), (309, 270), (316, 298), (303, 326), (309, 350), (300, 372)], 21),
        ([(310, 232), (305, 256), (297, 280), (303, 306), (293, 332), (297, 352)], 13),
        ([(320, 226), (328, 254), (321, 282), (327, 308), (317, 336)], 12)))
    b_chest = path("M247,256 L273,256 Q271,290 288,296 Q308,300 310,320 L298,356 L214,356 L200,324 Q202,302 226,296 Q247,290 247,256 Z")
    dress = path("M216,334 Q234,320 252,338 Q270,318 294,328 Q298,372 286,410 Q300,440 302,476 Q306,590 304,694 "
                 "Q226,710 146,694 Q170,590 184,476 Q188,438 206,410 Q204,370 216,334 Z")
    straps = stroke("M222,336 Q220,314 226,298 M288,332 Q292,312 288,298", 9)
    b_arm = stroke("M207,318 Q184,364 190,404", 21) + stroke("M190,404 Q250,420 322,384", 17)
    b_hand = path("M314,374 Q334,360 352,358 Q360,360 354,367 Q362,368 357,375 Q360,380 352,382 Q352,388 342,388 Q330,396 318,394 Z")
    b_legs = stroke("M204,690 L206,788", 16) + stroke("M250,690 L251,788", 16)
    b_shoes = [path("M196,780 Q184,790 178,804 Q184,813 204,810 Q220,804 217,776 Q212,792 196,794 Z"),
               path("M242,780 Q232,790 229,804 Q236,813 256,810 Q270,804 263,776 Q258,792 242,794 Z")]
    a_hand = path("M182,434 Q196,428 212,438 Q236,444 238,450 Q238,455 230,455 Q238,460 234,465 Q229,467 222,464 Q228,470 223,474 Q216,476 208,472 "
                  "Q210,480 203,481 Q188,478 177,466 Z")

    rnd = random.Random(4)
    dots = []
    for r in range(30):
        for c in range(16):
            dots.append(circle(round(146 + c * 12 + (r % 2) * 6 + rnd.uniform(-1.4, 1.4), 1),
                               round(326 + r * 12.6 + rnd.uniform(-1.4, 1.4), 1), 1.9))
    res = {"afull": [a_face, a_ears, a_hair, a_neck, shirt, jacket, sleeve, trousers] + a_shoes,
           "ahair": [a_hair], "aface": [a_face], "shirt": [shirt], "sleeve": [sleeve], "jack": [jacket, sleeve],
           "bface": [b_face], "bcap": [b_cap], "bhair": [b_cap, b_lock], "bback": [b_back], "barm": [b_arm, b_hand],
           "bbody": [b_chest, dress, b_legs] + b_shoes, "dress": [dress, straps], "dots": dots,
           "ahand": [a_hand], "ashoe": a_shoes, "bshoe": b_shoes}
    b = [f'<g reserve="{k}">{"".join(v)}</g>' for k, v in res.items()]
    BFRONT = "bface,bhair,bback,barm,bbody,ahand"
    ko = lambda s: f'keepout="{s}" dry="0"'

    for layer in backdrop(ROSE, 300, 400, 268, [(PEACH, 92, 190, 62), (SKY, 520, 610, 70)]):
        b.append(layer.replace("<g ", f'<g keepout="afull,{BFRONT}" ', 1))
    b.append(wash("#9aa3b8", [ellipse(318, 812, 190, 13)], d=0.4, soft=0.4, extra=ko("ashoe,bshoe")))

    T = dict(wob=0.1, edge=0.8, gran=0.2)
    # ---- taller
    b.append(wash(SKIN_A, [a_ears, a_neck], d=0.8, extra=ko(f"aface,ahair,jack,{BFRONT}"), **T))
    b.append(wash(SKIN_A, [a_face], d=0.75, extra=ko("ahair,bhair,bback,bface"), **T))
    b.append(wash("#c98b6a", [path("M342,172 Q370,200 392,172 L392,192 Q368,210 344,192 Z")], d=0.35, soft=0.3,
                  wob=0.1, extra=ko(f"aface,jack,{BFRONT}")))
    # a little copper stubble along the jaw
    b.append(wash("#c9814f", [A(path("M324,138 Q330,168 350,177 Q365,183 380,177 Q400,168 406,138 Q396,150 384,141 Q365,134 346,141 "
                                     "Q334,150 324,138 Z"))], d=0.26, soft=0.35, wob=0.1, extra=ko("bhair,bback,bface")))
    b.append(wash(COPPER, [a_hair], d=0.82, extra=ko("bhair,bback"), **T))
    b.append(wash(COPPER_D, [A(path("M318,112 Q309,92 314,78 Q322,86 320,108 Z"), path("M412,112 Q421,96 416,82 Q406,88 410,108 Z"))],
                  d=0.35, soft=0.4, wob=0.1, extra='dry="0"'))
    b.append(solid(ink(COPPER_D, [A(path("M328,76 Q330,58 346,56 M346,72 Q352,52 370,54 M368,70 Q378,52 394,58 M390,74 Q400,64 408,72 "
                                         "M336,50 Q346,44 354,48 M374,42 Q386,40 394,46"))], d=0.45, w=2.2, wob=0.08)))
    b.append(wash("#dfe3ea", [shirt], d=0.35, wob=0.1, edge=1.6, extra=ko(BFRONT)))
    b.append(solid(ink("#9aa1ae", [path("M346,203 L360,236 L370,226 L382,236 L395,203 M371,236 L373,432")], d=0.6, w=1.8, wob=0.08)
                   .replace("<g ", f'<g keepout="{BFRONT}" ', 1)))
    b.append(wash(GREY_D, [trousers], d=0.82, extra=ko(f"jack,ashoe,{BFRONT}"), **T))
    b.append(wash("#3a3436", [path("M330,430 L414,430 L415,442 L330,442 Z")], d=0.8, wob=0.08, extra=ko(f"jack,{BFRONT}")))
    b.append(wash(GREY, [jacket], d=0.85, extra=ko(f"aface,sleeve,{BFRONT}"), **T))
    b.append(wash(GREY, [sleeve], d=0.88, extra=ko(BFRONT), **T))
    b.append(wash(GREY_D, [path("M468,282 Q476,330 470,356 Q464,392 446,424 L470,440 Q472,380 474,340 Z"),
                           path("M406,236 L440,262 L424,276 L410,330 Z"), path("M336,236 L306,258 L322,276 L338,330 Z")],
                  d=0.32, soft=0.2, wob=0.1, extra=ko(BFRONT + ",shirt")))
    b.append(solid(ink("#474d58", [path("M396,200 L440,258 L424,274 L406,338 M344,200 L304,256 L322,274 L339,338 "
                                        "M430,400 L464,394 M378,506 L378,486")], d=0.5, w=2, wob=0.08)
                   .replace("<g ", f'<g keepout="{BFRONT}" ', 1)))
    b.append(wash("#2f343d", [circle(415, 352, 4), circle(417, 388, 4)], d=0.8, wob=0.02, extra='dry="0"'))
    b.append(wash("#dde1e8", a_shoes, d=0.5, wob=0.08, edge=1.8, extra=ko("bbody")))
    b.append(solid(ink("#8a909c", [path("M299,802 Q326,810 354,802 M392,803 Q424,810 460,803 M322,786 L342,786 M324,792 L344,792 "
                                        "M406,786 L428,786 M408,792 L432,792")], d=0.7, w=2.2, wob=0.06)))

    # ---- shorter
    b.append(wash(HONEY, [b_back], d=0.85, extra=ko("bface,bhair,bbody,barm"), **T))
    b.append(wash(HONEY_D, [b_back], d=0.45, wob=0.1, extra=ko("bface,bhair,bbody,barm")))
    b.append(wash(SKIN_B, [b_chest], d=0.75, extra=ko("bface,bhair,dress,barm"), **T))
    b.append(wash("#c98b6a", [path("M246,264 Q262,282 274,264 L274,278 Q260,292 246,280 Z")], d=0.35, soft=0.3, wob=0.1,
                  extra=ko("bface,bhair")))
    b.append(wash(SKIN_B, [b_legs], d=0.75, extra=ko("dress,bshoe"), **T))
    b.append(wash(COCOA, [dress, straps], d=0.9, extra=ko("dots,bhair,barm,ahand"), **T))
    b.append(wash("#e9d8c4", [dress], d=0.25, wob=0.1, extra=ko("bhair,barm,ahand")))
    b.append(wash("#3e231b", [path("M206,410 Q246,424 286,410 Q294,430 298,450 Q246,436 190,450 Q196,428 206,410 Z"),
                              path("M240,470 Q236,590 214,700 L240,702 Q250,580 252,470 Z"),
                              path("M284,500 Q290,600 284,698 L303,694 Q304,590 301,490 Z")],
                  d=0.3, soft=0.35, wob=0.1, extra=ko("dots,barm,ahand")))
    b.append(wash(SKIN_B, [b_arm], d=0.78, extra=ko("bhair"), **T))
    b.append(wash(SKIN_B, [b_hand], d=0.78, extra=ko("bhair"), **T))
    b.append(solid(ink("#c08462", [path("M334,372 L353,367 M336,379 L355,375 M198,406 Q206,404 214,407 M210,449 L230,455 M207,458 L223,464 M203,466 L211,472")],
                       d=0.55, w=1.6, wob=0.05)))
    b.append(wash("#d9a441", [stroke("M303,384 L309,397", 3.5)], d=0.9, wob=0.02, extra='dry="0"'))
    b.append(wash(SKIN_A, [a_hand], d=0.85, extra=ko("barm"), **T))
    b.append(wash(SKIN_B, [b_face], d=0.72, extra=ko("bcap,bhair"), **T))
    b.append(wash(HONEY, [b_cap, b_lock], d=0.85, extra='dry="0"', **T))
    b.append(solid(ink(HONEY_D, [B(CAP_LINES), path("M226,232 Q216,252 222,272 Q209,296 216,322 Q207,344 213,358 M318,238 Q318,256 310,274 Q314,298 303,324 "
                                                     "Q307,344 302,358")], d=0.4, w=1.7, wob=0.1)))
    b.append(wash("#e8dcc6", b_shoes, d=0.75, wob=0.08, edge=1.5, extra='dry="0"'))
    b.append(solid(ink("#a08a6c", [path("M197,777 Q206,782 216,777 M242,777 Q251,782 261,777")], d=0.8, w=4, wob=0.05)))
    b.append(solid(ink("#c08462", [path("M236,303 Q246,306 254,303 M268,303 Q278,306 287,304")], d=0.4, w=1.5, wob=0.05)))

    # ---- faces: the same simple face as everywhere else in the book
    ga, fa = simple_face(A, cx=365, ey=117, dx=18, brow="#b3642f", smile=13, keep="bhair,bface", lip=146)
    gb, fb = simple_face(B, keep="bhair")
    b.insert(0, f'<g reserve="glint">{ga}{gb}</g>')
    b = calm(b + fa + fb)
    return svg(W, H, "".join(b))


if __name__ == "__main__":
    p = os.path.join(HERE, "svg", "sb_us_full.svg")
    with open(p, "w") as f:
        f.write(us_full())
    out = os.environ.get("OUT", os.path.join(HERE, "png", "sb_us_full.png"))
    watercolor.render(p, out, int(os.environ.get("WIDTH", 1400)), seed=int(os.environ.get("SEED", 21)))
    print("ok", out)
