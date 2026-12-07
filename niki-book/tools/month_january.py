"""January: one little world along the bottom of the spread, in the order it happened: a Mexican beach,
the snowy city, then West Palm Beach.
usage (from niki-book/): python3 tools/month_january.py && node tools/render.js pages/january.html out/january
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

WORLD = "../art/png/sb_jan_world3.png"
Y = 520
manual = [
    dict(src=WORLD, page="L", x=0, y=Y, w=1536),
    dict(src=WORLD, page="R", x=-768, y=Y, w=1536),
    # big things in front: a giant mitten drifting down the left margin, the Rummikub rack propped on the right
    dict(src="../art/png/sb_jan_mitten_string.png", page="L", x=46, y=-6, w=150, rot=4),
    dict(src="jan_rummikub", page="R", x=548, y=250, w=196, rot=7, cap="rummikub night", cx=590, cy=396, cr=-4),
    # the raccoon on the Mexican beach, face to face with the beach bag it wants (masked face, ringed tail)
    dict(src="jan_raccoon", page="L", x=566, y=Y + 306, w=86, rot=-3, z="over"),
    # the West Palm Beach run ends at the sneakers
    dict(src="jan_sneakers", page="R", x=690, y=Y + 360, w=62, rot=-8),
    dict(src="motif_jan_1", page="R", x=150, y=600, w=46, rot=18),
    dict(src="motif_jan_1", page="R", x=330, y=574, w=26, rot=-6),
    dict(src="motif_jan_3", page="R", x=430, y=640, w=24, rot=14),
    dict(src="motif_jan_1", page="R", x=60, y=700, w=20, rot=0),
    # snow and stars tumbling from the top corners, big to tiny
    dict(src="motif_jan_1", page="L", x=200, y=26, w=64, rot=12),
    dict(src="motif_jan_1", page="L", x=150, y=92, w=30, rot=-20),
    dict(src="motif_jan_1", page="L", x=236, y=128, w=20, rot=5),
    dict(src="motif_jan_3", page="L", x=660, y=60, w=44, rot=10),
    dict(src="motif_jan_1", page="R", x=640, y=34, w=80, rot=-8),
    dict(src="motif_jan_1", page="R", x=588, y=128, w=34, rot=24),
    dict(src="motif_jan_1", page="R", x=712, y=170, w=22, rot=0),
    dict(src="motif_jan_3", page="R", x=520, y=40, w=30, rot=-12),
]
BLANK = "../art/png/blank.png"
for page, cap, x, y, r in (("L", "ocean swim!", 262, Y + 236, -4), ("L", "mexico", 470, Y + 168, -3),
                           ("R", "wrong J! &darr;", 210, Y + 96, -3), ("R", "dinner party &darr;", 400, Y + 92, 4),
                           ("L", "the standoff", 628, Y + 296, -4), ("R", "west palm beach", 540, Y + 142, 3),
                           ("R", "WPB run", 520, Y + 344, -6)):
    manual.append(dict(src=BLANK, page=page, x=x, y=y, w=1, cap=cap, cx=x, cy=y, cr=r))
build_variant("january", dict(
    manual=manual,
    colL="left:300px; top:226px; width:420px; height:300px",
    colR="left:84px; top:96px; width:440px; height:490px",
    css=".note.world { font-size: 17px; } .note { font-size: 18px; }",
), "january")
print("wrote pages/january.html")
