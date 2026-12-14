"""April spread: the month of chess club, so the page is the board. Words sit on the tinted squares, pictures on the plain ones,
each picture next to the day it belongs to.
usage (from niki-book/): python3 tools/month_april.py && node tools/render.js pages/april.html out/april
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


FILL = "width:348px; height:286px; object-fit:cover; border-radius:10px; object-position:"
ART = [
    M(PNG + "sb_ly_board.png", "L", 0, 0, 1536, 0, "under"), M(PNG + "sb_ly_board.png", "R", -768, 0, 1536, 0, "under"),
    # title square, under the blossom
    M("sb:ap_branch", "L", -14, -16, 330, 0, "under", flip=True),
    M("motif_apr_1", "L", 300, 180, 18), M("motif_apr_1", "L", 334, 226, 14), M("motif_apr_1", "L", 310, 262, 16),
    M(PNG + "sb_ap_drive.png", "L", 392, 336, 348, 0, css=FILL + "34% 50%"), note("L", "day trip to cold spring!", 520, 350, -3),
    M("ap_nightstand", "L", 120, 646, 156), note("L", "the water nightstand!", 222, 650, 4),
    M("motif_apr_1", "L", 78, 742, 20), M("motif_apr_1", "L", 62, 800, 15), M("motif_apr_3", "L", 310, 860, 44, 6),
    M("sb:ap_bridges", "R", 26, 76, 350, 0), M("jan_sneakers", "R", 268, 118, 44, -4), note("R", "two bridges", 64, 52, -3),
    M("ap_wedge", "R", 246, 246, 92, -8),
    M("apr_chess", "R", 448, 364, 250, 0), note("R", "chess club", 620, 350, 5),
    M("sb:ap_cape", "R", 28, 652, 344, 0), M("sb:ap_marg", "R", 288, 824, 84, 8), note("R", "cape cod", 64, 862, -4),
    M("motif_apr_2", "R", 208, 868, 34, 12),
]
OVR = {"manual": ART, "head": "left:84px; top:168px", "fs": 16.5, "css": ".month-head h1 { font-size: 104px; }",
       "blocks": [("L", 410, "c173", 298), ("L", 50, "c479", 310), ("L", 410, "c785", 298),
                  ("R", 414, "c173", 310), ("R", 62, "c479", 300), ("R", 414, "c785", 310)]}

if __name__ == "__main__":
    build_variant("april", OVR, "april")
    print("wrote april")
