// Rendu des 4 livrets PDF du guide NUANCES (Chromium via Playwright).
// Usage : node rendu.js            → livrables/NUANCES-1-…pdf à NUANCES-4-…pdf
const { chromium } = require('playwright');
const path = require('path');
const NOMS = {
  1: 'NUANCES-1-mode-emploi-et-polices.pdf',
  2: 'NUANCES-2-palettes-tech-finance-sante.pdf',
  3: 'NUANCES-3-palettes-education-restauration-mode.pdf',
  4: 'NUANCES-4-palettes-batiment-tourisme-commerce.pdf',
};
(async () => {
  const dir = path.join(__dirname, 'livrables');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
  for (const [v, nom] of Object.entries(NOMS)) {
    await page.goto('file://' + path.join(dir, `nuances-${v}.html`), { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.pdf({ path: path.join(dir, nom), format: 'A4', printBackground: true, preferCSSPageSize: true });
    console.log(nom);
  }
  await browser.close();
})();
