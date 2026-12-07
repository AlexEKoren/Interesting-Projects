"""April, hand-placed: bridges over the title, rain dripping down the margin into the water nightstand, a
blossom branch off the top corner, a knight hopping between entries, and the train running off the page.

Run from niki-book/:  python3 tools/month_april.py   ->  pages/april.html
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

R = 768


def M(src, page, x, y, w, rot=0, z="over", **kw):
    if src.startswith("ap_") and src not in BARE:
        src = f"../art/png/sb_{src}.png"
    return dict(src=src, page=page, x=x, y=y, w=w, rot=rot, z=z, **kw)


BARE = {"ap_nightstand", "ap_wedge", "ap_taco"}

LEFT = [
    M("ap_bridges", "L", 250, 0, 510, 0, "under"),
    M("jan_sneakers", "L", 626, 106, 46, -4, cap="two bridges", cx=612, cy=6, cr=-3),
    M("ap_rain", "L", 0, 0, 260, 0, "under"),
    M("ap_nightstand", "L", 14, 548, 228, 0, cap="the water nightstand!", cx=40, cy=930, cr=-3),
    M("ap_sea", "L", 290, 784, 450, 0, "under"),
    M("apr_lighthouse", "L", 520, 708, 190, 2, cap="cape cod", cx=436, cy=770, cr=-5),
    M("motif_apr_2", "L", 222, 214, 30, 14), M("motif_apr_2", "L", 30, 330, 24, -20),
    M("motif_apr_1", "L", 214, 470, 18, 0), M("motif_apr_3", "L", 262, 830, 30, -6),
    M("motif_apr_2", "L", 704, 560, 22, 30),
]
RIGHT = [
    M("ap_branch", "R", 432, -18, 336, 0, "under"),
    M("ap_wedge", "R", 470, 162, 52, -8),
    M("ap_hop", "R", 560, 232, 150, 0, "under"),
    M("apr_chess", "R", 626, 320, 100, 0),
    M("ap_taco", "R", 596, 472, 70, -6),
    M("ap_train", "R", 0, 600, 820, 0, "under", cap="to cold spring!", cx=360, cy=676, cr=-4),
    M("motif_apr_1", "R", 700, 520, 18, 0), M("motif_apr_1", "R", 540, 560, 14, 0),
    M("motif_apr_2", "R", 30, 560, 22, -10),
]

if __name__ == "__main__":
    build_variant("april", {"manual": LEFT + RIGHT}, "april")
