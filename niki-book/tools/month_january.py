"""January: one side beach, one side cold. The left page is all sun and sand, the right page is the snowy city,
and a little plane over the snow is already on its way back to the beach.
usage (from niki-book/): python3 tools/month_january.py && node tools/render.js pages/january.html out/january
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

Y = 520
FLAKE, STAR = "motif_jan_1", "motif_jan_3"
PNG = "../art/png/"
manual = [
    # --- the beach page ---
    dict(src=PNG + "sb_jan_beach.png", page="L", x=0, y=Y, w=768),
    dict(src=PNG + "sb_jan_palm.png", page="L", x=-96, y=196, w=270, z="over"),
    # the raccoon, face to face with the beach bag it wants
    dict(src="jan_raccoon", page="L", x=206, y=Y + 314, w=86, rot=-3, z="over"),
    # the run along the sand ends at the sneakers
    dict(src="jan_sneakers", page="L", x=656, y=Y + 358, w=66, rot=-8, z="over"),
    # --- the cold page ---
    dict(src=PNG + "sb_jan_winter.png", page="R", x=0, y=Y, w=768),
    dict(src=PNG + "sb_jan_plane.png", page="R", x=30, y=478, w=560, z="over"),
    dict(src=PNG + "sb_jan_mitten_string.png", page="R", x=636, y=-6, w=104, rot=4),
    dict(src="jan_rummikub", page="R", x=548, y=282, w=196, rot=7, cap="rummikub night", cx=590, cy=428, cr=-4),
    dict(src=FLAKE, page="R", x=556, y=30, w=64, rot=-8),
    dict(src=FLAKE, page="R", x=600, y=120, w=30, rot=24),
    dict(src=FLAKE, page="R", x=546, y=190, w=40, rot=10),
    dict(src=FLAKE, page="R", x=30, y=40, w=34, rot=12),
    dict(src=FLAKE, page="R", x=26, y=300, w=26, rot=-14),
    dict(src=FLAKE, page="R", x=690, y=500, w=44, rot=18),
    dict(src=STAR, page="R", x=470, y=40, w=30, rot=-12),
]
BLANK = PNG + "blank.png"
for page, cap, x, y, r in (("L", "west palm beach", 572, Y + 160, -3), ("L", "ocean swim!", 296, Y + 216, -4), ("L", "mexico", 106, Y + 220, 3),
                           ("L", "the standoff", 210, Y + 288, -4), ("L", "WPB run", 420, Y + 352, -4),
                           ("R", "back to west palm!", 372, 474, -3), ("R", "wrong J! &darr;", 200, Y + 122, -3),
                           ("R", "dinner party &darr;", 452, Y + 106, 3)):
    manual.append(dict(src=BLANK, page=page, x=x, y=y, w=1, cap=cap, cx=x, cy=y, cr=r))
build_variant("january", dict(
    manual=manual,
    colL="left:300px; top:226px; width:420px; height:300px",
    colR="left:84px; top:96px; width:440px; height:490px",
    css=".note.world { font-size: 17px; } .note { font-size: 18px; }",
), "january")
print("wrote pages/january.html")
