const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  p.on('response', async r => { if (r.url().includes('/api/')) console.log('RÉPONSE', r.status(), (await r.text()).slice(0, 300)); });
  await p.goto(process.env.URL);
  await p.click('text=Exemple');
  const t0 = Date.now();
  await p.click('text=Proposer avec l’IA');
  await p.waitForSelector('.notice', { timeout: 170000 }).catch(() => console.log('pas de message'));
  console.log('durée', Date.now() - t0, 'ms');
  await b.close();
})();
