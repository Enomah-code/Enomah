// Exemple intégré : « Au clair de la lune » (chanson traditionnelle, domaine public).
import type { RawNote } from './music/types';

export const DEMO_TEMPO = 90;
export const DEMO_TITLE = 'Au clair de la lune';
export const DEMO_LYRICS =
  'Au clair de la lu-ne mon a-mi Pier-rot prê-te-moi ta plu-me pour é-crire un mot ' +
  'Ma chan-delle est mor-te je n\'ai plus de feu ou-vre-moi ta por-te pour l\'a-mour de Dieu';

const D4 = 62, E4 = 64, Fs4 = 66, G4 = 67, A4 = 69, B4 = 71, E5 = 76;
const PHRASE: [number, number][] = [
  [G4, 1], [G4, 1], [G4, 1], [A4, 1], [B4, 2], [A4, 2],
  [G4, 1], [B4, 1], [A4, 1], [A4, 1], [G4, 4],
];
const MIDDLE: [number, number][] = [
  [A4, 1], [A4, 1], [A4, 1], [A4, 1], [E5, 2], [E5, 2],
  [A4, 1], [G4, 1], [Fs4, 1], [E4, 1], [D4, 4],
];

export function demoNotes(): RawNote[] {
  const beat = 60 / DEMO_TEMPO;
  const seq = [...PHRASE, ...PHRASE, ...MIDDLE, ...PHRASE];
  const out: RawNote[] = [];
  let t = 0;
  for (const [m, b] of seq) {
    // Petites imprécisions pour imiter une vraie voix.
    const jitter = (Math.sin(out.length * 12.9898) * 0.5) * 0.04;
    out.push({ start: t + jitter, end: t + b * beat * 0.9, midi: m, exact: m });
    t += b * beat;
  }
  return out;
}
