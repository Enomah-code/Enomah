const { chromium } = require('playwright');
const fs = require('fs');
const URL = process.env.URL || 'http://localhost:4173';
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1100, height: 1000 }, acceptDownloads: true });
  const p = await ctx.newPage();
  p.on('pageerror', e => console.log('PAGEERROR ' + e.message));
  const clickNote = async (sel, i) => { const el = p.locator(sel).nth(i); await el.evaluate(e => e.scrollIntoView({ block: 'center' })); const bb = await el.boundingBox(); await p.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); await p.waitForTimeout(150); };
  const info = () => p.locator('.editor-info').innerText();
  const solfa0 = () => p.locator('.solfa-system').first().locator('tr').first().innerText();
  await p.goto(URL);
  await p.click('text=Exemple');
  await p.waitForSelector('.score svg');
  console.log('avant:', (await solfa0()).replace(/\s+/g, ' '));
  // clic sur la 2e note du soprano
  await clickNote('.score svg .abcjs-note.abcjs-v0', 1);
  console.log('sélection:', await info());
  await p.keyboard.press('ArrowUp'); await p.keyboard.press('ArrowUp');
  console.log('après ↑↑:', await info());
  await p.keyboard.press('6');
  console.log('blanche:', (await solfa0()).replace(/\s+/g, ' '));
  await p.keyboard.press('Delete');
  console.log('silence:', (await solfa0()).replace(/\s+/g, ' '), '|', await info());
  await p.keyboard.press('Control+z'); await p.keyboard.press('Control+z'); await p.keyboard.press('Control+z'); await p.keyboard.press('Control+z');
  console.log('4 annulations:', (await solfa0()).replace(/\s+/g, ' '));
  await p.click('text=Harmoniser à 4 voix (SATB)');
  await clickNote('.score svg .abcjs-note.abcjs-v1', 0);
  console.log('alto:', await info());
  await p.keyboard.press('ArrowDown');
  console.log('alto ↓:', await info());
  await p.locator('.editor').screenshot({ path: 'editor-bar.png' });
  await p.locator('#partition').screenshot({ path: 'editor.png' });
  // export MusicXML
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('text=MusicXML (MuseScore)')]);
  const path = __dirname + '/export.musicxml'; await dl.saveAs(path);
  console.log('export:', fs.statSync(path).size, 'octets');
  // partition vierge + saisie de lettres
  await p.click('text=Écrire une partition');
  await p.waitForTimeout(300);
  for (const k of ['5', 'c', 'd', 'e', 'f', '6', 'g', 'g', 'a', 'a', 'a', 'a', '7', 'g']) await p.keyboard.press(k);
  console.log('vierge:', (await solfa0()).replace(/\s+/g, ' '));
  // réimport du MusicXML exporté
  await p.setInputFiles('label:has-text("Importer une partition") input', path);
  await p.waitForTimeout(800);
  console.log('réimport:', await p.locator('.chips').innerText().then(t => t.replace(/\s+/g, ' ')), '| titre:', await p.inputValue('input[type=text]'));
  await b.close();
})();
