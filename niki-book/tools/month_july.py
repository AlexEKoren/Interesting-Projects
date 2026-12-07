"""July spread: fireworks around the title, a river winding down the margin with inner tubes, a big lavender
bouquet spilling in from the corner, a film strip unspooling from a reel along the bottom of the right page.

usage (from niki-book/): python3 art/month_july.py && python3 tools/month_july.py && node tools/render.js pages/july.html out/july
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

M = lambda src, page, x, y, w, rot=0, z="over", **kw: dict(src=src, page=page, x=x, y=y, w=w, rot=rot, z=z, **kw)

LEFT = [
    M("jy_lavender", "L", -96, -140, 330, 140, "under"),                 # bouquet spilling in from the top corner
    M("jy_fireworks", "L", 440, 4, 300, 0, "under"),                       # going off beside the title
    M("../art/png/sb_jy_river.png", "L", 0, 300, 290, 0, "under"),         # the Delaware, winding down the margin
    M("motif_jul_1", "L", 244, 300, 46, -12),                              # a sparkler by July 3/4
    M("motif_jul_1", "L", 262, 470, 30, 18),
    M("motif_jul_2", "L", 268, 640, 26, -8),
]
RIGHT = [
    M("jy_burst_small", "R", 600, 6, 150, 0, "under"),
    M("jy_trail", "R", 548, 132, 190, -4, "under"),                       # long run tomorrow
    M("jan_sneakers", "R", 676, 104, 62, -8, cap="long run!", cx=612, cy=196, cr=-4),
    M("jul_wine", "R", 552, 258, 200, 4, "under"),                         # Napa terrace
    M("../art/png/sb_jy_film.png", "R", 0, 470, 768, 0, "under",          # reel + film unspooling
      cap="70mm!", cx=560, cy=700, cr=-8),
    M("jul_burrito", "R", 548, 832, 82, -6, cap="legendary!", cx=536, cy=800, cr=-6),
    M("motif_jul_3", "R", 676, 446, 30, 14),
    M("motif_jul_2", "R", 530, 230, 22, 10),
    M("motif_jul_1", "R", 548, 420, 34, -20),
]

if __name__ == "__main__":
    build_variant("july", {"manual": LEFT + RIGHT, "nmotifs": {"L": 0, "R": 0}}, "july")
    print("wrote july")
