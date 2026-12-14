"""July spread: the month as a strip of 70mm film. The film runs across the middle of both pages, six frames, six scenes, and the
words sit above and below it.
usage (from niki-book/): python3 tools/month_july.py && node tools/render.js pages/july.html out/july
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

PNG = "../art/png/"
BLANK = PNG + "blank.png"


def M(src, page, x, y, w, rot=0, z="over", **kw):
    return dict(src=src, page=page, x=x, y=y, w=w, rot=rot, z=z, **kw)


def note(page, text, x, y, r=-3):
    return M(BLANK, page, x, y, 1, cap=text, cx=x, cy=y, cr=r)


def frame(k, src, pos="50% 50%", zoom="cover"):
    """put a picture in film frame k (0-5, three a page)"""
    return M(src, "L" if k < 3 else "R", 10 + (k % 3) * 256, 388, 236, 0, "under",
             css=f"width:236px; height:186px; object-fit:{zoom}; object-position:{pos}; border-radius:8px")


ART = [
    M(PNG + "sb_ly_film.png", "L", 0, 0, 1536, 0, "under"), M(PNG + "sb_ly_film.png", "R", -768, 0, 1536, 0, "under"),
    frame(0, "sb:jy_concert", "50% 27%"), frame(1, "sb:jy_concert", "50% 78%"), frame(2, "jy_lavender", "50% 12%"),
    frame(3, "sb:jy_tubing"), frame(4, "sb:jy_napa", "50% 45%"), frame(5, "jul_filmreel", zoom="contain"),
    M("jy_fireworks", "L", 178, 0, 214, 0, "under"),
    M("motif_jul_2", "L", 690, 800, 46, 12), M("motif_jul_2", "L", 640, 806, 42, -8), M("motif_jul_2", "L", 596, 824, 34, -18),
    M("jy_trail", "R", 470, 226, 200, -4, "under"), M("jan_sneakers", "R", 658, 204, 64, -8), note("R", "long run!", 520, 310, -4),
    M("jul_burrito", "R", 606, 806, 124, -6), note("R", "legendary!", 548, 902, -6),
    note("L", "james taylor", 34, 616, -2), note("L", "picnic on the lawn", 290, 616, 1), note("L", "lavender", 560, 616, -2),
    note("R", "tubing!", 64, 616, -2), note("R", "napa nights", 300, 616, 2), note("R", "70mm!", 600, 616, -3),
]
OVR = {"manual": ART, "head": "left:44px; top:52px", "fs": 15.5,
       "blocks": [("L", 44, 190, 340), ("L", 400, 42, 308), ("L", 400, 196, 308), ("L", 44, 660, 330), ("L", 400, 660, 308), ("L", 44, 800, 400),
                  ("R", 62, 42, 350), ("R", 420, 42, 320), ("R", 62, 178, 366), ("R", 62, 648, 316), ("R", 420, 648, 320), ("R", 62, 796, 516)]}

if __name__ == "__main__":
    build_variant("july", OVR, "july")
    print("wrote july")
