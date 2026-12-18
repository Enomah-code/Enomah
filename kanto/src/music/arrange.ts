// Styles d'harmonisation, tirés de l'étude de partitions de chorales du Bénin
// (messes et chants liturgiques en français, fon, yoruba, baatonu, goun ; psaumes ; Hanyé).
//
// Procédés observés et reproduits :
//  - homorythmie : les 4 voix chantent les paroles sur le même rythme que la mélodie ;
//  - alto en tierces (parfois sixtes) parallèles sous le soprano, y compris sur les notes de passage ;
//  - ténor aigu, souvent en mouvement parallèle avec le soprano (dixièmes, ou mélodie à l'octave) ;
//  - basse sur les fondamentales I, IV, V, qui tient la note tant que l'accord ne change pas,
//    et termine sur la tonique grave ;
//  - vocabulaire simple : I, IV, V(7), ii, vi, et la dominante de la dominante ;
//  - Hanyé : le soliste chante, le chœur répond par des ostinatos rythmiques (percussions vocales)
//    et la basse tient la tonique grave comme un tambour.
import { buildSlots, chooseChords, chordPcs, harmonize, RANGE, type ChordColour, type ChordDef, type HarmonicRhythm, type Harmonization, type Slot } from './harmonize';
import { meterInfo } from './meter';
import { chordName, CHORD_INTERVALS, keySignature, mod, parseChordName } from './theory';
import type { ChordSlot, Key, MeterId, Note } from './types';

export type Texture = 'homophonic' | 'ostinato' | 'held';

/** Accompagnement rythmique joué à l'écoute (percussion + basse + accords). */
export interface Groove {
  /** Motif de percussion : une case par pas (null = silence), réparti sur `bars` mesures. */
  drum?: { steps: (number | null)[]; accents?: number[]; bars?: number };
  /** Motif d'accompagnement abcjs : f = basse, c = accord, b = les deux, z = rien (réparti sur la mesure). */
  gchord?: string;
  /** Instrument des accords (General MIDI) et de la basse. */
  chordProgram?: number;
  bassProgram?: number;
}

export interface StyleDef {
  id: StyleId;
  label: string;
  description: string;
  texture: Texture;
  colour: ChordColour;
  /** Accords exclus du vocabulaire. */
  exclude: string[];
  /** Accompagnement pour les mesures simples (2, 3, 4 temps) et composées (6/8, 12/8). */
  groove?: { simple?: Groove; compound?: Groove };
  /** Mesure conseillée. */
  meterHint?: string;
}

export type StyleId =
  | 'benin' | 'cantique' | 'hanye' | 'agbadja' | 'highlife' | 'slow3' | 'slow4'
  | 'zouk' | 'gospel' | 'reggae' | 'funk' | 'jazz' | 'bossa' | 'salsa' | 'choral';

// Sons de percussion General MIDI.
const AGOGO = 67, COWBELL = 56, RIM = 37, SNARE = 38, CLAP = 39, HAT = 42, RIDE = 51, CLAVES = 75, SHAKER = 70, KICK = 36;
const _ = null;
const SIMPLE_TRIADS = ['iii', 'bVII', 'V/vi', 'v', 'VII'];

// Cloche « gankogui » (motif standard des rythmes en 12/8 d'Afrique de l'Ouest) : x.x.xx.x.x.x
const BELL_12 = [AGOGO, _, AGOGO, _, AGOGO, AGOGO, _, AGOGO, _, AGOGO, _, AGOGO];

export const STYLE_DEFS: StyleDef[] = [
  { id: 'benin', label: 'Chorale béninoise (liturgique)', description: 'Les 4 voix chantent les paroles ensemble, alto en tierces, basse sur les fondamentales.', texture: 'homophonic', colour: 'triads', exclude: SIMPLE_TRIADS },
  { id: 'cantique', label: 'Cantique / psaume', description: 'Écriture liturgique classique, plus d’accords de passage, cadences soignées.', texture: 'homophonic', colour: 'triads', exclude: ['bVII', 'v'],
    groove: { simple: { gchord: 'fccc', chordProgram: 19, bassProgram: 19 }, compound: { gchord: 'fzcfzc', chordProgram: 19, bassProgram: 19 } } },
  { id: 'agbadja', label: 'Agbadja (6/8)', description: 'Rythme traditionnel en 6/8 : cloche gankogui, basse sur les temps, chœur homorythmique.', texture: 'homophonic', colour: 'triads', exclude: SIMPLE_TRIADS, meterHint: '6/8',
    groove: { compound: { drum: { steps: BELL_12, bars: 2 }, gchord: 'fzcfzc', chordProgram: 24, bassProgram: 33 }, simple: { drum: { steps: [AGOGO, _, AGOGO, AGOGO, _, AGOGO, _, AGOGO] }, gchord: 'fzcz', chordProgram: 24, bassProgram: 33 } } },
  { id: 'hanye', label: 'Hanyé (percussions vocales)', description: 'Le soliste chante, le chœur répond par des rythmes et la basse tient la tonique.', texture: 'ostinato', colour: 'triads', exclude: [...SIMPLE_TRIADS, 'ii°', 'V/V'],
    groove: { compound: { drum: { steps: BELL_12, bars: 2 } }, simple: { drum: { steps: [AGOGO, _, AGOGO, AGOGO, _, AGOGO, _, AGOGO] } } } },
  { id: 'highlife', label: 'Highlife (façon africaine)', description: 'Guitares légères, basse dansante, accords simples et lumineux.', texture: 'homophonic', colour: 'triads', exclude: SIMPLE_TRIADS, meterHint: '6/8',
    groove: { compound: { drum: { steps: [COWBELL, _, COWBELL, COWBELL, _, COWBELL] }, gchord: 'fccfcc', chordProgram: 27, bassProgram: 33 }, simple: { drum: { steps: [COWBELL, _, COWBELL, _, COWBELL, COWBELL, _, COWBELL] }, gchord: 'fzcczcfc', chordProgram: 27, bassProgram: 33 } } },
  { id: 'slow3', label: 'Slow à 3 temps', description: 'Balancement lent à trois temps, basse sur le 1er temps, accords sur 2 et 3.', texture: 'homophonic', colour: 'triads', exclude: ['bVII', 'v'], meterHint: '3/4',
    groove: { simple: { drum: { steps: [_, RIM, RIM] }, gchord: 'fcc', chordProgram: 0, bassProgram: 32 } } },
  { id: 'slow4', label: 'Slow à 4 temps (ballade)', description: 'Ballade douce, accords tenus, caisse claire légère sur 2 et 4.', texture: 'homophonic', colour: 'sevenths', exclude: ['V7/ii'], meterHint: '4/4',
    groove: { simple: { drum: { steps: [_, SNARE, _, SNARE], accents: [0, 60, 0, 60] }, gchord: 'fzcz', chordProgram: 4, bassProgram: 32 } } },
  { id: 'zouk', label: 'Zouk', description: 'Kadans 3-3-2, accords enrichis (septièmes), harmonie douce et chaloupée.', texture: 'homophonic', colour: 'sevenths', exclude: [], meterHint: '4/4',
    groove: { simple: { drum: { steps: [RIM, _, _, RIM, _, _, RIM, _] }, gchord: 'fzzcfzcz', chordProgram: 4, bassProgram: 33 } } },
  { id: 'gospel', label: 'Gospel', description: 'Accords riches (septièmes, dominantes secondaires), claquements sur 2 et 4.', texture: 'homophonic', colour: 'sevenths', exclude: [], meterHint: '4/4',
    groove: { simple: { drum: { steps: [_, CLAP, _, CLAP] }, gchord: 'fcfc', chordProgram: 16, bassProgram: 33 }, compound: { drum: { steps: [_, _, _, CLAP, _, _] }, gchord: 'fccfcc', chordProgram: 16, bassProgram: 33 } } },
  { id: 'reggae', label: 'Reggae', description: 'Accords sur les contretemps (skank), « one drop » sur le 3e temps.', texture: 'homophonic', colour: 'triads', exclude: ['V/vi', 'v'], meterHint: '4/4',
    groove: { simple: { drum: { steps: [_, _, _, _, RIM, _, _, _] }, gchord: 'fczczczc', chordProgram: 27, bassProgram: 33 } } },
  { id: 'funk', label: 'Funk', description: 'Charleston en doubles croches, basse syncopée, accords de septième.', texture: 'homophonic', colour: 'sevenths', exclude: [], meterHint: '4/4',
    groove: { simple: { drum: { steps: Array(16).fill(HAT), accents: [100, 50, 70, 50, 100, 50, 70, 50, 100, 50, 70, 50, 100, 50, 70, 50] }, gchord: 'fzcfzzczfzcfzczz', chordProgram: 27, bassProgram: 36 } } },
  { id: 'jazz', label: 'Jazz', description: 'Accords de septième, enchaînements ii-V-I, cymbale « ding-dinga ».', texture: 'homophonic', colour: 'sevenths', exclude: [], meterHint: '4/4',
    groove: { simple: { drum: { steps: [RIDE, _, _, RIDE, _, RIDE, RIDE, _, _, RIDE, _, RIDE] }, gchord: 'fbfb', chordProgram: 0, bassProgram: 32 } } },
  { id: 'bossa', label: 'Bossa nova', description: 'Clave bossa, accords de septième majeure, guitare douce.', texture: 'homophonic', colour: 'sevenths', exclude: [], meterHint: '4/4',
    groove: { simple: { drum: { steps: [RIM, _, _, RIM, _, _, RIM, _, _, _, RIM, _, _, RIM, _, _], bars: 2 }, gchord: 'fzcfzczc', chordProgram: 24, bassProgram: 32 } } },
  { id: 'salsa', label: 'Salsa', description: 'Clave 3-2, montuno au piano, harmonie I-IV-V vive.', texture: 'homophonic', colour: 'triads', exclude: ['iii', 'bVII'], meterHint: '4/4',
    groove: { simple: { drum: { steps: [CLAVES, _, _, CLAVES, _, _, CLAVES, _, _, _, CLAVES, _, CLAVES, _, _, _], bars: 2 }, gchord: 'fzczczcz', chordProgram: 0, bassProgram: 33 } } },
  { id: 'choral', label: 'Accords tenus (choral)', description: 'Un accord par temps, voix tenues, style choral sobre.', texture: 'held', colour: 'triads', exclude: [] },
];

void SHAKER;
void KICK;

/** Pour compatibilité : liste simple des styles (identifiant, nom, description). */
export const STYLES = STYLE_DEFS.map(({ id, label, description }) => ({ id, label, description }));

export function styleDef(id: StyleId): StyleDef {
  return STYLE_DEFS.find((s) => s.id === id) ?? STYLE_DEFS[0];
}

/** Accompagnement à utiliser pour une mesure donnée (simple ou composée). */
export function grooveFor(id: StyleId, compound: boolean): Groove | undefined {
  const g = styleDef(id).groove;
  return compound ? (g?.compound ?? g?.simple) : (g?.simple ?? g?.compound);
}

/** Note de la gamme située n degrés sous (n < 0) ou au-dessus de la hauteur donnée. */
function diatonic(pitch: number, steps: number, key: Key): number {
  const sig = keySignature(key);
  const naturals = [0, 2, 4, 5, 7, 9, 11];
  const scale: number[] = [];
  for (let o = 0; o < 11; o++) for (let l = 0; l < 7; l++) scale.push(12 * o + naturals[l] + sig[l]);
  scale.sort((a, b) => a - b);
  let i = scale.indexOf(pitch);
  if (i < 0) {
    i = scale.findIndex((p) => p > pitch);
    if (steps > 0) i -= 1;
  }
  return scale[Math.max(0, Math.min(scale.length - 1, i + steps))];
}

interface V3 {
  a: number;
  t: number;
  b: number;
  cost: number;
}

function candidates(s: number, chord: ChordDef, key: Key, styleId: StyleId, isFinal: boolean, isCadence = false): V3[] {
  // Les styles africains et populaires suivent l'écriture « chorale béninoise » (tierces parallèles).
  const style: StyleId = styleId === 'cantique' ? 'cantique' : 'benin';
  const pcs = chordPcs(chord, key);
  const [root, third, fifth, seventh] = pcs;
  const inChord = (m: number) => pcs.includes(mod(m, 12));
  const sChord = inChord(s);
  const thirdBelow = diatonic(s, -2, key);
  const sixthBelow = diatonic(s, -5, key);
  const leading = mod(key.tonic + 11, 12);
  const out: V3[] = [];
  for (let b = RANGE.B[0]; b <= RANGE.B[1]; b++) {
    const bpc = mod(b, 12);
    let bc: number;
    if (bpc === root) bc = 0;
    else if (bpc === third && chord.quality === 'maj' && !isFinal && !isCadence) bc = style === 'cantique' ? 1 : 2.2;
    else continue;
    if (isFinal && b > 52) bc += 1.5; // finir sur la tonique grave
    for (let t = Math.max(RANGE.T[0], b + 3); t <= RANGE.T[1]; t++) {
      if (!inChord(t)) continue;
      for (let a = Math.max(RANGE.A[0], t + 1); a <= Math.min(RANGE.A[1], s - 1); a++) {
        const aIsThird = a === thirdBelow;
        const aIsSixth = a === sixthBelow;
        // Sur une note de passage du soprano, l'alto peut suivre en tierce même hors accord.
        if (!inChord(a) && !(aIsThird && !sChord)) continue;
        if (s - a > 12 || a - t > 12 || t - b > 19) continue;
        const all = [s, a, t, b].map((m) => mod(m, 12));
        const has = (pc: number) => all.includes(pc);
        if (!has(root)) continue;
        if (!has(third) && !(isFinal && style !== 'cantique')) continue; // la quinte à vide est permise à la fin
        let cost = bc;
        if (seventh !== undefined && !has(seventh)) cost += mod(s, 12) === root && chord.quality === 'maj7' ? 0 : 0.6;
        // Septième majeure collée sous une mélodie sur la fondamentale : frottement à éviter.
        if (chord.quality === 'maj7' && mod(s, 12) === root && has(seventh!)) cost += 2.5;
        if (!has(fifth)) cost += 0.3;
        if (all.filter((x) => x === leading).length > 1) cost += 4;
        if (aIsThird) cost -= style === 'benin' ? 1.4 : 0.6;
        else if (aIsSixth) cost -= style === 'benin' ? 0.6 : 0.3;
        // Ténor aigu et chantant (ré3 – mi4 environ).
        if (t < 52) cost += 0.5;
        if (style === 'benin' && t >= 57) cost -= 0.3;
        if (a > 72) cost += 0.4;
        if (b < 43) cost += 0.2;
        out.push({ a, t, b, cost });
      }
    }
  }
  out.sort((x, y) => x.cost - y.cost);
  return out.slice(0, 140);
}

function transition(p: V3, n: V3, ps: number, ns: number, sameChord: boolean, styleId: StyleId): number {
  const style: StyleId = styleId === 'cantique' ? 'cantique' : 'benin';
  let c = 0;
  const da = n.a - p.a;
  const dt = n.t - p.t;
  const db = n.b - p.b;
  const dsx = ns - ps;
  c += Math.abs(da) * 0.22 + Math.abs(dt) * 0.25;
  if (Math.abs(da) > 5) c += 1.5;
  if (Math.abs(dt) > 5) c += 1.5;
  // Basse : tient tant que l'accord ne change pas ; sauts de quarte, quinte ou octave naturels sinon.
  if (sameChord) c += db === 0 ? -0.4 : Math.abs(db) === 12 ? 0.3 : 1.2;
  else c += [0, 5, 7, 12].includes(Math.abs(db)) ? 0 : Math.abs(db) <= 2 ? 0.2 : 0.8;
  // Mouvement parallèle de l'alto avec le soprano (signature du style).
  if (style === 'benin' && dsx !== 0 && Math.sign(da) === Math.sign(dsx)) c -= 0.5;
  if (style === 'benin' && dsx !== 0 && Math.sign(dt) === Math.sign(dsx)) c -= 0.2;
  // Quintes et octaves parallèles (sauf soprano/ténor à l'octave, idiomatique dans ce style).
  const pv = [ps, p.a, p.t, p.b];
  const nv = [ns, n.a, n.t, n.b];
  for (let i = 0; i < 4; i++) {
    for (let j = i + 1; j < 4; j++) {
      if (pv[i] === nv[i] || pv[j] === nv[j]) continue;
      const x = mod(pv[i] - pv[j], 12);
      const y = mod(nv[i] - nv[j], 12);
      const octaveST = i === 0 && j === 2 && style === 'benin';
      if (x === 7 && y === 7) c += 8;
      if (x === 0 && y === 0 && !octaveST) c += 8;
    }
  }
  if (n.a > ps || n.t > p.a || n.b > p.t) c += 1;
  return c;
}

/** Harmonisation homorythmique : une position des voix par note de la mélodie. */
function homophonic(soprano: Note[], key: Key, meter: MeterId, rhythm: HarmonicRhythm, style: StyleId, forced?: (string | null)[]): Harmonization {
  const slots = buildSlots(soprano, meter, rhythm);
  const def = styleDef(style);
  const chords = applyForced(slots, chooseChords(slots, key, def.exclude, def.colour), forced, key);
  const slotOf = (t: number) => {
    let i = slots.findIndex((s) => t >= s.start && t < s.start + s.dur);
    if (i < 0) i = slots.length - 1;
    // Une note qui commence dans une case sans accord prend l'accord le plus proche.
    let k = i;
    while (k >= 0 && !chords[k]) k--;
    if (k < 0) {
      k = i;
      while (k < chords.length && !chords[k]) k++;
    }
    return Math.min(k, chords.length - 1);
  };

  // Notes chantées (les morceaux liés suivent la note précédente).
  const sung = soprano.map((n, i) => ({ n, i })).filter(({ n }, k, arr) => {
    if (n.pitch == null) return false;
    const prev = k > 0 ? soprano[arr[k].i - 1] : undefined;
    return !(prev && prev.tieNext && prev.pitch === n.pitch && prev.start + prev.dur === n.start);
  });
  const lastIdx = sung.length - 1;
  const mi = meterInfo(meter);
  const cands = sung.map(({ n }, k) => {
    const c = chords[slotOf(n.start)]!;
    // Note longue (blanche ou plus) : fin de phrase probable, basse sur la fondamentale.
    const cadence = n.dur >= Math.max(8, mi.beatTicks * 2);
    const list = candidates(n.pitch as number, c, key, style, k === lastIdx, cadence);
    return list.length ? list : [{ a: (n.pitch as number) - 4, t: (n.pitch as number) - 9, b: 48, cost: 50 }];
  });
  const chordIdx = sung.map(({ n }) => slotOf(n.start));

  const picked: V3[] = [];
  if (sung.length) {
    const dp = cands.map((c) => new Array(c.length).fill(Infinity));
    const back = cands.map((c) => new Array(c.length).fill(-1));
    cands[0].forEach((v, k) => (dp[0][k] = v.cost));
    for (let i = 1; i < cands.length; i++) {
      const same = chordIdx[i] === chordIdx[i - 1] || chords[chordIdx[i]] === chords[chordIdx[i - 1]];
      for (let k = 0; k < cands[i].length; k++) {
        for (let j = 0; j < cands[i - 1].length; j++) {
          if (dp[i - 1][j] === Infinity) continue;
          const v = dp[i - 1][j] + cands[i][k].cost + transition(cands[i - 1][j], cands[i][k], sung[i - 1].n.pitch as number, sung[i].n.pitch as number, same, style);
          if (v < dp[i][k]) {
            dp[i][k] = v;
            back[i][k] = j;
          }
        }
      }
    }
    let k = dp[dp.length - 1].indexOf(Math.min(...dp[dp.length - 1]));
    for (let i = cands.length - 1; i >= 0; i--) {
      picked[i] = cands[i][k];
      k = back[i][k];
    }
  }

  // Construction des voix : même rythme que le soprano.
  const A: Note[] = [];
  const T: Note[] = [];
  const B: Note[] = [];
  let p = -1;
  soprano.forEach((n, i) => {
    if (n.pitch == null) {
      for (const v of [A, T, B]) v.push({ pitch: null, start: n.start, dur: n.dur });
      return;
    }
    if (sung[p + 1]?.i === i) p++;
    const v = picked[p];
    const tie = !!n.tieNext;
    A.push({ pitch: v.a, start: n.start, dur: n.dur, tieNext: tie || undefined });
    T.push({ pitch: v.t, start: n.start, dur: n.dur, tieNext: tie || undefined });
    B.push({ pitch: v.b, start: n.start, dur: n.dur, tieNext: tie || undefined });
  });

  const chordSlots: ChordSlot[] = slots.map((s, i) => ({
    start: s.start,
    dur: s.dur,
    name: chords[i] ? chordName(key.tonic + chords[i]!.root, chords[i]!.quality, key) : null,
  }));
  return { A, T, B, chords: chordSlots };
}

/** Hanyé : ostinatos rythmiques du chœur sous la mélodie du soliste. */
function hanye(soprano: Note[], key: Key, meter: MeterId, rhythm: HarmonicRhythm, forced?: (string | null)[]): Harmonization {
  const mi = meterInfo(meter);
  const slots = buildSlots(soprano, meter, rhythm === 'temps' ? 'demi' : rhythm);
  const chords = applyForced(slots, chooseChords(slots, key, ['iii', 'bVII', 'V/vi', 'v', 'VII', 'ii°', 'V/V']), forced, key);
  const total = soprano.reduce((m, n) => Math.max(m, n.start + n.dur), 0);
  const A: Note[] = [];
  const T: Note[] = [];
  const B: Note[] = [];
  const near = (pc: number, center: number) => {
    const best = center;
    for (let d = 0; d <= 6; d++) {
      if (mod(center + d, 12) === pc) return center + d;
      if (mod(center - d, 12) === pc) return center - d;
    }
    return best;
  };
  const compound = mi.beatTicks === 6;
  const tonicLow = near(key.tonic, 45);
  let lastChord: ChordDef | null = null;
  for (let s = 0; s < total; s += mi.beatTicks) {
    const si = slots.findIndex((x) => s >= x.start && s < x.start + x.dur);
    const c: ChordDef | null = chords[si] ?? lastChord;
    if (!c) {
      for (const v of [A, T, B]) v.push({ pitch: null, start: s, dur: mi.beatTicks });
      continue;
    }
    lastChord = c;
    const pcs = chordPcs(c, key);
    const third = near(pcs[1], 62);
    const fifth = near(pcs[2], 57);
    const root = near(pcs[0], 55);
    if (compound) {
      // 6/8 : alto « king » sur la 2e croche, ténor « ko ko do », basse tambour sur le temps.
      A.push({ pitch: null, start: s, dur: 2 }, { pitch: third, start: s + 2, dur: 2 }, { pitch: null, start: s + 4, dur: 2 });
      T.push({ pitch: root, start: s, dur: 2 }, { pitch: root, start: s + 2, dur: 2 }, { pitch: fifth, start: s + 4, dur: 2 });
    } else {
      // 2, 3 ou 4 temps : contretemps à l'alto, croches au ténor.
      A.push({ pitch: null, start: s, dur: 2 }, { pitch: third, start: s + 2, dur: 2 });
      T.push({ pitch: root, start: s, dur: 1 }, { pitch: root, start: s + 1, dur: 1 }, { pitch: fifth, start: s + 2, dur: 2 });
    }
    // Basse : tonique grave tenue (le « voun » du tambour), ou fondamentale si l'accord n'est pas I.
    const bass = c.root === 0 ? tonicLow : near(pcs[0], 45);
    B.push({ pitch: bass, start: s, dur: mi.beatTicks });
  }
  const chordSlots: ChordSlot[] = slots.map((x, i) => ({
    start: x.start,
    dur: x.dur,
    name: chords[i] ? chordName(key.tonic + chords[i]!.root, chords[i]!.quality, key) : null,
  }));
  // La basse tenue : on fusionne les notes répétées dans une mesure.
  const merged: Note[] = [];
  for (const n of B) {
    const prev = merged[merged.length - 1];
    if (prev && prev.pitch === n.pitch && Math.floor(prev.start / mi.measureTicks) === Math.floor(n.start / mi.measureTicks)) prev.dur += n.dur;
    else merged.push({ ...n });
  }
  return { A, T, B: merged, chords: chordSlots };
}

/**
 * Accords imposés (proposés par l'IA) : chacun est vérifié contre la mélodie.
 * Un accord qui ne contient pas la note principale de la mélodie est remplacé par celui du moteur.
 */
function applyForced(slots: Slot[], engine: (ChordDef | null)[], forced: (string | null)[] | undefined, key: Key): (ChordDef | null)[] {
  if (!forced) return engine;
  lastCorrections = 0;
  return engine.map((e, i) => {
    const name = forced[i];
    const parsed = name ? parseChordName(name) : null;
    if (!parsed || !e) return e;
    const [root, quality] = parsed;
    const pcs = CHORD_INTERVALS[quality].map((x) => mod(root + x, 12));
    const main = slots[i].main;
    if (main != null && !pcs.includes(mod(main, 12))) {
      lastCorrections++;
      return e;
    }
    return { root: mod(root - key.tonic, 12), quality, fn: e.fn, cost: 0, label: name! };
  });
}

/** Nombre d'accords de l'IA corrigés lors du dernier arrangement. */
export let lastCorrections = 0;

export function arrange(soprano: Note[], key: Key, meter: MeterId, rhythm: HarmonicRhythm, style: StyleId, forced?: (string | null)[]): Harmonization {
  const def = styleDef(style);
  if (def.texture === 'held' && !forced) return harmonize(soprano, key, meter, rhythm);
  if (def.texture === 'ostinato') return hanye(soprano, key, meter, rhythm, forced);
  return homophonic(soprano, key, meter, rhythm, style, forced);
}

/** Données envoyées à l'IA : une case par accord (notes de la mélodie, syllabe). */
export function slotsForAI(soprano: Note[], meter: MeterId, rhythm: HarmonicRhythm): { start: number; notes: number[]; main: number | null }[] {
  return buildSlots(soprano, meter, rhythm).map((s) => ({ start: s.start, notes: s.mel.map((m) => m[0]), main: s.main }));
}

/** Accords seuls (grille d'accompagnement) pour une mélodie non harmonisée. */
export function leadSheetChords(soprano: Note[], key: Key, meter: MeterId, rhythm: HarmonicRhythm, style: StyleId): ChordSlot[] {
  const def = styleDef(style);
  const slots = buildSlots(soprano, meter, rhythm);
  const chords = chooseChords(slots, key, def.exclude, def.colour);
  return slots.map((s, i) => ({ start: s.start, dur: s.dur, name: chords[i] ? chordName(key.tonic + chords[i]!.root, chords[i]!.quality, key) : null }));
}
