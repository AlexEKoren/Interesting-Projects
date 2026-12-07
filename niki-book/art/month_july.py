"""July spread pieces: fireworks around the title, a river winding down the margin with inner tubes,
a big lavender bouquet spilling in from a corner, a 70mm film strip unspooling along the bottom, a running trail.
Run from niki-book/:  python3 art/month_july.py [key ...]
"""
import math
import os
import random
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import *  # noqa: F401,F403
from storybook import HERE, stroke, wash, ink, path, ellipse, circle, svg, watercolor, SKIN, PONY
from fill_a import blob, note

RED, BLUE, GOLD, PINK = "#e0504a", "#4a78c2", "#e8b33a", "#ef8fb0"


def smooth_path(pts, closed=False):
    """Quadratic-midpoint curve through points."""
    if closed:
        n = len(pts)
        mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
        d = f"M{mids[-1][0]:.1f},{mids[-1][1]:.1f}"
        for p, m in zip(pts, mids):
            d += f" Q{p[0]:.1f},{p[1]:.1f} {m[0]:.1f},{m[1]:.1f}"
        return d + " Z"
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(1, len(pts) - 1):
        m = ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
        d += f" Q{pts[i][0]:.1f},{pts[i][1]:.1f} {m[0]:.1f},{m[1]:.1f}"
    return d + f" L{pts[-1][0]:.1f},{pts[-1][1]:.1f}"


# ------------------------------------------------------------------ fireworks
def burst(cx, cy, r, color, n=16, seed=1, dots=True):
    rnd = random.Random(seed)
    rays, tips, inner = [], [], []
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.08, 0.08)
        r0, r1 = r * rnd.uniform(0.28, 0.38), r * rnd.uniform(0.82, 1.0)
        rays.append(f"M{cx + r0 * math.cos(a):.1f},{cy + r0 * math.sin(a):.1f} "
                    f"L{cx + r1 * math.cos(a):.1f},{cy + r1 * math.sin(a):.1f}")
        tips.append(circle(cx + (r1 + r * 0.1) * math.cos(a), cy + (r1 + r * 0.1) * math.sin(a), r * 0.045))
        if i % 2 == 0:
            inner.append(circle(cx + r * 0.6 * math.cos(a + 0.2), cy + r * 0.6 * math.sin(a + 0.2), r * 0.03))
    out = [wash(color, [circle(cx, cy, r * 1.05)], d=0.07, soft=0.8, wob=0.4),
           ink(color, [path(" ".join(rays))], d=0.85, w=max(2.4, r * 0.05), wob=0.2)]
    if dots:
        out.append(wash(color, tips + inner, d=0.85, wob=0.1, extra='dry="0"'))
    out.append(wash(GOLD, [circle(cx, cy, r * 0.09)], d=0.8, wob=0.1))
    return out


def jy_fireworks():
    """Three bursts and a rising rocket trail, to go off beside the month title."""
    b = []
    b += burst(390, 150, 118, RED, n=18, seed=3)
    b += burst(200, 96, 74, BLUE, n=14, seed=5)
    b += burst(520, 300, 64, GOLD, n=13, seed=8)
    b += burst(118, 250, 40, PINK, n=10, seed=9)
    # rocket trails rising from below
    trail = smooth_path([(250, 380), (262, 330), (290, 260), (330, 210)])
    b.append(ink("#c9a24a", [path(trail)], d=0.5, w=2.2, wob=0.3))
    sparks = []
    rnd = random.Random(2)
    for _ in range(26):
        x, y = rnd.uniform(40, 600), rnd.uniform(20, 380)
        s = rnd.uniform(3, 7)
        sparks.append(f"M{x - s:.0f},{y:.0f} L{x + s:.0f},{y:.0f} M{x:.0f},{y - s:.0f} L{x:.0f},{y + s:.0f}")
    b.append(ink(GOLD, [path(" ".join(sparks))], d=0.7, w=2, wob=0.15))
    return svg(640, 400, "".join(b))


def jy_burst_small():
    b = burst(100, 100, 80, BLUE, n=14, seed=12)
    b += burst(200, 60, 40, RED, n=10, seed=13)
    return svg(260, 200, "".join(b))


# ------------------------------------------------------------------ river with inner tubes
def jy_river():
    """A blue river winding down the left margin (page x 0..290, y 300..960) with two inner tubes."""
    W, H = 290, 660
    # centerline winds; width grows toward the bottom (closer to us)
    pts = []
    for k in range(0, 23):
        t = k / 22
        y = -20 + t * (H + 40)
        x = 150 + 78 * math.sin(t * 3.4 + 0.6) * (0.6 + 0.4 * t)
        w = 40 + 60 * t
        pts.append((x, y, w))
    left = [(x - w, y) for x, y, w in pts]
    right = [(x + w, y) for x, y, w in reversed(pts)]
    river = smooth_path(left) + " L" + smooth_path(right)[1:] + " Z"
    bank_l = [(x - w - 16, y) for x, y, w in pts]
    bank_r = [(x + w + 16, y) for x, y, w in reversed(pts)]
    banks = smooth_path(bank_l) + " L" + smooth_path(bank_r)[1:] + " Z"
    tubes = [(pts[8][0] - 4, pts[8][1], 40, PINK), (pts[16][0] + 6, pts[16][1] + 8, 52, "#f2b84b")]
    rip = []
    rnd = random.Random(4)
    for x, y, w in pts[1:-1:2]:
        for _ in range(2):
            xx = x + rnd.uniform(-w * 0.6, w * 0.4)
            ww = rnd.uniform(10, 18) + w * 0.12
            rip.append(f"M{xx:.0f},{y + rnd.uniform(-8, 8):.0f} q{ww / 2:.0f},-6 {ww:.0f},0")
    b = ['<g reserve="tubes">' + "".join(ellipse(x, y, r, r * 0.62) for x, y, r, _ in tubes) + '</g>',
         f'<g reserve="water"><path d="{river}"/></g>',
         '<g reserve="rip">' + stroke(" ".join(rip), 3.2) + '</g>']
    b.append(wash("#9cc98a", [path(banks)], d=0.45, soft=0.3, wob=0.6, gran=0.2, extra='keepout="water"'))
    b.append(wash("#8fc3df", [path(river)], d=0.62, edge=1.2, wob=0.5, gran=0.2, extra='keepout="tubes,rip"'))
    b.append(wash("#4f8fb4", [path(smooth_path([(x - w * 0.1, y) for x, y, w in pts]))],
                  d=0.0, soft=0.5))
    deep = [(x + w * 0.15, y) for x, y, w in pts[3:]]
    b.append(wash("#5b98c0", [stroke(smooth_path(deep), 26)], d=0.3, soft=0.6, wob=0.4, extra='keepout="tubes,rip"'))
    # reeds and grass tufts along the banks
    reeds = []
    for k in (2, 6, 11, 14, 19):
        x, y, w = pts[k]
        side = -1 if k % 2 else 1
        bx = x + side * (w + 10)
        for j in range(3):
            reeds.append(f"M{bx + j * 5:.0f},{y + 8:.0f} q{side * 3},-12 {side * 2 + j * 2},-{20 + j * 6}")
    b.append(ink("#5f8f4a", [path(" ".join(reeds))], d=0.7, w=2.4, wob=0.3))
    # inner tubes: rings with a little shading and a sparkle of water around
    for x, y, r, col in tubes:
        ring = path(f"M{x - r},{y} A{r},{r * 0.62} 0 1,0 {x + r},{y} A{r},{r * 0.62} 0 1,0 {x - r},{y} Z "
                    f"M{x - r * 0.45},{y} A{r * 0.45},{r * 0.28} 0 1,1 {x + r * 0.45},{y} A{r * 0.45},{r * 0.28} 0 1,1 {x - r * 0.45},{y} Z",
                    'fill-rule="evenodd"')
        b.append(wash(col, [ring], d=0.82, edge=1.2, wob=0.15))
        b.append(wash("#4f8fb4", [ellipse(x, y, r * 0.42, r * 0.25)], d=0.45, wob=0.1))
        b.append(ink("#ffffff", [path(f"M{x - r * 0.7},{y - r * 0.2} q{r * 0.3},-{r * 0.3} {r * 0.7},-{r * 0.38}")], d=0.0, w=1))
        b.append(wash("#c2d8e6", [path(f"M{x - r * 1.1},{y + r * 0.5} q{r * 0.5},{r * 0.2} {r},0 M{x + r * 0.2},{y + r * 0.62} q{r * 0.4},{r * 0.16} {r * 0.8},0")],
                      d=0.0))
    return svg(W, H, "".join(b))


# ------------------------------------------------------------------ lavender bouquet
def jy_lavender():
    """A big, generous lavender bouquet tied with a yellow ribbon (flower heads up, stems down)."""
    rnd = random.Random(7)
    W, H = 520, 760
    tie = (260, 520)
    heads = []
    for i in range(17):
        a = -math.pi / 2 + (i - 8) * 0.085 + rnd.uniform(-0.03, 0.03)
        L = rnd.uniform(330, 470)
        x, y = tie[0] + L * math.cos(a), tie[1] + L * math.sin(a)
        heads.append((x, y, a))
    stems, buds, buds2 = [], [], []
    for x, y, a in heads:
        mx, my = (x + tie[0]) / 2 + rnd.uniform(-10, 10), (y + tie[1]) / 2
        stems.append(f"M{tie[0] + (x - tie[0]) * 0.05:.0f},{tie[1]} Q{mx:.0f},{my:.0f} {x:.0f},{y + 6:.0f}")
        # a head: buds stacked along the stem's direction
        ux, uy = math.cos(a), math.sin(a)
        for k in range(10):
            t = k * 10
            bx, by = x + ux * t * 0.2 - ux * 0 + (-uy) * 0, y + k * 9.5
            off = 5.5 if k % 2 else -5.5
            sz = 6.5 - k * 0.22
            buds.append(ellipse(bx + off, by, sz, sz * 1.3, rot=(28 if k % 2 else -28)))
        buds2.append(ellipse(x, y + 44, 9, 50))
    for k in range(5):   # stems below the tie
        dx = (k - 2) * 14
        stems.append(f"M{tie[0]},{tie[1]} Q{tie[0] + dx * 0.6:.0f},{tie[1] + 90} {tie[0] + dx:.0f},{tie[1] + 200}")
    leaves = []
    for (x0, y0, s) in ((200, 420, -1), (318, 400, 1), (236, 610, -1), (290, 640, 1)):
        leaves.append(path(f"M{x0},{y0} q{s * 40},-14 {s * 66},-48 q{-s * 8},{34} {-s * 66},{48} Z"))
    b = []
    b.append(wash("#e7def3", [ellipse(260, 260, 210, 200)], d=0.3, soft=0.7, wob=0.6))
    b.append(ink("#6f9450", [path(" ".join(stems))], d=0.75, w=3.6, wob=0.3))
    b.append(wash("#86ad62", leaves, d=0.6, wob=0.3, edge=1.1))
    b.append(wash("#b6a0de", buds2, d=0.25, soft=0.4))
    b.append(wash("#8466c0", buds, d=0.78, edge=1.1, wob=0.2, gran=0.15))
    # ribbon bow with long tails
    tx, ty = tie
    b.append(wash("#f2c95a", [path(f"M{tx - 22},{ty - 12} L{tx + 22},{ty - 12} L{tx + 24},{ty + 14} L{tx - 24},{ty + 14} Z"),
                              path(f"M{tx},{ty} Q{tx - 70},{ty - 60} {tx - 82},{ty - 8} Q{tx - 74},{ty + 34} {tx},{ty + 4} Z"),
                              path(f"M{tx},{ty} Q{tx + 70},{ty - 60} {tx + 82},{ty - 8} Q{tx + 74},{ty + 34} {tx},{ty + 4} Z"),
                              stroke(f"M{tx - 6},{ty + 10} Q{tx - 40},{ty + 90} {tx - 92},{ty + 150} Q{tx - 110},{ty + 176} {tx - 96},{ty + 206}", 13),
                              stroke(f"M{tx + 6},{ty + 10} Q{tx + 30},{ty + 100} {tx + 70},{ty + 160} Q{tx + 90},{ty + 196} {tx + 120},{ty + 214}", 13)],
                  d=0.78, edge=1.1, wob=0.2))
    b.append(wash("#c99a2e", [circle(tx, ty + 1, 12)], d=0.75, wob=0.1))
    # a few loose buds drifting
    b.append(wash("#8466c0", [ellipse(430, 140, 6, 8, rot=30), ellipse(452, 170, 5, 7, rot=-20), ellipse(76, 230, 6, 8, rot=10)],
                  d=0.7, wob=0.1))
    return svg(W, H, "".join(b))


# ------------------------------------------------------------------ 70mm film strip
def jy_film():
    """A reel in the right margin unspooling a film strip down the margin and along the bottom of the page.
    viewBox = right page region x 0..768, y 470..960."""
    W, H = 768, 490
    # path of the strip, in local coords
    ctrl = [(650, 250), (690, 296), (708, 350), (690, 400), (634, 434), (560, 450), (440, 458), (320, 452), (210, 462),
            (130, 458), (84, 474), (66, 500), (64, 530)]
    # sample a dense polyline along the quadratic-midpoint curve
    def qcurve(p):
        out = [p[0]]
        for i in range(1, len(p) - 1):
            a = out[-1]
            c = p[i]
            e = ((p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2) if i < len(p) - 2 else p[-1]
            for k in range(1, 21):
                t = k / 20
                out.append(((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * c[0] + t * t * e[0],
                            (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * c[1] + t * t * e[1]))
        return out
    pl = qcurve(ctrl)
    # arc-length positions
    acc = [0.0]
    for i in range(1, len(pl)):
        acc.append(acc[-1] + math.dist(pl[i], pl[i - 1]))

    def at(s):
        for i in range(1, len(acc)):
            if acc[i] >= s:
                t = (s - acc[i - 1]) / max(1e-6, acc[i] - acc[i - 1])
                x = pl[i - 1][0] + t * (pl[i][0] - pl[i - 1][0])
                y = pl[i - 1][1] + t * (pl[i][1] - pl[i - 1][1])
                ang = math.atan2(pl[i][1] - pl[i - 1][1], pl[i][0] - pl[i - 1][0])
                return x, y, ang
        return pl[-1][0], pl[-1][1], 0

    def quad(cx, cy, ang, hw, hh):
        ca, sa = math.cos(ang), math.sin(ang)
        pts = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
        return path("M" + " L".join(f"{cx + x * ca - y * sa:.1f},{cy + x * sa + y * ca:.1f}" for x, y in pts) + " Z")

    total = acc[-1]
    strip_w = 21   # half width
    frames, holes, tints = [], [], []
    colors = ["#f3d9a8", "#cfe0ea", "#f2c6c0", "#d8e8c4", "#e7d6f0", "#f6e2b0"]
    s, k = 60, 0
    while s < total - 20:
        x, y, a = at(s)
        frames.append((x, y, a, colors[k % len(colors)]))
        s += 34
        k += 1
    s = 46
    while s < total - 6:
        x, y, a = at(s)
        for side in (-1, 1):
            hx = x - side * math.sin(a) * (strip_w - 5)
            hy = y + side * math.cos(a) * (strip_w - 5)
            holes.append(quad(hx, hy, a, 3.2, 2.2))
        s += 11
    b = ['<g reserve="holes">' + "".join(holes) + '</g>']
    b.append(wash("#2f2a2c", [stroke(smooth_path(ctrl[1:]) if False else "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pl[18:]), strip_w * 2)],
                  d=0.85, edge=1.0, wob=0.15, gran=0.1, extra='keepout="holes"'))
    # frames: lighter windows (reserve them out of the dark strip by painting them after as pale glazes won't work),
    # so draw the frames as their own reserve and repaint them pale
    return svg(W, H, "".join(b)), frames, holes, pl, strip_w, quad


def jy_film_svg():
    W, H = 768, 490
    _, frames, holes, pl, strip_w, quad = jy_film()
    frame_shapes = [quad(x, y, a, 13.5, strip_w - 9.5) for x, y, a, _ in frames]
    b = ['<g reserve="holes">' + "".join(holes) + '</g>',
         '<g reserve="frames">' + "".join(frame_shapes) + '</g>']
    line = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pl[14:])
    b.append(wash("#2f2a2c", [stroke(line, strip_w * 2)], d=0.82, edge=1.0, wob=0.12, gran=0.1, extra='keepout="holes,frames"'))
    for col in set(c for *_, c in frames):
        b.append(wash(col, [quad(x, y, a, 13.5, strip_w - 9.5) for x, y, a, c in frames if c == col], d=0.6, wob=0.08, edge=1.2))
    # the reel
    rx, ry, R = 640, 238, 70
    holes_r = "".join(circle(rx + R * 0.52 * math.cos(t), ry + R * 0.52 * math.sin(t), R * 0.2)
                      for t in [i * 2 * math.pi / 5 - math.pi / 2 for i in range(5)])
    b.append(f'<g reserve="reelholes">{holes_r}{circle(rx, ry, R * 0.08)}</g>')
    b.append(wash("#8d939c", [circle(rx, ry, R)], d=0.75, edge=1.25, wob=0.2, gran=0.2, extra='keepout="reelholes"'))
    b.append(wash("#5d636c", [circle(rx, ry, R * 0.22)], d=0.6, wob=0.1, extra='keepout="reelholes"'))
    b.append(ink("#6b7078", [circle(rx, ry, R * 0.86)], d=0.45, w=2.2, wob=0.15))
    return svg(W, H, "".join(b))


# ------------------------------------------------------------------ running trail
def qcurve(p, steps=24):
    """Dense polyline along the quadratic-midpoint curve through p."""
    out = [p[0]]
    for i in range(1, len(p) - 1):
        a, c = out[-1], p[i]
        e = ((p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2) if i < len(p) - 2 else p[-1]
        for k in range(1, steps + 1):
            t = k / steps
            out.append(((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * c[0] + t * t * e[0],
                        (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * c[1] + t * t * e[1]))
    return out


def dotted(pts, gap=10, r=2.4):
    pl = qcurve(pts)
    dots, acc, nxt = [], 0.0, 0.0
    for i in range(1, len(pl)):
        seg = math.dist(pl[i], pl[i - 1])
        while nxt <= acc + seg:
            t = (nxt - acc) / max(seg, 1e-6)
            dots.append(circle(pl[i - 1][0] + t * (pl[i][0] - pl[i - 1][0]), pl[i - 1][1] + t * (pl[i][1] - pl[i - 1][1]), r))
            nxt += gap
        acc += seg
    return dots


def jy_trail():
    """A little looping dotted trail for the running sneakers."""
    pts = [(10, 150), (70, 130), (130, 140), (170, 100), (150, 50), (100, 60), (100, 110), (160, 130), (230, 90), (290, 70)]
    return svg(300, 180, wash("#d0736a", dotted(pts), d=0.75, wob=0.1, extra='dry="0"'))


# ------------------------------------------------------------------ James Taylor on the lawn (left margin)
def jy_concert():
    """A summer lawn concert in the left margin: twilight sky, a fizzled firework, a band shell with stage
    lights and a guitar on a stand, picnic blankets with little listeners, fireflies.
    viewBox = left page region x 0..300, y 20..600."""
    W, H = 300, 580
    rnd = random.Random(21)
    b = []
    shell_o = path("M30,262 Q30,128 150,122 Q270,128 270,262 Z")
    shell_i = path("M62,262 Q62,160 150,156 Q238,160 238,262 Z")
    beams = path("M78,176 L118,262 L150,262 Z M222,176 L182,262 L150,262 Z")
    guitar_b = path("M146,214 L154,214 L154,226 Q166,228 166,240 Q166,254 150,256 Q134,254 134,240 Q134,228 146,226 Z")
    blankets = [((64, 360), 92, 34, -6, "#e07a7a"), ((176, 400), 104, 36, 4, "#7aa3d8"),
                ((84, 470), 112, 38, -3, "#f0c25a")]

    def para(c, w, h, rot):
        (cx, cy) = c
        a = math.radians(rot)
        pts = [(-w / 2 + 10, -h / 2), (w / 2 + 10, -h / 2), (w / 2 - 10, h / 2), (-w / 2 - 10, h / 2)]
        return path("M" + " L".join(f"{cx + x * math.cos(a) - y * math.sin(a):.1f},{cy + x * math.sin(a) + y * math.cos(a):.1f}"
                                    for x, y in pts) + " Z")
    b.append(f'<g reserve="beams">{beams}{guitar_b}</g>')
    b.append(f'<g reserve="shell">{shell_o}</g>')
    # twilight: a soft peach-to-lilac sky blob behind the shell
    b.append(wash("#f3c7a6", [blob(150, 130, 150, 110, seed=3, amp=0.1)], d=0.45, soft=0.7, wob=0.5, extra='keepout="shell" dry="0"'))
    b.append(wash("#b9a6d8", [blob(150, 70, 140, 66, seed=5, amp=0.12)], d=0.4, soft=0.7, wob=0.5, extra='keepout="shell" dry="0"'))
    stars = [circle(rnd.uniform(20, 280), rnd.uniform(14, 110), rnd.uniform(1.2, 2.4)) for _ in range(16)]
    b.append(wash("#fff3c4", stars, d=0.8, wob=0.05, extra='dry="0"'))
    # the fizzle: a sad little firework drooping toward the shell, with a puff of smoke
    cx, cy = 222, 62
    droop = []
    for i in range(9):
        a = math.pi * (0.9 + 1.2 * i / 8)
        r0, r1 = 5, rnd.uniform(12, 17)
        x0, y0 = cx + r0 * math.cos(a), cy + r0 * math.sin(a)
        x1, y1 = cx + r1 * math.cos(a), cy + r1 * math.sin(a) + 10
        droop.append(f"M{x0:.1f},{y0:.1f} Q{(x0 + x1) / 2:.1f},{min(y0, y1) - 4:.1f} {x1:.1f},{y1 + 6:.1f}")
    b.append(wash("#c9c3cc", [blob(cx + 8, cy + 2, 12, 8, seed=8, amp=0.25)], d=0.35, soft=0.6))
    b.append(ink("#d9a24a", [path(" ".join(droop))], d=0.55, w=2.2, wob=0.4))
    b.append(ink("#b7b0b8", [path(f"M{cx - 2},{cy + 30} q-6,10 0,20 q6,10 0,20")], d=0.5, w=2, wob=0.3))
    # band shell: pale ribbed arch, deep blue inside, warm beams of light reserved out
    b.append(wash("#f4efe6", [shell_o], d=0.6, edge=1.1, wob=0.2, extra='keepout="beams"'))
    ribs = " ".join(f"M{30 + k * 8},262 Q{30 + k * 8},{128 + k * 9} 150,{122 + k * 9} Q{270 - k * 8},{128 + k * 9} {270 - k * 8},262"
                    for k in (1, 2, 3))
    b.append(ink("#b8c2d4", [path(ribs)], d=0.55, w=1.8, wob=0.2))
    b.append(wash("#2f3a64", [shell_i], d=0.85, edge=1.0, wob=0.15, gran=0.15, extra='keepout="beams" dry="0"'))
    b.append(wash("#ffe6a0", [beams], d=0.55, soft=0.2, wob=0.15))
    b.append(wash("#f2b84b", [path("M72,170 L84,170 L82,180 L74,180 Z"), path("M216,170 L228,170 L226,180 L218,180 Z")], d=0.85, wob=0.05))
    # guitar on its stand, a stool and a mic
    b.append(wash("#d58a4a", [guitar_b], d=0.85, wob=0.1, edge=1.2))
    b.append(wash("#5a3420", [circle(150, 238, 4.5), path("M148,186 L152,186 L153,216 L147,216 Z")], d=0.9, wob=0.05))
    b.append(ink("#e8e0d0", [path("M126,262 L126,206 M118,206 L134,206 M176,262 L176,236 M168,236 L184,236 M170,262 L176,248 L182,262")],
                 d=0.7, w=2.2, wob=0.1))
    # stage floor and string lights along the front
    b.append(wash("#b07a4c", [path("M22,260 L278,260 L284,276 L16,276 Z")], d=0.8, wob=0.1, gran=0.2))
    lights = qcurve([(18, 132), (60, 150), (100, 140), (150, 152), (200, 140), (240, 150), (284, 132)], steps=16)
    b.append(ink("#5a4a3a", [path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in lights))], d=0.6, w=1.4, wob=0.2))
    cols = [RED, GOLD, BLUE, PINK, "#7cc4a4"]
    bulbs = [lights[i] for i in range(4, len(lights) - 2, 8)]
    for k, (x, y) in enumerate(bulbs):
        b.append(wash(cols[k % 5], [ellipse(x, y + 6, 4.2, 5.6)], d=0.85, wob=0.05))
        b.append(wash("#fff0b0", [circle(x, y + 6, 11)], d=0.18, soft=0.7))
    # the lawn, sloping down toward us, edges fading into the page
    lawn = path("M-10,276 Q150,262 292,276 Q304,320 280,368 Q256,420 276,470 Q290,530 226,556 Q150,584 80,562 Q30,556 -10,578 Z")
    b.append(wash("#a9cf8a", [lawn], d=0.5, soft=0.35, wob=0.6, gran=0.2, extra='dry="0"'))
    b.append(wash("#7fb36a", [path("M-10,300 Q150,288 290,300 Q294,316 288,330 Q150,316 -10,330 Z")], d=0.3, soft=0.6))
    tufts = []
    for _ in range(26):
        x, y = rnd.uniform(4, 296), rnd.uniform(300, 560)
        tufts.append(f"M{x:.0f},{y:.0f} l-3,-8 M{x + 3:.0f},{y:.0f} l1,-10 M{x + 6:.0f},{y:.0f} l4,-7")
    b.append(ink("#6f9e58", [path(" ".join(tufts))], d=0.55, w=1.6, wob=0.2))
    # blankets with listeners seen from behind, facing the stage
    tops = ["#5b7fbf", "#e08a5a", "#8a6fc8", "#d9534f", "#4f9a8a", "#f2b84b"]
    k = 0
    for (c, w, h, rot, col) in blankets:
        b.append(wash(col, [para(c, w, h, rot)], d=0.7, wob=0.15, edge=1.1))
        x0, y0 = c
        checks = " ".join(f"M{x0 - w / 2 + 8 + j * w / 5:.0f},{y0 - h / 2 + 2:.0f} l-8,{h - 4:.0f}" for j in range(1, 5))
        checks += f" M{x0 - w / 2 + 4:.0f},{y0:.0f} L{x0 + w / 2 - 4:.0f},{y0:.0f}"
        b.append(ink("#ffffff", [path(checks)], d=0.0, w=1))
        b.append(ink("#fbf3e6", [path(checks)], d=0.5, w=2.2, wob=0.1))
        for dx in (-22, 16):
            px, py = x0 + dx, y0 - 6
            b.append(wash(tops[k % 6], [path(f"M{px - 11},{py + 12} Q{px - 12},{py - 4} {px},{py - 6} Q{px + 12},{py - 4} {px + 11},{py + 12} Z")],
                          d=0.85, wob=0.08))
            hair = [PONY, "#5a3a2a", "#2e2a28", "#c98a55", "#8a5a3a", "#e3c27a"][k % 6]
            b.append(wash(hair, [circle(px, py - 13, 8)], d=0.85, wob=0.05))
            k += 1
    # a picnic basket and a bottle on the yellow blanket
    b.append(wash("#c08a4a", [path("M122,468 L150,468 L146,486 L126,486 Z")], d=0.85, wob=0.08, gran=0.3))
    b.append(ink("#8a5a2a", [path("M124,468 Q136,452 148,468")], d=0.7, w=2.2))
    b.append(wash("#6a8a3a", [path("M158,470 L162,470 L162,458 L166,452 L166,486 L154,486 L154,452 L158,458 Z")], d=0.8, wob=0.05))
    # fireflies and floating notes drifting up from the stage
    flies = [(30, 300), (268, 318), (250, 440), (20, 420), (210, 520), (40, 530), (280, 380)]
    for x, y in flies:
        b.append(wash("#fff1a0", [circle(x, y, 7)], d=0.3, soft=0.7))
        b.append(wash("#f2c94b", [circle(x, y, 2.4)], d=0.9, wob=0, extra='dry="0"'))
    b.append(wash("#3a3f6a", note(40, 214, 0.6) + note(262, 206, 0.5), d=0.7, wob=0.1))
    return svg(W, H, "".join(b))


# ------------------------------------------------------------------ tubing on the Delaware (right margin, by July 26)
def tube_ring(x, y, r, col):
    ring = path(f"M{x - r},{y} A{r},{r * 0.5} 0 1,0 {x + r},{y} A{r},{r * 0.5} 0 1,0 {x - r},{y} Z "
                f"M{x - r * 0.5},{y} A{r * 0.5},{r * 0.24} 0 1,1 {x + r * 0.5},{y} A{r * 0.5},{r * 0.24} 0 1,1 {x - r * 0.5},{y} Z",
                'fill-rule="evenodd"')
    return wash(col, [ring], d=0.85, edge=1.2, wob=0.12)


def jy_tubing():
    """A short stretch of the Delaware sliding in from the right edge, three friends bobbing in tubes."""
    W, H = 300, 190
    rnd = random.Random(5)
    river = path("M300,8 Q240,20 180,46 Q110,76 40,112 Q8,130 0,160 L0,186 Q60,176 130,150 Q210,120 300,104 Z")
    banks = path("M300,0 Q236,10 176,36 Q104,66 30,104 Q-6,124 -10,160 L-10,190 Q60,186 136,160 Q214,130 310,114 Z")
    tubes = [(232, 60, 30, PINK, PONY, "#5b7fbf"), (150, 98, 32, "#f2b84b", "#5a3a2a", "#e08a5a"),
             (66, 140, 28, "#7cc4a4", "#2e2a28", "#d9534f")]
    rip = []
    for x, y in ((270, 40), (200, 70), (110, 120), (40, 160), (260, 84), (180, 118)):
        ww = rnd.uniform(16, 24)
        rip.append(f"M{x:.0f},{y:.0f} q{ww / 2:.0f},-5 {ww:.0f},0")
    b = ['<g reserve="tubes">' + "".join(ellipse(x, y, r + 2, r * 0.55) + circle(x, y - 14, 9) for x, y, r, *_ in tubes) + '</g>',
         '<g reserve="rip">' + stroke(" ".join(rip), 3) + '</g>']
    b.append(wash("#a9cf8a", [banks], d=0.4, soft=0.45, wob=0.6, gran=0.2))
    b.append(wash("#8fc3df", [river], d=0.62, edge=1.1, wob=0.5, gran=0.2, extra='keepout="tubes,rip"'))
    b.append(wash("#5b98c0", [stroke("M300,56 Q200,84 120,116 Q60,140 0,174", 18)], d=0.28, soft=0.6, extra='keepout="tubes,rip"'))
    for x, y, r, col, hair, top in tubes:
        b.append(wash(top, [path(f"M{x - 10},{y + 2} Q{x - 11},{y - 8} {x},{y - 8} Q{x + 11},{y - 8} {x + 10},{y + 2} Z")], d=0.85, wob=0.05))
        b.append(tube_ring(x, y, r, col))
        b.append(wash(SKIN, [circle(x, y - 14, 8)], d=0.8, wob=0.05))
        b.append(wash(hair, [path(f"M{x - 9},{y - 13} Q{x - 9},{y - 24} {x},{y - 24} Q{x + 9},{y - 24} {x + 9},{y - 13} Q{x + 2},{y - 18} {x - 9},{y - 13} Z")],
                      d=0.9, wob=0.05))
        b.append(ink(SKIN, [path(f"M{x - 9},{y - 4} q-10,-8 -14,-18 M{x + 9},{y - 4} q10,-8 14,-18")], d=0.85, w=3.2, wob=0.1))
    b.append(ink("#5f8f4a", [path("M20,96 q2,-12 -2,-22 M26,98 q4,-12 4,-24 M282,124 q-2,-10 2,-20 M290,124 q2,-12 6,-20")],
                 d=0.7, w=2, wob=0.3))
    return svg(W, H, "".join(b))


# ------------------------------------------------------------------ a night in Napa (right margin, July 28-30)
def jy_napa():
    """Sunset over vineyard hills, cypresses on the ridge, a terrace table with two glasses of red clinking,
    string lights swagging across. viewBox 300x360."""
    W, H = 300, 360
    rnd = random.Random(33)
    b = []
    gl = [(118, 266, -10), (156, 262, 10)]

    def rot_(x, y, r):
        return f'transform="rotate({r} {x} {y + 30})"'

    def cup_d(x, y):
        return f"M{x - 13},{y - 18} Q{x - 14},{y + 4} {x},{y + 8} Q{x + 14},{y + 4} {x + 13},{y - 18} Z"
    b.append('<g reserve="glass">' + "".join(path(cup_d(x, y), rot_(x, y, r)) for x, y, r in gl) + '</g>')
    sky = blob(170, 110, 150, 112, seed=11, amp=0.08)
    b.append(wash("#f8d9a8", [sky], d=0.55, soft=0.6, wob=0.5, extra='dry="0"'))
    b.append(wash("#f2a6a0", [blob(190, 96, 120, 40, seed=12, amp=0.1)], d=0.3, soft=0.7, extra='dry="0"'))
    b.append(wash("#f2b84b", [circle(206, 150, 30)], d=0.7, soft=0.15, wob=0.1))
    # far hills, vineyard hill with rows, cypresses
    far = path("M40,180 Q50,150 84,142 Q110,138 136,152 Q200,170 250,140 Q290,120 310,132 L310,210 L56,212 Q30,204 40,180 Z")
    b.append(wash("#b6a6cf", [far], d=0.6, edge=0.8, wob=0.3, gran=0.15))
    mid = path("M14,226 Q22,186 80,166 Q120,158 170,176 Q250,192 310,170 L310,262 L34,264 Q8,250 14,226 Z")
    b.append(wash("#a9c97a", [mid], d=0.7, edge=0.8, wob=0.3, gran=0.2))
    rows, leaves = [], []
    for k in range(7):
        y0 = 192 + k * 10
        pts = [(-10, y0 + 6 - k), (80, y0 - 22 + k * 3), (170, y0 - 6 + k), (250, y0 + 6), (310, y0 - 10 + k)]
        pl = [(x, y) for x, y in qcurve(pts, steps=20) if x > 44 - k * 3]
        rows.append(path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pl)))
        for i in range(k % 3, len(pl), 4):
            x, y = pl[i]
            leaves.append(circle(x + rnd.uniform(-1, 1), y - 1.5, 1.6 + k * 0.3))
    b.append(ink("#6f9a48", rows, d=0.55, w=1.6 + 0.2, wob=0.25))
    b.append(wash("#4f7f34", leaves, d=0.7, wob=0.1, extra='dry="0"'))
    for x, y, h in ((70, 168, 46), (84, 172, 34), (262, 166, 50)):
        b.append(wash("#3f6b3a", [path(f"M{x},{y - h} Q{x + 8},{y - h * 0.5} {x + 7},{y} L{x - 7},{y} Q{x - 8},{y - h * 0.5} {x},{y - h} Z")],
                      d=0.85, wob=0.1))
    # the terrace: stone ledge, a little round table, two glasses of red clinking
    b.append(wash("#d9c4a2", [path("M44,262 L310,262 L310,282 L36,282 Q28,272 44,262 Z")], d=0.75, wob=0.15, gran=0.35))
    b.append(ink("#b39a76", [path("M60,264 L60,280 M90,264 L90,280 M160,264 L160,280 M230,264 L230,280 M280,264 L280,280")], d=0.5, w=1.6))
    b.append(wash("#e9dcc6", [blob(150, 316, 150, 40, seed=4, amp=0.1)], d=0.35, soft=0.6))
    b.append(wash("#5a4a3a", [path("M135,310 L141,310 L141,350 L135,350 Z"), ellipse(138, 352, 22, 5)], d=0.8, wob=0.05))
    b.append(wash("#f1e6d2", [ellipse(138, 298, 66, 15)], d=0.85, wob=0.08, edge=1.3))
    b.append(ink("#b39a76", [ellipse(138, 298, 66, 15, extra='fill="none"')], d=0.6, w=1.8, wob=0.1))
    for x, y, rot in gl:
        t = rot_(x, y, rot)
        wine = (f"M{x - 13},{y - 6} Q{x - 13},{y + 4} {x},{y + 8} Q{x + 13},{y + 4} {x + 13},{y - 6} "
                f"Q{x},{y - 2} {x - 13},{y - 6} Z")
        b.append(wash("#e6eef2", [path(cup_d(x, y), t)], d=0.35, wob=0.05))
        b.append(wash("#8a1f3a", [path(wine, t)], d=0.9, wob=0.05))
        b.append(ink("#9aa3ad", [path(cup_d(x, y), t),
                                 path(f"M{x},{y + 8} L{x},{y + 30} M{x - 9},{y + 31} L{x + 9},{y + 31}", t)], d=0.6, w=1.6, wob=0.05))
    b.append(ink(GOLD, [path("M137,226 l0,-10 M128,229 l-6,-7 M146,229 l6,-7")], d=0.85, w=2.2))
    b.append(wash("#e8c98a", [ellipse(176, 292, 14, 5), ellipse(98, 294, 10, 4)], d=0.7, wob=0.1))
    # string lights swagging across the top
    sw = qcurve([(30, 30), (70, 62), (120, 42), (176, 70), (240, 42), (306, 66)], steps=18)
    b.append(ink("#5a4a3a", [path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in sw))], d=0.6, w=1.4, wob=0.2))
    for i in range(3, len(sw) - 1, 7):
        x, y = sw[i]
        b.append(wash("#fff0b0", [circle(x, y + 6, 10)], d=0.22, soft=0.7))
        b.append(wash("#f6c453", [ellipse(x, y + 6, 3.6, 5)], d=0.9, wob=0.05))
    return svg(W, H, "".join(b))


PIECES = {
    "jy_fireworks": (jy_fireworks, 1000),
    "jy_burst_small": (jy_burst_small, 500),
    "jy_river": (jy_river, 760),
    "jy_lavender": (jy_lavender, 1300),
    "jy_film": (jy_film_svg, 1920),
    "jy_trail": (jy_trail, 600),
    "jy_concert": (jy_concert, 900),
    "jy_tubing": (jy_tubing, 760),
    "jy_napa": (jy_napa, 960),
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
