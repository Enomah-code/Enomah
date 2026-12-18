const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1100, height: 1000 } });
  p.on('pageerror', e => console.log('PAGEERROR ' + e.message));
  await p.goto(process.env.URL || 'http://localhost:4173');
  await p.click('text=Exemple');
  await p.click('text=Harmoniser à 4 voix (SATB)');
  for (const st of ['benin', 'hanye']) {
    await p.selectOption('label:has-text("Style") select', st);
    await p.waitForTimeout(500);
    await p.locator('.score').screenshot({ path: `style-${st}.png` });
    console.log(st, (await p.locator('.solfa-system').first().innerText()).split('\n').slice(0, 4).join(' / ').replace(/\s+/g, ' '));
  }
  await b.close();
})();
