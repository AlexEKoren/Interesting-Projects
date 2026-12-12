"""The cover couple, full length: storybook faces, but true-to-life builds, heights and hair.

Run from niki-book/:  [WIDTH=700] python3 art/cover_us.py
"""
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import HERE, stroke, solid, wash, ink, path, ellipse, circle, svg, watercolor, backdrop
from storybook import INKC, BLUSH, PEACH, SKY, ROSE

SKIN_A, SKIN_B = "#f6cbb0", "#f5c9ae"
COPPER, COPPER_D = "#c56a38", "#86391a"
HONEY, HONEY_D, HONEY_L = "#b5824f", "#74492c", "#e3bd8b"
GREY, GREY_D = "#868d99", "#59606c"
COCOA = "#6b4336"


def grp(t, shapes):
    return f'<g transform="{t}">{"".join(shapes)}</g>'


def lock(pts, w, taper=0.45):
    """A loose strand of hair: smooth through the points, full at the root, thinning to a point."""
    d = np.array(pts, float)
    d = np.vstack([2 * d[0] - d[1], d, 2 * d[-1] - d[-2]])
    t = np.linspace(1, len(d) - 2 - 1e-6, 60)
    i = t.astype(int)
    f = (t - i)[:, None]
    p0, p1, p2, p3 = (d[i + k] for k in (-1, 0, 1, 2))
    c = 0.5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)
    g = np.gradient(c, axis=0)
    n = np.stack([-g[:, 1], g[:, 0]], 1) / np.hypot(*g.T)[:, None]
    u = np.linspace(0, 1, 60)
    h = (w / 2 * np.clip((1 - u) / taper, 0.06, 1) ** 0.8)[:, None]
    return path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in np.vstack([c + n * h, (c - n * h)[::-1]])) + " Z")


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
    b_face = B(path("M227,206 Q226,226 233,241 Q242,258 253,266 Q262,271 271,266 Q282,258 291,241 Q298,226 297,206 Q293,163 262,162 Q231,163 227,206 Z"))
    # full soft waves: parted just off centre, swept off the forehead, framing the cheeks
    b_cap = B(path("M222,226 Q212,196 220,174 Q232,147 260,146 Q292,146 304,174 Q312,198 303,228 Q300,212 296,200 Q288,178 256,165 Q236,177 230,200 Q227,212 222,226 Z"),
              lock([(256, 160), (238, 174), (228, 196), (222, 222), (223, 250)], 15, 0.1),
              lock([(258, 160), (284, 170), (299, 194), (304, 222), (301, 250)], 15, 0.1))
    b_back = path("M250,176 Q222,196 220,228 Q204,250 206,276 Q192,296 198,320 Q200,334 214,338 L300,338 Q318,330 317,306 Q326,282 318,258 Q322,230 306,206 Z")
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
    grin = "M{x0},{y} Q{cx},{y1} {x1},{y} Q{x2},{y2} {cx},{y2} Q{x3},{y2} {x0},{y} Z"
    a_grin = A(path(grin.format(x0=347, x1=383, cx=365, y=146, y1=152, x2=378, x3=352, y2=162)))
    b_grin = B(path("M247.5,239 Q263,244 278.5,239 Q274,250 263,250.4 Q252,250 247.5,239 Z"))

    res = {"afull": [a_face, a_ears, a_hair, a_neck, shirt, jacket, sleeve, trousers] + a_shoes,
           "ahair": [a_hair], "aface": [a_face], "shirt": [shirt], "sleeve": [sleeve], "jack": [jacket, sleeve],
           "bface": [b_face], "bcap": [b_cap], "bhair": [b_cap, b_lock], "bback": [b_back], "barm": [b_arm, b_hand],
           "bbody": [b_chest, dress, b_legs] + b_shoes, "dress": [dress, straps], "dots": dots,
           "ahand": [a_hand], "grin": [a_grin, b_grin], "ashoe": a_shoes, "bshoe": b_shoes}
    b = [f'<g reserve="{k}">{"".join(v)}</g>' for k, v in res.items()]
    BFRONT = "bface,bhair,bback,barm,bbody,ahand"
    ko = lambda s: f'keepout="{s}" dry="0"'

    for layer in backdrop(ROSE, 300, 400, 268, [(PEACH, 92, 190, 62), (SKY, 520, 610, 70)]):
        b.append(layer.replace("<g ", f'<g keepout="afull,{BFRONT}" ', 1))
    b.append(wash("#9aa3b8", [ellipse(318, 812, 190, 13)], d=0.4, soft=0.4, extra=ko("ashoe,bshoe")))

    T = dict(wob=0.1, edge=0.8, gran=0.2)
    # ---- taller
    b.append(wash(SKIN_A, [a_ears, a_neck], d=0.8, extra=ko(f"aface,ahair,jack,{BFRONT}"), **T))
    b.append(wash(SKIN_A, [a_face], d=0.75, extra=ko("ahair,grin,bhair,bback,bface"), **T))
    b.append(wash("#c98b6a", [path("M342,172 Q370,200 392,172 L392,192 Q368,210 344,192 Z")], d=0.35, soft=0.3,
                  wob=0.1, extra=ko(f"aface,jack,{BFRONT}")))
    # a little copper stubble along the jaw
    b.append(wash("#c9814f", [A(path("M324,138 Q330,168 350,177 Q365,183 380,177 Q400,168 406,138 Q396,150 384,141 Q365,134 346,141 "
                                     "Q334,150 324,138 Z"))], d=0.26, soft=0.35, wob=0.1, extra=ko("grin,bhair,bback,bface")))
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
    b.append(wash(SKIN_B, [b_face], d=0.72, extra=ko("bcap,bhair,grin"), **T))
    b.append(wash(HONEY, [b_cap], d=0.85, extra=ko("glow"), **T))
    b.append(wash(HONEY, [b_lock], d=0.85, extra=ko("bcap,glow"), **T))
    b.append(wash(HONEY, [b_cap, b_lock], d=0.25, wob=0.1, extra=ko("glow")))
    b.append(wash(HONEY_L, [b_cap, b_lock], d=0.6, wob=0.1, extra='dry="0"'))
    b.append(wash(HONEY_D, [B(path("M222,226 Q214,200 222,180 Q226,200 226,232 Z"), path("M303,228 Q311,200 303,180 Q300,204 299,232 Z")),
                            ellipse(226, 262, 12, 22), ellipse(308, 262, 11, 22)], d=0.3, soft=0.5, wob=0.1, extra=ko("bface")))
    b.append(solid(ink(HONEY_D, [B(path("M256,164 Q257,155 262,147 M253,162 Q234,172 224,198 M256,164 Q290,174 302,206 M248,156 Q230,164 222,184 M272,154 Q294,162 304,186")),
                                 path("M227,226 Q217,246 222,268 Q209,294 216,322 Q207,344 213,360 M236,240 Q237,258 238,276 Q228,302 234,328 Q227,346 230,360 "
                                      "M215,250 Q208,270 208,288 Q200,308 203,328 M318,236 Q318,254 310,272 Q314,298 303,324 Q307,344 302,360 "
                                      "M309,244 Q304,262 299,280 Q302,304 294,330 M325,258 Q320,280 324,302")],
                       d=0.4, w=1.6, wob=0.1)))
    b.append(wash("#e8dcc6", b_shoes, d=0.75, wob=0.08, edge=1.5, extra='dry="0"'))
    b.append(solid(ink("#a08a6c", [path("M197,777 Q206,782 216,777 M242,777 Q251,782 261,777")], d=0.8, w=4, wob=0.05)))
    b.append(solid(ink("#c8922e", [B(circle(228, 247, 4))], d=0.95, w=2.4, wob=0.03)))
    b.append(solid(ink("#c08462", [path("M236,303 Q246,306 254,303 M268,303 Q278,306 287,304")], d=0.4, w=1.5, wob=0.05)))

    # ---- faces: same dot-eye family as the rest of the book, with real grins
    def face(G, cx, ey, ex, by, ny, grin_shape, brow, bw):
        eyes = [G(ellipse(cx - ex, ey, 4.2, 5.6), ellipse(cx + ex, ey, 4.2, 5.6))]
        b.append(wash(BLUSH, [G(ellipse(cx - ex - 8, ey + 18, 10, 7), ellipse(cx + ex + 8, ey + 18, 10, 7))], d=0.42, soft=0.5, extra=ko("grin")))
        b.append(wash("#2a1f1c", eyes, d=1.0, wob=0.03, edge=0.3, extra=ko("glint")))
        b.append(solid(ink(brow, [G(path(f"M{cx - ex - 9},{by + 2} Q{cx - ex},{by - 5} {cx - ex + 9},{by} "
                                        f"M{cx + ex - 9},{by} Q{cx + ex},{by - 5} {cx + ex + 9},{by + 2}"))], d=0.75, w=bw, wob=0.05)))
        b.append(solid(ink("#c07a58", [G(path(f"M{cx - 5},{ny} Q{cx},{ny + 5} {cx + 5},{ny}"))], d=0.7, w=2.4, wob=0.04)))
        b.append(solid(ink("#a8473f", [f'<g fill="none">{grin_shape}</g>'], d=0.85, w=2.6, wob=0.03)))
    glow = [B(path("M238,168 Q230,176 226,190"), path("M280,160 Q294,168 301,184"), circle(228, 247, 4)), path("M220,276 Q213,292 215,306 M313,284 Q314,298 307,312 M238,290 Q232,304 235,318")]
    b.insert(0, f'<g reserve="glow"><g fill="none" stroke="#000" stroke-width="2.6" stroke-linecap="round">{"".join(glow)}</g></g>')
    b.insert(0, '<g reserve="glint">' + A(circle(349, 114, 1.5), circle(384, 114, 1.5)) + B(circle(248, 214.4, 2), circle(281.5, 214.4, 2), circle(244.4, 220, 1), circle(277.9, 220, 1)) + '</g>')
    face(A, 365, 116, 18, 101, 134, a_grin, "#b3642f", 3.6)
    # hers: bright wide eyes with lashes, soft full brows, a tiny nose, a warm rosy smile
    b.append(wash("#ef8f86", [B(ellipse(238, 233, 11, 8), ellipse(287, 233, 11, 8))], d=0.4, soft=0.6, extra=ko("grin,bhair")))
    b.append(wash("#2f2119", [B(ellipse(246, 216.5, 4.6, 5.8), ellipse(279.5, 216.5, 4.6, 5.8))], d=1.0, wob=0.02, edge=0.2, extra=ko("glint")))
    b.append(solid(ink("#2f2119", [B(path("M239.5,214.5 Q244.5,208.5 251.5,212.5 M240,214 L236.8,212.6 "
                                          "M274,212.5 Q281,208.5 286,214.5 M285.5,214 L288.7,212.6"))], d=0.9, w=1.7, wob=0.02)))
    b.append(solid(ink("#6d472e", [B(path("M236.5,203.5 Q243.5,198 253.5,201 M272,201 Q282,198 289,203.5"))], d=0.75, w=3.3, wob=0.03)))
    b.append(solid(ink("#c98262", [B(path("M258.5,228.5 Q259,231 262.8,231.6 Q266.6,231 267,228.5"))], d=0.65, w=1.9, wob=0.02)))
    b.append(wash("#d0776c", [B(path("M245,237.3 Q254,238.6 259,239.8 Q263,240.9 267,239.8 Q272,238.6 281,237.3 Q276,253 263,253.6 Q250,253 245,237.3 Z"))], d=0.62, wob=0.02,
                  edge=0.3, extra=ko("grin")))
    b = [x.replace("<g ", '<g hue="0.15" uneven="0.45" ', 1) for x in b]      # hair and skin are split over layers: keep their hues together
    return svg(W, H, "".join(b))


if __name__ == "__main__":
    p = os.path.join(HERE, "svg", "sb_us_full.svg")
    with open(p, "w") as f:
        f.write(us_full())
    out = os.environ.get("OUT", os.path.join(HERE, "png", "sb_us_full.png"))
    watercolor.render(p, out, int(os.environ.get("WIDTH", 1400)), seed=int(os.environ.get("SEED", 21)))
    print("ok", out)
