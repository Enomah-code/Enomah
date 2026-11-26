import abcjs from 'abcjs';
import 'abcjs/abcjs-audio.css';
import { useEffect, useRef, useState } from 'react';

interface Props {
  tune: abcjs.TuneObject | null;
  /** Indices des voix à couper (0 = soprano, 1 = alto…). */
  voicesOff: number[];
}

/** Lecteur : joue la partition avec les sons d'instruments et surligne les notes jouées. */
export function Player({ tune, voicesOff }: Props) {
  const ctrl = useRef<abcjs.SynthObjectController | null>(null);
  const [error, setError] = useState<string | null>(null);
  const supported = abcjs.synth.supportsAudio();

  useEffect(() => {
    if (!supported) return;
    const c = new abcjs.synth.SynthController();
    let last: Element[] = [];
    const cursor: abcjs.CursorControl = {
      onEvent(ev) {
        last.forEach((el) => el.classList.remove('playing'));
        last = [];
        ev.elements?.forEach((set) =>
          set.forEach((el) => {
            el.classList.add('playing');
            last.push(el);
          }),
        );
      },
      onFinished() {
        last.forEach((el) => el.classList.remove('playing'));
        last = [];
      },
    };
    c.load('#kanto-player', cursor, {
      displayLoop: true,
      displayRestart: true,
      displayPlay: true,
      displayProgress: true,
      displayWarp: true,
    });
    ctrl.current = c;
    return () => {
      c.pause();
      ctrl.current = null;
    };
  }, [supported]);

  useEffect(() => {
    if (!tune || !ctrl.current) return;
    setError(null);
    ctrl.current
      .setTune(tune, false, { chordsOff: true, voicesOff: voicesOff.length ? voicesOff : undefined })
      .catch((e: unknown) => setError(String((e as Error)?.message ?? e)));
  }, [tune, voicesOff]);

  if (!supported) return <p className="hint">Votre navigateur ne permet pas la lecture audio.</p>;
  return (
    <div>
      <div id="kanto-player" className="player" />
      {error && <p className="error">Lecture impossible : {error}</p>}
    </div>
  );
}
