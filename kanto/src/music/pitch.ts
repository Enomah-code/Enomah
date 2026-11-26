// Détection de la hauteur de la voix (algorithme de McLeod, bibliothèque « pitchy »).
import { PitchDetector } from 'pitchy';
import type { PitchFrame } from './types';

export interface PitchOptions {
  /** Pas d'analyse en secondes (défaut 10 ms). */
  hop?: number;
  /** Clarté minimale (0-1) pour considérer une fenêtre comme chantée. */
  minClarity?: number;
}

export function freqToMidi(f: number): number {
  return 69 + 12 * Math.log2(f / 440);
}

export function midiToFreq(m: number): number {
  return 440 * Math.pow(2, (m - 69) / 12);
}

/** Analyse un signal mono et renvoie une hauteur toutes les ~10 ms. */
export function analyzePitch(
  samples: Float32Array,
  sampleRate: number,
  opts: PitchOptions = {},
): PitchFrame[] {
  const hop = Math.max(1, Math.round(sampleRate * (opts.hop ?? 0.01)));
  // Fenêtre d'environ 45 ms : assez longue pour une voix de basse (~80 Hz).
  const win = sampleRate > 30000 ? 2048 : 1024;
  const minClarity = opts.minClarity ?? 0.88;
  const frames: PitchFrame[] = [];
  if (samples.length < win) return frames;

  const detector = PitchDetector.forFloat32Array(win);
  detector.minVolumeDecibels = -60;

  const raw: { t: number; f: number; c: number; rms: number }[] = [];
  for (let i = 0; i + win <= samples.length; i += hop) {
    const frame = samples.subarray(i, i + win);
    let sum = 0;
    for (let k = 0; k < win; k++) sum += frame[k] * frame[k];
    const rms = Math.sqrt(sum / win);
    const [f, c] = rms > 1e-4 ? detector.findPitch(frame, sampleRate) : [0, 0];
    raw.push({ t: (i + win / 2) / sampleRate, f, c, rms });
  }

  // Seuil de volume relatif : ignore le bruit de fond.
  const sorted = raw.map((r) => r.rms).sort((a, b) => a - b);
  const p95 = sorted[Math.floor(sorted.length * 0.95)] ?? 0;
  const threshold = Math.max(0.002, p95 * 0.08);

  for (const r of raw) {
    const voiced = r.c >= minClarity && r.f >= 60 && r.f <= 1300 && r.rms >= threshold;
    frames.push({ t: r.t, midi: voiced ? freqToMidi(r.f) : null, rms: r.rms });
  }
  return frames;
}
