// Fonction serveur (Vercel) : demande à une IA gratuite (Google Gemini) une grille d'accords
// pour une mélodie, dans un style donné. La clé reste sur le serveur (variable GEMINI_API_KEY).
// L'application vérifie ensuite chaque accord et écrit elle-même les 4 voix.

// Le modèle « Pro » (plus puissant, quota gratuit réduit) d'abord, puis les modèles rapides.
const PREFERRED = [process.env.GEMINI_MODEL, 'gemini-pro-latest', 'gemini-flash-latest', 'gemini-3.8-flash', 'gemini-2.5-flash'].filter(Boolean);
const API = 'https://generativelanguage.googleapis.com/v1beta';

/** Demande à Google la liste des modèles « flash » disponibles pour cette clé (du plus récent au plus ancien). */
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
const ALLOWED_ORIGINS = [/^https:\/\/kanto[-a-z0-9]*\.vercel\.app$/, /^http:\/\/localhost(:\d+)?$/];

const clean = (v, max) => String(v ?? '').replace(/[\u0000-\u001f]/g, ' ').slice(0, max);

export function buildPrompt(b) {
  const lines = b.slots.map((s, i) => `${i + 1}. mélodie : ${s.notes.join(' ') || '(silence)'}${s.main ? ` — note principale ${s.main}` : ''}${s.lyric ? ` — « ${s.lyric} »` : ''}`);
  return `Tu es un arrangeur de chorale liturgique au Bénin, créatif, qui connaît aussi bien la musique africaine (agbadja, highlife, hanyé) que le gospel, le zouk, le jazz, la bossa, le reggae, la salsa et le slow.
Propose une grille d'accords pour harmoniser ce chant de messe à 4 voix.

Tonalité : ${b.key}. Mesure : ${b.meter}. Style voulu : ${b.style} (${b.styleDescription}).
Titre : ${b.title || 'sans titre'}. Paroles : ${b.lyrics || '(aucune)'}

Il y a ${b.slots.length} cases (une case = un accord). Pour chaque case, voici les notes de la mélodie :
${lines.join('\n')}

Règles :
- Exactement ${b.slots.length} accords, un par case, dans l'ordre.
- Chaque accord doit contenir la note principale de la case (sinon il sera rejeté).
- Utilise uniquement des noms de cette liste : ${b.vocabulary.join(', ')}. Mets null pour une case de silence.
- Sois musical et fidèle au style : couleurs propres au style, cadences qui respirent avec les phrases du texte, pas de suite d'accords plate.
- Termine sur l'accord de tonique.
Réponds en JSON : {"chords": [...], "explication": "2 phrases en français sur tes choix"}.`;
}

export function validate(body) {
  if (!body || typeof body !== 'object') throw new Error('requête vide');
  const slots = Array.isArray(body.slots) ? body.slots.slice(0, 256) : [];
  if (!slots.length) throw new Error('aucune case');
  const vocabulary = (Array.isArray(body.vocabulary) ? body.vocabulary : []).map((v) => clean(v, 12)).filter((v) => /^[A-G][#b]?(maj7|m7|m|dim|7)?$/.test(v)).slice(0, 120);
  if (!vocabulary.length) throw new Error('vocabulaire vide');
  return {
    key: clean(body.key, 30),
    meter: clean(body.meter, 6),
    style: clean(body.style, 60),
    styleDescription: clean(body.styleDescription, 200),
    title: clean(body.title, 120),
    lyrics: clean(body.lyrics, 1500),
    vocabulary,
    slots: slots.map((s) => ({
      notes: (Array.isArray(s.notes) ? s.notes : []).slice(0, 16).map((n) => clean(n, 4)),
      main: s.main ? clean(s.main, 4) : null,
      lyric: s.lyric ? clean(s.lyric, 40) : '',
    })),
  };
}

export function parseAnswer(text, b) {
  const json = JSON.parse(String(text).replace(/^```(json)?|```$/g, '').trim());
  const chords = (Array.isArray(json.chords) ? json.chords : []).slice(0, b.slots.length).map((c) => (typeof c === 'string' && b.vocabulary.includes(c) ? c : null));
  while (chords.length < b.slots.length) chords.push(null);
  return { chords, explication: clean(json.explication, 400) };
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

  let b;
  try {
    b = validate(typeof req.body === 'string' ? JSON.parse(req.body) : req.body);
  } catch (e) {
    return res.status(400).json({ error: 'Requête invalide : ' + e.message });
  }
  const prompt = buildPrompt(b);
  // Connexion maintenue pendant que l'IA réfléchit (évite « Load failed » sur iPhone).
  res.statusCode = 200;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'no-store');
  res.write(' ');
  const keepAlive = setInterval(() => res.write(' '), 5_000);
  const finish = (code, payload) => {
    clearInterval(keepAlive);
    res.end(JSON.stringify({ ...payload, status: code }));
    return res;
  };
  const errors = [];
  const tried = new Set();
  const call = (model, fast) =>
    fetch(`${API}/models/${model}:generateContent`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'x-goog-api-key': key },
      body: JSON.stringify({
        contents: [{ role: 'user', parts: [{ text: prompt }] }],
        // Réponse rapide : on limite la « réflexion » du modèle (ignoré si non pris en charge).
        generationConfig: { responseMimeType: 'application/json', temperature: 0.9, ...(fast ? { thinkingConfig: { thinkingBudget: 0 } } : {}) },
      }),
    });
  const tryModel = async (model) => {
    tried.add(model);
    let r = await call(model, true);
    if (r.status === 400) r = await call(model, false);
    if (r.status === 429) return { quota: true };
    if (!r.ok) {
      const detail = await r.json().catch(() => ({}));
      errors.push(`${model} : ${r.status}${detail?.error?.message ? ' ' + String(detail.error.message).slice(0, 120) : ''}`);
      return null;
    }
    const data = await r.json();
    const text = data?.candidates?.[0]?.content?.parts?.map((p) => p.text).join('') ?? '';
    return { ...parseAnswer(text, b), model };
  };
  try {
    let quota = false;
    for (const model of PREFERRED) {
      const out = await tryModel(model);
      if (out?.quota) { quota = true; continue; }
      if (out) return finish(200, out);
    }
    // Aucun nom connu ne marche : on demande à Google les modèles disponibles.
    for (const model of (await discoverModels(key)).filter((m) => !tried.has(m)).slice(0, 4)) {
      const out = await tryModel(model);
      if (out?.quota) { quota = true; continue; }
      if (out) return finish(200, out);
    }
    if (quota) return finish(429, { error: 'Quota gratuit de l’IA atteint pour le moment. Réessayez plus tard.' });
  } catch (e) {
    errors.push(e.message);
  }
  return finish(502, { error: 'L’IA n’a pas répondu (' + errors.slice(-3).join(' ; ') + ').' });
}
