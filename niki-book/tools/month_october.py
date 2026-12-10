"""October spread: the taper month. A countdown trail (November's red-orange dots) runs from "27 days to go" down
the left margin to the final long run and its sammich, across the bottom, up and around the right margin and off
the page toward the start line, while a pasta ribbon winds through the month's food: the moldy rooftop tortilla,
cooking club, and the pasta made at the quarterly event. A few leaves blow through.

usage (from niki-book/): python3 tools/month_october.py && node tools/render.js pages/october.html out/october
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

M = lambda src, page, x, y, w, rot=0, z="over", **kw: dict(src=src, page=page, x=x, y=y, w=w, rot=rot, z=z, **kw)  # noqa: E731
PNG = "../art/png/"
BLANK = PNG + "blank.png"


def note(page, text, x, y, r=-3):
    return M(BLANK, page, x, y, 1, 0, cap=text, cx=x, cy=y, cr=r)


LEFT = [
    M(PNG + "sb_oct_map.png", "L", 0, 0, 1536, 0, "under"),
    M("jan_sneakers", "L", 326, 858, 60, -6),
    M("oct_sandwich_hi", "L", 520, 826, 140, 4),
    note("L", "27 days to go!", 150, 178, -5),
    note("L", "moldy tortilla!", 34, 280, -4),
    note("L", "cooking club", 86, 714, -3),
    note("L", "19 days &middot; final long run + a sammich", 300, 928, -2),
]
RIGHT = [
    M(PNG + "sb_oct_map.png", "R", -768, 0, 1536, 0, "under"),
    note("R", "10 days", 560, 22, -4),
    note("R", "good time country buffet", 516, 226, -3),
    note("R", "stay well!", 612, 392, -4),
    note("R", "5 days", 636, 262, -4),
    note("R", "3 days", 636, 466, -4),
    note("R", "nov 1 &middot; to the start line &rarr;", 520, 600, -4),
    note("R", "pasta night!", 200, 884, -3),
]

OVR = {"manual": LEFT + RIGHT}

if __name__ == "__main__":
    build_variant("october", OVR, "october")
    print("wrote october")
