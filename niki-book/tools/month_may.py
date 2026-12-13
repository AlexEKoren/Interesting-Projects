"""May spread: the pictures run down the middle of the book. Springsteen's guitar and the moving boxes on one side of the gutter,
the Broadway curtain and the rooftop grill on the other, with the words on the outside edges.
usage (from niki-book/): python3 tools/month_may.py && node tools/render.js pages/may.html out/may
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_months import build_variant  # noqa: E402

PNG = "../art/png/"
BLANK = PNG + "blank.png"


def M(src, page, x, y, w, rot=0, z="over", **kw):
    return dict(src=src, page=page, x=x, y=y, w=w, rot=rot, z=z, **kw)


def note(page, text, x, y, r=-3):
    return M(BLANK, page, x, y, 1, cap=text, cx=x, cy=y, cr=r)


ART = [
    M("mm_guitar", "L", 392, 96, 420, 10, "under", css="clip-path:polygon(0 0, 70% 0, 70% 42%, 100% 42%, 100% 100%, 0 100%)"), M("mm_notes", "L", 372, -6, 96, 4, "under"),
    M("motif_may_3", "L", 420, 470, 34, -16),
    M("mm_boxes", "L", 474, 560, 276, 2), note("L", "moving day!", 410, 604, -8),
    M("motif_aug_3", "L", 250, 60, 92, 8),
    M("motif_may_1", "L", 400, 800, 44, 24), note("L", "a ladybug landed!", 300, 914, -3), M("motif_may_2", "L", 424, 872, 42, -10),
    M(PNG + "sb_mm_curtain.png", "R", 0, 0, 768, 0, "under", flip=True),
    M("mm_ticket", "R", 168, 120, 128, -12), note("R", "a solo Broadway date", 152, 196, -5),
    M("motif_mar_1", "R", 180, 372, 52, -8), M("mm_cloud", "R", 206, 440, 108, 4),
    M("mm_flipgrill", "R", 142, 640, 196, -2), M("motif_sep_3", "R", 250, 548, 50, 10),
    M("jan_sneakers", "R", 168, 884, 84, -8), M("motif_may_2", "R", 286, 886, 40, 12),
]
OVR = {"manual": ART, "head": "left:44px; top:70px", "fs": 17,
       "blocks": [("L", 44, 192, 320), ("L", 44, 370, 320), ("L", 44, 534, 330), ("L", 44, 736, 340),
                  ("R", 356, 100, 372), ("R", 356, 264, 372), ("R", 356, 440, 372), ("R", 356, 602, 372), ("R", 356, 764, 372)]}

if __name__ == "__main__":
    build_variant("may", OVR, "may")
    print("wrote may")
