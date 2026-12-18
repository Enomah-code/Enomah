// Conversion de la partition lue par l'IA (photo ou PDF) en partition Kanto.
// Format demandé à l'IA : une liste de jetons par voix, « G4:4 » = sol4 d'une noire
// (durée en doubles croches), « r:8 » = silence d'une blanche, « ~ » à la fin = liée à la suivante.
import { meterInfo } from './meter';
import { pickMeter } from './musicxml';
import { layoutMeasures } from './quantize';
import type { Key, Note, Score, VoiceId } from './types';

export interface OmrJson {
  title?: string;
  key?: { fifths?: number; mode?: string };
  time?: { beats?: number; beatType?: number };
  tempo?: number;
  /** Durée (doubles croches) de la levée, 0 s'il n'y en a pas. */
  pickup?: number;
  /** Par voix : une liste de mesures (chacune une liste de jetons), ou une liste plate de jetons. */
  voices?: Partial<Record<VoiceId, (string | string[])[]>>;
  /** Une syllabe par note chantée du soprano ; « - » à la fin si le mot continue ; null = mélisme. */
  lyrics?: (string | null)[];
}

const STEP: Record<string, number> = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 };

export function parseToken(tok: string): { pitch: number | null; dur: number; tie: boolean } | null {
  const m = /^\s*(r|([A-G])(#{1,2}|b{1,2}|n)?(-?\d))\s*:\s*(\d+(?:\.\d+)?)\s*(~)?\s*$/i.exec(tok);
  if (!m) return null;
  const dur = Math.round(parseFloat(m[5]));
  if (!(dur > 0) || dur > 64) return null;
  if (m[1].toLowerCase() === 'r') return { pitch: null, dur, tie: false };
  const acc = m[3] ?? '';
  const alter = acc.startsWith('#') ? acc.length : acc.startsWith('b') ? -acc.length : 0;
  const pitch = 12 * (parseInt(m[4], 10) + 1) + STEP[m[2].toUpperCase()] + alter;
  if (pitch < 28 || pitch > 96) return null;
  return { pitch, dur, tie: !!m[6] };
}

export function omrToScore(j: OmrJson): { score: Score; warnings: string[] } {
  const warnings: string[] = [];
  const meter = pickMeter(Number(j.time?.beats) || 4, Number(j.time?.beatType) || 4);
  const mi = meterInfo(meter);
  const f = Math.max(-7, Math.min(7, Math.round(Number(j.key?.fifths) || 0)));
  const mode = j.key?.mode === 'minor' ? 'minor' : 'major';
  const majorTonic = (((f * 7) % 12) + 12) % 12;
  const key: Key = { tonic: mode === 'major' ? majorTonic : (majorTonic + 9) % 12, mode };
  const voices: Partial<Record<VoiceId, Note[]>> = {};
  let bad = 0;
  let fixed = 0;
  const M = mi.measureTicks;
  const raw = j.voices ?? {};
  const measured = Object.values(raw).some((v) => Array.isArray(v) && v.some((x) => Array.isArray(x)));

  if (measured) {
    // Mesure par mesure : la première mesure courte est une levée ; les autres sont complétées ou coupées.
    const lists: Partial<Record<VoiceId, string[][]>> = {};
    for (const v of ['S', 'A', 'T', 'B'] as VoiceId[]) {
      const ms = raw[v];
      if (Array.isArray(ms) && ms.length) lists[v] = ms.map((m) => (Array.isArray(m) ? m.map(String) : [String(m)]));
    }
    const rawSum = (v: VoiceId, i: number) =>
      (lists[v]?.[i] ?? []).reduce((s, tok) => s + (parseToken(tok)?.dur ?? 0), 0);
    const present = Object.keys(lists) as VoiceId[];
    // L'IA compte parfois en croches (ou en noires) au lieu de doubles croches :
    // on regarde la longueur habituelle des mesures et on remet à l'échelle.
    const all = present.flatMap((v) => lists[v]!.slice(1).map((_, i) => rawSum(v, i + 1))).filter((x) => x > 0).sort((a, b) => a - b);
    const median = all.length ? all[Math.floor(all.length / 2)] : M;
    const scale = [0.25, 0.5, 2, 4].find((k) => median * k === M) ?? 1;
    if (scale !== 1) {
      for (const v of present) {
        lists[v] = lists[v]!.map((m) =>
          m.map((tok) => tok.replace(/:(\d+(?:\.\d+)?)/, (_, d) => ':' + String(Math.round(parseFloat(d) * scale)))),
        );
      }
    }
    const sums = rawSum;
    const firstLen = Math.max(0, ...present.map((v) => sums(v, 0)));
    const lead = firstLen > 0 && firstLen < M ? M - firstLen : 0;
    for (const v of present) {
      const notes: Note[] = [];
      lists[v]!.forEach((measure, mi2) => {
        const start = mi2 * M;
        let t = mi2 === 0 ? lead : start;
        const end = start + M;
        for (const tok of measure) {
          const p = parseToken(tok);
          if (!p) {
            bad++;
            continue;
          }
          if (t >= end) {
            fixed++;
            break;
          }
          const dur = Math.min(p.dur, end - t);
          if (dur < p.dur) fixed++;
          notes.push({ pitch: p.pitch, start: t, dur, tieNext: p.tie && p.pitch != null && dur === p.dur ? true : undefined });
          t += dur;
        }
        if (t < end) {
          if (mi2 > 0) fixed++;
          notes.push({ pitch: null, start: t, dur: end - t });
        }
      });
      if (notes.some((n) => n.pitch != null)) voices[v] = notes;
    }
  } else {
    // Liste plate (ancien format) : levée indiquée par « pickup ».
    const pickup = Math.round(Number(j.pickup) || 0);
    const lead = pickup > 0 && pickup < M ? M - pickup : 0;
    for (const v of ['S', 'A', 'T', 'B'] as VoiceId[]) {
      const toks = raw[v];
      if (!Array.isArray(toks) || !toks.length) continue;
      const notes: Note[] = [];
      let t = lead;
      if (lead) notes.push({ pitch: null, start: 0, dur: lead });
      for (const tok of toks.slice(0, 2000)) {
        const p = parseToken(String(tok));
        if (!p) {
          bad++;
          continue;
        }
        notes.push({ pitch: p.pitch, start: t, dur: p.dur, tieNext: p.tie && p.pitch != null ? true : undefined });
        t += p.dur;
      }
      if (notes.some((n) => n.pitch != null)) voices[v] = notes;
    }
  }
  if (!voices.S) {
    // Une seule voix lue sous un autre nom : elle devient la mélodie.
    const first = (['A', 'T', 'B'] as VoiceId[]).find((v) => voices[v]);
    if (!first) throw new Error('Aucune note n’a été reconnue sur cette partition.');
    voices.S = voices[first];
    delete voices[first];
  }
  if (bad) warnings.push(`${bad} élément(s) illisible(s) ont été ignorés.`);
  if (fixed) warnings.push(`${fixed} mesure(s) ne tombaient pas juste et ont été ajustées : vérifiez-les en priorité.`);

  // Toutes les voix ont le même nombre de mesures.
  const ends = Object.values(voices).map((n) => n!.reduce((m, x) => Math.max(m, x.start + x.dur), 0));
  const measures = Math.max(1, ...ends.map((e) => Math.ceil(e / mi.measureTicks)));
  const lengths = new Set(ends.map((e) => Math.ceil(e / mi.measureTicks)));
  if (lengths.size > 1) warnings.push('Les voix n’ont pas toutes la même longueur : vérifiez la fin de chaque voix.');
  for (const v of Object.keys(voices) as VoiceId[]) voices[v] = layoutMeasures(voices[v]!, meter, measures);

  // Paroles : syllabes du soprano -> texte Kanto (« Sei-gneur », « _ » pour un mélisme).
  let lyrics = '';
  if (Array.isArray(j.lyrics)) {
    const parts: string[] = [];
    for (const s of j.lyrics.slice(0, 2000)) {
      if (s == null || String(s).trim() === '' || String(s).trim() === '_') parts.push('_ ');
      else {
        const txt = String(s).trim().replace(/\s+/g, '');
        parts.push(txt.endsWith('-') ? txt : txt + ' ');
      }
    }
    lyrics = parts.join('').replace(/\s+$/, '');
  }
  const beatQuarters = mi.beatTicks / 4;
  const tempo = Number(j.tempo) > 20 && Number(j.tempo) < 300 ? Math.round(Number(j.tempo) / beatQuarters) : 80;
  return {
    score: { title: String(j.title ?? '').slice(0, 120), tempo, meter, key, voices: voices as Score['voices'], lyrics },
    warnings,
  };
}
