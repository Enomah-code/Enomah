// Vue « tonic sol-fa » traditionnelle : une ligne par voix,
// « | » sépare les mesures, « : » les temps, « . » les demi-temps, « , » les quarts,
// « - » prolonge la note précédente.
import { meterInfo } from './meter';
import { referenceDoh, solfa } from './theory';
import type { Note, Score, VoiceId } from './types';

export interface SolfaRow {
  voice: VoiceId;
  /** Une chaîne par mesure. */
  measures: string[];
}

function rowFor(notes: Note[], score: Score): string[] {
  const mi = meterInfo(score.meter);
  const doh = referenceDoh(
    notes.filter((n) => n.pitch != null).map((n) => n.pitch as number),
    score.key,
  );
  const total = notes.reduce((m, n) => Math.max(m, n.start + n.dur), 0);
  // Note sonnant / attaquée à chaque tick.
  const onset = new Map<number, Note>();
  const sounding: (Note | null)[] = new Array(total).fill(null);
  let prev: Note | null = null;
  for (const n of notes) {
    // Une note liée à la précédente n'est pas une nouvelle attaque.
    const isContinuation = prev && prev.tieNext && prev.pitch === n.pitch;
    if (!isContinuation) onset.set(n.start, n);
    for (let t = n.start; t < n.start + n.dur && t < total; t++) sounding[t] = n.pitch == null ? null : n;
    prev = n;
  }
  const cell = (t: number): string => {
    const o = onset.get(t);
    if (o) return o.pitch == null ? ' ' : solfa(o.pitch, score.key, doh);
    return sounding[t] ? '-' : ' ';
  };

  const measures: string[] = [];
  for (let m = 0; m * mi.measureTicks < total; m++) {
    const beats: string[] = [];
    for (let b = 0; b < mi.beatsPerMeasure; b++) {
      const s = m * mi.measureTicks + b * mi.beatTicks;
      const ticks = Array.from({ length: mi.beatTicks }, (_, i) => s + i);
      const onsets = ticks.filter((t) => onset.has(t)).map((t) => t - s);
      let text: string;
      const bt = mi.beatTicks;
      if (bt === 6) {
        // Mesure composée : trois croches par temps.
        if (onsets.every((o) => o === 0)) text = cell(s);
        else text = [0, 2, 4].map((o) => cell(s + o)).join('.');
      } else if (onsets.every((o) => o === 0)) text = cell(s);
      else if (onsets.every((o) => o % (bt / 2) === 0)) text = cell(s) + '.' + cell(s + bt / 2);
      else {
        const q = bt / 4;
        text = cell(s) + ',' + cell(s + q) + '.' + cell(s + 2 * q) + ',' + cell(s + 3 * q);
      }
      beats.push(text.trim() === '' ? '' : text);
    }
    measures.push(beats.join(' : '));
  }
  return measures;
}

export function solfaTable(score: Score): SolfaRow[] {
  return (['S', 'A', 'T', 'B'] as VoiceId[])
    .filter((v) => score.voices[v])
    .map((v) => ({ voice: v, measures: rowFor(score.voices[v]!, score) }));
}
