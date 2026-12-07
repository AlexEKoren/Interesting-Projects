"""February: one big moment. The northern lights fill the top of the left page; the entries flow under it and
across the right page, with little spot drawings tucked around them.
usage: python3 tools/month_february.py && node tools/render.js pages/february.html out/february
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

BLANK = "../art/png/blank.png"

SKY = [dict(src="sb:feb_sky", page="L", x=0, y=0, w=768, z="under")]

# left page: sparkles drifting down out of the sky; a horse wandering in to say hi next to its entry
LEFT = [
    dict(src="motif_feb_3", page="L", x=30, y=640, w=34, rot=-10),
    dict(src="motif_feb_3", page="L", x=64, y=716, w=18, rot=20),
    dict(src="feb_horse", page="L", x=624, y=836, w=108, rot=0),
    dict(src="motif_feb_1", page="L", x=680, y=800, w=22, rot=12),
]

# right page: spot drawings at very different sizes, each by its own entry, some running off the page edges
RIGHT = [
    dict(src="feb_jeans", page="R", x=640, y=70, w=150, rot=24),          # flying off the top-right edge
    dict(src="motif_feb_2", page="R", x=636, y=276, w=64, rot=12),        # valentine's
    dict(src="motif_feb_1", page="R", x=704, y=250, w=20, rot=-10),
    dict(src="feb_notes", page="R", x=600, y=430, w=104, rot=-6),         # austin music
    dict(src="feb_snowcloud", page="R", x=586, y=560, w=150, rot=-4),     # the storm that cut it short
    dict(src="feb_slide", page="R", x=320, y=744, w=240, rot=-1),
    dict(src="feb_curling", page="R", x=548, y=700, w=92, rot=0),
    dict(src="feb_cheesecake", page="R", x=560, y=814, w=126, rot=-6),
    dict(src="motif_feb_1", page="R", x=704, y=900, w=34, rot=-14),
    dict(src="motif_feb_1", page="R", x=40, y=30, w=22, rot=10),
    # the running thread
    dict(src="cd_trail", page="R", x=150, y=904, w=200, rot=-2),
    dict(src="jan_sneakers", page="R", x=354, y=892, w=52, rot=-6),
]

CAPS = []

if __name__ == "__main__":
    build_variant("february", dict(
        manual=SKY + LEFT + RIGHT + CAPS,
        colL="left:120px; top:626px; width:500px; height:300px",
        colR="left:84px; top:70px; width:470px; height:820px",
        head="left:52px; top:38px",
        css=(".month-head h1 { font-size: 120px; color: #fff3d6; text-shadow: 0 2px 10px rgba(20,30,70,.45); } "
             ".col, .month-head { z-index: auto; }"),
    ), "february")
    print("wrote february")
