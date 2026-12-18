import abcjs from 'abcjs';
import { useCallback, useEffect, useRef, useState } from 'react';
import type { Groove } from '../music/arrange';
import { audioForPlayback } from '../audio/session';

interface Props {
  tune: abcjs.TuneObject | null;
  /** Indices des voix à couper (0 = soprano, 1 = alto…). */
  voicesOff: number[];
  /** Instrument General MIDI (52 = chœur « Aah »). */
  program: number;
  /** Noires par minute de la partition (pour le curseur). */
  qpm: number;
  /** Accompagnement (accords et basse) ; la percussion est dans la partition. */
  groove?: Groove;
}

type Status = 'idle' | 'loading' | 'playing';

const SPEEDS = [0.5, 0.75, 1, 1.25];

/**
 * Lecteur : à chaque lecture, il prend la partition affichée à cet instant,
 * charge tous les sons nécessaires PUIS démarre toutes les voix ensemble.
 */
export function Player({ tune, voicesOff, program, qpm, groove }: Props) {
  const [status, setStatus] = useState<Status>('idle');
  const [progress, setProgress] = useState(0);
  const [speed, setSpeed] = useState(1);
  const [error, setError] = useState<string | null>(null);
  const synth = useRef<abcjs.MidiBuffer | null>(null);
  const timing = useRef<abcjs.TimingCallbacks | null>(null);
  const audioCtx = useRef<AudioContext | null>(null);
  const run = useRef(0); // invalide une lecture en cours de chargement
  const lit = useRef<Element[]>([]);

  const clearHighlight = () => {
    lit.current.forEach((el) => el.classList.remove('playing'));
    lit.current = [];
  };

  const stop = useCallback(() => {
    run.current++;
    synth.current?.stop();
    timing.current?.stop();
    synth.current = null;
    timing.current = null;
    clearHighlight();
    setProgress(0);
    setStatus('idle');
  }, []);

  // Toute modification (partition, voix, instrument, vitesse) arrête la lecture en cours.
  useEffect(() => stop, [tune, voicesOff, program, speed, groove, stop]);

  const play = async () => {
    if (!tune) return;
    if (status !== 'idle') {
      stop();
      return;
    }
    const id = ++run.current;
    setError(null);
    setStatus('loading');
    try {
      // Grand haut-parleur, puis un contexte audio neuf à chaque écoute : un contexte créé
      // pendant que le micro était ouvert resterait sur le haut-parleur d'appel.
      audioForPlayback();
      const old = audioCtx.current;
      audioCtx.current = new AudioContext({ latencyHint: 'playback' });
      abcjs.synth.registerAudioContext(audioCtx.current);
      if (old && old.state !== 'closed') old.close().catch(() => {});
      await audioCtx.current.resume();

      const s = new abcjs.synth.CreateSynth();
      await s.init({
        visualObj: tune,
        audioContext: audioCtx.current,
        millisecondsPerMeasure: tune.millisecondsPerMeasure() / speed,
        options: {
          program,
          chordsOff: !groove?.gchord,
          gchord: groove?.gchord,
          chordprog: groove?.chordProgram,
          bassprog: groove?.bassProgram,
          chordvol: 50,
          bassvol: 70,
          voicesOff: voicesOff.length ? voicesOff : undefined,
          onEnded: () => {
            if (run.current === id) stop();
          },
        },
      });
      await s.prime(); // tous les sons sont prêts avant de démarrer
      if (run.current !== id) return;

      const t = new abcjs.TimingCallbacks(tune, {
        qpm: qpm * speed,
        beatCallback: (beat, total) => setProgress(total ? beat / total : 0),
        eventCallback: (ev) => {
          clearHighlight();
          if (!ev) return undefined;
          ev.elements?.forEach((set) =>
            set.forEach((el) => {
              el.classList.add('playing');
              lit.current.push(el);
            }),
          );
          return undefined;
        },
      });
      synth.current = s;
      (window as unknown as { __kantoLastSynth: unknown }).__kantoLastSynth = s; // pour les tests
      timing.current = t;
      s.start();
      t.start();
      setStatus('playing');
    } catch (e) {
      if (run.current === id) {
        setStatus('idle');
        setError(
          'Impossible de charger les sons. Vérifiez votre connexion internet puis réessayez. (' +
            String((e as Error)?.message ?? e) +
            ')',
        );
      }
    }
  };

  if (!abcjs.synth.supportsAudio()) return <p className="hint">Votre navigateur ne permet pas la lecture audio.</p>;

  return (
    <div className="player">
      <div className="player-row">
        <button
          type="button"
          className={'play ' + status}
          onClick={play}
          disabled={!tune}
          aria-label={status === 'idle' ? 'Lire' : 'Arrêter'}
        >
          {status === 'loading' ? (
            <>
              <span className="spinner" aria-hidden /> Chargement des sons…
            </>
          ) : status === 'playing' ? (
            <>
              <span className="sq" aria-hidden /> Arrêter
            </>
          ) : (
            <>
              <span className="tri" aria-hidden /> Écouter
            </>
          )}
        </button>
        <label className="speed">
          Vitesse
          <select value={speed} onChange={(e) => setSpeed(+e.target.value)}>
            {SPEEDS.map((s) => (
              <option key={s} value={s}>
                {Math.round(s * 100)} %
              </option>
            ))}
          </select>
        </label>
      </div>
      <div className="progress" aria-hidden>
        <div style={{ width: `${Math.round(progress * 100)}%` }} />
      </div>
      {error && <p className="error">{error}</p>}
    </div>
  );
}
