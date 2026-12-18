# Fast-food & street food (FAST) · famille Restauration & alimentation

Idéal pour : fast-foods, maquis, food trucks.

Duos de polices conseillés : SNACK (Shrikhand + DM Sans), BRAISE (Young Serif + Work Sans), TRIBUNE (Bebas Neue + Archivo).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| FAST-01 | Rose pâle & Rouge carmin | Fond teinté | Audacieuse | `#FEDAD8` / `#A12F36` / `#D7842F` |
| FAST-02 | Bordeaux nuit & Jaune soleil | Fond profond | Solaire | `#3D0100` / `#D7BF09` / `#FFB48E` |
| FAST-03 | Pêche & Orange brûlé | Fond teinté | Audacieuse | `#FCCDC2` / `#DE4D31` / `#762415` |
| FAST-04 | Mandarine & Bordeaux | Fond blanc | Solaire | `#FFFFFF` / `#590012` / `#E38940` |
| FAST-05 | Mandarine & Rouge carmin | Fond blanc | Audacieuse | `#FFFFFF` / `#C0001F` / `#EB8951` |
| FAST-06 | Acajou & Terracotta | Fond blanc | Solaire | `#FFFFFF` / `#D35B40` / `#8A1C00` |
| FAST-07 | Bordeaux & Ocre | Fond blanc | Audacieuse | `#FFFFFF` / `#D7842F` / `#5E0900` |
| FAST-08 | Aubergine & Vanille | Fond profond | Solaire · audacieuse | `#3D132E` / `#F4E7C1` / `#FFBA8E` |
| FAST-09 | Orchidée & Vanille | Fond coloré | Audacieuse · audacieuse | `#C866AD` / `#F2E9C4` / `#F2E9C4` |
| FAST-10 | Aqua & Cacao III | Fond coloré | Solaire · audacieuse | `#75E1DD` / `#471216` / `#471216` |

## FAST-01 · Rose pâle & Rouge carmin

*Fond teinté · Audacieuse* — Fond rose pâle pour la lecture, aplats rouge carmin pour les moments forts, jaune soleil pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FEDAD8` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#A12F36` | Rouge carmin | 25 % | bandeaux, sections alternées, pied de page | `#FFEFEE` |
| Texte | `#310F10` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#D7842F` | Ocre | 7 % | boutons d’action, une seule couleur pour tous | `#310F10` |
| Accent | `#E0BF00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#310F10` |
| Surface | `#FDF4F3` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#764D4D` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo SNACK) : titres **Shrikhand** 400, texte **DM Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Shrikhand&family=DM+Sans:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en rouge carmin. Le bouton ocre doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton ocre par écran.

**Lisibilité vérifiée** : texte/fond 13.5:1, bouton 6.0:1.

```css
:root {
  --fond: #FEDAD8;
  --surface: #FDF4F3;
  --texte: #310F10;
  --texte-doux: #764D4D;
  --section: #A12F36;
  --sur-section: #FFEFEE;
  --bouton: #D7842F;
  --sur-bouton: #310F10;
  --accent: #E0BF00;
  --sur-accent: #310F10;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FAST-01, sans autre couleur ni dégradé. Fond #FEDAD8, texte #310F10, texte secondaire #764D4D. Sections alternées #A12F36 (texte #FFEFEE). Cartes #FDF4F3. Boutons #D7842F (texte #310F10). Accent #E0BF00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Shrikhand 400, texte DM Sans 400.

## FAST-02 · Bordeaux nuit & Jaune soleil

*Fond profond · Solaire* — Un fond bordeaux nuit qui reste coloré, jamais noir : élégant, avec un jaune soleil qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#3D0100` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D7BF09` | Jaune soleil | 20 % | bandeaux, sections alternées, pied de page | `#3D0100` |
| Texte | `#FFF4F2` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#FFB48E` | Abricot | 8 % | boutons d’action, une seule couleur pour tous | `#3D0100` |
| Accent | `#FFAF87` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#3D0100` |
| Surface | `#501A14` | Chocolat | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AAA09E` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo BRAISE) : titres **Young Serif** 400, texte **Work Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@400;600&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections jaune soleil pour les témoignages ou les prix. Le bouton abricot est la seule zone claire et vive. Alternez des sections jaune soleil et bordeaux nuit pour rythmer la page ; l’abricot fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 16.2:1, bouton 10.1:1.

```css
:root {
  --fond: #3D0100;
  --surface: #501A14;
  --texte: #FFF4F2;
  --texte-doux: #AAA09E;
  --section: #D7BF09;
  --sur-section: #3D0100;
  --bouton: #FFB48E;
  --sur-bouton: #3D0100;
  --accent: #FFAF87;
  --sur-accent: #3D0100;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FAST-02, sans autre couleur ni dégradé. Fond #3D0100, texte #FFF4F2, texte secondaire #AAA09E. Sections alternées #D7BF09 (texte #3D0100). Cartes #501A14. Boutons #FFB48E (texte #3D0100). Accent #FFAF87 en petites touches (5 % de l’écran). Polices Google Fonts : titres Young Serif 400, texte Work Sans 400.

## FAST-03 · Pêche & Orange brûlé

*Fond teinté · Audacieuse* — Un fond pêche, doux mais coloré, porte un texte brun nuit très lisible ; l’orange brûlé s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FCCDC2` | Pêche | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#DE4D31` | Orange brûlé | 25 % | bandeaux, sections alternées, pied de page | `#260D00` |
| Texte | `#260D00` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#762415` | Acajou | 7 % | boutons d’action, une seule couleur pour tous | `#FEF2E5` |
| Accent | `#FDC92C` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#260D00` |
| Surface | `#FFF5F3` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#684A38` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo TRIBUNE) : titres **Bebas Neue** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Archivo:wght@400;600&display=swap

**Comment faire** : Gardez le pêche comme fond général, une section sur deux en orange brûlé. Le bouton acajou doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton acajou par écran.

**Lisibilité vérifiée** : texte/fond 12.9:1, bouton 9.4:1.

```css
:root {
  --fond: #FCCDC2;
  --surface: #FFF5F3;
  --texte: #260D00;
  --texte-doux: #684A38;
  --section: #DE4D31;
  --sur-section: #260D00;
  --bouton: #762415;
  --sur-bouton: #FEF2E5;
  --accent: #FDC92C;
  --sur-accent: #260D00;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FAST-03, sans autre couleur ni dégradé. Fond #FCCDC2, texte #260D00, texte secondaire #684A38. Sections alternées #DE4D31 (texte #260D00). Cartes #FFF5F3. Boutons #762415 (texte #FEF2E5). Accent #FDC92C en petites touches (5 % de l’écran). Polices Google Fonts : titres Bebas Neue 400, texte Archivo 400.

## FAST-04 · Mandarine & Bordeaux

*Fond blanc · Solaire* — Blanc pour lire, bordeaux pour marquer, safran pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#590012` | Bordeaux | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#1F1010` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#E38940` | Mandarine | 6 % | boutons d’action, une seule couleur pour tous | `#1F1010` |
| Accent | `#D5B900` | Safran | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1F1010` |
| Surface | `#FAF2F2` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6A5757` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo SNACK) : titres **Shrikhand** 400, texte **DM Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Shrikhand&family=DM+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bordeaux en haut ou au milieu de page (et en pied de page). Bouton mandarine, accent safran sur les badges. Alternez des sections bordeaux et blanc pour rythmer la page ; le safran fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 18.4:1, bouton 6.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FAF2F2;
  --texte: #1F1010;
  --texte-doux: #6A5757;
  --section: #590012;
  --sur-section: #FFFFFF;
  --bouton: #E38940;
  --sur-bouton: #1F1010;
  --accent: #D5B900;
  --sur-accent: #1F1010;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FAST-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1F1010, texte secondaire #6A5757. Sections alternées #590012 (texte #FFFFFF). Cartes #FAF2F2. Boutons #E38940 (texte #1F1010). Accent #D5B900 en petites touches (4 % de l’écran). Polices Google Fonts : titres Shrikhand 400, texte DM Sans 400.

## FAST-05 · Mandarine & Rouge carmin

*Fond blanc · Audacieuse* — Blanc pour lire, rouge carmin pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C0001F` | Rouge carmin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#331917` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#EB8951` | Mandarine | 6 % | boutons d’action, une seule couleur pour tous | `#331917` |
| Accent | `#EDBD2D` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#331917` |
| Surface | `#FDF1EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#7D5E5A` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo BRAISE) : titres **Young Serif** 400, texte **Work Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau rouge carmin en haut ou au milieu de page (et en pied de page). Bouton mandarine, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton mandarine par écran.

**Lisibilité vérifiée** : texte/fond 16.3:1, bouton 6.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FDF1EF;
  --texte: #331917;
  --texte-doux: #7D5E5A;
  --section: #C0001F;
  --sur-section: #FFFFFF;
  --bouton: #EB8951;
  --sur-bouton: #331917;
  --accent: #EDBD2D;
  --sur-accent: #331917;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FAST-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #331917, texte secondaire #7D5E5A. Sections alternées #C0001F (texte #FFFFFF). Cartes #FDF1EF. Boutons #EB8951 (texte #331917). Accent #EDBD2D en petites touches (4 % de l’écran). Polices Google Fonts : titres Young Serif 400, texte Work Sans 400.

## FAST-06 · Acajou & Terracotta

*Fond blanc · Solaire* — Un fond blanc net pour lire, et un grand aplat terracotta qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D35B40` | Terracotta | 28 % | bandeaux, sections alternées, pied de page | `#260A05` |
| Texte | `#260A05` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#8A1C00` | Acajou | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFB579` | Abricot | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#260A05` |
| Surface | `#FDF2F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#75524A` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo SNACK) : titres **Shrikhand** 400, texte **DM Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Shrikhand&family=DM+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau terracotta en haut ou au milieu de page (et en pied de page). Bouton acajou, accent abricot sur les badges. Alternez des sections terracotta et blanc pour rythmer la page ; l’abricot fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 18.6:1, bouton 9.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FDF2F0;
  --texte: #260A05;
  --texte-doux: #75524A;
  --section: #D35B40;
  --sur-section: #260A05;
  --bouton: #8A1C00;
  --sur-bouton: #FFFFFF;
  --accent: #FFB579;
  --sur-accent: #260A05;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FAST-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #260A05, texte secondaire #75524A. Sections alternées #D35B40 (texte #260A05). Cartes #FDF2F0. Boutons #8A1C00 (texte #FFFFFF). Accent #FFB579 en petites touches (4 % de l’écran). Polices Google Fonts : titres Shrikhand 400, texte DM Sans 400.

## FAST-07 · Bordeaux & Ocre

*Fond blanc · Audacieuse* — Blanc pour lire, ocre pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D7842F` | Ocre | 28 % | bandeaux, sections alternées, pied de page | `#291300` |
| Texte | `#291300` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#5E0900` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D6BD22` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#291300` |
| Surface | `#FEF3EB` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#755A43` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo TRIBUNE) : titres **Bebas Neue** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Archivo:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau ocre en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton bordeaux par écran.

**Lisibilité vérifiée** : texte/fond 17.7:1, bouton 13.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF3EB;
  --texte: #291300;
  --texte-doux: #755A43;
  --section: #D7842F;
  --sur-section: #291300;
  --bouton: #5E0900;
  --sur-bouton: #FFFFFF;
  --accent: #D6BD22;
  --sur-accent: #291300;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FAST-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #291300, texte secondaire #755A43. Sections alternées #D7842F (texte #291300). Cartes #FEF3EB. Boutons #5E0900 (texte #FFFFFF). Accent #D6BD22 en petites touches (4 % de l’écran). Polices Google Fonts : titres Bebas Neue 400, texte Archivo 400.

## FAST-08 · Aubergine & Vanille

*Fond profond · Solaire · Hors des sentiers (audacieuse)* — Un fond aubergine qui reste coloré, jamais noir : élégant, avec un vanille qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#3D132E` | Aubergine | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F4E7C1` | Vanille | 20 % | bandeaux, sections alternées, pied de page | `#3D132E` |
| Texte | `#FBF5E2` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#FFBA8E` | Abricot | 8 % | boutons d’action, une seule couleur pour tous | `#3D132E` |
| Accent | `#FFC19A` | Pêche | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#3D132E` |
| Surface | `#572F47` | Prune | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#ABA594` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo BRAISE) : titres **Young Serif** 400, texte **Work Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@400;600&display=swap

**Comment faire** : Fond aubergine partout, sections vanille pour les témoignages ou les prix. Le bouton abricot est la seule zone claire et vive. Alternez des sections vanille et aubergine pour rythmer la page ; le pêche fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 14.5:1, bouton 9.5:1.

```css
:root {
  --fond: #3D132E;
  --surface: #572F47;
  --texte: #FBF5E2;
  --texte-doux: #ABA594;
  --section: #F4E7C1;
  --sur-section: #3D132E;
  --bouton: #FFBA8E;
  --sur-bouton: #3D132E;
  --accent: #FFC19A;
  --sur-accent: #3D132E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FAST-08, sans autre couleur ni dégradé. Fond #3D132E, texte #FBF5E2, texte secondaire #ABA594. Sections alternées #F4E7C1 (texte #3D132E). Cartes #572F47. Boutons #FFBA8E (texte #3D132E). Accent #FFC19A en petites touches (5 % de l’écran). Polices Google Fonts : titres Young Serif 400, texte Work Sans 400.

## FAST-09 · Orchidée & Vanille

*Fond coloré · Audacieuse · Hors des sentiers (audacieuse)* — Un grand aplat orchidée : la marque est reconnaissable de loin. Le vanille calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C866AD` | Orchidée | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F2E9C4` | Vanille | 20 % | bandeaux, sections alternées, pied de page | `#000000` |
| Texte | `#000000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#F2E9C4` | Vanille | 7 % | boutons d’action, une seule couleur pour tous | `#000000` |
| Accent | `#FFB283` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000000` |
| Surface | `#FFF2FA` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1C1C1C` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo SNACK) : titres **Shrikhand** 400, texte **DM Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Shrikhand&family=DM+Sans:wght@400;600&display=swap

**Comment faire** : L’orchidée en fond du haut de page, puis alternez avec des sections vanille. Bouton vanille, et l’abricot une seule fois par écran. Osez le titre géant en haut de page et un seul bouton vanille par écran.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 17.2:1.

```css
:root {
  --fond: #C866AD;
  --surface: #FFF2FA;
  --texte: #000000;
  --texte-doux: #1C1C1C;
  --section: #F2E9C4;
  --sur-section: #000000;
  --bouton: #F2E9C4;
  --sur-bouton: #000000;
  --accent: #FFB283;
  --sur-accent: #000000;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FAST-09, sans autre couleur ni dégradé. Fond #C866AD, texte #000000, texte secondaire #1C1C1C. Sections alternées #F2E9C4 (texte #000000). Cartes #FFF2FA. Boutons #F2E9C4 (texte #000000). Accent #FFB283 en petites touches (5 % de l’écran). Polices Google Fonts : titres Shrikhand 400, texte DM Sans 400.

## FAST-10 · Aqua & Cacao III

*Fond coloré · Solaire · Hors des sentiers (audacieuse)* — Un grand aplat aqua : la marque est reconnaissable de loin. Le cacao calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#75E1DD` | Aqua | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#471216` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#E2FBF9` |
| Texte | `#1B0A0A` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#471216` | Cacao | 7 % | boutons d’action, une seule couleur pour tous | `#E2FBF9` |
| Accent | `#E5CC18` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1B0A0A` |
| Surface | `#E5F8F7` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#594343` | Café | — | légendes, dates, textes secondaires |  |

**Polices** (duo TRIBUNE) : titres **Bebas Neue** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Archivo:wght@400;600&display=swap

**Comment faire** : L’aqua en fond du haut de page, puis alternez avec des sections cacao. Bouton cacao, et le jaune soleil une seule fois par écran. Alternez des sections cacao et aqua pour rythmer la page ; le jaune soleil fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 12.4:1, bouton 14.2:1.

```css
:root {
  --fond: #75E1DD;
  --surface: #E5F8F7;
  --texte: #1B0A0A;
  --texte-doux: #594343;
  --section: #471216;
  --sur-section: #E2FBF9;
  --bouton: #471216;
  --sur-bouton: #E2FBF9;
  --accent: #E5CC18;
  --sur-accent: #1B0A0A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FAST-10, sans autre couleur ni dégradé. Fond #75E1DD, texte #1B0A0A, texte secondaire #594343. Sections alternées #471216 (texte #E2FBF9). Cartes #E5F8F7. Boutons #471216 (texte #E2FBF9). Accent #E5CC18 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bebas Neue 400, texte Archivo 400.
