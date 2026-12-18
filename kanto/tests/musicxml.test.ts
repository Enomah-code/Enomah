import { describe, expect, it } from 'vitest';
import { DOMParser } from '@xmldom/xmldom';
import { zipSync, strToU8 } from 'fflate';
import { scoreToMusicXml, musicXmlToScore, readMusicXmlFile } from '../src/music/musicxml';
import { buildScore, DEFAULT_SETTINGS } from '../src/music/pipeline';
import { demoNotes, DEMO_LYRICS } from '../src/demo';
import abcjs from 'abcjs';
import { scoreToAbc } from '../src/music/abc';

const parse = (xml: string) => new DOMParser().parseFromString(xml, 'text/xml') as unknown as Document;
const strip = (notes: any[]) => notes.map((n) => [n.pitch, n.start, n.dur, !!n.tieNext]);

describe('MusicXML', () => {
  const { score } = buildScore(demoNotes(), { ...DEFAULT_SETTINGS, tempo: 90, harmonize: true, lyrics: DEMO_LYRICS, title: 'Au clair de la lune' });

  it('exporte puis réimporte sans perte (4 voix, paroles, tonalité, tempo)', () => {
    const xml = scoreToMusicXml(score);
    expect(xml).toContain('<work-title>Au clair de la lune</work-title>');
    expect(xml).toContain('<harmony>');
    const back = musicXmlToScore(parse(xml)).score;
    expect(back.title).toBe('Au clair de la lune');
    expect(back.key).toEqual(score.key);
    expect(back.meter).toBe('4/4');
    expect(back.tempo).toBe(90);
    for (const v of ['S', 'A', 'T', 'B'] as const) expect(strip(back.voices[v]!)).toEqual(strip(score.voices[v]!));
    // Les paroles réimportées se replacent sur les mêmes notes.
    const a1 = scoreToAbc({ ...score, chords: undefined }, { showLyrics: true, showSolfa: false, showChords: false });
    const a2 = scoreToAbc({ ...back }, { showLyrics: true, showSolfa: false, showChords: false });
    const wl = (a: string) => a.split('\n').find((l) => l.startsWith('w:'));
    expect(wl(a2)).toBe(wl(a1));
  });

  it('lit un .mxl compressé et une partition « piano » à 2 portées et 4 voix', async () => {
    const xml = `<?xml version="1.0"?><score-partwise version="3.1"><part-list><score-part id="P1"><part-name>Chœur</part-name></score-part></part-list>
<part id="P1"><measure number="1"><attributes><divisions>2</divisions><key><fifths>-1</fifths></key><time><beats>3</beats><beat-type>4</beat-type></time><staves>2</staves><clef number="1"><sign>G</sign><line>2</line></clef><clef number="2"><sign>F</sign><line>4</line></clef></attributes>
<note><pitch><step>A</step><octave>4</octave></pitch><duration>6</duration><voice>1</voice><staff>1</staff><lyric><syllabic>single</syllabic><text>Gloire</text></lyric></note>
<backup><duration>6</duration></backup>
<note><pitch><step>F</step><octave>4</octave></pitch><duration>6</duration><voice>2</voice><staff>1</staff></note>
<backup><duration>6</duration></backup>
<note><pitch><step>C</step><octave>4</octave></pitch><duration>6</duration><voice>5</voice><staff>2</staff></note>
<backup><duration>6</duration></backup>
<note><pitch><step>F</step><octave>3</octave></pitch><duration>6</duration><voice>6</voice><staff>2</staff></note>
</measure></part></score-partwise>`;
    const zip = zipSync({ 'META-INF/container.xml': strToU8('<container><rootfiles><rootfile full-path="score.xml"/></rootfiles></container>'), 'score.xml': strToU8(xml) });
    const file = new Blob([zip as BlobPart]);
    const { score: s } = await readMusicXmlFile(file, parse);
    expect(s.key).toEqual({ tonic: 5, mode: 'major' });
    expect(s.meter).toBe('3/4');
    expect([s.voices.S[0].pitch, s.voices.A![0].pitch, s.voices.T![0].pitch, s.voices.B![0].pitch]).toEqual([69, 65, 60, 53]);
    expect(s.voices.S[0].dur).toBe(12);
    expect(s.lyrics).toBe('Gloire');
  });

  it('le MusicXML exporté est lisible par abcjs une fois réimporté', () => {
    const back = musicXmlToScore(parse(scoreToMusicXml(score))).score;
    const abc = scoreToAbc(back, { showLyrics: true, showSolfa: true, showChords: false });
    expect((abcjs.parseOnly(abc)[0] as any).warnings ?? []).toEqual([]);
  });
});
