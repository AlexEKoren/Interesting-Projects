// Render a month spread to print-ready 300 dpi page PNGs + PDF, and a spread preview.
// usage: node tools/render.js pages/november.html out/november
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const [html, outBase] = process.argv.slice(2);
  fs.mkdirSync(path.dirname(outBase), { recursive: true });
  const scale = 300 / 96; // 300 dpi
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1536, height: 960 }, deviceScaleFactor: scale });
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForFunction(() => !document.querySelector('#pool') || document.body.dataset.fit);
  console.log('fit', await page.evaluate(() => document.body.dataset.fit || '-'));
  await page.waitForTimeout(300);
  const pages = await page.$$('.page');
  // print pages: no preview gutter shading
  await page.evaluate(() => document.body.classList.remove('preview'));
  for (let i = 0; i < pages.length; i++) {
    await pages[i].screenshot({ path: `${outBase}-p${i + 1}.png` });
  }
  await page.evaluate(() => document.body.classList.add('preview'));
  const prev = await browser.newPage({ viewport: { width: 1536, height: 960 }, deviceScaleFactor: 1.25 });
  await prev.goto('file://' + path.resolve(html));
  await prev.evaluate(() => document.fonts.ready);
  await prev.waitForFunction(() => !document.querySelector('#pool') || document.body.dataset.fit);
  await prev.waitForTimeout(300);
  await (await prev.$('.spread')).screenshot({ path: `${outBase}-spread.png` });
  await browser.close();
  console.log('rendered', pages.length, 'pages');
})();
