---
name: fastsdcpu
description: "Générer et retoucher des images IA en local, sans carte graphique NVIDIA, avec FastSD CPU (Stable Diffusion optimisé OpenVINO pour processeurs Intel, iGPU et NPU) : visuels de pub, miniatures, illustrations, fonds, variantes d'image, retouche par instruction, restauration et colorisation de photos. Alternative locale et gratuite à Higgsfield / Midjourney pour la partie image. À utiliser quand l'utilisateur veut créer ou modifier une image avec l'IA sur son propre PC, piloter FastSD CPU via son API ou son serveur MCP, ou préparer des images pour un montage HyperFrames. Déclencheurs : générer une image, image IA locale, visuel, miniature, illustration, retouche photo IA, coloriser, restaurer une photo, FastSD, Stable Diffusion, alternative à Higgsfield."
---

# FastSD CPU — images IA en local (sans GPU NVIDIA)

[FastSD CPU](https://github.com/rupeshs/fastsdcpu) (licence MIT) fait tourner Stable Diffusion, SDXL/SD Turbo,
FLUX Klein et d'autres modèles **sur le processeur**, accéléré par **OpenVINO** (Intel). Il peut aussi utiliser
la puce graphique Intel intégrée (iGPU) ou le NPU des Intel Core Ultra. Il tourne **sur le PC de l'utilisateur**,
pas dans le conteneur cloud.

**Ce qu'il fait** : texte → image, image → image (variantes), retouche par instruction, restauration et
colorisation de photos. **Ce qu'il ne fait pas** : de la vidéo IA générative (impossible sans GPU NVIDIA
puissant). Pour la vidéo, voir « Chaîne vidéo locale » plus bas.

## 1. Installer (Windows, une fois)
1. Prérequis : **Python 3.10 ou 3.11** et **uv** (`pip install uv` ou le script officiel d'uv).
2. Télécharger le dépôt (bouton *Code → Download ZIP* sur GitHub, ou une release) et le dézipper,
   par ex. dans `D:\fastsdcpu` (chemin court, sans espaces).
3. Double-cliquer **`install.bat`** (télécharge les dépendances, plusieurs minutes).
4. Les modèles se téléchargent au premier usage (de quelques centaines de Mo à quelques Go).

## 2. Lancer (choisir un mode)
| Fichier | Mode | Adresse |
|---|---|---|
| `start-webui.bat` | interface web, pour l'utilisateur | affichée au lancement |
| `start-webserver.bat` | **API** (pour Claude, scripts) | `http://localhost:8000/api` (docs : `/api/docs`) |
| `start-mcpserver.bat` | **serveur MCP** (pour Claude) | `http://127.0.0.1:8000/mcp` |

L'API et le MCP utilisent tous deux le port **8000** : n'en lancer qu'un, ou démarrer l'autre avec
`python src/app.py --api --port 8001` depuis l'environnement activé (`env\Scripts\activate.bat`).

**Puce graphique Intel** : avant de lancer, `set DEVICE=GPU` dans la même invite de commandes (ou `NPU` sur
Intel Core Ultra). Comparer avec le CPU : sur une petite iGPU (Intel UHD), le CPU peut rester plus rapide.

## 3. Brancher Claude Code (MCP)
FastSD lancé en mode MCP, dans un terminal sur le même PC :
```bash
claude mcp add --transport http fastsdcpu http://127.0.0.1:8000/mcp
```
Outils exposés : `get_system_info`, `generate`. Une session Claude **cloud** ne voit pas le `localhost` du PC
(sauf dossier partagé via Remote Control) : ce branchement vaut pour Claude Code lancé sur le PC.

## 4. Utiliser l'API (mode `start-webserver.bat`)
Vérifier d'abord : `GET /api/info` (système), `GET /api/models` (modèles disponibles). Ne pas inventer un
identifiant de modèle : prendre ceux que renvoie `/api/models`.

Texte → image (le plus rapide : OpenVINO, 512×512, 1 à 4 étapes) :
```bash
curl -s http://localhost:8000/api/generate -H "Content-Type: application/json" \
  -d '{"prompt":"affiche publicitaire minimaliste, smartphone sur fond bleu nuit, lumière dorée","use_openvino":true,"image_width":512,"image_height":512,"inference_steps":2,"number_of_images":1}' \
  -o reponse.json
python -c "import json,base64; r=json.load(open('reponse.json')); [open(f'image_{i}.jpg','wb').write(base64.b64decode(b)) for i,b in enumerate(r['images'])]; print('latence', r['latency'], 's', '| erreur:', r.get('error'))"
```
La réponse contient `images` (JPEG en base64), `latency` et `error`. Toujours vérifier `error` et la liste
`images` avant d'annoncer un résultat ; ne jamais affirmer qu'une image existe sans l'avoir enregistrée.

Champs utiles : `prompt`, `negative_prompt` (si `guidance_scale` > 1), `image_width`/`image_height`
(256, 512, 768, 1024), `inference_steps`, `guidance_scale` (1 = rapide), `seed` + `use_seed: true`
(reproductible), `number_of_images`, `use_tiny_auto_encoder: true` (≈1,4× plus rapide, qualité un peu moindre),
`openvino_lcm_model_id` (modèle OpenVINO).

Image → image / retouche : `"diffusion_task": "image_to_image"` (variantes) ou `"edit_image"` (retouche par
instruction), `"init_image": "<image en base64>"`, `"strength": 0.6` (plus haut = plus de changement).

## 5. Repères de vitesse et de mémoire
- RAM minimale : 2 Go (LCM) à ~8–9 Go (OpenVINO FLUX). 16 Go de RAM : confortable.
- Sur un processeur portable (ex. Intel Core i5 10ᵉ génération) : quelques secondes par image 512×512 avec un
  modèle OpenVINO 1–2 étapes ; nettement plus pour 1024×1024 ou les modèles FLUX. Commencer petit, puis
  agrandir l'image retenue.

## Chaîne vidéo locale (sans Higgsfield)
1. **fastsdcpu** → images (fonds, scènes, produits, personnages).
2. **HyperFrames / Remotion** → animer ces images (mouvement de caméra, parallaxe, textes, transitions).
3. **voicestudio** → voix off locale.
4. **openverse** / **real-sound** → bruitages, ambiances, musique et mixage.
5. **earshot** → vérifier la synchro et les niveaux.

La vidéo IA *générative* (plans filmés générés, lip-sync) reste hors de portée sans GPU NVIDIA : pour ces
plans précis, garder un service cloud (Higgsfield ou équivalent).
