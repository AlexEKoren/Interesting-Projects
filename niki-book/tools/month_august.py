"""August spread: a zigzag. Every day has its picture beside it, and the two swap sides all the way down both pages.
usage (from niki-book/): python3 tools/month_august.py && node tools/render.js pages/august.html out/august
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
    M("ag_sun", "L", -150, -150, 400, -8, "under"),
    M("ag_waymo", "L", 40, 226, 168, -4), M("ag_icecream", "L", 222, 186, 88, 8), note("L", "first Waymo!", 74, 408, -4),
    M("sb:ag_cali_paddle", "L", 382, 344, 372, 0, "under"), note("L", "fetch!", 420, 366, -8),
    M("ag_boat", "L", 10, 552, 306, -2, "under"),
    M("aug_picnic", "L", 490, 758, 220, 2),
    M("ag_trail14", "R", 400, 92, 290, -6, "under"), M("jan_sneakers", "R", 372, 110, 76, -10), note("R", "14 miles!", 520, 178, -5),
    M("sb:ma_sushi", "R", 64, 258, 260, -4), M("motif_aug_2", "R", 60, 212, 40, -10),
    M("motif_aug_3", "R", 470, 400, 140, 10), M("motif_aug_1", "R", 640, 470, 52, -14),
    M("sb:ag_hamptons", "R", 14, 526, 296, 0, "under"), note("R", "hamptons!", 64, 530, -6),
    M("ag_hat", "R", 478, 728, 250, -10), note("R", "Kacey!", 650, 902, -4), M("ag_toss", "R", 414, 800, 64, 0),
]
OVR = {"manual": ART, "head": "left:300px; top:62px", "fs": 16.5,
       "blocks": [("L", 366, "c262", 342), ("L", 50, "c490", 330), ("L", 374, "c684", 334), ("L", 50, "c868", 390),
                  ("R", 62, "c126", 314), ("R", 366, "c300", 360), ("R", 62, "c464", 330), ("R", 366, "c660", 360), ("R", 62, "c852", 350)]}

if __name__ == "__main__":
    build_variant("august", OVR, "august")
    print("wrote august")
