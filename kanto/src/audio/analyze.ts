import type { RawNote } from '../music/types';
import workerUrl from './analyze.worker.ts?worker&url';

/** Crée le fil d'analyse, même quand le code est servi depuis un autre domaine (CDN). */
function createWorker(): Worker {
  const url = new URL(workerUrl, import.meta.url);
  if (url.origin === location.origin) return new Worker(url);
  // Un navigateur refuse un fil venant d'un autre domaine : on passe par un petit relais local.
  const relay = new Blob([`importScripts(${JSON.stringify(url.href)});`], { type: 'text/javascript' });
  return new Worker(URL.createObjectURL(relay));
}

export function analyzeInWorker(samples: Float32Array, sampleRate: number): Promise<RawNote[]> {
  return new Promise((resolve, reject) => {
    const worker = createWorker();
    worker.onmessage = (e: MessageEvent<{ notes: RawNote[] }>) => {
      resolve(e.data.notes);
      worker.terminate();
    };
    worker.onerror = (err) => {
      reject(err);
      worker.terminate();
    };
    worker.postMessage({ samples, sampleRate });
  });
}
