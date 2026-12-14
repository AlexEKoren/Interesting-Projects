// Print-ready layers for one page: the art as a 300 dpi picture with real bleed, and the words on their own as a vector PDF.
// tools/print_book.py puts the two together. Run from niki-book/:
//   node tools/print_pages.js <pages/x.html> <section id> <left|right|cover> <out base>   (or a JSON list of those on stdin)
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const BLEED = 12, DPR = 300 / 96;             // 0.125 in; the binding side has none

function prepare([id, side, B]) {
  // runs in the page: keep one page, give it paper out to the bleed, and carry on any art that stops at the trim
  document.body.classList.remove('preview');
  const p = document.getElementById(id);
  document.querySelectorAll('.page').forEach(q => { if (q !== p) q.remove(); });
  const pw = p.offsetWidth, ph = p.offsetHeight, cover = side === 'cover';
  const bl = side === 'left' ? B : 0, br = side === 'right' ? B : 0, bt = cover ? 0 : B;
  const W = pw + bl + br, H = ph + 2 * bt;
  const st = document.createElement('style');
  st.textContent = `@page{size:${W}px ${H}px;margin:0} html,body{background:#fbf8f2;width:${W}px;height:${H}px;overflow:hidden}
    .spread{position:absolute!important;left:0;top:0;width:${W}px!important;height:${H}px;overflow:hidden;display:block!important}
    .page{position:absolute!important;left:${bl}px;top:${bt}px;isolation:isolate}`;
  document.head.appendChild(st);
  if (cover) return { W, H, mended: 0 };
  p.style.overflow = 'visible'; p.style.background = 'none';
  const paper = document.createElement('div');
  paper.style.cssText = `position:absolute;left:${-bl}px;top:${-bt}px;width:${W}px;height:${H}px;z-index:-9;background:#fbf8f2 url(../art/png/paper.png) center/cover`;
  p.prepend(paper);
  let mended = 0;
  const P = p.getBoundingClientRect();
  for (const im of p.querySelectorAll('.art img')) {
    if (im.src.endsWith('blank.png')) continue;
    const m = new DOMMatrix(getComputedStyle(im.parentElement).transform);
    if (Math.abs(m.b) > 1e-4) continue;       // tilted pieces already hang over the edge
    const r = im.getBoundingClientRect(), near = d => d > -2 && d < B;        // d: how far the picture runs past the trim
    const top = near(P.top - r.top), bot = near(r.bottom - P.bottom), left = near(P.left - r.left), right = near(r.right - P.right);
    if (!(top || bot || left || right)) continue;
    // a canvas 16 px bigger all round: the picture, with its edges mirrored outward where it stops at the trim. Painted
    // backgrounds thin out just before their edge, so those are folded a little way in, where the colour is still solid.
    const E = 16, k = im.naturalWidth / im.offsetWidth, w = im.offsetWidth, h = im.offsetHeight;
    const fold = /jan_winter/.test(im.src) ? 5 : /feb_sky|jan_beach|mm_curtain|ma_map/.test(im.src) ? 8 : 0;
    const blank = () => { const c = document.createElement('canvas'); c.width = Math.round((w + 2 * E) * k); c.height = Math.round((h + 2 * E) * k); return c; };
    let c = blank(), g = c.getContext('2d');
    g.drawImage(im, E * k, E * k, w * k, h * k);
    const flip = new DOMMatrix(getComputedStyle(im).transform).a < 0;
    const mirror = (at, vertical, below) => {  // everything past the line `at` becomes the reflection of what is before it
      const o = blank(), q = o.getContext('2d'), L = Math.round((E + at) * k), size = vertical ? c.height : c.width;
      const part = (from, to) => { q.beginPath(); vertical ? q.rect(0, from, c.width, to - from) : q.rect(from, 0, to - from, c.height); };
      q.save(); below ? part(L, size) : part(0, L); q.clip();
      vertical ? q.setTransform(1, 0, 0, -1, 0, 2 * L) : q.setTransform(-1, 0, 0, 1, 2 * L, 0); q.drawImage(c, 0, 0); q.restore();
      q.save(); below ? part(0, L) : part(L, size); q.clip(); q.drawImage(c, 0, 0); q.restore();
      c = o;
    };
    if (flip ? right : left) mirror(fold, false, false);
    if (flip ? left : right) mirror(w - fold, false, true);
    if (top) mirror(fold, true, false);
    if (bot) mirror(h - fold, true, true);
    const cs = im.style.cssText;
    c.style.cssText = `${cs};display:block;position:absolute;left:${-E}px;top:${-E}px;width:${w + 2 * E}px;height:${h + 2 * E}px`;
    const box = im.parentElement; box.style.height = h + 'px'; im.replaceWith(c); mended++;
  }
  return { W, H, mended };
}

(async () => {
  const jobs = process.argv.length > 2 ? [process.argv.slice(2)] : JSON.parse(fs.readFileSync(0, 'utf8'));
  const browser = await chromium.launch();
  for (const [html, id, side, out] of jobs) {
    const page = await browser.newPage({ viewport: { width: 1720, height: 1080 }, deviceScaleFactor: DPR });
    await page.goto('file://' + path.resolve(html));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForFunction(() => !document.querySelector('#pool') || document.body.dataset.fit);
    await page.waitForTimeout(300);
    const r = await page.evaluate(prepare, [id, side, BLEED]);
    await page.waitForTimeout(200);
    const clip = { x: 0, y: 0, width: r.W, height: r.H };
    await page.screenshot({ path: out + '-full.png', clip });                 // art and words, to check against
    await page.addStyleTag({ content: '*{color:transparent!important}' });
    await page.screenshot({ path: out + '-art.png', clip });
    await page.addStyleTag({ content: `*{background:none!important;mix-blend-mode:normal!important;isolation:auto!important;text-shadow:none!important;-webkit-print-color-adjust:exact!important;print-color-adjust:exact!important} img,canvas{visibility:hidden!important}` });
    await page.evaluate(() => [...document.querySelectorAll('style')].filter(s => s.textContent.startsWith('*{color')).forEach(s => s.remove()));
    await page.pdf({ path: out + '-text.pdf', width: r.W + 'px', height: r.H + 'px', printBackground: true, tagged: false });
    console.log(path.basename(out), r.W.toFixed(1), r.H.toFixed(1), 'edges carried on:', r.mended);
    await page.close();
  }
  await browser.close();
})();
