// Rendu du guide NUANCES en un seul PDF (Chromium via Playwright).
// Usage : node rendu.js            → livrables/NUANCES-palettes-de-couleurs.pdf
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = path.join(__dirname, 'livrables');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
  await page.goto('file://' + path.join(dir, 'nuances.html'), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: path.join(dir, 'NUANCES-palettes-de-couleurs.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  console.log('NUANCES-palettes-de-couleurs.pdf');
  await browser.close();
})();
