"""March: Cali out for her walk, looking up with her tongue out. Painted with the same recipe as June and August
(cali_paddle.portrait), but from her other side, chin up, on a small shaggy trotting body.

Run from niki-book/:  [WIDTH=700] python3 art/cali_walk.py PHOTO [out.png]
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import traced_dogs as td  # noqa: E402
from cali_paddle import CALM, portrait  # noqa: E402
from fill_a import blob  # noqa: E402
from storybook import HERE, circle, ellipse, ink, path, solid, stroke, svg, wash, watercolor  # noqa: E402

W, H, GY = 600, 490, 462
PLACE = (196, 186, 0.41, np.radians(7))
HEAD = [(167, 383), (187, 283), (225, 208), (300, 150), (392, 125), (500, 126), (600, 144), (667, 205), (694, 317), (702, 417), (694, 533),
        (655, 640), (567, 705), (442, 730), (300, 708), (208, 625), (172, 500)]
NEAR = [(664, 244), (716, 262), (776, 340), (826, 430), (858, 530), (862, 640), (832, 730), (770, 778), (704, 768), (668, 700), (668, 600),
        (684, 500), (680, 390), (662, 306)]
FAR = [(186, 290), (140, 370), (88, 460), (46, 570), (40, 670), (76, 740), (150, 764), (216, 730), (220, 600), (196, 450)]
VIEW = dict(yaw=-18, pitch=-8, head=HEAD, near=NEAR, far=FAR, crown=HEAD[:10], near_rim=NEAR[1:7], far_rim=FAR[:7], near_fold=NEAR[8:14],
            far_eye=0, glint=(-4, -5.5), blush=(806, 330), smile=True,
            ear_lines=([(716, 300), (776, 420), (806, 540), (806, 690)], [(694, 340), (738, 470), (754, 590), (748, 720)],
                       [(150, 420), (106, 540), (96, 680)]))
LEASH = "#3f9aa6"


def leg(x, top, lean=0, w=25):
    """a short shaggy leg with a round paw, standing on the ground line"""
    f = x + lean
    return path(f"M{x - w},{top} Q{x - w + 3},{(top + GY) / 2} {f - w + 5},{GY - 22} Q{f - w - 2},{GY - 2} {f - w + 12},{GY} L{f + w},{GY} "
                f"Q{f + w + 10},{GY - 4} {f + w + 2},{GY - 20} Q{f + w - 6},{(top + GY) / 2} {x + w},{top} Z")


def cali_walk(photo):
    eyes, shape, hairs, rng, washes = portrait(photo, PLACE, v=VIEW)
    flip = lambda s: f'<g transform="translate({W} 0) scale(-1 1)">{s}</g>'      # her body is drawn facing right, then turned round
    coat = ""
    trunk = path("M452,250 Q470,330 440,372 Q420,396 372,388 Q350,400 326,388 Q300,402 274,388 Q248,402 222,386 Q196,398 170,384 "
                 "Q112,384 96,330 Q84,262 140,238 Q220,222 330,236 Z")
    plume = [(x - 22, y - 30) for x, y in ((150, 344), (112, 322), (74, 306), (48, 286), (34, 254), (38, 214), (62, 186), (94, 180), (110, 192),
                                         (102, 214), (116, 236), (120, 258), (150, 280))]
    tail = path(td.smooth(plume, lambda x, y: (x, y)))
    paw = path("M348,338 Q352,388 380,406 L374,430 Q372,448 390,450 L414,446 Q430,440 428,404 Q426,368 404,336 Z")      # lifted, mid-trot
    near, far = leg(138, 330, -16, 27) + paw, leg(214, 350, 12, 22) + leg(432, 340, -8, 21)
    body = trunk + tail + near
    near_lines = path(f"M112,372 Q108,400 106,440 M354,372 Q360,396 380,406 L375,430 Q373,448 390,450 L414,446 Q430,440 428,404 Q427,388 420,366")

    for x0, x1, y0, y1, dx, dy in ((130, 250, 246, 290, -16, 10), (110, 240, 300, 360, -8, 22), (250, 400, 320, 372, -6, 22)):
        for _ in range(11):
            x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
            coat += stroke(f"M{x:.0f},{y:.0f} q{dx * 0.7:.0f},{dy * 0.3:.0f} {dx},{dy}", 2.7)
    for x, y in ((34, 196), (50, 210), (38, 232), (62, 232), (58, 256), (52, 176)):
        coat += stroke(f"M{x},{y} q-4,14 4,26", 2.5)
    for x in (112, 126, 142):
        coat += stroke(f"M{x},{rng.uniform(388, 404):.0f} q-3,14 -1,28", 2.5)

    hairs += flip(coat)
    body, far, near_lines = flip(body), flip(far), flip(near_lines)
    b = [f'<g reserve="eyes">{eyes}</g><g reserve="dog">{shape}</g><g reserve="body">{body}</g><g reserve="grizzle">{hairs}</g>']
    b.append(wash("#9aa3b8", [ellipse(W - 282, GY + 4, 220, 11)], d=0.35, soft=0.4, extra='keepout="body"'))
    # the leash: from behind her ear, up and away to a hand loop
    b.append(solid(ink(LEASH, [flip(path("M262,240 Q196,196 176,120 Q166,76 190,48 Q214,22 226,42 Q232,66 186,72"))], d=0.85, w=5, wob=0.1))
             .replace("<g ", '<g keepout="dog,body" ', 1))
    # body in the same caramel glazes as her coat
    k = f'keepout="dog,grizzle" {CALM}'
    b.append(wash("#dfbb84", [far], d=0.7, edge=0.6, wob=0.3, gran=0.1, extra=f'keepout="dog,body" {CALM}'))
    b.append(wash("#8a5530", [far], d=0.55, edge=0.4, wob=0.3, gran=0.1, extra=f'keepout="dog,body" {CALM}'))
    b.append(wash("#dfbb84", [body], d=0.7, edge=0.6, wob=0.3, gran=0.1, extra=f'keepout="dog" {CALM}'))
    b.append(wash("#b07d49", [body], d=0.4, edge=0.4, wob=0.3, gran=0.1, extra=k))
    b.append(wash("#a2683a", [flip(blob(230, 262, 110, 24, seed=3, amp=0.12) + blob(300, 300, 70, 34, seed=5, amp=0.15))], d=0.3, soft=0.9, extra=k))
    b.append(wash("#8a5530", [ellipse(W - 270, 384, 130, 12)], d=0.22, soft=0.9, extra=k))
    b.append(ink("#a7694a", [flip(path(td.smooth_open(plume[1:], lambda x, y: (x, y)))), near_lines,
                             flip(path("M140,238 Q220,222 300,232 M168,384 Q196,398 222,386 Q248,402 274,388 Q300,402 326,388 Q340,396 354,392"))],
                 d=0.45, w=2, wob=0.35).replace("<g ", '<g keepout="dog" ', 1))
    for x in (W - 120, W - 132):                                 # toes
        b.append(solid(ink("#6a321c", [path(f"M{x},{GY - 3} q-1,-6 1,-11")], d=0.5, w=2, wob=0.05)))
    return svg(W, H, "".join(b + washes))


if __name__ == "__main__":
    p = os.path.join(HERE, "svg", "sb_ma_cali.svg")
    with open(p, "w") as f:
        f.write(cali_walk(sys.argv[1]))
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "png", "sb_ma_cali.png")
    watercolor.render(p, out, int(os.environ.get("WIDTH", 1000)), seed=5)
    print("ok", out)
