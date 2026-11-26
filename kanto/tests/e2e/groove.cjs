const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  const p = await b.newPage({ viewport: { width: 1100, height: 1000 } });
  p.on('pageerror', e => console.log('PAGEERROR ' + e.message));
  await p.goto(process.env.URL || 'http://localhost:4173');
  await p.click('text=Exemple');
  const state = () => p.evaluate(() => { const s = window.__kantoLastSynth; return s.flattened.tracks.map(t => { const n = t.filter(e => e.pitch !== undefined); const prog = t.find(e => e.cmd === 'program'); return n.length + '/' + (prog && prog.instrument); }); });
  const play = async (label) => { await p.click('button.play'); await p.waitForSelector('button.play.playing', { timeout: 30000 }); console.log(label, JSON.stringify(await state())); await p.click('button.play'); await p.waitForSelector('button.play.idle'); };
  await p.selectOption('label:has-text("Style du chant") select', 'zouk');
  await play('zouk mélodie seule + accompagnement');
  await p.click('text=Harmoniser à 4 voix (SATB)');
  await play('zouk 4 voix + accompagnement');
  await p.selectOption('label:has-text("Style du chant") select', 'agbadja');
  await play('agbadja');
  await p.locator('#partition').screenshot({ path: 'zouk.png' });
  await b.close();
})();
