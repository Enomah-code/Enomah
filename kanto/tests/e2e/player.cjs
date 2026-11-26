// Test du lecteur dans Chromium (Playwright). Lancer : URL=http://localhost:4173 node tests/e2e/player.cjs
// Nécessite tests/e2e/voice.wav (voix de synthèse) pour le scénario d'enregistrement.
const { chromium } = require('playwright');
const URL = process.env.URL || 'http://localhost:4173';
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-audio-capture=' + __dirname + '/voice.wav%noloop'] });
  const ctx = await b.newContext({ permissions: ['microphone'] });
  const p = await ctx.newPage();
  p.on('pageerror', e => console.log('PAGEERROR '+e.message));
  const state = () => p.evaluate(() => { const s = window.__kantoLastSynth; if (!s) return null; return s.flattened.tracks.map(t => { const n = t.filter(e => e.pitch !== undefined); const prog = t.find(e => e.cmd === 'program'); return n.length + ' notes/prog ' + (prog && prog.instrument) + (n.length && n.every(e => e.volume === 0) ? ' (muet)' : ''); }); });
  const playCheck = async (label) => {
    const t0 = Date.now();
    await p.click('button.play');
    const sawLoading = await p.locator('button.play.loading').count();
    await p.waitForSelector('button.play.playing', { timeout: 20000 });
    const ms = Date.now() - t0;
    await p.waitForTimeout(1500);
    console.log(label, '| chargement visible:', sawLoading > 0, '| démarré en', ms, 'ms |', JSON.stringify(await state()), '| notes surlignées:', await p.locator('.score .playing').count());
    await p.click('button.play'); // arrêter
    await p.waitForSelector('button.play.idle');
  };
  await p.goto(URL);
  await p.click('text=Essayer avec un exemple');
  await playCheck('1. mélodie seule');
  await p.click('text=Harmoniser à 4 voix (SATB)'); await p.waitForTimeout(400);
  await playCheck('2. 4 voix ensemble');
  await p.selectOption('label:has-text("Instrument") select', '0');
  await playCheck('3. piano');
  await p.click('button.voice:has-text("Alto")');
  await playCheck('4. alto coupé');
  await p.click('text=Toutes ensemble');
  // Lecture puis harmonisation pendant la lecture : doit s'arrêter
  await p.click('button.play'); await p.waitForSelector('button.play.playing', { timeout: 20000 });
  await p.selectOption('label:has-text("Changement d\'accord") select', 'mesure');
  await p.waitForTimeout(300);
  console.log('5. changement pendant lecture -> état:', await p.getAttribute('button.play', 'class'));
  // Nouvel enregistrement
  await p.click('button.rec'); await p.waitForTimeout(15500); await p.click('button:has-text("Arrêter")');
  await p.waitForSelector('.chips', { timeout: 20000 }); await p.waitForTimeout(500);
  console.log('6. après enregistrement, titre:', await p.inputValue('input[type=text]'), '| harmonisé:', await p.locator('button.big.on').count());
  await playCheck('6. lecture du nouvel enregistrement');
  await b.close();
})();
