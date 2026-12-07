"""Art for the June spread (the Cali month): wedding string lights draped over both pages, hearts floating up
the margin, a racket and a tennis ball bouncing across the gutter, a stack of presents, champagne flutes and
the long-run trail that ends at the froyo.
Run from niki-book/:  python3 art/month_june.py [key ...]   (bare pieces are cropped into art/png/bare/)
"""
import math
import os
import random
import subprocess
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import HERE, stroke, wash, ink, path, ellipse, circle, svg, watercolor, text  # noqa: E402
from months_b import G, rrect, reserve, shadow  # noqa: E402
from months_c import heart, sparkle  # noqa: E402
from concept_b import trail  # noqa: E402

WIRE = "#6a5646"


def _quad(p0, c, p1, t):
    return ((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c[0] + t * t * p1[0],
            (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c[1] + t * t * p1[1])


def lights(pins, sags, off=0, W=768, H=150, seed=1, step=34):
    """Globe string lights: a wire draped between pins (page coords), round warm bulbs hanging off it, and a few
    white wedding blossoms and leaves bound at each pin."""
    rng = random.Random(seed)
    bulbs = []
    pins = [(x - off, y) for x, y in pins]
    d = f"M{pins[0][0]},{pins[0][1]}"
    for ((x0, y0), (x1, y1)), sag in zip(zip(pins, pins[1:]), sags):
        c = ((x0 + x1) / 2, (y0 + y1) / 2 + 2 * sag)
        d += f" Q{c[0]:.1f},{c[1]:.1f} {x1},{y1}"
        n = max(2, round((x1 - x0) / step))
        for k in range(1, n):
            bulbs.append(_quad((x0, y0), c, (x1, y1), k / n))
    b = [ink(WIRE, [path(d)], d=0.85, w=2.4, wob=0.15)]
    glow = [circle(x, y + 13, 17) for x, y in bulbs]
    b.append(wash("#fbe6a2", glow, d=0.5, soft=0.7, wob=0.1, extra='dry="0"'))
    b.append(ink(WIRE, [path(" ".join(f"M{x:.1f},{y:.1f} l0,6" for x, y in bulbs))], d=0.8, w=2, wob=0.05))
    b.append(wash("#8d7a64", [path(f"M{x - 3.5:.1f},{y + 4:.1f} h7 v5 h-7 Z") for x, y in bulbs], d=0.85, wob=0.05, extra='dry="0"'))
    cols = ["#f6c445", "#f8d466", "#f3b63c"]
    for i, (x, y) in enumerate(bulbs):
        b.append(wash(cols[i % 3], [circle(x, y + 15, 7.5)], d=0.85, edge=1.1, wob=0.08, extra='dry="0"'))
    b.append(wash("#fffaf0", [circle(x - 2.5, y + 12.5, 2.2) for x, y in bulbs], d=0.9, wob=0.02, extra='dry="0"'))
    # little wedding posies where the wire is tied up
    for x, y in pins:
        if not (0 < x < W):
            continue
        leaves = [ellipse(x - 14, y + 4, 12, 5, rot=-25), ellipse(x + 14, y + 4, 12, 5, rot=25), ellipse(x, y + 12, 5, 11)]
        b.append(wash("#7fa35a", leaves, d=0.75, wob=0.15))
        petals = [circle(x + 8 * math.cos(a), y + 8 * math.sin(a), 6) for a in [k * math.pi * 2 / 5 + rng.random() for k in range(5)]]
        b.append(wash("#fbf6ee", petals, d=0.9, edge=1.6, wob=0.1, extra='dry="0"'))
        b.append(wash("#f2c14e", [circle(x, y, 3.5)], d=0.9, wob=0.05))
        b.append(wash("#f2a7c3", [circle(x + 18, y - 6, 5), circle(x - 19, y - 5, 4)], d=0.8, wob=0.1, extra='dry="0"'))
    return svg(W, H, "".join(b))


# one wire across the whole spread (R page = x + 768), deeper swags over the title, shallow ones over the text
SPREAD_PINS = [(-30, 4), (240, 10), (520, 4), (1000, 12), (1290, 6), (1566, 0)]
SPREAD_SAGS = [30, 30, 22, 15, 15]


def jm_lights_l():
    return lights(SPREAD_PINS, SPREAD_SAGS, 0, seed=3)


def jm_lights_r():
    return lights(SPREAD_PINS, SPREAD_SAGS, 768, seed=4)


def jm_hearts():
    """Hearts drifting up the margin from Cali, shrinking and fading as they rise."""
    rng = random.Random(11)
    W, H = 280, 700
    cols = ["#e9708a", "#f2a7c3", "#d94f6a", "#f6b6c8", "#e58aa0"]
    b = []
    y, i = 670, 0
    while y > 30:
        t = 1 - y / 700
        s = 30 * (1 - 0.72 * t) * rng.uniform(0.8, 1.15)
        x = 140 + 90 * math.sin(y / 85 + 1.2) + rng.uniform(-18, 18)
        rot = rng.uniform(-24, 24)
        b.append(wash(cols[i % len(cols)], [G([heart(0, -s * 0.3, s)], f"translate({x:.0f},{y:.0f}) rotate({rot:.0f})")],
                      d=0.82 - 0.25 * t, edge=1.15, wob=0.12, extra='dry="0"'))
        i += 1
        y -= 34 + 30 * (1 - t) * rng.uniform(0.7, 1.2)
    b.append(wash("#f2c14e", [sparkle(60, 560, 11), sparkle(240, 400, 9), sparkle(70, 250, 8), sparkle(220, 120, 7)],
                  d=0.75, wob=0.1, extra='dry="0"'))
    return svg(W, H, "".join(b))


def jm_racket():
    """The racket from jun_tennis, on its own (the ball is off bouncing across the gutter)."""
    tf = "rotate(-35 300 300)"
    b = [ink("#3f7fb0", [G([ellipse(300, 230, 98, 128)], tf)], d=0.85, w=20, wob=0.15)]
    clip = '<clipPath id="rk"><ellipse cx="300" cy="230" rx="90" ry="120"/></clipPath>'
    grid = [f'<path d="M{x},90 L{x},370"/>' for x in range(222, 380, 20)] + \
           [f'<path d="M200,{y} L400,{y}"/>' for y in range(118, 352, 20)]
    b.append(ink("#9aa8b8", [G([clip, '<g clip-path="url(#rk)">' + "".join(grid) + "</g>"], tf)], d=0.6, w=2, wob=0.05))
    b.append(wash("#3f7fb0", [G([path("M286,356 L314,356 L310,420 L290,420 Z")], tf)], d=0.8, wob=0.2))
    b.append(wash("#f2eee6", [G([rrect(284, 416, 316, 540, 10)], tf)], d=0.35, edge=1.5, wob=0.2))
    b.append(ink("#c8b8a0", [G([path(" ".join(f"M286,{y} L314,{y + 12}" for y in range(426, 530, 16)))], tf)], d=0.6, w=2, wob=0.1))
    # whoosh lines off the strings
    b.append(ink("#9fc3e0", [path("M440,120 q40,10 70,40 M452,82 q46,4 84,30 M430,160 q30,14 48,40")], d=0.7, w=4, wob=0.2))
    return svg(600, 600, "".join(b))


def ball(x, y, r):
    seam = [stroke(f"M{x - r * 0.75},{y - r * 0.55} Q{x - r * 0.1},{y} {x - r * 0.7},{y + r * 0.62}", r * 0.16),
            stroke(f"M{x + r * 0.75},{y - r * 0.6} Q{x + r * 0.1},{y} {x + r * 0.72},{y + r * 0.6}", r * 0.16)]
    return [reserve(seam),
            wash("#d6e04a", [circle(x, y, r)], d=0.88, edge=1.1, wob=0.25, extra='keepout="1" dry="0"'),
            wash("#a8b030", [ellipse(x + r * 0.35, y + r * 0.42, r * 0.5, r * 0.34)], d=0.3, soft=0.3, extra='keepout="1"')]


# ball path in spread coords (R page = x + 768): off the racket, a bounce by the gutter, a hop onto the tennis line
BOUNCE = [((664, 128), (712, 20), (728, 222)),         # (start, control, landing)
          ((728, 222), (774, 90), (820, 266))]


def _bounce_page(off):
    W, H = 768, 960
    d = " ".join(f"M{a[0] - off},{a[1]} Q{c[0] - off},{c[1]} {e[0] - off},{e[1]}" for a, c, e in BOUNCE)
    b = [f'<g ink="#9fae2e" d="0.85" wob="0.2" fill="none" stroke="#000" stroke-width="4.5" stroke-linecap="round" '
         f'stroke-dasharray="0.1 11"><path d="{d}"/></g>']
    # little bounce ticks
    for x, y in [(728, 222)]:
        b.append(ink("#b0b860", [path(f"M{x - 14 - off},{y + 10} l-6,4 M{x - off},{y + 12} l0,7 M{x + 14 - off},{y + 10} l6,4")],
                     d=0.7, w=2.5, wob=0.1))
    if off:
        b += ball(820 - off, 282, 17)
    return svg(W, H, "".join(b))


def jm_bounce_l():
    return _bounce_page(0)


def jm_bounce_r():
    return _bounce_page(768)


def jm_gifts():
    """A wobbly stack of three birthday presents."""
    b = [shadow(300, 600, 180, 14)]
    boxes = [  # (x0, y0, x1, y1, lid h, box colour, lid colour, ribbon colour, rot)
        (150, 420, 450, 590, 34, "#7fbdb4", "#5f9e96", "#e9708a", 0),
        (190, 290, 420, 414, 28, "#f2a7c3", "#e58aa0", "#f2c14e", -4),
        (238, 196, 372, 286, 22, "#f6d58a", "#eec064", "#8e7cc3", 6),
    ]
    for x0, y0, x1, y1, lh, cb, cl, cr, rot in boxes:
        tf = f"rotate({rot} {(x0 + x1) / 2} {y1})"
        mx, my = (x0 + x1) / 2, (y0 + lh + y1) / 2
        rib = [path(f"M{mx - 13},{y0} L{mx + 13},{y0} L{mx + 13},{y1} L{mx - 13},{y1} Z"),
               path(f"M{x0 + 6},{my - 11} L{x1 - 6},{my - 11} L{x1 - 6},{my + 11} L{x0 + 6},{my + 11} Z")]
        b.append(reserve([G(rib, tf)]))
        b.append(wash(cb, [G([rrect(x0 + 8, y0 + lh - 4, x1 - 8, y1, 6)], tf)], d=0.78, edge=1.1, wob=0.25, extra='keepout="1"'))
        b.append(wash(cl, [G([rrect(x0, y0, x1, y0 + lh, 6)], tf)], d=0.84, edge=1.1, wob=0.25, extra='keepout="1"'))
        b.append(wash(cr, [G(rib, tf)], d=0.82, edge=1.1, wob=0.2))
    # big bow on top
    tx, ty = 305, 196
    bow = [path(f"M{tx},{ty} Q{tx - 62},{ty - 70} {tx - 76},{ty - 26} Q{tx - 80},{ty + 6} {tx},{ty} Z"),
           path(f"M{tx},{ty} Q{tx + 62},{ty - 70} {tx + 76},{ty - 26} Q{tx + 80},{ty + 6} {tx},{ty} Z")]
    b.append(wash("#8e7cc3", bow, d=0.8, edge=1.2, wob=0.25))
    b.append(wash("#6c5aa8", [circle(tx, ty - 2, 13), path(f"M{tx - 6},{ty + 4} L{tx - 30},{ty + 40} L{tx - 18},{ty + 42} L{tx},{ty + 8} Z"),
                              path(f"M{tx + 6},{ty + 4} L{tx + 28},{ty + 42} L{tx + 16},{ty + 44} L{tx},{ty + 8} Z")], d=0.75, wob=0.2))
    conf = [(110, 330, "#4a90d0"), (490, 300, "#f0b94a"), (120, 470, "#e04a5a"), (500, 450, "#6fae5a"), (200, 150, "#f0b94a"),
            (430, 140, "#e9708a"), (90, 220, "#e9708a"), (500, 210, "#4a90d0"), (160, 250, "#6fae5a"), (460, 360, "#8e5c9a")]
    for x, y, c in conf:
        b.append(wash(c, [G([rrect(-7, -3, 7, 3, 2)], f"translate({x},{y}) rotate({(x * 7) % 90})")], d=0.85, wob=0.1, extra='dry="0"'))
    return svg(600, 640, "".join(b))


def jm_flutes():
    """Two champagne flutes clinking, with bubbles and a sparkle."""
    b = []
    for cx, rot in ((236, -14), (364, 14)):
        tf = f"rotate({rot} {cx} 470)"
        bowl = path(f"M{cx - 34},150 L{cx + 34},150 Q{cx + 36},270 {cx + 6},316 L{cx - 6},316 Q{cx - 36},270 {cx - 34},150 Z")
        fizz = path(f"M{cx - 31},196 L{cx + 31},196 Q{cx + 30},272 {cx + 5},310 L{cx - 5},310 Q{cx - 30},272 {cx - 31},196 Z")
        b.append(wash("#eef3f6", [G([bowl], tf)], d=0.55, edge=1.8, wob=0.15, extra='dry="0"'))
        b.append(wash("#f3d67a", [G([fizz], tf)], d=0.78, edge=1.2, wob=0.15, extra='dry="0"'))
        b.append(ink("#8fa2b2", [G([path(f"M{cx},316 L{cx},440 M{cx - 40},446 Q{cx},430 {cx + 40},446")], tf)], d=0.85, w=6, wob=0.1))
        b.append(ink("#9fb2c0", [G([bowl], tf)], d=0.8, w=3.2, wob=0.12))
        b.append(wash("#fffaf0", [G([circle(cx + dx, y, r) for dx, y, r in ((-10, 280, 3.5), (8, 250, 3), (-4, 226, 2.6), (12, 212, 2.2))], tf)],
                      d=0.95, wob=0.02, extra='dry="0"'))
    b.append(wash("#f2c14e", [sparkle(300, 110, 26), sparkle(220, 80, 11), sparkle(390, 70, 13)], d=0.85, wob=0.08, extra='dry="0"'))
    b.append(wash("#f3d67a", [circle(300 + 70 * math.cos(a), 140 - 40 * abs(math.sin(a)), 4) for a in (0.4, 1.2, 2.0, 2.7)],
                  d=0.8, wob=0.05, extra='dry="0"'))
    return svg(600, 500, "".join(b))


def jm_boat():
    """A strip of water along the bottom of the left page with a little motorboat and its wake (the Caggianos' boat)."""
    W, H = 768, 150
    b = []
    hull = path("M300,84 L470,84 Q462,112 430,118 L326,118 Q306,110 300,84 Z")
    cabin = path("M346,84 L352,56 L414,56 L428,84 Z")
    b.append(f'<g reserve="boat">{hull}{cabin}{circle(372, 48, 9)}{circle(398, 48, 9)}{circle(352, 66, 8)}</g>')
    wake = " ".join(f"M{300 - 26 * i},{108 + 3 * i} q-10,-5 -20,0" for i in range(1, 3))
    b.append(f'<g reserve="wake">{stroke(wake, 5)}</g>')
    water = path("M240,104 Q300,90 380,94 Q500,104 600,92 Q690,86 760,96 L760,170 L230,170 Q200,130 240,104 Z")
    b.append(wash("#8cc4dc", [water], d=0.7, edge=0.7, soft=0.25, wob=0.4, gran=0.15, extra='keepout="boat,wake" dry="0"'))
    b.append(wash("#5fa3c4", [path("M260,128 Q420,122 520,130 Q620,138 760,124 L760,170 L250,170 Z")], d=0.45, soft=0.5,
                  extra='keepout="boat,wake" dry="0"'))
    b.append(ink("#ffffff", [path("M560,140 q12,-5 24,0 M520,116 q12,-5 24,0 M640,104 q10,-4 20,0 M380,136 q12,-5 24,0")],
                 d=0.8, w=3, wob=0.2))
    # the boat: white hull with a red stripe, a little windscreen, three passengers waving
    b.append(wash("#f4f1ea", [hull], d=0.6, edge=1.6, wob=0.1))
    b.append(wash("#d9534f", [path("M304,94 L466,94 L462,102 L308,102 Z")], d=0.85, wob=0.05))
    b.append(wash("#cfe4f2", [cabin], d=0.6, edge=1.5, wob=0.1))
    for (hx, hy, hair, shirt) in ((372, 48, "#6b4630", "#e8a33c"), (398, 48, "#2f2a28", "#6fae5a"), (352, 66, "#c98a55", "#4a90d0")):
        b.append(wash("#f2c9a8", [circle(hx, hy, 8)], d=0.85, wob=0.05))
        b.append(wash(hair, [path(f"M{hx - 9},{hy} Q{hx - 9},{hy - 11} {hx},{hy - 11} Q{hx + 9},{hy - 11} {hx + 9},{hy} Q{hx},{hy - 5} {hx - 9},{hy} Z")],
                      d=0.9, wob=0.05))
    b.append(ink("#f2c9a8", [path("M406,44 L418,30 M362,42 L354,28")], d=0.85, w=4, wob=0.1))
    b.append(wash("#e05a6a", [path("M440,84 L440,46 L462,54 L440,62")], d=0.85, wob=0.05))
    b.append(ink("#8a8a8a", [path("M440,84 L440,46")], d=0.8, w=2, wob=0.05))
    b.append(ink("#e8f4fa", [path(wake)], d=0.7, w=3, wob=0.3))
    return svg(W, H, "".join(b))


def jm_sunset():
    """The wedding: two flutes clinking against a big warm sunset over the lawn and the house, string lights."""
    W, H = 520, 560
    b = []
    sky = path("M16,130 Q16,70 76,70 L444,70 Q504,70 504,130 L504,344 L16,344 Z")
    house = path("M250,330 L250,282 L300,252 L350,282 L350,330 Z M352,330 L352,296 L420,296 L420,330 Z")
    flutes = []
    for cx, rot in ((214, -12), (306, 12)):
        tf = f"rotate({rot} {cx} 520)"
        bowl = path(f"M{cx - 30},230 L{cx + 30},230 Q{cx + 32},336 {cx + 5},376 L{cx - 5},376 Q{cx - 32},336 {cx - 30},230 Z")
        stem = stroke(f"M{cx},376 L{cx},496 M{cx - 34},502 Q{cx},488 {cx + 34},502", 7)
        flutes.append((tf, bowl, stem, cx))
    blob = "M40,200 Q20,120 90,92 Q160,52 250,70 Q340,44 420,84 Q500,110 498,200 Q520,300 500,380 Q512,470 440,500 Q340,530 250,512 Q150,532 80,500 Q16,460 30,380 Q8,290 40,200 Z"
    b.append(f'<g reserve="out"><path fill-rule="evenodd" d="M-60,-60 L580,-60 L580,620 L-60,620 Z {blob}"/></g>')
    b.append(f'<g reserve="fl">{"".join(G([bw, st], tf) for tf, bw, st, _ in flutes)}</g>')
    b.append(f'<g reserve="sun">{circle(260, 286, 50)}</g>')
    # sunset bands, warm at the horizon, rosy, then lilac above
    b.append(wash("#c9a6d8", [sky], d=0.55, soft=0.55, wob=0.4, extra='keepout="fl,out" dry="0"'))
    b.append(wash("#f2a7b4", [path("M16,170 Q260,130 504,170 L504,340 L16,340 Z")], d=0.6, soft=0.6, wob=0.4, extra='keepout="fl,sun,out" dry="0"'))
    b.append(wash("#f6b26b", [path("M16,236 Q260,206 504,236 L504,350 L16,350 Z")], d=0.65, soft=0.55, wob=0.4, extra='keepout="fl,sun,out" dry="0"'))
    b.append(wash("#f9d77e", [circle(260, 286, 50)], d=0.85, soft=0.2, wob=0.1, extra='keepout="fl,out" dry="0"'))
    # rolling lawn and the house on the hill, string lights between two posts
    lawn = path("M16,340 Q140,310 260,330 Q400,350 504,322 L504,470 Q504,520 454,520 L66,520 Q16,520 16,470 Z")
    b.append(wash("#7fae6a", [lawn], d=0.7, edge=0.6, soft=0.35, wob=0.4, gran=0.15, extra='keepout="fl,sun,out" dry="0"'))
    b.append(wash("#9a6a6a", [house], d=0.75, edge=1.1, wob=0.15, extra='keepout="fl,out"'))
    b.append(wash("#f6d36a", [circle(276, 300, 4), circle(300, 296, 4), circle(380, 312, 4), circle(400, 312, 4)], d=0.9, wob=0.02,
                  extra='keepout="fl,out" dry="0"'))
    b.append(ink("#6a5646", [path("M60,380 L60,250 M470,370 L470,240 M60,256 Q265,330 470,246")], d=0.7, w=3, wob=0.2))
    for i in range(1, 12):
        t = i / 12
        x = (1 - t) ** 2 * 60 + 2 * (1 - t) * t * 265 + t * t * 470
        y = (1 - t) ** 2 * 256 + 2 * (1 - t) * t * 330 + t * t * 246
        b.append(wash("#fff1a8", [circle(x, y + 7, 6)], d=0.85, soft=0.15, wob=0.02, extra='keepout="fl,out" dry="0"'))
    # two tiny dancers on the lawn
    for dx, c in ((120, "#e8e4f0"), (146, "#3a3a52")):
        b.append(wash(c, [path(f"M{dx - 8},{420} L{dx},{384} L{dx + 8},{420} Z")], d=0.85, wob=0.05, extra='keepout="fl,out"'))
        b.append(wash("#f2c9a8", [circle(dx, 378, 6)], d=0.85, wob=0.05, extra='keepout="fl,out"'))
    b.append(wash("#e05a6a", [heart(133, 356, 12)], d=0.85, wob=0.05, extra='keepout="fl,out"'))
    # flutes in front
    for tf, bowl, st, cx in flutes:
        fizz = path(f"M{cx - 27},268 L{cx + 27},268 Q{cx + 27},334 {cx + 5},370 L{cx - 5},370 Q{cx - 27},334 {cx - 27},268 Z")
        b.append(wash("#f3d67a", [G([fizz], tf)], d=0.85, edge=1.2, wob=0.1, extra='dry="0"'))
        b.append(ink("#8fa2b2", [G([bowl], tf)], d=0.85, w=3.2, wob=0.1))
        b.append(wash("#c8d4de", [G([st], tf)], d=0.85, wob=0.05))
        b.append(wash("#fffaf0", [G([circle(cx - 8, 340, 3.2), circle(cx + 7, 312, 2.8), circle(cx - 3, 290, 2.4)], tf)],
                      d=0.95, wob=0.02, extra='dry="0"'))
    b.append(wash("#f2c14e", [sparkle(260, 200, 20), sparkle(170, 190, 9), sparkle(350, 176, 11)], d=0.9, wob=0.05, extra='dry="0"'))
    return svg(W, H, "".join(b))


def jm_party():
    """Toy Story 5 + Alex's birthday: a patch of sky-blue cloud wallpaper behind a stack of presents, the top one
    open with a toy rocket and a cowboy hat poking out, and a movie ticket stub reading 5."""
    W, H = 640, 820
    b = []
    clouds = [path(f"M{x - 40},{y + 10} Q{x - 46},{y - 14} {x - 20},{y - 14} Q{x - 10},{y - 36} {x + 14},{y - 28} "
                   f"Q{x + 40},{y - 34} {x + 42},{y - 6} Q{x + 56},{y + 10} {x + 36},{y + 14} Z")
              for x, y in ((120, 120), (360, 80), (520, 200), (90, 330), (560, 420), (110, 560))]
    wall = path("M60,180 Q30,80 130,60 Q220,20 320,50 Q430,14 520,60 Q620,90 600,200 Q640,320 606,440 Q636,580 590,680 Q560,770 450,760 Q330,790 210,760 Q80,780 50,680 Q14,560 44,440 Q10,300 60,180 Z")
    gift_sil = [rrect(150, 520, 470, 760, 6), rrect(196, 380, 420, 516, 6), path("M226,296 L392,296 L392,378 L226,378 Z")]
    b.append(f'<g reserve="cl">{"".join(clouds)}</g>')
    b.append(f'<g reserve="gift">{"".join(gift_sil)}</g>')
    toys = [path("M258,200 Q280,140 300,200 L306,320 L252,320 Z"), path("M252,270 L226,318 L254,306 Z"),
            path("M306,270 L332,318 L304,306 Z"),
            path("M330,312 Q326,322 338,326 Q405,342 474,326 Q486,322 482,312 Q474,306 468,312 Q405,326 344,312 Q336,306 330,312 Z"),
            path("M364,316 Q358,272 380,266 Q400,280 408,266 Q430,272 448,316 Q405,326 364,316 Z")]
    b.append(f'<g reserve="toys">{"".join(toys)}</g>')
    tk = "M440,560 L590,530 L594,552 A10,10 0 0,0 598,572 L602,594 L452,624 L448,602 A10,10 0 0,0 444,582 Z"
    b.append(f'<g reserve="tk">{path(tk)}</g>')
    b.append(wash("#9fd0ee", [wall], d=0.55, edge=0.6, soft=0.35, wob=0.4, extra='keepout="cl,gift,toys,tk" dry="0"'))
    b.append(wash("#d8ecf7", clouds, d=0.25, soft=0.4, wob=0.2, extra='keepout="gift,toys"'))
    # toy rocket (cream and red, round porthole) and a cowboy hat leaning out of the open top box
    b.append(wash("#f4ecd8", [toys[0]], d=0.7, edge=1.4, wob=0.1, extra='keepout="gift"'))
    b.append(wash("#d9534f", [toys[1], toys[2], path("M268,178 Q280,140 292,178 Z")], d=0.85, wob=0.05, extra='keepout="gift"'))
    b.append(wash("#7fb6d9", [circle(279, 230, 10)], d=0.8, wob=0.05))
    b.append(wash("#a8703a", [toys[3], toys[4]], d=0.85, edge=1.1, wob=0.12))
    b.append(wash("#5a3a22", [path("M366,306 Q405,316 446,306 L448,316 Q405,326 364,316 Z")], d=0.85, wob=0.05))
    # presents (bottom two closed, top one open with its lid tipped against the side)
    boxes = [(150, 520, 470, 760, "#7fbdb4", "#e9708a"), (196, 380, 420, 516, "#f2a7c3", "#f2c14e"),
             (226, 296, 392, 378, "#f6d58a", "#8e7cc3")]
    for i, (x0, y0, x1, y1, cb, cr) in enumerate(boxes):
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        rib = [path(f"M{mx - 12},{y0} L{mx + 12},{y0} L{mx + 12},{y1} L{mx - 12},{y1} Z"),
               path(f"M{x0},{my - 10} L{x1},{my - 10} L{x1},{my + 10} L{x0},{my + 10} Z")]
        b.append(f'<g reserve="rib{i}">{"".join(rib)}</g>')
        b.append(wash(cb, [rrect(x0, y0, x1, y1, 6)], d=0.8, edge=1.1, wob=0.2, extra=f'keepout="rib{i},toys"'))
        b.append(wash(cr, rib, d=0.82, edge=1.1, wob=0.15, extra='keepout="toys"'))
    b.append(wash("#3a3a42", [path("M226,296 L392,296 L382,308 L236,308 Z")], d=0.3, soft=0.3, extra='keepout="toys"'))
    # ticket stub
    b.append(wash("#f6d58a", [path(tk)], d=0.8, edge=1.3, wob=0.15))
    b.append(f'<g ink="#9a3a3a" d="0.9" wob="0.05" solid="1" transform="rotate(-11 522 578)">{text(522, 594, "5", 44)}</g>')
    b.append(ink("#c58c3a", [path("M474,556 L484,612")], d=0.6, w=2, wob=0.1))
    b.append(wash("#f2c14e", [sparkle(560, 470, 16), sparkle(92, 460, 12)], d=0.85, wob=0.05, extra='dry="0"'))
    return svg(W, H, "".join(b))


# the long run: from the sneakers along the bottom of the left page, curling up to the froyo
RUN = [(470, 930), (520, 946), (580, 930), (620, 900), (600, 876), (574, 892), (600, 922), (660, 930), (706, 904),
       (712, 872)]


RUN_R = [(60, 934), (120, 912), (180, 930), (240, 946), (300, 928), (340, 902), (318, 878), (294, 898), (330, 926),
         (392, 920)]


def jm_run_r():
    return trail(RUN_R, color="#9a7864").replace('stroke-width="4.5"', 'stroke-width="5.5"')


def jm_run():
    return trail(RUN, color="#9a7864").replace('stroke-width="4.5"', 'stroke-width="5.5"')


PIECES = {
    "jm_lights_l": (jm_lights_l, 1920, False),
    "jm_lights_r": (jm_lights_r, 1920, False),
    "jm_hearts": (jm_hearts, 900, True),
    "jm_racket": (jm_racket, 1000, True),
    "jm_bounce_l": (jm_bounce_l, 1536, False),
    "jm_bounce_r": (jm_bounce_r, 1536, False),
    "jm_gifts": (jm_gifts, 1300, True),
    "jm_flutes": (jm_flutes, 1000, True),
    "jm_run": (jm_run, 1536, False),
    "jm_boat": (jm_boat, 1920, False),
    "jm_run_r": (jm_run_r, 1536, False),
    "jm_sunset": (jm_sunset, 1000, True),
    "jm_party": (jm_party, 1300, True),
}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w, crop = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        if crop:
            subprocess.run([sys.executable, os.path.join(HERE, "..", "tools", "bare.py"), "--copy", name], check=True)
        print("ok", name, flush=True)
