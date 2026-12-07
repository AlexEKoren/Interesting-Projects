"""February: one big moment. The northern lights fill the top of the left page; small spots elsewhere.

Run from niki-book/:  python3 art/month_february.py [key ...]
"""
import math
import os
import random
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, stroke, solid, wash, ink, path, ellipse, circle, svg, watercolor, face_kit
from storybook import INKC, SKIN, PONY, BLUSH
from fill_a import blob, note, heart, snowflake  # noqa: E402


def rect(x0, y0, x1, y1):
    return path(f"M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z")


def horse(x, y, s, facing=1, body="#4a3328", mane="#f1d79a"):
    """A small side-on horse standing at (x, y) = hooves line; returns (body shapes, mane shapes)."""
    f = facing
    X = lambda dx: x + f * dx * s
    Y = lambda dy: y + dy * s
    parts = [ellipse(X(0), Y(-46), 40 * s, 20 * s),
             path(f"M{X(26)},{Y(-58)} Q{X(40)},{Y(-84)} {X(48)},{Y(-96)} L{X(62)},{Y(-88)} Q{X(52)},{Y(-70)} {X(40)},{Y(-44)} Z"),
             ellipse(X(62), Y(-90), 15 * s, 8 * s, rot=f * 30),
             path(f"M{X(46)},{Y(-100)} L{X(48)},{Y(-110)} L{X(53)},{Y(-100)} Z")]
    for dx in (-30, -20, 18, 28):
        parts.append(stroke(f"M{X(dx)},{Y(-40)} L{X(dx + 1)},{Y(0)}", 7 * s))
    tail = path(f"M{X(-38)},{Y(-54)} Q{X(-58)},{Y(-44)} {X(-54)},{Y(-16)} Q{X(-46)},{Y(-34)} {X(-40)},{Y(-42)} Z")
    mane_p = path(f"M{X(30)},{Y(-62)} Q{X(40)},{Y(-90)} {X(52)},{Y(-102)} Q{X(44)},{Y(-84)} {X(38)},{Y(-58)} Z")
    return parts + [tail], [mane_p]


def feb_sky():
    """Northern lights over Iceland: aurora ribbons, snowy mountains, the ice-cave arch, horses, a steaming hot tub."""
    W, H = 768, 600
    rnd = random.Random(7)
    b = []
    # aurora ribbons: reserved out of the night sky, then painted in glowing greens and violets
    r1 = path("M-20,250 Q120,150 260,200 Q400,250 520,150 Q640,60 800,110 L800,170 Q650,130 540,215 Q410,310 260,262 "
              "Q120,214 -20,312 Z")
    r2 = path("M180,140 Q300,60 420,100 Q540,140 640,40 Q700,-10 800,10 L800,50 Q720,40 660,90 Q550,190 420,150 "
              "Q300,110 200,180 Z")
    r3 = path("M420,330 Q520,260 620,300 Q700,330 800,270 L800,300 Q700,370 620,338 Q520,300 430,360 Z")
    # the curtain: a soft veil hanging under the main ribbon, with darker rays brushed over it later
    veil = path("M-20,300 Q120,204 260,252 Q400,300 520,206 Q640,120 800,160 L800,250 Q650,220 540,300 Q410,380 260,330 "
                "Q120,290 -20,380 Z")
    rays = []
    rr = random.Random(11)
    x = 4
    while x < 790:
        t = (x + 20) / 820
        ytop = 226 - 70 * math.sin(t * math.pi * 1.7)
        ln = rr.uniform(30, 90)
        rays.append(f"M{x:.0f},{ytop + rr.uniform(14, 34):.0f} L{x + 6:.0f},{ytop + 34 + ln:.0f}")
        x += rr.uniform(9, 30)
    stars = [circle(round(rnd.uniform(10, 760)), round(rnd.uniform(8, 330)), round(rnd.uniform(1.4, 3.2), 1)) for _ in range(90)]
    stars = [s for s in stars]
    sparkle = []
    for sx, sy, sr in ((90, 360, 10), (700, 210, 8), (610, 30, 7), (330, 30, 6)):
        sparkle.append(path(f"M{sx},{sy - sr} L{sx + sr * 0.25},{sy - sr * 0.25} L{sx + sr},{sy} L{sx + sr * 0.25},{sy + sr * 0.25} "
                            f"L{sx},{sy + sr} L{sx - sr * 0.25},{sy + sr * 0.25} L{sx - sr},{sy} L{sx - sr * 0.25},{sy - sr * 0.25} Z"))
    # ground features that must stay out of the sky
    mtn = path("M-20,420 L60,360 L120,396 L210,300 L290,372 L360,330 L452,400 L540,318 L640,388 L700,350 L800,404 "
               "L800,480 L-20,480 Z")
    snowfield = path("M-20,430 Q200,410 400,428 Q600,446 800,420 L800,540 Q640,590 470,566 Q300,544 160,584 Q60,606 -20,570 Z")
    arch_out = path("M40,470 Q40,360 140,354 Q240,360 244,470 Z")
    arch_in = path("M92,470 Q92,404 142,400 Q192,404 194,470 Z")
    tub = ellipse(640, 478, 64, 20)
    tubside = path("M576,478 L584,520 Q640,534 696,520 L704,478 Q640,498 576,478 Z")
    b.append(f'<g reserve="aurora">{r1}{r2}{r3}{veil}</g>')
    b.append(f'<g reserve="stars">{"".join(stars)}{"".join(sparkle)}</g>')
    b.append(f'<g reserve="ground">{mtn}{arch_out}{tub}{tubside}</g>')
    b.append(f'<g reserve="cave">{arch_in}</g>')
    b.append(f'<g reserve="heads">{circle(620, 462, 13)}{circle(660, 462, 13)}</g>')
    b.append(f'<g reserve="snow">{snowfield}</g>')
    # night sky: deep at the top, a little lighter toward the horizon; the edge drifts away at the bottom
    sky = path("M-20,-20 L800,-20 L800,440 L-20,440 Z")
    b.append(wash("#34457a", [sky], d=0.8, edge=0.6, wob=0.4, gran=0.15, extra='keepout="aurora,stars,ground" dry="0"'))
    b.append(wash("#1d2650", [path("M-20,-20 L800,-20 L800,160 Q400,230 -20,160 Z")], d=0.5, soft=0.6,
                  extra='keepout="aurora,stars,ground" dry="0"'))
    # aurora: soft green glow first, then bright ribbons, violet edges
    b.append(wash("#8ff0c0", [r1, r2, r3], d=0.6, soft=0.3, wob=0.6, extra='dry="0"'))
    b.append(wash("#5fd39c", [path("M-20,262 Q120,166 260,214 Q400,262 520,166 Q640,80 800,128 L800,150 Q650,120 540,200 "
                                   "Q410,290 260,246 Q120,200 -20,290 Z")], d=0.45, soft=0.5, wob=0.5))
    b.append(wash("#c79bf0", [path("M190,152 Q300,78 420,114 Q540,152 640,56 Q700,10 800,24 L800,40 Q720,34 660,82 "
                                   "Q550,176 420,140 Q300,104 200,170 Z")], d=0.5, soft=0.45, wob=0.5))
    b.append(wash("#7fe8b4", [veil], d=0.45, soft=0.7, wob=0.6, extra='dry="0"'))
    b.append(wash("#3fae8a", [stroke(" ".join(rays), 9)], d=0.24, soft=0.7, wob=0.5, extra='dry="0"'))
    # glowing seams so the ribbons melt into the sky instead of sitting in white cut-outs
    b.append(ink("#4fb8a0", [r1, veil], d=0.22, w=22, wob=0.6))
    b.append(ink("#8a6fc8", [r2], d=0.25, w=18, wob=0.6))
    b.append(ink("#b878a8", [r3], d=0.4, w=12, wob=0.6))
    b.append(wash("#f19ac0", [r3], d=0.35, soft=0.4, wob=0.5))
    b.append(wash("#fff1a8", stars[:30] + sparkle, d=0.5, wob=0.05))
    # mountains with snowy caps, the snowfield that fades into the paper
    b.append(wash("#6a7cab", [mtn], d=0.7, edge=1.1, wob=0.3, gran=0.2,
                  extra='keepout="cave,snow" dry="0"'))
    caps = [path("M210,300 L186,330 L202,326 L214,338 L230,324 Z"), path("M540,318 L516,346 L532,342 L544,354 L560,340 Z"),
            path("M60,360 L44,374 L58,372 L66,380 Z"), path("M360,330 L344,346 L356,344 L366,352 L374,344 Z")]
    b.append(wash("#eef3fa", caps, d=0.5, wob=0.2))
    b.append(wash("#e4ecf6", [snowfield], d=0.6, edge=0.4, soft=0.5, wob=0.5, extra='keepout="cave" dry="0"'))
    b.append(wash("#c7d4ea", [path("M-20,430 Q200,410 400,428 Q600,446 800,420 L800,460 Q400,480 -20,462 Z")], d=0.35, soft=0.6))
    # the ice cave: a glassy blue arch with a dark mouth, two tiny figures and a heart
    b.append(wash("#8ec4ea", [arch_out], d=0.7, edge=1.3, wob=0.3, gran=0.2, extra='keepout="cave"'))
    b.append(wash("#4f86c6", [path("M40,470 Q40,360 140,354 Q150,356 150,362 Q60,372 60,470 Z"),
                              path("M244,470 Q240,380 168,360 Q232,372 226,470 Z")], d=0.45, soft=0.3))
    b.append(ink("#ffffff", [path("M70,440 Q76,400 104,384 M210,430 Q206,396 186,380")], d=0.6, w=3, wob=0.2))
    b.append(wash("#2b3d6a", [arch_in], d=0.75, wob=0.2, edge=1.2))
    for px, c in ((128, "#d9534f"), (152, "#e8a33c")):
        b.append(wash(SKIN, [circle(px, 444, 6)], d=0.75, wob=0.05))
        b.append(wash(c, [path(f"M{px - 7},{470} L{px - 6},{452} Q{px},{448} {px + 6},{452} L{px + 7},{470} Z")], d=0.85, wob=0.05))
    b.append(wash("#e05a6a", [heart(140, 420, 0.5)], d=0.8, wob=0.1))
    # horses on the snowfield
    for hx, hy, s, f, col, mn in ((412, 512, 0.62, 1, "#5a3a28", "#f1d79a"), (488, 518, 0.7, -1, "#8a5a3a", "#3a2618")):
        bd, mane = horse(hx, hy, s, f, col, mn)
        b.append(wash(col, bd, d=0.8, wob=0.15))
        b.append(wash(mn, mane, d=0.8, wob=0.1))
        b.append(wash("#9aa3b8", [ellipse(hx, hy + 3, 34 * s, 5)], d=0.35, soft=0.4))
    # the hot tub: wooden tub, steam, two heads together
    b.append(wash("#a5714c", [tubside], d=0.75, wob=0.15, gran=0.25))
    b.append(ink("#7a4f32", [path("M600,486 L604,522 M624,490 L626,528 M656,490 L656,528 M680,486 L678,524")], d=0.45, w=2, wob=0.2))
    b.append(wash("#7fc8d8", [tub], d=0.7, wob=0.15, extra='keepout="heads"'))
    b.append(wash("#5a3a2a", [ellipse(640, 478, 64, 20, extra='fill="none" stroke="#000" stroke-width="5"')], d=0.7, wob=0.1, extra='keepout="heads"'))
    for hx, hair in ((620, PONY), (660, "#6b4630")):
        b.append(wash(SKIN, [circle(hx, 462, 12)], d=0.8, wob=0.05))
        b.append(wash(hair, [path(f"M{hx - 13},{464} Q{hx - 14},{446} {hx},{445} Q{hx + 14},{446} {hx + 13},{464} Q{hx + 4},{452} {hx - 13},{464} Z")],
                      d=0.9, wob=0.05))
        b.append(wash("#2a1f1c", [circle(hx - 4, 465, 1.8), circle(hx + 4, 465, 1.8)], d=1.0, wob=0, extra='dry="0"'))
        b.append(wash(BLUSH, [circle(hx - 7, 469, 2.6), circle(hx + 7, 469, 2.6)], d=0.5, wob=0, extra='dry="0"'))
    b.append(wash("#e05a6a", [heart(640, 436, 0.42)], d=0.8, wob=0.1))
    steam = " ".join(f"M{x},{430} q-10,-14 0,-28 q10,-14 0,-28" for x in (600, 676, 700))
    b.append(ink("#eef3fa", [path(steam)], d=0.7, w=3.2, wob=0.4))
    # the orange camper van, parked by the ice cave
    b.append(wash("#9aa3b8", [ellipse(298, 492, 56, 6)], d=0.35, soft=0.4))
    b.append(wash("#cdd8ea", [path("M236,500 Q300,488 380,496 Q470,506 560,540 Q470,520 380,508 Q300,500 236,500 Z")], d=0.3, soft=0.7))
    b.append(f'<g reserve="vanglass">{rect(262, 449, 282, 462)}{rect(288, 449, 308, 462)}'
             f'{path("M316,448 L326,448 L334,464 L316,464 Z")}{rect(252, 472, 344, 476)}</g>')
    b.append(wash("#e07a3a", [path("M252,488 L252,452 Q252,442 262,442 L318,442 Q330,442 336,456 L344,470 L344,488 Z")],
                  d=0.85, wob=0.1, edge=1.2, extra='keepout="vanglass"'))
    b.append(wash("#cfe4f2", [rect(262, 449, 282, 462), rect(288, 449, 308, 462), path("M316,448 L326,448 L334,464 L316,464 Z")],
                  d=0.6, wob=0.05))
    b.append(wash("#2b2b33", [circle(270, 488, 7), circle(326, 488, 7)], d=0.9, wob=0.05))
    b.append(wash("#c9ccd4", [circle(270, 488, 2.6), circle(326, 488, 2.6)], d=0.8, wob=0.02, extra='dry="0"'))
    b.append(wash("#fbe7a8", [circle(342, 474, 3)], d=0.8, wob=0.02))
    # falling snow in front
    flakes = [snowflake(x, y, r) for x, y, r in ((300, 380, 6), (720, 470, 7), (40, 520, 6), (560, 420, 5), (250, 500, 4))]
    b.append(ink("#eef3fa", [path(" ".join(flakes))], d=0.6, w=1.8, wob=0.1))
    return svg(W, H, "".join(b))


def feb_jeans():
    """Her lost jeans, flying off the page with motion lines."""
    legs = path("M60,40 L190,40 L196,70 L230,250 L180,262 L128,110 L110,268 L56,264 L54,70 Z")
    b = [wash("#5b82b8", [legs], d=0.78, edge=1.2, wob=0.25, gran=0.25),
         wash("#3f669c", [path("M60,40 L190,40 L192,58 L58,58 Z")], d=0.6, wob=0.1),
         ink("#e8c46a", [path("M70,72 Q90,86 112,72 M140,72 Q160,86 182,72 M124,58 L124,104")], d=0.6, w=2.4, wob=0.2),
         ink("#9aa8c6", [path("M232,120 L284,108 M240,160 L300,154 M236,200 L276,200")], d=0.55, w=3, wob=0.3),
         wash("#e05a6a", [heart(250, 40, 0.6)], d=0.0, wob=0.1)]
    return svg(320, 300, "".join(b[:4]))


def feb_notes():
    b = [wash("#7a63b8", note(40, 120, 1.2) + note(120, 70, 0.9) + note(190, 130, 1.0), d=0.8, wob=0.15)]
    return svg(260, 200, "".join(b))


def feb_slide():
    """A dotted slide line with little ice streaks for the curling stone."""
    dots = [circle(x, 30 + 3 * math.sin(x / 40), 3.2) for x in range(10, 300, 16)]
    b = [wash("#9cb6d8", dots, d=0.7, wob=0.1), ink("#c7d6ea", [path("M20,44 L120,44 M150,46 L240,46")], d=0.5, w=2.4, wob=0.3)]
    return svg(320, 60, "".join(b))


def feb_snowcloud():
    """A grumpy little snowstorm cloud (the storm that cut the trip short)."""
    c = [ellipse(150, 90, 110, 40), ellipse(100, 70, 56, 40), ellipse(180, 56, 66, 48)]
    b = [wash("#9aa6bf", c, d=0.6, edge=1.2, wob=0.4),
         ink("#4a4f60", [path("M120,94 q8,-6 16,0 M164,94 q8,-6 16,0 M138,112 q10,-8 20,0")], d=0.7, w=2.6, wob=0.1),
         ink("#9cb2cc", [path(" ".join(snowflake(x, y, r) for x, y, r in ((80, 160, 9), (150, 180, 11), (220, 156, 8), (190, 210, 7))))],
             d=0.7, w=2, wob=0.1)]
    return svg(300, 240, "".join(b))


PIECES = {"feb_sky": (feb_sky, int(os.environ.get("WIDTH", 2200))), "feb_jeans": (feb_jeans, 500),
          "feb_notes": (feb_notes, 400), "feb_slide": (feb_slide, 600), "feb_snowcloud": (feb_snowcloud, 500)}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "svg"), exist_ok=True)
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name, flush=True)
