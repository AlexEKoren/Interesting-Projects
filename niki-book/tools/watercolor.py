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


# 0 = tidy illustration, 1 = loose and painterly
LOOSE = 1.0


def shift_hue(col, dh):
    import colorsys
    h, sat, v = colorsys.rgb_to_hsv(*col)
    return np.array(colorsys.hsv_to_rgb((h + dh) % 1, sat * 0.92, min(1, v * 1.04)))


def render(svg_path, out_path, width, seed=7, loose=None):
    L = LOOSE if loose is None else loose
    tree = ET.parse(svg_path)
    root = tree.getroot()
    vb = [float(v) for v in re.split(r"[ ,]+", root.attrib["viewBox"].strip())]
    height = int(round(width * vb[3] / vb[2]))
    s = width / 1000.0  # scale relative to a 1000px reference
    rng = np.random.default_rng(seed)
    shape = (height, width)
    yy, xx = np.mgrid[0:height, 0:width].astype(np.float32)

    # shared paper tooth: pigment settles into the same valleys for every layer
    paper = smooth_noise(shape, 1.8 * s + 0.6, rng) * 0.45 + smooth_noise(shape, 6 * s, rng) * 0.55

    canvas = np.ones((height, width, 3), dtype=np.float32)
    layers = [c for c in list(root) if c.tag.endswith("}g") or c.tag == "g"]
    for layer in layers:
        root.remove(layer)
    # an unpainted <g reserve="1"> marks paper that "keepout" washes must flow around
    # reserves can be named (<g reserve="eyes">); keepout="1" avoids all of them, keepout="a,b" only those
    reserves = {}
    for layer in [l for l in layers if "reserve" in l.attrib]:
        layers.remove(layer)
        r = raster_layer(root, layer, width, height)
        k = layer.attrib["reserve"]
        reserves[k] = r if k not in reserves else np.maximum(reserves[k], r)
    reserve = None
    for r in reserves.values():
        reserve = r if reserve is None else np.maximum(reserve, r)
    for i, layer in enumerate(layers):
        a = layer.attrib
        m = raster_layer(root, layer, width, height)
        if m.max() <= 0:
            continue
        lr = np.random.default_rng(seed * 100 + i)
        N = lambda sig: smooth_noise(shape, sig * s, lr)
        dens = float(a.get("d", 0.8))
        wob = float(a.get("wob", 1.0))
        is_ink = "ink" in a
        ko = a.get("keepout")
        if ko == "1" and reserve is not None:
            m = m * (1 - reserve)
        elif ko:
            for k in ko.split(","):
                if k in reserves:
                    m = m * (1 - reserves[k])

        # wobble the edges: large slow drift + small jitter
        amp = (7 + 6 * L) * s * wob
        dx = N(55) * amp + N(8) * amp * 0.35
        dy = N(55) * amp + N(8) * amp * 0.35
        if not is_ink:
            # colour slips a little off the drawing, as when painting fast
            dx += lr.uniform(-1, 1) * 9 * s * L * min(wob, 1)
            dy += lr.uniform(-1, 1) * 9 * s * L * min(wob, 1)
        m = warp(m, dx, dy)

        if is_ink:
            col = hex_rgb(a["ink"])
            m = gaussian_filter(m, 0.5 * s + 0.3)
            m = np.clip(m * (1 + 0.45 * L * N(25)), 0, 1)          # pressure varies
            brk = np.clip(N(16) * 3 + 1.25, 0, 1)                    # lifts the pen here and there
            var = 1 + 0.35 * N(18) + 0.15 * paper
            if a.get("solid") == "1":
                brk = 1.0
            ink = np.clip(m * dens * var * (brk * L + (1 - L)), 0, 1)
            canvas *= 1 - ink[..., None] * (1 - col)
            continue

        col = hex_rgb(a["wc"])
        edge_k = float(a.get("edge", 1.0))
        gran = float(a.get("gran", 0.3))
        soft = float(a.get("soft", 0.0))

        if soft > 0:
            m = gaussian_filter(m, soft * 10 * s)

        # footprint with a ragged edge
        mb = gaussian_filter(m, 2.0 * s + 0.5)
        rag = N(3) * 0.2 + N(12) * 0.14
        foot = np.clip((mb - 0.32 + rag) * 4.0, 0, 1)
        if soft > 0:
            foot = np.clip(mb * 1.4, 0, 1)
        tone = np.clip(gaussian_filter(m, 1.2 * s), 0, 1)

        # parts of the edge stay wet and bleed out softly into the paper
        wet = np.clip(N(45) * 2.2 + 0.15, 0, 1) * 0.75 * L
        bled = np.clip(gaussian_filter(m, 7 * s) * 1.35, 0, 1)
        foot = foot * (1 - wet) + np.maximum(foot, bled) * wet
        tone = np.maximum(tone, bled * wet)

        # pigment pools at the drying edge (not where it stayed wet)
        inner = gaussian_filter(foot, 9 * s)
        rim = np.clip(foot - inner, 0, 1) * edge_k * (0 if soft > 0 else 1) * (1 - wet)
        uneven = 1 + (0.32 + 0.12 * L) * float(a.get("uneven", 1)) * N(70) + 0.12 * N(18)
        density = foot * tone * dens * uneven + rim * dens * 0.9

        if soft == 0 and L > 0 and a.get("dry", "1") != "0":
            # cauliflower blooms / backruns
            bloom = np.clip(N(28) * 3.2 - 1.8, 0, 1) * foot
            bloom = np.clip(bloom + 0.25 * N(3) * (bloom > 0.05), 0, 1)
            ring = np.clip(gaussian_filter(bloom, 1.5 * s) - gaussian_filter(bloom, 5 * s), 0, 1)
            density = density * (1 - 0.5 * L * bloom) + ring * dens * 1.6 * L
            # dry-brush: bits of bare paper sparkle through, more toward the edges
            edge_zone = np.clip(1 - gaussian_filter(foot, 6 * s), 0, 1)
            gaps = (N(3.5) + 0.5 * N(25)) > (1.18 - 0.35 * L * (0.4 + edge_zone))
            density[gaps] *= 0.18

        density *= 1 + 0.55 * gran * paper
        density = np.clip(density, 0, 1.0)

        # wet-in-wet: the hue drifts within a wash
        col2 = shift_hue(col, lr.choice([-1, 1]) * 0.045 * float(a.get("hue", 1)))
        t = (np.clip(N(60) + 0.5, 0, 1) * 0.7 * L)[..., None]
        colmap = col * (1 - t) + col2 * t
        canvas *= 1 - density[..., None] * (1 - colmap)

        # a few splatters flicked off the brush
        if soft == 0 and L > 0 and foot.mean() > 0.01 and a.get("dry", "1") != "0":
            ys, xs = np.nonzero(foot > 0.6)
            for _ in range(int(lr.integers(0, 4) * L)):
                k = lr.integers(len(xs))
                px, py = xs[k] + lr.normal(0, 40 * s), ys[k] + lr.normal(0, 40 * s)
                r = abs(lr.normal(0, 3 * s)) + 1.5 * s
                al = np.clip((r - np.hypot(xx - px, yy - py)) / (1.0 * s), 0, 1) * dens * 0.8
                canvas *= 1 - al[..., None] * (1 - col)

    img = Image.fromarray((np.clip(canvas, 0, 1) * 255).astype(np.uint8), "RGB")
    img.save(out_path, dpi=(300, 300))
    return img


if __name__ == "__main__":
    svg, out, w = sys.argv[1], sys.argv[2], int(sys.argv[3])
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 7
    render(svg, out, w, seed)
    print("wrote", out)
