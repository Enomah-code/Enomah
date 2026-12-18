import { describe, expect, it } from 'vitest';
import { analyzePitch } from '../src/music/pitch';
import { segmentNotes } from '../src/music/segment';
import { detectKey } from '../src/music/key';
import { buildScore, DEFAULT_SETTINGS } from '../src/music/pipeline';
import { estimateTempo } from '../src/music/quantize';
import { synthVoice, type SungNote } from './synth';

// « Au clair de la lune » (domaine public), en sol majeur.
const G4 = 67, A4 = 69, B4 = 71, C5 = 72, D5 = 74;
const CLAIR: SungNote[] = [
  { midi: G4, beats: 1 }, { midi: G4, beats: 1 }, { midi: G4, beats: 1 }, { midi: A4, beats: 1 },
  { midi: B4, beats: 2 }, { midi: A4, beats: 2 },
  { midi: G4, beats: 1 }, { midi: B4, beats: 1 }, { midi: A4, beats: 1 }, { midi: A4, beats: 1 },
  { midi: G4, beats: 4 },
];

describe('chaîne audio -> notes', () => {
  it('retrouve les notes d’une voix avec vibrato et léger faux', () => {
    const { samples, sampleRate } = synthVoice(CLAIR, { tempo: 90, detune: 0.3 });
    const frames = analyzePitch(samples, sampleRate);
    const notes = segmentNotes(frames);
    expect(notes.map((n) => n.midi)).toEqual(CLAIR.map((n) => n.midi));
    expect(detectKey(notes.map((n) => [n.midi, n.end - n.start]))).toEqual({ tonic: 7, mode: 'major' });
  });

  it('marche aussi pour une voix d’homme (une octave plus bas)', () => {
    const low = CLAIR.map((n) => ({ ...n, midi: n.midi - 12 }));
    const { samples, sampleRate } = synthVoice(low, { tempo: 90, detune: -0.25, sampleRate: 44100 });
    const notes = segmentNotes(analyzePitch(samples, sampleRate));
    expect(notes.map((n) => n.midi)).toEqual(low.map((n) => n.midi));
  });

  it('met en rythme avec le métronome', () => {
    const { samples, sampleRate } = synthVoice(CLAIR, { tempo: 90, lead: 0.5 });
    const raw = segmentNotes(analyzePitch(samples, sampleRate));
    const { score } = buildScore(raw, { ...DEFAULT_SETTINGS, tempo: 90, offset: 0.5 });
    const S = score.voices.S.filter((n) => n.pitch != null);
    // Les notes liées sont découpées aux barres : on compare les débuts et durées en ticks.
    expect(S.map((n) => [n.pitch, n.start, n.dur])).toEqual([
      [67, 0, 4], [67, 4, 4], [67, 8, 4], [69, 12, 4],
      [71, 16, 8], [69, 24, 8],
      [67, 32, 4], [71, 36, 4], [69, 40, 4], [69, 44, 4],
      [67, 48, 16],
    ]);
  });

  it('estime le tempo sans métronome', () => {
    const { samples, sampleRate } = synthVoice(CLAIR, { tempo: 96, lead: 0.3 });
    const raw = segmentNotes(analyzePitch(samples, sampleRate));
    const { tempo } = estimateTempo(raw, '4/4');
    expect(Math.abs(tempo - 96)).toBeLessThanOrEqual(5);
  });
});
