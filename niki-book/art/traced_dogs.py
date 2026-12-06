"""Sundae and Cali, hand-traced from a photo of the two of them, painted in the storybook watercolor style.

Every shape below is a rough trace in the coordinates of a 1000px-wide grid laid over the photo,
so proportions and markings follow the real dogs; colour and finish follow the rest of the book.
Run from niki-book/:  python3 art/traced_dogs.py
"""
import os
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403

HERE = os.path.dirname(os.path.abspath(__file__))


def smooth(pts, T):
    """Closed curve through the midpoints of a traced polygon (corners become soft)."""
    p = [T(x, y) for x, y in pts]
    n = len(p)
    mids = [((p[i][0] + p[(i + 1) % n][0]) / 2, (p[i][1] + p[(i + 1) % n][1]) / 2) for i in range(n)]
    d = f"M{mids[-1][0]:.1f},{mids[-1][1]:.1f}"
    for v, m in zip(p, mids):
        d += f" Q{v[0]:.1f},{v[1]:.1f} {m[0]:.1f},{m[1]:.1f}"
    return d + " Z"


def smooth_open(pts, T):
    p = [T(x, y) for x, y in pts]
    d = f"M{p[0][0]:.1f},{p[0][1]:.1f}"
    for i in range(1, len(p) - 1):
        m = ((p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2)
        d += f" Q{p[i][0]:.1f},{p[i][1]:.1f} {m[0]:.1f},{m[1]:.1f}"
    return d + f" L{p[-1][0]:.1f},{p[-1][1]:.1f}"


def mapper(gx0, gy0, gx1, gy1, W=600, margin=60, top=50):
    s = (W - 2 * margin) / (gx1 - gx0)
    H = int(top * 2 + (gy1 - gy0) * s)
    return (lambda x, y: (margin + (x - gx0) * s, top + (y - gy0) * s)), s, H


def eye(T, s, x, y, r):
    cx, cy = T(x, y)
    r = r * s
    return path(f"M{cx - r},{cy} a{r},{r * 1.08} 0 1,0 {2 * r},0 a{r},{r * 1.08} 0 1,0 {-2 * r},0 Z "
                f"M{cx + r * 0.05},{cy - r * 0.45} a{r * 0.36},{r * 0.36} 0 1,1 {r * 0.72},0 "
                f"a{r * 0.36},{r * 0.36} 0 1,1 {-r * 0.72},0 Z", 'fill-rule="evenodd"')


# ------------------------------------------------------------------ Sundae (puppy)
SUN_HEAD = [(200, 236), (240, 236), (268, 244), (296, 256), (322, 272), (340, 296), (346, 330), (346, 380),
            (338, 410), (320, 425), (300, 440), (270, 455), (240, 470), (205, 472), (175, 460), (150, 440),
            (130, 410), (115, 385), (108, 350), (106, 310), (112, 280), (130, 262), (160, 248)]
SUN_BODY = [(150, 440), (160, 480), (182, 520), (210, 560), (220, 600), (222, 640), (240, 662), (268, 668),
            (292, 655), (300, 660), (322, 680), (352, 684), (375, 668), (390, 660), (410, 668), (440, 668),
            (462, 655), (468, 625), (455, 595), (430, 560), (420, 520), (408, 470), (410, 420), (402, 380),
            (385, 345), (360, 320), (340, 300)]
SUN_LEFT_DARK = [(118, 270), (150, 262), (178, 272), (196, 290), (198, 320), (186, 345), (160, 352), (138, 362),
                 (128, 394), (115, 390), (108, 350), (108, 310)]
SUN_RIGHT_PATCH = [(238, 300), (262, 292), (285, 300), (295, 330), (290, 360), (268, 368), (248, 355), (238, 330)]
SUN_RIGHT_EAR = [(262, 246), (290, 252), (315, 270), (335, 300), (345, 335), (345, 380), (338, 405), (325, 420),
                 (312, 412), (305, 385), (300, 345), (292, 322), (282, 296), (270, 272)]
SUN_BACK = [(348, 300), (372, 318), (396, 345), (408, 380), (410, 430), (405, 480), (392, 495), (380, 470),
            (372, 430), (360, 390), (352, 350)]


def sundae_traced():
    T, s, H = mapper(95, 226, 480, 692)
    head, body = path(smooth(SUN_HEAD, T)), path(smooth(SUN_BODY, T))
    b = [f'<g reserve="dog">{head}{body}</g>']
    cx, cy = T(290, 450)
    b.append(wash(MINT, [ellipse(cx, cy, 250, 280)], d=0.36, soft=0.55, extra='keepout="dog"'))
    b.append(wash(PEACH, [ellipse(*T(450, 290), 46, 40)], d=0.25, soft=0.6, extra='keepout="dog"'))
    b.append(wash("#9aa3b8", [ellipse(*T(345, 688), 170, 13)], d=0.4, soft=0.4))
    # white curly coat with cool grey shading
    b.append(wash("#f3f0ec", [head, body], d=0.35, edge=1.4, wob=0.35, gran=0.05))
    b.append(wash("#c3c8d4", [ellipse(*T(240, 480), 70, 14), ellipse(*T(300, 640), 10, 34), ellipse(*T(410, 610), 22, 40),
                              ellipse(*T(205, 530), 16, 40)], d=0.3, soft=0.55))
    # chocolate: left eye patch running into the ear, right eye patch, right ear, patch on the back
    b.append(wash("#5e3628", [path(smooth(SUN_RIGHT_PATCH, T))], d=0.8, wob=0.25))
    b.append(wash("#3f2219", [path(smooth(SUN_LEFT_DARK, T)), path(smooth(SUN_RIGHT_EAR, T)), path(smooth(SUN_BACK, T))],
                  d=0.88, edge=1.1, wob=0.3))
    b.append(wash("#7a5a4c", [ellipse(*T(450, 640), 14, 10), ellipse(*T(440, 615), 8, 6)], d=0.4, wob=0.3))
    b.append(ink("#c9bfb8", [head, path(smooth_open(SUN_BODY, T))], d=0.5, w=2.4, wob=0.3))
    b.append(wash("#c3c8d4", [ellipse(*T(205, 452), 40, 16), ellipse(*T(300, 615), 6, 48), ellipse(*T(392, 600), 6, 44)], d=0.3, soft=0.4))
    b.append(ink("#c9bfb8", [path(smooth_open([(300, 560), (302, 610), (300, 660)], T)),
                             path(smooth_open([(388, 540), (392, 600), (390, 660)], T))], d=0.45, w=2.2, wob=0.3))
    b.append(ink("#6b4232", [path("M" + " L".join(f"{T(x, y)[0]:.0f},{T(x, y)[1]:.0f}" for x, y in seg))
                             for seg in ([(318, 300), (326, 340), (322, 380)], [(122, 300), (118, 340)])],
                 d=0.4, w=2.4, wob=0.4))
    b.append(wash("#101016", [eye(T, s, 176, 330, 9), eye(T, s, 266, 336, 9)], d=1.0, wob=0.05, edge=0.3, extra='dry="0"'))
    nx, ny = T(208, 420)
    b.append(wash("#4a2724", [path(f"M{nx - 26},{ny - 10} Q{nx},{ny - 24} {nx + 26},{ny - 10} Q{nx + 26},{ny + 10} {nx},{ny + 18} "
                                   f"Q{nx - 26},{ny + 10} {nx - 26},{ny - 10} Z")], d=0.95, wob=0.06, extra='dry="0"'))
    b.append(wash("#ef8f9a", [ellipse(*T(210, 458), 10, 5)], d=0.55, soft=0.15))
    b.append(wash(BLUSH, [ellipse(*T(160, 390), 13, 8), ellipse(*T(262, 392), 13, 8)], d=0.4, soft=0.5))
    b.append(solid(ink(INKC, [path(f"M{nx},{ny + 18} L{nx},{ny + 26} M{nx - 13},{ny + 30} Q{nx - 6},{ny + 38} {nx},{ny + 26} "
                                   f"Q{nx + 6},{ny + 38} {nx + 13},{ny + 30}")], d=0.7, w=2.6, wob=0.05)))
    curls = []
    for x, y in ((215, 250), (240, 252), (228, 268), (200, 500), (250, 520), (290, 500), (330, 520), (270, 560),
                 (320, 580), (250, 640), (270, 650), (330, 660), (350, 665), (380, 560), (360, 470)):
        X, Y = T(x, y)
        curls.append(f"M{X - 6:.0f},{Y:.0f} q6,-9 12,0")
    b.append(ink("#b0a69f", [path(" ".join(curls))], d=0.5, w=2.4, wob=0.35))
    return svg(600, H, "".join(b))


# ------------------------------------------------------------------ Cali (grown-up)
CALI_HEAD = [(540, 180), (580, 150), (630, 138), (690, 136), (740, 145), (785, 170), (815, 205), (830, 240),
             (835, 300), (830, 360), (820, 410), (800, 445), (770, 470), (720, 490), (660, 492), (600, 480),
             (560, 460), (535, 430), (525, 380), (520, 320), (515, 260), (520, 215)]
CALI_FACE = [(585, 215), (620, 200), (660, 205), (700, 200), (740, 210), (770, 240), (780, 290), (775, 350),
             (755, 410), (720, 450), (670, 465), (620, 450), (585, 410), (565, 350), (560, 290), (570, 245)]
CALI_LEAR = [(520, 190), (500, 215), (470, 250), (440, 290), (420, 340), (418, 390), (430, 430), (450, 460),
             (478, 480), (510, 478), (535, 460), (545, 430), (538, 380), (528, 330), (528, 280)]
CALI_REAR = [(800, 200), (830, 225), (855, 265), (875, 310), (885, 360), (882, 410), (870, 445), (850, 455),
             (830, 440), (820, 400), (815, 350), (812, 300), (805, 250)]
CALI_BODY = [(470, 470), (450, 540), (455, 610), (480, 670), (530, 712), (600, 736), (660, 745), (720, 732),
             (770, 694), (820, 704), (852, 684), (870, 620), (880, 560), (870, 500), (850, 470)]
CALI_LEGS = [[(632, 700), (630, 780)], [(700, 700), (704, 780)]]
CALI_TAIL = [(870, 390), (900, 372), (930, 385), (942, 420), (928, 458), (895, 474), (872, 462)]
CALI_NOSE = [(690, 312), (712, 300), (740, 298), (768, 306), (782, 328), (776, 356), (754, 376), (730, 380),
             (706, 372), (690, 352), (684, 332)]


def cali_traced(scene="kiss"):
    T, s, H = mapper(405, 128, 950, 806)
    head, face = smooth(CALI_HEAD, T), smooth(CALI_FACE, T)
    ears = [path(smooth(CALI_LEAR, T)), path(smooth(CALI_REAR, T))]
    body, tail = path(smooth(CALI_BODY, T)), path(smooth(CALI_TAIL, T))
    legs = [stroke(smooth_open(l, T), 40 * s) for l in CALI_LEGS]
    sil = [path(head), body, tail] + ears + legs
    b = [f'<g reserve="dog">{"".join(sil)}</g>']
    cx, cy = T(670, 470)
    if scene == "beach":
        b.append(wash(SKY, [ellipse(cx, cy, 270, 290)], d=0.4, soft=0.5, extra='keepout="dog"'))
        b.append(wash("#7fb3cf", [path(f"M40,{cy - 40} Q300,{cy - 70} 560,{cy - 40} L570,{cy + 70} Q300,{cy + 50} 30,{cy + 70} Z")],
                      d=0.5, soft=0.15, extra='keepout="dog"'))
        b.append(wash("#ecd29e", [path(f"M26,{cy + 70} Q300,{cy + 44} 574,{cy + 70} Q550,{H - 30} 300,{H - 20} Q50,{H - 30} 26,{cy + 70} Z")],
                      d=0.5, soft=0.15, extra='keepout="dog"'))
    else:
        b.append(wash(ROSE, [ellipse(cx, cy, 270, 290)], d=0.4, soft=0.5, extra='keepout="dog"'))
        b.append(wash(BUTTER, [ellipse(*T(440, 180), 50, 44)], d=0.3, soft=0.6, extra='keepout="dog"'))
    b.append(wash("#9aa3b8", [ellipse(*T(680, 800), 180, 13)], d=0.4, soft=0.4))
    # one warm coat; deeper everywhere but the grizzled face; ears a shade darker, melting into the head
    b.append(wash("#cf9b70", sil, d=0.62, edge=1.2, wob=0.35, gran=0.08))
    b.append(wash("#a8613a", sil, d=0.3, soft=0.05, wob=0.35, gran=0.1))
    b.append(wash("#a8613a", [path(head + " " + face, 'fill-rule="evenodd"'), body, tail] + ears + legs,
                  d=0.3, soft=0.35, wob=0.35, gran=0.1))
    b.append(wash("#7a4126", ears, d=0.4, soft=0.35, wob=0.3))
    b.append(wash("#8a4a2c", [ellipse(*T(820, 670), 26, 24), ellipse(*T(660, 600), 60, 30)], d=0.3, soft=0.5))
    # shaggy hair: strands falling down the ears, brows and beard
    strands = [[(512, 220), (470, 300), (452, 400), (470, 460)], [(530, 260), (500, 340), (492, 430)],
               [(812, 230), (850, 300), (866, 400), (850, 440)], [(806, 280), (836, 360), (842, 420)],
               [(585, 222), (605, 212), (630, 222)], [(755, 218), (775, 214), (792, 228)],
               [(650, 390), (640, 430), (648, 460)], [(690, 400), (686, 440), (694, 470)], [(760, 390), (770, 430), (762, 455)],
               [(620, 250), (600, 300), (596, 360)], [(780, 260), (800, 320), (796, 380)]]
    b.append(ink("#8f4e2a", [path(" ".join("M" + " L".join(f"{T(x, y)[0]:.0f},{T(x, y)[1]:.0f}" for x, y in st) for st in strands))],
                 d=0.3, w=2.2, wob=0.5))
    b.append(wash("#6e3a22", [ellipse(*T(668, 785), 70, 12)], d=0.35, soft=0.4))
    # collar and tag
    b.append(wash("#4a3550", [path(smooth([(555, 500), (600, 512), (650, 520), (700, 518), (702, 536), (650, 542),
                                           (600, 536), (556, 520)], T))], d=0.85, wob=0.2, extra='dry="0"'))
    b.append(wash("#d8a640", [circle(*T(625, 566), 9)], d=0.75, wob=0.1))
    b.append(wash("#2a160e", [eye(T, s, 608, 246, 18), eye(T, s, 781, 241, 18)], d=1.0, wob=0.05, edge=0.3, extra='dry="0"'))
    b.append(wash("#2b1d1c", [path(smooth(CALI_NOSE, T))], d=0.95, wob=0.06, extra='dry="0"'))
    b.append(wash(BLUSH, [ellipse(*T(610, 340), 14, 8), ellipse(*T(800, 330), 14, 8)], d=0.35, soft=0.5))
    mx, my = T(730, 380)
    b.append(solid(ink(INKC, [path(f"M{mx},{my} L{mx},{my + 12} M{mx - 14},{my + 16} Q{mx - 7},{my + 24} {mx},{my + 12} "
                                   f"Q{mx + 7},{my + 24} {mx + 14},{my + 16}")], d=0.7, w=2.6, wob=0.05)))
    if scene == "beach":
        b.append(wash("#d8e04a", [circle(*T(520, 760), 34)], d=0.8, wob=0.2))
    else:
        heart = lambda x, y, k: path(f"M{x},{y} c{-8*k},{-14*k} {-28*k},{-6*k} {-20*k},{10*k} l{20*k},{18*k} "
                                     f"l{20*k},{-18*k} c{8*k},{-16*k} {-12*k},{-24*k} {-20*k},{-10*k} Z")
        hx, hy = T(900, 220)
        b.append(wash("#e05a6a", [heart(hx, hy, 1.4), heart(hx + 40, hy - 46, 0.9)], d=0.7, wob=0.25))
    return svg(600, H, "".join(b))


PIECES = {"sundae": (sundae_traced, 900), "cali_kiss": (lambda: cali_traced("kiss"), 900),
          "cali_beach": (lambda: cali_traced("beach"), 900)}

if __name__ == "__main__":
    for name in sys.argv[1:] or list(PIECES):
        fn, w = PIECES[name]
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(fn())
        watercolor.render(p, os.path.join(HERE, "png", f"sb_{name}.png"), w, seed=zlib.crc32(name.encode()) % 1000)
        print("ok", name)
