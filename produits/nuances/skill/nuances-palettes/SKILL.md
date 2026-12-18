---
name: nuances-palettes
description: Bibliothèque NUANCES d’Emk Blue Diamond — 620 palettes de couleurs pour sites web (62 métiers × 10) et 32 duos de polices Google Fonts, avec rôles, proportions, couleurs de texte vérifiées et prompt prêt à l’emploi. À utiliser dès qu’il faut choisir ou appliquer des couleurs, une palette, une charte graphique ou des polices pour un site, une landing page, une application, une boutique ou une marque (restaurant, BTP, fintech, école, spa, mode wax, avocat, ONG…), ou pour éviter le look « site généré par IA ». Déclencheurs : palette, couleurs du site, charte, thème, design tokens, Tailwind colors, police, typographie, NUANCES, code palette comme REST-02.
---

# NUANCES : palettes et polices pour sites web

620 palettes faites pour le web, rangées par métier (62 métiers, 10 palettes chacun), et 32 duos de polices.
Chaque palette a 7 couleurs avec un rôle précis, la part d’écran de chacune, la couleur du texte à poser dessus
(contraste déjà vérifié), un duo de polices, la recette d’application et un prompt prêt à coller.

## Méthode (à suivre dans l’ordre)

1. **Trouver le métier** dans `references/index-metiers.md` (ou le plus proche : même clientèle, même ambiance).
2. **Ouvrir `references/metiers/<CODE>.md`** : tableau des 10 palettes, puis leur fiche complète.
   Sans précision de l’utilisateur, proposer 2 ou 3 palettes de types de fond différents, avec une phrase sur l’effet de chacune.
   Si un code est donné (ex. `REST-02`), l’utiliser tel quel.
3. **Appliquer la palette exactement** : uniquement ses 7 couleurs, aucun dégradé, aucune couleur ajoutée.
   - Fond ≈ 50 % de l’écran, Section ≈ 20-28 % (sections alternées, bandeaux, pied de page), Texte, Bouton (un seul style de bouton), Accent 4-5 % (1 ou 2 touches par écran).
   - Sur Section, Bouton et Accent, écrire avec la couleur « Texte posé dessus » de la fiche (contraste vérifié).
   - Surface pour les cartes et champs, Texte doux pour les légendes et dates.
4. **Polices** : le duo de la fiche (ou un des 3 duos conseillés du métier), lien Google Fonts fourni. Détails et règles : `references/polices.md`.
5. **Livrer** les variables CSS (bloc `:root` de la fiche) ou la config Tailwind : `python3 scripts/palette.py <CODE> css|tailwind|json|prompt`.
   Lister les 10 palettes d’un métier : `python3 scripts/palette.py --metier REST`.

## Les 4 types de fond

- **Fond blanc** : le plus lisible ; la couleur vit dans de grands aplats de section, le bouton et les détails.
- **Fond teinté** : clair mais franchement coloré, doux à lire.
- **Fond coloré** : la couleur occupe tout l’écran, la marque se reconnaît en une seconde.
- **Fond profond** : sombre mais coloré (jamais noir), élégant ; fait briller le bouton.

Chaque métier a 4 palettes sur fond blanc, 2 teintées, 2 colorées, 2 profondes. « Hors des sentiers » = palette plus audacieuse, pour se démarquer de concurrents tous identiques.

## Règles anti « site généré par IA »

- Pas de dégradé violet/bleu-rose, pas de bouton violet par défaut, pas d’Inter/Poppins/Montserrat/Playfair partout.
- Deux familles de polices au maximum ; aucun mot mis en couleur ou en italique au milieu d’un titre.
- Le contraste vient de la taille (titres ≥ 4 × le texte) ; grands titres resserrés (−2 à −4 %, interlignage 0,9-1,0).
- Garder les photos naturelles et les poser plutôt sur la couleur de section.

## Rendre une palette unique

Décaler la teinte de 5 à 10° (HSL) sur fond, section et accent ; ou prendre un autre des 3 duos du métier ;
ou inverser fond et section (reprendre alors la couleur « texte posé dessus »).

## Fichiers

- `references/index-metiers.md` : les 62 métiers par famille, avec leur code.
- `references/metiers/<CODE>.md` : les 10 palettes du métier (HEX, noms, parts, usages, polices, recette, CSS, prompt).
- `references/polices.md` : les 32 duos, leurs réglages et les 6 règles typographiques.
- `references/palettes.json` : toutes les données (pour un script).
- `scripts/palette.py` : export CSS / Tailwind / JSON / prompt d’une palette.

Source : guide NUANCES, Emk Blue Diamond. Licence : usage pour vos propres projets et ceux de vos clients.
