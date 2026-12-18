import { describe, expect, it } from 'vitest';
import { harmonize } from '../src/music/harmonize';
import { layoutMeasures } from '../src/music/quantize';
import { scoreToAbc, splitDuration } from '../src/music/abc';
import { solfaTable } from '../src/music/solfaTable';
import { solfa, referenceDoh, keyNameFr, keyAbc } from '../src/music/theory';
import { syllabify, lyricTokens } from '../src/music/lyrics';
import type { Key, Note, Score } from '../src/music/types';
import abcjs from 'abcjs';

const G: Key = { tonic: 7, mode: 'major' };
const mel = (pairs: [number, number][]): Note[] => {
  let t = 0;
  return pairs.map(([p, d]) => { const n = { pitch: p, start: t, dur: d }; t += d; return n; });
};
// Au clair de la lune, en sol, en ticks.
const CLAIR = layoutMeasures(mel([[67,4],[67,4],[67,4],[69,4],[71,8],[69,8],[67,4],[71,4],[69,4],[69,4],[67,16]]), '4/4');

describe('harmonisation SATB', () => {
  const h = harmonize(CLAIR, G, '4/4', 'temps');
  const at = (notes: Note[], t: number) => notes.find((n) => n.start <= t && n.start + n.dur > t)?.pitch ?? null;

  it('respecte les tessitures et l’ordre des voix', () => {
    for (let t = 0; t < 64; t += 4) {
      const s = at(CLAIR, t)!, a = at(h.A, t)!, te = at(h.T, t)!, b = at(h.B, t)!;
      expect(s).toBeGreaterThan(a);
      expect(a).toBeGreaterThan(te);
      expect(te).toBeGreaterThan(b);
      expect(a).toBeGreaterThanOrEqual(55); expect(a).toBeLessThanOrEqual(74);
      expect(te).toBeGreaterThanOrEqual(48); expect(te).toBeLessThanOrEqual(67);
      expect(b).toBeGreaterThanOrEqual(40); expect(b).toBeLessThanOrEqual(62);
    }
  });

  it('commence et finit sur l’accord de tonique, avec une cadence', () => {
    const names = h.chords.map((c) => c.name);
    expect(names[0]).toBe('G');
    expect(names[names.length - 1]).toBe('G');
    expect(['D', 'D7']).toContain(names[names.length - 5]);
  });

  it('évite les quintes et octaves parallèles', () => {
    const times = Array.from({ length: 16 }, (_, i) => i * 4);
    const chord = (t: number) => [at(CLAIR, t)!, at(h.A, t)!, at(h.T, t)!, at(h.B, t)!];
    let parallels = 0;
    for (let k = 1; k < times.length; k++) {
      const p = chord(times[k - 1]), n = chord(times[k]);
      for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
        if (p[i] === n[i] || p[j] === n[j]) continue;
        const a = ((p[i] - p[j]) % 12 + 12) % 12, b = ((n[i] - n[j]) % 12 + 12) % 12;
        if ((a === 7 && b === 7) || (a === 0 && b === 0)) parallels++;
      }
    }
    expect(parallels).toBe(0);
  });

  it('produit une partition ABC valide avec paroles et sol-fa', () => {
    const score: Score = {
      title: 'Au clair de la lune', tempo: 90, meter: '4/4', key: G,
      voices: { S: CLAIR, A: layoutMeasures(h.A, '4/4'), T: layoutMeasures(h.T, '4/4'), B: layoutMeasures(h.B, '4/4') },
      chords: h.chords, lyrics: 'Au clair de la lu-ne mon a-mi Pier-rot',
    };
    const abc = scoreToAbc(score, { showChords: true, showLyrics: true, showSolfa: true, programs: { S: 52, A: 52, T: 52, B: 52 } });
    const tune = abcjs.parseOnly(abc)[0] as any;
    expect(tune.warnings ?? []).toEqual([]);
    const sopr = tune.lines[0].staff[0].voices[0].filter((e: any) => e.el_type === 'note' && e.pitches);
    expect(sopr[0].lyric.map((l: any) => l.syllable)).toEqual(['Au', 'd']);
    expect(sopr[4].lyric.map((l: any) => l.syllable)).toEqual(['lu', 'm']);
  });
});

describe('théorie et sol-fa', () => {
  it('nomme les notes en sol-fa avec les octaves', () => {
    const doh = referenceDoh([67, 69, 71, 72, 74], G);
    expect(doh).toBe(67);
    expect([67, 69, 71, 72, 74, 79, 62, 66].map((m) => solfa(m, G, doh))).toEqual(['d', 'r', 'm', 'f', 's', "d'", 's₁', 't₁']);
  });
  it('gère le mineur en « la » et la sensible', () => {
    const am: Key = { tonic: 9, mode: 'minor' };
    const doh = referenceDoh([69, 71, 72, 74, 76], am);
    expect([69, 71, 72, 68].map((m) => solfa(m, am, doh))).toEqual(['l₁', 't₁', 'd', 'se₁']);
    expect(keyNameFr(am)).toBe('La mineur');
    expect(keyAbc({ tonic: 10, mode: 'major' })).toBe('Bb');
  });
  it('produit le tableau sol-fa', () => {
    const score: Score = { title: '', tempo: 90, meter: '4/4', key: G, voices: { S: CLAIR }, lyrics: '' };
    const row = solfaTable(score)[0].measures;
    expect(row[0]).toBe('d : d : d : r');
    expect(row[1]).toBe('m : - : r : -');
    expect(row[3]).toBe('d : - : - : -');
  });
});

describe('outils', () => {
  it('découpe les durées en valeurs écrivables', () => {
    expect(splitDuration(0, 10, 4)).toEqual([8, 2]);
    expect(splitDuration(2, 6, 4)).toEqual([2, 4]);
    expect(splitDuration(0, 12, 4)).toEqual([12]);
  });
  it('découpe les paroles en syllabes', () => {
    expect(syllabify('lumière')).toEqual(['lu', 'miè', 're']);
    expect(syllabify('alléluia')).toEqual(['al', 'lé', 'luia']);
    expect(syllabify('chanter')).toEqual(['chan', 'ter']);
    expect(syllabify('Pier-rot')).toEqual(['Pier', 'rot']);
    expect(lyricTokens('Gloi-re _ à Dieu').map((t) => t.text)).toEqual(['Gloi', 're', '_', 'à', 'Dieu']);
  });
});

describe('carte des caractères', () => {
  it('relie chaque note écrite à sa position dans le texte ABC', async () => {
    const { scoreToAbcWithMap } = await import('../src/music/abc');
    const score: Score = { title: 't', tempo: 90, meter: '4/4', key: G, voices: { S: CLAIR, B: CLAIR.map((n) => ({ ...n, pitch: n.pitch! - 24 })) }, lyrics: '' };
    const { abc, map } = scoreToAbcWithMap(score, { showChords: false, showLyrics: false, showSolfa: false });
    const first = map.find((m) => m.voice === 'S' && m.index === 0)!;
    expect(abc.slice(first.start, first.end)).toBe('G4');
    const bass = map.find((m) => m.voice === 'B' && m.index === 4)!;
    expect(abc.slice(bass.start, bass.end)).toBe('B,,8');
    const tune = abcjs.parseOnly(abc)[0] as any;
    const n = tune.lines[0].staff[1].voices[0].filter((e: any) => e.el_type === 'note')[4];
    // abcjs peut inclure l'espace qui suit la barre : on compare par recouvrement.
    expect(n.startChar <= bass.start && n.endChar >= bass.end).toBe(true);
  });
});

describe('paroles en langues du Bénin', () => {
  it('reconnaît ɛ ɔ et les consonnes gb, kp, xw', () => {
    expect(syllabify('sɔgbɛ')).toEqual(['sɔ', 'gbɛ']);
    expect(syllabify('Akpɔ')).toEqual(['A', 'kpɔ']);
    expect(syllabify('xwélé')).toEqual(['xwé', 'lé']);
  });
});
