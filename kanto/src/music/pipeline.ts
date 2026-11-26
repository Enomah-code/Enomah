// Chaîne complète : notes détectées + réglages -> partition.
import { harmonize, sopranoOctaveShift, type HarmonicRhythm } from './harmonize';
import { detectKey } from './key';
import { layoutMeasures, quantizeNotes, type Precision } from './quantize';
import { mod } from './theory';
import type { Key, MeterId, RawNote, Score } from './types';

export interface Settings {
  title: string;
  tempo: number;
  meter: MeterId;
  /** Instant (s) du premier temps dans l'enregistrement. */
  offset: number;
  precision: Precision;
  /** Tonalité imposée (sinon détectée). */
  keyOverride: Key | null;
  /** Transposition en demi-tons. */
  transpose: number;
  /** Corrige les notes hors gamme vers la note de la gamme la plus proche. */
  snapToScale: boolean;
  harmonize: boolean;
  rhythm: HarmonicRhythm;
  lyrics: string;
}

export const DEFAULT_SETTINGS: Settings = {
  title: '',
  tempo: 80,
  meter: '4/4',
  offset: 0,
  precision: 'croche',
  keyOverride: null,
  transpose: 0,
  snapToScale: true,
  harmonize: false,
  rhythm: 'temps',
  lyrics: '',
};

const MAJOR = [0, 2, 4, 5, 7, 9, 11];
const MINOR = [0, 2, 3, 5, 7, 8, 10, 11]; // avec la sensible

function snap(raw: RawNote[], key: Key): RawNote[] {
  const scale = key.mode === 'major' ? MAJOR : MINOR;
  return raw.map((n) => {
    if (scale.includes(mod(n.midi - key.tonic, 12))) return n;
    const exact = n.exact ?? n.midi;
    const up = n.midi + 1;
    const down = n.midi - 1;
    const upOk = scale.includes(mod(up - key.tonic, 12));
    const downOk = scale.includes(mod(down - key.tonic, 12));
    let midi = n.midi;
    if (upOk && downOk) midi = exact >= n.midi ? up : down;
    else if (upOk) midi = up;
    else if (downOk) midi = down;
    return { ...n, midi };
  });
}

export function buildScore(raw: RawNote[], s: Settings): { score: Score; detectedKey: Key } {
  const q0 = quantizeNotes(raw, { tempo: s.tempo, meter: s.meter, offset: s.offset, precision: s.precision });
  const detectedKey = detectKey(q0.map((n) => [n.pitch as number, n.dur]));
  const baseKey = s.keyOverride ?? detectedKey;
  const source = s.snapToScale ? snap(raw, baseKey) : raw;
  const q = s.snapToScale
    ? quantizeNotes(source, { tempo: s.tempo, meter: s.meter, offset: s.offset, precision: s.precision })
    : q0;

  const key: Key = { tonic: mod(baseKey.tonic + s.transpose, 12), mode: baseKey.mode };
  const shift = sopranoOctaveShift(q.map((n) => ({ ...n, pitch: (n.pitch as number) + s.transpose })));
  const melody = q.map((n) => ({ ...n, pitch: (n.pitch as number) + s.transpose + shift }));
  const S = layoutMeasures(melody, s.meter);

  const score: Score = { title: s.title, tempo: s.tempo, meter: s.meter, key, voices: { S }, lyrics: s.lyrics };
  if (s.harmonize && melody.length) {
    const h = harmonize(S, key, s.meter, s.rhythm);
    score.voices.A = layoutMeasures(h.A, s.meter);
    score.voices.T = layoutMeasures(h.T, s.meter);
    score.voices.B = layoutMeasures(h.B, s.meter);
    score.chords = h.chords;
  }
  return { score, detectedKey };
}
