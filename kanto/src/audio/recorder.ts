import { audioForPlayback, audioForRecording } from './session';
// Enregistrement du micro + métronome, entièrement dans le navigateur.

const WORKLET = `
class KantoRecorder extends AudioWorkletProcessor {
  constructor() { super(); this.buf = new Float32Array(2048); this.n = 0; this.t = 0; }
  process(inputs) {
    const ch = inputs[0] && inputs[0][0];
    if (ch) {
      if (this.n === 0) this.t = currentTime;
      this.buf.set(ch, this.n);
      this.n += ch.length;
      if (this.n >= this.buf.length) {
        this.port.postMessage({ t: this.t, d: this.buf.slice(0, this.n) });
        this.n = 0;
      }
    }
    return true;
  }
}
registerProcessor('kanto-recorder', KantoRecorder);
`;

export interface RecordingResult {
  samples: Float32Array;
  sampleRate: number;
  /** Instant (s, dans l'enregistrement) du premier temps de la mesure 1, si métronome. */
  downbeat: number | null;
  /** Enregistrement brut pour la réécoute. */
  wav: Blob;
}

export interface StartOptions {
  metronome: boolean;
  tempo: number;
  beatsPerMeasure: number;
  /** Mesures de décompte avant de chanter. */
  countIn: number;
  /** Appelé à chaque temps : n° du temps (0 = premier) et vrai pendant le décompte. */
  onBeat?: (beat: number, counting: boolean) => void;
  /** Niveau du micro (0-1), pour l'affichage. */
  onLevel?: (level: number) => void;
}

export class Recorder {
  private ctx: AudioContext | null = null;
  private stream: MediaStream | null = null;
  private node: AudioWorkletNode | null = null;
  private chunks: Float32Array[] = [];
  private firstTime: number | null = null;
  private downbeatCtx: number | null = null;
  private timer: number | null = null;
  private beatTimers: number[] = [];

  async start(o: StartOptions): Promise<void> {
    audioForRecording();
    this.stream = await navigator.mediaDevices.getUserMedia({
      audio: {
        // Ces traitements sont faits pour la parole : ils abîment une voix chantée.
        echoCancellation: false,
        noiseSuppression: false,
        autoGainControl: false,
        channelCount: 1,
      },
    });
    const ctx = new AudioContext();
    this.ctx = ctx;
    await ctx.resume();
    const url = URL.createObjectURL(new Blob([WORKLET], { type: 'application/javascript' }));
    await ctx.audioWorklet.addModule(url);
    URL.revokeObjectURL(url);

    const src = ctx.createMediaStreamSource(this.stream);
    const node = new AudioWorkletNode(ctx, 'kanto-recorder');
    this.node = node;
    this.chunks = [];
    this.firstTime = null;
    node.port.onmessage = (e: MessageEvent<{ t: number; d: Float32Array }>) => {
      if (this.firstTime === null) this.firstTime = e.data.t;
      this.chunks.push(e.data.d);
      if (o.onLevel) {
        let s = 0;
        for (const v of e.data.d) s += v * v;
        o.onLevel(Math.min(1, Math.sqrt(s / e.data.d.length) * 6));
      }
    };
    src.connect(node);
    // Le nœud doit être relié à la sortie pour fonctionner ; on coupe le son.
    const mute = ctx.createGain();
    mute.gain.value = 0;
    node.connect(mute).connect(ctx.destination);

    const beat = 60 / o.tempo;
    const start = ctx.currentTime + 0.25;
    this.downbeatCtx = o.metronome ? start + o.countIn * o.beatsPerMeasure * beat : null;
    if (o.metronome) this.runMetronome(start, beat, o);
  }

  private runMetronome(start: number, beat: number, o: StartOptions) {
    const ctx = this.ctx!;
    let next = start;
    let n = 0;
    const countBeats = o.countIn * o.beatsPerMeasure;
    const schedule = () => {
      while (next < ctx.currentTime + 0.15) {
        const accent = n % o.beatsPerMeasure === 0;
        this.click(next, accent, n < countBeats);
        const beatNo = n;
        const delay = Math.max(0, (next - ctx.currentTime) * 1000);
        this.beatTimers.push(window.setTimeout(() => o.onBeat?.(beatNo % o.beatsPerMeasure, beatNo < countBeats), delay));
        next += beat;
        n++;
      }
    };
    schedule();
    this.timer = window.setInterval(schedule, 40);
  }

  /** Clic de métronome : bruit filtré très court (pas de hauteur, donc pas confondu avec la voix). */
  private click(time: number, accent: boolean, counting: boolean) {
    const ctx = this.ctx!;
    const len = Math.floor(ctx.sampleRate * 0.02);
    const buf = ctx.createBuffer(1, len, ctx.sampleRate);
    const d = buf.getChannelData(0);
    for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.exp(-i / (len / 5));
    const src = ctx.createBufferSource();
    src.buffer = buf;
    const filter = ctx.createBiquadFilter();
    filter.type = 'bandpass';
    filter.frequency.value = accent ? 3200 : 2200;
    filter.Q.value = 1.2;
    const gain = ctx.createGain();
    gain.gain.value = (accent ? 1 : 0.6) * (counting ? 1 : 0.7);
    src.connect(filter).connect(gain).connect(ctx.destination);
    src.start(time);
  }

  async stop(): Promise<RecordingResult> {
    if (this.timer !== null) clearInterval(this.timer);
    this.beatTimers.forEach((t) => clearTimeout(t));
    this.beatTimers = [];
    this.stream?.getTracks().forEach((t) => t.stop());
    // Micro fermé : le son repasse sur le grand haut-parleur.
    audioForPlayback();
    this.node?.disconnect();
    const ctx = this.ctx!;
    const sampleRate = ctx.sampleRate;
    await ctx.close();
    const total = this.chunks.reduce((s, c) => s + c.length, 0);
    const samples = new Float32Array(total);
    let o = 0;
    for (const c of this.chunks) {
      samples.set(c, o);
      o += c.length;
    }
    const downbeat =
      this.downbeatCtx !== null && this.firstTime !== null ? this.downbeatCtx - this.firstTime : null;
    return { samples, sampleRate, downbeat, wav: encodeWav(samples, sampleRate) };
  }

  cancel() {
    if (this.timer !== null) clearInterval(this.timer);
    this.beatTimers.forEach((t) => clearTimeout(t));
    this.stream?.getTracks().forEach((t) => t.stop());
    // Micro fermé : le son repasse sur le grand haut-parleur.
    audioForPlayback();
    this.ctx?.close();
  }
}

/** Décode un fichier audio importé (mp3, wav, m4a…) en signal mono. */
export async function decodeAudioFile(file: Blob): Promise<{ samples: Float32Array; sampleRate: number }> {
  const ctx = new AudioContext();
  try {
    const buf = await ctx.decodeAudioData(await file.arrayBuffer());
    const n = buf.length;
    const out = new Float32Array(n);
    for (let c = 0; c < buf.numberOfChannels; c++) {
      const d = buf.getChannelData(c);
      for (let i = 0; i < n; i++) out[i] += d[i] / buf.numberOfChannels;
    }
    return { samples: out, sampleRate: buf.sampleRate };
  } finally {
    ctx.close();
  }
}

export function encodeWav(samples: Float32Array, sampleRate: number): Blob {
  const buffer = new ArrayBuffer(44 + samples.length * 2);
  const v = new DataView(buffer);
  const w = (o: number, s: string) => [...s].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0)));
  w(0, 'RIFF');
  v.setUint32(4, 36 + samples.length * 2, true);
  w(8, 'WAVE');
  w(12, 'fmt ');
  v.setUint32(16, 16, true);
  v.setUint16(20, 1, true);
  v.setUint16(22, 1, true);
  v.setUint32(24, sampleRate, true);
  v.setUint32(28, sampleRate * 2, true);
  v.setUint16(32, 2, true);
  v.setUint16(34, 16, true);
  w(36, 'data');
  v.setUint32(40, samples.length * 2, true);
  for (let i = 0; i < samples.length; i++) {
    const s = Math.max(-1, Math.min(1, samples[i]));
    v.setInt16(44 + i * 2, s < 0 ? s * 0x8000 : s * 0x7fff, true);
  }
  return new Blob([buffer], { type: 'audio/wav' });
}
