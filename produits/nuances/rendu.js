// Rendu PDF + aperçus PNG du guide NUANCES (Chromium via Playwright).
// Usage : node rendu.js [--apercu]
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const dir = path.join(__dirname, 'livrables');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
  await page.goto('file://' + path.join(dir, 'nuances.html'), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  if (process.argv.includes('--apercu')) {
    const pages = await page.$$('.page');
    const want = (process.env.PAGES || '0,1,2,3,4,5,6,7').split(',').map(Number);
    for (const i of want) {
      if (pages[i]) await pages[i].screenshot({ path: path.join(dir, 'apercus', `page-${String(i + 1).padStart(3, '0')}.png`) });
    }
  } else {
    await page.pdf({ path: path.join(dir, 'NUANCES-palettes-de-couleurs.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  }
  await browser.close();
})();
