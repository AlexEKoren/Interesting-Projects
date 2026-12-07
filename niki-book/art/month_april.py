"""April spread: playing with the page. Two bridges arch over the title, rain drips down the margin into the
water nightstand, a blossom branch hangs off the top corner, a chess knight hops between entries, a cheese wedge
peeks out of a line, and the Cold Spring train runs along the bottom and off the edge.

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
    b.append(wash("#c9b49a", sq, d=0.38, edge=1.3, wob=0.08, gran=0.25))
    b.append(ink("#b39c84", [path("M20,16 l108,0 l0,162 l-108,0 Z")], d=0.3, w=1.4, wob=0.08))
    b.append(dotted(ink("#c0603a", [path("M47,43 L47,151 L92,151")], d=0.85, w=4.5, wob=0.03), "0.1 12"))
    b.append(ink("#c0603a", [path("M86,143 L98,151 L86,159")], d=0.85, w=3, wob=0.03))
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


PIECES = {"ap_bridges": (ap_bridges, 1400), "ap_rain": (ap_rain, 700), "ap_nightstand": (ap_nightstand, 1100),
          "ap_branch": (ap_branch, 900), "ap_hop": (ap_hop, 420), "ap_wedge": (ap_wedge, 300), "ap_taco": (ap_taco, 340),
          "ap_sea": (ap_sea, 1200), "ap_train": (ap_train, 2100)}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
