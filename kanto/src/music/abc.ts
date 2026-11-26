// Génère la partition au format ABC (affichée et jouée par abcjs).
import { lyricTokens } from './lyrics';
import { meterInfo } from './meter';
import { keyAbc, keySignature, referenceDoh, solfa, spell } from './theory';
import type { ChordSlot, Key, Note, Score, VoiceId } from './types';

export interface AbcOptions {
  showLyrics: boolean;
  showSolfa: boolean;
  showChords: boolean;
  /** Programme General MIDI par voix (52 = chœur « Aah »). */
  programs?: Partial<Record<VoiceId, number>>;
  /** Percussion de l'accompagnement (une case par pas, null = silence). */
  drum?: { steps: (number | null)[]; accents?: number[]; bars?: number };
}

const VOICE_INFO: Record<VoiceId, { name: string; clef: string }> = {
  S: { name: 'Soprano', clef: 'treble' },
  A: { name: 'Alto', clef: 'treble' },
  T: { name: 'Ténor', clef: 'treble-8' },
  B: { name: 'Basse', clef: 'bass' },
};

const ABC_LETTERS = ['C', 'D', 'E', 'F', 'G', 'A', 'B'];
const ALLOWED = [16, 12, 8, 6, 4, 3, 2, 1];

/** Découpe une durée en valeurs écrivables (ronde, blanche pointée…), alignées sur les temps. */
export function splitDuration(start: number, dur: number, beatTicks: number): number[] {
  const out: number[] = [];
  let s = start;
  let rest = dur;
  while (rest > 0) {
    let piece = 1;
    for (const a of ALLOWED) {
      if (a > rest) continue;
      // Une valeur d'un temps ou plus doit commencer sur un temps.
      if (a >= beatTicks && s % beatTicks !== 0) continue;
      // Une croche commence sur une croche.
      if (a >= 2 && a < beatTicks && s % 2 !== 0) continue;
      // Une valeur plus courte qu'un temps ne déborde pas sur le temps suivant.
      if (a < beatTicks && (s % beatTicks) + a > beatTicks) continue;
      piece = a;
      break;
    }
    out.push(piece);
    s += piece;
    rest -= piece;
  }
  return out;
}

function pitchToAbc(midi: number, key: Key, accState: Map<string, number>, sig: number[]): string {
  const sp = spell(midi, key);
  const id = `${sp.letter}:${sp.octave}`;
  const current = accState.has(id) ? accState.get(id)! : sig[sp.letter];
  let acc = '';
  if (sp.alter !== current) {
    acc = sp.alter === 1 ? '^' : sp.alter === -1 ? '_' : sp.alter === 2 ? '^^' : sp.alter === -2 ? '__' : '=';
    accState.set(id, sp.alter);
  }
  let letter = ABC_LETTERS[sp.letter];
  let oct = '';
  if (sp.octave >= 5) {
    letter = letter.toLowerCase();
    oct = "'".repeat(sp.octave - 5);
  } else if (sp.octave < 4) {
    oct = ','.repeat(4 - sp.octave);
  }
  return acc + letter + oct;
}

interface Written {
  music: string;
  /** Position (caractères dans `music`) des morceaux écrits de chaque note : [début, fin, indice de note]. */
  ranges: [number, number, number][];
  /** Une entrée par note écrite (silences exclus), dans l'ordre. */
  noteSlots: { pitch: number; continuation: boolean }[];
}

function writeVoice(
  notes: Note[],
  key: Key,
  meterId: Score['meter'],
  chords?: ChordSlot[],
  /** Décalage d'écriture : la clé de sol « 8 en bas » (ténor) s'écrit une octave au-dessus du son. */
  writtenShift = 0,
): Written {
  const mi = meterInfo(meterId);
  const sig = keySignature(key);
  const chordAt = new Map<number, string>();
  // Le nom d'accord ne s'affiche que s'il change (ou en début de mesure).
  let lastName: string | null = null;
  chords?.forEach((c) => {
    if (c.name && (c.name !== lastName || c.start % mi.measureTicks === 0)) chordAt.set(c.start, c.name);
    lastName = c.name;
  });
  let music = '';
  let accState = new Map<string, number>();
  let measure = 0;
  const noteSlots: Written['noteSlots'] = [];
  const ranges: Written['ranges'] = [];
  let prevTied = false;

  notes.forEach((n, noteIndex) => {
    const m = Math.floor(n.start / mi.measureTicks);
    if (m !== measure) {
      music += ' | ';
      measure = m;
      accState = new Map();
    }
    const pieces = splitDuration(n.start, n.dur, mi.beatTicks);
    let s = n.start;
    pieces.forEach((d, i) => {
      const chord = chordAt.get(s);
      if (chord) music += `"${chord}"`;
      const from = music.length;
      if (n.pitch == null) {
        music += 'z' + (d === 1 ? '' : d);
      } else {
        music += pitchToAbc(n.pitch + writtenShift, key, accState, sig) + (d === 1 ? '' : d);
        const last = i === pieces.length - 1;
        if (!last || n.tieNext) music += '-';
        noteSlots.push({ pitch: n.pitch, continuation: i > 0 || prevTied });
      }
      ranges.push([from, music.length, noteIndex]);
      s += d;
      // Espace aux frontières de temps : coupe les ligatures.
      if (s % mi.beatTicks === 0) music += ' ';
    });
    prevTied = n.pitch != null && !!n.tieNext;
  });
  music += ' |]';
  return { music, noteSlots, ranges };
}

function lyricLine(slots: Written['noteSlots'], text: string): string {
  const tokens = lyricTokens(text);
  let k = 0;
  const parts: string[] = [];
  let pendingJoin = false;
  for (const slot of slots) {
    if (slot.continuation) {
      parts.push('*');
      pendingJoin = false;
      continue;
    }
    const t = tokens[k++];
    if (!t) {
      parts.push('*');
      continue;
    }
    const txt = t.text === '_' ? '_' : t.text.replace(/[-*~|\\]/g, '');
    if (pendingJoin && parts.length) parts[parts.length - 1] += '-';
    parts.push(txt);
    pendingJoin = t.joinNext;
  }
  // Les syllabes d'un même mot sont reliées par un tiret, sans espace.
  return parts.join(' ').replace(/- /g, '-');
}

function solfaLine(slots: Written['noteSlots'], key: Key, doh: number): string {
  return slots.map((s) => (s.continuation ? '*' : solfa(s.pitch, key, doh))).join(' ');
}

export function scoreToAbc(score: Score, opts: AbcOptions): string {
  return scoreToAbcWithMap(score, opts).abc;
}

/** Lien entre un caractère du texte ABC et une note de la partition (pour la sélection au clic). */
export interface CharMapEntry {
  start: number;
  end: number;
  voice: VoiceId;
  index: number;
}

/** Trouve la note correspondant à un élément cliqué (positions abcjs : startChar / endChar). */
export function findInMap(map: CharMapEntry[], startChar: number, endChar: number): CharMapEntry | undefined {
  return map.find((m) => m.start < endChar && m.end > startChar);
}

export function scoreToAbcWithMap(score: Score, opts: AbcOptions): { abc: string; map: CharMapEntry[] } {
  const map: CharMapEntry[] = [];
  const mi = meterInfo(score.meter);
  const voices = (['S', 'A', 'T', 'B'] as VoiceId[]).filter((v) => score.voices[v]);
  const lines: string[] = [
    'X:1',
    `T:${score.title.replace(/\n/g, ' ') || 'Sans titre'}`,
    `M:${score.meter}`,
    'L:1/16',
    `Q:${mi.abcBeat}=${Math.round(score.tempo)}`,
    `%%score ${voices.join(' ')}`,
  ];
  for (const v of voices) {
    lines.push(`V:${v} clef=${VOICE_INFO[v].clef} name="${voices.length > 1 ? VOICE_INFO[v].name : ''}" snm="${voices.length > 1 ? v : ''}"`);
  }
  lines.push(`K:${keyAbc(score.key)}`);

  for (const v of voices) {
    const notes = score.voices[v]!;
    const showChordsHere = opts.showChords && v === (voices.includes('B') ? 'B' : 'S');
    const w = writeVoice(notes, score.key, score.meter, showChordsHere ? score.chords : undefined, v === 'T' ? 12 : 0);
    lines.push(`V:${v}`);
    const prog = opts.programs?.[v];
    if (prog !== undefined) lines.push(`%%MIDI program ${prog}`);
    if (opts.drum && v === voices[0] && opts.drum.steps.some((x) => x != null)) {
      const d = opts.drum;
      const pattern = d.steps.map((x) => (x == null ? 'z' : 'd')).join('');
      const hits = d.steps.map((x, i) => [x, d.accents?.[i] ?? 90] as const).filter(([x]) => x != null);
      lines.push(`%%MIDI drum ${pattern} ${hits.map(([x]) => x).join(' ')} ${hits.map(([, a]) => a).join(' ')}`);
      lines.push(`%%MIDI drumbars ${d.bars ?? 1}`);
      lines.push('%%MIDI drumon');
    }
    const offset = lines.reduce((sum, l) => sum + l.length + 1, 0);
    for (const [a, b, index] of w.ranges) map.push({ start: offset + a, end: offset + b, voice: v, index });
    lines.push(w.music);
    if (v === 'S' && opts.showLyrics && score.lyrics.trim()) lines.push('w: ' + lyricLine(w.noteSlots, score.lyrics));
    if (opts.showSolfa && w.noteSlots.length) {
      const doh = referenceDoh(w.noteSlots.map((s) => s.pitch), score.key);
      lines.push('w: ' + solfaLine(w.noteSlots, score.key, doh));
    }
  }
  return { abc: lines.join('\n') + '\n', map };
}
