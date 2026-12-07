"""May spread: drawings that play with the page (guitar off the edge, a tipped-over compliment jar, a curtain
over the right page, a ladybug's footprints).
usage (from niki-book/): python3 tools/month_may.py && node tools/render.js pages/may.html out/may
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

M = lambda src, page, x, y, w, rot=0, z="over", **kw: dict(src=src, page=page, x=x, y=y, w=w, rot=rot, z=z, **kw)
P = lambda k: f"../art/png/sb_{k}.png"

LEFT = [
    M("mm_guitar", "L", -170, 150, 440, 8, "under"),                  # bleeding in from the left edge
    M("mm_notes", "L", 168, 0, 112, 6, "under"),                     # notes floating up out of it
    M("motif_aug_3", "L", 590, 26, 118, 8),                           # the sun over the roof
    M("mm_jar", "L", 20, 520, 170, 62, "under"),                      # the compliment jar, tipped over
    M("mm_spill", "L", 96, 640, 196, -8, "under"),                   # ... spilling paper hearts
    M(P("mm_ladytrail"), "L", 0, 0, 768, 0, "under"),
    M("motif_may_1", "L", 688, 728, 42, 24, cap="a ladybug landed!", cx=540, cy=730, cr=-4),
    M("motif_may_2", "L", 470, 120, 46, -12), M("motif_may_2", "L", 520, 168, 30, 16), M("motif_may_2", "L", 30, 470, 40, 8),
    M("motif_may_3", "L", 690, 210, 28, -16),
]
RIGHT = [
    M(P("mm_curtain"), "R", 0, 0, 768, 0, "under"),                  # the theatre: valance + tied-back panel
    M("mm_ticket", "R", 532, 96, 100, -14, cap="a solo Broadway date", cx=474, cy=196, cr=-5),
    M("motif_mar_1", "R", 556, 380, 46, 10),                          # a tulip for the Dutch breakfast
    M("mm_cloud", "R", 540, 448, 92, -4),                             # rain in Boston
    M("may_grill", "R", 534, 600, 140, 3),                            # rooftop grilling
    M("motif_sep_3", "R", 560, 754, 56, -8),                          # a balloon for the birthday party
    M(P("mm_run"), "R", 0, 0, 768, 0, "under"),
    M("jan_sneakers", "R", 418, 858, 100, -8),
    M("motif_may_2", "R", 560, 900, 40, 12), M("motif_may_2", "R", 46, 900, 32, -18),
]

if __name__ == "__main__":
    build_variant("may", {"manual": LEFT + RIGHT}, "may")
    print("wrote may")
