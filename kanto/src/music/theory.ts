// Théorie : orthographe des notes, armures, noms d'accords, sol-fa.
import type { Key } from './types';

const LETTERS = ['C', 'D', 'E', 'F', 'G', 'A', 'B'] as const;
const LETTER_PC = [0, 2, 4, 5, 7, 9, 11];
const FR_LETTERS = ['do', 'ré', 'mi', 'fa', 'sol', 'la', 'si'];

const MAJOR_STEPS = [0, 2, 4, 5, 7, 9, 11];
const MINOR_STEPS = [0, 2, 3, 5, 7, 8, 10];

/** Orthographe de la tonique : [lettre 0-6, altération]. */
const MAJOR_TONIC: Record<number, [number, number]> = {
  0: [0, 0], 1: [1, -1], 2: [1, 0], 3: [2, -1], 4: [2, 0], 5: [3, 0],
  6: [3, 1], 7: [4, 0], 8: [5, -1], 9: [5, 0], 10: [6, -1], 11: [6, 0],
};
const MINOR_TONIC: Record<number, [number, number]> = {
  0: [0, 0], 1: [0, 1], 2: [1, 0], 3: [2, -1], 4: [2, 0], 5: [3, 0],
  6: [3, 1], 7: [4, 0], 8: [4, 1], 9: [5, 0], 10: [6, -1], 11: [6, 0],
};

export interface Spelled {
  /** Indice de lettre 0-6 (C…B). */
  letter: number;
  /** Altération : -1 bémol, 0 naturel, +1 dièse. */
  alter: number;
  /** Octave scientifique (4 = octave du do central). */
  octave: number;
  /** Degré dans la gamme (0-6). */
  degree: number;
  /** Altération par rapport à la gamme (0 = note de la gamme). */
  chroma: number;
}

function mod(n: number, m: number): number {
  return ((n % m) + m) % m;
}

export function tonicSpelling(key: Key): [number, number] {
  return (key.mode === 'major' ? MAJOR_TONIC : MINOR_TONIC)[key.tonic];
}

function scaleSteps(key: Key): number[] {
  return key.mode === 'major' ? MAJOR_STEPS : MINOR_STEPS;
}

/** Altération de chaque lettre dans l'armure (indice = lettre C…B). */
export function keySignature(key: Key): number[] {
  const [tl] = tonicSpelling(key);
  const steps = scaleSteps(key);
  const sig = new Array(7).fill(0);
  for (let i = 0; i < 7; i++) {
    const letter = (tl + i) % 7;
    const pc = mod(key.tonic + steps[i], 12);
    let alter = pc - LETTER_PC[letter];
    if (alter > 6) alter -= 12;
    if (alter < -6) alter += 12;
    sig[letter] = alter;
  }
  return sig;
}

/**
 * Choix du degré pour une classe de hauteur : [degré, altération par rapport à la gamme].
 * Les notes hors gamme suivent l'usage : 4e haussée, 7e abaissée, 7e haussée en mineur…
 */
function degreeOf(pc: number, key: Key): [number, number] {
  const rel = mod(pc - key.tonic, 12);
  const steps = scaleSteps(key);
  const idx = steps.indexOf(rel);
  if (idx >= 0) return [idx, 0];
  if (key.mode === 'major') {
    switch (rel) {
      case 1: return [0, 1]; // do#  (de)
      case 3: return [2, -1]; // mib (ma)
      case 6: return [3, 1]; // fa#  (fe)
      case 8: return [4, 1]; // sol# (se)
      case 10: return [6, -1]; // sib (ta)
    }
  } else {
    switch (rel) {
      case 1: return [1, -1]; // 2e abaissée
      case 4: return [2, 1]; // tierce picarde
      case 6: return [3, 1]; // 4e haussée
      case 9: return [5, 1]; // 6e haussée (mineur mélodique)
      case 11: return [6, 1]; // sensible
    }
  }
  return [0, 0];
}

export function spell(midi: number, key: Key): Spelled {
  const pc = mod(midi, 12);
  const [degree, chroma] = degreeOf(pc, key);
  const [tl] = tonicSpelling(key);
  const letter = (tl + degree) % 7;
  let alter = pc - LETTER_PC[letter];
  if (alter > 6) alter -= 12;
  if (alter < -6) alter += 12;
  const octave = Math.floor((midi - alter) / 12) - 1;
  return { letter, alter, octave, degree, chroma };
}

export function letterName(letter: number, alter: number): string {
  return LETTERS[letter] + (alter > 0 ? '#'.repeat(alter) : 'b'.repeat(-alter));
}

/** Nom de note en français, ex. « fa# 4 ». */
export function frenchName(midi: number, key: Key): string {
  const s = spell(midi, key);
  return FR_LETTERS[s.letter] + (s.alter > 0 ? '#' : s.alter < 0 ? 'b' : '') + s.octave;
}

/** Nom de la tonalité en français, ex. « Sol majeur ». */
export function keyNameFr(key: Key): string {
  const [l, a] = tonicSpelling(key);
  const n = FR_LETTERS[l];
  return n.charAt(0).toUpperCase() + n.slice(1) + (a > 0 ? ' dièse' : a < 0 ? ' bémol' : '') +
    (key.mode === 'major' ? ' majeur' : ' mineur');
}

/** Tonalité au format ABC, ex. « G », « Em », « Bb ». */
export function keyAbc(key: Key): string {
  const [l, a] = tonicSpelling(key);
  return LETTERS[l] + (a > 0 ? '#' : a < 0 ? 'b' : '') + (key.mode === 'minor' ? 'm' : '');
}

// ---------------- Sol-fa (tonic sol-fa, do mobile, mineur en « la ») ----------------

const SOLFA = ['d', 'r', 'm', 'f', 's', 'l', 't'];
const SOLFA_RAISED: Record<string, string> = { d: 'de', r: 'ri', f: 'fe', s: 'se', l: 'le', m: 'm', t: 't' };
const SOLFA_LOWERED: Record<string, string> = { r: 'ra', m: 'ma', s: 'ba', l: 'lo', t: 'ta', d: 'd', f: 'f' };

/** Classe de hauteur du « do » (doh) de la tonalité : tonique en majeur, tonique + 3 en mineur. */
export function dohPc(key: Key): number {
  return key.mode === 'major' ? key.tonic : mod(key.tonic + 3, 12);
}

/** Syllabe sol-fa sans marque d'octave, ex. « s », « fe », « ta ». */
export function solfaSyllable(midi: number, key: Key): string {
  const s = spell(midi, key);
  const idx = key.mode === 'major' ? s.degree : (s.degree + 5) % 7;
  const base = SOLFA[idx];
  if (s.chroma > 0) return SOLFA_RAISED[base];
  if (s.chroma < 0) return SOLFA_LOWERED[base];
  return base;
}

/**
 * Choisit l'octave de référence du « do » pour une voix,
 * de façon à minimiser les marques d'octave.
 */
export function referenceDoh(pitches: number[], key: Key): number {
  const pc = dohPc(key);
  if (pitches.length === 0) return 60 + mod(pc - 60, 12);
  let best = 60;
  let bestCost = Infinity;
  for (let oct = 2; oct <= 6; oct++) {
    const doh = 12 * (oct + 1) + pc;
    let cost = 0;
    for (const p of pitches) {
      // Les notes juste sous le do (t₁, l₁, s₁) sont courantes : on les pénalise moins.
      if (p < doh) cost += p >= doh - 5 ? 0.6 : 1;
      else if (p >= doh + 12) cost += 1;
    }
    if (cost < bestCost) {
      bestCost = cost;
      best = doh;
    }
  }
  return best;
}

/** Syllabe sol-fa avec marques d'octave : d' (au-dessus), s₁ (en dessous). */
export function solfa(midi: number, key: Key, doh: number): string {
  const s = solfaSyllable(midi, key);
  // On compare la hauteur « orthographiée » au do de référence.
  const diff = midi - doh;
  // Les notes altérées vers le haut (ex. « t » quand la sensible) restent dans l'octave de leur degré.
  const octave = Math.floor(diff / 12);
  if (octave > 0) return s + "'".repeat(octave);
  if (octave < 0) return s + '₁'.repeat(-octave);
  return s;
}

// ---------------- Accords ----------------

export type ChordQuality = 'maj' | 'min' | 'dim' | 'dom7' | 'maj7' | 'm7';

export const CHORD_INTERVALS: Record<ChordQuality, number[]> = {
  maj: [0, 4, 7],
  min: [0, 3, 7],
  dim: [0, 3, 6],
  dom7: [0, 4, 7, 10],
  maj7: [0, 4, 7, 11],
  m7: [0, 3, 7, 10],
};

/** Analyse un nom d'accord (« F#m7 », « Bbmaj7 »…) : [racine (classe de hauteur), qualité]. */
export function parseChordName(name: string): [number, ChordQuality] | null {
  const m = /^([A-G])([#b]?)(maj7|m7|m|dim|7)?$/.exec(name);
  if (!m) return null;
  const root = mod([0, 2, 4, 5, 7, 9, 11]['CDEFGAB'.indexOf(m[1])] + (m[2] === '#' ? 1 : m[2] === 'b' ? -1 : 0), 12);
  const q: ChordQuality = m[3] === 'maj7' ? 'maj7' : m[3] === 'm7' ? 'm7' : m[3] === 'm' ? 'min' : m[3] === 'dim' ? 'dim' : m[3] === '7' ? 'dom7' : 'maj';
  return [root, q];
}

export function chordName(rootPc: number, quality: ChordQuality, key: Key): string {
  const s = spell(60 + mod(rootPc - 60, 12), key);
  let alter = s.alter;
  let letter = s.letter;
  // Racines chromatiques (accords de dominante secondaire) : orthographe simple.
  if (Math.abs(alter) > 1) {
    letter = LETTER_PC.indexOf(rootPc) >= 0 ? LETTER_PC.indexOf(rootPc) : letter;
    alter = 0;
  }
  const base = letterName(letter, alter);
  switch (quality) {
    case 'maj': return base;
    case 'min': return base + 'm';
    case 'dim': return base + 'dim';
    case 'dom7': return base + '7';
    case 'maj7': return base + 'maj7';
    case 'm7': return base + 'm7';
  }
}

export { mod };
