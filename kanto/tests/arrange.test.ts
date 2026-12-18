import { describe, expect, it } from 'vitest';
import { arrange } from '../src/music/arrange';
import { layoutMeasures } from '../src/music/quantize';
import { scoreToAbc } from '../src/music/abc';
import abcjs from 'abcjs';
import type { Key, Note } from '../src/music/types';

const G: Key = { tonic: 7, mode: 'major' };
const mel = (pairs: [number | null, number][], meter: any = '4/4'): Note[] => { let t = 0; return layoutMeasures(pairs.map(([p, d]) => { const n = { pitch: p, start: t, dur: d }; t += d; return n; }), meter); };
// Au clair de la lune (sol majeur)
const CLAIR = mel([[67,4],[67,4],[67,4],[69,4],[71,8],[69,8],[67,4],[71,4],[69,4],[69,4],[67,16]]);
// Mélodie en 6/8, sol majeur, avec notes de passage
const SIX = mel([[71,4],[72,2],[74,4],[72,2],[71,6],[69,6],[67,2],[69,2],[71,2],[72,4],[69,2],[67,12]], '6/8');

describe('style chorale béninoise', () => {
  for (const [name, S, meter] of [['4/4', CLAIR, '4/4'], ['6/8', SIX, '6/8']] as const) {
    const h = arrange(S, G, meter, 'temps', 'benin');
    it(`${name} : les 4 voix chantent sur le rythme de la mélodie`, () => {
      expect(h.A.map((n) => [n.start, n.dur])).toEqual(S.map((n) => [n.start, n.dur]));
      expect(h.B.map((n) => [n.start, n.dur])).toEqual(S.map((n) => [n.start, n.dur]));
    });
    it(`${name} : ordre et tessitures respectés, alto surtout en tierces`, () => {
      let thirds = 0, count = 0;
      S.forEach((n, i) => {
        if (n.pitch == null) return;
        const a = h.A[i].pitch!, t = h.T[i].pitch!, b = h.B[i].pitch!;
        expect(n.pitch).toBeGreaterThan(a); expect(a).toBeGreaterThan(t); expect(t).toBeGreaterThan(b);
        expect(b).toBeGreaterThanOrEqual(40); expect(a).toBeLessThanOrEqual(74);
        count++; if (n.pitch - a === 3 || n.pitch - a === 4) thirds++;
      });
      expect(thirds / count).toBeGreaterThan(0.5);
    });
    it(`${name} : finit sur la tonique grave`, () => {
      const last = h.B.filter((n) => n.pitch != null).pop()!;
      expect(last.pitch! % 12).toBe(7);
      expect(last.pitch!).toBeLessThanOrEqual(55);
    });
  }
});

describe('style Hanyé', () => {
  it('produit des ostinatos et une basse tenue, partition valide', () => {
    const h = arrange(SIX, G, '6/8', 'temps', 'hanye');
    expect(h.T.filter((n) => n.pitch != null).length).toBeGreaterThan(SIX.length);
    const abc = scoreToAbc({ title: '', tempo: 100, meter: '6/8', key: G, voices: { S: SIX, A: layoutMeasures(h.A, '6/8'), T: layoutMeasures(h.T, '6/8'), B: layoutMeasures(h.B, '6/8') }, chords: h.chords, lyrics: '' }, { showChords: true, showLyrics: false, showSolfa: true });
    expect((abcjs.parseOnly(abc)[0] as any).warnings ?? []).toEqual([]);
  });
});

describe('cantique', () => {
  it('donne une harmonie valide', () => {
    const h = arrange(CLAIR, G, '4/4', 'temps', 'cantique');
    expect(h.chords[0].name).toBe('G');
    expect(h.B.filter((n) => n.pitch != null).pop()!.pitch! % 12).toBe(7);
  });
});
