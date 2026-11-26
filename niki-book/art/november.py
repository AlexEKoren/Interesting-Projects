"""November illustrations. Run: python3 art/november.py  (from niki-book/)"""
import os
import sys
import zlib

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from svgkit import *  # noqa
import watercolor

HERE = os.path.dirname(os.path.abspath(__file__))
SVG_DIR, PNG_DIR = os.path.join(HERE, "svg"), os.path.join(HERE, "png")

RUST, OCHRE, BURG, OLIVE = "#c4572a", "#dc9a2e", "#9b2d3a", "#8c8a3c"
INKC = "#4a3a30"
FURINK = "#7a6a60"
CHOC, CHOC_D = "#5f3626", "#2f1810"
SHADOW = "#9eabbb"

ART = {}


# ---------------------------------------------------------------- Sundae
def sundae():
    """Sundae lying down, paws out front, like her first photo."""
    head = ellipse(520, 330, 150, 140)
    torso = ellipse(330, 520, 235, 110, rot=-6)
    chest = ellipse(520, 555, 150, 115)
    lpaw = path("M410,600 C400,660 380,720 372,752 C364,792 440,800 446,764 C452,720 462,660 470,610 Z")
    rpaw = path("M572,610 C580,660 590,720 594,764 C600,800 676,792 668,752 C660,720 640,660 630,600 Z")
    hind = ellipse(200, 590, 70, 40, rot=-10)
    tail = path("M120,470 C75,440 80,370 120,350 C150,365 140,420 175,445 Z")
    silhouette = [head, torso, chest, lpaw, rpaw, hind, tail]

    lear = path(scallop(398, 430, 58, 125, 0, 360, 16, 11, rot=12))
    rear = path(scallop(642, 430, 58, 125, 0, 360, 16, 11, rot=-12))
    lpatch = path("M400,262 C440,262 500,290 505,330 C510,372 482,392 452,388 C412,384 394,356 388,320 Z")
    rpatch = path(mirror("M400,262 C440,262 500,290 505,330 C510,372 482,392 452,388 C412,384 394,356 388,320 Z", 1040))
    back = path("M140,468 C170,432 235,418 300,424 C292,450 262,472 225,482 C190,490 160,488 140,468 Z")

    b = []
    b.append(wash(SHADOW, [ellipse(460, 790, 360, 40)], d=0.32, soft=0.6, gran=0.2))
    b.append(wash("#ece2d6", silhouette, d=0.42, edge=0.5, gran=0.15))
    b.append(wash(SHADOW, [
        ellipse(520, 480, 120, 30), ellipse(520, 650, 40, 30), ellipse(330, 618, 210, 20, rot=-6),
        ellipse(410, 785, 40, 14), ellipse(632, 785, 40, 14), ellipse(520, 432, 60, 18),
    ], d=0.28, soft=0.7, gran=0.2))
    b.append(wash(CHOC, [lear, rear, lpatch, rpatch, back], d=0.85, edge=1.1, gran=0.45))
    b.append(wash(CHOC_D, [
        ellipse(395, 480, 34, 70, rot=12), ellipse(645, 480, 34, 70, rot=-12),
        ellipse(455, 340, 36, 28), ellipse(585, 340, 36, 28), ellipse(260, 455, 60, 18, rot=-4),
    ], d=0.5, soft=0.35, gran=0.35))
    eye = lambda cx, cy: path(
        f"M{cx-18},{cy} a18,16 0 1,0 36,0 a18,16 0 1,0 -36,0 Z "
        f"M{cx-4},{cy-7} a5,5 0 1,1 10,0 a5,5 0 1,1 -10,0 Z", 'fill-rule="evenodd"')
    b.append(wash("#1b1210", [eye(462, 340), eye(578, 340)], d=1.0, edge=0.3, wob=0.25, gran=0.1))
    b.append(wash("#5e3431", [path(
        "M488,405 Q520,392 552,405 Q554,430 520,443 Q486,430 488,405 Z "
        "M505,407 Q515,403 523,409 Q515,415 505,407 Z", 'fill-rule="evenodd"')], d=0.95, edge=0.6, wob=0.3))
    b.append(wash("#d98b8b", [ellipse(520, 470, 13, 8)], d=0.55, soft=0.2))
    b.append(ink(FURINK, [
        path(scallop(520, 330, 152, 142, 235, 305, 5, 14)),
        path(scallop(520, 555, 152, 117, 30, 150, 8, 9)),
        path("M372,752 C364,792 440,800 446,764"), path("M594,764 C600,800 676,792 668,752"),
        path("M398,772 L398,790 M420,774 L420,792"), path("M622,774 L622,792 M644,772 L644,790"),
        path(scallop(120, 410, 30, 62, 140, 260, 5, 8)),
        path(scallop(330, 520, 237, 112, 160, 200, 4, 8, rot=-6)),
    ], d=0.5, wob=0.5, w=3))
    b.append(ink(INKC, [path("M520,443 L520,457 M494,459 Q508,471 520,457 Q532,471 546,459")], d=0.8, w=3.5))
    return svg(1000, 860, "".join(b))


# ---------------------------------------------------------------- leaves
def leaf_cluster():
    b = []
    leaves = [
        (RUST, maple(260, 260, 190, rot=-25), maple_veins(260, 260, 190, rot=-25)),
        (OCHRE, maple(560, 190, 150, rot=20), maple_veins(560, 190, 150, rot=20)),
        (BURG, leaf(380, 520, 280, 130, rot=55, serr=0.06), None),
        (OLIVE, leaf(700, 380, 220, 100, rot=-60, serr=0.0), None),
        (OCHRE, leaf(140, 560, 200, 90, rot=-20, serr=0.05), None),
    ]
    for col, shape, vein in leaves:
        b.append(wash(col, [shape], d=0.78, edge=1.1, gran=0.45))
    b.append(ink("#7a2a1c", [maple_veins(260, 260, 190, rot=-25), maple_veins(560, 190, 150, rot=20)], d=0.35, w=4))
    return svg(900, 750, "".join(b))


def single_leaf(kind, col, rot):
    if kind == "maple":
        s = [maple(200, 225, 150, rot=rot)]
    else:
        s = [leaf(200, 200, 300, 130, rot=rot, serr=0.05 if kind == "serr" else 0)]
    v = [ink("#6a2a1a", [maple_veins(200, 225, 150, rot=rot)], d=0.3, w=3)] if kind == "maple" else []
    return svg(400, 400, wash(col, s, d=0.8, edge=1.1, gran=0.45) + "".join(v))


# ---------------------------------------------------------------- marathon
def sneaker():
    upper = path("M52,284 L50,176 Q52,140 78,134 Q100,134 110,160 Q145,186 190,172 L220,128 "
                 "Q240,116 254,134 L296,190 Q430,204 556,226 Q640,242 676,266 Q694,280 688,290 Z")
    sole = path("M40,282 Q36,326 86,334 L600,334 Q684,330 698,292 Q700,278 684,274 Q600,286 52,280 Z")
    stripe = path("M150,272 Q250,190 400,212 Q290,226 220,280 Z")
    heel = path("M52,176 Q56,240 56,282 L110,282 Q98,230 92,150 Q66,140 52,176 Z")
    tread = path("M40,312 Q60,334 86,334 L600,334 Q684,330 698,296 Q600,316 40,312 Z")
    b = [wash(SHADOW, [ellipse(370, 345, 330, 16)], d=0.3, soft=0.5)]
    b.append(wash("#ec7a6d", [upper], d=0.78, edge=1.0, gran=0.3))
    b.append(wash("#34628f", [stripe, heel], d=0.8, gran=0.3))
    b.append(wash("#e2dcd4", [sole], d=0.45, gran=0.2))
    b.append(wash("#7f8da0", [tread], d=0.55))
    b.append(ink(INKC, [
        path("M248,140 L292,196 M262,136 Q240,150 232,142 M276,156 Q254,168 246,160 M290,174 Q268,186 260,178"),
        path("M232,140 Q196,104 220,94 Q240,100 236,138 M236,138 Q270,104 290,114 Q284,132 240,140"),
        path("M236,140 Q226,175 208,198 M240,142 Q262,180 258,210"),
        path("M56,282 L50,176 Q52,140 78,134 Q100,134 110,160 Q145,186 190,172"),
        path("M296,190 Q430,204 556,226 Q640,242 676,266 Q694,280 688,290"),
    ], d=0.7, w=4))
    return svg(740, 370, "".join(b))


def medal():
    rib_l = path("M230,40 L330,40 L300,300 L250,300 Z")
    rib_r = path("M370,40 L470,40 L400,300 L350,300 Z")
    b = [wash("#34628f", [rib_l], d=0.8, gran=0.35), wash(RUST, [rib_r], d=0.8, gran=0.35),
         wash("#f1b84a", [path("M247,40 L262,40 L240,240 L234,232 Z"), path("M440,40 L455,40 L395,250 L389,240 Z")], d=0.6),
         wash("#d8a632", [circle(325, 400, 135)], d=0.85, edge=1.3, gran=0.45),
         wash("#a77a1e", [circle(325, 400, 102)], d=0.3, edge=1.0)]
    b.append('<g ink="#7a5618" d="0.6" wob="0.3"><text x="325" y="432" text-anchor="middle" '
             'font-family="Caveat" font-weight="600" font-size="96">26.2</text></g>')
    return svg(650, 560, "".join(b))


# ---------------------------------------------------------------- matcha
def matcha():
    cup = path("M150,170 L450,170 L410,620 Q408,645 380,645 L220,645 Q192,645 190,620 Z")
    green = path("M172,420 Q300,395 428,420 L410,620 Q408,645 380,645 L220,645 Q192,645 190,620 Z")
    milk = path("M160,280 L440,280 L430,430 Q300,400 170,430 Z")
    b = [wash(SHADOW, [ellipse(300, 650, 190, 22)], d=0.3, soft=0.5),
         wash("#e9e3d6", [cup], d=0.35, edge=0.8),
         wash("#f2ead7", [milk], d=0.5, soft=0.15),
         wash("#86a843", [green], d=0.78, edge=0.9, gran=0.5),
         wash("#c6d79b", [ellipse(300, 430, 135, 25)], d=0.6, soft=0.4),
         wash("#4e7a3a", [path("M330,40 L352,40 L336,560 L318,560 Z")], d=0.65),
         wash("#ffffff", [], d=0)]
    b.append(ink(INKC, [path("M150,170 L190,620 Q192,645 220,645 L380,645 Q408,645 410,620 L450,170"),
                        path("M135,170 L465,170 M140,150 L460,150 L465,170 M135,170 L140,150"),
                        ellipse(255, 330, 22, 16), ellipse(345, 300, 20, 14), ellipse(290, 560, 18, 14),
                        path("M200,230 L215,600")], d=0.55, w=4))
    return svg(600, 700, "".join(b))


# ---------------------------------------------------------------- Dumbo / Manhattan Bridge
def dumbo():
    W, H = 700, 820
    sky = path(f"M0,0 L{W},0 L{W},560 L0,560 Z")
    left_bld = path("M0,60 L210,140 L210,640 L0,760 Z")
    right_bld = path(f"M{W},60 L490,140 L490,640 L{W},760 Z")
    street = path(f"M0,760 L210,640 L490,640 L{W},760 L{W},{H} L0,{H} Z")
    deck = path("M210,250 L490,250 L490,282 L210,282 Z")
    tower = path("M290,90 L410,90 L414,640 L286,640 Z M318,300 L382,300 L382,460 Q350,420 318,460 Z", 'fill-rule="evenodd"')
    esb = path("M343,460 L343,370 L347,360 L347,330 L350,300 L353,330 L353,360 L357,370 L357,460 Z")
    windows = []
    for row in range(8):
        for col in range(3):
            y = 190 + row * 58 + col * 0
            x0 = 30 + col * 58
            t = (x0 + 25) / 210
            windows.append(path(f"M{x0},{y + 0.38*x0} L{x0+30},{y + 0.38*(x0+30)} L{x0+30},{y+34+0.33*(x0+30)} L{x0},{y+34+0.33*x0} Z"))
    rwin = [path(mirror(w.split('"')[1], W)) for w in windows]
    b = [wash("#a9c6dc", [sky], d=0.45, soft=0.6, gran=0.1),
         wash("#f0c27a", [ellipse(350, 520, 260, 90)], d=0.35, soft=0.8),
         wash("#b2593d", [left_bld, right_bld], d=0.78, edge=1.0, gran=0.55),
         wash("#7d3a28", windows + rwin, d=0.6, gran=0.4),
         wash("#9a948c", [street], d=0.45, gran=0.6),
         wash("#7d97ad", [esb], d=0.6),
         wash("#4f6f8c", [tower, deck], d=0.82, edge=1.1, gran=0.35)]
    b.append(ink(INKC, [path("M210,140 L210,640 M490,140 L490,640"),
                        path("M300,90 Q250,200 210,215 M400,90 Q450,200 490,215"),
                        path("M300,90 Q340,180 410,200 M400,90 Q360,180 290,200"),
                        path("M250,700 Q300,690 350,700 Q400,710 450,700 M150,760 Q250,745 350,760 Q450,775 550,760")],
                    d=0.55, w=3))
    return svg(W, H, "".join(b))


# ---------------------------------------------------------------- backgammon
def backgammon():
    board = path("M40,60 L760,60 L760,540 L40,540 Z")
    inner_l = path("M80,100 L380,100 L380,500 L80,500 Z")
    inner_r = path("M420,100 L720,100 L720,500 L420,500 Z")
    tri_a, tri_b = [], []
    for side, x0 in ((0, 80), (1, 420)):
        for i in range(6):
            x = x0 + i * 50
            top = path(f"M{x+2},100 L{x+48},100 L{x+25},280 Z")
            bot = path(f"M{x+2},500 L{x+48},500 L{x+25},320 Z")
            (tri_a if i % 2 == 0 else tri_b).append(top)
            (tri_b if i % 2 == 0 else tri_a).append(bot)
    whites = [circle(105, 125 + 40 * k, 21) for k in range(3)] + [circle(555, 475 - 40 * k, 21) for k in range(4)]
    darks = [circle(695, 125 + 40 * k, 21) for k in range(3)] + [circle(255, 475 - 40 * k, 21) for k in range(2)] + [circle(605, 125, 21)]
    die1 = path("M470,250 L530,240 L540,300 L480,310 Z")
    die2 = path("M560,280 L615,295 L600,350 L545,335 Z")
    b = [wash(SHADOW, [path("M60,560 L780,560 L770,540 L40,540 Z")], d=0.3, soft=0.4),
         wash("#a8703f", [board], d=0.8, edge=1.0, gran=0.6),
         wash("#f2e2c2", [inner_l, inner_r], d=0.5),
         wash(RUST, tri_a, d=0.75, gran=0.4),
         wash("#3f6b55", tri_b, d=0.7, gran=0.4),
         wash("#e8ddd0", whites, d=0.5, edge=1.4),
         wash("#3a2a24", darks, d=0.85, edge=1.0),
         wash("#f4efe6", [die1, die2], d=0.25, edge=1.6)]
    b.append(ink(INKC, [path("M400,60 L400,540"), die1, die2,
                        circle(500, 265, 4), circle(512, 290, 4), circle(575, 305, 4), circle(590, 320, 4),
                        circle(560, 312, 4)], d=0.6, w=4))
    return svg(800, 600, "".join(b))


# ---------------------------------------------------------------- pie
def pie():
    dish = ellipse(350, 330, 320, 200)
    crust = ellipse(350, 315, 282, 170)
    xs = [350 + k * 56 for k in range(-5, 6)]
    ys = [315 + k * 52 for k in range(-3, 4)]
    cells = []
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            x0, x1 = xs[i] + 14, xs[i + 1] - 14
            y0, y1 = ys[j] + 13, ys[j + 1] - 13
            cells.append(path(f"M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z"))
    clip = '<clipPath id="pc"><ellipse cx="350" cy="315" rx="232" ry="133"/></clipPath>'
    shade = [path(f"M{x+14},{180} L{x+18},180 L{x+18},450 L{x+14},450 Z") for x in xs]
    shade += [path(f"M100,{y+13} L600,{y+13} L600,{y+17} L100,{y+17} Z") for y in ys]
    b = [f"<defs>{clip}</defs>",
         wash(SHADOW, [ellipse(360, 520, 300, 30)], d=0.3, soft=0.5),
         wash("#b9c9d8", [dish], d=0.5, edge=1.0),
         wash("#e3ad5f", [crust], d=0.75, edge=1.2, gran=0.4),
         wash("#9b2d3a", [f'<g clip-path="url(#pc)">{"".join(cells)}</g>'], d=0.85, edge=0.8, gran=0.3, wob=0.5),
         wash("#a8692a", [f'<g clip-path="url(#pc)">{"".join(shade)}</g>'], d=0.45, wob=0.5)]
    b.append(ink(INKC, [path(scallop(350, 315, 268, 160, 0, 360, 34, 9))], d=0.4, w=3))
    return svg(700, 580, "".join(b))


# ---------------------------------------------------------------- rose / thorn / bud icons
def rose_icon():
    b = [wash("#5d8a4a", [path("M200,240 Q205,300 196,380 L206,380 Q214,300 210,240 Z"),
                          leaf(150, 300, 90, 40, rot=-60)], d=0.75),
         wash("#5d8a4a", [path("M150,215 Q170,250 205,232 Q240,250 262,215 Q230,235 205,220 Q180,235 150,215 Z")], d=0.8),
         wash("#ea7b92", [path(scallop(205, 160, 88, 80, 0, 360, 7, 26))], d=0.6, edge=1.3, gran=0.25),
         wash("#b8344f", [path(scallop(205, 165, 55, 45, 0, 340, 6, 14)),
                          path("M175,150 Q205,110 240,150 Q215,135 175,150 Z")], d=0.6, soft=0.05)]
    b.append(ink("#8a2a3e", [path("M150,170 Q160,90 230,95 Q290,110 270,180 Q250,230 190,215 Q160,200 175,160 Q195,130 230,145 Q245,170 215,180")], d=0.6, w=5))
    return svg(400, 400, "".join(b))


def bud_icon():
    b = [wash("#5d8a4a", [path("M196,200 Q205,300 196,385 L206,385 Q214,300 210,200 Z"),
                          leaf(255, 300, 90, 38, rot=55)], d=0.75),
         wash("#ef8fa2", [path("M205,70 Q262,140 245,200 Q205,230 165,200 Q150,140 205,70 Z")], d=0.7, edge=1.1),
         wash("#6f9a52", [path("M160,170 Q175,230 205,232 Q240,230 252,170 Q225,215 205,200 Q185,215 160,170 Z")], d=0.8)]
    return svg(400, 400, "".join(b))


def thorn_icon():
    stem = path("M120,360 Q200,200 300,60 L312,68 Q212,210 132,366 Z")
    thorns = [path("M178,250 L130,232 L186,236 Z"), path("M236,168 L284,178 L230,182 Z"), path("M150,312 L196,330 L146,326 Z")]
    b = [wash("#55804a", [stem] + thorns, d=0.8, edge=1.0, gran=0.4),
         wash("#7a3a2a", [path("M130,232 L150,238 L148,244 Z"), path("M284,178 L264,178 L266,172 Z"), path("M196,330 L176,326 L178,320 Z")], d=0.6),
         wash("#5d8a4a", [leaf(270, 120, 80, 34, rot=-30)], d=0.7)]
    return svg(400, 400, "".join(b))


# ---------------------------------------------------------------- us
def us():
    """Couple portrait, cheek to cheek."""
    W, H = 900, 760
    # Alex (left)
    a_face = ellipse(330, 360, 118, 140)
    a_hair = path(scallop(330, 268, 128, 92, 165, 375, 13, 18) + " Q420,262 330,258 Q250,264 212,330 Z")
    a_tee = path("M120,760 Q130,560 250,520 Q330,560 410,520 Q520,560 540,760 Z")
    a_ear = ellipse(212, 370, 20, 32)
    # Niki (right), head tilted onto his
    n_face = ellipse(565, 395, 108, 132, rot=-12)
    n_hair_back = path("M450,300 Q470,200 580,200 Q690,205 705,330 Q730,420 712,480 Q745,540 735,640 "
                       "Q700,690 668,650 Q690,560 662,500 Q680,420 650,360 Q600,300 520,330 "
                       "Q470,400 492,470 Q470,530 488,600 Q450,640 428,590 Q440,520 430,460 Q420,380 450,300 Z")
    n_headband = path("M455,300 Q520,215 640,240 Q690,255 700,300 Q680,280 640,270 Q540,250 470,320 Z")
    n_top = path("M420,760 Q430,600 520,560 Q600,600 680,560 Q790,600 800,760 Z")
    n_tank = path("M520,600 Q600,660 680,600 L700,760 L500,760 Z")
    skin = "#f0c2a2"
    b = [wash(skin, [a_face, a_ear, n_face, path("M300,480 L370,480 L380,540 L290,540 Z"),
                     path("M540,500 L600,500 L610,580 L530,580 Z")], d=0.6, edge=0.6, gran=0.2),
         wash("#e98f7a", [ellipse(275, 420, 30, 18), ellipse(395, 420, 30, 18),
                          ellipse(520, 440, 26, 16), ellipse(625, 420, 26, 16)], d=0.35, soft=0.5),
         wash("#d0733a", [a_hair], d=0.82, edge=1.1, gran=0.4),
         wash("#a24f22", [path(scallop(330, 268, 110, 72, 200, 340, 8, 12))], d=0.4, soft=0.15),
         wash("#c08a55", [n_hair_back], d=0.72, edge=1.0, gran=0.4),
         wash("#8e5a32", [path("M690,470 Q712,560 700,640 Q690,560 676,480 Z"), path("M455,420 Q470,500 452,580 Q446,500 445,430 Z")], d=0.45, soft=0.2),
         wash("#4a3226", [n_headband], d=0.8, gran=0.4),
         wash("#2f3d48", [a_tee], d=0.82, edge=0.9, gran=0.12),
         wash("#efe4cf", [n_top], d=0.6, edge=1.0),
         wash("#ffffff", [n_tank], d=0)]
    b.append(ink(INKC, [
        # Alex: smiling eyes, nose, grin
        path("M275,365 Q292,352 308,365 M352,365 Q368,352 385,365"),
        path("M332,380 Q326,410 336,420"),
        path("M290,440 Q332,478 378,440 Q335,458 290,440 Z"),
        # Niki
        path("M520,395 Q535,384 550,392 M590,382 Q604,370 618,378"),
        path("M570,405 Q566,428 576,436"),
        path("M535,458 Q570,488 612,448 Q572,468 535,458 Z"),
        path("M560,560 Q600,590 640,555"), circle(600, 588, 3),
        path("M705,340 Q725,420 700,480 Q735,540 725,620", 'stroke-opacity="0.35"'),
        path("M462,330 Q440,420 470,480 Q450,540 470,600", 'stroke-opacity="0.35"'),
    ], d=0.75, w=4))
    b.append(wash("#ffffff", [], d=0))
    return svg(W, H, "".join(b))


PIECES = {
    "sundae": (sundae, 1400),
    "leaves": (leaf_cluster, 1400),
    "leaf_maple_rust": (lambda: single_leaf("maple", RUST, 15), 500),
    "leaf_maple_ochre": (lambda: single_leaf("maple", OCHRE, -20), 500),
    "leaf_oval_burg": (lambda: single_leaf("oval", BURG, 35), 500),
    "leaf_serr_olive": (lambda: single_leaf("serr", OLIVE, -40), 500),
    "sneaker": (sneaker, 1200),
    "medal": (medal, 900),
    "matcha": (matcha, 800),
    "dumbo": (dumbo, 1100),
    "backgammon": (backgammon, 1100),
    "pie": (pie, 1000),
    "rose": (rose_icon, 240),
    "bud": (bud_icon, 240),
    "thorn": (thorn_icon, 240),
    "us": (us, 1300),
}

if __name__ == "__main__":
    os.makedirs(SVG_DIR, exist_ok=True)
    os.makedirs(PNG_DIR, exist_ok=True)
    only = sys.argv[1:] or list(PIECES)
    for name in only:
        fn, w = PIECES[name]
        p = os.path.join(SVG_DIR, f"{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(PNG_DIR, f"{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name)
