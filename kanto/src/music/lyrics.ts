// Découpage des paroles en syllabes (français par défaut).
// L'utilisateur peut forcer le découpage avec des tirets : « A-lle-lu-ia ».
// « _ » prolonge la syllabe précédente sur la note suivante (mélisme).

// Voyelles du français et des langues du Bénin (fon, yoruba, baatonu, goun…).
const VOWELS = 'aeiouyàâäéèêëîïôöùûüœæÿɛɔəɩʋáíóúǎěǐǒǔ';
// Les accents de ton (combinants) restent collés à leur voyelle.
const isVowel = (c: string) => VOWELS.includes(c.toLowerCase()) || /[\u0300-\u036f]/.test(c);

// Groupes de consonnes qui restent ensemble au début d'une syllabe.
const ONSETS = new Set([
  'bl', 'br', 'cl', 'cr', 'dr', 'fl', 'fr', 'gl', 'gr', 'pl', 'pr', 'tr', 'vr',
  'ch', 'ph', 'gn', 'th', 'qu', 'gu',
  // Consonnes doubles des langues du Bénin : gb, kp, xw, hw, ny.
  'gb', 'kp', 'xw', 'hw', 'ny',
]);

/** Découpe un mot en syllabes chantées (heuristique simple). */
export function syllabify(word: string): string[] {
  if (word.includes('-')) return word.split('-').filter(Boolean);
  const chars = [...word];
  // Repère les groupes de voyelles.
  const groups: [number, number][] = [];
  let i = 0;
  while (i < chars.length) {
    if (isVowel(chars[i])) {
      const s = i;
      while (i < chars.length && isVowel(chars[i])) i++;
      groups.push([s, i]);
    } else i++;
  }
  if (groups.length <= 1) return [word];
  const cuts: number[] = [];
  for (let g = 0; g < groups.length - 1; g++) {
    const consStart = groups[g][1];
    const consEnd = groups[g + 1][0];
    const cons = chars.slice(consStart, consEnd).join('').toLowerCase();
    let cut: number;
    if (cons.length === 0) cut = consStart; // hiatus : « po-ète »
    else if (cons.length === 1) cut = consStart;
    else if (ONSETS.has(cons.slice(-2))) cut = consEnd - 2;
    else cut = consEnd - 1;
    cuts.push(cut);
  }
  const out: string[] = [];
  let prev = 0;
  for (const c of cuts) {
    if (c > prev) out.push(chars.slice(prev, c).join(''));
    prev = Math.max(prev, c);
  }
  out.push(chars.slice(prev).join(''));
  return out.filter(Boolean);
}

export interface LyricToken {
  /** Texte de la syllabe, ou « _ » pour un mélisme. */
  text: string;
  /** Vrai si la syllabe est suivie d'une autre syllabe du même mot. */
  joinNext: boolean;
}

/** Transforme le texte en suite de syllabes à poser sous les notes. */
export function lyricTokens(text: string): LyricToken[] {
  const tokens: LyricToken[] = [];
  const words = text
    .replace(/[’']/g, "'")
    .split(/\s+/)
    .filter(Boolean);
  for (const w of words) {
    if (/^_+$/.test(w)) {
      for (let k = 0; k < w.length; k++) tokens.push({ text: '_', joinNext: false });
      continue;
    }
    // « l'amour » : l'élision se chante avec la syllabe suivante.
    const parts = w.split('_');
    parts.forEach((part, pi) => {
      if (part) {
        const syl = syllabify(part);
        syl.forEach((s, k) => tokens.push({ text: s, joinNext: k < syl.length - 1 }));
      }
      if (pi < parts.length - 1) tokens.push({ text: '_', joinNext: false });
    });
  }
  return tokens;
}
