"""August spread: a big sun spilling in from the corner, a dotted Waymo route, a tennis-ball bounce trail, little
run trails with finish flags, toss arcs for the hat, plus hi-res bare re-renders of the August storybook pieces.

usage (from niki-book/): python3 art/month_august.py && python3 tools/bare.py --copy ag_waymo ag_icecream ag_boat ag_hat \
    && python3 tools/month_august.py && node tools/render.js pages/august.html out/august
"""
import math
import os
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import HERE, wash, ink, path, ellipse, circle, svg, watercolor, stroke, BLUSH  # noqa: E402
from fill_a import blob  # noqa: E402
import importlib.util  # noqa: E402
_spec = importlib.util.spec_from_file_location("art_month_july", os.path.join(os.path.dirname(os.path.abspath(__file__)), "month_july.py"))
_jy = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_jy)
dotted = _jy.dotted
import months_c  # noqa: E402

GOLD, ORANGE, TEAL, CORAL = "#f2b53c", "#f08a4b", "#2f87a8", "#d0736a"


def ag_sun():
    """A big painted sun with a sleepy smile; meant to bleed off a page corner."""
    c, R = 200, 92
    b = [wash("#f6e3a8", [circle(c, c, 150)], d=0.2, soft=0.5, extra='dry="0"')]
    rays = {GOLD: [], ORANGE: []}
    n = 16
    for i in range(n):
        a = 2 * math.pi * i / n + 0.1
        r0, r1 = R + 12, (186 if i % 2 == 0 else 150)
        hw = 0.13 if i % 2 == 0 else 0.10
        p0 = (c + r0 * math.cos(a - hw), c + r0 * math.sin(a - hw))
        p1 = (c + r0 * math.cos(a + hw), c + r0 * math.sin(a + hw))
        tip = (c + r1 * math.cos(a), c + r1 * math.sin(a))
        m = (c + (r0 + r1) / 2 * math.cos(a + 0.05), c + (r0 + r1) / 2 * math.sin(a + 0.05))
        rays[GOLD if i % 2 == 0 else ORANGE].append(
            path(f"M{p0[0]:.1f},{p0[1]:.1f} Q{m[0]:.1f},{m[1]:.1f} {tip[0]:.1f},{tip[1]:.1f} "
                 f"Q{m[0]:.1f},{m[1]:.1f} {p1[0]:.1f},{p1[1]:.1f} Z"))
    b.append(wash(GOLD, rays[GOLD], d=0.8, edge=1.1, wob=0.3, gran=0.08))
    b.append(wash(ORANGE, rays[ORANGE], d=0.7, edge=1.1, wob=0.3, gran=0.08))
    b.append(wash("#f9cf4f", [circle(c, c, R)], d=0.8, edge=1.2, wob=0.3, gran=0.1))
    b.append(wash("#f09a3e", [ellipse(c + 30, c + 34, 62, 52)], d=0.3, soft=0.5))
    # sleepy face
    b.append(wash("#f3a0a8", [ellipse(c - 46, c + 18, 16, 10), ellipse(c + 46, c + 18, 16, 10)], d=0.55, soft=0.3))
    b.append(ink("#b8642a", [path(f"M{c-44},{c-4} Q{c-31},{c-20} {c-18},{c-4} M{c+18},{c-4} Q{c+31},{c-20} {c+44},{c-4} "
                                  f"M{c-18},{c+26} Q{c},{c+44} {c+18},{c+26}")], d=0.75, w=4.5, wob=0.25))
    return svg(400, 400, "".join(b))


def ag_bounce():
    """Dotted bounce arcs ending in a tennis ball (ball at the left end)."""
    arcs = [[(330, 126), (300, 30), (232, 132)], [(232, 132), (196, 64), (156, 138)], [(156, 138), (128, 100), (98, 142)]]
    dots = []
    for a in arcs:
        dots += dotted([a[0], (a[0][0] * 0.25 + a[1][0] * 0.75, a[1][1]), a[1], (a[2][0] * 0.25 + a[1][0] * 0.75, a[1][1]), a[2]],
                       gap=11, r=2.6)
    ticks = path("M226,146 l-6,8 M238,146 l6,8 M150,150 l-5,7 M162,150 l5,7")
    b = [wash("#5b9bc8", dots, d=0.75, wob=0.1, extra='dry="0"'),
         ink("#5b9bc8", [ticks], d=0.6, w=2.6, wob=0.2),
         wash("#d6df4a", [circle(62, 128, 20)], d=0.8, edge=1.2, wob=0.25, gran=0.08),
         wash("#aab83a", [ellipse(70, 136, 12, 9)], d=0.35, soft=0.4),
         ink("#f4f6e0", [path("M46,116 Q62,128 50,144 M78,112 Q62,126 76,142")], d=0.85, w=3, wob=0.2)]
    return svg(340, 170, "".join(b))


def ag_route():
    """A dotted route from a map pin, winding down and off the page (the car rides on it)."""
    pts = [(150, 80), (160, 130), (120, 180), (90, 230), (120, 280), (150, 316), (110, 352)]
    pin = path("M150,74 Q122,40 124,24 Q126,0 150,0 Q174,0 176,24 Q178,40 150,74 Z")
    b = [wash("#7d8aa3", dotted(pts, gap=13, r=3), d=0.7, wob=0.1, extra='dry="0"'),
         f'<g reserve="hole">{circle(150, 24, 9)}</g>',
         wash("#e0504a", [pin], d=0.85, edge=1.2, wob=0.25, extra='keepout="hole"'),
         wash("#9aa3b8", [ellipse(150, 78, 16, 4)], d=0.35, soft=0.3)]
    return svg(240, 380, "".join(b))


def _flag_trail(col):
    pts = [(10, 96), (60, 80), (110, 100), (160, 84), (210, 70), (262, 84), (300, 92)]
    pole = stroke("M306,98 L306,14", 4)
    pennant = path("M308,14 Q330,20 352,26 Q330,34 308,42 Z")
    return svg(360, 110, "".join([wash(CORAL, dotted(pts, gap=10, r=2.4), d=0.75, wob=0.1, extra='dry="0"'),
                                  wash("#8a7a6e", [pole], d=0.7, wob=0.1),
                                  wash(col, [pennant], d=0.8, edge=1.1, wob=0.25)]))


def ag_trail14():
    return _flag_trail(TEAL)


def ag_trail16():
    return _flag_trail("#ef8fb0")


def ag_toss():
    """Little motion arcs for a tossed hat."""
    b = [ink("#c95a86", [path("M20,130 Q40,70 100,40 M44,146 Q70,96 120,72 M76,156 Q96,124 132,108")], d=0.55, w=4, wob=0.3)]
    return svg(160, 170, "".join(b))


# ------------------------------------------------------------------ Cali paddling after her ball (side view)
# ------------------------------------------------------------------ the Hamptons: umbrella, chair, towel (Aug 29)
def ag_hamptons():
    W, H = 300, 260
    b = []
    apex = (138, 40)
    edge = [(48, 94), (70, 96), (92, 86), (114, 92), (136, 84), (158, 88), (180, 80), (202, 82), (224, 66)]
    stripes = "".join(path(f"M{apex[0]},{apex[1]} L{edge[i][0]},{edge[i][1] + 6} L{edge[i + 1][0]},{edge[i + 1][1] + 6} Z")
                      for i in range(0, len(edge) - 1, 2))
    canopy = path(f"M{edge[0][0]},{edge[0][1]} Q90,30 {apex[0]},{apex[1] - 6} Q190,30 {edge[-1][0]},{edge[-1][1]} " +
                  " ".join(f"Q{(edge[i][0] + edge[i - 1][0]) / 2},{max(edge[i][1], edge[i - 1][1]) + 10} {edge[i - 1][0]},{edge[i - 1][1]}"
                           for i in range(len(edge) - 1, 0, -1)) + " Z")
    b.append(f'<g reserve="stripes">{stripes}</g>')
    b.append(wash("#7fb3cf", [blob(150, 150, 146, 22, seed=6, amp=0.1)], d=0.4, soft=0.5, wob=0.5))
    b.append(ink("#4f8fb4", [path("M40,148 q14,-7 28,0 M200,144 q14,-7 28,0 M100,156 q12,-6 24,0 M240,156 q10,-6 20,0")], d=0.5, w=2.2))
    b.append(wash("#ecd29e", [blob(150, 206, 156, 54, seed=7, amp=0.08)], d=0.6, soft=0.35, wob=0.5, gran=0.25))
    b.append(wash("#9aa3b8", [ellipse(140, 226, 70, 10)], d=0.25, soft=0.5))
    b.append(ink("#8a6a4a", [path("M136,48 L150,236")], d=0.85, w=3.6, wob=0.05))
    b.append(wash("#ef7fa0", [canopy], d=0.85, edge=1.2, wob=0.15, extra='keepout="stripes"'))
    b.append(wash("#fbe9ee", [canopy], d=0.25, wob=0.1))
    b.append(wash("#c95a7a", [circle(apex[0], apex[1] - 8, 4)], d=0.9, wob=0.05))
    # towel and a striped beach chair
    b.append(wash("#f2c94b", [path("M28,214 L110,206 L118,232 L34,240 Z")], d=0.8, wob=0.1))
    b.append(ink("#fbf3e6", [path("M44,212 L50,238 M96,208 L102,234")], d=0.7, w=3.4, wob=0.05))
    b.append(ink("#6a6a72", [path("M196,232 L222,160 M246,232 L262,170 M206,206 L256,204 M222,160 L262,170")], d=0.8, w=3, wob=0.05))
    b.append(wash("#5b8fd0", [path("M222,162 L262,172 L254,206 L208,206 Z")], d=0.8, wob=0.1))
    b.append(ink("#f7f2ea", [path("M218,176 L258,184 M214,190 L256,196")], d=0.75, w=4, wob=0.05))
    b.append(wash("#d9534f", [ellipse(76, 222, 8, 4), ellipse(92, 222, 8, 4)], d=0.85, wob=0.05))
    return svg(W, H, "".join(b))


def _bare(fn):
    def f():
        os.environ["BARE"] = "1"
        try:
            return fn()
        finally:
            os.environ.pop("BARE", None)
    return f


PIECES = {
    "ag_sun": (ag_sun, 1000),
    "ag_bounce": (ag_bounce, 800),
    "ag_route": (ag_route, 640),
    "ag_trail14": (ag_trail14, 760),
    "ag_trail16": (ag_trail16, 760),
    "ag_toss": (ag_toss, 400),
    # ag_cali_paddle now comes from art/cali_paddle.py, painted from her photo
    "ag_hamptons": (ag_hamptons, 760),
    # hi-res bare re-renders of the storybook August pieces (crop with tools/bare.py --copy)
    "ag_waymo": (_bare(months_c.aug_waymo), 1400),
    "ag_icecream": (_bare(months_c.aug_icecream), 1100),
    "ag_boat": (_bare(months_c.aug_boat), 1200),
    "ag_hat": (_bare(months_c.aug_cowboyhat), 1200),
}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
