"""Layout concept C (the month as a map): January laid over one map painting that spans both pages.
Run from niki-book/:  python3 tools/concept_c.py && node tools/render.js pages/concept_c.html out/concept_c
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

MAP = "../art/png/sb_concept_c_map.png"
R = 768  # spread x -> right-page x


def spec():
    return [
        dict(src=MAP, page="L", x=0, y=0, w=1536, z="under", cap="you are here", cx=600, cy=136, cr=-4),
        dict(src=MAP, page="R", x=-R, y=0, w=1536, z="under"),
        dict(src="jan_raccoon", page="L", x=150, y=262, w=78, rot=-4, cap="here be raccoons", cx=22, cy=222, cr=-6),
        dict(src="../art/png/sb_fill_jan_l.png", page="L", x=344, y=606, w=356, rot=-1.5, cap="m&eacute;xico", cx=34, cy=672, cr=-12),
        dict(src="jan_jtrain", page="R", x=940 - R, y=716, w=148, rot=-2, cap="new york", cx=1100 - R, cy=548, cr=-3),
        dict(src="jan_rummikub", page="R", x=1338 - R, y=110, w=150, rot=5),
        dict(src="../art/png/sb_fill_jan_r.png", page="R", x=1178 - R, y=560, w=296, rot=1.5, cap="palm beach", cx=1196 - R, cy=528, cr=-5),
        dict(src="jan_sneakers", page="R", x=1240 - R, y=858, w=66, rot=-10, cap="on to February!", cx=1300 - R, cy=916, cr=-3),
    ]


if __name__ == "__main__":
    build_variant("january", {"manual": spec()}, "concept_c")
    print("wrote pages/concept_c.html")
