# Langues & centres culturels (LANG) · famille Éducation & formation

Idéal pour : écoles de langues, centres culturels.

Duos de polices conseillés : RECREE (Bricolage Grotesque + Bricolage Grotesque), GAZETTE (Newsreader + Newsreader), SERVICE (Familjen Grotesk + Familjen Grotesk).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| LANG-01 | Bordeaux & Vert nuit | Fond blanc | Solaire | `#FFFFFF` / `#002F1A` / `#7E0007` |
| LANG-02 | Turquoise & Jaune pâle | Fond coloré | Chaleureuse | `#3199B4` / `#F0EDD2` / `#F0EDD2` |
| LANG-03 | Vert nuit & Rouge carmin | Fond profond | Audacieuse | `#002310` / `#AF101B` / `#864A44` |
| LANG-04 | Grenat & Vert palmier | Fond blanc | Solaire | `#FFFFFF` / `#007038` / `#921023` |
| LANG-05 | Vert nuit & Rouge carmin II | Fond profond | Chaleureuse | `#002517` / `#A52C1C` / `#D7C412` |
| LANG-06 | Karité & Vert palmier | Fond teinté | Audacieuse | `#F3D8B3` / `#007948` / `#004929` |
| LANG-07 | Karité & Rouge carmin | Fond teinté | Solaire | `#F1D6A3` / `#B10023` / `#6D0012` |
| LANG-08 | Aqua & Mandarine | Fond coloré | Chaleureuse · audacieuse | `#6BD7D2` / `#E28840` / `#6C264C` |
| LANG-09 | Ocre & Bleu pétrole II | Fond blanc | Audacieuse · audacieuse | `#FFFFFF` / `#006358` / `#D6812E` |
| LANG-10 | Mûre & Rose néon | Fond blanc | Solaire · audacieuse | `#FFFFFF` / `#F665D3` / `#7E356C` |

## LANG-01 · Bordeaux & Vert nuit

*Fond blanc · Solaire* — Le blanc laisse toute la place au vert nuit : affirmé sans être bruyant, avec un bouton bordeaux qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#002F1A` | Vert nuit | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#031F11` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#7E0007` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D5C330` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#031F11` |
| Surface | `#F1F8F4` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4A6857` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert nuit en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent jaune soleil sur les badges. Alternez des sections vert nuit et blanc pour rythmer la page ; le jaune soleil fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 17.4:1, bouton 11.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F1F8F4;
  --texte: #031F11;
  --texte-doux: #4A6857;
  --section: #002F1A;
  --sur-section: #FFFFFF;
  --bouton: #7E0007;
  --sur-bouton: #FFFFFF;
  --accent: #D5C330;
  --sur-accent: #031F11;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LANG-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #031F11, texte secondaire #4A6857. Sections alternées #002F1A (texte #FFFFFF). Cartes #F1F8F4. Boutons #7E0007 (texte #FFFFFF). Accent #D5C330 en petites touches (4 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## LANG-02 · Turquoise & Jaune pâle

*Fond coloré · Chaleureuse* — Un grand aplat turquoise : la marque est reconnaissable de loin. Le jaune pâle calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#3199B4` | Turquoise | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F0EDD2` | Jaune pâle | 20 % | bandeaux, sections alternées, pied de page | `#000C10` |
| Texte | `#000C10` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#F0EDD2` | Jaune pâle | 7 % | boutons d’action, une seule couleur pour tous | `#000C10` |
| Accent | `#CA4533` | Brique | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#EDFBFF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#16282D` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Le turquoise en fond du haut de page, puis alternez avec des sections jaune pâle. Bouton jaune pâle, et le brique une seule fois par écran. Placez le jaune pâle derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 16.7:1.

```css
:root {
  --fond: #3199B4;
  --surface: #EDFBFF;
  --texte: #000C10;
  --texte-doux: #16282D;
  --section: #F0EDD2;
  --sur-section: #000C10;
  --bouton: #F0EDD2;
  --sur-bouton: #000C10;
  --accent: #CA4533;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LANG-02, sans autre couleur ni dégradé. Fond #3199B4, texte #000C10, texte secondaire #16282D. Sections alternées #F0EDD2 (texte #000C10). Cartes #EDFBFF. Boutons #F0EDD2 (texte #000C10). Accent #CA4533 en petites touches (5 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## LANG-03 · Vert nuit & Rouge carmin

*Fond profond · Audacieuse* — Le vert nuit profond crée une ambiance feutrée ; le cannelle du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002310` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#AF101B` | Rouge carmin | 20 % | bandeaux, sections alternées, pied de page | `#E8F4EC` |
| Texte | `#E8F4EC` | Vert pâle | 12 % | titres et paragraphes |  |
| Bouton | `#864A44` | Cannelle | 8 % | boutons d’action, une seule couleur pour tous | `#E8F4EC` |
| Accent | `#F0CA00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002310` |
| Surface | `#193825` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#97A29A` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond vert nuit partout, sections rouge carmin pour les témoignages ou les prix. Le bouton cannelle est la seule zone claire et vive. Osez le titre géant en haut de page et un seul bouton cannelle par écran.

**Lisibilité vérifiée** : texte/fond 14.9:1, bouton 6.0:1.

```css
:root {
  --fond: #002310;
  --surface: #193825;
  --texte: #E8F4EC;
  --texte-doux: #97A29A;
  --section: #AF101B;
  --sur-section: #E8F4EC;
  --bouton: #864A44;
  --sur-bouton: #E8F4EC;
  --accent: #F0CA00;
  --sur-accent: #002310;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LANG-03, sans autre couleur ni dégradé. Fond #002310, texte #E8F4EC, texte secondaire #97A29A. Sections alternées #AF101B (texte #E8F4EC). Cartes #193825. Boutons #864A44 (texte #E8F4EC). Accent #F0CA00 en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## LANG-04 · Grenat & Vert palmier

*Fond blanc · Solaire* — Le blanc laisse toute la place au vert palmier : affirmé sans être bruyant, avec un bouton grenat qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#007038` | Vert palmier | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#08160C` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#921023` | Grenat | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F9C900` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#08160C` |
| Surface | `#EEF8F0` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4F5F53` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert palmier en haut ou au milieu de page (et en pied de page). Bouton grenat, accent jaune soleil sur les badges. Alternez des sections vert palmier et blanc pour rythmer la page ; le jaune soleil fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 18.6:1, bouton 9.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF8F0;
  --texte: #08160C;
  --texte-doux: #4F5F53;
  --section: #007038;
  --sur-section: #FFFFFF;
  --bouton: #921023;
  --sur-bouton: #FFFFFF;
  --accent: #F9C900;
  --sur-accent: #08160C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LANG-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #08160C, texte secondaire #4F5F53. Sections alternées #007038 (texte #FFFFFF). Cartes #EEF8F0. Boutons #921023 (texte #FFFFFF). Accent #F9C900 en petites touches (4 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## LANG-05 · Vert nuit & Rouge carmin II

*Fond profond · Chaleureuse* — Le vert nuit profond crée une ambiance feutrée ; le jaune soleil du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002517` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#A52C1C` | Rouge carmin | 20 % | bandeaux, sections alternées, pied de page | `#E6FCF1` |
| Texte | `#E6FCF1` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#D7C412` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#002517` |
| Accent | `#C3B200` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002517` |
| Surface | `#1D3C2F` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#94A89E` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Fond vert nuit partout, sections rouge carmin pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Placez le rouge carmin derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 15.3:1, bouton 9.2:1.

```css
:root {
  --fond: #002517;
  --surface: #1D3C2F;
  --texte: #E6FCF1;
  --texte-doux: #94A89E;
  --section: #A52C1C;
  --sur-section: #E6FCF1;
  --bouton: #D7C412;
  --sur-bouton: #002517;
  --accent: #C3B200;
  --sur-accent: #002517;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LANG-05, sans autre couleur ni dégradé. Fond #002517, texte #E6FCF1, texte secondaire #94A89E. Sections alternées #A52C1C (texte #E6FCF1). Cartes #1D3C2F. Boutons #D7C412 (texte #002517). Accent #C3B200 en petites touches (5 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## LANG-06 · Karité & Vert palmier

*Fond teinté · Audacieuse* — Un fond karité, doux mais coloré, porte un texte vert nuit très lisible ; le vert palmier s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F3D8B3` | Karité | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#007948` | Vert palmier | 25 % | bandeaux, sections alternées, pied de page | `#ECFAF0` |
| Texte | `#002311` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#004929` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#ECFAF0` |
| Accent | `#D8C300` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002311` |
| Surface | `#FBF4EB` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3E614C` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Gardez le karité comme fond général, une section sur deux en vert palmier. Le bouton vert bouteille doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton vert bouteille par écran.

**Lisibilité vérifiée** : texte/fond 12.2:1, bouton 9.8:1.

```css
:root {
  --fond: #F3D8B3;
  --surface: #FBF4EB;
  --texte: #002311;
  --texte-doux: #3E614C;
  --section: #007948;
  --sur-section: #ECFAF0;
  --bouton: #004929;
  --sur-bouton: #ECFAF0;
  --accent: #D8C300;
  --sur-accent: #002311;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LANG-06, sans autre couleur ni dégradé. Fond #F3D8B3, texte #002311, texte secondaire #3E614C. Sections alternées #007948 (texte #ECFAF0). Cartes #FBF4EB. Boutons #004929 (texte #ECFAF0). Accent #D8C300 en petites touches (5 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## LANG-07 · Karité & Rouge carmin

*Fond teinté · Solaire* — Le karité donne à la page une douceur colorée : elle respire, et le rouge carmin donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F1D6A3` | Karité | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#B10023` | Rouge carmin | 25 % | bandeaux, sections alternées, pied de page | `#F9EFDE` |
| Texte | `#002027` | Pétrole nuit | 13 % | titres et paragraphes |  |
| Bouton | `#6D0012` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#F9EFDE` |
| Accent | `#CDB200` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002027` |
| Surface | `#FAF4E7` | Crème | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3D5D65` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Gardez le karité comme fond général, une section sur deux en rouge carmin. Le bouton bordeaux doit être le seul élément de sa couleur. Alternez des sections rouge carmin et karité pour rythmer la page ; le moutarde fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 12.0:1, bouton 11.1:1.

```css
:root {
  --fond: #F1D6A3;
  --surface: #FAF4E7;
  --texte: #002027;
  --texte-doux: #3D5D65;
  --section: #B10023;
  --sur-section: #F9EFDE;
  --bouton: #6D0012;
  --sur-bouton: #F9EFDE;
  --accent: #CDB200;
  --sur-accent: #002027;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LANG-07, sans autre couleur ni dégradé. Fond #F1D6A3, texte #002027, texte secondaire #3D5D65. Sections alternées #B10023 (texte #F9EFDE). Cartes #FAF4E7. Boutons #6D0012 (texte #F9EFDE). Accent #CDB200 en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## LANG-08 · Aqua & Mandarine

*Fond coloré · Chaleureuse · Hors des sentiers (audacieuse)* — Un grand aplat aqua : la marque est reconnaissable de loin. Le mandarine calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#6BD7D2` | Aqua | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E28840` | Mandarine | 20 % | bandeaux, sections alternées, pied de page | `#00211F` |
| Texte | `#00211F` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#6C264C` | Bissap | 7 % | boutons d’action, une seule couleur pour tous | `#F8F4E6` |
| Accent | `#BE4C89` | Fuchsia | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#E6F9F8` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#365754` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : L’aqua en fond du haut de page, puis alternez avec des sections mandarine. Bouton bissap, et le fuchsia une seule fois par écran. Placez le mandarine derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 9.9:1, bouton 9.4:1.

```css
:root {
  --fond: #6BD7D2;
  --surface: #E6F9F8;
  --texte: #00211F;
  --texte-doux: #365754;
  --section: #E28840;
  --sur-section: #00211F;
  --bouton: #6C264C;
  --sur-bouton: #F8F4E6;
  --accent: #BE4C89;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LANG-08, sans autre couleur ni dégradé. Fond #6BD7D2, texte #00211F, texte secondaire #365754. Sections alternées #E28840 (texte #00211F). Cartes #E6F9F8. Boutons #6C264C (texte #F8F4E6). Accent #BE4C89 en petites touches (5 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## LANG-09 · Ocre & Bleu pétrole II

*Fond blanc · Audacieuse · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au bleu pétrole : affirmé sans être bruyant, avec un bouton ocre qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#006358` | Bleu pétrole | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#072420` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#D6812E` | Ocre | 6 % | boutons d’action, une seule couleur pour tous | `#072420` |
| Accent | `#FFAFE5` | Rose poudré | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#072420` |
| Surface | `#F0F8F6` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4E6B66` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu pétrole en haut ou au milieu de page (et en pied de page). Bouton ocre, accent rose poudré sur les badges. Osez le titre géant en haut de page et un seul bouton ocre par écran.

**Lisibilité vérifiée** : texte/fond 16.4:1, bouton 5.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F8F6;
  --texte: #072420;
  --texte-doux: #4E6B66;
  --section: #006358;
  --sur-section: #FFFFFF;
  --bouton: #D6812E;
  --sur-bouton: #072420;
  --accent: #FFAFE5;
  --sur-accent: #072420;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LANG-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #072420, texte secondaire #4E6B66. Sections alternées #006358 (texte #FFFFFF). Cartes #F0F8F6. Boutons #D6812E (texte #072420). Accent #FFAFE5 en petites touches (4 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## LANG-10 · Mûre & Rose néon

*Fond blanc · Solaire · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au rose néon : affirmé sans être bruyant, avec un bouton mûre qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F665D3` | Rose néon | 28 % | bandeaux, sections alternées, pied de page | `#1F0C1A` |
| Texte | `#1F0C1A` | Prune nuit | 12 % | titres et paragraphes |  |
| Bouton | `#7E356C` | Mûre | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#E2BD32` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1F0C1A` |
| Surface | `#FCF4F9` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6B5364` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau rose néon en haut ou au milieu de page (et en pied de page). Bouton mûre, accent jaune soleil sur les badges. Alternez des sections rose néon et blanc pour rythmer la page ; le jaune soleil fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 18.7:1, bouton 8.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF4F9;
  --texte: #1F0C1A;
  --texte-doux: #6B5364;
  --section: #F665D3;
  --sur-section: #1F0C1A;
  --bouton: #7E356C;
  --sur-bouton: #FFFFFF;
  --accent: #E2BD32;
  --sur-accent: #1F0C1A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LANG-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1F0C1A, texte secondaire #6B5364. Sections alternées #F665D3 (texte #1F0C1A). Cartes #FCF4F9. Boutons #7E356C (texte #FFFFFF). Accent #E2BD32 en petites touches (4 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).
