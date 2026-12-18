// Analyse dans un fil séparé : l'écran reste fluide pendant le calcul.
import { analyzePitch } from '../music/pitch';
import { segmentNotes } from '../music/segment';

self.onmessage = (e: MessageEvent<{ samples: Float32Array; sampleRate: number }>) => {
  const { samples, sampleRate } = e.data;
  const frames = analyzePitch(samples, sampleRate);
  const notes = segmentNotes(frames);
  (self as unknown as Worker).postMessage({ notes });
};
