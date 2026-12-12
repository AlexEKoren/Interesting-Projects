"""Cali turned to a three-quarter view: the one straight-on photo is draped over a simple dog-head relief and rotated.

turned(photo, yaw, pitch) -> (image, mask, project) where project(x, y) maps a photo pixel to the turned image.
"""
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import photo_dogs as pd  # noqa: E402
import traced_dogs as td  # noqa: E402

X0, Y0, K = 820, 220, 0.8     # crop of the photo and its working scale
CX, CY = 490, 360             # middle of the head in the crop


def depth(x, y):
    r2 = ((x - CX) / 335.0) ** 2 + ((y - CY) / 340.0) ** 2
    z = 250 * np.sqrt(np.clip(1 - r2, 0, 1))
    z = z + 175 * np.exp(-((x - 560) / 165.0) ** 2 - ((y - 440) / 135.0) ** 2)     # muzzle
    return z + 45 * np.exp(-((x - 582) / 70.0) ** 2 - ((y - 390) / 60.0) ** 2)     # nose


def head_mask(img):
    m = pd.grabcut(img, [td.CALI_HEAD, td.CALI_BODY, td.CALI_LEAR, td.CALI_REAR, td.CALI_TAIL], [td.SUN_HEAD, td.SUN_BODY],
                   clip=pd.CALI_CLIP)
    return m


def turned(img, yaw=28, pitch=10, size=(1100, 1000)):
    ya, pa = np.radians(yaw), np.radians(pitch)
    W, H = size
    ox, oy = 470, 440

    def proj(x, y):
        dx, dy, z = x - CX, y - CY, depth(x, y)
        xx = dx * np.cos(ya) + z * np.sin(ya)
        zz = -dx * np.sin(ya) + z * np.cos(ya)
        yy = dy * np.cos(pa) + zz * np.sin(pa)
        return xx + ox, yy + oy, zz * np.cos(pa) - dy * np.sin(pa)

    mask = head_mask(img).astype(np.uint8)
    up = 3.0
    M = np.float32([[K * up, 0, -X0 * K * up], [0, K * up, -Y0 * K * up]])
    sz = (int(1000 * up), int(760 * up))
    im = cv2.warpAffine(img, M, sz, flags=cv2.INTER_CUBIC)
    mk = cv2.warpAffine(mask, M, sz, flags=cv2.INTER_NEAREST) > 0
    ys, xs = np.nonzero(mk)
    px, py = xs / up, ys / up
    # keep the head and ears only: the jaw line, with the ears hanging a little lower
    jaw = 655 - 0.0009 * (px - 520) ** 2
    keep = (py < jaw) | ((px < 250) & (py < 668))
    xs, ys, px, py = xs[keep], ys[keep], px[keep], py[keep]
    u, v, w = proj(px, py)
    order = np.argsort(w)
    ui, vi = np.round(u[order]).astype(int), np.round(v[order]).astype(int)
    ok = (ui >= 0) & (ui < W) & (vi >= 0) & (vi < H)
    out = np.zeros((H, W, 3), np.uint8)
    om = np.zeros((H, W), np.uint8)
    out[vi[ok], ui[ok]] = im[ys[order][ok], xs[order][ok]]
    om[vi[ok], ui[ok]] = 1
    full = cv2.morphologyEx(om, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8))
    out = cv2.inpaint(out, ((full > 0) & (om == 0)).astype(np.uint8), 4, cv2.INPAINT_TELEA)

    def project(x, y):     # photo px -> turned px
        a, b, _ = proj((x - X0) * K, (y - Y0) * K)
        return float(a), float(b)
    return out, full > 0, project


if __name__ == "__main__":
    img = cv2.imread(sys.argv[1])
    tiles = []
    for yaw, pitch in ((18, 6), (28, 10), (38, 12)):
        o, m, _ = turned(img, yaw, pitch)
        tiles.append(np.where(m[..., None], o, 255).astype(np.uint8))
    cv2.imwrite(sys.argv[2], cv2.resize(np.hstack(tiles), None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA))
