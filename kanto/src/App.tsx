import abcjs from 'abcjs';
import { useEffect, useMemo, useRef, useState } from 'react';
import { analyzeInWorker } from './audio/analyze';
import { decodeAudioFile, Recorder } from './audio/recorder';
import { Player } from './components/Player';
import { ScoreView } from './components/ScoreView';
import { SolfaTable } from './components/SolfaTable';
import { DEMO_LYRICS, DEMO_TEMPO, DEMO_TITLE, demoNotes } from './demo';
import { scoreToAbc } from './music/abc';
import type { HarmonicRhythm } from './music/harmonize';
import { meterInfo, METER_IDS } from './music/meter';
import { buildScore, DEFAULT_SETTINGS, type Settings } from './music/pipeline';
import { estimateTempo } from './music/quantize';
import { keyNameFr } from './music/theory';
import type { Key, MeterId, RawNote, VoiceId } from './music/types';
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

type Phase = 'idle' | 'recording' | 'analyzing';

const KEY_OPTIONS: Key[] = Array.from({ length: 24 }, (_, i) => ({
  tonic: i % 12,
  mode: i < 12 ? 'major' : 'minor',
}));

export default function App() {
  // Réglages d'enregistrement
  const [tempo, setTempo] = useState(80);
  const [meter, setMeter] = useState<MeterId>('4/4');
  const [metronome, setMetronome] = useState(true);
  const [phase, setPhase] = useState<Phase>('idle');
  const [beat, setBeat] = useState<{ n: number; counting: boolean } | null>(null);
  const [level, setLevel] = useState(0);
  const [elapsed, setElapsed] = useState(0);
  const [error, setError] = useState<string | null>(null);
  const recorder = useRef<Recorder | null>(null);
  const taps = useRef<number[]>([]);

  // Résultat
  const [raw, setRaw] = useState<RawNote[] | null>(null);
  const [settings, setSettings] = useState<Settings>(DEFAULT_SETTINGS);
  const [audioUrl, setAudioUrl] = useState<string | null>(null);
  const [projectId, setProjectId] = useState<string>(newId());
  const [projects, setProjects] = useState<Project[]>(() => listProjects());
  const [saved, setSaved] = useState(false);

  // Affichage et lecture
  const [showSolfa, setShowSolfa] = useState(true);
  const [showChords, setShowChords] = useState(true);
  const [showLyrics, setShowLyrics] = useState(true);
  const [showSolfaTable, setShowSolfaTable] = useState(true);
  const [instrument, setInstrument] = useState(52);
  const [muted, setMuted] = useState<VoiceId[]>([]);
  const [tune, setTune] = useState<abcjs.TuneObject | null>(null);

  const update = (patch: Partial<Settings>) => {
    setSettings((s) => ({ ...s, ...patch }));
    setSaved(false);
  };

  // Chronomètre pendant l'enregistrement
  useEffect(() => {
    if (phase !== 'recording') return;
    const t0 = Date.now();
    const id = setInterval(() => setElapsed((Date.now() - t0) / 1000), 200);
    return () => clearInterval(id);
  }, [phase]);

  const result = useMemo(() => (raw && raw.length ? buildScore(raw, settings) : null), [raw, settings]);
  const score = result?.score ?? null;
  const voices = score ? ALL_VOICES.filter((v) => score.voices[v]) : [];

  const abc = useMemo(() => {
    if (!score) return '';
    return scoreToAbc(score, { showSolfa, showChords, showLyrics });
  }, [score, showSolfa, showChords, showLyrics]);

  const voicesOff = useMemo(
    () => voices.map((v, i) => (muted.includes(v) ? i : -1)).filter((i) => i >= 0),
    [voices.join(''), muted],
  );

  // ---------------- Actions ----------------

  const loadNotes = (notes: RawNote[], base: Partial<Settings>) => {
    if (notes.length === 0) {
      setError("Aucune note n'a été entendue. Rapprochez-vous du micro et chantez un peu plus fort.");
      setRaw(null);
      return;
    }
    setError(null);
    setRaw(notes);
    setProjectId(newId());
    setSaved(false);
    setMuted([]);
    setSettings({ ...DEFAULT_SETTINGS, meter, tempo, ...base });
    setTimeout(() => document.getElementById('partition')?.scrollIntoView({ behavior: 'smooth' }), 100);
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
      if (rec.downbeat !== null) {
        loadNotes(notes, { tempo, meter, offset: rec.downbeat });
      } else {
        const est = estimateTempo(notes, meter);
        loadNotes(notes, { tempo: est.tempo, meter, offset: est.offset });
      }
    } catch (e) {
      setError("L'analyse a échoué : " + String((e as Error)?.message ?? e));
    } finally {
      setPhase('idle');
    }
  };

  const importFile = async (file: File) => {
    setError(null);
    setPhase('analyzing');
    try {
      const { samples, sampleRate } = await decodeAudioFile(file);
      if (audioUrl) URL.revokeObjectURL(audioUrl);
      setAudioUrl(URL.createObjectURL(file));
      const notes = await analyzeInWorker(samples, sampleRate);
      const est = estimateTempo(notes, meter);
      loadNotes(notes, { tempo: est.tempo, meter, offset: est.offset, title: file.name.replace(/\.[^.]+$/, '') });
    } catch (e) {
      setError('Ce fichier audio ne peut pas être lu : ' + String((e as Error)?.message ?? e));
    } finally {
      setPhase('idle');
    }
  };

  const loadDemo = () => {
    if (audioUrl) URL.revokeObjectURL(audioUrl);
    setAudioUrl(null);
    setMeter('4/4');
    setTempo(DEMO_TEMPO);
    loadNotes(demoNotes(), { tempo: DEMO_TEMPO, meter: '4/4', offset: 0, title: DEMO_TITLE, lyrics: DEMO_LYRICS });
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

  const save = () => {
    if (!raw) return;
    const p: Project = {
      id: projectId,
      title: settings.title || 'Sans titre',
      createdAt: Date.now(),
      updatedAt: Date.now(),
      raw,
      settings,
    };
    saveProject(p);
    setProjects(listProjects());
    setSaved(true);
  };

  const open = (p: Project) => {
    setRaw(p.raw);
    setSettings({ ...DEFAULT_SETTINGS, ...p.settings });
    setProjectId(p.id);
    setAudioUrl(null);
    setSaved(true);
    setMuted([]);
    setTimeout(() => document.getElementById('partition')?.scrollIntoView({ behavior: 'smooth' }), 100);
  };

  const download = (blob: Blob, name: string) => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = name;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  };

  const fileBase = (settings.title || 'partition').replace(/[^\p{L}\p{N} _-]/gu, '').trim() || 'partition';

  const exportMidi = () => {
    const midi = abcjs.synth.getMidiFile(abc, { midiOutputType: 'binary', chordsOff: true, program: instrument }) as unknown as Uint8Array[];
    if (midi[0]) download(new Blob([midi[0] as BlobPart], { type: 'audio/midi' }), fileBase + '.mid');
  };

  const toggleMute = (v: VoiceId) => setMuted((m) => (m.includes(v) ? m.filter((x) => x !== v) : [...m, v]));
  const solo = (v: VoiceId) => setMuted(voices.filter((x) => x !== v));

  const mi = meterInfo(settings.meter);
  const keyValue = (k: Key) => `${k.tonic}-${k.mode}`;
  const currentKeyValue = settings.keyOverride ? keyValue(settings.keyOverride) : 'auto';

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
        {/* 1. Chanter */}
        <section className="card" aria-labelledby="t-chanter">
          <h2 id="t-chanter">
            <span className="step">1</span> Chanter
          </h2>

          <div className="row">
            <label className="field">
              <span>Tempo (temps par minute)</span>
              <div className="tempo">
                <input
                  type="range"
                  min={40}
                  max={200}
                  value={tempo}
                  onChange={(e) => setTempo(+e.target.value)}
                  disabled={phase !== 'idle'}
                  aria-label="Tempo"
                />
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
                  <button
                    key={m}
                    type="button"
                    role="radio"
                    aria-checked={meter === m}
                    className={meter === m ? 'on' : ''}
                    onClick={() => setMeter(m)}
                    disabled={phase !== 'idle'}
                  >
                    {m}
                  </button>
                ))}
              </div>
            </div>
            <div className="field">
              <span>Métronome</span>
              <div className="seg" role="radiogroup" aria-label="Métronome">
                <button
                  type="button"
                  role="radio"
                  aria-checked={metronome}
                  className={metronome ? 'on' : ''}
                  onClick={() => setMetronome(true)}
                  disabled={phase !== 'idle'}
                >
                  Avec (conseillé)
                </button>
                <button
                  type="button"
                  role="radio"
                  aria-checked={!metronome}
                  className={!metronome ? 'on' : ''}
                  onClick={() => setMetronome(false)}
                  disabled={phase !== 'idle'}
                >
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
                  <span className="sq" aria-hidden /> Arrêter · {Math.floor(elapsed / 60)}:
                  {String(Math.floor(elapsed % 60)).padStart(2, '0')}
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
            <label className="ghost file">
              Importer un fichier audio
              <input
                type="file"
                accept="audio/*"
                disabled={phase !== 'idle'}
                onChange={(e) => e.target.files?.[0] && importFile(e.target.files[0])}
              />
            </label>
            <button type="button" className="ghost" onClick={loadDemo} disabled={phase !== 'idle'}>
              Essayer avec un exemple
            </button>
          </div>

          <p className="hint">
            {metronome
              ? 'Une mesure de décompte, puis chantez sur les clics. Une seule voix à la fois, dans un endroit calme.'
              : 'Chantez librement : le tempo sera estimé, vous pourrez le corriger ensuite.'}
          </p>
          {error && (
            <p className="error" role="alert">
              {error}
            </p>
          )}
        </section>

        {/* 2. Partition */}
        {score && result && (
          <>
            <section className="card" id="partition" aria-labelledby="t-partition">
              <h2 id="t-partition">
                <span className="step">2</span> Partition
              </h2>

              <label className="field">
                <span>Titre</span>
                <input
                  type="text"
                  value={settings.title}
                  placeholder="Titre du chant"
                  onChange={(e) => update({ title: e.target.value })}
                />
              </label>

              <div className="chips">
                <span className="chip">
                  Tonalité : <b>{keyNameFr(score.key)}</b>
                </span>
                <span className="chip">
                  Tempo : <b>{settings.tempo} / min</b>
                </span>
                <span className="chip">
                  Mesure : <b>{settings.meter}</b>
                </span>
                <span className="chip">
                  Notes : <b>{score.voices.S.filter((n) => n.pitch != null && !n.tieNext).length}</b>
                </span>
              </div>

              <div className="print-area">
                <ScoreView abc={abc} onRendered={setTune} />
                {showSolfaTable && (
                  <div className="solfa-wrap">
                    <h3>Tonic sol-fa</h3>
                    <p className="solfa-head">
                      Doh = {keyNameFr({ tonic: score.key.mode === 'major' ? score.key.tonic : (score.key.tonic + 3) % 12, mode: 'major' }).replace(' majeur', '')}
                      {' · '}
                      {settings.meter} · {settings.tempo} temps / min
                    </p>
                    <SolfaTable score={score} />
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
                <summary>Corriger la transcription</summary>
                <div className="grid">
                  <label className="field">
                    <span>Tonalité</span>
                    <select
                      value={currentKeyValue}
                      onChange={(e) => {
                        const v = e.target.value;
                        if (v === 'auto') update({ keyOverride: null });
                        else {
                          const [t, m] = v.split('-');
                          update({ keyOverride: { tonic: +t, mode: m as Key['mode'] } });
                        }
                      }}
                    >
                      <option value="auto">Détectée : {keyNameFr(result.detectedKey)}</option>
                      {KEY_OPTIONS.map((k) => (
                        <option key={keyValue(k)} value={keyValue(k)}>
                          {keyNameFr(k)}
                        </option>
                      ))}
                    </select>
                  </label>
                  <div className="field">
                    <span>Transposer</span>
                    <div className="stepper">
                      <button type="button" onClick={() => update({ transpose: settings.transpose - 1 })} aria-label="Un demi-ton plus bas">
                        −
                      </button>
                      <b>
                        {settings.transpose > 0 ? '+' : ''}
                        {settings.transpose} demi-ton{Math.abs(settings.transpose) > 1 ? 's' : ''}
                      </b>
                      <button type="button" onClick={() => update({ transpose: settings.transpose + 1 })} aria-label="Un demi-ton plus haut">
                        +
                      </button>
                    </div>
                  </div>
                  <label className="field">
                    <span>Tempo (temps par minute)</span>
                    <input
                      type="number"
                      min={40}
                      max={200}
                      value={settings.tempo}
                      onChange={(e) => update({ tempo: Math.min(200, Math.max(40, +e.target.value || 80)) })}
                    />
                  </label>
                  <label className="field">
                    <span>Mesure</span>
                    <select value={settings.meter} onChange={(e) => update({ meter: e.target.value as MeterId })}>
                      {METER_IDS.map((m) => (
                        <option key={m}>{m}</option>
                      ))}
                    </select>
                  </label>
                  <div className="field">
                    <span>Décaler le départ</span>
                    <div className="stepper">
                      <button
                        type="button"
                        onClick={() => update({ offset: settings.offset - 30 / settings.tempo / (mi.beatTicks === 6 ? 1.5 : 1) })}
                        aria-label="Plus tôt d'une croche"
                      >
                        ◀
                      </button>
                      <b>une croche</b>
                      <button
                        type="button"
                        onClick={() => update({ offset: settings.offset + 30 / settings.tempo / (mi.beatTicks === 6 ? 1.5 : 1) })}
                        aria-label="Plus tard d'une croche"
                      >
                        ▶
                      </button>
                    </div>
                  </div>
                  <label className="field">
                    <span>Précision du rythme</span>
                    <select value={settings.precision} onChange={(e) => update({ precision: e.target.value as Settings['precision'] })}>
                      <option value="croche">Croches (plus lisible)</option>
                      <option value="double">Doubles croches (plus précis)</option>
                    </select>
                  </label>
                </div>
                <Toggle
                  label="Ramener les notes douteuses dans la gamme"
                  on={settings.snapToScale}
                  set={(v) => update({ snapToScale: v })}
                />
              </details>

              <label className="field">
                <span>Paroles</span>
                <textarea
                  rows={3}
                  value={settings.lyrics}
                  placeholder="Tapez les paroles : elles se placent sous les notes. Ex. : Gloi-re à Dieu au plus haut des cieux"
                  onChange={(e) => update({ lyrics: e.target.value })}
                />
              </label>
              <p className="hint">
                Les syllabes sont coupées automatiquement. Pour choisir vous-même, mettez des tirets (« A-lle-lu-ia »). Un « _ »
                tient la syllabe sur la note suivante.
              </p>

              <div className="harmo">
                <button
                  type="button"
                  className={'big' + (settings.harmonize ? ' on' : '')}
                  onClick={() => update({ harmonize: !settings.harmonize })}
                  aria-pressed={settings.harmonize}
                >
                  {settings.harmonize ? '✓ Harmonisé à 4 voix (SATB)' : 'Harmoniser à 4 voix (SATB)'}
                </button>
                {settings.harmonize && (
                  <label className="field inline">
                    <span>Changement d'accord</span>
                    <select value={settings.rhythm} onChange={(e) => update({ rhythm: e.target.value as HarmonicRhythm })}>
                      <option value="temps">À chaque temps</option>
                      <option value="demi">Toutes les demi-mesures</option>
                      <option value="mesure">À chaque mesure</option>
                    </select>
                  </label>
                )}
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
              <Player
                tune={tune}
                voicesOff={voicesOff}
                program={instrument}
                qpm={settings.meter === '6/8' ? settings.tempo * 1.5 : settings.tempo}
              />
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
                <button type="button" className="ghost" onClick={() => window.print()}>
                  PDF / Imprimer
                </button>
                <button type="button" className="ghost" onClick={exportMidi}>
                  Fichier MIDI
                </button>
                <button
                  type="button"
                  className="ghost"
                  onClick={() => download(new Blob([abc], { type: 'text/plain' }), fileBase + '.abc')}
                >
                  Fichier ABC
                </button>
              </div>
              <p className="hint">Le fichier MIDI s'ouvre dans MuseScore et dans la plupart des logiciels de musique.</p>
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

      <footer className="foot">
        Tout se passe sur votre appareil : rien n'est envoyé sur internet, sauf les sons d'instruments téléchargés pour la lecture.
      </footer>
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
