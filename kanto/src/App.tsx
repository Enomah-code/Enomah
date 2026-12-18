import abcjs from 'abcjs';
import { useEffect, useMemo, useRef, useState } from 'react';
import { askAiChords } from './ai';
import { readScoreFromPicture } from './omrClient';
import { analyzeInWorker } from './audio/analyze';
import { decodeAudioFile, Recorder } from './audio/recorder';
import { EditorBar, type EditAction } from './components/EditorBar';
import { Player } from './components/Player';
import { ScoreView } from './components/ScoreView';
import { SolfaTable } from './components/SolfaTable';
import { DEMO_LYRICS, DEMO_TEMPO, DEMO_TITLE, demoNotes } from './demo';
import { findInMap, scoreToAbcWithMap } from './music/abc';
import {
  addMeasure,
  blankScore,
  moveDiatonic,
  pitchFromLetter,
  referencePitch,
  removeLastMeasure,
  setDuration,
  setPitch,
  toggleDot,
  toggleTie,
  transposeScore,
  type Selection,
} from './music/edit';
import { arrange, grooveFor, lastCorrections, leadSheetChords, STYLES, styleDef, type StyleId } from './music/arrange';
import { type HarmonicRhythm } from './music/harmonize';
import { ALL_METER_IDS, meterInfo, METER_IDS } from './music/meter';
import { readMusicXmlFile, scoreToMusicXml } from './music/musicxml';
import { buildScore, DEFAULT_SETTINGS, type Settings } from './music/pipeline';
import { estimateTempo, layoutMeasures } from './music/quantize';
import { keyNameFr } from './music/theory';
import type { Key, MeterId, RawNote, Score, VoiceId } from './music/types';
import { deleteProject, listProjects, newId, saveProject, type Project } from './storage';

const INSTRUMENTS: { id: number; label: string }[] = [
  { id: 52, label: 'Chœur « Aah » (voix chantées)' },
  { id: 53, label: 'Voix « Ouh »' },
  { id: 0, label: 'Piano' },
  { id: 19, label: "Orgue d'église" },
  { id: 24, label: 'Guitare' },
  { id: 48, label: 'Cordes' },
  { id: 73, label: 'Flûte' },
];

const VOICE_NAMES: Record<VoiceId, string> = { S: 'Soprano', A: 'Alto', T: 'Ténor', B: 'Basse' };
const ALL_VOICES: VoiceId[] = ['S', 'A', 'T', 'B'];
const KEY_OPTIONS: Key[] = Array.from({ length: 24 }, (_, i) => ({ tonic: i % 12, mode: i < 12 ? 'major' : 'minor' }));
const keyValue = (k: Key) => `${k.tonic}-${k.mode}`;

type Phase = 'idle' | 'recording' | 'analyzing';

export default function App() {
  // ---- Enregistrement
  const [tempo, setTempo] = useState(80);
  const [meter, setMeter] = useState<MeterId>('4/4');
  const [metronome, setMetronome] = useState(true);
  const [phase, setPhase] = useState<Phase>('idle');
  const [beat, setBeat] = useState<{ n: number; counting: boolean } | null>(null);
  const [level, setLevel] = useState(0);
  const [elapsed, setElapsed] = useState(0);
  const [error, setError] = useState<string | null>(null);
  const [notice, setNotice] = useState<string | null>(null);
  const recorder = useRef<Recorder | null>(null);
  const taps = useRef<number[]>([]);

  // ---- Document : la partition éditable (source de vérité)
  const [doc, setDoc] = useState<Score | null>(null);
  const [history, setHistory] = useState<Score[]>([]);
  const [future, setFuture] = useState<Score[]>([]);
  const [selection, setSelection] = useState<Selection | null>(null);
  const [rhythm, setRhythm] = useState<HarmonicRhythm>('temps');
  const [style, setStyle] = useState<StyleId>('benin');
  const [accomp, setAccomp] = useState(true);
  const [aiBusy, setAiBusy] = useState(false);
  const [omrBusy, setOmrBusy] = useState(false);
  /** Durée de saisie (comme le mode de saisie de MuseScore) : utilisée quand on écrit sur un silence. */
  const [inputDur, setInputDur] = useState(4);

  // ---- Transcription d'origine (pour pouvoir la refaire)
  const [raw, setRaw] = useState<RawNote[] | null>(null);
  const [settings, setSettings] = useState<Settings>(DEFAULT_SETTINGS);
  const [detectedKey, setDetectedKey] = useState<Key | null>(null);
  const [audioUrl, setAudioUrl] = useState<string | null>(null);

  const [projectId, setProjectId] = useState<string>(newId());
  const [projects, setProjects] = useState<Project[]>(() => listProjects());
  const [saved, setSaved] = useState(false);

  // ---- Affichage et lecture
  const [showSolfa, setShowSolfa] = useState(true);
  const [showChords, setShowChords] = useState(true);
  const [showLyrics, setShowLyrics] = useState(true);
  const [showSolfaTable, setShowSolfaTable] = useState(true);
  const [instrument, setInstrument] = useState(52);
  const [muted, setMuted] = useState<VoiceId[]>([]);
  const [tune, setTune] = useState<abcjs.TuneObject | null>(null);

  useEffect(() => {
    if (phase !== 'recording') return;
    const t0 = Date.now();
    const id = setInterval(() => setElapsed((Date.now() - t0) / 1000), 200);
    return () => clearInterval(id);
  }, [phase]);

  // ---------------- Document et historique ----------------

  /** Applique une modification (avec annulation possible). */
  const commit = (next: Score, sel?: Selection | null) => {
    if (doc) setHistory((h) => [...h.slice(-79), doc]);
    setDoc(next);
    setFuture([]);
    setSaved(false);
    if (sel !== undefined) setSelection(sel);
  };

  /** Modifie un champ sans créer d'étape d'annulation (titre, paroles…). */
  const patchDoc = (patch: Partial<Score>) => {
    setDoc((d) => (d ? { ...d, ...patch } : d));
    setSaved(false);
  };

  const undo = () => {
    if (!history.length || !doc) return;
    setFuture((f) => [doc, ...f]);
    setDoc(history[history.length - 1]);
    setHistory((h) => h.slice(0, -1));
    setSelection(null);
  };
  const redo = () => {
    if (!future.length || !doc) return;
    setHistory((h) => [...h, doc]);
    setDoc(future[0]);
    setFuture((f) => f.slice(1));
    setSelection(null);
  };

  const openDoc = (d: Score, opts: { raw?: RawNote[] | null; settings?: Settings; detected?: Key | null } = {}) => {
    setDoc(d);
    setHistory([]);
    setFuture([]);
    setSelection(null);
    setMuted([]);
    setRaw(opts.raw ?? null);
    if (opts.settings) setSettings(opts.settings);
    setDetectedKey(opts.detected ?? null);
    setProjectId(newId());
    setSaved(false);
    setTimeout(() => document.getElementById('partition')?.scrollIntoView({ behavior: 'smooth' }), 100);
  };

  /** Transcription à partir des notes de l'enregistrement. */
  const transcribe = (notes: RawNote[], s: Settings) => buildScore(notes, { ...s, harmonize: false, transpose: 0 });

  const voices = doc ? ALL_VOICES.filter((v) => doc.voices[v]) : [];
  const harmonized = !!doc?.voices.A;

  // Accompagnement rythmique du style (percussion, basse, accords).
  const groove = doc ? grooveFor(style, meterInfo(doc.meter).beatTicks === 6) : undefined;
  const accompOn = accomp && !!groove;
  // Sans harmonisation, l'accompagnement a besoin d'une grille d'accords : on la calcule.
  const shown = useMemo(() => {
    if (!doc) return null;
    if (accompOn && groove?.gchord && !doc.chords?.some((c) => c.name)) {
      return { ...doc, chords: leadSheetChords(doc.voices.S, doc.key, doc.meter, rhythm === 'temps' ? 'demi' : rhythm, style) };
    }
    return doc;
  }, [doc, accompOn, groove, rhythm, style]);

  const { abc, map } = useMemo(
    () =>
      shown
        ? scoreToAbcWithMap(shown, { showSolfa, showChords: showChords || (accompOn && !!groove?.gchord), showLyrics, drum: accompOn ? groove?.drum : undefined })
        : { abc: '', map: [] },
    [shown, showSolfa, showChords, showLyrics, accompOn, groove],
  );

  const highlight = useMemo((): [number, number] | null => {
    if (!selection) return null;
    const pieces = map.filter((m) => m.voice === selection.voice && m.index === selection.index);
    return pieces.length ? [pieces[0].start, pieces[pieces.length - 1].end] : null;
  }, [map, selection]);

  const voicesOff = useMemo(
    () => voices.map((v, i) => (muted.includes(v) ? i : -1)).filter((i) => i >= 0),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [voices.join(''), muted],
  );

  // ---------------- Harmonisation ----------------

  const harmonizeDoc = (d: Score, r: HarmonicRhythm, st: StyleId = style, forced?: (string | null)[]): Score => {
    const h = arrange(d.voices.S, d.key, d.meter, r, st, forced);
    const measures = Math.ceil(d.voices.S.reduce((m, n) => Math.max(m, n.start + n.dur), 0) / meterInfo(d.meter).measureTicks);
    return {
      ...d,
      voices: {
        S: d.voices.S,
        A: layoutMeasures(h.A, d.meter, measures),
        T: layoutMeasures(h.T, d.meter, measures),
        B: layoutMeasures(h.B, d.meter, measures),
      },
      chords: h.chords,
    };
  };

  const harmonizeWithAi = async () => {
    if (!doc) return;
    if (!doc.voices.S.some((n) => n.pitch != null)) {
      setNotice('Écrivez ou chantez d’abord une mélodie : il n’y a rien à harmoniser.');
      return;
    }
    setAiBusy(true);
    setNotice(null);
    try {
      // Un accord par demi-mesure au plus : réponse plus rapide et harmonie qui respire.
      const r: HarmonicRhythm = rhythm === 'temps' && meterInfo(doc.meter).beatsPerMeasure > 2 ? 'demi' : rhythm;
      if (r !== rhythm) setRhythm(r);
      const res = await askAiChords(doc, style, r);
      const next = harmonizeDoc(doc, r, style, res.chords);
      commit(next, null);
      const fixed = lastCorrections ? ` ${lastCorrections} accord(s) proposé(s) ne collaient pas à la mélodie : je les ai corrigés.` : '';
      setNotice(`Harmonie proposée par l’IA${res.model ? ` (${res.model})` : ''}. ${res.explication}${fixed}`);
    } catch (e) {
      setNotice('L’IA n’est pas disponible : ' + String((e as Error)?.message ?? e) + ' Vous pouvez utiliser « Harmoniser à 4 voix » sans IA.');
    } finally {
      setAiBusy(false);
    }
  };

  const toggleHarmony = () => {
    if (!doc) return;
    if (harmonized) {
      commit({ ...doc, voices: { S: doc.voices.S }, chords: undefined }, null);
      setMuted([]);
    } else {
      if (!doc.voices.S.some((n) => n.pitch != null)) {
        setNotice('Écrivez ou chantez d’abord une mélodie : il n’y a rien à harmoniser.');
        return;
      }
      commit(harmonizeDoc(doc, rhythm), null);
    }
  };

  // ---------------- Édition ----------------

  const applyEdit = (a: EditAction) => {
    if (a.type === 'undo') return undo();
    if (a.type === 'redo') return redo();
    if (!doc) return;
    if (a.type === 'addMeasure') return commit(addMeasure(doc));
    if (a.type === 'removeMeasure') return commit(removeLastMeasure(doc), null);
    if (a.type === 'deselect') return setSelection(null);
    if (!selection) return;
    const notes = doc.voices[selection.voice];
    const note = notes?.[selection.index];
    if (!notes || !note) return;
    const put = (r: { notes: typeof notes; index: number }) =>
      commit({ ...doc, voices: { ...doc.voices, [selection.voice]: r.notes } }, { voice: selection.voice, index: r.index });

    switch (a.type) {
      case 'move': {
        const next = Math.max(0, Math.min(notes.length - 1, selection.index + a.delta));
        setSelection({ ...selection, index: next });
        return;
      }
      case 'semitone':
      case 'octave':
        if (note.pitch == null) return;
        return put(setPitch(notes, selection.index, note.pitch + (a.type === 'octave' ? 12 * a.delta : a.delta), doc.meter));
      case 'letter': {
        const pitch = pitchFromLetter(a.letter, doc.key, referencePitch(notes, selection.index, selection.voice));
        if (note.pitch != null) return put(setPitch(notes, selection.index, pitch, doc.meter));
        // Sur un silence : on écrit une note de la durée de saisie, puis on passe à la suite.
        const sized = setDuration(notes, selection.index, inputDur, doc.meter);
        const written = setPitch(sized.notes, sized.index, pitch, doc.meter);
        let next = written.index + 1;
        while (written.notes[next - 1]?.tieNext) next++;
        if (next >= written.notes.length) {
          const extended = addMeasure({ ...doc, voices: { ...doc.voices, [selection.voice]: written.notes } });
          return commit(extended, { voice: selection.voice, index: next });
        }
        return put({ notes: written.notes, index: next });
      }
      case 'rest':
        return put(setPitch(notes, selection.index, null, doc.meter));
      case 'duration':
        setInputDur(a.ticks);
        return put(setDuration(notes, selection.index, a.ticks, doc.meter));
      case 'dot':
        return put(toggleDot(notes, selection.index, doc.meter));
      case 'tie':
        return put(toggleTie(notes, selection.index, doc.meter));
    }
  };

  const onNoteClick = (startChar: number, endChar: number, dragSteps: number) => {
    const hit = findInMap(map, startChar, endChar);
    if (!hit || !doc) return;
    const sel = { voice: hit.voice, index: hit.index };
    const note = doc.voices[hit.voice]?.[hit.index];
    if (dragSteps && note && note.pitch != null) {
      // Glisser vers le bas = pas positifs : on descend dans la gamme.
      const notes = doc.voices[hit.voice]!;
      const r = setPitch(notes, hit.index, moveDiatonic(note.pitch, -dragSteps, doc.key), doc.meter);
      commit({ ...doc, voices: { ...doc.voices, [hit.voice]: r.notes } }, { voice: hit.voice, index: r.index });
    } else setSelection(sel);
  };

  // Raccourcis clavier (comme MuseScore), sauf pendant la saisie d'un texte.
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
      const ctrl = e.ctrlKey || e.metaKey;
      let a: EditAction | null = null;
      if (ctrl && e.key.toLowerCase() === 'z') a = e.shiftKey ? { type: 'redo' } : { type: 'undo' };
      else if (ctrl && e.key.toLowerCase() === 'y') a = { type: 'redo' };
      else if (!selection) return;
      else if (e.key === 'ArrowUp') a = ctrl ? { type: 'octave', delta: 1 } : { type: 'semitone', delta: 1 };
      else if (e.key === 'ArrowDown') a = ctrl ? { type: 'octave', delta: -1 } : { type: 'semitone', delta: -1 };
      else if (e.key === 'ArrowLeft') a = { type: 'move', delta: -1 };
      else if (e.key === 'ArrowRight') a = { type: 'move', delta: 1 };
      else if (/^[a-gA-G]$/.test(e.key) && !ctrl) a = { type: 'letter', letter: e.key };
      else if (['3', '4', '5', '6', '7'].includes(e.key)) a = { type: 'duration', ticks: { '3': 1, '4': 2, '5': 4, '6': 8, '7': 16 }[e.key]! };
      else if (e.key === '.') a = { type: 'dot' };
      else if (e.key === '+') a = { type: 'tie' };
      else if (e.key === '0' || e.key === 'Delete' || e.key === 'Backspace') a = { type: 'rest' };
      else if (e.key === 'Escape') a = { type: 'deselect' };
      if (a) {
        e.preventDefault();
        applyEdit(a);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  });

  // ---------------- Sources : enregistrement, fichier, exemple, vierge ----------------

  const loadNotes = (notes: RawNote[], s: Settings) => {
    if (notes.length === 0) {
      setError("Aucune note n'a été entendue. Rapprochez-vous du micro et chantez un peu plus fort.");
      return;
    }
    setError(null);
    const r = transcribe(notes, s);
    openDoc(r.score, { raw: notes, settings: s, detected: r.detectedKey });
  };

  const startRecording = async () => {
    setError(null);
    const r = new Recorder();
    recorder.current = r;
    try {
      setPhase('recording');
      setElapsed(0);
      await r.start({
        metronome,
        tempo,
        beatsPerMeasure: meterInfo(meter).beatsPerMeasure,
        countIn: 1,
        onBeat: (n, counting) => setBeat({ n, counting }),
        onLevel: setLevel,
      });
    } catch (e) {
      setPhase('idle');
      setError(
        "Impossible d'accéder au micro. Autorisez le micro pour ce site dans votre navigateur, puis réessayez. (" +
          String((e as Error)?.message ?? e) +
          ')',
      );
    }
  };

  const stopRecording = async () => {
    const r = recorder.current;
    if (!r) return;
    setPhase('analyzing');
    setBeat(null);
    setLevel(0);
    try {
      const rec = await r.stop();
      if (audioUrl) URL.revokeObjectURL(audioUrl);
      setAudioUrl(URL.createObjectURL(rec.wav));
      const notes = await analyzeInWorker(rec.samples, rec.sampleRate);
      const base = { ...DEFAULT_SETTINGS, meter };
      if (rec.downbeat !== null) loadNotes(notes, { ...base, tempo, offset: rec.downbeat });
      else {
        const est = estimateTempo(notes, meter);
        loadNotes(notes, { ...base, tempo: est.tempo, offset: est.offset });
      }
    } catch (e) {
      setError("L'analyse a échoué : " + String((e as Error)?.message ?? e));
    } finally {
      setPhase('idle');
    }
  };

  const importAudio = async (file: File) => {
    setError(null);
    setPhase('analyzing');
    try {
      const { samples, sampleRate } = await decodeAudioFile(file);
      if (audioUrl) URL.revokeObjectURL(audioUrl);
      setAudioUrl(URL.createObjectURL(file));
      const notes = await analyzeInWorker(samples, sampleRate);
      const est = estimateTempo(notes, meter);
      loadNotes(notes, { ...DEFAULT_SETTINGS, meter, tempo: est.tempo, offset: est.offset, title: file.name.replace(/\.[^.]+$/, '') });
    } catch (e) {
      setError('Ce fichier audio ne peut pas être lu : ' + String((e as Error)?.message ?? e));
    } finally {
      setPhase('idle');
    }
  };

  const importScore = async (file: File) => {
    setError(null);
    setNotice(null);
    try {
      const { score, warnings } = await readMusicXmlFile(file, (xml) => new DOMParser().parseFromString(xml, 'application/xml'));
      if (!score.title) score.title = file.name.replace(/\.[^.]+$/, '');
      if (audioUrl) URL.revokeObjectURL(audioUrl);
      setAudioUrl(null);
      openDoc(score);
      if (warnings.length) setNotice(warnings.join(' '));
    } catch (e) {
      setError('Cette partition ne peut pas être lue : ' + String((e as Error)?.message ?? e));
    }
  };

  const importPicture = async (file: File) => {
    setError(null);
    setNotice(null);
    setOmrBusy(true);
    try {
      const { score, warnings } = await readScoreFromPicture(file);
      if (!score.title) score.title = file.name.replace(/\.[^.]+$/, '');
      if (audioUrl) URL.revokeObjectURL(audioUrl);
      setAudioUrl(null);
      openDoc(score);
      setNotice(
        'Partition lue par l’IA. Relisez-la avec l’original : l’IA peut se tromper sur une note ou un rythme. Touchez une note pour la corriger, puis harmonisez ou écoutez.' +
          (warnings.length ? ' ' + warnings.join(' ') : ''),
      );
    } catch (e) {
      setError('Lecture impossible : ' + String((e as Error)?.message ?? e));
    } finally {
      setOmrBusy(false);
    }
  };

  const loadDemo = () => {
    if (audioUrl) URL.revokeObjectURL(audioUrl);
    setAudioUrl(null);
    setMeter('4/4');
    setTempo(DEMO_TEMPO);
    const s = { ...DEFAULT_SETTINGS, tempo: DEMO_TEMPO, meter: '4/4' as MeterId, offset: 0 };
    const r = transcribe(demoNotes(), s);
    openDoc({ ...r.score, title: DEMO_TITLE, lyrics: DEMO_LYRICS }, { raw: demoNotes(), settings: s, detected: r.detectedKey });
  };

  const newBlank = () => {
    if (audioUrl) URL.revokeObjectURL(audioUrl);
    setAudioUrl(null);
    const d = blankScore(meter, { tonic: 0, mode: 'major' }, tempo);
    openDoc(d);
    setSelection({ voice: 'S', index: 0 });
  };

  /** Refait la transcription avec d'autres réglages (perd les modifications manuelles). */
  const retranscribe = (patch: Partial<Settings>) => {
    if (!raw || !doc) return;
    if (history.length && !confirm('Refaire la transcription effacera vos modifications manuelles. Continuer ?')) return;
    const s = { ...settings, ...patch };
    setSettings(s);
    const r = transcribe(raw, s);
    let next: Score = { ...r.score, title: doc.title, lyrics: doc.lyrics };
    if (harmonized) next = harmonizeDoc(next, rhythm);
    setDetectedKey(r.detectedKey);
    commit(next, null);
  };

  const tapTempo = () => {
    const now = performance.now();
    taps.current = [...taps.current.filter((t) => now - t < 3000), now];
    if (taps.current.length >= 3) {
      const iv = taps.current.slice(1).map((t, i) => t - taps.current[i]);
      const avg = iv.reduce((a, b) => a + b, 0) / iv.length;
      setTempo(Math.round(Math.min(200, Math.max(40, 60000 / avg))));
    }
  };

  // ---------------- Sauvegarde et export ----------------

  const save = () => {
    if (!doc) return;
    saveProject({
      id: projectId,
      title: doc.title || 'Sans titre',
      createdAt: Date.now(),
      updatedAt: Date.now(),
      doc,
      raw: raw ?? undefined,
      settings: raw ? settings : undefined,
    });
    setProjects(listProjects());
    setSaved(true);
  };

  const open = (p: Project) => {
    let d = p.doc;
    if (!d && p.raw && p.settings) {
      // Ancienne sauvegarde : on refait la partition à partir de l'enregistrement.
      const old = p.settings as Settings & { harmonize?: boolean; rhythm?: HarmonicRhythm };
      d = { ...transcribe(p.raw, { ...DEFAULT_SETTINGS, ...old }).score, title: old.title, lyrics: old.lyrics };
      if (old.harmonize) d = harmonizeDoc(d, old.rhythm ?? 'temps');
    }
    if (!d) return;
    setAudioUrl(null);
    openDoc(d, { raw: p.raw ?? null, settings: p.settings ? { ...DEFAULT_SETTINGS, ...p.settings } : DEFAULT_SETTINGS });
    setProjectId(p.id);
    setSaved(true);
  };

  const download = (blob: Blob, name: string) => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = name;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  };
  const fileBase = ((doc?.title || 'partition').replace(/[^\p{L}\p{N} _-]/gu, '').trim() || 'partition');
  const exportMidi = () => {
    const midi = abcjs.synth.getMidiFile(abc, { midiOutputType: 'binary', chordsOff: true, program: instrument }) as unknown as Uint8Array[];
    if (midi[0]) download(new Blob([midi[0] as BlobPart], { type: 'audio/midi' }), fileBase + '.mid');
  };
  const exportMusicXml = () => {
    if (doc) download(new Blob([scoreToMusicXml(doc)], { type: 'application/vnd.recordare.musicxml+xml' }), fileBase + '.musicxml');
  };

  const toggleMute = (v: VoiceId) => setMuted((m) => (m.includes(v) ? m.filter((x) => x !== v) : [...m, v]));
  const solo = (v: VoiceId) => setMuted(voices.filter((x) => x !== v));

  const mi = doc ? meterInfo(doc.meter) : meterInfo(meter);
  const qpm = doc ? (doc.tempo * mi.beatTicks) / 4 : 80;

  // ---------------- Rendu ----------------

  return (
    <div className="app">
      <header className="top">
        <div className="brand">
          <span className="logo" aria-hidden>
            ♪
          </span>
          <div>
            <h1>Kanto</h1>
            <p>Chantez, la partition s'écrit.</p>
          </div>
        </div>
      </header>

      <main>
        {/* 1. Commencer */}
        <section className="card" aria-labelledby="t-chanter">
          <h2 id="t-chanter">
            <span className="step">1</span> Chanter ou ouvrir une partition
          </h2>

          <div className="row">
            <label className="field">
              <span>Tempo (temps par minute)</span>
              <div className="tempo">
                <input type="range" min={40} max={200} value={tempo} onChange={(e) => setTempo(+e.target.value)} disabled={phase !== 'idle'} aria-label="Tempo" />
                <input
                  type="number"
                  min={40}
                  max={200}
                  value={tempo}
                  onChange={(e) => setTempo(Math.min(200, Math.max(40, +e.target.value || 80)))}
                  disabled={phase !== 'idle'}
                  className="num"
                  aria-label="Tempo en chiffres"
                />
                <button type="button" className="ghost" onClick={tapTempo} disabled={phase !== 'idle'}>
                  Taper le tempo
                </button>
              </div>
            </label>
          </div>

          <div className="row">
            <div className="field">
              <span>Mesure</span>
              <div className="seg" role="radiogroup" aria-label="Mesure">
                {METER_IDS.map((m) => (
                  <button key={m} type="button" role="radio" aria-checked={meter === m} className={meter === m ? 'on' : ''} onClick={() => setMeter(m)} disabled={phase !== 'idle'}>
                    {m}
                  </button>
                ))}
              </div>
            </div>
            <div className="field">
              <span>Métronome</span>
              <div className="seg" role="radiogroup" aria-label="Métronome">
                <button type="button" role="radio" aria-checked={metronome} className={metronome ? 'on' : ''} onClick={() => setMetronome(true)} disabled={phase !== 'idle'}>
                  Avec (conseillé)
                </button>
                <button type="button" role="radio" aria-checked={!metronome} className={!metronome ? 'on' : ''} onClick={() => setMetronome(false)} disabled={phase !== 'idle'}>
                  Sans
                </button>
              </div>
            </div>
          </div>

          <div className="record">
            {phase === 'recording' ? (
              <>
                <div className="beats" aria-live="polite">
                  {metronome &&
                    Array.from({ length: meterInfo(meter).beatsPerMeasure }, (_, i) => (
                      <span key={i} className={'dot' + (beat?.n === i ? ' lit' : '') + (i === 0 ? ' first' : '')} />
                    ))}
                  <strong>{metronome && beat?.counting !== false ? 'Préparez-vous…' : 'Chantez !'}</strong>
                </div>
                <div className="meter-bar" aria-hidden>
                  <div style={{ width: `${Math.round(level * 100)}%` }} />
                </div>
                <button type="button" className="rec stop" onClick={stopRecording}>
                  <span className="sq" aria-hidden /> Arrêter · {Math.floor(elapsed / 60)}:{String(Math.floor(elapsed % 60)).padStart(2, '0')}
                </button>
              </>
            ) : (
              <button type="button" className="rec" onClick={startRecording} disabled={phase !== 'idle'}>
                {phase === 'analyzing' ? (
                  <>
                    <span className="spinner" aria-hidden /> Analyse du chant…
                  </>
                ) : (
                  <>
                    <span className="circle" aria-hidden /> Enregistrer
                  </>
                )}
              </button>
            )}
          </div>

          <div className="alt">
            <label className={'ghost file ai' + (omrBusy ? ' busy' : '')}>
              {omrBusy ? (
                <>
                  <span className="spinner dark" aria-hidden /> Lecture de la partition… (jusqu’à 4 minutes)
                </>
              ) : (
                '📷 Photo ou PDF d’une partition (IA)'
              )}
              <input
                type="file"
                accept="image/*,application/pdf,.pdf,.jpg,.jpeg,.png,.heic,.webp,audio/*,.mp3,.m4a,.aac,.wav,.ogg,.oga,.opus,.flac,.caf,.aiff,audio/mpeg,audio/mp3,audio/mp4,audio/x-m4a,audio/aac,audio/wav,audio/x-wav"
                disabled={phase !== 'idle' || omrBusy}
                onChange={(e) => {
                  const f = e.target.files?.[0];
                  // Un fichier audio choisi ici est analysé comme un chant enregistré.
                  if (f && (f.type.startsWith('audio/') || /\.(mp3|m4a|aac|wav|ogg|oga|opus|flac|caf|aiff?)$/i.test(f.name))) importAudio(f);
                  else if (f) importPicture(f);
                  e.target.value = '';
                }}
              />
            </label>
            <label className="ghost file">
              Importer une partition (MusicXML)
              <input
                type="file"
                accept=".musicxml,.xml,.mxl,.mscz,application/vnd.recordare.musicxml+xml,application/vnd.recordare.musicxml,application/xml,text/xml,application/zip"
                disabled={phase !== 'idle'}
                onChange={(e) => {
                  if (e.target.files?.[0]) importScore(e.target.files[0]);
                  e.target.value = '';
                }}
              />
            </label>
            <button type="button" className="ghost" onClick={newBlank} disabled={phase !== 'idle'}>
              Écrire une partition
            </button>
            <label className="ghost file">
              Importer un audio
              <input
                type="file"
                accept="audio/*,.mp3,.m4a,.aac,.wav,.ogg,.oga,.opus,.flac,.caf,.aiff,audio/mpeg,audio/mp3,audio/mp4,audio/x-m4a,audio/aac,audio/wav,audio/x-wav"
                disabled={phase !== 'idle'}
                onChange={(e) => {
                  if (e.target.files?.[0]) importAudio(e.target.files[0]);
                  e.target.value = '';
                }}
              />
            </label>
            <button type="button" className="ghost" onClick={loadDemo} disabled={phase !== 'idle'}>
              Exemple
            </button>
          </div>

          <p className="hint">
            {metronome
              ? 'Une mesure de décompte, puis chantez sur les clics. Une seule voix à la fois, dans un endroit calme.'
              : 'Chantez librement : le tempo sera estimé, vous pourrez le corriger ensuite.'}{' '}
            Une photo ou un PDF de partition est lu par l’IA gratuite (le fichier est envoyé à Google). Depuis MuseScore : « Fichier → Exporter → MusicXML », puis importez le fichier ici.
          </p>
          {error && (
            <p className="error" role="alert">
              {error}
            </p>
          )}
        </section>

        {/* 2. Partition */}
        {doc && (
          <>
            <section className="card" id="partition" aria-labelledby="t-partition">
              <h2 id="t-partition">
                <span className="step">2</span> Partition
              </h2>

              <label className="field">
                <span>Titre</span>
                <input type="text" value={doc.title} placeholder="Titre du chant" onChange={(e) => patchDoc({ title: e.target.value })} />
              </label>

              <div className="chips">
                <span className="chip">
                  Tonalité : <b>{keyNameFr(doc.key)}</b>
                </span>
                <span className="chip">
                  Tempo : <b>{doc.tempo} / min</b>
                </span>
                <span className="chip">
                  Mesure : <b>{doc.meter}</b>
                </span>
                <span className="chip">
                  Voix : <b>{voices.length === 1 ? 'mélodie' : voices.join(' ')}</b>
                </span>
              </div>
              {notice && <p className="notice">{notice}</p>}

              <EditorBar score={doc} selection={selection} canUndo={history.length > 0} canRedo={future.length > 0} onAction={applyEdit} />

              <div className="print-area">
                <ScoreView abc={abc} onRendered={setTune} onNoteClick={onNoteClick} highlight={highlight} />
                {showSolfaTable && (
                  <div className="solfa-wrap">
                    <h3>Tonic sol-fa</h3>
                    <p className="solfa-head">
                      Doh = {keyNameFr({ tonic: doc.key.mode === 'major' ? doc.key.tonic : (doc.key.tonic + 3) % 12, mode: 'major' }).replace(' majeur', '')} · {doc.meter} · {doc.tempo}{' '}
                      temps / min
                    </p>
                    <SolfaTable score={doc} />
                  </div>
                )}
              </div>

              <div className="toggles">
                <Toggle label="Sol-fa sous les notes" on={showSolfa} set={setShowSolfa} />
                <Toggle label="Tableau sol-fa" on={showSolfaTable} set={setShowSolfaTable} />
                <Toggle label="Accords" on={showChords} set={setShowChords} />
                <Toggle label="Paroles" on={showLyrics} set={setShowLyrics} />
              </div>

              <details className="adjust">
                <summary>Tonalité, tempo, mesure, transposition</summary>
                <div className="grid">
                  <label className="field">
                    <span>Tonalité (armure)</span>
                    <select
                      value={keyValue(doc.key)}
                      onChange={(e) => {
                        const [t, m] = e.target.value.split('-');
                        commit({ ...doc, key: { tonic: +t, mode: m as Key['mode'] } });
                      }}
                    >
                      {KEY_OPTIONS.map((k) => (
                        <option key={keyValue(k)} value={keyValue(k)}>
                          {keyNameFr(k)}
                          {detectedKey && keyValue(k) === keyValue(detectedKey) ? ' (détectée)' : ''}
                        </option>
                      ))}
                    </select>
                  </label>
                  <div className="field">
                    <span>Transposer toute la partition</span>
                    <div className="stepper">
                      <button type="button" onClick={() => commit(transposeScore(doc, -1))} aria-label="Un demi-ton plus bas">
                        −
                      </button>
                      <b>demi-ton</b>
                      <button type="button" onClick={() => commit(transposeScore(doc, 1))} aria-label="Un demi-ton plus haut">
                        +
                      </button>
                    </div>
                  </div>
                  <label className="field">
                    <span>Tempo (temps par minute)</span>
                    <input type="number" min={30} max={240} value={doc.tempo} onChange={(e) => patchDoc({ tempo: Math.min(240, Math.max(30, +e.target.value || 80)) })} />
                  </label>
                  {!raw && (
                    <label className="field">
                      <span>Mesure</span>
                      <select value={doc.meter} onChange={(e) => commit({ ...doc, meter: e.target.value as MeterId, voices: Object.fromEntries(Object.entries(doc.voices).map(([v, n]) => [v, layoutMeasures(n!, e.target.value as MeterId)])) as Score['voices'] })}>
                        {ALL_METER_IDS.map((m) => (
                          <option key={m}>{m}</option>
                        ))}
                      </select>
                    </label>
                  )}
                </div>
                {raw && (
                  <>
                    <h3>Refaire la transcription du chant</h3>
                    <div className="grid">
                      <label className="field">
                        <span>Tempo du chant</span>
                        <input type="number" min={40} max={200} value={settings.tempo} onChange={(e) => retranscribe({ tempo: Math.min(200, Math.max(40, +e.target.value || 80)) })} />
                      </label>
                      <label className="field">
                        <span>Mesure</span>
                        <select value={settings.meter} onChange={(e) => retranscribe({ meter: e.target.value as MeterId })}>
                          {METER_IDS.map((m) => (
                            <option key={m}>{m}</option>
                          ))}
                        </select>
                      </label>
                      <div className="field">
                        <span>Décaler le départ</span>
                        <div className="stepper">
                          <button type="button" onClick={() => retranscribe({ offset: settings.offset - (60 / settings.tempo) * (meterInfo(settings.meter).beatTicks === 6 ? 1 / 3 : 1 / 2) })} aria-label="Plus tôt d'une croche">
                            ◀
                          </button>
                          <b>une croche</b>
                          <button type="button" onClick={() => retranscribe({ offset: settings.offset + (60 / settings.tempo) * (meterInfo(settings.meter).beatTicks === 6 ? 1 / 3 : 1 / 2) })} aria-label="Plus tard d'une croche">
                            ▶
                          </button>
                        </div>
                      </div>
                      <label className="field">
                        <span>Précision du rythme</span>
                        <select value={settings.precision} onChange={(e) => retranscribe({ precision: e.target.value as Settings['precision'] })}>
                          <option value="croche">Croches (plus lisible)</option>
                          <option value="double">Doubles croches (plus précis)</option>
                        </select>
                      </label>
                    </div>
                    <Toggle label="Ramener les notes douteuses dans la gamme" on={settings.snapToScale} set={(v) => retranscribe({ snapToScale: v })} />
                  </>
                )}
              </details>

              <label className="field">
                <span>Paroles</span>
                <textarea
                  rows={3}
                  value={doc.lyrics}
                  placeholder="Tapez les paroles : elles se placent sous les notes. Ex. : Gloi-re à Dieu au plus haut des cieux"
                  onChange={(e) => patchDoc({ lyrics: e.target.value })}
                />
              </label>
              <p className="hint">
                Les syllabes sont coupées automatiquement. Pour choisir vous-même, mettez des tirets (« A-lle-lu-ia »). Un « _ » tient la syllabe sur la note suivante.
              </p>

              <div className="harmo-box">
                <div className="harmo">
                  <label className="field inline">
                    <span>Style du chant</span>
                    <select
                      value={style}
                      onChange={(e) => {
                        const st = e.target.value as StyleId;
                        setStyle(st);
                        if (harmonized) commit(harmonizeDoc(doc, rhythm, st), null);
                      }}
                    >
                      {STYLES.map((st) => (
                        <option key={st.id} value={st.id}>
                          {st.label}
                        </option>
                      ))}
                    </select>
                  </label>
                  <label className="field inline">
                    <span>Changement d'accord</span>
                    <select
                      value={rhythm}
                      onChange={(e) => {
                        const r = e.target.value as HarmonicRhythm;
                        setRhythm(r);
                        if (harmonized) commit(harmonizeDoc(doc, r), null);
                      }}
                    >
                      <option value="temps">À chaque temps</option>
                      <option value="demi">Toutes les demi-mesures</option>
                      <option value="mesure">À chaque mesure</option>
                    </select>
                  </label>
                </div>
                <p className="hint">{STYLES.find((x) => x.id === style)?.description}</p>
                <div className="harmo">
                  <button type="button" className={'big' + (harmonized ? ' on' : '')} onClick={toggleHarmony} aria-pressed={harmonized}>
                    {harmonized ? '✓ 4 voix (SATB) — retirer' : 'Harmoniser à 4 voix (SATB)'}
                  </button>
                  <button type="button" className="ghost ai" onClick={harmonizeWithAi} disabled={aiBusy}>
                    {aiBusy ? (
                      <>
                        <span className="spinner dark" aria-hidden /> L’IA réfléchit… (jusqu’à 2 minutes)
                      </>
                    ) : (
                      '✨ Proposer avec l’IA (gratuit)'
                    )}
                  </button>
                  {harmonized && (
                    <button type="button" className="ghost" onClick={() => commit(harmonizeDoc(doc, rhythm), null)}>
                      Refaire l'harmonie
                    </button>
                  )}
                </div>
                <p className="hint">
                  L’IA propose les accords (à chaque essai, une idée différente) ; Kanto vérifie qu’ils collent à la mélodie puis écrit les 4 voix. La mélodie, le titre
                  et les paroles sont alors envoyés à Google Gemini (offre gratuite).
                </p>
              </div>
            </section>

            {/* 3. Écouter */}
            <section className="card" aria-labelledby="t-ecouter">
              <h2 id="t-ecouter">
                <span className="step">3</span> Écouter
              </h2>
              <div className="row">
                <label className="field">
                  <span>Instrument</span>
                  <select value={instrument} onChange={(e) => setInstrument(+e.target.value)}>
                    {INSTRUMENTS.map((i) => (
                      <option key={i.id} value={i.id}>
                        {i.label}
                      </option>
                    ))}
                  </select>
                </label>
              </div>
              {styleDef(style).groove ? (
                <Toggle label={`Accompagnement rythmique (${styleDef(style).label})`} on={accomp} set={setAccomp} />
              ) : (
                <p className="hint">Ce style se chante a cappella : pas d’accompagnement rythmique.</p>
              )}
              {styleDef(style).meterHint && doc.meter !== styleDef(style).meterHint && (
                <p className="hint">Ce style se joue d’habitude en {styleDef(style).meterHint} ; votre chant est en {doc.meter}.</p>
              )}
              {voices.length > 1 && (
                <div className="field">
                  <span>Voix entendues (appui long ou double-clic : la voix seule)</span>
                  <div className="voices">
                    {voices.map((v) => (
                      <button
                        key={v}
                        type="button"
                        className={'voice' + (muted.includes(v) ? '' : ' on')}
                        aria-pressed={!muted.includes(v)}
                        onClick={() => toggleMute(v)}
                        onDoubleClick={() => solo(v)}
                        onContextMenu={(e) => {
                          e.preventDefault();
                          solo(v);
                        }}
                      >
                        {VOICE_NAMES[v]}
                      </button>
                    ))}
                    <button type="button" className="ghost" onClick={() => setMuted([])}>
                      Toutes ensemble
                    </button>
                  </div>
                </div>
              )}
              <Player tune={tune} voicesOff={voicesOff} program={instrument} qpm={qpm} groove={accompOn ? groove : undefined} />
              {audioUrl && (
                <div className="field">
                  <span>Mon enregistrement</span>
                  <audio controls src={audioUrl} />
                </div>
              )}
            </section>

            {/* 4. Garder */}
            <section className="card" aria-labelledby="t-garder">
              <h2 id="t-garder">
                <span className="step">4</span> Garder et partager
              </h2>
              <div className="actions">
                <button type="button" className="primary" onClick={save}>
                  {saved ? '✓ Enregistrée dans mes partitions' : 'Enregistrer dans mes partitions'}
                </button>
                <button type="button" className="ghost" onClick={exportMusicXml}>
                  MusicXML (MuseScore)
                </button>
                <button type="button" className="ghost" onClick={() => window.print()}>
                  PDF / Imprimer
                </button>
                <button type="button" className="ghost" onClick={exportMidi}>
                  MIDI
                </button>
              </div>
              <p className="hint">Le fichier MusicXML s'ouvre dans MuseScore (ordinateur et téléphone) pour des retouches avancées.</p>
            </section>
          </>
        )}

        {projects.length > 0 && (
          <section className="card" aria-labelledby="t-mes">
            <h2 id="t-mes">Mes partitions</h2>
            <ul className="projects">
              {projects.map((p) => (
                <li key={p.id}>
                  <button type="button" className="link" onClick={() => open(p)}>
                    {p.title}
                  </button>
                  <span className="date">{new Date(p.updatedAt).toLocaleDateString('fr-FR')}</span>
                  <button
                    type="button"
                    className="del"
                    aria-label={`Supprimer ${p.title}`}
                    onClick={() => {
                      if (confirm(`Supprimer « ${p.title} » ?`)) {
                        deleteProject(p.id);
                        setProjects(listProjects());
                      }
                    }}
                  >
                    ✕
                  </button>
                </li>
              ))}
            </ul>
          </section>
        )}
      </main>

      <footer className="foot">Tout se passe sur votre appareil : rien n'est envoyé sur internet, sauf les sons d'instruments téléchargés pour la lecture.</footer>
    </div>
  );
}

function Toggle({ label, on, set }: { label: string; on: boolean; set: (v: boolean) => void }) {
  return (
    <label className="toggle">
      <input type="checkbox" checked={on} onChange={(e) => set(e.target.checked)} />
      <span className="sw" aria-hidden />
      {label}
    </label>
  );
}
