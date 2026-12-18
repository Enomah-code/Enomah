// Export et import MusicXML : le format standard lu par MuseScore, Finale, Sibelius, Dorico…
import { unzipSync, strFromU8 } from 'fflate';
import { splitDuration } from './abc';
import { lyricTokens } from './lyrics';
import { ALL_METER_IDS, meterInfo } from './meter';
import { layoutMeasures } from './quantize';
import { keySignature, spell } from './theory';
import type { Key, MeterId, Note, Score, VoiceId } from './types';

const VOICES: VoiceId[] = ['S', 'A', 'T', 'B'];
const NAMES: Record<VoiceId, string> = { S: 'Soprano', A: 'Alto', T: 'Ténor', B: 'Basse' };
const STEPS = ['C', 'D', 'E', 'F', 'G', 'A', 'B'];
const TYPES: Record<number, [string, boolean]> = {
  1: ['16th', false],
  2: ['eighth', false],
  3: ['eighth', true],
  4: ['quarter', false],
  6: ['quarter', true],
  8: ['half', false],
  12: ['half', true],
  16: ['whole', false],
  24: ['whole', true],
};

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

function fifths(key: Key): number {
  return keySignature(key).reduce((s, a) => s + a, 0);
}

// ---------------------------------------------------------------- Export

export function scoreToMusicXml(score: Score): string {
  const mi = meterInfo(score.meter);
  const voices = VOICES.filter((v) => score.voices[v]);
  const [beats, beatType] = score.meter.split('/');
  const tokens = lyricTokens(score.lyrics);
  let tokenIdx = 0;

  const parts = voices.map((v, pi) => {
    const notes = score.voices[v]!;
    const total = notes.reduce((m, n) => Math.max(m, n.start + n.dur), 0);
    const measures = Math.max(1, Math.ceil(total / mi.measureTicks));
    let xml = `  <part id="P${pi + 1}">\n`;
    let prevTied = false;
    for (let m = 0; m < measures; m++) {
      xml += `    <measure number="${m + 1}">\n`;
      if (m === 0) {
        const clef =
          v === 'B'
            ? '<clef><sign>F</sign><line>4</line></clef>'
            : v === 'T'
              ? '<clef><sign>G</sign><line>2</line><clef-octave-change>-1</clef-octave-change></clef>'
              : '<clef><sign>G</sign><line>2</line></clef>';
        xml += `      <attributes><divisions>4</divisions><key><fifths>${fifths(score.key)}</fifths><mode>${score.key.mode}</mode></key><time><beats>${beats}</beats><beat-type>${beatType}</beat-type></time>${clef}</attributes>\n`;
        if (pi === 0) {
          const unit = mi.beatTicks === 6 ? '<beat-unit>quarter</beat-unit><beat-unit-dot/>' : mi.beatTicks === 8 ? '<beat-unit>half</beat-unit>' : '<beat-unit>quarter</beat-unit>';
          const qpm = (score.tempo * mi.beatTicks) / 4;
          xml += `      <direction placement="above"><direction-type><metronome>${unit}<per-minute>${Math.round(score.tempo)}</per-minute></metronome></direction-type><sound tempo="${Math.round(qpm)}"/></direction>\n`;
        }
      }
      const inMeasure = notes.filter((n) => Math.floor(n.start / mi.measureTicks) === m);
      for (const n of inMeasure) {
        // Accord chiffré au-dessus du soprano.
        if (v === voices[0] && score.chords) {
          for (const c of score.chords) {
            if (c.name && c.start >= n.start && c.start < n.start + n.dur && (c.start === n.start || c.start % mi.beatTicks === 0)) {
              const hm = /^([A-G])([#b]?)(maj7|m7|m|dim|7)?$/.exec(c.name);
              if (hm) {
                const kind = ({ m: 'minor', dim: 'diminished', '7': 'dominant', maj7: 'major-seventh', m7: 'minor-seventh' } as Record<string, string>)[hm[3] ?? ''] ?? 'major';
                const alter = hm[2] === '#' ? '<root-alter>1</root-alter>' : hm[2] === 'b' ? '<root-alter>-1</root-alter>' : '';
                const offset = c.start - n.start ? `<offset>${c.start - n.start}</offset>` : '';
                xml += `      <harmony><root><root-step>${hm[1]}</root-step>${alter}</root><kind>${kind}</kind>${offset}</harmony>\n`;
              }
            }
          }
        }
        const pieces = splitDuration(n.start, n.dur, mi.beatTicks);
        pieces.forEach((d, i) => {
          const [type, dot] = TYPES[d] ?? ['quarter', false];
          const tieStart = n.pitch != null && (i < pieces.length - 1 || n.tieNext);
          const tieStop = n.pitch != null && (i > 0 || prevTied);
          let body: string;
          if (n.pitch == null) body = '<rest/>';
          else {
            const sp = spell(n.pitch, score.key);
            body = `<pitch><step>${STEPS[sp.letter]}</step>${sp.alter ? `<alter>${sp.alter}</alter>` : ''}<octave>${sp.octave}</octave></pitch>`;
          }
          let ties = '';
          let tied = '';
          if (tieStop) { ties += '<tie type="stop"/>'; tied += '<tied type="stop"/>'; }
          if (tieStart) { ties += '<tie type="start"/>'; tied += '<tied type="start"/>'; }
          let lyric = '';
          if (v === 'S' && n.pitch != null && !tieStop && tokenIdx < tokens.length) {
            const t = tokens[tokenIdx];
            const prev = tokens[tokenIdx - 1];
            tokenIdx++;
            if (t.text !== '_') {
              const begins = prev?.joinNext;
              const syllabic = begins ? (t.joinNext ? 'middle' : 'end') : t.joinNext ? 'begin' : 'single';
              lyric = `<lyric number="1"><syllabic>${syllabic}</syllabic><text>${esc(t.text)}</text></lyric>`;
            }
          }
          xml += `      <note>${body}<duration>${d}</duration>${ties}<voice>1</voice><type>${type}</type>${dot ? '<dot/>' : ''}${tied ? `<notations>${tied}</notations>` : ''}${lyric}</note>\n`;
        });
        prevTied = n.pitch != null && !!n.tieNext;
      }
      if (m === measures - 1) xml += '      <barline location="right"><bar-style>light-heavy</bar-style></barline>\n';
      xml += '    </measure>\n';
    }
    return xml + '  </part>\n';
  });

  const partList = voices
    .map((v, i) => `    <score-part id="P${i + 1}"><part-name>${voices.length > 1 ? NAMES[v] : 'Mélodie'}</part-name><part-abbreviation>${voices.length > 1 ? v : ''}</part-abbreviation></score-part>`)
    .join('\n');

  return `<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd">
<score-partwise version="4.0">
  <work><work-title>${esc(score.title || 'Sans titre')}</work-title></work>
  <identification><encoding><software>Kanto</software></encoding></identification>
  <part-list>
${partList}
  </part-list>
${parts.join('')}</score-partwise>
`;
}

// ---------------------------------------------------------------- Import

interface Stream {
  notes: Note[];
  lyrics: string[];
  clefSign: string;
}

const text = (el: Element | null | undefined, sel: string): string | null => {
  const found = el?.getElementsByTagName(sel)[0];
  return found ? (found.textContent ?? '').trim() : null;
};

function children(el: Element, name?: string): Element[] {
  const out: Element[] = [];
  for (let c = el.firstChild; c; c = c.nextSibling) {
    if (c.nodeType === 1 && (!name || (c as Element).tagName === name)) out.push(c as Element);
  }
  return out;
}

export function pickMeter(beats: number, beatType: number): MeterId {
  const id = `${beats}/${beatType}` as MeterId;
  if (ALL_METER_IDS.includes(id)) return id;
  if (beatType === 4 && beats === 1) return '2/4';
  if (beatType === 8 && beats === 2) return '2/4';
  if (beatType === 2 && beats === 3) return '3/4';
  return '4/4';
}

export interface ImportResult {
  score: Score;
  warnings: string[];
}

/** Lit un document MusicXML (déjà analysé) et le convertit en partition Kanto (jusqu'à 4 voix). */
export function musicXmlToScore(doc: Document): ImportResult {
  const warnings: string[] = [];
  const root = doc.documentElement;
  if (!root || !/score-(partwise|timewise)/.test(root.tagName)) throw new Error("Ce fichier n'est pas une partition MusicXML.");
  if (root.tagName === 'score-timewise') throw new Error('Format MusicXML « timewise » non pris en charge. Exportez en « partwise » depuis votre logiciel.');

  const title = text(root, 'work-title') || text(root, 'movement-title') || '';
  let key: Key | null = null;
  let meter: MeterId | null = null;
  let tempo: number | null = null;
  const streams = new Map<string, Stream>();
  const streamOrder: string[] = [];

  children(root, 'part').forEach((part, pi) => {
    let divisions = 1;
    let measureStart = 0; // en ticks
    let clefSigns: Record<string, string> = { '1': 'G' };
    const lastStart = new Map<string, number>();
    for (const measure of children(part, 'measure')) {
      let cursor = measureStart;
      let measureLen = 0;
      for (const el of children(measure)) {
        const tag = el.tagName;
        if (tag === 'attributes') {
          const d = text(el, 'divisions');
          if (d) divisions = +d || 1;
          const keyEl = el.getElementsByTagName('key')[0];
          if (keyEl && !key) {
            const f = +(text(keyEl, 'fifths') ?? '0');
            const mode = text(keyEl, 'mode') === 'minor' ? 'minor' : 'major';
            const majorTonic = ((f * 7) % 12 + 12) % 12;
            key = { tonic: mode === 'major' ? majorTonic : (majorTonic + 9) % 12, mode };
          }
          const timeEl = el.getElementsByTagName('time')[0];
          if (timeEl && !meter) meter = pickMeter(+(text(timeEl, 'beats') ?? '4'), +(text(timeEl, 'beat-type') ?? '4'));
          for (const c of Array.from(el.getElementsByTagName('clef'))) {
            clefSigns = { ...clefSigns, [c.getAttribute('number') ?? '1']: text(c, 'sign') ?? 'G' };
          }
        } else if (tag === 'direction' || tag === 'sound') {
          const snd = tag === 'sound' ? el : el.getElementsByTagName('sound')[0];
          if (snd?.getAttribute('tempo') && tempo == null) tempo = +snd.getAttribute('tempo')!;
          const pm = text(el, 'per-minute');
          if (pm && tempo == null) tempo = +pm;
        } else if (tag === 'backup') {
          cursor -= Math.round((+(text(el, 'duration') ?? '0') * 4) / divisions);
        } else if (tag === 'forward') {
          cursor += Math.round((+(text(el, 'duration') ?? '0') * 4) / divisions);
        } else if (tag === 'note') {
          if (el.getElementsByTagName('grace').length || el.getElementsByTagName('cue').length) continue;
          const dur = Math.round((+(text(el, 'duration') ?? '0') * 4) / divisions);
          const voice = text(el, 'voice') ?? '1';
          const staff = text(el, 'staff') ?? '1';
          const id = `${pi}:${staff}:${voice}`;
          if (!streams.has(id)) {
            streams.set(id, { notes: [], lyrics: [], clefSign: clefSigns[staff] ?? 'G' });
            streamOrder.push(id);
          }
          const s = streams.get(id)!;
          const isChord = el.getElementsByTagName('chord').length > 0;
          const isRest = el.getElementsByTagName('rest').length > 0;
          let pitch: number | null = null;
          if (!isRest) {
            const step = text(el, 'step') ?? 'C';
            const alter = Math.round(+(text(el, 'alter') ?? '0'));
            const octave = +(text(el, 'octave') ?? '4');
            pitch = 12 * (octave + 1) + [0, 2, 4, 5, 7, 9, 11][STEPS.indexOf(step)] + alter;
          }
          const ties = Array.from(el.getElementsByTagName('tie')).map((t) => t.getAttribute('type'));
          if (isChord) {
            // Accord dans une même voix : on garde la note la plus haute (ou la plus basse en clé de fa).
            const start = lastStart.get(id) ?? cursor;
            const prev = s.notes[s.notes.length - 1];
            if (prev && prev.start === start && pitch != null && prev.pitch != null) {
              const bass = s.clefSign === 'F';
              if ((bass && pitch < prev.pitch) || (!bass && pitch > prev.pitch)) prev.pitch = pitch;
            }
            continue;
          }
          if (dur > 0) {
            const note: Note = { pitch, start: cursor, dur };
            if (ties.includes('start') && pitch != null) note.tieNext = true;
            s.notes.push(note);
            const lyricEls = Array.from(el.getElementsByTagName('lyric'));
            const lyr = lyricEls.find((l) => (l.getAttribute('number') ?? '1') === '1') ?? lyricEls[0];
            const continuation = ties.includes('stop');
            if (pitch != null && !continuation) {
              if (lyr) {
                const syl = text(lyr, 'syllabic') ?? 'single';
                const t = (text(lyr, 'text') ?? '').replace(/\s+/g, '');
                s.lyrics.push(syl === 'begin' || syl === 'middle' ? t + '-' : t + ' ');
              } else s.lyrics.push('_ ');
            }
            lastStart.set(id, cursor);
            cursor += dur;
          }
        }
        measureLen = Math.max(measureLen, cursor - measureStart);
      }
      measureStart += measureLen;
    }
  });

  if (!streamOrder.length) throw new Error('Aucune note trouvée dans ce fichier.');
  const finalMeter: MeterId = meter ?? '4/4';
  const finalKey: Key = key ?? { tonic: 0, mode: 'major' };

  // Attribution des voix : 1 voix = mélodie ; 2 = soprano + basse ; 3 = S, A, B ; 4 ou plus = S, A, T, B.
  const ids = streamOrder.filter((id) => streams.get(id)!.notes.some((n) => n.pitch != null));
  const order: VoiceId[][] = [[], ['S'], ['S', 'B'], ['S', 'A', 'B'], ['S', 'A', 'T', 'B']];
  const mapping = order[Math.min(4, ids.length)];
  if (ids.length > 4) warnings.push(`La partition contient ${ids.length} voix : seules les 4 premières sont gardées.`);
  const voices: Partial<Record<VoiceId, Note[]>> = {};
  mapping.forEach((v, i) => {
    voices[v] = layoutMeasures(streams.get(ids[i])!.notes, finalMeter);
  });
  // Toutes les voix ont la même longueur.
  const mi = meterInfo(finalMeter);
  const maxMeasures = Math.max(...Object.values(voices).map((n) => Math.ceil(n!.reduce((m, x) => Math.max(m, x.start + x.dur), 0) / mi.measureTicks)));
  for (const v of Object.keys(voices) as VoiceId[]) voices[v] = layoutMeasures(voices[v]!, finalMeter, maxMeasures);

  const sopranoStream = streams.get(ids[0])!;
  const lyrics = sopranoStream.lyrics.some((l) => l.trim() && l.trim() !== '_') ? sopranoStream.lyrics.join('').replace(/\s+$/, '') : '';
  const beatQuarters = mi.beatTicks / 4;
  return {
    score: {
      title,
      tempo: tempo ? Math.round(tempo / beatQuarters) : 80,
      meter: finalMeter,
      key: finalKey,
      voices: voices as Score['voices'],
      lyrics,
    },
    warnings,
  };
}

/** Lit un fichier .musicxml, .xml ou .mxl (compressé). */
export async function readMusicXmlFile(file: Blob & { name?: string }, parse: (xml: string) => Document): Promise<ImportResult> {
  const buf = new Uint8Array(await file.arrayBuffer());
  let xml: string;
  if (buf[0] === 0x50 && buf[1] === 0x4b) {
    // .mxl : archive zip
    const files = unzipSync(buf);
    if (Object.keys(files).some((f) => f.endsWith('.mscx'))) {
      throw new Error('Fichier MuseScore (.mscz) : dans MuseScore, utilisez « Fichier → Exporter → MusicXML », puis importez ce fichier.');
    }
    let rootPath: string | undefined;
    const container = files['META-INF/container.xml'];
    if (container) rootPath = /full-path="([^"]+)"/.exec(strFromU8(container))?.[1];
    if (!rootPath || !files[rootPath]) rootPath = Object.keys(files).find((f) => !f.startsWith('META-INF') && /\.(xml|musicxml)$/i.test(f));
    if (!rootPath) throw new Error("L'archive .mxl ne contient pas de partition.");
    xml = strFromU8(files[rootPath]);
  } else {
    xml = new TextDecoder().decode(buf);
  }
  if (/<museScore/i.test(xml.slice(0, 500))) {
    throw new Error('Fichier MuseScore (.mscz/.mscx) : dans MuseScore, utilisez « Fichier → Exporter → MusicXML », puis importez ce fichier.');
  }
  return musicXmlToScore(parse(xml));
}
