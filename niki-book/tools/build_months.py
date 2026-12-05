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

# margin slots: (left, top, width, rotate) and where its note sits relative to the art
LEFT_SLOTS = [dict(x=26, y=250, w=250, r=-3, nx=64, ny=476, nr=-4),
              dict(x=34, y=610, w=240, r=3, nx=96, ny=832, nr=3)]
RIGHT_SLOTS = [dict(x=544, y=40, w=200, r=4, nx=570, ny=222, nr=-4),
               dict(x=546, y=326, w=196, r=-3, nx=574, ny=504, nr=3),
               dict(x=544, y=612, w=200, r=3, nx=574, ny=792, nr=-3)]

FIT_JS = r"""
<script>
(async () => {
  await document.fonts.ready;
  const L = document.querySelector('#colL'), R = document.querySelector('#colR');
  const entries = [...document.querySelectorAll('#pool .entry')];
  const maxL = L.clientHeight, maxR = R.clientHeight;
  const GAP = 22;
  const natural = col => { col.style.height = 'auto'; col.style.justifyContent = 'flex-start';
                           const h = col.scrollHeight; return h; };
  let best = null, bestK = 1;
  const place = k => { L.replaceChildren(...entries.slice(0, k)); R.replaceChildren(...entries.slice(k)); };
  const sparse = entries.length <= 5;
  for (let fs = sparse ? 20.5 : 17.5; fs >= 12.5 && best === null; fs -= 0.25) {
    document.documentElement.style.setProperty('--fs', fs + 'px');
    let score = Infinity;
    for (let k = 1; k < entries.length; k++) {
      place(k);
      const fl = natural(L) / maxL, fr = natural(R) / maxR;
      if (fl <= 1 && fr <= 1 && Math.abs(fl - fr) < score) { score = Math.abs(fl - fr); best = fs; bestK = k; }
    }
  }
  if (best !== null) document.documentElement.style.setProperty('--fs', best + 'px');
  place(bestK);
  // spread entries out a little, but never into big empty gaps
  for (const [col, max] of [[L, maxL], [R, maxR]]) {
    const n = col.children.length, h = natural(col);
    col.style.height = Math.min(max, h + (n - 1) * (sparse ? 140 : 90)) + 'px';
    col.style.justifyContent = 'space-between';
  }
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


def art_html(key, note, s):
    out = (f'<div class="art" style="left:{s["x"]}px; top:{s["y"]}px; width:{s["w"]}px; '
           f'transform:rotate({s["r"]}deg)"><img src="../art/png/sb_{key}.png"></div>')
    if note:
        out += (f'<div class="note" style="left:{s["nx"]}px; top:{s["ny"]}px; '
                f'transform:rotate({s["nr"]}deg)">{note}</div>')
    return out


def build(m):
    left_art = "".join(art_html(k, n, s) for (k, n), s in zip(m["left"], LEFT_SLOTS))
    right_art = "".join(art_html(k, n, s) for (k, n), s in zip(m["right"], RIGHT_SLOTS))
    entries = "".join(entry_html(e, m["name"]) for e in m["entries"] if any(e[1:]))
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><title>{m['name']}</title>
<link rel="stylesheet" href="book.css">
<style>:root {{ --month: {m['color']}; --rust: {m['color']}; }}
.col .line {{ font-size: var(--fs, 15.5px); }}
.col .date {{ font-size: calc(var(--fs, 15.5px) * .8); }}
#pool {{ display: none; }}
.col .entry {{ margin-bottom: calc(var(--fs, 15.5px) * 1.15); }}
.col .entry:last-child {{ margin-bottom: 0; }}</style>
</head>
<body class="preview">
<div class="spread">
  <section class="page left" id="p1">
    <div class="month-head" style="left:300px; top:84px"><div class="year">{m['year']}</div><h1>{m['name']}</h1></div>
    {left_art}
    <div class="col" id="colL" style="left:300px; top:232px; width:404px; height:668px"></div>
  </section>
  <section class="page right" id="p2">
    <div class="col" id="colR" style="left:84px; top:66px; width:436px; height:830px"></div>
    {right_art}
  </section>
</div>
<div id="pool">{entries}</div>
{FIT_JS}
</body></html>
"""


if __name__ == "__main__":
    want = set(sys.argv[1:])
    for m in book.MONTHS:
        if want and m["key"] not in want:
            continue
        with open(os.path.join(ROOT, "pages", f"{m['key']}.html"), "w") as f:
            f.write(build(m))
        print("wrote", m["key"])
