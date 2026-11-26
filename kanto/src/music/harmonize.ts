// Harmonisation à 4 voix (soprano, alto, ténor, basse) par règles d'harmonie classique.
// 1) choix des accords (programmation dynamique sur les enchaînements),
// 2) choix des positions des voix (conduite des voix : mouvements conjoints,
//    pas de quintes ni d'octaves parallèles, tessitures respectées).
import { meterInfo } from './meter';
import { CHORD_INTERVALS, chordName, mod, type ChordQuality } from './theory';
import type { ChordSlot, Key, MeterId, Note } from './types';

export type HarmonicRhythm = 'temps' | 'demi' | 'mesure';

export interface ChordDef {
  /** Racine relative à la tonique (demi-tons). */
  root: number;
  quality: ChordQuality;
  /** Fonction : T tonique, S sous-dominante, D dominante, X dominante secondaire. */
  fn: 'T' | 'S' | 'D' | 'X';
  /** Coût de base (les accords courants sont moins chers). */
  cost: number;
  /** Pour une dominante secondaire : racine de l'accord visé. */
  target?: number;
  label: string;
}

const MAJOR_CHORDS: ChordDef[] = [
  { root: 0, quality: 'maj', fn: 'T', cost: 0, label: 'I' },
  { root: 5, quality: 'maj', fn: 'S', cost: 0.2, label: 'IV' },
  { root: 7, quality: 'maj', fn: 'D', cost: 0.2, label: 'V' },
  { root: 7, quality: 'dom7', fn: 'D', cost: 0.7, label: 'V7' },
  { root: 9, quality: 'min', fn: 'T', cost: 0.5, label: 'vi' },
  { root: 2, quality: 'min', fn: 'S', cost: 0.5, label: 'ii' },
  { root: 4, quality: 'min', fn: 'T', cost: 0.9, label: 'iii' },
  { root: 2, quality: 'maj', fn: 'X', cost: 1.2, target: 7, label: 'V/V' },
  { root: 4, quality: 'maj', fn: 'X', cost: 1.4, target: 9, label: 'V/vi' },
  { root: 10, quality: 'maj', fn: 'S', cost: 1.5, label: 'bVII' },
];

const MINOR_CHORDS: ChordDef[] = [
  { root: 0, quality: 'min', fn: 'T', cost: 0, label: 'i' },
  { root: 5, quality: 'min', fn: 'S', cost: 0.2, label: 'iv' },
  { root: 7, quality: 'maj', fn: 'D', cost: 0.2, label: 'V' },
  { root: 7, quality: 'dom7', fn: 'D', cost: 0.7, label: 'V7' },
  { root: 8, quality: 'maj', fn: 'T', cost: 0.5, label: 'VI' },
  { root: 3, quality: 'maj', fn: 'T', cost: 0.6, label: 'III' },
  { root: 10, quality: 'maj', fn: 'D', cost: 0.8, label: 'VII' },
  { root: 2, quality: 'dim', fn: 'S', cost: 1.0, label: 'ii°' },
  { root: 7, quality: 'min', fn: 'D', cost: 1.2, label: 'v' },
  { root: 5, quality: 'maj', fn: 'S', cost: 1.2, label: 'IV' },
];

/** Couleur « septièmes » : gospel, jazz, bossa, zouk, funk. */
const MAJOR_SEVENTHS: ChordDef[] = [
  { root: 0, quality: 'maj7', fn: 'T', cost: 0.1, label: 'Imaj7' },
  { root: 0, quality: 'maj', fn: 'T', cost: 0.4, label: 'I' },
  { root: 5, quality: 'maj7', fn: 'S', cost: 0.2, label: 'IVmaj7' },
  { root: 2, quality: 'm7', fn: 'S', cost: 0.2, label: 'ii7' },
  { root: 7, quality: 'dom7', fn: 'D', cost: 0.1, label: 'V7' },
  { root: 9, quality: 'm7', fn: 'T', cost: 0.3, label: 'vi7' },
  { root: 4, quality: 'm7', fn: 'T', cost: 0.6, label: 'iii7' },
  { root: 2, quality: 'dom7', fn: 'X', cost: 0.9, target: 7, label: 'V7/V' },
  { root: 4, quality: 'dom7', fn: 'X', cost: 1.0, target: 9, label: 'V7/vi' },
  { root: 9, quality: 'dom7', fn: 'X', cost: 1.1, target: 2, label: 'V7/ii' },
];
const MINOR_SEVENTHS: ChordDef[] = [
  { root: 0, quality: 'm7', fn: 'T', cost: 0.1, label: 'i7' },
  { root: 0, quality: 'min', fn: 'T', cost: 0.4, label: 'i' },
  { root: 5, quality: 'm7', fn: 'S', cost: 0.2, label: 'iv7' },
  { root: 7, quality: 'dom7', fn: 'D', cost: 0.1, label: 'V7' },
  { root: 8, quality: 'maj7', fn: 'T', cost: 0.3, label: 'VImaj7' },
  { root: 3, quality: 'maj7', fn: 'T', cost: 0.4, label: 'IIImaj7' },
  { root: 10, quality: 'dom7', fn: 'D', cost: 0.6, label: 'VII7' },
];

export type ChordColour = 'triads' | 'sevenths';

function transitionCost(a: ChordDef, b: ChordDef): number {
  if (a === b) return 0.15;
  if (a.root === b.root) return 0.15; // V -> V7 par exemple
  if (a.fn === 'X') return b.root === a.target ? -0.3 : 2;
  if (b.fn === 'X') return 0.2;
  switch (a.fn) {
    case 'T':
      return 0;
    case 'S':
      if (b.fn === 'D') return -0.2;
      if (b.fn === 'T') return b.root === 0 ? 0.1 : 0.4; // cadence plagale permise
      return 0.2;
    case 'D':
      if (b.fn === 'T') return b.root === 0 ? -0.6 : 0.2; // V -> I, ou cadence rompue
      if (a.quality === 'dom7') return 2.5;
      return 1.5; // rétrogradation V -> IV
  }
  return 0;
}

export interface Slot {
  start: number;
  dur: number;
  /** Notes de la mélodie dans la case : [hauteur, durée dans la case]. */
  mel: [number, number][];
  /** Note de soprano au début de la case (ou la plus longue). */
  main: number | null;
  /** Vrai si la note du début de case est tenue depuis la case précédente. */
  held: boolean;
}

export function buildSlots(soprano: Note[], meter: MeterId, rhythm: HarmonicRhythm): Slot[] {
  const mi = meterInfo(meter);
  const size =
    rhythm === 'mesure'
      ? mi.measureTicks
      : rhythm === 'demi'
        ? mi.measureTicks % 2 === 0 && mi.id !== '3/4'
          ? mi.measureTicks / 2
          : mi.measureTicks
        : mi.beatTicks;
  const total = soprano.reduce((mx, n) => Math.max(mx, n.start + n.dur), 0);
  const slots: Slot[] = [];
  for (let s = 0; s < total; s += size) {
    const e = Math.min(total, s + size);
    const mel: [number, number][] = [];
    let main: number | null = null;
    let held = false;
    for (const n of soprano) {
      if (n.pitch == null) continue;
      const o = Math.min(e, n.start + n.dur) - Math.max(s, n.start);
      if (o <= 0) continue;
      mel.push([n.pitch, o]);
      if (n.start <= s && n.start + n.dur > s) {
        main = n.pitch;
        held = n.start < s;
      }
    }
    // Note liée depuis la mesure précédente : elle est tenue aussi.
    if (!held && main != null) {
      const prev = soprano.find((n) => n.start + n.dur === s && n.tieNext && n.pitch === main);
      if (prev) held = true;
    }
    if (main == null && mel.length) main = mel.reduce((a, b) => (b[1] > a[1] ? b : a))[0];
    slots.push({ start: s, dur: e - s, mel, main, held });
  }
  return slots;
}

export function chordPcs(c: ChordDef, key: Key): number[] {
  return CHORD_INTERVALS[c.quality].map((i) => mod(key.tonic + c.root + i, 12));
}

function melodyCost(slot: Slot, pcs: number[]): number {
  if (slot.main == null) return 0;
  let cost = pcs.includes(mod(slot.main, 12)) ? 0 : 8;
  const total = slot.mel.reduce((s, m) => s + m[1], 0) || 1;
  for (const [p, d] of slot.mel) {
    const w = d / total;
    cost += pcs.includes(mod(p, 12)) ? -1.2 * w : 1.8 * w;
  }
  return cost;
}

export function chooseChords(slots: Slot[], key: Key, exclude: string[] = [], colour: ChordColour = 'triads'): (ChordDef | null)[] {
  const base = colour === 'sevenths' ? (key.mode === 'major' ? MAJOR_SEVENTHS : MINOR_SEVENTHS) : key.mode === 'major' ? MAJOR_CHORDS : MINOR_CHORDS;
  const vocab = base.filter((c) => !exclude.includes(c.label));
  const pcs = vocab.map((c) => chordPcs(c, key));
  const sung = slots.map((s, i) => (s.main != null ? i : -1)).filter((i) => i >= 0);
  if (sung.length === 0) return slots.map(() => null);

  const n = sung.length;
  const K = vocab.length;
  const dp: number[][] = Array.from({ length: n }, () => new Array(K).fill(Infinity));
  const back: number[][] = Array.from({ length: n }, () => new Array(K).fill(-1));

  for (let i = 0; i < n; i++) {
    const slot = slots[sung[i]];
    for (let k = 0; k < K; k++) {
      let local = vocab[k].cost + melodyCost(slot, pcs[k]);
      if (i === 0 && vocab[k].root !== 0) local += 1.2; // commencer sur la tonique
      if (i === n - 1) local += vocab[k].root === 0 && vocab[k].fn === 'T' ? -2 : 3; // finir sur la tonique
      if (i === 0) {
        dp[0][k] = local;
        continue;
      }
      for (let j = 0; j < K; j++) {
        let t = dp[i - 1][j] + transitionCost(vocab[j], vocab[k]) + local;
        // Sur une note tenue, on garde de préférence le même accord.
        if (slot.held && sung[i - 1] === sung[i] - 1) t += j === k ? -0.3 : 1.2;
        // Cadence parfaite à la fin : V -> I.
        if (i === n - 1 && vocab[j].fn === 'D' && vocab[j].root === 7 && vocab[k].root === 0) t -= 1;
        if (t < dp[i][k]) {
          dp[i][k] = t;
          back[i][k] = j;
        }
      }
    }
  }
  let k = dp[n - 1].indexOf(Math.min(...dp[n - 1]));
  const picked: number[] = new Array(n);
  for (let i = n - 1; i >= 0; i--) {
    picked[i] = k;
    k = back[i][k];
  }
  const result: (ChordDef | null)[] = slots.map(() => null);
  sung.forEach((slotIdx, i) => (result[slotIdx] = vocab[picked[i]]));
  return result;
}

// ---------------- Positions des voix ----------------

export const RANGE = {
  A: [55, 74], // sol3 – ré5
  T: [48, 67], // do3 – sol4
  B: [40, 62], // mi2 – ré4
} as const;

interface Voicing {
  s: number;
  a: number;
  t: number;
  b: number;
  cost: number;
}

function voicingsFor(chord: ChordDef, soprano: number, key: Key): Voicing[] {
  const pcs = chordPcs(chord, key);
  const root = pcs[0];
  const third = pcs[1];
  const fifth = pcs[2];
  const seventh = pcs[3];
  const leading = mod(key.tonic + 11, 12);
  const out: Voicing[] = [];
  const inChord = (m: number) => pcs.includes(mod(m, 12));

  for (let b = RANGE.B[0]; b <= RANGE.B[1]; b++) {
    const bpc = mod(b, 12);
    let invCost: number;
    if (bpc === root) invCost = 0;
    else if (bpc === third && chord.quality !== 'dom7' && chord.quality !== 'dim') invCost = 1.6;
    else if (bpc === third && chord.quality === 'dim') invCost = 0; // ii° se joue au 1er renversement
    else continue;
    if (chord.quality === 'dim' && bpc === root) invCost = 2;
    for (let t = Math.max(RANGE.T[0], b); t <= RANGE.T[1]; t++) {
      if (!inChord(t) || t - b > 19 || t <= b) continue;
      for (let a = Math.max(RANGE.A[0], t + 1); a <= RANGE.A[1]; a++) {
        if (!inChord(a) || a - t > 12 || a >= soprano || soprano - a > 12) continue;
        const notes = [soprano, a, t, b].map((m) => mod(m, 12));
        const has = (pc: number) => notes.includes(pc);
        if (!has(root) || !has(third)) continue;
        if (seventh !== undefined && !has(seventh)) continue;
        let cost = invCost;
        if (!has(fifth)) cost += seventh !== undefined ? 0.2 : 0.8;
        const count = (pc: number) => notes.filter((x) => x === pc).length;
        if (count(leading) > 1) cost += 4; // sensible doublée
        if (chord.quality === 'maj' && count(third) > 1 && bpc === root) cost += 1; // tierce doublée
        if (chord.quality === 'dom7' && count(seventh!) > 1) cost += 4;
        // Tessitures confortables.
        if (t > 64) cost += 0.4;
        if (a > 72) cost += 0.4;
        if (b < 43) cost += 0.3;
        out.push({ s: soprano, a, t, b, cost });
      }
    }
  }
  out.sort((x, y) => x.cost - y.cost);
  return out.slice(0, 160);
}

function motionCost(p: Voicing, n: Voicing, pc: ChordDef, nc: ChordDef, key: Key): number {
  let cost = 0;
  const inner: (keyof Voicing)[] = ['a', 't'];
  for (const v of inner) {
    const d = Math.abs((n[v] as number) - (p[v] as number));
    cost += d * 0.25;
    if (d > 4) cost += 1;
    if (d > 7) cost += 3;
  }
  const db = Math.abs(n.b - p.b);
  cost += db * 0.06;
  if (db > 12) cost += 3;
  if (db === 6 || db === 10 || db === 11) cost += 1.5; // intervalles difficiles à chanter

  // Quintes et octaves parallèles (y compris par mouvement contraire déguisé).
  const voices: (keyof Voicing)[] = ['s', 'a', 't', 'b'];
  for (let i = 0; i < 4; i++) {
    for (let j = i + 1; j < 4; j++) {
      const pi = p[voices[i]] as number;
      const pj = p[voices[j]] as number;
      const ni = n[voices[i]] as number;
      const nj = n[voices[j]] as number;
      if (pi === ni && pj === nj) continue;
      const before = mod(pi - pj, 12);
      const after = mod(ni - nj, 12);
      if ((before === 7 && after === 7) || (before === 0 && after === 0)) {
        if (pi !== ni && pj !== nj) cost += 10;
      }
    }
  }
  // Octave / quinte directe aux voix extrêmes avec saut au soprano.
  const outer = mod(n.s - n.b, 12);
  if ((outer === 0 || outer === 7) && Math.sign(n.s - p.s) === Math.sign(n.b - p.b) && n.s !== p.s && Math.abs(n.s - p.s) > 2) {
    cost += 2;
  }
  // Chevauchements de voix.
  if (n.a > p.s || n.t > p.a || n.b > p.t || n.a < p.t || n.t < p.b) cost += 1.5;

  // Résolution de la sensible et de la septième de dominante.
  if (pc.fn === 'D' && nc.fn === 'T' && nc.root === 0) {
    const leading = mod(key.tonic + 11, 12);
    for (const v of inner) {
      const from = p[v] as number;
      const to = n[v] as number;
      if (mod(from, 12) === leading && to !== from + 1) cost += 1.2;
    }
    if (pc.quality === 'dom7') {
      const seventh = mod(key.tonic + 7 + 10, 12);
      for (const v of inner) {
        const from = p[v] as number;
        const to = n[v] as number;
        if (mod(from, 12) === seventh && !(to === from - 1 || to === from - 2)) cost += 2;
      }
    }
  }
  return cost;
}

export interface Harmonization {
  A: Note[];
  T: Note[];
  B: Note[];
  chords: ChordSlot[];
}

/** Ramène la mélodie dans la tessiture de soprano (par octaves). */
export function sopranoOctaveShift(soprano: Note[]): number {
  const pitches = soprano.filter((n) => n.pitch != null).map((n) => n.pitch as number);
  if (!pitches.length) return 0;
  const sorted = [...pitches].sort((a, b) => a - b);
  const med = sorted[Math.floor(sorted.length / 2)];
  let shift = 0;
  while (med + shift < 64) shift += 12;
  while (med + shift > 75) shift -= 12;
  return shift;
}

export function harmonize(soprano: Note[], key: Key, meter: MeterId, rhythm: HarmonicRhythm): Harmonization {
  const slots = buildSlots(soprano, meter, rhythm);
  const chords = chooseChords(slots, key);

  // Programmation dynamique sur les positions, case chantée par case chantée.
  const idx = slots.map((s, i) => (chords[i] && s.main != null ? i : -1)).filter((i) => i >= 0);
  const cands = idx.map((i) => voicingsFor(chords[i]!, slots[i].main!, key));
  // Repli si aucune position possible (mélodie très grave ou très aiguë).
  cands.forEach((c, k) => {
    if (c.length === 0) {
      const i = idx[k];
      const s = slots[i].main!;
      const pcs = chordPcs(chords[i]!, key);
      const near = (target: number) => {
        let best = target;
        for (let d = 0; d < 12; d++) {
          if (pcs.includes(mod(target - d, 12))) { best = target - d; break; }
        }
        return best;
      };
      const a = near(s - 3);
      const t = near(a - 3);
      const b = near(Math.min(t - 3, 52));
      c.push({ s, a, t, b, cost: 50 });
    }
  });

  const picked: Voicing[] = [];
  if (idx.length) {
    const dp: number[][] = cands.map((c) => new Array(c.length).fill(Infinity));
    const back: number[][] = cands.map((c) => new Array(c.length).fill(-1));
    cands[0].forEach((v, k) => (dp[0][k] = v.cost));
    for (let i = 1; i < cands.length; i++) {
      const pc = chords[idx[i - 1]]!;
      const nc = chords[idx[i]]!;
      for (let k = 0; k < cands[i].length; k++) {
        const v = cands[i][k];
        for (let j = 0; j < cands[i - 1].length; j++) {
          if (dp[i - 1][j] === Infinity) continue;
          const c = dp[i - 1][j] + motionCost(cands[i - 1][j], v, pc, nc, key) + v.cost;
          if (c < dp[i][k]) {
            dp[i][k] = c;
            back[i][k] = j;
          }
        }
      }
    }
    const last = dp[dp.length - 1];
    let k = last.indexOf(Math.min(...last));
    for (let i = cands.length - 1; i >= 0; i--) {
      picked[i] = cands[i][k];
      k = back[i][k];
    }
  }

  const byVoice: Record<'A' | 'T' | 'B', Note[]> = { A: [], T: [], B: [] };
  const chordSlots: ChordSlot[] = [];
  let p = 0;
  slots.forEach((slot, i) => {
    const c = chords[i];
    if (c && slot.main != null) {
      const v = picked[p++];
      byVoice.A.push({ pitch: v.a, start: slot.start, dur: slot.dur });
      byVoice.T.push({ pitch: v.t, start: slot.start, dur: slot.dur });
      byVoice.B.push({ pitch: v.b, start: slot.start, dur: slot.dur });
      chordSlots.push({ start: slot.start, dur: slot.dur, name: chordName(key.tonic + c.root, c.quality, key) });
    } else {
      for (const v of ['A', 'T', 'B'] as const) byVoice[v].push({ pitch: null, start: slot.start, dur: slot.dur });
      chordSlots.push({ start: slot.start, dur: slot.dur, name: null });
    }
  });

  // Fusion des notes répétées dans une même mesure (lecture plus simple).
  const m = meterInfo(meter).measureTicks;
  const nameAt = new Map(chordSlots.map((c) => [c.start, c.name]));
  const merge = (notes: Note[], sameChord = false) => {
    const out: Note[] = [];
    for (const n of notes) {
      const prev = out[out.length - 1];
      if (
        prev && prev.pitch === n.pitch &&
        Math.floor(prev.start / m) === Math.floor(n.start / m) &&
        prev.start + prev.dur === n.start &&
        (!sameChord || nameAt.get(n.start) === nameAt.get(prev.start))
      ) {
        prev.dur += n.dur;
      } else out.push({ ...n });
    }
    return out;
  };
  return { A: merge(byVoice.A), T: merge(byVoice.T), B: merge(byVoice.B, true), chords: chordSlots };
}
