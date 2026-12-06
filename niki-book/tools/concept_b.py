"""Concept B for the January spread: drawings that play with the text and the page itself.

usage (from niki-book/): python3 tools/concept_b.py && node tools/render.js pages/concept_b.html out/concept_b
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

M = lambda src, page, x, y, w, rot=0, z="over", **kw: dict(src=src, page=page, x=x, y=y, w=w, rot=rot, z=z, **kw)

LEFT = [
    M("cb_garland", "L", 300, 12, 540, 0, "under"),                 # lights strung off the top of the title
    M("motif_jan_3", "L", 292, 58, 44, -14),                         # a star perched on the J
    M("cb_swimmer", "L", 528, 234, 146, -3),                         # bobbing beside "Swimming in the ocean"
    M("cb_raccoon_m", "L", -170, 560, 420, 9, "under",               # peeking in from the page edge
      cap="the standoff", cx=196, cy=552, cr=-6),
    M("sb:fill_jan_l", "L", 330, 630, 360, 2, "under"),              # the Sunday dinner party
    M("cb_bigflake", "L", 560, 700, 340, 14, "under"),               # one giant snowflake off the corner
    M("motif_jan_1", "L", 250, 380, 26, 10), M("motif_jan_1", "L", 700, 330, 34, -20),
    M("motif_jan_1", "L", 30, 120, 58, 6), M("motif_jan_1", "L", 150, 60, 30, 30),
    M("motif_jan_1", "L", 210, 220, 20, 0), M("motif_jan_2", "L", 104, 300, 64, -16),
]
RIGHT = [
    M("jan_jtrain", "R", 476, 6, 560, -4, "under", cap="wrong J!", cx=568, cy=436, cr=-5),   # off the edge
    M("cb_tile_7", "R", 430, 64, 64, 16), M("cb_tile_8", "R", 18, 96, 50, -18), M("cb_tile_joker", "R", 34, 176, 44, 24),
    M("cb_tile_9", "R", 10, 246, 36, -10),
    M("jan_rummikub", "R", 478, 700, 270, 5, "under"),               # the rack, with tiles tumbling out of it
    M("cb_tile_11", "R", 560, 560, 54, -22), M("cb_tile_8", "R", 660, 610, 42, 30), M("cb_tile_joker", "R", 610, 500, 34, -8),
    M("../art/png/sb_cb_trail_r.png", "R", 0, 0, 768, 0, "under"),   # the run
    M("jan_sneakers", "R", 296, 452, 84, -10),
    M("sb:fill_jan_r", "R", 70, 598, 330, -2, "under"),              # down to Palm Beach
    M("motif_jan_3", "R", 400, 560, 30, 12), M("motif_jan_1", "R", 440, 880, 36, 0), M("motif_jan_3", "R", 26, 900, 40, -10),
]

if __name__ == "__main__":
    build_variant("january", {"manual": LEFT + RIGHT}, "concept_b")
    print("wrote concept_b")
