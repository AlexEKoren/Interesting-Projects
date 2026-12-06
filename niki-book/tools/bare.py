"""Render every storybook piece without its round backdrop, cropped tight, for scattering on the page.

usage: python3 tools/bare.py [key ...]   ->  art/png/bare/sb_<key>.png
"""
import importlib
import os
import sys
import zlib

import numpy as np
from PIL import Image

os.environ["BARE"] = "1"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "art"))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import watercolor  # noqa: E402

OUT = os.path.join(ROOT, "art", "png", "bare")


def pieces():
    out = {}
    for mod in ("storybook", "months_a", "months_b", "months_c"):
        m = importlib.import_module(mod)
        for k, v in m.PIECES.items():
            fn, w = v if isinstance(v, tuple) else (v, 700)
            out[k] = (fn, w)
    return out


def crop(path, pad=12):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(int)
    from scipy.ndimage import binary_opening
    ink = binary_opening((255 * 3 - a.sum(2)) > 40, iterations=2)
    ys, xs = np.nonzero(ink)
    if len(xs):
        im = im.crop((max(0, xs.min() - pad), max(0, ys.min() - pad),
                      min(im.width, xs.max() + pad), min(im.height, ys.max() + pad)))
    im.save(path)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1:2] == ["--copy"]:   # crop already-bare renders (motifs) into the bare folder
        import shutil
        for k in sys.argv[2:]:
            shutil.copy(os.path.join(ROOT, "art", "png", f"sb_{k}.png"), os.path.join(OUT, f"sb_{k}.png"))
            crop(os.path.join(OUT, f"sb_{k}.png"))
        sys.exit()
    P = pieces()
    for k in sys.argv[1:] or list(P):
        fn, w = P[k]
        svgp = os.path.join(OUT, f"sb_{k}.svg")
        with open(svgp, "w") as f:
            f.write(fn())
        png = os.path.join(OUT, f"sb_{k}.png")
        watercolor.render(svgp, png, w, seed=zlib.crc32(k.encode()) % 1000)
        os.remove(svgp)
        crop(png)
        print("ok", k, flush=True)
