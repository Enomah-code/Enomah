const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage(process.env.MOBILE ? { ...require('playwright').devices['iPhone 14'] } : { viewport: { width: 1100, height: 1000 } });
  p.on('pageerror', e => console.log('PAGEERROR ' + e.message));
  p.on('response', async r => { if (r.url().includes('/api/partition')) console.log('API', r.status(), (await r.text()).slice(0, 2500)); });
  await p.goto(process.env.URL);
  const t0 = Date.now();
  await p.setInputFiles('label:has-text("Photo ou PDF") input', process.env.FILE);
  await p.waitForSelector('.notice, .error', { timeout: 320000 });
  console.log('durée', Math.round((Date.now() - t0) / 1000), 's');
  console.log('MSG', await p.locator('.notice, .error').first().innerText());
  if (await p.locator('.chips').count()) {
    console.log('INFO', (await p.locator('.chips').innerText()).replace(/\s+/g, ' '));
    console.log('SOLFA', (await p.locator('.solfa-system').first().innerText()).split('\n').slice(0, 4).join(' / ').replace(/\s+/g, ' '));
    await p.locator('.score').screenshot({ path: 'omr.png' });
  }
  await b.close();
})();
