"""One shared look for the people in the book: the same simple face, hair and colours in every drawing.

Run from niki-book/:  [BARE=1] [WIDTH=700] python3 art/people.py [run|sit ...]
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from storybook import (HERE, PRIVATE, stroke, solid, wash, ink, path, ellipse, circle, svg, watercolor, backdrop, text, puppy,  # noqa: E402
                       BLUSH, PEACH, SKY, INKC, SOFTINK)

SKIN, SKIN_SH = "#f5c9ac", "#d99a78"
HONEY, HONEY_D = "#b97f4a", "#7d4f2c"
BROW = "#8a5f3e"
CALM = 'dry="0"'
ko = lambda s: f'keepout="{s}" dry="0"'


def lock(pts, w, taper=0.45):
    """A loose strand of hair: smooth through the points, full at the root, thinning to a point."""
    d = np.array(pts, float)
    d = np.vstack([2 * d[0] - d[1], d, 2 * d[-1] - d[-2]])
    t = np.linspace(1, len(d) - 2 - 1e-6, 60)
    i = t.astype(int)
    f = (t - i)[:, None]
    p0, p1, p2, p3 = (d[i + k] for k in (-1, 0, 1, 2))
    c = 0.5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3)
    g = np.gradient(c, axis=0)
    n = np.stack([-g[:, 1], g[:, 0]], 1) / np.hypot(*g.T)[:, None]
    u = np.linspace(0, 1, 60)
    h = (w / 2 * np.clip((1 - u) / taper, 0.06, 1) ** 0.8 * np.clip(0.25 + u / 0.16, 0, 1))[:, None]
    return path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in np.vstack([c + n * h, (c - n * h)[::-1]])) + " Z")


# ---- her head, in its own frame: chin at (262, 268), about 70 wide
FACE = path("M227,206 Q226,226 233,241 Q242,258 253,266 Q262,271 271,266 Q282,258 291,241 Q298,226 297,206 Q293,163 262,162 Q231,163 227,206 Z")
CAP = (path("M222,226 Q212,196 220,174 Q232,147 260,146 Q292,146 304,174 Q312,198 303,228 Q300,212 296,200 Q288,178 256,165 Q236,177 230,200 "
            "Q227,212 222,226 Z")
       + lock([(256, 160), (238, 174), (228, 196), (222, 222), (223, 250)], 15, 0.1)
       + lock([(258, 160), (284, 170), (299, 194), (304, 222), (301, 250)], 15, 0.1))
CAP_LINES = path("M256,164 Q257,155 262,147 M252,163 Q233,173 224,198 M257,164 Q290,174 302,206")


def grp(t, *shapes):
    return f'<g transform="{t}">{"".join(shapes)}</g>'


def at(x, y, sc, rot=0):
    """Place head-frame shapes so the chin lands on (x, y)."""
    t = f"translate({x} {y}) rotate({rot}) scale({sc}) translate(-262 -268)"
    return lambda *s: grp(t, *s)


def simple_face(G, cx=262, ey=214, dx=17, brow=BROW, smile=11, keep="", eye=1.0, lip=240):
    """The book's face: dot eyes with a catchlight, soft brows, rosy cheeks, a small smile. Returns (glints, layers)."""
    glint = G(circle(cx - dx + 1.5, ey - 2.2 * eye, 1.5 * eye), circle(cx + dx + 1.5, ey - 2.2 * eye, 1.5 * eye))
    k = f"{keep}," if keep else ""
    return glint, [
        wash(BLUSH, [G(ellipse(cx - dx - 6, ey + 16, 9, 6.5), ellipse(cx + dx + 6, ey + 16, 9, 6.5))], d=0.5, soft=0.5, extra=ko(k + "glint")),
        wash("#2a1f1c", [G(ellipse(cx - dx, ey, 4.1 * eye, 5.6 * eye), ellipse(cx + dx, ey, 4.1 * eye, 5.6 * eye))], d=1.0, wob=0.03, edge=0.2,
             extra=ko("glint")),
        solid(ink(brow, [G(path(f"M{cx - dx - 7},{ey - 13} Q{cx - dx},{ey - 17.5} {cx - dx + 7},{ey - 14.5} "
                               f"M{cx + dx - 7},{ey - 14.5} Q{cx + dx},{ey - 17.5} {cx + dx + 7},{ey - 13}"))], d=0.6, w=2.6, wob=0.03)),
        solid(ink(INKC, [G(path(f"M{cx - smile},{lip} Q{cx},{lip + smile * 0.95} {cx + smile},{lip}"))], d=0.8, w=2.6, wob=0.03))]


def calm(b, hue=0.15, uneven=0.45):
    """hair and skin are split over layers: keep their hues together"""
    return [x.replace("<g ", f'<g hue="{hue}" uneven="{uneven}" ', 1) for x in b]


T = dict(edge=0.8, wob=0.12, gran=0.18)


def run():
    """Race day: cap, ponytail, bib, red shorts."""
    G = at(300, 252, 1.26)
    face, neck = G(FACE), path("M288,238 L312,238 L315,272 L285,272 Z")
    limbs = [stroke("M250,294 Q226,328 222,362", 20), stroke("M222,362 Q240,352 262,338", 17), circle(266, 336, 11),
             stroke("M350,294 Q378,318 386,350", 20), stroke("M386,350 Q386,380 374,402", 17), circle(372, 405, 11),
             stroke("M272,470 Q266,560 268,640", 27), stroke("M328,470 Q337,500 335,532", 27), stroke("M335,532 Q332,566 336,594", 23)]
    cap = G(path("M222,196 Q216,142 262,140 Q308,142 302,196 Q262,184 222,196 Z"))
    brim = G(path("M217,196 Q262,212 307,196 Q262,186 217,196 Z"))
    side = G(lock([(226, 192), (222, 214), (226, 238), (222, 256)], 12, 0.5), lock([(298, 192), (302, 214), (298, 238), (302, 256)], 12, 0.5))
    pony = (lock([(346, 150), (384, 146), (416, 166), (446, 162), (478, 182)], 25, 0.6) + lock([(346, 156), (380, 160), (410, 184), (438, 184), (462, 204)], 18, 0.6))
    tee = ("M242,284 Q250,265 286,262 L314,262 Q350,265 358,284 L370,330 L350,336 L348,420 Q300,428 252,420 L250,336 L230,330 Z")
    bib = path("M270,332 L330,332 L330,388 L270,388 Z")
    glint, feats = simple_face(G, keep="hair")
    b = [f'<g reserve="glint">{glint}</g>', f'<g reserve="face">{face}</g>', f'<g reserve="hair">{cap}{brim}{side}</g>', f'<g reserve="cap">{cap}{brim}</g>',
         f'<g reserve="top">{path(tee)}</g>', f'<g reserve="bib">{bib}</g>']
    shoes = [path("M244,662 Q240,632 268,630 Q296,632 296,662 Q270,676 244,662 Z"), path("M312,600 Q310,574 336,573 Q360,575 362,602 Q336,615 312,600 Z")]
    shorts = path("M252,418 L348,418 L354,480 L304,480 L300,458 L296,480 L246,480 Z")
    b.append(f'<g reserve="low">{shorts}{"".join(shoes)}</g>')
    b += backdrop(PEACH, 300, 360, 235, [(SKY, 470, 250, 70), (SKY, 140, 520, 60)])
    b.append(wash("#9aa3b8", [ellipse(296, 690, 112, 13)], d=0.4, soft=0.4, extra=CALM))
    b.append(wash(HONEY, [pony], d=0.85, extra=ko("cap,face"), **T))
    b.append(wash(SKIN, limbs + [neck], d=0.75, extra=ko("face,top,low"), **T))
    b.append(wash(SKIN, [face], d=0.75, extra=ko("hair"), **T))
    b.append(wash(HONEY, [side], d=0.85, extra=ko("cap"), **T))
    b.append(solid(ink(HONEY_D, [path("M362,152 Q394,152 420,172 Q440,172 458,182 M366,162 Q390,168 414,186")], d=0.4, w=1.8, wob=0.1)))
    b.append(wash("#34415c", [path(tee)], d=0.85, extra=ko("bib"), **T))
    b.append(wash("#e9ecf2", [bib], d=0.2, wob=0.08, edge=1.5, extra=CALM))
    b.append(wash("#3d5a9e", [path("M270,332 L330,332 L330,343 L270,343 Z")], d=0.7, wob=0.08, extra=CALM))
    b.append(wash("#d0342c", [shorts], d=0.82, extra=ko("top"), **T))
    b.append(wash("#2e3442", [cap], d=0.85, extra=CALM, **T))
    b.append(wash("#1f2430", [brim], d=0.85, wob=0.1, extra=CALM))
    b.append(wash("#c3c9d6", shoes, d=0.65, extra=CALM, **T))
    b.append(wash("#ec8a7a", [stroke("M253,651 Q268,644 285,651 M321,592 Q336,587 351,592", 5)], d=0.6, wob=0.1, extra=CALM))
    b += feats
    if PRIVATE.get("bib"):
        b.append(solid(ink("#2b3a63", [text(300, 374, PRIVATE["bib"], 15, family="DejaVu Sans", weight="bold")], d=0.8, wob=0.05)))
    b.append(solid(ink(SOFTINK, [path("M150,300 Q180,295 206,300 M138,338 Q172,333 200,338 M156,376 Q182,372 204,376 "
                                      "M420,560 Q440,566 452,580 M408,590 Q426,598 434,612")], d=0.5, w=3, wob=0.3)))
    return svg(600, 800, "".join(calm(b)))


def sit():
    """Cross-legged on the floor with the puppy in her lap."""
    G = at(300, 226, 1.28)
    face = G(FACE)
    cap = G(CAP)
    left = [([(224, 200), (218, 238), (227, 268), (213, 296), (222, 324), (212, 350)], 23), ([(224, 222), (231, 252), (238, 278), (230, 302), (236, 330)], 13)]
    locks = G("".join(lock(q, w, 0.35) + lock([(524 - x, y + 3) for x, y in q], w, 0.35) for q, w in left))
    back = G(path("M240,190 Q218,220 222,262 Q226,290 238,300 L286,300 Q298,290 302,262 Q306,220 284,190 Z"))
    sil, pup = puppy(300, 340, 0.92)
    neck = path("M284,212 L316,212 L318,246 L282,246 Z")
    hoodie = path("M206,300 Q214,252 262,240 L338,240 Q386,252 394,300 L408,454 Q300,476 192,454 Z")
    sleeves = [stroke("M224,278 Q190,360 228,414 Q252,438 282,432", 40), stroke("M376,278 Q410,360 372,414 Q348,438 318,432", 40)]
    legs = [path("M232,444 L368,444 L380,500 L220,500 Z"), stroke("M262,450 L150,478", 50), stroke("M338,450 L450,478", 50), stroke("M150,480 Q236,524 362,514", 42), stroke("M450,480 Q364,524 238,514", 42)]
    shoes = [path("M378,498 Q430,492 448,514 Q446,534 400,534 Q376,532 378,498 Z"), path("M222,498 Q170,492 152,514 Q154,534 200,534 Q224,532 222,498 Z")]
    hands = [ellipse(287, 430, 15, 10), ellipse(313, 430, 15, 10)]
    glint, feats = simple_face(G, keep="hair")
    b = [f'<g reserve="glint">{glint}</g>', f'<g reserve="face">{face}</g>', f'<g reserve="hair">{cap}{locks}</g>', f'<g reserve="cap">{cap}</g>',
         f'<g reserve="pup">{"".join(sil)}</g>', f'<g reserve="top">{hoodie}{"".join(sleeves)}</g>', f'<g reserve="shoe">{"".join(shoes)}</g>',
         f'<g reserve="hands">{"".join(hands)}</g>', f'<g reserve="neck">{neck}</g>']
    for layer in backdrop(PEACH, 300, 320, 246, [(SKY, 480, 150, 54), (SKY, 110, 220, 44)]):
        b.append(layer.replace("<g ", '<g keepout="face,hair,pup,top,shoe" ', 1))
    b.append(wash("#9aa3b8", [ellipse(300, 544, 200, 16)], d=0.38, soft=0.4, extra=ko("shoe")))
    b.append(wash(HONEY, [back], d=0.85, extra=ko("face,hair,neck,top"), **T))
    b.append(wash(HONEY_D, [back], d=0.35, wob=0.1, extra=ko("face,hair,neck,top")))
    b.append(wash(SKIN, legs, d=0.72, extra=ko("pup,top,shoe"), **T))
    b.append(solid(ink(SKIN_SH, [path("M170,498 Q232,500 300,494 Q368,500 430,498")], d=0.5, w=2.2, wob=0.1)))
    b.append(wash("#3a3f4c", shoes, d=0.85, wob=0.12, extra=CALM))
    b.append(wash("#b9bec6", [hoodie] + sleeves, d=0.62, extra=ko("pup,hair,hands"), **T))
    b.append(solid(ink("#98a0ab", [path("M228,302 Q206,360 232,406 Q254,428 276,428 M372,302 Q394,360 368,406 Q346,428 324,428 M266,242 Q300,266 334,242")],
                       d=0.45, w=2.2, wob=0.15)).replace("<g ", '<g keepout="hair,pup" ', 1))
    b.append(solid(ink("#3d6fb6", [text(384, 338, "NYC", 14, family="DejaVu Sans", weight="bold")], d=0.75)))
    b.append(wash(SKIN, [neck], d=0.8, extra=ko("face,hair,top"), **T))
    b.append(wash(SKIN, [face], d=0.75, extra=ko("hair"), **T))
    b.append(wash(HONEY, [cap, locks], d=0.85, extra=ko("pup"), **T))
    b.append(solid(ink(HONEY_D, [G(CAP_LINES, path("M226,240 Q218,262 224,284 Q214,306 220,330 M298,242 Q306,264 300,286 Q310,308 304,332"))], d=0.4, w=2, wob=0.1)))
    b += feats
    b += [x.replace("<g ", '<g dry="0" ', 1) if 'dry=' not in x else x for x in pup]
    b.append(wash(SKIN, hands, d=0.78, extra=CALM, **T))
    return svg(600, 600, "".join(calm(b)))


PIECES = {"run": ("sb_niki_run", run, 11), "sit": ("sb_niki_sundae", sit, 12)}

if __name__ == "__main__":
    sub = "bare" if os.environ.get("BARE") else ""
    for k in sys.argv[1:] or PIECES:
        name, fn, seed = PIECES[k]
        p = os.path.join(HERE, "svg", name + ".svg")
        with open(p, "w") as f:
            f.write(fn())
        out = os.path.join(os.environ.get("OUTDIR", os.path.join(HERE, "png", sub)), name + ".png")
        watercolor.render(p, out, int(os.environ.get("WIDTH", 1200)), seed=seed)
        print("ok", out)
