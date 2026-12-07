"""March spread: the month as a travel map (Ghent -> a New York rooftop -> Seattle -> Santa Barbara).
Run from niki-book/:  python3 art/month_march.py && python3 tools/month_march.py && node tools/render.js pages/march.html out/march
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

MAP = "../art/png/sb_ma_map.png"
R = 768   # spread x -> right-page x
M = lambda src, page, x, y, w, rot=0, z="over", **kw: dict(src=src, page=page, x=x, y=y, w=w, rot=rot, z=z, **kw)

LEFT = [
    M(MAP, "L", 0, 0, 1536, 0, "under"),
    M("../art/png/sb_ma_ghent.png", "L", 6, 300, 280, 0, cap="ghent", cx=24, cy=272, cr=-5),
    M("feb_horse", "L", 150, 560, 96, -3, cap="a peppermint for the horse", cx=60, cy=664, cr=-4),
    M("mar_sketchbook", "L", 26, 694, 104, -8),
    M("sb:fill_mar_l", "L", 340, 612, 380, 1.5, "under", cap="dancing on the roof", cx=560, cy=900, cr=-3),
    M("../art/png/sb_ma_sushi.png", "L", 10, 818, 262, -4, cap="sushi boat omakase!", cx=76, cy=932, cr=-3),
    M("jan_sneakers", "L", 620, 150, 60, -8, cap="half marathon!", cx=560, cy=196, cr=-4),
    M("motif_mar_3", "L", 234, 172, 30, 12), M("motif_mar_1", "L", 214, 236, 26, -10),
    M("motif_mar_2", "L", 722, 520, 22, 0),
]
RIGHT = [
    M(MAP, "R", -R, 0, 1536, 0, "under", cap="business class!", cx=1150 - R, cy=40, cr=-2),
    M("ma_plane", "R", 1004 - R, -2, 120, -6),
    M("../art/png/sb_ma_market.png", "R", 548, 214, 128, -2, cap="seattle", cx=560, cy=186, cr=-4),
    M("../art/png/sb_ma_needle.png", "R", 690, 186, 56, 0),
    M("ma_cali", "R", 1394 - R, 346, 116, 0, cap="hi, Cali!", cx=1330 - R, cy=430, cr=4),
    M("mar_spa", "R", 1324 - R, 500, 124, 4),
    M("sb:fill_mar_r", "R", 840 - R, 712, 440, -1.5, "under", cap="santa barbara", cx=1300 - R, cy=800, cr=-6),
    M("../art/png/sb_ma_tacos.png", "R", 372, 866, 112, 4),
    M("motif_mar_1", "R", 1500 - R, 560, 26, 10), M("motif_mar_3", "R", 1310 - R, 650, 30, -14),
    M("motif_mar_2", "R", 1490 - R, 760, 22, 0),
]

if __name__ == "__main__":
    build_variant("march", {"manual": LEFT + RIGHT}, "march")
    print("wrote pages/march.html")
