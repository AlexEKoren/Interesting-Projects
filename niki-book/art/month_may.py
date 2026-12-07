"""Art for the May spread ("playing with the page"): a big guitar with notes floating up, a tipped-over
compliment jar spilling paper hearts, a theatre curtain hung over the right page, a ladybug's footprints,
a rain cloud and the running trail.
Run from niki-book/:  python3 art/month_may.py [key ...]   (bare pieces are cropped into art/png/bare/)
"""
import math
import os
import random
import subprocess
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, stroke, wash, ink, path, ellipse, circle, svg, watercolor, text
from months_c import heart, sparkle  # noqa: E402
from concept_b import trail  # noqa: E402
from months_b import G, rrect, reserve, shadow  # noqa: E402

PAPER = ["#f2a7c3", "#f2d06b", "#c3a6e0", "#9fd9c0", "#f08a7a", "#9cc3e8"]


def _bare(fn):
    """Call a storybook piece with its round backdrop switched off."""
    def run():
        os.environ["BARE"] = "1"
        try:
            return fn()
        finally:
            os.environ.pop("BARE", None)
    return run


def mm_guitar():
    import months_b
    return _bare(months_b.may_guitar)()


def mm_jar():
    import months_b
    return _bare(months_b.may_jar)()


def mm_spill():
    """Paper hearts and folded compliment slips tumbling out of a jar mouth at the top-left."""
    rng = random.Random(8)
    W, H = 340, 520
    b = []
    for i in range(30):
        t = i / 29
        # a lazy S-shaped cascade, spreading as it falls
        x = 30 + 230 * t + 40 * math.sin(t * 5.5) + rng.uniform(-30, 30) * t
        y = 26 + 470 * t ** 0.9 + rng.uniform(-14, 14)
        c = PAPER[i % len(PAPER)]
        rot = rng.uniform(-50, 50)
        if i % 3 == 0:
            s = rng.uniform(13, 22)
            shape = f'<g transform="rotate({rot:.0f} {x:.0f} {y:.0f})">{heart(x, y - s * 0.3, s)}</g>'
            b.append(wash(c, [shape], d=0.7, edge=1.2, wob=0.15))
        else:
            w, h = rng.uniform(20, 30), rng.uniform(10, 14)
            shape = (f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" '
                     f'transform="rotate({rot:.0f} {x:.0f} {y:.0f})"/>')
            b.append(wash(c, [shape], d=0.6, edge=1.3, wob=0.15))
    # two unfolded notes with tiny scribbled lines
    for x, y, rot in ((120, 210, -14), (230, 400, 12)):
        b.append(wash("#fbf3e2", [f'<rect x="{x - 34}" y="{y - 22}" width="68" height="44" rx="3" transform="rotate({rot} {x} {y})"/>'],
                      d=0.5, edge=1.6, wob=0.15))
        b.append(ink("#c98a8a", [f'<path transform="rotate({rot} {x} {y})" d="M{x - 24},{y - 8} q8,-5 16,0 t16,0 t14,0 '
                                 f'M{x - 24},{y + 4} q8,-5 16,0 t16,0 M{x - 24},{y + 14} q6,-4 12,0"/>'], d=0.6, w=1.8, wob=0.2))
        b.append(wash("#e05a6a", [heart(x + 20, y + 8, 5)], d=0.8, wob=0.05))
    return svg(W, H, "".join(b))


def note(x, y, c, s=1.0, kind=0):
    """An eighth note (kind 0), a pair of beamed notes (1), or a quarter note (2)."""
    out = []
    if kind == 1:
        out.append(wash(c, [ellipse(x, y, 12 * s, 9 * s, rot=-20), ellipse(x + 40 * s, y - 8 * s, 12 * s, 9 * s, rot=-20)],
                        d=0.85, wob=0.1, extra='dry="0"'))
        out.append(ink(c, [path(f"M{x + 10 * s},{y - 3 * s} L{x + 10 * s},{y - 52 * s} L{x + 50 * s},{y - 60 * s} "
                                f"L{x + 50 * s},{y - 11 * s}")], d=0.85, w=4.2 * s, wob=0.08))
        out.append(ink(c, [path(f"M{x + 10 * s},{y - 44 * s} L{x + 50 * s},{y - 52 * s}")], d=0.85, w=4.2 * s, wob=0.08))
    else:
        out.append(wash(c, [ellipse(x, y, 12 * s, 9 * s, rot=-20)], d=0.85, wob=0.1, extra='dry="0"'))
        tail = f" Q{x + 26 * s},{y - 40 * s} {x + 30 * s},{y - 26 * s}" if kind == 0 else ""
        out.append(ink(c, [path(f"M{x + 10 * s},{y - 3 * s} L{x + 10 * s},{y - 52 * s}{tail}")], d=0.85, w=4.2 * s, wob=0.08))
    return "".join(out)


def mm_notes():
    """Notes drifting up out of the guitar in a loose curl, getting smaller as they rise."""
    W, H = 300, 640
    cols = ["#d0453a", "#4a77a8", "#8e5c9a", "#e09a3a"]
    pts = [(70, 600, 1.4, 1), (170, 540, 1.2, 0), (110, 470, 1.15, 2), (200, 400, 1.0, 0), (130, 330, 0.95, 1),
           (220, 270, 0.85, 0), (150, 205, 0.75, 2), (230, 150, 0.7, 0), (180, 95, 0.6, 0), (250, 50, 0.5, 2)]
    b = [note(x, y, cols[i % 4], s, k) for i, (x, y, s, k) in enumerate(pts)]
    b.append(wash("#f2c14e", [sparkle(60, 420, 12), sparkle(260, 330, 9), sparkle(90, 160, 8)], d=0.75, wob=0.1))
    return svg(W, H, "".join(b))


def mm_curtain():
    """A red velvet theatre valance across the top of the right page, and a curtain panel tied back down
    the right edge. viewBox = the page (768 wide)."""
    W, H = 768, 960
    red, deep, gold = "#b8323c", "#7e1f2a", "#d8a640"
    b = []
    # side panel: full at the top, gathered at the tieback, then falling to the floor with a little flare
    panel = ("M640,0 L768,0 L768,960 L690,960 Q694,940 700,900 Q712,640 716,360 Q700,330 680,320 Q650,180 640,0 Z")
    b.append(wash(red, [path(panel)], d=0.82, edge=1.1, wob=0.3, gran=0.2, extra='dry="0"'))
    b.append(wash(deep, [path("M660,0 Q676,180 700,330 L716,360 Q714,640 704,958 L716,958 Q726,640 726,360 L716,330 "
                              "Q690,180 676,0 Z"),
                         path("M712,0 Q718,180 728,330 L738,360 Q744,640 740,958 L752,958 Q756,640 748,360 L742,330 "
                              "Q736,180 728,0 Z")], d=0.45, soft=0.35, wob=0.2, extra='dry="0"'))
    # gold tieback rope and tassel
    b.append(ink(gold, [path("M762,330 Q716,324 690,340 Q700,356 726,352")], d=0.9, w=7, wob=0.15))
    b.append(wash(gold, [path("M690,346 L680,402 Q690,410 700,402 Z"), circle(690, 346, 8)], d=0.8, wob=0.1))
    # valance: a band and a row of swags, each with gold fringe
    band = "M0,0 L768,0 L768,22 L0,22 Z"
    swags = "".join(f"M{x},18 Q{x + 48},66 {x + 96},18 Z " for x in range(0, 768, 96))
    b.append(wash(red, [path(band), path(swags)], d=0.84, edge=1.1, wob=0.25, gran=0.2, extra='dry="0"'))
    b.append(wash(deep, [path("".join(f"M{x + 10},24 Q{x + 48},56 {x + 86},24 Q{x + 48},44 {x + 10},24 Z " for x in range(0, 768, 96)))],
                  d=0.35, soft=0.4, wob=0.2))
    fringe = " ".join(f"M{x + 96 * t:.1f},{18 + 96 * t * (1 - t) - 2:.1f} l0,9"
                      for x in range(0, 768, 96) for t in [k / 10 for k in range(1, 10)])
    b.append(ink(gold, [path(fringe)], d=0.85, w=2.6, wob=0.15))
    b.append(wash(gold, [circle(x, 22, 7) for x in range(96, 768, 96)], d=0.85, wob=0.08))
    b.append(ink(gold, [path("M0,22 L768,22")], d=0.8, w=4, wob=0.1))
    return svg(W, H, "".join(b))


def mm_ticket():
    """A little 'admit one' ticket stub, fluttering."""
    b = [wash("#f6d58a", [path("M20,20 L200,20 L200,46 A12,12 0 0,0 200,70 L200,96 L20,96 L20,70 A12,12 0 0,0 20,46 Z")],
              d=0.7, edge=1.3, wob=0.2),
         ink("#c58c3a", [path("M52,24 L52,92")], d=0.6, w=2, wob=0.1),
         f'<g ink="#9a3a3a" d="0.9" wob="0.05" solid="1">{text(126, 66, "ADMIT ONE", 22)}</g>',
         wash("#e05a6a", [sparkle(36, 58, 9)], d=0.8, wob=0.05)]
    return svg(220, 116, "".join(b))


def mm_cloud():
    """A small rain cloud with a few drops."""
    b = [wash("#a9b6c8", [path("M40,92 Q14,92 16,70 Q18,50 42,52 Q48,22 80,26 Q104,10 128,30 Q156,24 162,52 Q186,56 184,76 "
                                "Q182,94 160,94 Z")], d=0.6, edge=1.2, wob=0.3, gran=0.2),
         wash("#7fa6cc", [path(f"M{x},{y} q-6,10 0,14 q6,-4 0,-14 Z") for x, y in ((60, 110), (96, 124), (132, 108), (80, 146),
                                                                                    (120, 150))], d=0.8, wob=0.05)]
    return svg(200, 170, "".join(b))


# the ladybug's footprints: up the left margin and across to the roof-in-the-sunshine entry
LADY = [(330, 930), (400, 918), (470, 936), (540, 920), (600, 900), (650, 920), (690, 900), (680, 868), (650, 860),
        (660, 830), (700, 806), (706, 780)]


def mm_ladytrail():
    return trail(LADY, color="#c9686a").replace('stroke-width="4.5"', 'stroke-width="3"').replace("0.1 13", "0.1 9")


# the run along the bottom of the right page
RUN = [(96, 934), (150, 910), (210, 924), (250, 948), (300, 930), (330, 900), (300, 884), (276, 906), (320, 930),
       (380, 926), (430, 908)]


def mm_run():
    return trail(RUN, color="#9a7864").replace('stroke-width="4.5"', 'stroke-width="5.5"')


CARD, CARD_D, TAPE = "#d7a46a", "#b98450", "#efe0b8"


def _box_shapes(x0, y0, x1, y1, flaps):
    sh = [rrect(x0, y0, x1, y1, 4), path(f"M{x0},{y0} L{x0 + 22},{y0 - 20} L{x1 + 22},{y0 - 20} L{x1},{y0} Z"),
          path(f"M{x1},{y0} L{x1 + 22},{y0 - 20} L{x1 + 22},{y1 - 20} L{x1},{y1} Z")]
    if flaps:
        sh += [path(f"M{x0},{y0} L{x0 - 26},{y0 - 46} L{x0 + 40},{y0 - 52} L{x0 + 22},{y0 - 20} Z"),
               path(f"M{x1 + 22},{y0 - 20} L{x1 + 50},{y0 - 64} L{x1 - 10},{y0 - 62} L{x1 - 30},{y0 - 20} Z")]
    return sh


def _box(b, x0, y0, x1, y1, label=None, rot=0, flaps=False, lsize=26, keep=""):
    """A taped cardboard box (front face + a sliver of top), optionally with open flaps and a marker label.
    keep: names of reserves (things in front) this box must not paint over."""
    tf = f"rotate({rot} {(x0 + x1) / 2} {y1})"
    ko = f'keepout="{keep}"' if keep else ""
    top = path(f"M{x0},{y0} L{x0 + 22},{y0 - 20} L{x1 + 22},{y0 - 20} L{x1},{y0} Z")
    side = path(f"M{x1},{y0} L{x1 + 22},{y0 - 20} L{x1 + 22},{y1 - 20} L{x1},{y1} Z")
    b.append(wash(CARD, [G([rrect(x0, y0, x1, y1, 4)], tf)], d=0.78, edge=1.1, wob=0.2, gran=0.25, extra=ko))
    b.append(wash(CARD_D, [G([side], tf)], d=0.8, edge=1.1, wob=0.2, extra=ko))
    b.append(wash("#e4b882", [G([top], tf)], d=0.75, edge=1.1, wob=0.2, extra=ko))
    mx = (x0 + x1) / 2
    b.append(wash(TAPE, [G([path(f"M{mx - 9},{y0} L{mx + 9},{y0} L{mx + 9},{y0 + 34} L{mx - 9},{y0 + 34} Z"),
                            path(f"M{mx + 2},{y0} L{mx + 31},{y0 - 20} L{mx + 49},{y0 - 20} L{mx + 20},{y0} Z")], tf)],
                    d=0.7, wob=0.1, extra=ko))
    if flaps:
        b.append(wash("#e4b882", [G(_box_shapes(x0, y0, x1, y1, True)[3:], tf)], d=0.75, edge=1.2, wob=0.2, extra=ko))
    if label:
        b.append(f'<g ink="#4a3a30" d="0.9" wob="0.05" solid="1" transform="{tf}">'
                 f'{text(mx, (y0 + y1) / 2 + lsize * 0.45, label, lsize)}</g>')
    b.append(ink("#9a6a3a", [G([path(f"M{x0 + 6},{y1 - 10} L{x1 - 6},{y1 - 10}")], tf)], d=0.3, w=2, wob=0.3))


def mm_boxes():
    """Moving day: a wobbly stack of taped boxes with a lamp and a plant poking out, keys on a ribbon."""
    W, H = 520, 760
    b = [shadow(250, 732, 230, 16)]
    boxes = {  # name: (x0, y0, x1, y1, label, rot, flaps, lsize)
        "bx_k": (40, 560, 420, 720, "KITCHEN", 0, False, 34),
        "bx_b": (70, 446, 360, 540, "BOOKS", -2, False, 30),
        "bx_f": (214, 336, 414, 428, "fragile!", 3, True, 28),
        "bx_s": (92, 350, 196, 428, None, -4, False, 26),
    }
    order = ["bx_s", "bx_f", "bx_b", "bx_k"]  # front-most first
    keys = [circle(140, 640, 14), path("M132,650 L124,700 L134,702 L136,690 L146,690 L146,682 L138,682 L142,652 Z"),
            path("M120,562 Q108,600 128,628 L134,624 Q118,600 128,566 Z")]
    b.append(f'<g reserve="keys">{"".join(keys)}</g>')
    pot = path("M118,300 L182,300 L174,350 L126,350 Z")
    b.append(f'<g reserve="pot">{pot}</g>')
    for name in order:
        x0, y0, x1, y1, *_r = boxes[name]
        rot, fl = _r[1], _r[2]
        b.append(f'<g reserve="{name}">{G(_box_shapes(x0, y0, x1, y1, fl), f"rotate({rot} {(x0 + x1) / 2} {y1})")}</g>')
    # floor lamp poking out of the open 'fragile' box
    b.append(wash("#5a4a42", [stroke("M312,330 L336,140", 7)], d=0.85, wob=0.1, extra='keepout="bx_f" dry="0"'))
    b.append(wash("#f6d58a", [path("M292,146 L380,146 L362,78 L310,78 Z")], d=0.8, edge=1.2, wob=0.2))
    b.append(wash("#fbeec4", [ellipse(336, 150, 46, 8)], d=0.5, soft=0.2))
    for i, name in enumerate(order):
        x0, y0, x1, y1, label, rot, fl, ls = boxes[name]
        keep = ",".join(order[:i] + (["keys"] if name == "bx_k" else []) + (["pot"] if name in ("bx_s",) else []))
        _box(b, x0, y0, x1, y1, label, rot=rot, flaps=fl, lsize=ls, keep=keep)
    # a monstera in a pot on top of the small box
    for a, l in ((-70, 70), (-30, 86), (10, 80), (50, 66), (-110, 56)):
        r = math.radians(a - 90)
        x2, y2 = 150 + l * math.cos(r), 300 + l * math.sin(r)
        b.append(wash("#5f9e5a", [path(f"M150,302 Q{(150 + x2) / 2 - 18},{(302 + y2) / 2} {x2},{y2} "
                                       f"Q{(150 + x2) / 2 + 18},{(302 + y2) / 2 + 6} 150,302 Z")], d=0.75, edge=1.1, wob=0.3,
                       extra='keepout="pot"'))
    b.append(wash("#d77a5a", [pot], d=0.8, edge=1.1, wob=0.2))
    # a rolled rug leaning on the side
    b.append(wash("#c97a8a", [path("M434,720 L484,720 L476,470 Q458,452 440,470 Z")], d=0.75, edge=1.1, wob=0.2,
                  extra='keepout="bx_k"'))
    b.append(ink("#a35a6a", [path("M440,540 L478,536 M441,620 L480,616")], d=0.5, w=2.5, wob=0.2))
    b.append(wash("#f2c4cf", [ellipse(458, 466, 18, 9)], d=0.7, wob=0.1))
    b.append(ink("#a35a6a", [path("M458,466 m-9,0 a9,4.5 0 1,0 18,0 a6,3 0 1,0 -12,0")], d=0.6, w=2, wob=0.1))
    # house keys hanging off the KITCHEN box on a pink ribbon
    b.append(wash("#e46a8a", [keys[2]], d=0.85, wob=0.1))
    b.append(ink("#8a93a0", [circle(140, 640, 12, extra='fill="none" stroke="#000" stroke-width="4"')], d=0.9, w=4, wob=0.1))
    b.append(wash("#d9b24a", [keys[1]], d=0.9, wob=0.1))
    b.append(wash("#e05a6a", [heart(100, 652, 13)], d=0.8, wob=0.1))
    return svg(W, H, "".join(b))


def mm_flipgrill():
    """A steel flip-top grill on a cart: rectangular firebox, lid hinged up and open, with chicken on the grate."""
    W, H = 520, 470
    b = [shadow(250, 448, 200, 13)]
    # cart legs, shelf and wheels
    b.append(ink("#6a6e78", [path("M110,262 L110,436 M370,262 L370,436 M110,360 L370,360")], d=0.85, w=7, wob=0.1))
    b.append(wash("#8c929c", [rrect(112, 354, 368, 368, 3)], d=0.7, wob=0.1))
    b.append(wash("#3a3a42", [circle(110, 438, 13), circle(370, 438, 13)], d=0.9, wob=0.05))
    # open lid hinged at the back, tilted up
    b.append(wash("#c7ccd4", [path("M96,170 L384,170 L360,56 L120,56 Z")], d=0.75, edge=1.3, wob=0.15, gran=0.1))
    b.append(wash("#8a909a", [path("M110,164 L370,164 L352,76 L128,76 Z")], d=0.45, soft=0.3))
    b.append(ink("#ffffff", [path("M134,72 L190,72")], d=0.7, w=4, wob=0.1))
    b.append(ink("#4a4e58", [path("M210,50 L270,50")], d=0.9, w=8, wob=0.05))
    # side shelf
    b.append(wash("#b0b6c0", [path("M384,196 L470,196 L470,210 L384,210 Z")], d=0.8, wob=0.1))
    b.append(ink("#6a6e78", [path("M466,210 L440,262")], d=0.8, w=4, wob=0.1))
    # firebox
    b.append(wash("#d9dde3", [rrect(90, 180, 390, 268, 6)], d=0.72, edge=1.3, wob=0.15, gran=0.1))
    b.append(wash("#9aa0aa", [path("M90,250 L390,250 L390,268 L90,268 Z")], d=0.6, wob=0.1))
    b.append(ink("#ffffff", [path("M104,196 L160,196")], d=0.7, w=4, wob=0.1))
    for kx in (180, 240, 300):
        b.append(wash("#3a3a42", [circle(kx, 226, 9)], d=0.9, wob=0.05))
    # grate top and pesto chicken
    b.append(ink("#3a3a42", [path("M100,176 L380,176")], d=0.9, w=5, wob=0.05))
    for x0 in (128, 206, 288):
        b.append(wash("#c98a46", [ellipse(x0 + 30, 160, 34, 13)], d=0.8, edge=1.1, wob=0.25))
        b.append(wash("#5f9e4a", [ellipse(x0 + 30, 156, 18, 6)], d=0.75, wob=0.2))
        b.append(ink("#7a4a1e", [path(f"M{x0 + 12},{164} L{x0 + 46},{150} M{x0 + 22},{168} L{x0 + 54},{156}")], d=0.6, w=2.5, wob=0.1))
    b.append(ink("#a9a3b0", [path("M180,130 Q166,106 184,88 Q200,70 186,48 M286,126 Q274,100 292,80 Q308,62 294,38")],
                 d=0.4, w=4, wob=0.5))
    # salad bowl on the side shelf
    b.append(wash("#6fae5a", [circle(412, 182, 16), circle(436, 178, 18), circle(456, 184, 14), circle(426, 170, 12)],
                  d=0.7, edge=1.1, wob=0.3))
    b.append(wash("#e04a3c", [circle(420, 180, 6), circle(448, 176, 6)], d=0.85, wob=0.1))
    b.append(wash("#b8c8d8", [path("M396,188 L474,188 Q474,226 435,226 Q396,226 396,188 Z")], d=0.65, edge=1.2, wob=0.2))
    return svg(W, H, "".join(b))


PIECES = {
    "mm_guitar": (mm_guitar, 1600, True),
    "mm_jar": (mm_jar, 1200, True),
    "mm_spill": (mm_spill, 900, True),
    "mm_notes": (mm_notes, 800, True),
    "mm_curtain": (mm_curtain, 1920, False),
    "mm_ticket": (mm_ticket, 500, True),
    "mm_cloud": (mm_cloud, 500, True),
    "mm_ladytrail": (mm_ladytrail, 1536, False),
    "mm_run": (mm_run, 1536, False),
    "mm_boxes": (mm_boxes, 1100, True),
    "mm_flipgrill": (mm_flipgrill, 1000, True),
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
