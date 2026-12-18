import { describe, expect, it } from 'vitest';
import { omrToScore, parseToken } from '../src/music/omr';

describe('lecture de partition par l’IA', () => {
  it('lit les jetons de notes', () => {
    expect(parseToken('G4:4')).toEqual({ pitch: 67, dur: 4, tie: false });
    expect(parseToken('F#4:2~')).toEqual({ pitch: 66, dur: 2, tie: true });
    expect(parseToken('Bb3:8')).toEqual({ pitch: 58, dur: 8, tie: false });
    expect(parseToken('r:16')).toEqual({ pitch: null, dur: 16, tie: false });
    expect(parseToken('H4:4')).toBeNull();
  });
  it('convertit en partition à 4 voix avec levée et paroles', () => {
    const { score, warnings } = omrToScore({
      title: 'Vers toi', key: { fifths: 1, mode: 'major' }, time: { beats: 6, beatType: 8 }, tempo: 60, pickup: 2,
      voices: { S: ['D4:2', 'G4:4', 'A4:2'], A: ['D4:2', 'D4:4', 'D4:2'], T: ['B3:2', 'B3:4', 'C4:2'], B: ['G2:2', 'G3:4', 'D3:2'] },
      lyrics: ['Vers', 'toi,', 'Sei-'],
    });
    expect(warnings).toEqual([]);
    expect(score.meter).toBe('6/8');
    expect(score.key).toEqual({ tonic: 7, mode: 'major' });
    expect(score.tempo).toBe(40);
    // La levée finit la première mesure.
    expect(score.voices.S.find((n) => n.pitch === 62)!.start).toBe(10);
    expect(score.voices.B!.length).toBeGreaterThan(0);
    expect(score.lyrics).toBe('Vers toi, Sei-');
  });
});

describe('format mesure par mesure', () => {
  it('détecte la levée et ajuste les mesures fausses', () => {
    const { score, warnings } = omrToScore({
      key: { fifths: 1 }, time: { beats: 6, beatType: 8 }, tempo: 60,
      voices: { S: [['D4:2'], ['G4:6', 'A4:4', 'G4:2'], ['B4:6', 'A4:4']], B: [['G2:2'], ['G2:12'], ['D3:12']] },
    });
    // Levée d'une croche : le ré tombe sur la dernière croche de la mesure 1.
    expect(score.voices.S.find((n) => n.pitch === 62)!.start).toBe(10);
    expect(score.voices.S.find((n) => n.pitch === 67)!.start).toBe(12);
    // La 3e mesure du soprano ne faisait que 10 doubles croches : complétée par un silence.
    expect(score.voices.S.filter((n) => n.start >= 24 && n.start < 36).reduce((s, n) => s + n.dur, 0)).toBe(12);
    expect(warnings.join(' ')).toMatch(/ajustées/);
  });
});

describe('unité de durée', () => {
  it('corrige une partition écrite en croches au lieu de doubles croches', () => {
    const { score, warnings } = omrToScore({
      time: { beats: 6, beatType: 8 },
      voices: { S: [['D4:1'], ['G4:3', 'A4:2', 'G4:1'], ['B4:3', 'A4:3']] },
    });
    expect(warnings).toEqual([]);
    expect(score.voices.S.find((n) => n.pitch === 67)).toMatchObject({ start: 12, dur: 6 });
  });
});
