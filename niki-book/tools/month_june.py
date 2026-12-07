"""June spread (the Cali month): string lights draped over both pages, Cali big with hearts floating up the
margin, a tennis ball bouncing across the gutter, presents and pickles tucked at the edges, and the long run
that ends at the froyo.
usage (from niki-book/): python3 tools/month_june.py && node tools/render.js pages/june.html out/june
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

M = lambda src, page, x, y, w, rot=0, z="over", **kw: dict(src=src, page=page, x=x, y=y, w=w, rot=rot, z=z, **kw)
P = lambda k: f"../art/png/sb_{k}.png"

LEFT = [
    M("jm_hearts", "L", 40, -20, 230, 0, "under"),                     # hearts floating up from Cali
    M("sb:cali_kiss", "L", -64, 600, 360, -2, "under", cap="kisses for Cali!", cx=150, cy=930, cr=-4),
    M(P("jm_lights_l"), "L", 0, 0, 768),                              # wedding lights, continuing onto the right page
    M("jm_racket", "L", 540, 70, 150, 40),
    M(P("jm_bounce_l"), "L", 0, 0, 768, 0, "under"),
    M("jun_froyo", "L", 690, 626, 58, 4),                             # froyo after the long run
    M(P("jm_boat"), "L", 210, 820, 768, 0, "under", cap="boat day!", cx=440, cy=898, cr=-4),
    M("motif_jun_3", "L", 466, 118, 36, -8), M("motif_jun_3", "L", 20, 120, 28, 10),
    M("motif_jun_1", "L", 660, 552, 36, 12),
]
RIGHT = [
    M(P("jm_lights_r"), "R", 0, 0, 768),
    M(P("jm_bounce_r"), "R", 0, 0, 768, 0, "under"),
    M("jun_pickles", "R", 560, 150, 136, 4),
    M("jm_sunset", "R", 530, 356, 222, -2),                           # the wedding at sunset
    M("jm_party", "R", 534, 610, 226, 2),                             # Toy Story 5 + birthday presents
    M("jun_popcorn", "R", 470, 836, 66, -8),
    M(P("jm_run_r"), "R", 0, 0, 768, 0, "under"),
    M("jan_sneakers", "R", 384, 878, 84, -6, cap="long run!", cx=170, cy=880, cr=-3),
]

if __name__ == "__main__":
    build_variant("june", {"manual": LEFT + RIGHT}, "june")
    print("wrote june")
