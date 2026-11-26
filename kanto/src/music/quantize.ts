// Mise en rythme : place les notes détectées sur la grille de la mesure.
import { meterInfo, tickSeconds } from './meter';
import type { MeterId, Note, RawNote } from './types';

export type Precision = 'croche' | 'double';

export interface QuantizeOptions {
  tempo: number;
  meter: MeterId;
  /** Instant (s) du premier temps de la mesure 1 dans l'enregistrement. */
  offset: number;
  precision?: Precision;
}

/** Notes mises en rythme, sans silences ni découpe aux barres de mesure. */
export function quantizeNotes(raw: RawNote[], o: QuantizeOptions): Note[] {
  const g = o.precision === 'double' ? 1 : 2;
  const ts = tickSeconds(o.tempo, o.meter);
  const toGrid = (sec: number) => Math.round((sec - o.offset) / ts / g) * g;

  type Q = { pitch: number; start: number; end: number; len: number };
  const qs: Q[] = [];
  for (const n of raw) {
    if (n.end <= o.offset) continue;
    const start = Math.max(0, toGrid(n.start));
    const end = Math.max(start + g, toGrid(n.end));
    const q = { pitch: n.midi, start, end, len: n.end - n.start };
    const prev = qs[qs.length - 1];
    if (prev && prev.start === start) {
      // Deux notes sur la même case : on garde la plus longue.
      if (q.len > prev.len) qs[qs.length - 1] = q;
      continue;
    }
    qs.push(q);
  }

  const out: Note[] = [];
  for (let i = 0; i < qs.length; i++) {
    const q = qs[i];
    const next = qs[i + 1];
    let end = q.end;
    if (next) {
      if (end > next.start) end = next.start;
      // Petit trou (respiration, consonne) : on prolonge la note (legato).
      else if (next.start - end <= g) end = next.start;
    } else {
      // Dernière note : souvent coupée un peu tôt, on la prolonge jusqu'à la barre si elle en est proche.
      const m = meterInfo(o.meter);
      const barEnd = Math.ceil(end / m.measureTicks) * m.measureTicks;
      if (barEnd - end < m.beatTicks) end = barEnd;
    }
    out.push({ pitch: q.pitch, start: q.start, dur: Math.max(g, end - q.start) });
  }
  return out;
}

/**
 * Complète avec des silences, arrondit à la mesure entière
 * et coupe les notes qui dépassent une barre de mesure (avec liaison).
 */
export function layoutMeasures(notes: Note[], meter: MeterId, minMeasures = 1): Note[] {
  const m = meterInfo(meter).measureTicks;
  const lastEnd = notes.reduce((mx, n) => Math.max(mx, n.start + n.dur), 0);
  const total = Math.max(minMeasures, Math.ceil(lastEnd / m)) * m;

  const filled: Note[] = [];
  let t = 0;
  for (const n of [...notes].sort((a, b) => a.start - b.start)) {
    if (n.start > t) filled.push({ pitch: null, start: t, dur: n.start - t });
    const start = Math.max(n.start, t);
    const dur = n.start + n.dur - start;
    if (dur > 0) filled.push({ ...n, start, dur });
    t = start + dur;
  }
  if (t < total) filled.push({ pitch: null, start: t, dur: total - t });

  const out: Note[] = [];
  for (const n of filled) {
    let s = n.start;
    let remaining = n.dur;
    while (remaining > 0) {
      const barEnd = (Math.floor(s / m) + 1) * m;
      const d = Math.min(remaining, barEnd - s);
      remaining -= d;
      out.push({
        pitch: n.pitch,
        start: s,
        dur: d,
        tieNext: n.pitch != null && (remaining > 0 || (n.tieNext ?? false)) ? true : undefined,
      });
      s += d;
    }
  }
  return out;
}

/**
 * Estime le tempo quand on a chanté sans métronome.
 * Renvoie le tempo (temps / minute) et l'instant du premier temps.
 */
export function estimateTempo(raw: RawNote[], meter: MeterId): { tempo: number; offset: number } {
  if (raw.length < 3) return { tempo: 80, offset: raw[0]?.start ?? 0 };
  const onsets = raw.map((n) => n.start);
  const offset = onsets[0];
  const beatTicks = meterInfo(meter).beatTicks;
  let best = 80;
  let bestScore = Infinity;
  for (let bpm = 50; bpm <= 160; bpm += 1) {
    const beat = 60 / bpm;
    const grid = beat / (beatTicks === 6 ? 3 : 2); // croche
    let err = 0;
    for (const o of onsets) {
      const x = (o - offset) / grid;
      err += Math.abs(x - Math.round(x)) ** 2;
    }
    err /= onsets.length;
    // Préférence douce pour un tempo de chant courant (autour de 90).
    const prior = 0.04 * Math.log2(bpm / 90) ** 2;
    // Les grilles fines « collent » toujours mieux : on pénalise les tempos rapides.
    const score = err + prior + bpm / 6000;
    if (score < bestScore) {
      bestScore = score;
      best = bpm;
    }
  }
  return { tempo: best, offset };
}
