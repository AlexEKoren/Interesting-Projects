"""Backdrops that hold a whole spread together, one layout idea per month (spread coordinates, 1536 x 960):
April's chessboard, July's strip of 70mm film, October's one long noodle and the food it winds past.
Run from niki-book/:  [WIDTH=1536] python3 art/layouts.py [key ...]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import month_october as mo  # noqa: E402
from month_october import ribbon  # noqa: E402
from storybook import HERE, circle, ellipse, ink, path, svg, wash, watercolor  # noqa: E402

W, H = 1536, 960
D = 'dry="0"'


def rrect(x0, y0, x1, y1, r):
    return path(f"M{x0 + r},{y0} L{x1 - r},{y0} Q{x1},{y0} {x1},{y0 + r} L{x1},{y1 - r} Q{x1},{y1} {x1 - r},{y1} "
                f"L{x0 + r},{y1} Q{x0},{y1} {x0},{y1 - r} L{x0},{y0 + r} Q{x0},{y0} {x0 + r},{y0} Z")


def board():
    """April: a chessboard, three rows by two columns a page; the words sit on the tinted squares."""
    cols = ("#f3c6cf", "#cfe3c4", "#c9dfee", "#f3c6cf", "#cfe3c4", "#c9dfee")
    cells = [(0, 1), (1, 0), (2, 1), (0, 3), (1, 2), (2, 3)]
    b = []
    for (r, c), col in zip(cells, cols):
        x = (c % 2) * 364 + 22 + 768 * (c // 2)
        y = 22 + r * 306
        b.append(wash(col, [rrect(x, y, x + 360, y + 302, 10)], d=0.42, edge=1.1, wob=0.3, gran=0.12, extra=D))
    return svg(W, H, "".join(b))


FILM_Y, FILM_H, FRAME_W, FRAME_H, PITCH = 350, 262, 236, 186, 256


def film():
    """July: a strip of 70mm film right across the spread, three empty frames a page."""
    y0, y1 = FILM_Y, FILM_Y + FILM_H
    fy = y0 + (FILM_H - FRAME_H) / 2
    frames = [rrect(10 + k * PITCH, fy, 10 + k * PITCH + FRAME_W, fy + FRAME_H, 8) for k in range(6)]
    holes = [rrect(x, y, x + 15, y + 19, 4) for x in range(6, 1540, 32) for y in (y0 + 9, y1 - 28)]
    b = [f'<g reserve="open">{"".join(frames + holes)}</g>']
    b.append(wash("#4a4652", [path(f"M-10,{y0} L{W + 10},{y0} L{W + 10},{y1} L-10,{y1} Z")], d=0.85, edge=0.8, wob=0.15, gran=0.2,
                  extra='keepout="open" dry="0"'))
    b.append(wash("#2f2b38", [path(f"M-10,{y0} L{W + 10},{y0} L{W + 10},{y0 + 5} L-10,{y0 + 5} Z"),
                              path(f"M-10,{y1 - 5} L{W + 10},{y1 - 5} L{W + 10},{y1} L-10,{y1} Z")], d=0.4, wob=0.2, extra=D))
    return svg(W, H, "".join(b))


NOODLES = [
    [(612, 128), (672, 150), (728, 210), (722, 310), (620, 372), (400, 380), (180, 372), (76, 440), (66, 560), (170, 632), (400, 640), (610, 632),
     (722, 700), (716, 820), (590, 890), (460, 900), (420, 990)],
    [(1420, -30), (1482, 110), (1474, 260), (1380, 350), (1150, 362), (930, 352), (836, 430), (832, 550), (930, 628), (1150, 634), (1380, 628),
     (1484, 700), (1470, 820), (1440, 886), (1570, 906)]]


def noodle():
    """October: one long noodle winding down between the entries, from a twirl by the title to the marathon."""
    b = []
    for pts in NOODLES:
        body, edge, tw = ribbon(pts, w0=9.5, amp=3)
        b.append(wash(mo.NOODLE, [body], d=0.78, edge=0.9, wob=0.25, gran=0.15, extra=D))
        b.append(ink(mo.NOODLE_D, [edge], d=0.45, w=1.8, wob=0.3))
        b.append(ink(mo.NOODLE_D, [tw], d=0.4, w=1.6, wob=0.2))
    nx, ny = 590, 122
    b.append(wash("#ebb44e", [ellipse(nx, ny, 54, 33)], d=0.85, edge=0.9, wob=0.25, gran=0.15, extra=D))
    sp = []
    for k in range(260):
        t = k / 259
        a = t * 4.4 * math.pi
        sp.append(f"{nx + 49 * (1 - 0.82 * t) * math.cos(a):.1f},{ny + 29 * (1 - 0.82 * t) * math.sin(a):.1f}")
    b.append(ink("#b07a22", [path("M" + " L".join(sp))], d=0.8, w=2.6, wob=0.15).replace("<g ink=", '<g solid="1" ink=', 1))
    return svg(W, H, "".join(b))


def october_food(name):
    """One thing to eat from the old October map (no trail, no noodle), framed on its own."""
    off = [(-900, -900), (-880, -900), (-860, -890), (-840, -900)]
    mo.NOODLE_PATH, mo.TRAIL, mo.FLAGS, mo._maple_leaves = off, off, [], lambda *a: []
    x0, y0, x1, y1 = CROPS[name]
    return mo.oct_map().replace(f'viewBox="0 0 {W} {H}"', f'viewBox="{x0} {y0} {x1 - x0} {y1 - y0}"', 1)


CROPS = {"tortilla": (40, 190, 216, 276), "pot": (84, 562, 218, 700), "buffet": (1288, 118, 1416, 228), "tissue": (1382, 314, 1442, 380),
         "well": (894, 786, 1164, 884), "pin": (1156, 646, 1342, 722)}
PIECES = {"ly_board": board, "ly_film": film, "ly_noodle": noodle}
PIECES.update({f"ly_{n}": (lambda n=n: october_food(n)) for n in CROPS})

def big_cali():
    """June's portrait at full-page size. Painted afresh at this size she changes colour, so enlarge the good one and crisp it up."""
    import cv2
    im = cv2.imread(os.path.join(HERE, "png", "sb_cali_kiss.png")).astype("float32")
    im = cv2.resize(im, None, fx=2.4, fy=2.4, interpolation=cv2.INTER_CUBIC)
    for s, a in ((2.2, 0.7), (6, 0.2)):
        im += a * (im - cv2.GaussianBlur(im, (0, 0), s))
    cv2.imwrite(os.path.join(HERE, "png", "sb_ly_cali.png"), im.clip(0, 255).astype("uint8"))


if __name__ == "__main__":
    for name in sys.argv[1:] or ["ly_cali", *PIECES]:
        if name == "ly_cali":
            big_cali()
            continue
        p = os.path.join(HERE, "svg", f"sb_{name}.svg")
        with open(p, "w") as f:
            f.write(PIECES[name]())
        out = os.path.join(HERE, "png", f"sb_{name}.png")
        watercolor.render(p, out, (800 if name[3:] in CROPS else int(os.environ.get("WIDTH", 3840))), seed=len(name) * 7)
        print("ok", name, flush=True)
