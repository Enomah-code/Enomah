import { describe, expect, it, vi } from 'vitest';
// @ts-expect-error fonction serveur en JavaScript
import handler, { buildPrompt, parseAnswer, validate } from '../api/harmonie.js';
import { vocabulary } from '../src/ai';

const body = { key: 'Sol majeur', meter: '4/4', style: 'Zouk', styleDescription: 'kadans', title: 'Test', lyrics: 'Gloi-re', vocabulary: vocabulary({ tonic: 7, mode: 'major' }), slots: [{ notes: ['G4'], main: 'G4', lyric: 'Gloi' }, { notes: ['A4', 'B4'], main: 'A4' }] };

function mockRes() {
  const r: any = { headers: {} as Record<string, string>, code: 0, payload: null };
  r.setHeader = (k: string, v: string) => (r.headers[k] = v);
  r.status = (c: number) => ((r.code = c), r);
  r.json = (p: unknown) => ((r.payload = p), r);
  r.body = '';
  r.write = (x: string) => ((r.body += x), true);
  r.end = (x?: string) => {
    if (x) r.body += x;
    if (r.body.trim()) r.payload = JSON.parse(r.body.trim());
    return r;
  };
  return r;
}

describe('fonction IA', () => {
  it('vocabulaire en sol majeur', () => {
    const v = vocabulary({ tonic: 7, mode: 'major' });
    expect(v).toEqual(expect.arrayContaining(['G', 'Gmaj7', 'Am7', 'D7', 'Em', 'F', 'A7', 'Cm']));
  });
  it('valide et construit le message', () => {
    const b = validate(body);
    const p = buildPrompt(b);
    expect(p).toContain('Exactement 2 accords');
    expect(p).toContain('« Gloi »');
  });
  it('rejette les accords hors liste', () => {
    const b = validate(body);
    expect(parseAnswer('{"chords":["Gmaj7","X9"],"explication":"ok"}', b).chords).toEqual(['Gmaj7', null]);
  });
  it('sans clé : message clair', async () => {
    delete process.env.GEMINI_API_KEY;
    const res = mockRes();
    await handler({ method: 'POST', headers: {}, body }, res);
    expect(res.code).toBe(503);
  });
  it('avec clé : appelle Gemini et renvoie les accords', async () => {
    process.env.GEMINI_API_KEY = 'test';
    const fetchMock = vi.fn(async () => ({ ok: true, status: 200, json: async () => ({ candidates: [{ content: { parts: [{ text: '{"chords":["G","D7"],"explication":"Simple."}' }] } }] }) }));
    vi.stubGlobal('fetch', fetchMock);
    const res = mockRes();
    await handler({ method: 'POST', headers: { origin: 'https://kanto-partition.vercel.app' }, body }, res);
    expect(res.payload.status).toBe(200);
    expect(res.payload.chords).toEqual(['G', 'D7']);
    expect(res.headers['Access-Control-Allow-Origin']).toBe('https://kanto-partition.vercel.app');
    vi.unstubAllGlobals();
  });
  it('si les modèles connus n’existent plus, découvre ceux disponibles', async () => {
    process.env.GEMINI_API_KEY = 'test';
    const calls: string[] = [];
    vi.stubGlobal('fetch', vi.fn(async (url: string) => {
      calls.push(url);
      if (url.includes('/models?')) return { ok: true, status: 200, json: async () => ({ models: [
        { name: 'models/gemini-9.1-flash-lite', supportedGenerationMethods: ['generateContent'] },
        { name: 'models/gemini-9.1-flash', supportedGenerationMethods: ['generateContent'] },
        { name: 'models/gemini-9.1-flash-image', supportedGenerationMethods: ['generateContent'] },
      ] }) };
      if (url.includes('gemini-9.1-flash:')) return { ok: true, status: 200, json: async () => ({ candidates: [{ content: { parts: [{ text: '{"chords":["G","D7"],"explication":"ok"}' }] } }] }) };
      return { ok: false, status: 404, json: async () => ({ error: { message: 'not found' } }) };
    }));
    const res = mockRes();
    await handler({ method: 'POST', headers: {}, body }, res);
    expect(res.payload.status).toBe(200);
    expect(res.payload.model).toBe('gemini-9.1-flash');
    vi.unstubAllGlobals();
  });
});
