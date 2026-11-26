# Kanto — chantez, la partition s'écrit

Application web (installable sur téléphone) : on chante une mélodie, Kanto écrit la partition.

- Détection des notes de la voix, mise en rythme sur le métronome, tonalité automatique
- Partition avec nom des notes, mesures, tempo, accords et paroles sous les notes
- **Tonic sol-fa** sous chaque note et en tableau (S / A / T / B)
- **Harmonisation à 4 voix** (soprano, alto, ténor, basse) par règles d'harmonie classique
- Lecture avec instruments (chœur « Aah », piano, orgue…), voix séparées ou ensemble
- Export PDF (impression), MIDI, ABC ; partitions gardées sur l'appareil

Tout le calcul se fait dans le navigateur : pas de serveur, pas d'IA payante.

## Développement

```bash
npm install
npm run dev     # serveur local
npm test        # tests du moteur musical
npm run build   # version de production (dossier dist/)
```

## Organisation

- `src/music/` : moteur musical (hauteur, notes, rythme, tonalité, harmonisation, sol-fa, ABC)
- `src/audio/` : micro, métronome, analyse dans un fil séparé
- `src/components/` : partition, lecteur, tableau sol-fa
- `tests/` : tests, dont une voix de synthèse (vibrato, faux, voix d'homme)

## Mise en ligne

Site public : https://kanto-partition.vercel.app (projet Vercel « kanto »).

L'intégration GitHub de Vercel n'étant pas installée, la mise en ligne se fait ainsi :
1. `npx vite build -c vite.cdn.config.ts` (build léger dans `dist-cdn/` ; React et abcjs viennent d'esm.sh).
2. Copier `dist-cdn/` dans `kanto/dist-cdn/` du dépôt public **Enomah**, commiter et pousser.
3. Déployer sur Vercel un `index.html` qui charge les fichiers depuis
   `https://cdn.jsdelivr.net/gh/Enomah-code/Enomah@<commit>/kanto/dist-cdn/…`.

Une fois l'intégration GitHub de Vercel installée, il suffira de relier le projet au dépôt pour un déploiement automatique à chaque envoi.

### Fonction IA (harmonie proposée par Gemini, offre gratuite)

- Code : `api/harmonie.js` (fonction serveur Vercel). Le déploiement contient aussi un `package.json` avec `"type": "module"`.
- Clé : variable d'environnement `GEMINI_API_KEY` dans le projet Vercel « kanto » (jamais dans le code). `GEMINI_MODEL` permet de forcer un modèle.
- Sans clé, la fonction répond 503 avec un message clair et l'application propose l'harmonisation sans IA.
