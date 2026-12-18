// Demande à l'IA gratuite (via la fonction serveur /api/harmonie) une grille d'accords.
import { slotsForAI, styleDef, type StyleId } from './music/arrange';
import type { HarmonicRhythm } from './music/harmonize';
import { lyricTokens } from './music/lyrics';
import { CHORD_INTERVALS, chordName, keyNameFr, mod, spell, type ChordQuality } from './music/theory';
import type { Key, Score } from './music/types';

const LETTERS = ['C', 'D', 'E', 'F', 'G', 'A', 'B'];

function noteName(midi: number, key: Key): string {
  const s = spell(midi, key);
  return LETTERS[s.letter] + (s.alter > 0 ? '#' : s.alter < 0 ? 'b' : '') + s.octave;
}

/** Accords permis : diatoniques (triades et septièmes), dominantes secondaires, emprunts courants. */
export function vocabulary(key: Key): string[] {
  const scale = (key.mode === 'major' ? [0, 2, 4, 5, 7, 9, 11] : [0, 2, 3, 5, 7, 8, 10, 11]).map((x) => mod(key.tonic + x, 12));
  const names = new Set<string>();
  const qualities: ChordQuality[] = ['maj', 'min', 'dim', 'dom7', 'maj7', 'm7'];
  for (const root of scale) {
    for (const q of qualities) {
      const pcs = CHORD_INTERVALS[q].map((i) => mod(root + i, 12));
      const diatonic = pcs.every((p) => scale.includes(p));
      if (diatonic || q === 'dom7' || q === 'maj') names.add(chordName(root, q, key));
    }
  }
  // Emprunts : bVII, bVI, iv.
  names.add(chordName(mod(key.tonic + 10, 12), 'maj', key));
  names.add(chordName(mod(key.tonic + 8, 12), 'maj', key));
  names.add(chordName(mod(key.tonic + 5, 12), 'min', key));
  return [...names];
}

export interface AiResult {
  chords: (string | null)[];
  explication: string;
  model?: string;
}

export async function askAiChords(doc: Score, style: StyleId, rhythm: HarmonicRhythm): Promise<AiResult> {
  const slots = slotsForAI(doc.voices.S, doc.meter, rhythm);
  // Syllabe chantée au début de chaque case.
  const tokens = lyricTokens(doc.lyrics);
  const syllableAt = new Map<number, string>();
  let k = 0;
  doc.voices.S.forEach((n, i) => {
    const prev = doc.voices.S[i - 1];
    if (n.pitch == null || (prev?.tieNext && prev.pitch === n.pitch)) return;
    const t = tokens[k++];
    if (t && t.text !== '_') syllableAt.set(n.start, t.text);
  });
  const def = styleDef(style);
  const body = {
    key: keyNameFr(doc.key),
    meter: doc.meter,
    style: def.label,
    styleDescription: def.description,
    title: doc.title,
    lyrics: doc.lyrics,
    vocabulary: vocabulary(doc.key),
    slots: slots.map((s) => {
      const lyric = [...syllableAt.entries()].filter(([t]) => t >= s.start && t < s.start + 64).slice(0, 3).map(([, x]) => x).join(' ');
      return { notes: s.notes.map((n) => noteName(n, doc.key)), main: s.main != null ? noteName(s.main, doc.key) : null, lyric };
    }),
  };
  const send = async () => {
    const r = await fetch('/api/harmonie', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
    const text = await r.text();
    try {
      return JSON.parse(text.trim()) as Partial<AiResult> & { error?: string };
    } catch {
      return { error: `erreur ${r.status}` };
    }
  };
  let data: Partial<AiResult> & { error?: string };
  try {
    data = await send();
  } catch {
    data = await send().catch(() => ({ error: 'la connexion a été coupée. Gardez l’écran allumé pendant la réponse, puis réessayez.' }));
  }
  if (data.error || !data.chords) throw new Error(data.error ?? 'aucune réponse');
  return { chords: data.chords ?? [], explication: data.explication ?? '', model: data.model };
}
