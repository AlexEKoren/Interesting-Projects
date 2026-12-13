"""September spread (the birthday month): a centrepiece on each page with the words down both sides: the balloons, tied to
Fire Island, and the clocktower at midnight, under one long birthday banner.
usage (from niki-book/): python3 tools/month_september.py && node tools/render.js pages/september.html out/september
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
    M(PNG + "sb_sepm_bunting.png", "L", 0, 0, 1536, 0, "under"), M(PNG + "sb_sepm_bunting.png", "R", -768, 0, 1536, 0, "under"),
    M("sepm_fireisland", "L", 200, 628, 350, 0, "under", css="-webkit-mask-image:linear-gradient(to right, transparent, #000 22%)"), M("sepm_balloons", "L", 248, 172, 272, 0), note("L", "fire island", 286, 664, -5),
    M("sepm_honey", "L", 82, 424, 92, -6), M("sep_umbrella_hi", "L", 40, 790, 170, -3), M("motif_sep_2", "L", 620, 452, 54, 14),
    M("motif_sep_1", "L", 636, 800, 52, 10),
    M("sepm_tower", "R", 186, 196, 396, 0, "under"), note("R", "blood on the clocktower", 300, 916, -3),
    M("sep_cake_hi", "R", 30, 350, 206, -3), M("sepm_tuna", "R", 80, 832, 100, -8),
    M("sep_ring_hi", "R", 590, 424, 116, 5), M("jan_sneakers", "R", 600, 800, 104, -8), note("R", "birthday-week miles", 580, 876, -4),
    M("sepm_balloon", "R", 496, 118, 44, 10),
]
OVR = {"manual": ART, "head": "left:226px; top:106px", "fs": 15.5,
       "css": ".block .date { letter-spacing: .12em; white-space: nowrap; } .block .date .dow { letter-spacing: .1em; }",
       "blocks": [("L", 30, 226, 212), ("L", 30, 536, 206), ("L", 546, 226, 206), ("L", 568, 560, 190),
                  ("R", 30, 116, 214), ("R", 30, 600, 206), ("R", 560, 180, 194), ("R", 544, 580, 192)]}

if __name__ == "__main__":
    build_variant("september", OVR, "september")
    print("wrote september")
