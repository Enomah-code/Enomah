// Rendu PNG des visuels de la boutique : node visuels.js
const { chromium } = require('playwright');
const path = require('path');
const LISTE = { vignette: [1200, 1200], banniere: [1404, 520], fiche: [1200, 1200], prompt: [1200, 1200], metiers: [1200, 1200],
  'avant-apres-restaurant': [1080, 1620], 'avant-apres-btp': [1080, 1620], 'avant-apres-fintech': [1080, 1620],
  'banniere-produit': [1404, 520],
  'site-avant-restaurant': [1200, 760], 'site-avant-btp': [1200, 760], 'site-avant-fintech': [1200, 760], 'site-avant-mode': [1200, 760] };
(async () => {
  const b = await chromium.launch();
  for (const [n, [w, h]] of Object.entries(LISTE)) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await p.goto('file://' + path.join(__dirname, 'livrables/visuels', n + '.html'), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await (await p.$('#v')).screenshot({ path: path.join(__dirname, 'livrables/visuels', n + '.png') });
    await p.close();
  }
  await b.close();
})();
