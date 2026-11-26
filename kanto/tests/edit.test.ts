import { describe, expect, it } from 'vitest';
import { setPitch, setDuration, toggleDot, toggleTie, moveDiatonic, pitchFromLetter, toLogical, addMeasure, removeLastMeasure } from '../src/music/edit';
import { layoutMeasures } from '../src/music/quantize';
import type { Key, Note, Score } from '../src/music/types';

const G: Key = { tonic: 7, mode: 'major' };
const seq = (pairs: [number | null, number][]): Note[] => { let t = 0; return layoutMeasures(pairs.map(([p, d]) => { const n = { pitch: p, start: t, dur: d }; t += d; return n; }), '4/4'); };
const flat = (notes: Note[]) => notes.map((n) => [n.pitch, n.start, n.dur, n.tieNext ? 'T' : '']);

describe('édition', () => {
  const mel = seq([[67, 4], [69, 4], [71, 4], [72, 4], [74, 16]]);
  it('change la hauteur', () => {
    const r = setPitch(mel, 1, 70, '4/4');
    expect(r.notes[1].pitch).toBe(70);
  });
  it('transforme une note en silence et fusionne les silences', () => {
    let r = setPitch(mel, 1, null, '4/4');
    r = setPitch(r.notes, 2, null, '4/4');
    expect(flat(r.notes).slice(0, 3)).toEqual([[67, 0, 4, ''], [null, 4, 8, ''], [72, 12, 4, '']]);
  });
  it('allonge une note en écrasant la suite (voix alignées)', () => {
    const r = setDuration(mel, 0, 8, '4/4');
    expect(flat(r.notes).slice(0, 3)).toEqual([[67, 0, 8, ''], [71, 8, 4, ''], [72, 12, 4, '']]);
    expect(r.notes.reduce((s, n) => s + n.dur, 0)).toBe(32);
  });
  it('raccourcit une note et laisse un silence', () => {
    const r = setDuration(mel, 0, 2, '4/4');
    expect(flat(r.notes).slice(0, 3)).toEqual([[67, 0, 2, ''], [null, 2, 2, ''], [69, 4, 4, '']]);
  });
  it('une note qui dépasse la barre est liée', () => {
    const r = setDuration(mel, 3, 8, '4/4');
    expect(flat(r.notes).slice(3, 5)).toEqual([[72, 12, 4, 'T'], [72, 16, 4, '']]);
    // La note liée reste une seule note logique.
    expect(toLogical(r.notes).logical[3]).toMatchObject({ pitch: 72, dur: 8 });
  });
  it('ajoute un point', () => {
    const r = toggleDot(mel, 0, '4/4');
    expect(flat(r.notes).slice(0, 2)).toEqual([[67, 0, 6, ''], [69, 6, 2, '']]);
  });
  it('lie deux notes identiques', () => {
    const m = seq([[67, 4], [67, 4], [null, 8]]);
    const r = toggleTie(m, 0, '4/4');
    expect(r.notes[0].tieNext).toBe(true);
  });
  it('déplace par degrés de la gamme et place une lettre', () => {
    expect(moveDiatonic(67, 1, G)).toBe(69);
    expect(moveDiatonic(67, -1, G)).toBe(66); // fa# en sol majeur
    expect(pitchFromLetter('F', G, 67)).toBe(66);
    expect(pitchFromLetter('c', G, 67)).toBe(72);
  });
  it('ajoute et retire une mesure', () => {
    const s: Score = { title: '', tempo: 80, meter: '4/4', key: G, voices: { S: mel }, lyrics: '' };
    const a = addMeasure(s);
    expect(a.voices.S.reduce((x, n) => x + n.dur, 0)).toBe(48);
    expect(removeLastMeasure(a).voices.S.reduce((x, n) => x + n.dur, 0)).toBe(32);
  });
});
