// Détection de la tonalité (profils de Krumhansl-Kessler).
import type { Key } from './types';

const MAJOR_PROFILE = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88];
const MINOR_PROFILE = [6.33, 2.68, 3.52, 5.38, 2.6, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17];

function correlation(a: number[], b: number[]): number {
  const n = a.length;
  const ma = a.reduce((s, v) => s + v, 0) / n;
  const mb = b.reduce((s, v) => s + v, 0) / n;
  let num = 0;
  let da = 0;
  let db = 0;
  for (let i = 0; i < n; i++) {
    num += (a[i] - ma) * (b[i] - mb);
    da += (a[i] - ma) ** 2;
    db += (b[i] - mb) ** 2;
  }
  return da && db ? num / Math.sqrt(da * db) : 0;
}

/**
 * Trouve la tonalité la plus probable.
 * @param notes liste de [hauteur MIDI, durée]
 */
export function detectKey(notes: [number, number][]): Key {
  const hist = new Array(12).fill(0);
  for (const [p, d] of notes) hist[((p % 12) + 12) % 12] += d;
  // La dernière note pèse un peu plus : une mélodie finit souvent sur la tonique.
  if (notes.length) {
    const [last, d] = notes[notes.length - 1];
    hist[((last % 12) + 12) % 12] += d * 0.5;
  }
  let best: Key = { tonic: 0, mode: 'major' };
  let bestScore = -Infinity;
  for (let tonic = 0; tonic < 12; tonic++) {
    for (const mode of ['major', 'minor'] as const) {
      const prof = mode === 'major' ? MAJOR_PROFILE : MINOR_PROFILE;
      const rotated = hist.map((_, i) => hist[(i + tonic) % 12]);
      // Léger avantage au majeur, plus fréquent dans les chants.
      const score = correlation(rotated, prof) + (mode === 'major' ? 0.02 : 0);
      if (score > bestScore) {
        bestScore = score;
        best = { tonic, mode };
      }
    }
  }
  return best;
}
