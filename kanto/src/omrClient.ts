// Envoie une photo ou un PDF de partition à la fonction /api/partition (IA gratuite) et la convertit.
import { omrToScore, type OmrJson } from './music/omr';
import type { Score } from './music/types';

const MAX_PDF = 3_200_000;

function toBase64(blob: Blob): Promise<string> {
  return new Promise((resolve, reject) => {
    const r = new FileReader();
    r.onload = () => resolve(String(r.result).replace(/^data:[^,]*,/, ''));
    r.onerror = () => reject(r.error);
    r.readAsDataURL(blob);
  });
}

/** Photo réduite à une taille raisonnable (lisible par l'IA, assez légère pour l'envoi). */
async function shrinkImage(file: File): Promise<Blob> {
  const bmp = await createImageBitmap(file);
  const scale = Math.min(1, 2400 / Math.max(bmp.width, bmp.height));
  const canvas = document.createElement('canvas');
  canvas.width = Math.round(bmp.width * scale);
  canvas.height = Math.round(bmp.height * scale);
  const ctx = canvas.getContext('2d')!;
  ctx.fillStyle = '#fff';
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.drawImage(bmp, 0, 0, canvas.width, canvas.height);
  for (const q of [0.85, 0.7, 0.55]) {
    const blob = await new Promise<Blob | null>((res) => canvas.toBlob(res, 'image/jpeg', q));
    if (blob && blob.size < MAX_PDF) return blob;
  }
  throw new Error('image trop lourde');
}

export async function readScoreFromPicture(file: File): Promise<{ score: Score; warnings: string[]; model?: string }> {
  const isPdf = file.type === 'application/pdf' || /\.pdf$/i.test(file.name);
  let blob: Blob = file;
  let mime = 'application/pdf';
  if (isPdf) {
    if (file.size > MAX_PDF) throw new Error('PDF trop lourd (3 Mo au plus). Envoyez seulement les pages du chant, ou une photo.');
  } else {
    blob = await shrinkImage(file);
    mime = 'image/jpeg';
  }
  const data = await toBase64(blob);
  const r = await fetch('/api/partition', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ mime, data }) });
  const out = (await r.json().catch(() => ({}))) as { score?: OmrJson; model?: string; error?: string };
  if (!r.ok || !out.score) throw new Error(out.error ?? `erreur ${r.status}`);
  const { score, warnings } = omrToScore(out.score);
  return { score, warnings, model: out.model };
}
