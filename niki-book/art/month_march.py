"""March spread: a storybook travel map. A dotted route runs from Ghent to a New York rooftop, takes off
up the middle of the spread, flies over the top to Seattle, and comes down the coast to Santa Barbara.

The map painting spans the whole spread (1536 x 960 page px); spot drawings are placed on top by
tools/month_march.py.  Run from niki-book/:  python3 art/month_march.py [key ...]   (WIDTH=1536 for a preview)
"""
import math
import os
import random
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, stroke, wash, ink, path, ellipse, circle, svg, watercolor

W, H = 1536, 960
SEA, SEA_D = "#9ccbe0", "#5f9fc2"
PATH_C = "#c0603a"


def smooth_open(pts):
    d = f"M{pts[0][0]},{pts[0][1]}"
    for i in range(1, len(pts) - 1):
        m = ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
        d += f" Q{pts[i][0]},{pts[i][1]} {m[0]:.1f},{m[1]:.1f}"
    return d + f" L{pts[-1][0]},{pts[-1][1]}"


def dotted(layer, dash="0.1 13"):
    return layer.replace('stroke-linecap="round"', f'stroke-linecap="round" stroke-dasharray="{dash}"')


def tree(x, y, s=1.0):
    return (path(f"M{x},{y - 30 * s} L{x + 12 * s},{y} L{x - 12 * s},{y} Z"),
            path(f"M{x - 1.6 * s},{y} L{x + 1.6 * s},{y} L{x + 1.6 * s},{y + 7 * s} L{x - 1.6 * s},{y + 7 * s} Z"))


def gable(x, base, w, h, steps=3):
    """A Flemish stepped-gable house front."""
    top = base - h
    sw, sh = w / (2 * steps + 1), 14
    pts = [(x, base), (x, top + steps * sh)]
    for i in range(steps):
        y = top + (steps - i) * sh
        pts += [(x + i * sw, y - sh), (x + (i + 1) * sw, y - sh)]
    pts += [(x + w - steps * sw, top)]
    for i in reversed(range(steps)):
        y = top + (steps - i) * sh
        pts += [(x + w - (i + 1) * sw, y), (x + w - (i + 1) * sw, y - sh)][:1] + [(x + w - i * sw, y - sh)]
    pts += [(x + w, top + steps * sh), (x + w, base)]
    # build a clean staircase: up the left side, flat top, down the right side
    left = [(x, base)]
    yy = top + steps * sh
    for i in range(steps):
        left += [(x + i * sw, yy), (x + i * sw, yy - sh)]
        yy -= sh
    left += [(x + steps * sw, yy)]
    right = [(w + 2 * x - px, py) for px, py in reversed(left)]
    pts = left + right
    return path("M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts) + " Z")


def march_map():
    rnd = random.Random(8)
    b = []
    # ---------------------------------------------------------------- compass rose, top-left
    cx, cy, r = 112, 108, 54
    b.append(wash("#f3e3c2", [circle(cx, cy, r + 6)], d=0.35, soft=0.4))
    b.append(ink("#a77a56", [circle(cx, cy, r), circle(cx, cy, r - 8)], d=0.45, w=2, wob=0.2))
    b.append(wash("#c0603a", [path(f"M{cx},{cy - r - 14} L{cx + 12},{cy} L{cx},{cy} Z"), path(f"M{cx},{cy + r + 14} L{cx - 12},{cy} L{cx},{cy} Z"),
                              path(f"M{cx - r - 14},{cy} L{cx},{cy - 12} L{cx},{cy} Z"), path(f"M{cx + r + 14},{cy} L{cx},{cy + 12} L{cx},{cy} Z")],
                  d=0.75, wob=0.12))
    b.append(wash("#e9b98e", [path(f"M{cx},{cy - r - 14} L{cx - 12},{cy} L{cx},{cy} Z"), path(f"M{cx},{cy + r + 14} L{cx + 12},{cy} L{cx},{cy} Z"),
                              path(f"M{cx - r - 14},{cy} L{cx},{cy + 12} L{cx},{cy} Z"), path(f"M{cx + r + 14},{cy} L{cx},{cy - 12} L{cx},{cy} Z")],
                  d=0.6, wob=0.12))
    diag = [path(f"M{cx + 38 * math.cos(a):.1f},{cy + 38 * math.sin(a):.1f} L{cx + 7 * math.cos(a + 1.2):.1f},{cy + 7 * math.sin(a + 1.2):.1f} "
                 f"L{cx + 7 * math.cos(a - 1.2):.1f},{cy + 7 * math.sin(a - 1.2):.1f} Z") for a in [math.pi / 4 + i * math.pi / 2 for i in range(4)]]
    b.append(wash("#7fa6c0", diag, d=0.6, wob=0.12))
    b.append(wash("#c0603a", [circle(cx, cy, 5)], d=0.9, wob=0.05))
    # a peppermint for the horse
    px, py = 132, 604
    b.append(wash("#fbf3ee", [circle(px, py, 12)], d=0.3, edge=1.6, wob=0.1))
    b.append(wash("#d9433b", [path(f"M{px},{py} L{px + 12 * math.cos(a):.1f},{py + 12 * math.sin(a):.1f} "
                                   f"A12,12 0 0,1 {px + 12 * math.cos(a + 0.6):.1f},{py + 12 * math.sin(a + 0.6):.1f} Z")
                              for a in [i * math.pi / 3 for i in range(6)]], d=0.8, wob=0.08))
    b.append(wash("#f0d7d4", [path(f"M{px - 12},{py} L{px - 22},{py - 7} L{px - 20},{py + 7} Z"),
                              path(f"M{px + 12},{py} L{px + 22},{py - 7} L{px + 20},{py + 7} Z")], d=0.5, wob=0.1))
    b.append(ink("#8a5a50", [circle(px, py, 12),
                             path(f"M{px - 12},{py} L{px - 22},{py - 7} L{px - 20},{py + 7} Z"),
                             path(f"M{px + 12},{py} L{px + 22},{py - 7} L{px + 20},{py + 7} Z")], d=0.5, w=1.4, wob=0.1))
    # ---------------------------------------------------------------- the New York harbour, bottom-left corner
    sea = "M0,790 Q70,770 150,800 Q240,832 300,880 Q330,912 318,960 L0,960 Z"
    b.append(wash(SEA, [path(sea)], d=0.5, edge=1.3, wob=0.7, gran=0.15, extra='dry="0"'))
    b.append(wash(SEA_D, [path("M0,860 Q90,840 170,880 Q230,910 240,960 L0,960 Z")], d=0.2, soft=0.7, wob=0.7, extra='dry="0"'))
    waves = " ".join(f"M{x},{y} q8,-7 16,0 q8,7 16,0" for x, y in ((24, 820), (210, 852), (40, 930), (150, 940), (262, 920)))
    b.append(ink("#4f8fb4", [path(waves)], d=0.55, w=2.4, wob=0.3))
    # ---------------------------------------------------------------- Seattle: hills, evergreens, a needle tower, rain
    b.append(wash("#cfe0c4", [path("M1300,330 Q1350,270 1410,300 Q1460,250 1530,284 L1536,340 L1300,340 Z")], d=0.45, soft=0.35))
    b.append(wash("#b8c7dc", [path("M1320,300 L1370,232 L1404,268 L1440,214 L1500,290 Z")], d=0.45, wob=0.3))  # the mountain
    b.append(wash("#fbfbfd", [path("M1430,226 L1440,214 L1452,230 L1446,236 L1438,228 Z")], d=0.2, wob=0.1))
    # rain cloud over Seattle
    b.append(wash("#c7cfdc", [path("M1314,96 Q1306,70 1334,66 Q1342,40 1374,46 Q1394,28 1418,46 Q1448,44 1448,70 Q1470,78 1460,96 Z")],
                  d=0.6, edge=1.3, wob=0.4))
    drops = [path(f"M{x},{y} q-4,8 0,11 q4,-3 0,-11 Z") for x, y in
             ((1334, 112), (1356, 128), (1380, 110), (1402, 132), (1424, 114), (1346, 150), (1392, 158), (1440, 146))]
    b.append(wash("#7fb0d2", drops, d=0.75, wob=0.05))
    # ---------------------------------------------------------------- the route
    walk1 = [(262, 540), (282, 586), (306, 628), (322, 672)]                          # Ghent -> the rooftop
    flight = [(704, 642), (746, 610), (770, 520), (782, 380), (790, 240), (806, 120), (850, 54), (960, 30), (1100, 26),
              (1230, 34), (1320, 52), (1372, 84)]                                                    # take off, fly over the top
    # (the flight lands in the rain cloud, then the walk resumes below Seattle)
    walk2 = [(1414, 344), (1452, 400), (1500, 470), (1496, 560), (1470, 640), (1400, 700), (1316, 742), (1290, 760)]  # down the coast
    b.append(dotted(ink(PATH_C, [path(smooth_open(walk1)), path(smooth_open(walk2))], d=0.8, w=5, wob=0.15)))
    b.append(dotted(ink(PATH_C, [path(smooth_open(flight))], d=0.75, w=3.4, wob=0.15), dash="12 10"))
    # stop rings
    rings = [(262, 540), (322, 672), (1414, 344), (1290, 760)]
    b.append(ink(PATH_C, [circle(x, y, 7) for x, y in rings], d=0.75, w=2.6, wob=0.1))
    # half-marathon loop beside the title: 13.1 miles round and round
    loop = [(520, 176)] + [(630 + 76 * math.cos(t), 132 + 44 * math.sin(t)) for t in [math.pi * (0.9 + i * 0.18) for i in range(12)]]
    b.append(dotted(ink("#b89a86", [path(smooth_open(loop))], d=0.8, w=4.5, wob=0.15)))
    b.append(ink("#6b4a36", [path("M700,150 L700,108")], d=0.8, w=2.4, wob=0.05))
    b.append(wash("#c0603a", [path("M701,108 L726,116 L701,126 Z")], d=0.85, wob=0.1))
    # ---------------------------------------------------------------- trees, birds, soft ground
    spots = [(48, 560, 0.7), (64, 578, 0.5), (226, 640, 0.7), (244, 656, 0.5), (720, 760, 0.8), (736, 780, 0.6),
             (1316, 380, 0.9), (1336, 396, 0.7), (1356, 372, 0.6), (1516, 360, 0.7), (1324, 620, 0.7), (1344, 636, 0.5),
             (1520, 640, 0.6), (1500, 900, 0.7), (1520, 920, 0.5), (812, 930, 0.6), (300, 360, 0.6), (210, 230, 0.6)]
    tops, trunks = [], []
    for x, y, s in spots:
        t, k = tree(x, y, s * 1.2)
        tops.append(t)
        trunks.append(k)
    b.append(wash("#86b373", tops, d=0.6, wob=0.2, gran=0.15))
    b.append(wash("#8a6a52", trunks, d=0.7, wob=0.1))
    birds = " ".join(f"M{x - 8},{y} q4,-6 8,0 q4,-6 8,0" for x, y in ((420, 40), (442, 54), (1250, 120), (1272, 108), (238, 300)))
    b.append(ink("#6b5a52", [path(birds)], d=0.6, w=2, wob=0.15))
    return svg(W, H, "".join(b))


def ma_cali():
    """A tiny reddish-brown shaggy dog trotting on a leash (side view)."""
    b = []
    coat, dark = "#c98656", "#8a4a2c"
    body = ("M70,120 Q66,92 92,86 L150,84 Q176,84 182,104 Q186,126 172,132 L176,168 L164,170 L160,136 L104,138 L100,170 "
            "L88,172 L86,136 Q72,134 70,120 Z")
    head = "M150,96 Q140,60 168,48 Q198,40 212,62 Q224,80 214,98 Q198,110 176,106 Q158,106 150,96 Z"
    tail = "M74,108 Q50,96 46,74 Q58,84 72,94 Z"
    b.append(wash(coat, [path(body), path(head), path(tail)], d=0.72, edge=1.2, wob=0.35, gran=0.15))
    b.append(wash(dark, [path("M170,58 Q160,64 158,86 Q160,104 170,108 Q178,96 176,74 Z")], d=0.5, soft=0.2, wob=0.3))   # ear
    b.append(wash("#e7b98e", [path("M196,74 Q214,72 220,84 Q214,96 198,94 Z")], d=0.5, soft=0.3, wob=0.2))   # lighter muzzle
    b.append(wash("#2a1a14", [circle(222, 84, 5.5), circle(196, 70, 4)], d=1.0, wob=0.03, extra='dry="0"'))
    b.append(ink(dark, [path("M80,112 q6,-8 12,-2 M110,98 q6,-8 12,-2 M136,100 q6,-8 12,-2 M100,150 l-2,14 M168,148 l2,14")],
                 d=0.4, w=2, wob=0.3))
    b.append(wash("#5c4a7a", [path("M160,100 Q170,110 186,106 L188,112 Q170,118 158,106 Z")], d=0.8, wob=0.1))   # collar
    b.append(ink("#7a5a44", [path("M176,108 Q206,40 260,6")], d=0.7, w=2.6, wob=0.2))                           # leash
    b.append(wash("#9aa3b8", [ellipse(130, 176, 66, 6)], d=0.35, soft=0.4))
    return svg(270, 190, "".join(b))


def ma_plane():
    """A little plane, no backdrop, nosing right and a touch up."""
    b = []
    body = "M20,70 Q40,56 120,54 L196,52 Q222,54 226,66 Q222,78 196,80 L60,82 Q30,82 20,70 Z"
    b.append(wash("#f4f2ee", [path(body)], d=0.35, edge=1.6, wob=0.15))
    b.append(wash("#e07a5a", [path("M24,68 L18,30 L40,32 L64,62 Z"), path("M60,76 L190,72 L190,76 L60,80 Z")], d=0.75, wob=0.12))
    b.append(wash("#7f9fc0", [path("M104,72 L74,116 L96,116 L146,72 Z"), path("M110,58 L94,30 L108,30 L134,56 Z")], d=0.6, wob=0.12))
    b.append(wash("#5f7f9f", [circle(x, 64, 3.2) for x in range(80, 190, 14)] + [path("M204,58 Q218,60 220,66 L204,66 Z")],
                  d=0.8, wob=0.05))
    b.append(ink("#a89c95", [path(body)], d=0.35, w=1.8, wob=0.15))
    b.append(ink("#c9d6e2", [path("M10,60 L-30,58 M12,72 L-40,72 M14,84 L-22,86")], d=0.6, w=2.4, wob=0.2))
    return svg(240, 130, "".join(b))


def ma_ghent():
    """Ghent, NY: a red barn with a green metal roof and a white silo on a mown hill, a gravel drive curving in,
    a little figure walking down it with a curly dog, big blue sky and clouds."""
    W, H = 400, 330
    b = []
    clouds = [path("M222,58 Q226,40 248,42 Q260,24 284,32 Q304,22 320,38 Q346,36 348,56 Q352,70 330,72 L236,72 Q218,70 222,58 Z"),
              path("M40,96 Q44,84 60,86 Q70,74 86,82 Q100,80 102,94 Q104,104 90,104 L50,104 Q38,104 40,96 Z"),
              path("M330,118 Q334,106 350,108 Q362,98 376,108 Q392,108 390,122 L338,124 Q328,124 330,118 Z")]
    silo_body = path("M282,262 L282,96 L324,96 L324,262 Q303,270 282,262 Z")
    dome = path("M280,98 Q280,62 303,60 Q326,62 326,98 Z")
    gable = path("M166,262 L166,160 L214,110 L262,160 L262,262 Z")
    side = path("M262,160 L384,172 L384,266 L262,262 Z")
    roof = path("M214,106 L340,116 L388,174 L262,160 Z")
    b.append(f'<g reserve="clouds">{"".join(clouds)}</g>')
    b.append(f'<g reserve="silo">{silo_body}{dome}</g>')
    b.append(f'<g reserve="barn">{gable}{side}{roof}</g>')
    drive = path("M0,330 Q20,300 56,272 Q96,246 150,236 L164,240 Q112,254 80,280 Q50,306 44,330 Z")
    b.append(f'<g reserve="drive">{drive}</g>')
    # sky: deep blue at the top fading toward the treeline
    sky = path("M8,190 Q0,60 60,24 Q160,-6 300,8 Q392,20 396,110 L396,200 Z")
    b.append(wash("#5d8ccc", [sky], d=0.7, edge=0.7, wob=0.5, gran=0.12, soft=0.25, extra='keepout="clouds,silo,barn" dry="0"'))
    b.append(wash("#3f6fb8", [path("M40,40 Q160,-4 300,10 Q380,20 390,70 Q250,40 40,70 Z")], d=0.45, soft=0.6,
                  extra='keepout="clouds,silo,barn" dry="0"'))
    b.append(wash("#c9d6e8", [path("M226,72 L346,72 Q330,80 236,78 Z"), path("M48,104 L98,104 Q86,110 54,108 Z")], d=0.4, soft=0.4))
    # treeline: rounded mixed greens + a couple of dark pines
    tl = [circle(x, y, r) for x, y, r in ((14, 196, 16), (36, 188, 18), (62, 194, 15), (88, 186, 19), (116, 192, 16), (142, 186, 18),
                                          (390, 196, 14), (372, 192, 12))]
    b.append(wash("#6f9a52", tl, d=0.7, edge=1.1, wob=0.4, gran=0.2, extra='keepout="barn,silo"'))
    pines = [path(f"M{x},{y - h} L{x + 9},{y} L{x - 9},{y} Z") for x, y, h in ((50, 200, 40), (104, 198, 46), (156, 200, 36))]
    b.append(wash("#3f6a45", pines, d=0.75, wob=0.2, extra='keepout="barn,silo"'))
    # the mown hill: bright green, darker toward the bottom, with mowing stripes
    lawn = path("M0,214 Q120,190 230,226 Q320,250 400,246 L400,330 L0,330 Z")
    b.append(wash("#8cc24e", [lawn], d=0.72, edge=0.9, wob=0.5, gran=0.15, extra='keepout="barn,silo,drive"'))
    b.append(wash("#6ea83a", [path("M0,280 Q200,262 400,290 L400,330 L0,330 Z")], d=0.45, soft=0.5, extra='keepout="drive"'))
    b.append(ink("#a6d468", [path("M150,300 Q260,284 390,296 M180,318 Q280,306 396,314 M120,280 Q250,264 370,276")], d=0.4, w=6, wob=0.4))
    # gravel two-track drive curving in from the bottom-left
    b.append(wash("#bfae90", [drive], d=0.75, wob=0.3, gran=0.5))
    b.append(wash("#8cc24e", [path("M20,330 Q38,302 72,278 Q100,260 136,246 Q106,262 80,284 Q54,308 28,330 Z")], d=0.6, wob=0.3))
    # the barn: red gable front, darker side wall, green metal roof, stone foundation
    b.append(wash("#b83a2c", [gable], d=0.82, edge=1.2, wob=0.15, gran=0.2, extra='keepout="silo"'))
    b.append(wash("#9a2f25", [side], d=0.82, edge=1.2, wob=0.15, gran=0.2, extra='keepout="silo"'))
    b.append(wash("#2f6b4f", [roof], d=0.85, edge=1.2, wob=0.12, gran=0.15, extra='keepout="silo"'))
    b.append(ink("#2f6b4f", [path("M162,164 L214,108 L266,164")], d=0.85, w=4, wob=0.08))
    b.append(ink("#8a2a20", [path(" ".join(f"M{262 + 2},{y} L280,{y + 1.5} M326,{y + 5.4} L384,{y + 10}" for y in range(176, 260, 12)))], d=0.25, w=1.2, wob=0.1))
    b.append(wash("#8f877b", [path("M262,258 L384,262 L384,272 L262,268 Z"), path("M166,258 L262,258 L262,268 L166,266 Z")],
                  d=0.7, wob=0.2, gran=0.5, extra='keepout="silo"'))
    # sliding doors with X braces, the dark opening, a window, a gable vent
    b.append(wash("#2a2420", [path("M196,262 L196,226 L218,226 L218,262 Z")], d=0.85, wob=0.05))
    b.append(wash("#2f6b4f", [path("M180,262 L180,224 L196,224 L196,262 Z"), path("M218,262 L218,224 L234,224 L234,262 Z"),
                              path("M178,222 L236,222 L236,226 L178,226 Z")], d=0.85, wob=0.06))
    b.append(ink("#cfe0d2", [path("M181,226 L195,260 M195,226 L181,260 M219,226 L233,260 M233,226 L219,260")], d=0.7, w=1.4, wob=0.05))
    b.append(wash("#eef0f2", [path("M244,226 L254,226 L254,244 L244,244 Z")], d=0.5, wob=0.05))
    b.append(ink("#2f6b4f", [path("M243,225 L255,225 L255,245 L243,245 Z M249,225 L249,245 M243,235 L255,235")], d=0.8, w=1.4, wob=0.05))
    b.append(wash("#3a2420", [path("M208,140 L220,140 L220,158 L208,158 Z")], d=0.7, wob=0.05))
    b.append(ink("#6a1a14", [gable, path("M262,160 L280,161.8 M326,166.4 L384,172 L384,266 L326,264.4 M280,263 L262,262")], d=0.45, w=1.4, wob=0.1))
    # the silo: white body (reserved), soft grey shading on the right, hoops, a ladder cage, silver dome with a hatch
    b.append(wash("#d7dbe2", [path("M310,262 L310,96 L324,96 L324,262 Q318,265 310,264 Z")], d=0.55, soft=0.4))
    b.append(ink("#b9bec8", [path(" ".join(f"M282,{y} Q303,{y + 4} 324,{y}" for y in range(108, 262, 11)))], d=0.45, w=1, wob=0.05))
    b.append(wash("#b9bec8", [dome], d=0.65, edge=1.3, wob=0.06))
    b.append(wash("#e9ebef", [path("M294,94 Q294,70 304,64 Q300,80 302,94 Z")], d=0.6, wob=0.05))
    b.append(ink("#9aa0ac", [path("M288,96 Q290,72 300,62 M312,62 Q322,72 320,96")], d=0.45, w=1, wob=0.05))
    b.append(wash("#2a2a30", [path("M284,90 Q284,72 296,66 L298,84 Z")], d=0.9, wob=0.05))
    b.append(ink("#f4f5f7", [path("M276,96 L276,190 M270,100 L270,186 M270,110 L276,110 M270,124 L276,124 M270,138 L276,138 "
                                  "M270,152 L276,152 M270,166 L276,166 M270,180 L276,180")], d=0.95, w=1.4, wob=0.05))
    b.append(ink("#8f96a2", [silo_body, dome], d=0.5, w=1.5, wob=0.08))
    b.append(wash("#7a8a6a", [ellipse(330, 272, 60, 6)], d=0.35, soft=0.5))
    # a little figure walking down the drive (grey sweater, pale jeans) and a curly grey-black dog
    fx, fy = 92, 268
    b.append(wash("#7b8a9c", [path(f"M{fx - 3},{fy - 6} L{fx - 4},{fy + 12} L{fx - 1},{fy + 12} L{fx},{fy} L{fx + 1},{fy + 12} "
                                   f"L{fx + 4},{fy + 12} L{fx + 3},{fy - 6} Z")], d=0.0))
    b.append(wash("#a9c3de", [path(f"M{fx - 4},{fy - 6} L{fx - 5},{fy + 13} L{fx - 1},{fy + 13} L{fx},{fy} L{fx + 1},{fy + 13} "
                                   f"L{fx + 5},{fy + 13} L{fx + 4},{fy - 6} Z")], d=0.8, wob=0.05))
    b.append(wash("#6d7278", [path(f"M{fx - 6},{fy - 6} L{fx - 5},{fy - 22} Q{fx},{fy - 25} {fx + 5},{fy - 22} L{fx + 6},{fy - 6} Z"),
                              path(f"M{fx + 5},{fy - 20} L{fx + 10},{fy - 10} L{fx + 8},{fy - 8} L{fx + 4},{fy - 14} Z")], d=0.85, wob=0.05))
    b.append(wash("#efc7a4", [circle(fx, fy - 29, 4.5)], d=0.8, wob=0.03))
    b.append(wash("#4a3226", [path(f"M{fx - 5},{fy - 30} Q{fx},{fy - 37} {fx + 5},{fy - 30} Q{fx},{fy - 33} {fx - 5},{fy - 30} Z")], d=0.9, wob=0.03))
    b.append(wash("#3a3a3e", [path(f"M{fx + 7},{fy - 10} l5,0 l0,9 l-5,0 Z")], d=0.8, wob=0.03))
    dx, dy = 46, 306
    dog = [circle(dx + k * 4, dy - (2 if k % 2 else 0), 5) for k in range(4)] + [circle(dx + 16, dy - 8, 5.5)]
    b.append(wash("#3e3e44", dog, d=0.8, wob=0.25, gran=0.3))
    b.append(wash("#d0d0d4", [circle(dx + 4, dy - 2, 2.2), circle(dx + 12, dy + 1, 2), circle(dx + 17, dy - 9, 1.6)], d=0.6, wob=0.1))
    b.append(ink("#2e2e33", [path(f"M{dx},{dy + 3} l-1,6 M{dx + 4},{dy + 3} l0,6 M{dx + 10},{dy + 3} l0,6 M{dx + 14},{dy + 3} l1,6")],
                 d=0.85, w=1.8, wob=0.05))
    b.append(wash("#7a8a6a", [ellipse(fx, fy + 14, 10, 2.5), ellipse(dx + 8, dy + 10, 12, 2.5)], d=0.35, soft=0.4))
    return svg(W, H, "".join(b))


def ma_sushi():
    """A sushi boat, saturated: deep wood hull with a curled bow, salmon + tuna nigiri, maki, tamago, shiso, wasabi, ginger."""
    b = []
    hull = path("M30,150 Q50,116 86,114 L380,114 Q424,110 446,62 Q462,64 456,86 Q444,150 396,182 L92,182 Q52,178 30,150 Z")
    deck = path("M70,116 L392,116 Q408,100 388,92 L86,92 Q56,98 70,116 Z")
    b.append(wash("#8a4a22", [hull], d=0.88, edge=1.2, wob=0.25, gran=0.3))
    b.append(wash("#5e2e12", [path("M40,160 Q60,180 92,182 L396,182 Q428,162 444,130 Q420,170 380,170 L92,170 Q60,170 40,160 Z")], d=0.6, soft=0.2))
    b.append(wash("#c98a4a", [deck], d=0.78, edge=1.1, wob=0.2, gran=0.25))
    b.append(ink("#4a2410", [path("M48,140 L432,140 M64,160 L418,160 M446,62 Q452,74 448,86")], d=0.65, w=2.4, wob=0.2))
    b.append(ink("#4a2410", [hull], d=0.55, w=2, wob=0.15))
    # rice beds (reserved white) then toppings
    rice = [ellipse(110, 96, 26, 12), ellipse(168, 94, 26, 12), ellipse(226, 94, 26, 12)]
    b.append(f'<g reserve="rice">{"".join(rice)}</g>')
    b.append(wash("#e8e2d4", rice, d=0.3, edge=1.6, wob=0.15))
    b.append(wash("#f2662e", [path("M82,90 Q110,66 138,86 Q132,96 110,96 Q88,96 82,90 Z")], d=0.92, wob=0.15))
    b.append(ink("#ffd8c4", [path("M96,84 l7,8 M110,80 l7,10 M124,82 l6,8")], d=0.9, w=2.4, wob=0.05))
    b.append(wash("#c4162e", [path("M140,88 Q168,64 196,84 Q190,94 168,94 Q146,94 140,88 Z")], d=0.92, wob=0.15))
    b.append(wash("#f5c21b", [path("M198,86 L254,82 L254,96 L198,100 Z")], d=0.9, wob=0.08))
    b.append(wash("#1c2620", [path("M220,84 L228,84 L228,100 L220,100 Z")], d=0.9, wob=0.03))
    for x in (282, 322):
        b.append(wash("#1c2620", [ellipse(x, 92, 18, 14)], d=0.92, wob=0.08, extra='dry="0"'))
        b.append(wash("#f4efe4", [ellipse(x, 92, 12, 9)], d=0.5, wob=0.08))
    b.append(wash("#f2662e", [ellipse(282, 92, 5, 4)], d=0.95, wob=0.05))
    b.append(wash("#3fae4a", [ellipse(322, 92, 5, 4)], d=0.95, wob=0.05))
    b.append(wash("#2f8f3a", [path("M346,96 Q366,50 400,70 Q384,92 346,96 Z")], d=0.88, wob=0.15))
    b.append(ink("#1f6a2a", [path("M350,94 Q374,74 396,70")], d=0.7, w=1.5, wob=0.05))
    b.append(wash("#86c43a", [circle(370, 100, 7)], d=0.9, wob=0.1))
    b.append(wash("#f07a92", [ellipse(394, 100, 11, 6)], d=0.8, wob=0.15))
    b.append(wash("#5a8fb8", [ellipse(240, 192, 210, 7)], d=0.4, soft=0.5))
    return svg(470, 200, "".join(b))


def ma_market():
    """A little farmers-market stall: striped scalloped awning, a crate counter, buckets of tulips out front."""
    b = []
    W, H = 260, 250
    stripes = []
    for i in range(8):
        x0 = 20 + i * 27.5
        stripes.append(path(f"M{x0},40 L{x0 + 27.5},40 L{x0 + 27.5},78 Q{x0 + 13.75},92 {x0},78 Z"))
    b.append(wash("#d8473f", stripes[::2], d=0.85, edge=1.2, wob=0.1))
    b.append(wash("#f6efe4", stripes[1::2], d=0.35, edge=1.5, wob=0.1))
    b.append(wash("#d8473f", [path("M14,40 L246,40 L232,24 L28,24 Z")], d=0.8, wob=0.1))
    b.append(ink("#9a2e28", [path("M20,40 L240,40 M14,40 L28,24 L232,24 L246,40")], d=0.6, w=1.6, wob=0.08))
    b.append(wash("#8a6a4a", [path("M28,86 L34,86 L34,212 L28,212 Z"), path("M226,86 L232,86 L232,212 L226,212 Z")], d=0.85, wob=0.05))
    # counter with crates of apples, greens, lemons
    b.append(wash("#c9a06a", [path("M24,150 L236,150 L236,212 L24,212 Z")], d=0.75, edge=1.1, wob=0.1, gran=0.3))
    b.append(ink("#8a6a4a", [path("M24,168 L236,168 M24,190 L236,190 M94,150 L94,212 M166,150 L166,212")], d=0.6, w=1.5, wob=0.08))
    b.append(wash("#d8373a", [circle(40 + 12 * k, 144 - (k % 2) * 4, 7) for k in range(5)], d=0.85, wob=0.1))
    b.append(wash("#5e9e42", [circle(110 + 12 * k, 142 - (k % 2) * 5, 9) for k in range(5)], d=0.8, wob=0.25))
    b.append(wash("#f4c430", [ellipse(182 + 12 * k, 144 - (k % 2) * 4, 7, 6) for k in range(4)], d=0.85, wob=0.1))
    b.append(wash("#f4ead6", [path("M100,112 L160,112 L160,132 L100,132 Z")], d=0.4, wob=0.05))
    b.append(ink("#5a4a3a", [path("M108,122 q4,-6 8,0 q4,6 8,0 M130,118 l0,8 M138,122 q4,-6 8,0")], d=0.6, w=1.4, wob=0.1))
    # buckets of tulips in front
    cols = ["#ef6f8a", "#e0473a", "#f2c14e", "#a77fcf", "#f29a5a", "#ef6f8a"]
    for i, bx in enumerate((50, 96, 142, 188)):
        b.append(wash("#9ab0c4", [path(f"M{bx - 16},{206} L{bx + 16},{206} L{bx + 12},{240} L{bx - 12},{240} Z")], d=0.75, edge=1.2, wob=0.06))
        b.append(ink("#6a7f94", [path(f"M{bx - 16},{206} L{bx + 16},{206}")], d=0.6, w=2, wob=0.05))
        st = []
        heads = []
        for k in range(4):
            tx = bx - 12 + k * 8
            ty = 176 + (k % 2) * 8 - (2 if k == 1 else 0)
            st.append(stroke(f"M{tx},{ty + 6} L{bx - 4 + k * 3},206", 2.2))
            heads.append((tx, ty, cols[(i + k) % len(cols)]))
        b.append(wash("#5e9e42", st, d=0.8, wob=0.1))
        for c in {h[2] for h in heads}:
            b.append(wash(c, [path(f"M{tx - 5},{ty} Q{tx - 6},{ty - 9} {tx - 2},{ty - 10} L{tx},{ty - 6} L{tx + 2},{ty - 10} "
                                   f"Q{tx + 6},{ty - 9} {tx + 5},{ty} Q{tx},{ty + 4} {tx - 5},{ty} Z") for tx, ty, cc in heads if cc == c],
                          d=0.9, wob=0.06))
    b.append(wash("#9aa3b8", [ellipse(130, 242, 112, 6)], d=0.3, soft=0.5))
    return svg(W, H, "".join(b))


def ma_needle():
    """A clear, generic space-needle tower: flared legs pinched at the waist, a saucer top with an orange halo, a spire."""
    b = []
    cx = 60
    legs = path(f"M{cx - 26},300 Q{cx - 6},200 {cx - 8},120 Q{cx - 12},96 {cx - 18},84 L{cx + 18},84 Q{cx + 12},96 {cx + 8},120 "
                f"Q{cx + 6},200 {cx + 26},300 L{cx + 14},300 Q{cx + 2},210 {cx},140 Q{cx - 2},210 {cx - 14},300 Z")
    b.append(wash("#7a849c", [legs], d=0.85, edge=1.2, wob=0.06))
    b.append(ink("#4a5066", [path(f"M{cx - 9},170 L{cx + 9},170 M{cx - 7},230 L{cx + 7},230 M{cx - 26},300 L{cx + 26},300")], d=0.6, w=1.6, wob=0.05))
    saucer = path(f"M{cx - 46},80 Q{cx},62 {cx + 46},80 Q{cx + 30},94 {cx},94 Q{cx - 30},94 {cx - 46},80 Z")
    b.append(wash("#e9e4da", [saucer], d=0.5, edge=1.4, wob=0.05))
    b.append(wash("#e0703e", [path(f"M{cx - 46},80 Q{cx},70 {cx + 46},80 Q{cx},76 {cx - 46},82 Z")], d=0.9, wob=0.04))
    b.append(wash("#9aa6bc", [path(f"M{cx - 26},70 Q{cx},54 {cx + 26},70 Q{cx},66 {cx - 26},70 Z")], d=0.8, wob=0.04))
    b.append(ink("#4a5066", [saucer, path(f"M{cx},60 L{cx},6")], d=0.7, w=1.8, wob=0.05))
    b.append(wash("#e0703e", [circle(cx, 8, 2.6)], d=0.9, wob=0.02))
    b.append(wash("#9aa3b8", [ellipse(cx, 304, 40, 4)], d=0.35, soft=0.5))
    return svg(120, 310, "".join(b))


def ma_tacos():
    """Two tacos on a little blue plate with a lime wedge."""
    b = []
    tac = "".join(path(f"M{x0 - 2},84 Q{x0 - 2},20 {x0 + 36},18 Q{x0 + 74},20 {x0 + 74},84 Z") for x0 in (40, 104))
    b.append(f'<g reserve="tacos">{tac}</g>')
    b.append(wash("#6fa6d6", [ellipse(110, 84, 100, 20)], d=0.7, edge=1.2, wob=0.1, extra='keepout="tacos"'))
    b.append(wash("#f4efe4", [ellipse(110, 82, 86, 14)], d=0.35, wob=0.1, extra='keepout="tacos"'))
    for x0 in (40, 104):
        shell = path(f"M{x0},84 Q{x0},34 {x0 + 36},32 Q{x0 + 72},34 {x0 + 72},84 Z")
        frill = path(f"M{x0 - 2},70 Q{x0 + 6},42 {x0 + 18},36 Q{x0 + 36},20 {x0 + 54},36 Q{x0 + 68},44 {x0 + 74},70 Z")
        b.append(f'<g reserve="sh{x0}">{shell}</g>')
        b.append(wash("#5faa3c", [frill], d=0.85, wob=0.2, extra=f'keepout="sh{x0}"'))
        b.append(wash("#d8402e", [circle(x0 + 16, 32, 5), circle(x0 + 40, 24, 5), circle(x0 + 60, 36, 4.5)], d=0.9, wob=0.08, extra=f'keepout="sh{x0}"'))
        b.append(wash("#f2ead2", [path(f"M{x0 + 26},30 l4,-6 l4,6 Z"), path(f"M{x0 + 48},28 l4,-6 l3,7 Z")], d=0.7, wob=0.05, extra=f'keepout="sh{x0}"'))
        b.append(wash("#f0b94e", [shell], d=0.85, edge=1.3, wob=0.1, gran=0.3))
        b.append(ink("#b07a2a", [shell], d=0.55, w=1.4, wob=0.08))
    b.append(wash("#8cc43a", [path("M176,74 L200,58 Q206,72 192,84 Z")], d=0.9, wob=0.08))
    b.append(wash("#d8ef9a", [path("M180,74 L198,62 Q200,72 192,80 Z")], d=0.6, wob=0.05))
    return svg(220, 110, "".join(b))


PIECES = {"ma_map": (march_map, int(os.environ.get("WIDTH", 3840))), "ma_cali": (ma_cali, 500), "ma_plane": (ma_plane, 600),
          "ma_ghent": (ma_ghent, 1100), "ma_sushi": (ma_sushi, 900), "ma_market": (ma_market, 520), "ma_needle": (ma_needle, 300),
          "ma_tacos": (ma_tacos, 400)}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
