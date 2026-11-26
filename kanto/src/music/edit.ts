// Opérations d'édition de partition, à la manière de MuseScore :
// - les durées « écrasent » ce qui suit (les voix restent alignées),
// - supprimer une note la remplace par un silence,
// - taper une lettre sur un silence y place une note.
import { meterInfo } from './meter';
import { layoutMeasures } from './quantize';
import { chordName, keySignature, mod, type ChordQuality } from './theory';
import type { Key, MeterId, Note, Score, VoiceId } from './types';

export interface Selection {
  voice: VoiceId;
  /** Indice dans la liste des notes de la voix (morceaux liés compris). */
  index: number;
}

/** Fusionne les morceaux liés (même hauteur) en notes « logiques ». */
export function toLogical(notes: Note[]): { logical: Note[]; pieceToLogical: number[] } {
  const logical: Note[] = [];
  const map: number[] = [];
  let open = false;
  for (const n of notes) {
    const prev = logical[logical.length - 1];
    if (open && prev && prev.pitch === n.pitch && prev.start + prev.dur === n.start) {
      prev.dur += n.dur;
      prev.tieNext = n.tieNext;
    } else {
      logical.push({ ...n });
    }
    map.push(logical.length - 1);
    open = n.pitch != null && !!n.tieNext;
  }
  // Une liaison vers une note différente n'a pas de sens : on l'enlève.
  for (let i = 0; i < logical.length; i++) {
    const n = logical[i];
    if (n.tieNext && logical[i + 1]?.pitch !== n.pitch) delete n.tieNext;
  }
  return { logical, pieceToLogical: map };
}

export function measureCount(notes: Note[], meter: MeterId): number {
  const end = notes.reduce((m, n) => Math.max(m, n.start + n.dur), 0);
  return Math.max(1, Math.ceil(end / meterInfo(meter).measureTicks));
}

/** Remet en page (silences, barres, liaisons) en gardant au moins `measures` mesures. */
function relayout(logical: Note[], meter: MeterId, measures: number): Note[] {
  // Les liaisons logiques entre notes différentes sont conservées par layoutMeasures via tieNext.
  return layoutMeasures(logical, meter, measures);
}

/** Indice du premier morceau correspondant à une note logique. */
function firstPiece(map: number[], logicalIndex: number): number {
  return Math.max(0, map.indexOf(logicalIndex));
}

export interface EditResult {
  notes: Note[];
  /** Sélection après l'opération (indice de morceau). */
  index: number;
}

/** Change la hauteur de la note sélectionnée (toute la note liée). */
export function setPitch(notes: Note[], index: number, pitch: number | null, meter: MeterId): EditResult {
  const measures = measureCount(notes, meter);
  const { logical, pieceToLogical } = toLogical(notes);
  const li = pieceToLogical[index];
  if (li === undefined) return { notes, index };
  logical[li] = { ...logical[li], pitch };
  if (pitch == null) delete logical[li].tieNext;
  // Les silences consécutifs fusionnent.
  const merged: Note[] = [];
  let newLi = li;
  logical.forEach((n, i) => {
    const prev = merged[merged.length - 1];
    if (prev && prev.pitch == null && n.pitch == null) {
      prev.dur += n.dur;
      if (i <= li) newLi--;
    } else merged.push({ ...n });
  });
  const out = relayout(merged, meter, measures);
  return { notes: out, index: firstPiece(toLogical(out).pieceToLogical, Math.max(0, newLi)) };
}

/** Change la durée (en ticks) de la note sélectionnée ; écrase ou libère la suite. */
export function setDuration(notes: Note[], index: number, dur: number, meter: MeterId): EditResult {
  const measures = measureCount(notes, meter);
  const { logical, pieceToLogical } = toLogical(notes);
  const li = pieceToLogical[index];
  if (li === undefined || dur <= 0) return { notes, index };
  const n = logical[li];
  const end = n.start + dur;
  const out: Note[] = logical.slice(0, li).map((x) => ({ ...x }));
  out.push({ ...n, dur, tieNext: undefined });
  if (dur < n.dur) out.push({ pitch: null, start: end, dur: n.dur - dur });
  for (const m of logical.slice(li + 1)) {
    const mEnd = m.start + m.dur;
    if (mEnd <= end) continue; // entièrement recouverte
    if (m.start < end) out.push({ ...m, start: end, dur: mEnd - end });
    else out.push({ ...m });
  }
  const laid = relayout(out, meter, Math.max(measures, Math.ceil(end / meterInfo(meter).measureTicks)));
  return { notes: laid, index: firstPiece(toLogical(laid).pieceToLogical, li) };
}

/** Ajoute ou enlève le point (durée × 1,5). */
export function toggleDot(notes: Note[], index: number, meter: MeterId): EditResult {
  const { logical, pieceToLogical } = toLogical(notes);
  const n = logical[pieceToLogical[index]];
  if (!n) return { notes, index };
  const dotted = [3, 6, 12, 24].includes(n.dur);
  const base = dotted ? (n.dur * 2) / 3 : n.dur;
  return setDuration(notes, index, dotted ? base : Math.round(base * 1.5), meter);
}

/** Lie (ou délie) la note à la suivante si elles ont la même hauteur. */
export function toggleTie(notes: Note[], index: number, meter: MeterId): EditResult {
  const measures = measureCount(notes, meter);
  const { logical, pieceToLogical } = toLogical(notes);
  const li = pieceToLogical[index];
  const n = logical[li];
  const next = logical[li + 1];
  if (!n || n.pitch == null) return { notes, index };
  if (n.tieNext) delete n.tieNext;
  else if (next && next.pitch === n.pitch) n.tieNext = true;
  else return { notes, index };
  const out = relayout(logical, meter, measures);
  return { notes: out, index };
}

/** Décale la hauteur de n degrés de la gamme (glisser une note vers le haut ou le bas). */
export function moveDiatonic(pitch: number, steps: number, key: Key): number {
  const sig = keySignature(key);
  const naturals = [0, 2, 4, 5, 7, 9, 11];
  // Liste des hauteurs de la gamme (avec armure) autour de la note.
  const scale: number[] = [];
  for (let oct = 0; oct < 11; oct++) {
    for (let l = 0; l < 7; l++) scale.push(12 * oct + naturals[l] + sig[l]);
  }
  scale.sort((a, b) => a - b);
  let i = scale.findIndex((p) => p >= pitch);
  if (i < 0) i = scale.length - 1;
  if (scale[i] !== pitch && steps < 0) i--; // note hors gamme : on part du degré voisin
  if (scale[i] !== pitch && steps > 0) i--;
  const j = Math.max(0, Math.min(scale.length - 1, i + steps));
  return scale[j];
}

/** Hauteur correspondant à une lettre (A-G), dans l'armure, la plus proche de la note de référence. */
export function pitchFromLetter(letter: string, key: Key, reference: number): number {
  const idx = 'CDEFGAB'.indexOf(letter.toUpperCase());
  const naturals = [0, 2, 4, 5, 7, 9, 11];
  const pc = mod(naturals[idx] + keySignature(key)[idx], 12);
  let best = reference;
  let dist = Infinity;
  for (let p = reference - 6; p <= reference + 6; p++) {
    if (mod(p, 12) === pc && Math.abs(p - reference) < dist) {
      best = p;
      dist = Math.abs(p - reference);
    }
  }
  return best;
}

/** Hauteur de référence : la note précédente chantée dans la voix (sinon une note centrale). */
export function referencePitch(notes: Note[], index: number, voice: VoiceId): number {
  for (let i = index; i >= 0; i--) if (notes[i].pitch != null) return notes[i].pitch as number;
  for (let i = index; i < notes.length; i++) if (notes[i].pitch != null) return notes[i].pitch as number;
  return { S: 67, A: 62, T: 55, B: 48 }[voice];
}

/** Ajoute une mesure vide à la fin de toutes les voix. */
export function addMeasure(score: Score): Score {
  const voices = { ...score.voices };
  const mi = meterInfo(score.meter);
  const count = Math.max(...(Object.values(voices) as Note[][]).map((n) => measureCount(n, score.meter)));
  for (const v of Object.keys(voices) as VoiceId[]) {
    const notes = voices[v]!;
    voices[v] = layoutMeasures([...notes, { pitch: null, start: count * mi.measureTicks, dur: mi.measureTicks }], score.meter, count + 1);
  }
  return { ...score, voices };
}

/** Supprime la dernière mesure de toutes les voix. */
export function removeLastMeasure(score: Score): Score {
  const mi = meterInfo(score.meter);
  const count = Math.max(...(Object.values(score.voices) as Note[][]).map((n) => measureCount(n, score.meter)));
  if (count <= 1) return score;
  const limit = (count - 1) * mi.measureTicks;
  const voices = { ...score.voices };
  for (const v of Object.keys(voices) as VoiceId[]) {
    voices[v] = voices[v]!
      .filter((n) => n.start < limit)
      .map((n) => (n.start + n.dur > limit ? { ...n, dur: limit - n.start, tieNext: undefined } : n));
  }
  return { ...score, voices, chords: score.chords?.filter((c) => c.start < limit) };
}

/** Transpose toute la partition (toutes les voix et la tonalité). */
export function transposeScore(score: Score, semitones: number): Score {
  const voices = { ...score.voices };
  for (const v of Object.keys(voices) as VoiceId[]) {
    voices[v] = voices[v]!.map((n) => (n.pitch == null ? n : { ...n, pitch: n.pitch + semitones }));
  }
  const key: Key = { ...score.key, tonic: mod(score.key.tonic + semitones, 12) };
  const chords = score.chords?.map((c) => {
    if (!c.name) return c;
    const m = /^([A-G])([#b]?)(m|dim|7)?$/.exec(c.name);
    if (!m) return { ...c, name: null };
    const root = [0, 2, 4, 5, 7, 9, 11]['CDEFGAB'.indexOf(m[1])] + (m[2] === '#' ? 1 : m[2] === 'b' ? -1 : 0);
    const quality: ChordQuality = m[3] === 'm' ? 'min' : m[3] === 'dim' ? 'dim' : m[3] === '7' ? 'dom7' : 'maj';
    return { ...c, name: chordName(mod(root + semitones, 12), quality, key) };
  });
  return { ...score, voices, key, chords };
}

/** Partition vierge : une voix de soprano faite de mesures de silence. */
export function blankScore(meter: MeterId, key: Key, tempo: number, measures = 4): Score {
  const mi = meterInfo(meter);
  return {
    title: '',
    tempo,
    meter,
    key,
    voices: { S: layoutMeasures([{ pitch: null, start: 0, dur: mi.measureTicks * measures }], meter, measures) },
    lyrics: '',
  };
}
