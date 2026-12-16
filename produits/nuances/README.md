# NUANCES : bibliothèque de palettes de couleurs

Produit numérique : 620 palettes de couleurs pour le web, les applications et les marques, classées par secteur (62) et par ambiance (9).

## Livrables (`livrables/`)

- `NUANCES-pack-acheteur.zip` : **le fichier à vendre** (PDF + fichiers de codes + LISEZ-MOI)
- `NUANCES-palettes-de-couleurs.pdf` : le guide (264 pages A4)
- `data/` : palettes en CSV, JSON, CSS, Tailwind, codes détaillés (HEX/RGB/HSL/CMJN)
- `visuels/couverture.png`, `visuels/apercu.png` : visuels de vente 1200×1200
- `FICHE-PRODUIT-CHARIOW.md` (à la racine du dossier) : textes de vente, FAQ, SEO, plan de lancement

## Régénérer

```bash
./construire_tout.sh      # tout reconstruire : palettes, PDF, visuels, ZIP

# ou étape par étape :
python3 generer.py        # palettes -> livrables/data/
python3 construire_pdf.py # HTML du guide
node rendu.js             # PDF (Chromium via Playwright)
python3 visuels.py && sed -i 's#\.\./polices/#../../polices/#g' livrables/visuels/*.html && node visuels.js
```

- Ajouter un secteur ou changer les ambiances : `secteurs.py`.
- La génération est déterministe (graine fixe dans `generer.py`) : changer `SEED` produit une toute nouvelle bibliothèque.
- Couleurs calculées en OKLCH. Contrôles automatiques : texte/fond ≥ 7:1, texte du bouton ≥ 4,5:1, primaire/fond ≥ 3:1. Aucune couleur principale n'apparaît deux fois, les teintes « look IA » (indigo/violet Tailwind, gris ardoise) sont exclues, et les palettes trop proches d'une palette existante sont rejetées.
- Polices : Inter / Inter Display (licence SIL OFL), converties en TrueType dans `polices/` pour garder un PDF léger.
