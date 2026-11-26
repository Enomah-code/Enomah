// Fabrique une « voix » artificielle : harmoniques, vibrato, léger faux, attaques.
export interface SungNote { midi: number; beats: number }

export function synthVoice(
  notes: SungNote[],
  opts: { tempo: number; sampleRate?: number; detune?: number; vibrato?: number; lead?: number; noise?: number; gapRatio?: number },
): { samples: Float32Array; sampleRate: number } {
  const sr = opts.sampleRate ?? 16000;
  const beat = 60 / opts.tempo;
  const lead = opts.lead ?? 0.5;
  const total = lead + notes.reduce((s, n) => s + n.beats * beat, 0) + 0.5;
  const out = new Float32Array(Math.ceil(total * sr));
  let t0 = lead;
  let phase = 0;
  let seed = 1;
  const rand = () => ((seed = (seed * 16807) % 2147483647) / 2147483647) * 2 - 1;
  for (const n of notes) {
    const dur = n.beats * beat * (1 - (opts.gapRatio ?? 0.08));
    const start = Math.floor(t0 * sr);
    const len = Math.floor(dur * sr);
    for (let i = 0; i < len; i++) {
      const t = i / sr;
      const vib = (opts.vibrato ?? 0.3) * Math.sin(2 * Math.PI * 5.5 * t) * Math.min(1, t / 0.3);
      // Attaque légèrement par en dessous (« scoop »).
      const scoop = -0.6 * Math.exp(-t / 0.04);
      const f = 440 * Math.pow(2, (n.midi + (opts.detune ?? 0) + vib + scoop - 69) / 12);
      phase += (2 * Math.PI * f) / sr;
      const env = Math.min(1, t / 0.03) * Math.min(1, (dur - t) / 0.04);
      const v = Math.sin(phase) + 0.5 * Math.sin(2 * phase) + 0.25 * Math.sin(3 * phase) + 0.12 * Math.sin(4 * phase);
      out[start + i] += 0.3 * env * v + (opts.noise ?? 0.003) * rand();
    }
    t0 += n.beats * beat;
  }
  for (let i = 0; i < out.length; i++) if (out[i] === 0) out[i] = (opts.noise ?? 0.003) * rand();
  return { samples: out, sampleRate: sr };
}
