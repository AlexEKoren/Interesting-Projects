"""April spread: playing with the page. Two bridges arch over the title, rain drips down the margin into the
water nightstand, a blossom branch hangs off the top corner, a chess knight hops between entries, a cheese wedge
peeks out of a line, and a little car winds along the Hudson toward Cold Spring.

Spot pieces only; tools/month_april.py places them.  Run from niki-book/:  python3 art/month_april.py [key ...]
"""
import math
import os
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, stroke, wash, ink, path, ellipse, circle, svg, watercolor
import storybook
from fill_a import heart

STONE, STEEL = "#c7a487", "#7f9fc0"
WATER, WATER_D = "#9ccbe0", "#5f97b8"
PINK, PINK_D = "#f4b3c4", "#e27f9b"


def dotted(layer, dash="0.1 13"):
    return layer.replace('stroke-linecap="round"', f'stroke-linecap="round" stroke-dasharray="{dash}"')


def drop(x, y, s):
    """A raindrop with its point up, centred on the round part."""
    return path(f"M{x:.1f},{y - 1.9 * s:.1f} Q{x + 0.5 * s:.1f},{y - 0.9 * s:.1f} {x + s:.1f},{y:.1f} "
                f"A{s:.1f},{s:.1f} 0 1,1 {x - s:.1f},{y:.1f} Q{x - 0.5 * s:.1f},{y - 0.9 * s:.1f} {x:.1f},{y - 1.9 * s:.1f} Z")


def blossom(x, y, r, rot=0):
    return [circle(x + r * 0.62 * math.cos(rot + i * 2 * math.pi / 5), y + r * 0.62 * math.sin(rot + i * 2 * math.pi / 5), r * 0.5)
            for i in range(5)]


def quad(p0, c, p1, t):
    return ((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c[0] + t * t * p1[0],
            (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c[1] + t * t * p1[1])


# ------------------------------------------------------------------------------------------------ bridges
def ap_bridges():
    """Two suspension bridges over the title. Local (0,0) = spread (250,0); title glyphs sit at x50-205, y100-190."""
    b = []
    # water under both, very light under the title
    b.append(wash(WATER, [path("M-10,196 Q120,186 250,194 Q380,182 510,190 L510,214 Q380,222 250,214 Q120,222 -10,214 Z")],
                  d=0.38, edge=1.2, wob=0.5, extra='dry="0"'))
    b.append(ink(WATER_D, [path("M20,204 q8,-5 16,0 M150,206 q8,-5 16,0 M300,200 q8,-5 16,0 M410,204 q8,-5 16,0")],
                 d=0.45, w=2, wob=0.3))
    # -- bridge one: stone towers with pointed arches
    t1, t2, top1, deck1 = 22, 228, 26, 88
    towers = []
    for x in (t1, t2):
        towers.append(path(f"M{x - 12},200 L{x - 10},{top1} L{x + 10},{top1} L{x + 12},200 Z"))
    b.append(wash(STONE, towers, d=0.7, edge=1.2, wob=0.15, gran=0.25))
    arches = " ".join(f"M{x + dx - 3.5},{top1 + 34} L{x + dx - 3.5},{top1 + 16} Q{x + dx},{top1 + 9} {x + dx + 3.5},{top1 + 16} "
                      f"L{x + dx + 3.5},{top1 + 34} Z" for x in (t1, t2) for dx in (-5, 5))
    b.append(wash("#8a6a58", [path(arches)], d=0.6, wob=0.05))
    b.append(wash("#9b8578", [path(f"M-10,{deck1} L{t2 + 30},{deck1} L{t2 + 30},{deck1 + 6} L-10,{deck1 + 6} Z")],
                  d=0.75, wob=0.1))
    c0, cc, c1 = (t1, top1 + 2), ((t1 + t2) / 2, deck1 + 46), (t2, top1 + 2)
    sus = []
    for i in range(1, 16):
        x, y = quad(c0, cc, c1, i / 16)
        sus.append(f"M{x:.1f},{y:.1f} L{x:.1f},{deck1}")
    stays = " ".join(f"M{x},{top1 + 4} L{x + dx},{deck1}" for x in (t1, t2) for dx in (-34, -20, 20, 34))
    b.append(ink("#8b7466", [path(" ".join(sus))], d=0.35, w=1.1, wob=0.05))
    b.append(ink("#8b7466", [path(stays)], d=0.3, w=1.1, wob=0.05))
    b.append(ink("#6f5a4e", [path(f"M-10,{deck1 - 10} Q4,{top1 + 20} {t1},{top1 + 2} Q{cc[0]},{cc[1]} {t2},{top1 + 2} "
                                  f"Q{t2 + 14},{top1 + 26} {t2 + 30},{deck1 - 4}")], d=0.7, w=2.6, wob=0.12))
    # -- bridge two: steel towers, a lower deck
    s1, s2, top2, deck2 = 330, 462, 46, 140
    legs = []
    for x in (s1, s2):
        legs += [path(f"M{x - 11},200 L{x - 9},{top2} L{x - 4},{top2} L{x - 5},200 Z"),
                 path(f"M{x + 5},200 L{x + 4},{top2} L{x + 9},{top2} L{x + 11},200 Z"),
                 path(f"M{x - 10},{top2 + 6} L{x + 10},{top2 + 6} L{x + 10},{top2 + 12} L{x - 10},{top2 + 12} Z")]
    b.append(wash(STEEL, legs, d=0.78, edge=1.2, wob=0.1, gran=0.2))
    b.append(ink("#5f7896", [path(" ".join(f"M{x - 7},{y} L{x + 7},{y + 22} M{x + 7},{y} L{x - 7},{y + 22}"
                                          for x in (s1, s2) for y in (top2 + 16, top2 + 50, deck2 + 12)))], d=0.4, w=1.2, wob=0.05))
    b.append(wash("#6f87a3", [path(f"M262,{deck2} L496,{deck2} L496,{deck2 + 6} L262,{deck2 + 6} Z")], d=0.75, wob=0.1))
    c0, cc, c1 = (s1, top2 + 2), ((s1 + s2) / 2, deck2 + 40), (s2, top2 + 2)
    sus = []
    for i in range(1, 12):
        x, y = quad(c0, cc, c1, i / 12)
        sus.append(f"M{x:.1f},{y:.1f} L{x:.1f},{deck2}")
    for x0, x1 in ((s1, 262), (s2, 496)):
        for i in range(1, 5):
            t = i / 5
            x = x0 + (x1 - x0) * t
            y = top2 + 2 + (deck2 - 8 - top2) * t ** 1.6
            sus.append(f"M{x:.1f},{y:.1f} L{x:.1f},{deck2}")
    b.append(ink("#6a7f9a", [path(" ".join(sus))], d=0.35, w=1.1, wob=0.05))
    b.append(ink("#4f6684", [path(f"M262,{deck2 - 8} Q{s1 - 30},{top2 + 30} {s1},{top2 + 2} Q{cc[0]},{cc[1]} {s2},{top2 + 2} "
                                  f"Q{s2 + 18},{top2 + 30} 496,{deck2 - 6}")], d=0.7, w=2.6, wob=0.12))
    # the running trail: along deck one, a hop down, along deck two
    trail = (f"M0,{deck1 - 9} L{t2 + 22},{deck1 - 9} Q{t2 + 60},{deck1 - 30} 280,{deck2 - 9} L470,{deck2 - 9}")
    b.append(dotted(ink("#c0603a", [path(trail)], d=0.8, w=4, wob=0.05), "0.1 11"))
    # birds
    b.append(ink("#9a9aa6", [path("M120,30 q6,-6 12,0 q6,-6 12,0 M150,46 q5,-5 10,0 q5,-5 10,0 M392,20 q5,-5 10,0 q5,-5 10,0")],
                 d=0.6, w=2, wob=0.2))
    return svg(510, 226, "".join(b))


# ------------------------------------------------------------------------------------------------ rain into the nightstand
RAIN_TRAIL = [(126, 128), (150, 196), (112, 262), (90, 330), (128, 398), (150, 450), (110, 500), (114, 538)]


def ap_rain():
    """A raincloud in the top-left margin dripping a wavy trail of drops down to the nightstand's spout."""
    b = []
    cloud = path("M44,104 Q22,104 24,86 Q26,66 52,68 Q58,38 94,40 Q114,16 148,30 Q178,24 190,52 Q220,54 220,80 "
                 "Q220,104 194,104 Z")
    b.append(wash("#b9c6d8", [cloud], d=0.55, edge=1.4, wob=0.35, gran=0.2))
    b.append(wash("#8fa2bd", [path("M44,104 Q60,90 110,96 Q160,88 194,104 Z")], d=0.3, soft=0.6, wob=0.3))
    # a sleepy face on the cloud
    b.append(ink("#6f7f99", [path("M100,74 q6,5 12,0 M138,74 q6,5 12,0 M118,86 q7,5 14,0")], d=0.6, w=2.2, wob=0.1))
    # drops along a smooth wave, getting a touch bigger as they go
    pts = RAIN_TRAIL
    drops = []
    n = 15
    for i in range(n):
        u = i / (n - 1) * (len(pts) - 1)
        k = min(int(u), len(pts) - 2)
        f = u - k
        f = f * f * (3 - 2 * f)
        x = pts[k][0] + (pts[k + 1][0] - pts[k][0]) * f
        y = pts[k][1] + (pts[k + 1][1] - pts[k][1]) * (u - k)
        drops.append(drop(x, y, 4.5 + 2.5 * i / n))
    b.append(wash(WATER, drops, d=0.75, edge=1.5, wob=0.08))
    return svg(260, 590, "".join(b))


def ap_nightstand():
    os.environ["BARE"] = "1"
    try:
        return storybook.nightstand()
    finally:
        os.environ.pop("BARE", None)


# ------------------------------------------------------------------------------------------------ blossom branch
def ap_branch():
    """A cherry branch hanging in from the top-right corner, shedding petals."""
    b = []
    main = "M330,6 Q250,10 190,34 Q130,56 60,58 Q36,58 22,50"
    twigs = ("M190,34 Q176,64 150,86 M250,16 Q246,44 228,66 M120,52 Q104,30 88,22 M290,10 Q300,40 294,70 "
             "M90,58 Q80,74 64,84")
    b.append(wash("#7a5a48", [stroke(main, 7), stroke(twigs, 3.6)], d=0.8, edge=1.1, wob=0.15))
    spots = [(26, 50, 13), (60, 58, 15), (88, 22, 14), (64, 86, 12), (120, 52, 16), (150, 88, 15), (172, 44, 12),
             (196, 32, 16), (228, 68, 15), (250, 16, 14), (270, 40, 12), (294, 72, 15), (312, 18, 16), (106, 76, 10)]
    pet = []
    for i, (x, y, r) in enumerate(spots):
        pet += blossom(x, y, r, rot=i * 0.7)
    b.append(wash(PINK, pet, d=0.62, edge=1.2, wob=0.2))
    b.append(wash(PINK_D, [circle(x, y, r * 0.24) for x, y, r in spots], d=0.7, wob=0.1))
    buds = [(40, 70), (138, 30), (210, 54), (276, 60), (100, 40)]
    b.append(wash("#e9708f", [ellipse(x, y, 4, 5.5) for x, y in buds], d=0.8, wob=0.1))
    b.append(wash("#8cbf6a", [path(f"M{x},{y + 4} q-6,6 -2,12 q6,-4 2,-12 Z") for x, y in buds]
                  + [path("M160,64 q14,-6 22,4 q-12,8 -22,-4 Z"), path("M236,30 q12,-10 22,0 q-12,8 -22,0 Z")], d=0.65, wob=0.15))
    falling = [(150, 140, 0.3), (210, 182, 1.2), (176, 230, 2.0), (250, 120, 0.9), (232, 262, 2.6), (280, 196, 1.7)]
    b.append(wash(PINK, [path(f"M{x},{y} q{7 * math.cos(a):.1f},{-9 + 3 * math.sin(a):.1f} {12 * math.cos(a):.1f},{12 * math.sin(a):.1f} "
                              f"q{-9 * math.cos(a):.1f},{4:.1f} {-12 * math.cos(a):.1f},{-12 * math.sin(a):.1f} Z")
                         for x, y, a in falling], d=0.6, wob=0.15))
    return svg(336, 280, "".join(b))


# ------------------------------------------------------------------------------------------------ chess hop
def ap_hop():
    """Three faint board squares and a dotted L the knight hops along (down two, across one)."""
    b = []
    sq = []
    for r in range(3):
        for c in range(2):
            if (r + c) % 2 == 0:
                sq.append(path(f"M{20 + 54 * c},{16 + 54 * r} l54,0 l0,54 l-54,0 Z"))
    b.append(wash("#f3ead8", [path("M20,16 l108,0 l0,162 l-108,0 Z")], d=0.35, edge=1.0, wob=0.03, gran=0.0, extra='dry="0"'))
    b.append(wash("#b59a7c", sq, d=0.42, edge=1.0, wob=0.03, gran=0.0, extra='dry="0"'))
    b.append(ink("#9a7f64", [path("M20,16 l108,0 l0,162 l-108,0 Z")], d=0.55, w=1.6, wob=0.03))
    b.append(dotted(ink("#c0603a", [path("M47,43 L47,151 L64,151")], d=0.9, w=4.5, wob=0.03), "0.1 12"))
    b.append(ink("#c0603a", [path("M60,143 L72,151 L60,159")], d=0.9, w=3, wob=0.03))
    b.append(ink("#c0603a", [circle(47, 43, 7)], d=0.6, w=2.4, wob=0.05))
    return svg(150, 196, "".join(b))


# ------------------------------------------------------------------------------------------------ cheese, tacos
def ap_wedge():
    """A classic cheese wedge, point to the left."""
    b = []
    side = path("M8,70 L104,70 L104,34 Z")
    top = path("M8,70 L104,34 L112,30 L18,64 Z")
    rind = path("M104,70 L104,34 L112,30 L112,64 Z")
    b.append(wash("#f5c955", [side], d=0.75, edge=1.3, wob=0.1, gran=0.15))
    b.append(wash("#fae49a", [top], d=0.55, edge=1.3, wob=0.1))
    b.append(wash("#e7a83c", [rind], d=0.75, wob=0.08))
    b.append(wash("#d9a032", [circle(62, 60, 5), circle(84, 52, 4), circle(92, 63, 3.5), circle(44, 66, 2.6)], d=0.6, wob=0.1))
    b.append(ink("#b98a3a", [path("M8,70 L104,70 L104,34 Z M104,34 L112,30 L112,64 L104,70 M8,70 L18,64 L112,30")], d=0.45, w=1.5, wob=0.08))
    b.append(wash("#9aa3b8", [ellipse(60, 74, 52, 4)], d=0.25, soft=0.5))
    return svg(120, 82, "".join(b))


def ap_taco():
    """A side-on taco: lettuce, tomato and cheese frilling over the top of the shell."""
    b = []
    shell = path("M10,76 Q10,26 66,24 Q122,26 122,76 Z")
    b.insert(0, f'<g reserve="shell">{shell}</g>')
    frill = "M6,64 " + " ".join(f"Q{x + 6},{y - 14} {x + 12},{y}" for x, y in
                               [(6, 64), (18, 44), (30, 30), (42, 22), (54, 18), (66, 18), (78, 20), (90, 26), (102, 36), (114, 50)]) + \
        " L126,64 L126,80 L6,80 Z"
    b.append(wash("#8cc063", [path(frill)], d=0.7, wob=0.2, extra='keepout="shell"'))
    b.append(wash("#e0553f", [circle(34, 20, 6), circle(70, 12, 6.5), circle(102, 26, 5.5)], d=0.8, wob=0.1, extra='keepout="shell"'))
    b.append(wash("#f6d35a", [path("M48,14 l6,-6 l4,8 Z"), path("M86,14 l7,-5 l2,9 Z")], d=0.7, wob=0.1, extra='keepout="shell"'))
    b.append(wash("#f1c46a", [shell], d=0.75, edge=1.3, wob=0.12, gran=0.25))
    b.append(wash("#d99a48", [circle(40, 56, 2.5), circle(70, 46, 2.5), circle(96, 60, 2.5), circle(58, 66, 2)], d=0.6, wob=0.1))
    b.append(ink("#c08a3a", [shell], d=0.45, w=1.6, wob=0.1))
    b.append(wash("#9aa3b8", [ellipse(66, 82, 54, 4)], d=0.25, soft=0.5))
    return svg(132, 90, "".join(b))


# ------------------------------------------------------------------------------------------------ cape cod sea
def ap_sea():
    """A strip of sea with a sailboat and a gull, to sit behind the lighthouse."""
    b = []
    b.append(wash(WATER, [path("M0,70 Q120,58 240,66 Q360,56 460,64 L460,120 Q340,132 230,124 Q110,134 0,122 Z")],
                  d=0.5, edge=1.3, wob=0.5, extra='dry="0"'))
    b.append(ink(WATER_D, [path("M30,96 q8,-6 16,0 q8,6 16,0 M140,104 q8,-6 16,0 M330,92 q8,-6 16,0 q8,6 16,0 M410,108 q8,-6 16,0")],
                 d=0.45, w=2.2, wob=0.3))
    b.append(wash("#f7f3ea", [path("M92,70 L92,22 L122,66 Z"), path("M88,70 L88,32 L66,66 Z")], d=0.3, edge=1.6, wob=0.08))
    b.append(ink("#b5a89a", [path("M92,70 L92,22 L122,66 Z M88,70 L88,32 L66,66 Z")], d=0.4, w=1.3, wob=0.08))
    b.append(wash("#d9784e", [path("M62,72 L128,72 Q120,84 70,84 Z")], d=0.75, wob=0.08))
    b.append(ink("#9a9aa6", [path("M380,26 q6,-6 12,0 q6,-6 12,0")], d=0.6, w=2, wob=0.2))
    return svg(460, 140, "".join(b))


# ------------------------------------------------------------------------------------------------ the train
def ap_train():
    """Hudson hills, the river, and a little red train heading right and off the page."""
    b = []
    W = 800
    e0, ground = 580, 302
    puffs = [(e0 + 150, ground - 120, 14), (e0 + 120, ground - 150, 18), (e0 + 80, ground - 178, 22), (e0 + 26, ground - 196, 24),
             (e0 - 40, ground - 206, 20), (e0 - 96, ground - 210, 15)]
    b.append(f'<g reserve="steam">{"".join(circle(x, y, r) for x, y, r in puffs)}</g>')
    b.append(wash("#f4dca0", [circle(700, 60, 26)], d=0.45, soft=0.3, extra='keepout="steam"'))
    b.append(wash("#aeb8d6", [path(f"M40,190 Q110,96 200,120 Q270,60 360,104 Q440,64 520,110 Q600,80 680,126 Q740,110 {W},140 "
                                   f"L{W},230 L40,230 Z")], d=0.45, edge=1.0, wob=0.4, gran=0.15,
                  extra='keepout="steam"'))
    b.append(wash("#8fb87e", [path(f"M30,210 Q130,150 240,172 Q330,140 430,170 Q540,146 640,176 Q720,160 {W},180 L{W},236 L30,236 Z")],
                  d=0.55, edge=1.0, wob=0.4, gran=0.2, extra='keepout="steam"'))
    # a little village on the near hill: houses + a steeple
    hs = [(96, 196, 18, 14), (122, 200, 16, 12), (150, 194, 20, 15), (190, 198, 16, 12)]
    b.append(wash("#f2e6d0", [path(f"M{x},{y} l0,-{h} l{w / 2},-9 l{w / 2},9 l0,{h} Z") for x, y, w, h in hs]
                  + [path("M172,198 l0,-24 l5,-16 l5,16 l0,24 Z")], d=0.45, edge=1.4, wob=0.08))
    b.append(wash("#c0603a", [path(f"M{x - 2},{y - h} l{w / 2 + 2},-10 l{w / 2 + 2},10 Z") for x, y, w, h in hs], d=0.6, wob=0.08))
    b.append(wash(WATER, [path(f"M20,232 Q300,222 {W},230 L{W},266 Q400,272 20,264 Z")], d=0.5, wob=0.4, extra='dry="0"'))
    b.append(ink(WATER_D, [path("M80,248 q8,-5 16,0 M260,252 q8,-5 16,0 M470,246 q8,-5 16,0 M640,252 q8,-5 16,0")],
                 d=0.4, w=2, wob=0.3))
    # embankment and track
    b.append(wash("#d9c7a2", [path(f"M0,{ground - 10} Q400,{ground - 18} {W},{ground - 10} L{W},{ground + 12} L0,{ground + 12} Z")],
                  d=0.45, wob=0.3))
    ties = " ".join(f"M{x},{ground - 3} L{x + 4},{ground + 5}" for x in range(6, W, 16))
    b.append(ink("#8a6a52", [path(ties)], d=0.5, w=3, wob=0.1))
    b.append(ink("#6a6470", [path(f"M0,{ground - 3} L{W},{ground - 3}")], d=0.7, w=2.2, wob=0.05))
    # cars
    cars = [(250, 400), (414, 564)]
    body = []
    for x0, x1 in cars:
        body.append(path(f"M{x0},{ground - 14} L{x0},{ground - 62} Q{x0},{ground - 70} {x0 + 8},{ground - 70} "
                         f"L{x1 - 8},{ground - 70} Q{x1},{ground - 70} {x1},{ground - 62} L{x1},{ground - 14} Z"))
    b.append(wash("#f1e6cc", body, d=0.5, edge=1.4, wob=0.08))
    b.append(wash("#5f8fb8", [path(f"M{x0},{ground - 30} L{x1},{ground - 30} L{x1},{ground - 22} L{x0},{ground - 22} Z")
                              for x0, x1 in cars], d=0.7, wob=0.05))
    b.append(wash("#7da7c8", [path(f"M{x},{ground - 60} l18,0 l0,20 l-18,0 Z") for x0, x1 in cars
                              for x in range(x0 + 12, x1 - 18, 28)], d=0.6, wob=0.05))
    b.append(ink("#8a7a6a", body, d=0.4, w=1.5, wob=0.08))
    b.append(ink("#6a6470", [path(" ".join(f"M{x0 - 14},{ground - 24} L{x0},{ground - 24}" for x0, _ in cars[1:]) +
                                  f" M{cars[0][1]},{ground - 24} L{cars[1][0]},{ground - 24} M{cars[1][1]},{ground - 24} L580,{ground - 24}")],
                 d=0.6, w=2.4, wob=0.05))
    # engine: cab at the back, boiler forward, stack, cowcatcher
    eng = [path(f"M{e0},{ground - 14} L{e0},{ground - 86} L{e0 + 58},{ground - 86} L{e0 + 58},{ground - 14} Z"),
           path(f"M{e0 + 58},{ground - 18} L{e0 + 58},{ground - 60} Q{e0 + 150},{ground - 66} {e0 + 176},{ground - 54} "
                f"L{e0 + 176},{ground - 18} Z")]
    b.append(wash("#cf5a45", eng, d=0.78, edge=1.3, wob=0.08, gran=0.15))
    b.append(wash("#3f4656", [path(f"M{e0 - 6},{ground - 92} L{e0 + 64},{ground - 92} L{e0 + 64},{ground - 84} L{e0 - 6},{ground - 84} Z"),
                              path(f"M{e0 + 136},{ground - 62} L{e0 + 134},{ground - 100} L{e0 + 158},{ground - 100} L{e0 + 154},{ground - 60} Z"),
                              path(f"M{e0 + 176},{ground - 46} L{e0 + 206},{ground - 6} L{e0 + 176},{ground - 6} Z")], d=0.75, wob=0.06))
    b.append(wash("#f6d27a", [path(f"M{e0 + 14},{ground - 74} l28,0 l0,24 l-28,0 Z"), circle(e0 + 182, ground - 48, 6)], d=0.7, wob=0.05))
    b.append(wash("#e9b84e", [path(f"M{e0 + 58},{ground - 34} L{e0 + 176},{ground - 34} L{e0 + 176},{ground - 28} L{e0 + 58},{ground - 28} Z")],
                  d=0.7, wob=0.05))
    wheels = [(x, ground - 12) for x0, x1 in cars for x in (x0 + 24, x0 + 50, x1 - 50, x1 - 24)]
    wheels += [(e0 + 22, ground - 14), (e0 + 84, ground - 16), (e0 + 124, ground - 16), (e0 + 160, ground - 12)]
    big = {(e0 + 84, ground - 16), (e0 + 124, ground - 16)}
    b.append(wash("#3f4656", [circle(x, y, 16 if (x, y) in big else 11) for x, y in wheels], d=0.8, wob=0.06))
    b.append(wash("#c9c4bc", [circle(x, y, 4) for x, y in wheels], d=0.6, wob=0.05))
    b.append(ink("#3f4656", [path(f"M{e0 + 84},{ground - 16} L{e0 + 124},{ground - 16}")], d=0.7, w=3, wob=0.05))
    # puffs of steam trailing back and up (reserved out of the hills)
    b.append(wash("#e6e7ee", [circle(x, y, r) for x, y, r in puffs], d=0.35, edge=1.5, wob=0.3))
    b.append(ink("#aeb3c4", [circle(x, y, r) for x, y, r in puffs], d=0.4, w=1.6, wob=0.3))
    # foreground grass + blossom trees and forsythia
    b.append(wash("#b6d48a", [path(f"M0,{ground + 10} Q200,{ground + 2} 420,{ground + 12} Q620,{ground + 4} {W},{ground + 12} "
                                   f"L{W},360 L0,360 Z")], d=0.5, edge=1.0, wob=0.4, gran=0.2))
    trees = [(70, ground + 30, PINK), (122, ground + 34, "#f6cf5a"), (176, ground + 26, PINK), (700, ground + 36, PINK),
             (40, ground + 40, "#f6cf5a")]
    b.append(ink("#8a6a4a", [path(" ".join(f"M{x},{y} L{x},{y + 22}" for x, y, _ in trees))], d=0.6, w=4, wob=0.2))
    for col in {c for _, _, c in trees}:
        b.append(wash(col, [circle(x, y - 10, 20) for x, y, c in trees if c == col], d=0.7, edge=1.1, wob=0.35))
    return svg(W, 360, "".join(b))


# ------------------------------------------------------------------------------------------------ cape cod scene
def ap_cape():
    """Cape Cod: a soft sky, a deep-blue sea, a dune island with a red-and-white lighthouse and keeper's cottage, a sailboat."""
    W, H = 460, 260
    b = []
    tower = path("M318,170 L322,74 L342,74 L346,170 Z")
    lantern = path("M318,74 L346,74 L346,58 L318,58 Z") + path("M314,58 Q332,36 350,58 Z")
    sails = path("M112,150 L112,64 L152,146 Z") + path("M106,150 L106,82 L74,146 Z")
    cottage = path("M360,172 L360,150 L384,136 L408,150 L408,172 Z")
    b.append(f'<g reserve="light">{tower}{lantern}</g>')
    b.append(f'<g reserve="sails">{sails}</g>')
    b.append(f'<g reserve="cot">{cottage}</g>')
    dune = path("M232,178 Q262,150 312,160 Q360,146 410,160 Q446,166 452,186 Q420,198 340,198 Q262,198 232,178 Z")
    b.append(f'<g reserve="dune">{dune}</g>')
    sky = path("M8,176 Q0,50 110,22 Q230,-4 350,14 Q456,32 454,176 Z")
    b.append(wash("#9cc6e6", [sky], d=0.62, edge=0.7, wob=0.5, gran=0.1, soft=0.3, extra='keepout="light,sails,cot" dry="0"'))
    b.append(wash("#f6cf9e", [path("M10,176 Q230,120 452,176 L452,150 Q230,100 10,150 Z")], d=0.4, soft=0.7,
                  extra='keepout="light,sails,cot" dry="0"'))
    b.append(wash("#ffffff", [path("M60,60 Q70,48 90,52 Q100,40 118,48 Q136,48 134,62 Z")], d=0.0))
    # sea: deep blue, lighter at the far edge, fading into the paper at the bottom
    sea = path("M2,160 Q230,150 458,160 L458,226 Q340,252 230,244 Q110,254 2,232 Z")
    b.append(wash("#3f86bf", [sea], d=0.72, edge=1.0, wob=0.45, gran=0.15, extra='keepout="light,sails,cot,dune" dry="0"'))
    b.append(wash("#7fb6dc", [path("M2,160 Q230,150 458,160 L458,172 Q230,162 2,172 Z")], d=0.45, soft=0.4, extra='keepout="dune,light,cot"'))
    # the dune island
    b.append(wash("#e9c88a", [dune], d=0.8, edge=1.2, wob=0.3, gran=0.35, extra='keepout="light,cot"'))
    b.append(wash("#c9a46a", [path("M240,184 Q340,204 448,188 Q420,198 340,200 Q262,200 240,184 Z")], d=0.5, soft=0.3))
    grass = " ".join(f"M{x},{y} Q{x + dx * 0.4},{y - 10} {x + dx},{y - 20}" for x, y, dx in
                     ((250, 172, -4), (258, 168, 4), (270, 164, -2), (292, 162, 5), (300, 162, -4), (420, 166, 4),
                      (432, 170, -5), (440, 174, 3), (354, 160, -3)))
    b.append(ink("#5f8f44", [path(grass)], d=0.8, w=2, wob=0.2))
    # lighthouse: red top half, white bottom, dark lantern; crisp outline
    b.append(wash("#d23f32", [path("M320,120 L322,74 L342,74 L344,120 Z")], d=0.85, edge=1.2, wob=0.06))
    b.append(wash("#dfe4ea", [path("M336,170 L340,74 L342,74 L346,170 Z")], d=0.5, soft=0.3))
    b.append(wash("#fbe8a0", [path("M320,72 L344,72 L344,60 L320,60 Z")], d=0.7, wob=0.03))
    b.append(wash("#2f3546", [path("M314,58 Q332,36 350,58 Z"), path("M316,74 L348,74 L348,78 L316,78 Z"),
                              path("M329,170 L329,156 Q332,152 335,156 L335,170 Z"), path("M330,96 L334,96 L334,104 L330,104 Z")],
                  d=0.85, wob=0.04))
    b.append(ink("#2f3546", [tower, path("M318,74 L318,58 M346,74 L346,58 M326,60 L326,72 M338,60 L338,72")], d=0.7, w=1.6, wob=0.05))
    b.append(wash("#fbe8a0", [path("M346,66 L404,54 L404,78 Z")], d=0.35, soft=0.6))
    # keeper's cottage
    b.append(wash("#b9c0c8", [path("M362,172 L362,152 L406,152 L406,172 Z")], d=0.55, wob=0.05, gran=0.3))
    b.append(wash("#c0503e", [path("M358,152 L384,136 L410,152 Z")], d=0.85, wob=0.05))
    b.append(wash("#2f3546", [path("M368,158 l8,0 l0,8 l-8,0 Z"), path("M390,158 l8,0 l0,8 l-8,0 Z")], d=0.7, wob=0.03))
    b.append(ink("#2f3546", [cottage], d=0.6, w=1.4, wob=0.05))
    # sailboat: white sails with a dark outline, red hull
    b.append(wash("#e7ebf0", [path("M112,150 L112,64 L122,84 L122,148 Z")], d=0.45, soft=0.3))
    b.append(ink("#2f3546", [path("M112,150 L112,64 L152,146 Z M106,150 L106,82 L74,146 Z"), path("M109,60 L109,154")], d=0.75, w=1.8, wob=0.05))
    b.append(wash("#d23f32", [path("M66,152 L158,152 Q148,170 78,170 Z")], d=0.9, wob=0.06))
    b.append(ink("#ffffff", [path("M64,176 q10,-5 20,0 q10,5 20,0 q10,-5 20,0 q10,5 20,0")], d=0.0, w=2))
    b.append(ink("#235e8f", [path("M30,198 q8,-5 16,0 q8,5 16,0 M170,206 q8,-5 16,0 q8,5 16,0 M90,226 q8,-5 16,0 M380,218 q8,-5 16,0 q8,5 16,0 "
                                  "M60,180 q8,-5 16,0 q8,5 16,0")], d=0.6, w=2, wob=0.2))
    b.append(ink("#2f3546", [path("M190,62 q6,-6 12,0 q6,-6 12,0 M222,44 q5,-5 10,0 q5,-5 10,0 M262,80 q4,-4 8,0 q4,-4 8,0")], d=0.7, w=1.8, wob=0.15))
    return svg(W, H, "".join(b))


def ap_marg():
    """A margarita in a coupe glass: salted rim, a lime wheel."""
    b = []
    bowl = path("M14,30 Q20,58 62,62 L66,66 Q66,84 70,92 Q74,84 74,66 L78,62 Q120,58 126,30 Z")
    liquid = path("M18,34 Q24,56 62,58 L78,58 Q116,56 122,34 Z")
    b.append(wash("#eef4f8", [bowl], d=0.35, edge=1.4, wob=0.05))
    b.append(wash("#c9df5e", [liquid], d=0.8, edge=1.2, wob=0.1, gran=0.15))
    b.append(wash("#e9f3a8", [path("M30,38 Q34,48 50,50 L60,50 Q40,46 36,38 Z")], d=0.5, wob=0.05))
    b.append(wash("#d8e6ec", [path("M68,92 L72,92 L72,140 L68,140 Z"), ellipse(70, 146, 32, 7)], d=0.55, edge=1.4, wob=0.05))
    b.append(ink("#8aa4b6", [bowl, path("M68,92 L68,140 M72,92 L72,140"), ellipse(70, 146, 32, 7)], d=0.65, w=1.6, wob=0.05))
    # salt rim
    b.append(ink("#9fb3c4", [path("M12,30 L128,30")], d=0.7, w=3.4, wob=0.05))
    b.append(wash("#f4f6f8", [circle(16 + 6 * k, 29 + (k % 3 - 1) * 1.2, 1.6) for k in range(19)], d=0.6, wob=0.02, extra='dry="0"'))
    # lime wheel on the rim
    b.append(wash("#6fae2a", [circle(120, 26, 16)], d=0.88, edge=1.2, wob=0.05))
    b.append(wash("#d8ef8a", [circle(120, 26, 12)], d=0.75, wob=0.05))
    b.append(ink("#6fae2a", [path(" ".join(f"M120,26 L{120 + 11 * math.cos(a):.1f},{26 + 11 * math.sin(a):.1f}" for a in
                                        [i * math.pi / 4 for i in range(8)]))], d=0.6, w=1.2, wob=0.03))
    b.append(wash("#9aa3b8", [ellipse(70, 154, 40, 4)], d=0.3, soft=0.5))
    return svg(140, 160, "".join(b))


# ------------------------------------------------------------------------------------------------ the drive to cold spring
def ap_drive():
    """The Hudson Highlands: a steep ridge over the river, Cold Spring's little main street on the bank, and a small car
    winding along the river road toward it."""
    b = []
    W = 800
    b.append(wash("#c9d3ea", [path(f"M380,190 Q440,120 520,138 Q600,96 680,130 Q740,118 {W},150 L{W},236 L380,236 Z")],
                  d=0.45, edge=1.0, wob=0.4, gran=0.15))
    # Breakneck-style ridge: a steep rocky dome on the left, a lower shoulder across the river
    ridge = path("M0,236 Q20,150 80,96 Q130,58 180,70 Q230,90 270,150 Q300,196 340,220 L360,236 Z")
    b.append(wash("#6f9268", [ridge], d=0.7, edge=1.1, wob=0.35, gran=0.3))
    b.append(wash("#4f7650", [path("M70,110 Q110,140 120,236 L40,236 Q40,170 70,110 Z"), path("M180,72 Q200,130 240,236 L200,236 Q180,150 180,72 Z")],
                  d=0.4, soft=0.4, wob=0.3))
    b.append(ink("#9a9a8a", [path("M120,92 l-6,22 M150,80 l2,26 M200,96 l8,20 M236,124 l6,18 M96,120 l-4,16")], d=0.55, w=2.2, wob=0.2))
    b.append(wash("#a7b9a0", [path(f"M420,226 Q520,170 620,186 Q700,170 {W},196 L{W},236 L420,236 Z")], d=0.5, edge=1.0, wob=0.35))
    # the Hudson
    b.append(wash(WATER, [path(f"M0,232 Q300,224 {W},230 L{W},262 Q400,270 0,262 Z")], d=0.6, wob=0.4, extra='dry="0"'))
    b.append(ink(WATER_D, [path("M40,248 q8,-5 16,0 M200,252 q8,-5 16,0 M360,246 q8,-5 16,0 M520,250 q8,-5 16,0 M680,248 q8,-5 16,0")],
                 d=0.45, w=2, wob=0.3))
    b.append(ink("#f4f4f4", [path("M150,240 L170,240 M560,244 L580,244")], d=0.0, w=2))
    # near bank
    bank = path(f"M0,262 Q400,256 {W},262 L{W},360 L0,360 Z")
    b.append(wash("#b6d48a", [bank], d=0.5, edge=1.0, wob=0.4, gran=0.2))
    # Cold Spring main street: a row of little shopfronts with awnings
    shops = [(500, 54, 44, "#e8c07a", "#c0503e"), (556, 46, 54, "#c97a6a", "#3f7f6a"), (604, 58, 40, "#9ab8c8", "#e0703e"),
             (664, 50, 50, "#f2e6d0", "#5f7fb8"), (716, 56, 46, "#d9a0b0", "#3f7f6a"), (774, 50, 52, "#e8d08a", "#c0503e")]
    base = 280
    for x, w, h, wall, awn in shops:
        b.append(wash(wall, [path(f"M{x},{base} L{x},{base - h} L{x + w},{base - h} L{x + w},{base} Z")], d=0.75, edge=1.2, wob=0.05, gran=0.15))
        b.append(wash("#5a4a44", [path(f"M{x - 2},{base - h - 4} L{x + w + 2},{base - h - 4} L{x + w + 2},{base - h} L{x - 2},{base - h} Z")],
                      d=0.75, wob=0.03))
        b.append(wash(awn, [path(f"M{x + 2},{base - 26} L{x + w - 2},{base - 26} L{x + w + 2},{base - 16} L{x - 2},{base - 16} Z")], d=0.85, wob=0.04))
        b.append(wash("#f6e8b8", [path(f"M{x + 6},{base - 14} L{x + w - 16},{base - 14} L{x + w - 16},{base - 2} L{x + 6},{base - 2} Z")],
                      d=0.6, wob=0.03))
        b.append(wash("#4a3a34", [path(f"M{x + w - 12},{base} L{x + w - 12},{base - 14} L{x + w - 4},{base - 14} L{x + w - 4},{base} Z")],
                      d=0.75, wob=0.03))
        b.append(wash("#7f97ad", [path(f"M{x + 8 + k * 14},{base - h + 8} l8,0 l0,10 l-8,0 Z") for k in range(int((w - 8) // 14))], d=0.6, wob=0.03))
        b.append(ink("#6a5a50", [path(f"M{x},{base} L{x},{base - h} L{x + w},{base - h} L{x + w},{base}")], d=0.45, w=1.2, wob=0.05))
    b.append(wash("#9aa3b8", [path(f"M490,{base} L{W},{base} L{W},{base + 6} L490,{base + 6} Z")], d=0.4, wob=0.1))
    # the river road and a little car on its way
    road = "M-10,322 Q130,296 260,314 Q380,332 470,306 Q560,284 650,294 Q730,302 810,292"
    b.append(wash("#b9b4ac", [stroke(road, 26)], d=0.65, wob=0.15, gran=0.3))
    b.append(dotted(ink("#f2c14e", [path(road)], d=0.85, w=2.4, wob=0.05), "10 10"))
    cx, cy = 360, 308
    car = path(f"M{cx - 38},{cy + 6} L{cx - 38},{cy - 8} Q{cx - 36},{cy - 14} {cx - 26},{cy - 15} L{cx - 18},{cy - 30} "
               f"Q{cx - 14},{cy - 34} {cx - 6},{cy - 34} L{cx + 14},{cy - 34} Q{cx + 22},{cy - 34} {cx + 26},{cy - 26} L{cx + 32},{cy - 16} "
               f"Q{cx + 42},{cy - 14} {cx + 42},{cy - 4} L{cx + 42},{cy + 6} Z")
    b.append(wash("#3fa3a0", [car], d=0.88, edge=1.2, wob=0.05))
    b.append(wash("#d9eef4", [path(f"M{cx - 15},{cy - 16} L{cx - 9},{cy - 29} L{cx + 2},{cy - 29} L{cx + 2},{cy - 16} Z"),
                              path(f"M{cx + 6},{cy - 16} L{cx + 6},{cy - 29} L{cx + 14},{cy - 29} Q{cx + 20},{cy - 28} {cx + 26},{cy - 16} Z")],
                  d=0.6, wob=0.03))
    b.append(wash("#5a3a2a", [circle(cx - 4, cy - 21, 4.2)], d=0.85, wob=0.03))
    b.append(wash("#e8c07a", [circle(cx + 12, cy - 21, 4.2)], d=0.85, wob=0.03))
    b.append(wash("#2f3546", [circle(cx - 22, cy + 6, 8), circle(cx + 26, cy + 6, 8)], d=0.9, wob=0.03))
    b.append(wash("#c9c4bc", [circle(cx - 22, cy + 6, 3), circle(cx + 26, cy + 6, 3)], d=0.6, wob=0.03))
    b.append(wash("#f6d27a", [circle(cx + 40, cy - 6, 3)], d=0.9, wob=0.02))
    b.append(ink("#1f5f5c", [car], d=0.6, w=1.6, wob=0.05))
    b.append(ink("#8a8a94", [path(f"M{cx - 52},{cy - 14} L{cx - 72},{cy - 16} M{cx - 50},{cy - 2} L{cx - 78},{cy - 2} M{cx - 52},{cy + 8} L{cx - 68},{cy + 10}")],
                 d=0.5, w=2, wob=0.15))
    b.append(wash("#e0573f", [heart(cx - 2, cy - 54, 0.38)], d=0.85, wob=0.05))
    # foreground blossom trees and forsythia
    trees = [(60, 344, PINK), (112, 350, "#f6cf5a"), (170, 346, PINK), (560, 338, "#f6cf5a"), (620, 344, PINK), (30, 352, "#f6cf5a")]
    b.append(ink("#8a6a4a", [path(" ".join(f"M{x},{y} L{x},{y + 22}" for x, y, _ in trees))], d=0.6, w=4, wob=0.2))
    for col in {c for _, _, c in trees}:
        b.append(wash(col, [circle(x, y - 10, 20) for x, y, c in trees if c == col], d=0.7, edge=1.1, wob=0.35))
    return svg(W, 360, "".join(b))


PIECES = {"ap_bridges": (ap_bridges, 1400), "ap_rain": (ap_rain, 700), "ap_nightstand": (ap_nightstand, 1100),
          "ap_branch": (ap_branch, 900), "ap_hop": (ap_hop, 420), "ap_wedge": (ap_wedge, 300), "ap_taco": (ap_taco, 340),
          "ap_sea": (ap_sea, 1200), "ap_train": (ap_train, 2100),
          "ap_cape": (ap_cape, 1250), "ap_marg": (ap_marg, 340), "ap_drive": (ap_drive, 2200)}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
