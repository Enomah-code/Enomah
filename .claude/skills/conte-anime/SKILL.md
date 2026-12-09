---
name: conte-anime
description: "Transformer un conte ou un livre illustré (une image par page + le texte) en vidéo narrée et animée, sans GPU : narration française, animation 2,5D de chaque illustration (profondeur estimée, la caméra glisse dans l'image), effets (lueur de lampe, feuilles qui ondulent, tremblement, coupure de courant, jour vers nuit), sous-titres synchronisés, titres, fondus, ambiance sonore et berceuse. Sortie verticale 1080x1920 pour TikTok, Reels et Shorts. À utiliser pour faire la vidéo d'un conte pour enfants, d'un e-book illustré, d'une histoire en images, ou pour animer une série d'illustrations avec une voix off. Déclencheurs : conte animé, vidéo du conte, livre animé, animer les illustrations, histoire narrée, vidéo pour enfants, storybook video."
---

# Conte animé — d'un livre illustré à une vidéo narrée

`scripts/conte_anime.py` lit un fichier JSON qui décrit le conte (pages, phrases, caméra, effets, sons)
et produit la vidéo. Tout tourne sur le **processeur** : il marche dans une session cloud comme sur le PC.
Exemple complet et testé : `references/exemple-leo.json` (« Léo et le monstre de la nuit », 13 pages, ~4 min).

## Prérequis (une fois)
- Python 3.10+ et **ffmpeg** dans le PATH (Windows : `winget install ffmpeg`).
- `pip install numpy scipy opencv-python-headless pillow onnxruntime piper-tts`
  (sous Linux, si un ancien Pillow système gêne, utiliser un environnement virtuel : `uv venv` puis `uv pip install …`).
- Au premier lancement, le script télécharge dans `~/.cache/conte-anime` : le modèle de profondeur
  (Depth Anything V2 small, ~100 Mo), la voix française Piper « siwis » (~60 Mo) et la police Andika.

## Lancer
```bash
python scripts/conte_anime.py mon-conte.json "Mon conte - animé.mp4"
```
Les chemins d'images sont relatifs au dossier du JSON (`images_dir`). Les fichiers intermédiaires
(voix, profondeurs, clips par page) vont dans `build/` à côté du JSON, et sont réutilisés au relancement.
Temps de rendu indicatif : ~1 min de calcul pour 20 s de vidéo sur 4 cœurs.

## Écrire le JSON d'un conte
1. **Lire le texte du conte** et le découper en phrases courtes (une phrase = un sous-titre).
2. **Regarder chaque illustration** (faire une planche contact) pour placer la caméra et les effets.
3. Remplir le fichier. Toutes les coordonnées sont en pixels dans l'image recadrée en **1350×1800** (3:4).

```json
{
  "title": "Titre du conte",
  "series": "Conte 7 · Nom de la collection",
  "images_dir": "images",
  "voice": {"engine": "piper", "length_scale": 1.08},
  "pages": [{
    "image": "03-coupure.jpg",
    "ambience": "crickets",
    "overlay_title": "Titre affiché\nsur deux lignes",
    "cam": [[0, 700, 760, 1.08], [0.35, 690, 780, 1.1], [1, 500, 930, 1.38]],
    "effects": [{"type": "darken", "at": {"s": 1, "edge": "end", "dt": -0.3}, "amount": 0.42, "flash": true}],
    "sfx": [{"sfx": "clac", "at": {"s": 1, "edge": "end", "dt": -0.3}}],
    "sentences": [
      {"text": "Un soir, Léo était couché dans son lit."},
      {"text": "Et tout à coup... clac !", "pause_after": 0.5},
      {"text": "Et dans le couloir : hmmm...", "say": "Et dans le couloir : heum..."}
    ]
  }]
}
```

- **`cam`** : images clés `[moment 0→1 dans la page, x, y, zoom]`. Le zoom ≥ 1,06 évite de voir les bords.
  Raconter avec la caméra : partir de ce que la phrase décrit, aller vers le personnage qui réagit.
- **Phrases** : `text` = sous-titre affiché ; `say` = ce que la voix prononce si différent ;
  `pause_after` = silence ajouté (pour laisser la place à un bruitage) ; `caption: false` = pas de sous-titre.
- **Ancres de temps** (effets et sons) : `{"s": 2}` début de la phrase 2, `{"s": 2, "edge": "end", "dt": -0.3}`
  0,3 s avant la fin de la phrase 2, ou `{"f": 0.5}` milieu de la page.
- **`effects`** : `glow` (lueur de lampe : x, y, r, strength) · `sway` (zone qui ondule : box [x0,y0,x1,y1], amp,
  freq — feuilles, rideaux, ombres) · `shake` (tremblement : amp, from, to) · `darken` (coupure de courant :
  at, amount, flash) · `night` (passage du jour à la nuit : at, amount).
- **Sons** : `ambience` de page `crickets` ou `birds` (+ `ambience_until`) ; `sfx` ponctuels `clac`, `fan_down`,
  `scratch`, `snore` (avec `dur`), `crickets_in`, ou en continu `{"sfx": "wind", "from": 0, "to": 1}`.
  `gain` ajuste le volume. Une berceuse (Brahms, domaine public, boîte à musique) passe en fond,
  baissée automatiquement sous la voix ; `music_boost: true` la remonte (fin du conte).
- Page : `pre` / `post` (secondes avant la première phrase / après la dernière), `parallax` (force de l'effet 3D, 26 par défaut).

## Vérifier la prononciation
La voix Piper épelle certains mots (ex. « hmmm » → « ache èm èm »). Avant de lancer, afficher les phonèmes :
```python
from piper import PiperVoice
v = PiperVoice.load("~/.cache/conte-anime/fr_FR-siwis-medium.onnx")
print(v.phonemize("Et dans le couloir : hmmm..."))
```
Corriger avec `say` (ex. « heum », qui sonne comme un ronflement).

## Narration avec VoiceStudio (sur le PC)
Pour une voix plus naturelle ou **sa propre voix clonée**, lancer VoiceStudio (moteur PocketTTS en français,
ou OmniVoice) et mettre dans le JSON :
`"voice": {"engine": "voicestudio", "url": "http://localhost:3900", "voice_id": "<id du profil>"}`.
Lister les profils avec `GET http://localhost:3900/v1/audio/voices`. Supprimer `build/tts_*.wav` pour régénérer.

## Contrôler avant de livrer
Extraire une planche (`ffmpeg -i video.mp4 -vf "select='not(mod(n\,250))',scale=270:-1,tile=6x2" -frames:v 1 planche.jpg`)
et une image en pleine résolution : sous-titres lisibles, pas de déformation autour des personnages, bords
invisibles. Vérifier le niveau sonore (`-af ebur128` : environ −16 LUFS).
