// Fonction serveur (Vercel) : lit une photo ou un PDF de partition avec l'IA gratuite (Google Gemini)
// et renvoie les notes de chaque voix dans un format simple que Kanto convertit en partition.

const API = 'https://generativelanguage.googleapis.com/v1beta';
// Le modèle « Pro » (plus puissant, quota gratuit réduit) d'abord, puis les modèles rapides.
const PREFERRED = [process.env.GEMINI_OMR_MODEL, 'gemini-pro-latest', 'gemini-flash-latest', 'gemini-3.8-flash', 'gemini-2.5-flash'].filter(Boolean);
const ALLOWED_ORIGINS = [/^https:\/\/kanto[-a-z0-9]*\.vercel\.app$/, /^http:\/\/localhost(:\d+)?$/];
const MIME = ['image/jpeg', 'image/png', 'image/webp', 'application/pdf'];
const MAX_BYTES = 3_200_000;

export const PROMPT = `You are an expert music engraver. Read this sheet music (photo or PDF, possibly several pages) and transcribe it EXACTLY, note by note, for a choir (soprano, alto, tenor, bass).

Return ONLY JSON with this shape:
{"title": string, "key": {"fifths": number (-7..7, sharps positive, flats negative), "mode": "major"|"minor"},
 "time": {"beats": number, "beatType": number}, "tempo": number (quarter notes per minute, as printed),
 "voices": {"S": [measures], "A": [measures], "T": [measures], "B": [measures]},
 "lyrics": [one syllable per sung soprano note, in order]}

Each voice is a list of MEASURES, in order; each measure is a list of tokens. All four voices must have the same number of measures.
If the piece starts with an anacrusis (pickup), the first measure contains only the pickup notes.
Tokens: "<pitch>:<duration>" with duration in sixteenth notes (1=16th, 2=8th, 3=dotted 8th, 4=quarter, 6=dotted quarter, 8=half, 12=dotted half, 16=whole).
Pitch = letter A-G, accidental "#" or "b" when the SOUNDING note is altered (apply the key signature and accidentals: in G major every F is F#), then octave (C4 = middle C). Rest: "r:<duration>". Add "~" at the end of a note tied to the next one.
- Two voices on one staff (stems up = upper voice, stems down = lower voice): split them. Treble staff: S and A. Bass staff: T and B. If a note is shared by both voices, write it in both.
- Tenor: write the real sounding pitch (one octave below what a treble clef with an 8 shows).
- A voice that only rests in a passage gets rests of the right length, so that all voices stay aligned measure by measure.
- Repeats and D.S./D.C.: write the music once, as printed (do not unfold repeats).
- If there are several verses, use only verse 1 for lyrics. A syllable followed by a hyphen keeps a final "-" (e.g. "Sei-"). Use null for a note that continues the previous syllable (melisma).
- Only one melody line (no choir parts)? Put it in "S" and leave the others empty.
- Read the printed tempo mark (e.g. a quarter note = 60 means 60). Use 80 only if there is none.
- Be precise: in every full measure, the durations of each voice must add up exactly to the time signature (6/8 = 12 sixteenths, 4/4 = 16, 3/4 = 12, 2/4 = 8). Check every measure before answering.`;

export async function discoverModels(key) {
  const r = await fetch(`${API}/models?pageSize=200`, { headers: { 'x-goog-api-key': key } });
  if (!r.ok) return [];
  const data = await r.json();
  const version = (n) => parseFloat((/gemini-(\d+(?:\.\d+)?)/.exec(n) || [])[1] || '0');
  return (data.models || [])
    .filter((m) => (m.supportedGenerationMethods || []).includes('generateContent'))
    .map((m) => String(m.name || '').replace(/^models\//, ''))
    .filter((n) => /(pro|flash)/.test(n) && !/(image|tts|audio|live|embed|exp|preview|vision)/.test(n))
    .sort((a, b) => (/pro/.test(b) ? 1 : 0) - (/pro/.test(a) ? 1 : 0) || (/lite/.test(a) ? 1 : 0) - (/lite/.test(b) ? 1 : 0) || version(b) - version(a));
}

export function validate(body) {
  if (!body || typeof body !== 'object') throw new Error('requête vide');
  const mime = String(body.mime || '');
  if (!MIME.includes(mime)) throw new Error('format non pris en charge (photo JPEG/PNG/WebP ou PDF)');
  const data = String(body.data || '').replace(/^data:[^,]*,/, '');
  if (!/^[A-Za-z0-9+/=\s]+$/.test(data)) throw new Error('fichier illisible');
  const bytes = Math.floor((data.replace(/\s/g, '').length * 3) / 4);
  if (bytes > MAX_BYTES) throw new Error('fichier trop lourd (3 Mo au plus)');
  return { mime, data: data.replace(/\s/g, '') };
}

export function parseAnswer(text) {
  const json = JSON.parse(String(text).replace(/^```(json)?|```$/g, '').trim());
  if (!json || typeof json !== 'object' || !json.voices) throw new Error('réponse sans notes');
  return json;
}

export default async function handler(req, res) {
  const origin = req.headers.origin || '';
  if (ALLOWED_ORIGINS.some((r) => r.test(origin))) {
    res.setHeader('Access-Control-Allow-Origin', origin);
    res.setHeader('Vary', 'Origin');
  }
  if (req.method === 'OPTIONS') {
    res.setHeader('Access-Control-Allow-Methods', 'POST');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
    return res.status(204).end();
  }
  if (req.method !== 'POST') return res.status(405).json({ error: 'Méthode non permise' });
  const key = process.env.GEMINI_API_KEY;
  if (!key) return res.status(503).json({ error: 'IA non configurée : la clé GEMINI_API_KEY manque dans les réglages Vercel du projet.' });
  let file;
  try {
    file = validate(typeof req.body === 'string' ? JSON.parse(req.body) : req.body);
  } catch (e) {
    return res.status(400).json({ error: 'Fichier refusé : ' + e.message });
  }

  // Connexion maintenue : on envoie un espace toutes les 5 s pendant que l'IA lit
  // (sinon certains téléphones coupent la connexion, « Load failed » sur iPhone).
  // La réponse finale est un JSON précédé d'espaces ; les erreurs sont dans le champ « error ».
  res.statusCode = 200;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Accel-Buffering', 'no');
  res.write(' ');
  const keepAlive = setInterval(() => res.write(' '), 5_000);
  const finish = (code, payload) => {
    clearInterval(keepAlive);
    res.end(JSON.stringify({ ...payload, status: code }));
    return res;
  };

  const errors = [];
  const tried = new Set();
  let quota = false;
  // Le serveur coupe à 300 s : on garde de la marge pour toujours répondre.
  const deadline = Date.now() + 270_000;
  const call = (model, thinking) => {
    const ctrl = new AbortController();
    // Le modèle Pro a 170 s au plus, pour laisser au modèle rapide le temps de prendre le relais.
    const limit = /pro/.test(model) ? Math.min(170_000, deadline - Date.now() - 60_000) : deadline - Date.now();
    const timer = setTimeout(() => ctrl.abort(), Math.max(5_000, limit));
    return fetch(`${API}/models/${model}:generateContent`, {
      method: 'POST',
      signal: ctrl.signal,
      headers: { 'Content-Type': 'application/json', 'x-goog-api-key': key },
      body: JSON.stringify({
        contents: [{ role: 'user', parts: [{ inline_data: { mime_type: file.mime, data: file.data } }, { text: PROMPT }] }],
        generationConfig: {
          responseMimeType: 'application/json',
          temperature: 0.1,
          // Réflexion limitée : assez pour bien lire, pas au point de dépasser le temps.
          ...(thinking ? { thinkingConfig: { thinkingBudget: 3000 } } : {}),
        },
      }),
    }).finally(() => clearTimeout(timer));
  };
  const tryModel = async (model) => {
    tried.add(model);
    if (Date.now() > deadline - 20_000) return null;
    let r;
    try {
      r = await call(model, true);
      if (r.status === 400) r = await call(model, false);
    } catch (e) {
      errors.push(`${model} : ${e.name === 'AbortError' ? 'trop long' : e.message}`);
      return null;
    }
    if (r.status === 429) {
      quota = true;
      return null;
    }
    if (!r.ok) {
      const detail = await r.json().catch(() => ({}));
      errors.push(`${model} : ${r.status}${detail?.error?.message ? ' ' + String(detail.error.message).slice(0, 120) : ''}`);
      return null;
    }
    const data = await r.json();
    const text = data?.candidates?.[0]?.content?.parts?.map((p) => p.text).join('') ?? '';
    try {
      return { score: parseAnswer(text), model };
    } catch (e) {
      errors.push(`${model} : ${e.message}`);
      return null;
    }
  };
  try {
    for (const model of PREFERRED) {
      if (Date.now() > deadline - 20_000) break;
      const out = await tryModel(model);
      if (out) return finish(200, out);
    }
    for (const model of (await discoverModels(key)).filter((m) => !tried.has(m)).slice(0, 3)) {
      const out = await tryModel(model);
      if (out) return finish(200, out);
    }
  } catch (e) {
    errors.push(e.message);
  }
  if (quota) return finish(429, { error: 'Quota gratuit de l’IA atteint pour le moment. Réessayez plus tard.' });
  if (Date.now() > deadline - 20_000) return finish(504, { error: 'La partition est trop longue à lire d’un coup. Essayez avec une photo d’une seule page, bien cadrée.' });
  return finish(502, { error: 'L’IA n’a pas pu lire la partition (' + errors.slice(-3).join(' ; ') + ').' });
}
