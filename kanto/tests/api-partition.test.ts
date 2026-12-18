import { describe, expect, it, vi } from 'vitest';
// @ts-expect-error fonction serveur en JavaScript
import handler, { validate, parseAnswer } from '../api/partition.js';

function mockRes() {
  const r: any = { headers: {}, code: 0, payload: null };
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

describe('fonction de lecture de partition', () => {
  it('refuse les formats et tailles non prévus', () => {
    expect(() => validate({ mime: 'text/html', data: 'AAAA' })).toThrow(/format/);
    expect(() => validate({ mime: 'image/jpeg', data: 'A'.repeat(5_000_000) })).toThrow(/lourd/);
    expect(validate({ mime: 'image/jpeg', data: 'data:image/jpeg;base64,QUJD' })).toEqual({ mime: 'image/jpeg', data: 'QUJD' });
  });
  it('exige des voix dans la réponse', () => {
    expect(() => parseAnswer('{"title":"x"}')).toThrow();
    expect(parseAnswer('```json\n{"voices":{"S":["G4:4"]}}\n```').voices.S).toEqual(['G4:4']);
  });
  it('envoie le fichier à Gemini et renvoie la partition', async () => {
    process.env.GEMINI_API_KEY = 'test';
    const fetchMock = vi.fn(async (_url: string, init: any) => {
      const body = JSON.parse(init.body);
      expect(body.contents[0].parts[0].inline_data.mime_type).toBe('application/pdf');
      return { ok: true, status: 200, json: async () => ({ candidates: [{ content: { parts: [{ text: '{"voices":{"S":["G4:4"]},"time":{"beats":4,"beatType":4}}' }] } }] }) };
    });
    vi.stubGlobal('fetch', fetchMock);
    const res = mockRes();
    await handler({ method: 'POST', headers: {}, body: { mime: 'application/pdf', data: 'QUJD' } }, res);
    expect(res.payload.status).toBe(200);
    expect(res.payload.score.voices.S).toEqual(['G4:4']);
    vi.unstubAllGlobals();
  });
});
