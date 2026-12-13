"""October spread: one long noodle, from the twirl by the title, winding down between the entries on both pages and off the
edge toward the marathon. The month's food sits in its bends.
usage (from niki-book/): python3 tools/month_october.py && node tools/render.js pages/october.html out/october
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
    M(PNG + "sb_ly_noodle.png", "L", 0, 0, 1536, 0, "under"), M(PNG + "sb_ly_noodle.png", "R", -768, 0, 1536, 0, "under"),
    M(PNG + "sb_ly_tortilla.png", "L", 470, 236, 210, 4), note("L", "moldy tortilla!", 500, 206, -4),
    M("oct_pumpkin", "L", 570, 440, 140, 0),
    M(PNG + "sb_ly_pot.png", "L", 418, 648, 150, 0), M("oct_sandwich_hi", "L", 566, 724, 122, 4), note("L", "cooking club", 440, 816, -4),
    note("L", "27 days to go!", 300, 340, -2), note("L", "19 days", 300, 600, 2), note("R", "10 days", 260, 326, -2), note("R", "5 days", 350, 652, 2),
    M(PNG + "sb_ly_buffet.png", "R", 506, 120, 176, 0), note("R", "good time country buffet", 490, 290, -3),
    M(PNG + "sb_ly_well.png", "R", 92, 436, 230, 0), M(PNG + "sb_ly_pin.png", "R", 150, 540, 130, -6), note("R", "pasta night!", 130, 408, -5),
    M("octm_house", "R", 440, 676, 236, 0), M("oct_keys", "R", 446, 838, 56, -10),
    M("jan_sneakers", "R", 540, 852, 80, -6), note("R", "nov 1 &middot; to the start line &rarr;", 452, 922, -2),
]
OVR = {"manual": ART, "head": "left:56px; top:70px", "fs": 17,
       "blocks": [("L", 56, 190, 390), ("L", 120, "c508", 420), ("L", 56, "c764", 350),
                  ("R", 56, 110, 410), ("R", 330, "c494", 370), ("R", 56, "c772", 360)]}

if __name__ == "__main__":
    build_variant("october", OVR, "october")
    print("wrote october")
