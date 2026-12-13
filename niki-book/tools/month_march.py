"""March spread: the month as a travel map, with the road wandering between the stops and the words in among them:
the farm, a New York rooftop, over the top to Seattle, then down the coast to Santa Barbara.
usage (from niki-book/): python3 tools/month_march.py && node tools/render.js pages/march.html out/march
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
    M(PNG + "sb_ma_map.png", "L", 0, 0, 1536, 0, "under"), M(PNG + "sb_ma_map.png", "R", -768, 0, 1536, 0, "under"),
    M("sb:ma_ghent", "L", 392, 36, 358, 0), note("L", "ghent", 700, 344, -4),
    M("feb_horse", "L", 590, 350, 124, -3), note("L", "a peppermint for the horse", 530, 460, -3),
    M("sb:fill_mar_l", "L", 10, 500, 400, 1, "under"), note("L", "dancing on the roof", 60, 792, -3),
    M("jan_sneakers", "L", 598, 738, 70, -8), note("L", "half marathon!", 436, 712, -5),
    M("sb:ma_sushi", "L", 130, 808, 300, -3), note("L", "sushi boat omakase!", 480, 906, -3),
    M("motif_mar_3", "L", 60, 392, 34, 12),
    M("ma_plane", "R", 226, -4, 128, -5), note("R", "business class!", 400, 48, -2),
    M("mar_sketchbook", "R", 368, 104, 140, -6),
    M("mar_spa", "R", 372, 260, 120, 4), M("sb:ma_market", "R", 500, 214, 176, -2), M("sb:ma_needle", "R", 690, 188, 66, 0),
    note("R", "seattle", 590, 186, -4),
    M("sb:ma_cali", "R", 56, 434, 222, 0, flip=True), note("R", "hi, Cali!", 250, 418, -6),
    M("sb:fill_mar_r", "R", 296, 700, 464, -1, "under"), note("R", "santa barbara", 560, 920, -3),
    M("sb:ma_tacos", "R", 90, 836, 150, 4),
    M("motif_mar_1", "R", 690, 480, 34, 8), M("motif_mar_1", "R", 656, 500, 26, -10),
]
OVR = {"manual": ART, "head": "left:50px; top:64px", "fs": 17,
       "blocks": [("L", 50, 184, 326), ("L", 436, 536, 310), ("R", 84, 106, 280), ("R", 64, 272, 300), ("R", 316, 466, 340), ("R", 64, 664, 236)]}

if __name__ == "__main__":
    build_variant("march", OVR, "march")
    print("wrote march")
