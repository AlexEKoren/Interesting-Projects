"""Small helpers for authoring the paint-layer SVGs."""
import math


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}">\n{body}\n</svg>\n')


def wash(color, shapes, d=0.8, edge=1.0, wob=1.0, gran=0.3, soft=0.0, extra=""):
    return (f'<g wc="{color}" d="{d}" edge="{edge}" wob="{wob}" gran="{gran}" soft="{soft}" {extra}>'
            f'{"".join(shapes)}</g>\n')


def ink(color, shapes, d=0.85, wob=0.4, w=3):
    return (f'<g ink="{color}" d="{d}" wob="{wob}" fill="none" stroke="#000" '
            f'stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">'
            f'{"".join(shapes)}</g>\n')


def path(d, extra=""):
    return f'<path d="{d}" {extra}/>'


def ellipse(cx, cy, rx, ry, rot=0, extra=""):
    t = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"{t} {extra}/>'


def circle(cx, cy, r, extra=""):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" {extra}/>'


def poly(pts, close=True):
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return path(d + (" Z" if close else ""))


def scallop(cx, cy, rx, ry, a0, a1, n, bump, rot=0):
    """Curly-fur arc: a run of little outward bumps along an ellipse (degrees)."""
    def pt(a, out=0.0):
        r = math.radians(a)
        x, y = (rx + out) * math.cos(r), (ry + out) * math.sin(r)
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        return cx + x * c - y * s, cy + x * s + y * c
    pts = [pt(a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(n):
        am = a0 + (a1 - a0) * (i + 0.5) / n
        c = pt(am, bump)
        d += f" Q{c[0]:.1f},{c[1]:.1f} {pts[i+1][0]:.1f},{pts[i+1][1]:.1f}"
    return d


def mirror(d, w=1000):
    """Mirror an absolute-coordinate path horizontally (commands M L Q C Z only)."""
    import re
    out = re.findall(r"[A-Za-z]|-?\d*\.?\d+", d)
    res, i, xturn = [], 0, True
    for tok in out:
        if tok.isalpha():
            res.append(tok)
            xturn = True
            continue
        v = float(tok)
        if xturn:
            res.append(f"{w - v:.1f}")
        else:
            res.append(f"{v:.1f}")
        xturn = not xturn
    return " ".join(res)


MAPLE_HALF = [(0,-100),(10,-74),(26,-82),(22,-52),(30,-50),(52,-72),(57,-52),(92,-60),(76,-31),
              (90,-20),(66,-12),(48,-4),(82,24),(54,25),(46,42),(26,30),(6,46),(0,46)]


def maple(cx, cy, size, rot=0, n=None):
    half = MAPLE_HALF
    full = half + [(-x, y) for x, y in reversed(half[1:-1])]
    a = math.radians(rot)
    pts = [(cx + size/100*(x*math.cos(a) - y*math.sin(a)), cy + size/100*(x*math.sin(a) + y*math.cos(a)))
           for x, y in full]
    # soften the polygon into a curvy outline with quadratic midpoints
    mids = [((pts[i][0]+pts[(i+1)%len(pts)][0])/2, (pts[i][1]+pts[(i+1)%len(pts)][1])/2) for i in range(len(pts))]
    d = f"M{mids[-1][0]:.1f},{mids[-1][1]:.1f}"
    for i, p in enumerate(pts):
        q = 0.75  # pull toward the vertex so tips stay pointy
        m = mids[i]
        d += f" Q{p[0]:.1f},{p[1]:.1f} {m[0]:.1f},{m[1]:.1f}"
    return path(d + " Z")


def maple_veins(cx, cy, size, rot=0):
    a = math.radians(rot)
    T = lambda x, y: (cx + size/100*(x*math.cos(a) - y*math.sin(a)), cy + size/100*(x*math.sin(a) + y*math.cos(a)))
    o = T(0, 36)
    ds = []
    for x, y in ((0, -88), (80, -52), (-80, -52), (64, 18), (-64, 18), (0, 80)):
        e = T(x, y)
        ds.append(f"M{o[0]:.1f},{o[1]:.1f} L{e[0]:.1f},{e[1]:.1f}")
    return path(" ".join(ds))


def leaf(cx, cy, length, width, rot=0, serr=0.0, n=120):
    """Simple pointed ovate leaf, tip pointing 'up' before rotation."""
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        y = -math.cos(t) * length / 2
        x = math.sin(t) * width / 2 * (math.sin((math.cos(t) + 1) / 2 * math.pi) ** 0.8)
        x *= 1 + serr * abs(math.sin(9 * t))
        a = math.radians(rot)
        pts.append((cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)))
    return poly(pts)
