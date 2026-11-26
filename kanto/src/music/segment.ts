// Transforme la courbe de hauteur en notes distinctes.
import type { PitchFrame, RawNote } from './types';

export interface SegmentOptions {
  /** Durée minimale d'une note (s). */
  minNote?: number;
  /** Écart (demi-tons) au-delà duquel on change de note. */
  changeThreshold?: number;
  /** Nombre de fenêtres consécutives nécessaires pour confirmer un changement. */
  confirmFrames?: number;
  /** Trou de silence toléré à l'intérieur d'une note (fenêtres). */
  maxGap?: number;
}

function median(values: number[]): number {
  const s = [...values].sort((a, b) => a - b);
  const m = Math.floor(s.length / 2);
  return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
}

/** Écart d'accordage global du chanteur (en demi-tons, entre -0,5 et 0,5). */
export function tuningOffset(frames: PitchFrame[]): number {
  let x = 0;
  let y = 0;
  for (const f of frames) {
    if (f.midi == null) continue;
    const a = 2 * Math.PI * (f.midi - Math.round(f.midi));
    x += Math.cos(a);
    y += Math.sin(a);
  }
  if (x === 0 && y === 0) return 0;
  return Math.atan2(y, x) / (2 * Math.PI);
}

export function segmentNotes(frames: PitchFrame[], opts: SegmentOptions = {}): RawNote[] {
  const minNote = opts.minNote ?? 0.07;
  const thr = opts.changeThreshold ?? 0.6;
  const confirm = opts.confirmFrames ?? 4;
  const maxGap = opts.maxGap ?? 2;
  if (frames.length === 0) return [];
  const hop = frames.length > 1 ? frames[1].t - frames[0].t : 0.01;

  // 1. Correction d'accordage + filtre médian (lisse le vibrato et les erreurs isolées).
  const offset = tuningOffset(frames);
  const pitch: (number | null)[] = frames.map((f) => (f.midi == null ? null : f.midi - offset));
  const smooth: (number | null)[] = pitch.map((p, i) => {
    if (p == null) return null;
    const w: number[] = [];
    for (let k = i - 2; k <= i + 2; k++) {
      const v = pitch[k];
      if (v != null) w.push(v);
    }
    return median(w);
  });

  // 2. Découpage en segments chantés (on tolère de courts trous).
  const notes: RawNote[] = [];
  let cur: { startIdx: number; endIdx: number; values: number[] } | null = null;
  let pendingIdx = -1;
  let pendingValues: number[] = [];
  let gap = 0;
  let peakRms = 0;

  const close = () => {
    if (!cur) return;
    const start = frames[cur.startIdx].t - hop / 2;
    const end = frames[cur.endIdx].t + hop / 2;
    if (end - start >= minNote && cur.values.length >= 3) {
      // Hauteur = médiane du cœur de la note (on ignore l'attaque et la chute).
      const n = cur.values.length;
      const core = cur.values.slice(Math.floor(n * 0.2), Math.max(Math.floor(n * 0.2) + 1, Math.ceil(n * 0.85)));
      const exact = median(core);
      notes.push({ start, end, midi: Math.round(exact), exact });
    }
    cur = null;
  };

  for (let i = 0; i < frames.length; i++) {
    const p = smooth[i];
    if (p == null) {
      gap++;
      if (gap > maxGap) {
        close();
        pendingIdx = -1;
        pendingValues = [];
      }
      continue;
    }
    gap = 0;
    if (!cur) {
      cur = { startIdx: i, endIdx: i, values: [p] };
      peakRms = frames[i].rms;
      continue;
    }

    // Ré-articulation sur la même hauteur : chute nette du volume puis remontée.
    const rms = frames[i].rms;
    peakRms = Math.max(peakRms * 0.995, rms);
    const center = median(cur.values.slice(-25));
    if (Math.abs(p - center) > thr) {
      if (pendingIdx < 0) pendingIdx = i;
      pendingValues.push(p);
      if (pendingValues.length >= confirm) {
        // Changement confirmé : la nouvelle note commence au premier écart.
        cur.endIdx = pendingIdx - 1;
        close();
        cur = { startIdx: pendingIdx, endIdx: i, values: [...pendingValues] };
        peakRms = rms;
        pendingIdx = -1;
        pendingValues = [];
      }
    } else {
      if (pendingValues.length) {
        cur.values.push(...pendingValues);
        pendingIdx = -1;
        pendingValues = [];
      }
      // Détection d'une ré-attaque (ex. « la la la » sur la même note).
      const prevRms = frames[i - 1]?.rms ?? rms;
      if (prevRms < peakRms * 0.35 && rms > prevRms * 1.8 && i - cur.startIdx > 8) {
        cur.endIdx = i - 1;
        close();
        cur = { startIdx: i, endIdx: i, values: [p] };
        peakRms = rms;
        continue;
      }
      cur.values.push(p);
      cur.endIdx = i;
    }
  }
  close();
  return notes;
}
