// Rendu PNG des visuels de vente : node visuels.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 1200 }, deviceScaleFactor: 1 });
  for (const n of ['couverture', 'apercu']) {
    await p.goto('file://' + path.join(__dirname, 'livrables/visuels', n + '.html'));
    await p.evaluate(() => document.fonts.ready);
    await (await p.$('#v')).screenshot({ path: path.join(__dirname, 'livrables/visuels', n + '.png') });
  }
  await b.close();
})();
