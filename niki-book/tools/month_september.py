"""September spread: the birthday month.

usage (from niki-book/): python3 tools/month_september.py && node tools/render.js pages/september.html out/september
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

M = lambda src, page, x, y, w, rot=0, z="over", **kw: dict(src=src, page=page, x=x, y=y, w=w, rot=rot, z=z, **kw)
PNG = "../art/png/"

LEFT = [
    M(PNG + "sb_sepm_confetti_l.png", "L", 0, 0, 768, 0, "under"),
    M(PNG + "sb_sepm_bunting.png", "L", 0, 0, 1536, 0, "under"),
    M("sepm_balloons", "L", 18, 150, 250, -3),
    M("sepm_fireisland", "L", -16, 626, 322, 0, "under", cap="fire island", cx=60, cy=664, cr=-6),
    M("sep_umbrella_hi", "L", 640, 140, 96, 6),
    M("sepm_honey", "L", 652, 292, 62, -6),
    M("motif_sep_2", "L", 248, 520, 34, 18),
]
RIGHT = [
    M(PNG + "sb_sepm_confetti_r.png", "R", 0, 0, 768, 0, "under"),
    M(PNG + "sb_sepm_bunting.png", "R", -768, 0, 1536, 0, "under"),
    M("sep_cake_hi", "R", 524, 112, 236, 3),
    M("sepm_tower", "R", 536, 360, 236, 0, "under", cap="blood on the clocktower", cx=572, cy=804, cr=-4),
    M("sepm_tuna", "R", 450, 330, 66, -12),
    M("sep_ring_hi", "R", 470, 560, 56, 8),
    M(PNG + "sb_sepm_trail.png", "R", 0, 0, 768, 0, "under"),
    M("jan_sneakers", "R", 500, 826, 74, -8, cap="birthday-week miles", cx=360, cy=916, cr=-3),
    M("sepm_balloon", "R", 708, 846, 54, 8),
    M("motif_sep_1", "R", 92, 870, 40, -10), M("motif_sep_3", "R", 718, 600, 34, -12),
]

OVR = {"manual": LEFT + RIGHT, "head": "left:300px; top:118px",
       "colL": "left:300px; top:258px; width:404px; height:640px",
       "colR": "left:84px; top:128px; width:436px; height:770px"}

if __name__ == "__main__":
    build_variant("september", OVR, "september")
    print("wrote september")
