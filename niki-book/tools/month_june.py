"""June spread (the Cali month): one giant Cali under the words on the left, and a party table of pictures over the words on
the right, with the wedding lights strung across both.
usage (from niki-book/): python3 tools/month_june.py && node tools/render.js pages/june.html out/june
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


ART = [
    M("jm_hearts", "L", 344, 190, 104, 0, "under"),
    M("sb:ly_cali", "L", 34, 526, 700, 0, "under"), note("L", "kisses for Cali!", 18, 908, -8),
    M(PNG + "sb_jm_lights_l.png", "L", 0, 0, 768),
    M("jun_froyo", "L", 26, 620, 64, -8), M("motif_jun_1", "L", 690, 470, 36, 12),
    M("motif_jun_3", "L", 300, 88, 40, -8), M("motif_jun_3", "L", 30, 780, 34, 10), M("motif_jun_3", "L", 718, 880, 30, -12),
    M(PNG + "sb_jm_lights_r.png", "R", 0, 0, 768),
    M("jm_sunset", "R", 226, 76, 320, -1, "under"), M("jun_pickles", "R", 74, 154, 158, -5),
    M("jm_party", "R", 528, 72, 238, 2, "under"), M("jm_racket", "R", 596, 706, 130, -6), M("jun_popcorn", "R", 484, 318, 84, 8),
    M("jan_sneakers", "R", 440, 856, 96, -6), note("R", "long run!", 360, 896, -5), M("motif_jun_3", "R", 560, 880, 36, 10),
]
OVR = {"manual": ART, "head": "left:56px; top:84px", "fs": 16,
       "blocks": [("L", 50, 184, 300), ("L", 50, 350, 300), ("L", 440, 108, 296), ("L", 440, 276, 296),
                  ("R", 56, 434, 310), ("R", 412, 434, 310), ("R", 56, 586, 310), ("R", 412, 586, 310), ("R", 56, 748, 380)]}

if __name__ == "__main__":
    build_variant("june", OVR, "june")
    print("wrote june")
