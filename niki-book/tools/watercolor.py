"""Procedural watercolor renderer.

An illustration is an SVG whose top-level <g> elements are paint layers:

  <g wc="#c4572a" d="0.8" edge="1" wob="1" gran="0.3" soft="0">  ... black shapes ...  </g>
      a watercolor wash. Shapes are authored in black; their alpha (opacity,
      gradients) becomes pigment density. d = density, edge = how much pigment
      pools at the rim, wob = edge wobble, gran = granulation, soft = wet-in-wet blur.

  <g ink="#3a2a22" d="0.85" wob="0.4"> ... black strokes ... </g>
      a loose ink / pencil line layer.

Layers are glazed on top of each other subtractively (multiply), like real
transparent watercolor. Output is an RGB PNG on white, meant to be placed on the
page with mix-blend-mode: multiply.
"""
import io
import re
import sys
import xml.etree.ElementTree as ET

import cairosvg
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates, zoom

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")


def hex_rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])


def smooth_noise(shape, sigma, rng):
    """Zero-mean noise roughly in [-1, 1] with feature size ~sigma px."""
    h, w = shape
    f = max(1, int(sigma / 3))
    small = rng.standard_normal((h // f + 2, w // f + 2))
    small = gaussian_filter(small, sigma / f)
    big = zoom(small, f, order=1)[:h, :w]
    big -= big.mean()
    big /= (big.std() * 2.5 + 1e-9)
    return np.clip(big, -1, 1)


def raster_layer(root, layer, width, height):
    """Render one layer alone to an alpha mask in [0,1]."""
    svg = ET.Element(root.tag, root.attrib)
    for child in root:
        if child.tag.endswith("defs") or child.tag.endswith("style"):
            svg.append(child)
    svg.append(layer)
    data = ET.tostring(svg)
    png = cairosvg.svg2png(bytestring=data, output_width=width, output_height=height)
    im = Image.open(io.BytesIO(png)).convert("RGBA")
    return np.asarray(im, dtype=np.float32)[..., 3] / 255.0


def warp(a, dx, dy):
    h, w = a.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    return map_coordinates(a, [yy + dy, xx + dx], order=1, mode="constant")


def render(svg_path, out_path, width, seed=7):
    tree = ET.parse(svg_path)
    root = tree.getroot()
    vb = [float(v) for v in re.split(r"[ ,]+", root.attrib["viewBox"].strip())]
    height = int(round(width * vb[3] / vb[2]))
    s = width / 1000.0  # scale relative to a 1000px reference
    rng = np.random.default_rng(seed)
    shape = (height, width)

    # shared paper tooth: pigment settles into the same valleys for every layer
    paper = smooth_noise(shape, 1.8 * s + 0.6, rng) * 0.45 + smooth_noise(shape, 6 * s, rng) * 0.55

    canvas = np.ones((height, width, 3), dtype=np.float32)
    layers = [c for c in list(root) if c.tag.endswith("}g") or c.tag == "g"]
    for i, layer in enumerate(layers):
        root.remove(layer)
    for i, layer in enumerate(layers):
        a = layer.attrib
        m = raster_layer(root, layer, width, height)
        if m.max() <= 0:
            continue
        lr = np.random.default_rng(seed * 100 + i)
        dens = float(a.get("d", 0.8))
        wob = float(a.get("wob", 1.0))

        # wobble the edges: large slow drift + small jitter
        amp = 7 * s * wob
        dx = smooth_noise(shape, 40 * s, lr) * amp + smooth_noise(shape, 7 * s, lr) * amp * 0.35
        dy = smooth_noise(shape, 40 * s, lr) * amp + smooth_noise(shape, 7 * s, lr) * amp * 0.35
        m = warp(m, dx, dy)

        if "ink" in a:
            col = hex_rgb(a["ink"])
            m = gaussian_filter(m, 0.5 * s + 0.3)
            # dry-brush: ink thins out in places
            var = 1 + 0.35 * smooth_noise(shape, 18 * s, lr) + 0.15 * paper
            ink = np.clip(m * dens * var, 0, 1)
            canvas *= 1 - ink[..., None] * (1 - col)
            continue

        col = hex_rgb(a["wc"])
        edge_k = float(a.get("edge", 1.0))
        gran = float(a.get("gran", 0.3))
        soft = float(a.get("soft", 0.0))

        if soft > 0:
            m = gaussian_filter(m, soft * 10 * s)

        # footprint with a ragged, slightly bled edge
        mb = gaussian_filter(m, 2.0 * s + 0.5)
        rag = smooth_noise(shape, 3 * s, lr) * 0.18 + smooth_noise(shape, 12 * s, lr) * 0.12
        foot = np.clip((mb - 0.32 + rag) * 4.0, 0, 1)
        if soft > 0:
            foot = np.clip(mb * 1.4, 0, 1)
        tone = np.clip(gaussian_filter(m, 1.2 * s), 0, 1)

        # pigment pools at the drying edge
        inner = gaussian_filter(foot, 9 * s)
        rim = np.clip(foot - inner, 0, 1) * edge_k * (0 if soft > 0 else 1)
        # uneven wash: blooms and thin spots
        uneven = 1 + 0.32 * smooth_noise(shape, 70 * s, lr) + 0.10 * smooth_noise(shape, 18 * s, lr)
        density = foot * tone * dens * uneven + rim * dens * 0.9
        density *= 1 + 0.55 * gran * paper
        density = np.clip(density, 0, 1.0)
        canvas *= 1 - density[..., None] * (1 - col)

    img = Image.fromarray((np.clip(canvas, 0, 1) * 255).astype(np.uint8), "RGB")
    img.save(out_path, dpi=(300, 300))
    return img


if __name__ == "__main__":
    svg, out, w = sys.argv[1], sys.argv[2], int(sys.argv[3])
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 7
    render(svg, out, w, seed)
    print("wrote", out)
