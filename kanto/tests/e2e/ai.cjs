const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  p.on('pageerror', e => console.log('PAGEERROR ' + e.message));
  await p.goto(process.env.URL);
  await p.click('text=Exemple');
  await p.click('text=Proposer avec l’IA');
  await p.waitForSelector('.notice', { timeout: 30000 });
  console.log('IA:', await p.locator('.notice').innerText());
  await b.close();
})();
