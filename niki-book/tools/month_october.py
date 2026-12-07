"""October spread: the moving month.

usage (from niki-book/): python3 tools/month_october.py && node tools/render.js pages/october.html out/october
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

M = lambda src, page, x, y, w, rot=0, z="over", **kw: dict(src=src, page=page, x=x, y=y, w=w, rot=rot, z=z, **kw)
PNG = "../art/png/"

LEFT = [
    M(PNG + "sb_octm_leaves_l.png", "L", 0, 0, 768, 0, "under"),
    M(PNG + "sb_octm_trail.png", "L", 0, 0, 768, 0, "under"),
    M("jan_sneakers", "L", 424, 852, 70, -6),
    M("oct_sandwich_hi", "L", 520, 820, 150, 4, cap="final long run + a sammich", cx=380, cy=918, cr=-2),
    M("motif_oct_3", "L", 690, 880, 40, 8),
]
RIGHT = [
    M(PNG + "sb_octm_leaves_r.png", "R", 0, 0, 768, 0, "under"),
    M("octm_keys", "R", 610, -14, 96, 3),
    M("octm_house", "R", 64, 520, 640, 0, "under"),
    M("motif_oct_2", "R", 700, 440, 30, -14),
]

OVR = {"manual": LEFT + RIGHT}

if __name__ == "__main__":
    build_variant("october", OVR, "october")
    print("wrote october")
