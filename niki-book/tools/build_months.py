"""Generate a two-page HTML spread for each month from content/book.py.

Text is flowed in the browser: entries fill the left column, overflow to the right,
and the font size steps down until everything fits (see FIT_JS).
usage: python3 tools/build_months.py [month ...]
"""
import datetime
import importlib.util
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
spec = importlib.util.spec_from_file_location("book", os.path.join(ROOT, "content", "book.py"))
book = importlib.util.module_from_spec(spec)
spec.loader.exec_module(book)

ICON = {"rose": "../art/png/rose.png", "thorn": "../art/png/thorn.png", "bud": "../art/png/bud.png"}

# Art is laid out in the browser after the text is fitted (see LAYOUT_JS): each page has a margin strip and
# whatever space the text leaves below it. Items come in sizes (hero / mid / small); a month's filler scene
# takes the space under the text; little motifs are then sprinkled into the gaps that are left.
SIZES = {"hero": 250, "mid": 180, "small": 118}

FIT_JS = r"""
<script>
const rng = seed => () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296);
const loaded = img => img.complete && img.naturalWidth ? Promise.resolve() : new Promise(r => { img.onload = r; img.onerror = r; });

function fitText() {
  const L = document.querySelector('#colL'), R = document.querySelector('#colR');
  const entries = [...document.querySelectorAll('#pool .entry')];
  const maxL = L.clientHeight, maxR = R.clientHeight;
  const natural = col => { col.style.height = 'auto'; col.style.justifyContent = 'flex-start'; return col.scrollHeight; };
  let best = null, bestK = 1;
  const place = k => { L.replaceChildren(...entries.slice(0, k)); R.replaceChildren(...entries.slice(k)); };
  const sparse = entries.length <= 5;
  for (let fs = sparse ? 20.5 : 17.5; fs >= 12.5 && best === null; fs -= 0.25) {
    document.documentElement.style.setProperty('--fs', fs + 'px');
    let score = Infinity;
    const ks = document.body.dataset.split !== undefined ? [+document.body.dataset.split]
             : [...Array(entries.length - 1).keys()].map(i => i + 1);
    for (const k of ks) {
      place(k);
      const fl = maxL ? natural(L) / maxL : 0, fr = maxR ? natural(R) / maxR : 0;
      if (fl <= 1 && fr <= 1 && Math.abs(fl - fr) < score) { score = Math.abs(fl - fr); best = fs; bestK = k; }
    }
  }
  if (best !== null) document.documentElement.style.setProperty('--fs', best + 'px');
  place(bestK);
  for (const [col, max] of [[L, maxL], [R, maxR]]) {
    const n = col.children.length, h = natural(col);
    col.style.height = Math.min(max, h + (n - 1) * (sparse ? 46 : 34)) + 'px';
    col.style.justifyContent = 'space-between';
  }
  return best;
}

function placeBlocks(spec) {
  // every entry has its own spot: spec.blocks = [[page, x, y, width, fontSize?], ...] in entry order; y = "c300" centres it on 300
  const entries = [...document.querySelectorAll('#pool .entry')];
  document.documentElement.style.setProperty('--fs', spec.fs + 'px');
  entries.forEach((e, i) => {
    const [pg, x, y, w, fs] = spec.blocks[i], d = document.createElement('div');
    d.className = 'col block';
    d.style.cssText = `left:${x}px; top:${y}px; width:${w}px; height:auto; display:block;` + (fs ? `--fs:${fs}px` : '');
    d.appendChild(e);
    document.querySelector(pg === 'L' ? '#p1' : '#p2').appendChild(d);
    if (String(y)[0] === 'c') d.style.top = (+y.slice(1) - d.offsetHeight / 2) + 'px';
  });
  return spec.fs;
}

function box(el) { return { x: el.offsetLeft, y: el.offsetTop, w: el.offsetWidth, h: el.offsetHeight }; }

function addArt(page, src, x, y, w, rot, cap, capSide, z) {
  const d = document.createElement('div');
  d.className = 'art' + (z ? ' ' + z : '');
  d.style.cssText = `left:${x}px; top:${y}px; width:${w}px; transform:rotate(${rot}deg)`;
  const im = document.createElement('img'); im.src = src; d.appendChild(im);
  page.appendChild(d);
  if (cap) {
    const n = document.createElement('div');
    n.className = 'note'; n.innerHTML = cap;
    page.appendChild(n);
    n.style.transform = `rotate(${(-rot * 0.8).toFixed(1)}deg)`;
    n.style.top = (y + d.offsetHeight - 6) + 'px';
    const nx = capSide < 0 ? x + 4 : capSide > 0 ? x + w - n.offsetWidth - 4 : x + (w - n.offsetWidth) / 2;
    n.style.left = Math.max(14, Math.min(754 - n.offsetWidth, nx)) + 'px';
    return { x, y, w, h: d.offsetHeight + n.offsetHeight + 2, x2: Math.min(x, n.offsetLeft), w2: Math.max(x + w, n.offsetLeft + n.offsetWidth) };
  }
  return { x, y, w, h: d.offsetHeight, el: d };
}

function manual(spec) {
  // hand-placed art: [{src, page, x, y, w, rot, z: 'under'|'over', cap, cx, cy, cr}] in page coordinates
  for (const it of spec.manual) {
    const page = document.querySelector(it.page === 'L' ? '#p1' : '#p2');
    const im = addArt(page, it.src, it.x, it.y, it.w, it.rot || 0, null, 0, it.z || '').el.querySelector('img');
    if (it.flip) im.style.transform = 'scaleX(-1)';
    if (it.css) im.style.cssText += ';' + it.css;             // e.g. a clip-path or a mask, to use part of a picture
    if (it.cap) {
      const n = document.createElement('div');
      n.className = 'note'; n.innerHTML = it.cap;
      n.style.cssText = `left:${it.cx}px; top:${it.cy}px; transform:rotate(${it.cr || 0}deg); z-index:4`;
      page.appendChild(n);
    }
  }
}

async function layout() {
  const spec = JSON.parse(document.querySelector('#artspec').textContent);
  const imgs = {};
  await Promise.all(spec.all.map(src => { const im = new Image(); im.src = src; imgs[src] = im; return loaded(im); }));
  if (spec.manual) return manual(spec);
  const aspect = src => imgs[src].naturalWidth / imgs[src].naturalHeight || 1;
  const BOTTOM = 932;
  for (const pid of ['L', 'R']) {
    const page = document.querySelector(pid === 'L' ? '#p1' : '#p2');
    const col = box(document.querySelector(pid === 'L' ? '#colL' : '#colR'));
    const rand = rng(spec.seed + (pid === 'L' ? 7 : 91));
    const busy = [{ x: col.x - 8, y: col.y - 10, w: col.w + 16, h: col.h + 16 }];
    if (pid === 'L') { const t = box(document.querySelector('.month-head h1')); const mh = document.querySelector('.month-head');
                       busy.push({ x: mh.offsetLeft - 6, y: mh.offsetTop - 6, w: t.w + 12, h: t.h + 12 }); }
    const items = spec.items.filter(it => it.page === pid).map(it => ({ ...it, a: aspect(it.src) }));
    // 1. the space under the text: the filler scene, or the biggest item
    const under = { x: pid === 'L' ? 300 : 70, w: pid === 'L' ? 440 : 452, y: col.y + col.h + 22 };
    under.h = BOTTOM - under.y;
    let underItem = spec.fill[pid] ? { src: spec.fill[pid], a: aspect(spec.fill[pid]), size: 'fill' } : null;
    if (!underItem && under.h >= 170 && items.length > 1) {
      const i = items.findIndex(it => it.size === 'hero') >= 0 ? items.findIndex(it => it.size === 'hero') : 0;
      underItem = items.splice(i, 1)[0];
    }
    if (underItem && under.h >= 110) {
      const capH = underItem.cap ? 26 : 0;
      let w = Math.min(under.w, (under.h - 12 - capH) * underItem.a, underItem.size === 'fill' ? 440 : 300);
      const h = w / underItem.a;
      const x = under.x + (under.w - w) / 2 + (rand() - 0.5) * (under.w - w) * 0.6;
      const y = under.y + Math.max(0, (under.h - h - capH) * 0.45);
      const r = addArt(page, underItem.src, x, y, w, ((rand() - 0.5) * 4).toFixed(1), underItem.cap, 0);
      busy.push({ x: r.x2 ?? r.x, y: r.y, w: (r.w2 ?? r.x + r.w) - (r.x2 ?? r.x), h: r.h });
    }
    // 2. the margin strip (plus the empty top-left corner of the left page)
    const strip = pid === 'L' ? { x: 22, y: 30, w: 262, h: BOTTOM - 30 } : { x: 534, y: 26, w: 218, h: BOTTOM - 26 };
    const base = s => Math.min(strip.w - 8, s === 'hero' ? (pid === 'L' ? 252 : 214) : s === 'mid' ? 182 : 120);
    let ws = items.map(it => base(it.size));
    const hOf = (it, w) => w / it.a + (it.cap ? 26 : 0);
    let total = items.reduce((t, it, i) => t + hOf(it, ws[i]), 0);
    const room = strip.h - 20 * (items.length + 1);
    const k = Math.max(0.5, Math.min(1.12, room / total));
    const maxH = { hero: 300, mid: 230, small: 140 };
    ws = ws.map((w, i) => Math.min(strip.w - 6, w * k, (maxH[items[i].size] || 230) * items[i].a));
    total = items.reduce((t, it, i) => t + hOf(it, ws[i]), 0);
    const gap = (strip.h - total) / (items.length + 1);
    let y = strip.y + gap * (0.7 + rand() * 0.4);
    items.forEach((it, i) => {
      const w = ws[i];
      const side = i % 2 ? 1 : -1;
      const slack = strip.w - w;
      const x = strip.x + slack / 2 + side * slack * (0.25 + rand() * 0.25);
      const rot = ((rand() - 0.5) * 7).toFixed(1);
      const r = addArt(page, it.src, x, y + (rand() - 0.5) * gap * 0.4, w, rot, it.cap, -side);
      busy.push({ x: (r.x2 ?? r.x) - 4, y: r.y - 4, w: (r.w2 ?? r.x + r.w) - (r.x2 ?? r.x) + 8, h: r.h + 8 });
      y += hOf(it, w) + gap;
    });
    // 3. motifs sprinkled into the gaps, nestled near (not on) things
    const free = (b) => b.x > 14 && b.y > 14 && b.x + b.w < 754 && b.y + b.h < 946 &&
                        busy.every(o => b.x + b.w < o.x || o.x + o.w < b.x || b.y + b.h < o.y || o.y + o.h < b.y);
    const near = (b) => Math.min(...busy.map(o => Math.max(o.x - (b.x + b.w), b.x - (o.x + o.w), o.y - (b.y + b.h), b.y - (o.y + o.h), 0)));
    let placed = 0, tries = 0;
    const want = spec.motifs.length ? spec.nmotifs[pid] : 0;
    while (placed < want && tries++ < 3000) {
      const s = 36 + rand() * 34;
      const b = { x: 16 + rand() * (736 - s), y: 16 + rand() * (928 - s), w: s, h: s };
      if (!free(b)) continue;
      const d = near(b);
      if (d > 46 + tries / 60) continue;
      const src = spec.motifs[(placed + (pid === 'R' ? 1 : 0)) % spec.motifs.length];
      const a = aspect(src);
      addArt(page, src, b.x, b.y, a >= 1 ? s : s * a, ((rand() - 0.5) * 50).toFixed(0), null, 0).y;
      busy.push({ x: b.x - 10, y: b.y - 10, w: s + 20, h: s + 20 });
      placed++;
    }
  }
}

(async () => {
  await document.fonts.ready;
  const spec0 = JSON.parse(document.querySelector('#artspec').textContent);
  const best = spec0.blocks ? placeBlocks(spec0) : fitText();
  await layout();
  document.body.dataset.fit = best ?? 'overflow';
})();
</script>
"""


def date_label(d, name):
    if d is None:
        return f'<div class="date"><span class="dow">Later</span>{name}</div>'
    dt = datetime.date.fromisoformat(d)
    return f'<div class="date"><span class="dow">{dt.strftime("%A")}</span>{dt.strftime("%B")} {dt.day}</div>'


def entry_html(e, name):
    d, rose, thorn, bud = e
    lines = "".join(f'<p class="line {k}"><img class="icon" src="{ICON[k]}">{t}</p>'
                    for k, t in (("rose", rose), ("thorn", thorn), ("bud", bud)) if t)
    return f'<div class="entry">{date_label(d, name)}{lines}</div>'


def art_spec(m):
    """Which pictures go on the spread, and how. Each item: (key, page, size, caption, variant)."""
    items = m.get("art")
    if items is None:  # old two-list format
        items = [(k, "L", "mid", n, "vignette") for k, n in m["left"]] + [(k, "R", "mid", n, "vignette") for k, n in m["right"]]
    src = lambda k, v: f"../art/png/bare/sb_{k}.png" if v == "bare" else f"../art/png/sb_{k}.png"
    out = [dict(src=src(k, v), page=p, size=sz, cap=c or None) for k, p, sz, c, v in items]
    fill = {p: f"../art/png/sb_{k}.png" for p, k in m.get("fill", {}).items()}
    motifs = [f"../art/png/bare/sb_{k}.png" for k in m.get("motifs", [])]
    n = len(m["entries"])
    nm = m.get("nmotifs", {"L": 6 if n <= 7 else 4, "R": 6 if n <= 7 else 4})
    allsrc = sorted({i["src"] for i in out} | set(fill.values()) | set(motifs))
    spec = dict(items=out, fill=fill, motifs=motifs, nmotifs=nm, all=allsrc, seed=sum(map(ord, m["key"])) * 977)
    if m.get("blocks"):
        spec.update(blocks=m["blocks"], fs=m.get("fs", 16))
    if m.get("manual"):
        # src may be a bare key ("jan_raccoon" -> bare), "sb:key" (with backdrop) or a path
        def msrc(k):
            return k if "/" in k else (f"../art/png/sb_{k[3:]}.png" if k.startswith("sb:") else f"../art/png/bare/sb_{k}.png")
        spec["manual"] = [{**it, "src": msrc(it["src"])} for it in m["manual"]]
        spec["all"] = sorted({it["src"] for it in spec["manual"]})
    return json.dumps(spec)


def build(m):
    entries = "".join(entry_html(e, m["name"]) for e in m["entries"] if any(e[1:]))
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><title>{m['name']}</title>
<link rel="stylesheet" href="book.css">
<style>:root {{ --month: {m['color']}; --rust: {m['color']}; }}
.col .line {{ font-size: var(--fs, 15.5px); }}
.col .date {{ font-size: calc(var(--fs, 15.5px) * .8); }}
#pool {{ display: none; }}
.col .entry {{ margin-bottom: calc(var(--fs, 15.5px) * 1.15); }}
.col .entry:last-child {{ margin-bottom: 0; }}
.page {{ isolation: isolate; }} .art.under {{ z-index: -1; }} .art.over {{ z-index: 3; }}
{m.get('css', '')}</style>
</head>
<body class="preview"{f' data-split="{m["split"]}"' if "split" in m else ""}>
<div class="spread">
  <section class="page left" id="p1">
    <div class="month-head" style="{m.get('head', 'left:300px; top:96px')}"><h1>{m['name']}</h1></div>
    <div class="col" id="colL" style="{m.get('colL', 'left:300px; top:232px; width:404px; height:668px')}"></div>
  </section>
  <section class="page right" id="p2">
    <div class="col" id="colR" style="{m.get('colR', 'left:84px; top:66px; width:436px; height:830px')}"></div>
  </section>
</div>
<div id="pool">{entries}</div>
<script type="application/json" id="artspec">{art_spec(m)}</script>
{FIT_JS}
</body></html>
"""


def build_variant(key, overrides, out_name):
    """Write pages/<out_name>.html: month <key> with extra/overridden fields (used for layout concepts)."""
    m = {**next(mm for mm in book.MONTHS if mm["key"] == key), **overrides}
    with open(os.path.join(ROOT, "pages", f"{out_name}.html"), "w") as f:
        f.write(build(m))


if __name__ == "__main__":
    want = set(sys.argv[1:])
    for m in book.MONTHS:
        if want and m["key"] not in want:
            continue
        with open(os.path.join(ROOT, "pages", f"{m['key']}.html"), "w") as f:
            f.write(build(m))
        print("wrote", m["key"])
