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
