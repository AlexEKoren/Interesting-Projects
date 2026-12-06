"""Concept D mockup ("one big moment"): the January spread with one giant painting and tiny spot drawings.
usage: python3 tools/concept_d.py && node tools/render.js pages/concept_d.html out/concept_d
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

M = [
    # left page: the whole day as one painting, the raccoon eyeing the snacks
    dict(src="../art/png/sb_cd_big.png", page="L", x=0, y=0, w=768, z="under"),
    dict(src="jan_raccoon", page="L", x=492, y=724, w=150, rot=-3, z="over",
         cap="the standoff", cx=520, cy=906, cr=-3),
]
TRAIN_Y = 822  # wheels resting on the rails
# right page: tiny spot drawings at very different sizes, tucked around the entries
SPOTS = [
    dict(src="motif_jan_1", page="R", x=626, y=34, w=58, rot=12),
    dict(src="motif_jan_1", page="R", x=704, y=96, w=30, rot=-20),
    dict(src="motif_jan_1", page="R", x=592, y=118, w=20, rot=30),
    dict(src="motif_jan_1", page="R", x=712, y=22, w=16, rot=5),
    dict(src="motif_jan_1", page="R", x=60, y=500, w=22, rot=-12),
    dict(src="motif_jan_2", page="R", x=58, y=58, w=46, rot=-18),
    dict(src="motif_jan_3", page="R", x=92, y=128, w=22, rot=14),
    dict(src="cd_matcha", page="R", x=376, y=344, w=44, rot=6),
    dict(src="cd_tile_7", page="R", x=648, y=470, w=40, rot=-14),
    dict(src="cd_tile_11", page="R", x=704, y=528, w=30, rot=19),
    dict(src="cd_tile_joker", page="R", x=652, y=556, w=52, rot=8),
    dict(src="cd_trail", page="R", x=292, y=848, w=180, rot=-2),
    dict(src="jan_sneakers", page="R", x=482, y=846, w=62, rot=-6),
    dict(src="cd_track", page="R", x=300, y=912, w=520),
    dict(src="jan_jtrain", page="R", x=596, y=TRAIN_Y, w=170, rot=0),
]
CAPS = [dict(src="motif_jan_3", page="R", x=-100, y=0, w=1, cap="&larr; that day!", cx=36, cy=214, cr=-6)]

if __name__ == "__main__":
    build_variant("january", dict(
        split=0, manual=M + SPOTS + CAPS,
        colL="left:0; top:0; width:10px; height:0px",
        colR="left:150px; top:170px; width:470px; height:700px",
        head="left:58px; top:72px",
        css=(".month-head h1 { font-size: 134px; } .col, .month-head { z-index: auto; } "
             ".page { isolation: isolate; } .art.under { z-index: -1; }"),
    ), "concept_d")
    print("wrote concept_d")
