"""August spread, hand-placed: a big sun in the corner, ice cream, the first Waymo riding a dotted route off the page,
Cali swimming off the right edge with her ball bouncing toward the text, the Seward Park boat, a tossed cowboy hat,
and the running thread (14 and 16 mile trails with finish flags).

usage (from niki-book/): python3 tools/month_august.py && node tools/render.js pages/august.html out/august
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

M = lambda src, page, x, y, w, rot=0, z="over", **kw: dict(src=src, page=page, x=x, y=y, w=w, rot=rot, z=z, **kw)  # noqa: E731

LEFT = [
    M("ag_sun", "L", -110, -110, 340, -8, "under"),
    M("ag_icecream", "L", 160, 226, 96, 8),
    M("../art/png/sb_ag_route.png", "L", 30, 470, 240, 0, "under", cap="first Waymo!", cx=74, cy=528, cr=-8),
    M("ag_waymo", "L", 20, 758, 220, -3),
    M("ag_trail14", "L", 552, 118, 180, -6, "under"),
    M("jan_sneakers", "L", 520, 120, 54, -10, cap="14 miles!", cx=598, cy=104, cr=-6),
    M("motif_aug_1", "L", 590, 34, 40, -14),
    M("motif_aug_2", "L", 220, 580, 40, 12),
    M("motif_aug_1", "L", 690, 870, 40, 16),
]
RIGHT = [
    M("ag_boat", "R", 532, -14, 250, 4, "under"),
    M("motif_aug_2", "R", 540, 250, 40, -10),
    M("sb:cali_swim", "R", 500, 340, 320, 0, "under"),
    M("ag_bounce", "R", 362, 556, 220, -4, "under"),
    M("ag_toss", "R", 512, 756, 56, 0),
    M("ag_hat", "R", 566, 696, 196, -14, cap="Kacey!", cx=650, cy=886, cr=-4),
    M("ag_trail16", "R", 150, 870, 250, -3, "under"),
    M("jan_sneakers", "R", 214, 888, 50, -6, cap="16 miles!", cx=402, cy=884, cr=-6),
    M("motif_aug_3", "R", 690, 230, 44, 10),
    M("motif_aug_1", "R", 640, 910, 40, -12),
]
build_variant("august", {"manual": LEFT + RIGHT, "nmotifs": {"L": 0, "R": 0}}, "august")
