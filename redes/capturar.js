// Captura cada HTML de redes/_html/ como PNG (usa lista.json de generar.py).
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const dir = path.join(__dirname, '_html');
  const lista = JSON.parse(fs.readFileSync(path.join(dir, 'lista.json'), 'utf8'));
  const solo = process.argv[2];
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const it of lista) {
    if (solo && !it.html.startsWith(solo)) continue;
    await page.setViewportSize({ width: it.w, height: it.h });
    await page.goto('file://' + path.join(dir, it.html));
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(dir, it.png) });
  }
  await browser.close();
})();
