"""July spread: a James Taylor lawn concert (with a fizzled firework) in the left margin, fireworks by the title, lavender
by the lavender-picking day, friends tubing on the Delaware, a big Napa terrace at sunset, and a film strip unspooling
from a reel along the bottom of the right page.

usage (from niki-book/): python3 art/month_july.py && python3 tools/month_july.py && node tools/render.js pages/july.html out/july
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

M = lambda src, page, x, y, w, rot=0, z="over", **kw: dict(src=src, page=page, x=x, y=y, w=w, rot=rot, z=z, **kw)

LEFT = [
    M("sb:jy_concert", "L", 0, 18, 296, 0, "under",                       # James Taylor on the lawn, by July 3/4
      cap="fizzle…", cx=232, cy=112, cr=-8),
    M("jy_fireworks", "L", 440, 4, 300, 0, "under"),                       # going off beside the title
    M("jy_lavender", "L", -64, 640, 280, 16, "under",                      # picking lavender, by July 11
      cap="picking lavender", cx=170, cy=632, cr=-6),
    M("motif_jul_2", "L", 262, 760, 24, -8),
]
RIGHT = [
    M("jy_burst_small", "R", 600, 6, 150, 0, "under"),
    M("jy_trail", "R", 452, 104, 176, -4, "under"),                       # long run tomorrow
    M("jan_sneakers", "R", 622, 86, 56, -8, cap="long run!", cx=520, cy=96, cr=-4),
    M("sb:jy_tubing", "R", 540, 184, 232, 0, "under",                     # tubing on the Delaware, by July 26
      cap="delaware!", cx=600, cy=184, cr=-6),
    M("sb:jy_napa", "R", 528, 322, 250, 0, "under",                       # a night in Napa, by July 28-30
      cap="napa nights", cx=560, cy=596, cr=-6),
    M("../art/png/sb_jy_film.png", "R", 0, 470, 768, 0, "under",          # reel + film unspooling, by July 31
      cap="70mm!", cx=506, cy=720, cr=-8),
    M("jul_burrito", "R", 548, 832, 82, -6, cap="legendary!", cx=536, cy=804, cr=-6),
]

if __name__ == "__main__":
    build_variant("july", {"manual": LEFT + RIGHT, "nmotifs": {"L": 0, "R": 0}}, "july")
    print("wrote july")
