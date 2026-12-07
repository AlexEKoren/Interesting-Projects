"""September spread (the birthday month): bunting across both pages, balloons up the margin, confetti,
a big cake, a tall clocktower, a little beach corner, and hi-res loose versions of the month's pieces.
Run from niki-book/:  python3 art/month_september.py [key ...]
"""
import math
import os
import random
import sys
import zlib

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, watercolor, svg, wash, ink, path, ellipse, circle, stroke, text, solid, INKC
from storybook import PEACH, MINT, SKY, BUTTER, ROSE
from fill_b import sag, rot, poly, blob, rrect, sparkle, bird  # noqa: E402
from concept_b import trail  # noqa: E402

PARTY = ["#e8708a", "#f2c14a", "#6cc0b0", "#8a8ad8", "#f09a5a", "#7ab4e8"]


def _balloon(x, y, r, col, tilt=0):
    a = math.radians(tilt)
    pts = []
    for i in range(48):
        t = 2 * math.pi * i / 48
        px, py = math.sin(t) * r, -math.cos(t) * r * 1.18
        if py > 0:
            px *= 1 - 0.28 * (py / (r * 1.18)) ** 1.6   # a little narrower toward the knot
        pts.append((x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a)))
    kx, ky = x - math.sin(a) * r * 1.2, y + math.cos(a) * r * 1.2
    knot = path(f"M{kx - 7},{ky + 9} L{kx + 7},{ky + 9} L{kx},{ky - 2} Z")
    return poly(pts), knot, (kx, ky + 9)


def balloons_l():
    """A bunch of balloons of very different sizes, strings gathered into a bow."""
    W, H = 300, 620
    b = []
    spec = [(120, 120, 74, PARTY[0], -8), (215, 92, 52, PARTY[1], 14), (70, 250, 50, PARTY[3], -16),
            (205, 225, 62, PARTY[2], 10), (150, 330, 34, PARTY[4], 4), (250, 330, 26, PARTY[5], 20)]
    hl = []
    shapes = []
    for x, y, r, c, t in spec:
        body, knot, end = _balloon(x, y, r, c, t)
        shapes.append((c, body, knot, end))
        hl.append(ellipse(x - r * 0.36, y - r * 0.5, r * 0.15, r * 0.3, rot=25 + t))
    b.append(f'<g reserve="hl">{"".join(hl)}</g>')
    bow = (150, 520)
    strings = [path(f"M{e[0]:.1f},{e[1]:.1f} Q{(e[0] + bow[0]) / 2 + 18},{(e[1] + bow[1]) / 2 + 10} {bow[0]},{bow[1]}")
               for _, _, _, e in shapes]
    b.append(ink("#9a8a80", strings + [path(f"M{bow[0]},{bow[1]} q-14,40 6,90")], d=0.55, w=2.2, wob=0.35))
    for c, body, knot, _ in shapes:
        b.append(wash(c, [body, knot], d=0.68, edge=1.25, wob=0.3, gran=0.12, extra='keepout="hl"'))
    bx, by = bow
    b.append(wash("#e8708a", [path(f"M{bx},{by} q-28,-22 -30,-2 q2,18 30,2 Z"), path(f"M{bx},{by} q28,-22 30,-2 q-2,18 -30,2 Z"),
                              path(f"M{bx - 3},{by} l-14,34 l8,-2 l9,-30 Z"), path(f"M{bx + 3},{by} l14,34 l-8,-2 l-9,-30 Z")],
                  d=0.75, wob=0.2))
    return svg(W, H, "".join(b))


def balloon_one():
    """One balloon on a long, loopy string (to tie to a line of text)."""
    W, H = 160, 520
    body, knot, end = _balloon(80, 90, 56, PARTY[2], 8)
    b = [f'<g reserve="hl">{ellipse(60, 60, 9, 18, rot=30)}</g>']
    b.append(ink("#9a8a80", [path(f"M{end[0]:.1f},{end[1]:.1f} C120,260 20,300 80,380 S60,470 72,512")], d=0.55, w=2.2, wob=0.3))
    b.append(wash(PARTY[2], [body, knot], d=0.7, edge=1.25, wob=0.3, gran=0.12, extra='keepout="hl"'))
    return svg(W, H, "".join(b))


def bunting():
    """Two swags of flags across the top of the spread: HAPPY on the left page, BIRTHDAY on the right."""
    W, H = 1536, 200
    b = []
    swags = [((18, 10), (742, 14), 26, "  HAPPY  "), ((794, 14), (1520, 8), 30, "BIRTHDAY")]
    letters, flags, cords, ties = [], [], [], []
    for (x0, y0), (x1, y1), dip, word in swags:
        cords.append(path(f"M{x0},{y0} Q{(x0 + x1) / 2},{(y0 + y1) / 2 + dip * 2} {x1},{y1}"))
        n = len(word) + (3 if word.strip() == "HAPPY" else 1)
        word = word.center(n)
        for i, ch in enumerate(word):
            x, y, a = sag(x0, y0, x1, y1, dip, (i + 0.5) / n)
            c = PARTY[(i + len(word)) % len(PARTY)]
            flags.append((c, poly(rot([(-30, -2), (30, -2), (0, 72)], x, y, a))))
            ties.append(path(" ".join(f"M{px - 3:.1f},{py - 1:.1f} q3,5 6,0" for px, py in rot([(-24, 0), (24, 0)], x, y, a))))
            if ch.strip():
                cx, cy = rot([(0, 26)], x, y, a)[0]
                letters.append(f'<g transform="rotate({a:.1f} {cx:.1f} {cy:.1f})">'
                               f'{text(cx, cy + 12, ch, 40, family="Caveat", weight="bold")}</g>')
    b.insert(0, f'<g reserve="letters">{"".join(letters)}</g>')
    for c, f in flags:
        b.append(wash(c, [f], d=0.62, edge=0.7, wob=0.18, gran=0.08, extra='keepout="letters" dry="0"'))
    b.append(ink("#7a5a44", cords, d=0.75, w=2.4, wob=0.15))
    b.append(ink("#7a5a44", ties, d=0.6, w=1.6, wob=0.1))
    return svg(W, H, "".join(b))


def confetti(boxes, seed, n=70):
    """Page-size confetti (768x960), kept out of the given text boxes [(x0,y0,x1,y1)]."""
    rng = random.Random(seed)
    b = []
    placed = 0
    while placed < n:
        x, y = rng.uniform(10, 758), rng.uniform(150, 950)
        if any(x0 - 6 < x < x1 + 6 and y0 - 6 < y < y1 + 6 for x0, y0, x1, y1 in boxes):
            continue
        c = rng.choice(PARTY)
        a = rng.uniform(0, 180)
        k = rng.random()
        if k < 0.45:
            s = rrect(x - 6, y - 2.4, x + 6, y + 2.4, 1.5).replace("/>", f' transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>')
        elif k < 0.8:
            s = circle(x, y, rng.uniform(2.4, 4.2))
        else:   # a little curly streamer
            s = stroke(f"M{x - 10},{y} q5,-7 10,0 t10,0", 2.4).replace("/>", f' transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>')
        b.append(wash(c, [s], d=0.7, wob=0.1, gran=0.0, extra='dry="0"'))
        placed += 1
    return svg(768, 960, "".join(b))


def beach_corner():
    """Fire Island in the bottom-left corner: sea, dunes and beach grass, the boardwalk, the striped lighthouse."""
    W, H = 320, 340
    b = []
    b.append(wash(SKY, [path("M0,90 Q80,40 200,70 Q290,90 312,150 Q318,190 300,200 L0,200 Z")], d=0.3, soft=0.8))
    b.append(wash("#7fb3cf", [path("M0,178 Q160,168 300,182 Q322,200 300,230 L0,236 Z")], d=0.55, wob=0.5, gran=0.15))
    b.append(wash("#ecd29e", [path("M0,222 Q80,206 170,214 Q260,220 305,240 Q322,290 290,340 L0,340 Z")], d=0.6, wob=0.4, gran=0.25))
    b.append(wash("#d9b97c", [path("M0,262 Q70,224 150,250 Q200,264 230,300 L230,340 L0,340 Z")], d=0.45, soft=0.3, wob=0.4))
    # the striped lighthouse on the dune
    lx = 250
    tower = path(f"M{lx - 14},100 L{lx + 14},100 L{lx + 20},226 L{lx - 20},226 Z")
    b.append(wash("#f4efe6", [tower], d=0.3, edge=1.5, wob=0.15))
    b.append(wash("#3d3a40", [path(f"M{lx - 15.5},128 L{lx + 15.5},128 L{lx + 17},160 L{lx - 17},160 Z"),
                              path(f"M{lx - 18},190 L{lx + 18},190 L{lx + 19.5},222 L{lx - 19.5},222 Z")], d=0.75, wob=0.1))
    b.append(wash("#3d3a40", [path(f"M{lx - 10},84 L{lx + 10},84 L{lx + 12},100 L{lx - 12},100 Z"),
                              path(f"M{lx - 8},84 Q{lx},70 {lx + 8},84 Z")], d=0.8, wob=0.1))
    b.append(wash("#f6e08a", [ellipse(lx, 92, 26, 12)], d=0.4, soft=0.6))
    # boardwalk winding up the dune
    planks = []
    for i in range(14):
        t = i / 13
        x = 40 + 120 * t + 30 * math.sin(t * 3)
        y = 336 - 110 * t
        w = 34 - 20 * t
        planks.append(path(f"M{x - w},{y} L{x + w},{y - 2} L{x + w},{y + 5 - 3 * t} L{x - w},{y + 7 - 3 * t} Z"))
    b.append(wash("#b98a5a", planks, d=0.65, wob=0.15))
    grass = []
    rng = random.Random(3)
    for _ in range(34):
        x = rng.uniform(0, 230)
        y = 250 + rng.uniform(-14, 60)
        h = rng.uniform(22, 50)
        lean = rng.uniform(-14, 14)
        grass.append(f"M{x:.0f},{y:.0f} q{lean / 2:.0f},{-h / 2:.0f} {lean:.0f},{-h:.0f}")
    b.append(ink("#7f9a52", [path(" ".join(grass))], d=0.6, w=2.4, wob=0.3))
    b.append(ink("#6a7a86", [bird(110, 70, 9), bird(140, 56, 6)], d=0.5, w=2, wob=0.2))
    b.append(ink("#f4f8fa", [path("M30,196 q14,-6 28,0 M140,200 q14,-6 28,0")], d=0.5, w=2.4, wob=0.2))
    return svg(W, H, "".join(b))


def tuna():
    """A happy little fish."""
    b = [wash("#7a9cc0", [path("M40,100 Q90,40 170,70 Q200,82 214,100 Q200,118 170,130 Q90,160 40,100 Z"),
                          path("M214,100 L260,66 Q248,100 260,134 Z")], d=0.7, edge=1.2, wob=0.25),
         wash("#d9e3ec", [path("M60,108 Q110,140 180,118 Q140,130 60,108 Z")], d=0.5, wob=0.2),
         wash("#1c1a20", [circle(76, 92, 6)], d=1.0, wob=0.02, extra='dry="0"'),
         ink("#4a6a90", [path("M120,74 q14,26 0,52 M150,76 q12,24 0,48")], d=0.4, w=2.4, wob=0.2)]
    return svg(300, 200, "".join(b))


def honey():
    """An apple and a little honey pot (for the new year lunch)."""
    b = [wash("#f2b84a", [path("M150,60 L230,60 L238,80 Q262,110 246,150 Q236,176 190,176 Q144,176 134,150 Q118,110 142,80 Z")],
              d=0.65, edge=1.2, wob=0.2),
         wash("#c98a3a", [path("M144,60 L236,60 L236,74 L144,74 Z")], d=0.7, wob=0.1),
         wash("#b07a38", [path("M236,30 L244,30 L238,100 L232,100 Z"), ellipse(234, 106, 12, 6)], d=0.7, wob=0.1),
         wash("#d9433f", [path("M70,90 Q40,90 36,124 Q36,170 72,176 Q84,170 90,176 Q126,170 126,124 Q122,90 92,90 Q82,96 70,90 Z")],
              d=0.72, edge=1.1, wob=0.2),
         wash("#6cb04a", [path("M84,88 Q96,60 120,62 Q108,84 84,88 Z")], d=0.75, wob=0.15),
         ink("#7a4a2a", [path("M81,92 L79,72")], d=0.7, w=3, wob=0.05)]
    return svg(300, 200, "".join(b))


def run_trail():
    """The running thread: a dotted loop along the bottom of the right page."""
    return trail([(70, 905), (150, 880), (240, 900), (300, 930), (360, 900), (330, 870), (300, 895), (380, 915),
                  (470, 890), (520, 870)])


def hires(key, width, mod="months_c"):
    """Render an existing piece without its backdrop at print resolution, cropped tight -> bare/sb_<key>_hi.png."""
    import importlib
    os.environ["BARE"] = "1"
    m = importlib.import_module(mod)
    p = os.path.join(HERE, "svg", f"sb_{key}_hi.svg")
    with open(p, "w") as f:
        f.write(m.PIECES[key]() if not isinstance(m.PIECES[key], tuple) else m.PIECES[key][0]())
    del os.environ["BARE"]
    out = os.path.join(HERE, "png", "bare", f"sb_{key}_hi.png")
    watercolor.render(p, out, width, seed=zlib.crc32(key.encode()) % 1000)
    crop(out)
    return out


def crop(path_, pad=14):
    from scipy.ndimage import binary_opening
    im = Image.open(path_).convert("RGB")
    a = np.asarray(im).astype(int)
    ink_ = binary_opening((255 * 3 - a.sum(2)) > 40, iterations=2)
    ys, xs = np.nonzero(ink_)
    if len(xs):
        im = im.crop((max(0, xs.min() - pad), max(0, ys.min() - pad), min(im.width, xs.max() + pad), min(im.height, ys.max() + pad)))
    im.save(path_)


# text boxes on the spread (page coords) kept clear of confetti
BOX_L = [(300, 120, 704, 880)]
BOX_R = [(84, 120, 520, 820), (530, 120, 768, 760)]

PIECES = {
    "sepm_bunting": (bunting, 3840, False),
    "sepm_balloons": (balloons_l, 800, True),
    "sepm_balloon": (balloon_one, 420, True),
    "sepm_confetti_l": (lambda: confetti(BOX_L + [(0, 140, 290, 960)], 11, 46), 1920, False),
    "sepm_confetti_r": (lambda: confetti(BOX_R, 23, 40), 1920, False),
    "sepm_beach": (beach_corner, 900, True),
    "sepm_tuna": (tuna, 400, True),
    "sepm_honey": (honey, 400, True),
    "sepm_trail": (run_trail, 1920, False),
}
HIRES = {"sep_cake": 1500, "sep_clocktower": 1500, "sep_umbrella": 900, "sep_ring": 600}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "png", "bare"), exist_ok=True)
    want = sys.argv[1:] or list(PIECES) + list(HIRES)
    for name in want:
        if name in HIRES:
            hires(name, HIRES[name])
            print("ok", name, flush=True)
            continue
        fn, w, bare = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        out = os.path.join(HERE, "png", f"sb_{name}.png")
        watercolor.render(p, out, w, seed=zlib.crc32(name.encode()) % 1000)
        if bare:
            import shutil
            shutil.copy(out, os.path.join(HERE, "png", "bare", f"sb_{name}.png"))
            crop(os.path.join(HERE, "png", "bare", f"sb_{name}.png"))
        print("ok", name, flush=True)
