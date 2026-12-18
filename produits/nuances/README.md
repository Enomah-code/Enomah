# NUANCES : bibliothèque de palettes de couleurs

Produit numérique : 620 palettes de couleurs pour le web, les applications et les marques, classées par secteur (62) et par ambiance (9), chacune livrée avec un duo de polices (32 duos).

## Livrables (`livrables/`)

Le guide est livré en **un seul PDF** : `NUANCES-palettes-de-couleurs.pdf` (A4, 685 pages, environ 30 Mo). Il contient le mode d’emploi, l’index des 62 métiers, les 32 duos de polices, l’utilisation (Canva, IA, code), puis les 620 palettes, **une par page** pour que le texte reste lisible à l’écran sans zoomer.

Chaque fiche palette a un en-tête (code, nom, type de fond) et 5 zones numérotées : 1 le site, 2 les couleurs (code HEX, part de l’écran, où les mettre, couleur pour écrire dessus), 3 les polices, 4 comment faire, 5 le prompt à copier. Les photos des maquettes passent par `photos-pdf/` (copies 720 px, générées au build) pour garder les PDF légers.
- `data/` : palettes en CSV, JSON, CSS, Tailwind, codes détaillés (HEX/RGB/HSL/CMJN)
- `visuels/couverture.png`, `visuels/apercu.png` : visuels de vente 1200×1200
- `FICHE-PRODUIT-CHARIOW.md` (à la racine du dossier) : textes de vente, FAQ, SEO, plan de lancement

## Régénérer

```bash
./construire_tout.sh      # tout reconstruire : palettes, PDF, visuels, ZIP

# ou étape par étape :
python3 generer.py        # palettes -> livrables/data/
python3 construire_pdf.py # HTML du guide (livrables/nuances.html)
node rendu.js             # le PDF (Chromium via Playwright)
python3 visuels.py && node visuels.js
```

- Ajouter un secteur ou changer les ambiances : `secteurs.py`.
- La génération est déterministe (graine fixe dans `generer.py`) : changer `SEED` produit une toute nouvelle bibliothèque.
- Couleurs calculées en OKLCH. 4 types de fond (`sol` dans `generer.py`), répartis dans chaque métier : blanc ×4 (#FFFFFF + grands aplats), teinté ×2, coloré ×2, profond ×2 (jamais noir). Contrôles automatiques : texte/fond ≥ 5,5:1 (fond coloré) ou ≥ 9:1, texte doux, section, bouton et accent ≥ 4,5:1, section bien distincte du fond en clarté, bouton soit égal soit nettement différent de la section. Rejetés : fonds lavande, violet saturé, couleurs par défaut de Tailwind, bleu marine + doré, crème + bouton terracotta. 620 fonds tous différents.
- Polices : `polices.py` (32 duos, 3 duos conseillés par secteur, règles). `python3 verifier_polices.py` télécharge les fichiers (`polices-web/`, Fontsource, licence SIL OFL) et vérifie chaque caractère du français. Polices écartées : Inter, Poppins, Montserrat, Roboto, Open Sans, Lato, Playfair, Cormorant, Cinzel…
- Textes des maquettes : `contenus.py` (3 noms de marque, titre, sous-titre, boutons par secteur).
