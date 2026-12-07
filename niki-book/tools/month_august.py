"""August spread, hand-placed: a big sun in the corner, ice cream and the first Waymo by Aug 1, Cali paddling after her
ball beside her swim-and-fetch entries, the Seward Park boat, a Hamptons beach umbrella, a tossed cowboy hat,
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
    M("ag_waymo", "L", 10, 292, 150, -4, cap="first Waymo!", cx=62, cy=468, cr=-6),
    M("ag_icecream", "L", 172, 226, 92, 8),
    M("sb:ag_cali_paddle", "L", -14, 560, 304, 0, "under", cap="fetch!", cx=226, cy=566, cr=-8),
    M("ag_trail14", "L", 552, 118, 180, -6, "under"),
    M("jan_sneakers", "L", 520, 120, 54, -10, cap="14 miles!", cx=598, cy=104, cr=-6),
    M("motif_aug_1", "L", 590, 34, 40, -14),
    M("motif_aug_2", "L", 200, 880, 40, 12),
    M("motif_aug_1", "L", 690, 870, 40, 16),
]
RIGHT = [
    M("ag_boat", "R", 532, -14, 250, 4, "under"),
    M("motif_aug_2", "R", 560, 300, 40, -10),
    M("motif_aug_3", "R", 680, 250, 44, 10),
    M("sb:ag_hamptons", "R", 536, 470, 236, 0, "under", cap="hamptons!", cx=600, cy=466, cr=-6),
    M("ag_toss", "R", 508, 790, 56, 0),
    M("ag_hat", "R", 566, 740, 186, -14, cap="Kacey!", cx=650, cy=916, cr=-4),
    M("ag_trail16", "R", 150, 870, 250, -3, "under"),
    M("jan_sneakers", "R", 214, 888, 50, -6, cap="16 miles!", cx=402, cy=884, cr=-6),
    M("motif_aug_1", "R", 700, 690, 34, -12),
]
build_variant("august", {"manual": LEFT + RIGHT, "nmotifs": {"L": 0, "R": 0}}, "august")
