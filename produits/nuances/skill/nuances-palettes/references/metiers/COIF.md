# Coiffure & barbier (COIF) · famille Mode, beauté & lifestyle

Idéal pour : salons de coiffure, barbiers, perruques.

Duos de polices conseillés : TERRAIN (Dela Gothic One + Space Grotesk), ECRIN (Gilda Display + Mulish), DEFILE (Syne + Epilogue).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| COIF-01 | Acajou & Chocolat II | Fond blanc | Premium | `#FFFFFF` / `#5D2418` / `#813B2B` |
| COIF-02 | Bordeaux & Sable | Fond profond | Minimaliste | `#5D1000` / `#EFD9C0` / `#E0C170` |
| COIF-03 | Bleu marine & Terracotta | Fond blanc | Audacieuse | `#FFFFFF` / `#DB563D` / `#003E55` |
| COIF-04 | Cacao & Bleu horizon | Fond profond | Premium | `#470B00` / `#61B7DE` / `#FDCA60` |
| COIF-05 | Bleu glacier & Saumon | Fond teinté | Minimaliste | `#B7E3F6` / `#E39268` / `#004154` |
| COIF-06 | Eucalyptus & Cacao | Fond coloré | Audacieuse | `#3592B5` / `#4D0009` / `#000000` |
| COIF-07 | Bleu ciel & Chocolat II | Fond coloré | Premium | `#59BBF3` / `#592521` / `#592521` |
| COIF-08 | Rose pâle & Lilas | Fond teinté | Minimaliste · audacieuse | `#F3D3E9` / `#D694C5` / `#7E2D1B` |
| COIF-09 | Corail & Orchidée | Fond blanc | Audacieuse · audacieuse | `#FFFFFF` / `#C55AAD` / `#ED8261` |
| COIF-10 | Bordeaux & Prune | Fond blanc | Premium · audacieuse | `#FFFFFF` / `#4B2B42` / `#701B09` |

## COIF-01 · Acajou & Chocolat II

*Fond blanc · Premium* — Le blanc laisse toute la place au chocolat : affirmé sans être bruyant, avec un bouton acajou qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#5D2418` | Chocolat | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#23110D` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#813B2B` | Acajou | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC55B` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#23110D` |
| Surface | `#FFF2EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6F5853` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau chocolat en haut ou au milieu de page (et en pied de page). Bouton acajou, accent jaune soleil sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 18.1:1, bouton 8.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF2EF;
  --texte: #23110D;
  --texte-doux: #6F5853;
  --section: #5D2418;
  --sur-section: #FFFFFF;
  --bouton: #813B2B;
  --sur-bouton: #FFFFFF;
  --accent: #FFC55B;
  --sur-accent: #23110D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COIF-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #23110D, texte secondaire #6F5853. Sections alternées #5D2418 (texte #FFFFFF). Cartes #FFF2EF. Boutons #813B2B (texte #FFFFFF). Accent #FFC55B en petites touches (4 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## COIF-02 · Bordeaux & Sable

*Fond profond · Minimaliste* — Un fond bordeaux qui reste coloré, jamais noir : élégant, avec un sable qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#5D1000` | Bordeaux | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#EFD9C0` | Sable | 20 % | bandeaux, sections alternées, pied de page | `#5D1000` |
| Texte | `#FDF4E9` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#E0C170` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#5D1000` |
| Accent | `#FDC919` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#5D1000` |
| Surface | `#783323` | Acajou | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B2AA9F` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Fond bordeaux partout, sections sable pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 12.5:1, bouton 7.8:1.

```css
:root {
  --fond: #5D1000;
  --surface: #783323;
  --texte: #FDF4E9;
  --texte-doux: #B2AA9F;
  --section: #EFD9C0;
  --sur-section: #5D1000;
  --bouton: #E0C170;
  --sur-bouton: #5D1000;
  --accent: #FDC919;
  --sur-accent: #5D1000;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COIF-02, sans autre couleur ni dégradé. Fond #5D1000, texte #FDF4E9, texte secondaire #B2AA9F. Sections alternées #EFD9C0 (texte #5D1000). Cartes #783323. Boutons #E0C170 (texte #5D1000). Accent #FDC919 en petites touches (5 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## COIF-03 · Bleu marine & Terracotta

*Fond blanc · Audacieuse* — Le blanc laisse toute la place au terracotta : affirmé sans être bruyant, avec un bouton bleu marine qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#DB563D` | Terracotta | 28 % | bandeaux, sections alternées, pied de page | `#15120F` |
| Texte | `#2C140F` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#003E55` | Bleu marine | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F9C300` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2C140F` |
| Surface | `#FEF1EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#785A53` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau terracotta en haut ou au milieu de page (et en pied de page). Bouton bleu marine, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton bleu marine par écran.

**Lisibilité vérifiée** : texte/fond 17.3:1, bouton 11.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF1EE;
  --texte: #2C140F;
  --texte-doux: #785A53;
  --section: #DB563D;
  --sur-section: #15120F;
  --bouton: #003E55;
  --sur-bouton: #FFFFFF;
  --accent: #F9C300;
  --sur-accent: #2C140F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COIF-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2C140F, texte secondaire #785A53. Sections alternées #DB563D (texte #15120F). Cartes #FEF1EE. Boutons #003E55 (texte #FFFFFF). Accent #F9C300 en petites touches (4 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.

## COIF-04 · Cacao & Bleu horizon

*Fond profond · Premium* — Le cacao profond crée une ambiance feutrée ; le jaune soleil du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#470B00` | Cacao | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#61B7DE` | Bleu horizon | 20 % | bandeaux, sections alternées, pied de page | `#470B00` |
| Texte | `#FAF1E8` | Albâtre | 12 % | titres et paragraphes |  |
| Bouton | `#FDCA60` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#470B00` |
| Accent | `#FBC13A` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#470B00` |
| Surface | `#5C2619` | Chocolat | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AAA29A` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond cacao partout, sections bleu horizon pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 14.3:1, bouton 10.5:1.

```css
:root {
  --fond: #470B00;
  --surface: #5C2619;
  --texte: #FAF1E8;
  --texte-doux: #AAA29A;
  --section: #61B7DE;
  --sur-section: #470B00;
  --bouton: #FDCA60;
  --sur-bouton: #470B00;
  --accent: #FBC13A;
  --sur-accent: #470B00;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COIF-04, sans autre couleur ni dégradé. Fond #470B00, texte #FAF1E8, texte secondaire #AAA29A. Sections alternées #61B7DE (texte #470B00). Cartes #5C2619. Boutons #FDCA60 (texte #470B00). Accent #FBC13A en petites touches (5 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## COIF-05 · Bleu glacier & Saumon

*Fond teinté · Minimaliste* — Fond bleu glacier pour la lecture, aplats saumon pour les moments forts, jaune soleil pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#B7E3F6` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E39268` | Saumon | 25 % | bandeaux, sections alternées, pied de page | `#001E29` |
| Texte | `#001E29` | Pétrole nuit | 13 % | titres et paragraphes |  |
| Bouton | `#004154` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#FBEEE7` |
| Accent | `#E9BC00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001E29` |
| Surface | `#ECF7FC` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3D5B68` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en saumon. Le bouton vert sapin doit être le seul élément de sa couleur. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 12.6:1, bouton 9.8:1.

```css
:root {
  --fond: #B7E3F6;
  --surface: #ECF7FC;
  --texte: #001E29;
  --texte-doux: #3D5B68;
  --section: #E39268;
  --sur-section: #001E29;
  --bouton: #004154;
  --sur-bouton: #FBEEE7;
  --accent: #E9BC00;
  --sur-accent: #001E29;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COIF-05, sans autre couleur ni dégradé. Fond #B7E3F6, texte #001E29, texte secondaire #3D5B68. Sections alternées #E39268 (texte #001E29). Cartes #ECF7FC. Boutons #004154 (texte #FBEEE7). Accent #E9BC00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## COIF-06 · Eucalyptus & Cacao

*Fond coloré · Audacieuse* — L’eucalyptus occupe l’espace comme une affiche ; le jaune soleil n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#3592B5` | Eucalyptus | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#4D0009` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#E7F8FF` |
| Texte | `#000000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000000` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#E7F8FF` |
| Accent | `#FFC74A` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000000` |
| Surface | `#EBF9FF` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1A1A1A` | Brun nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : L’eucalyptus en fond du haut de page, puis alternez avec des sections cacao. Bouton ébène, et le jaune soleil une seule fois par écran. Osez le titre géant en haut de page et un seul bouton ébène par écran.

**Lisibilité vérifiée** : texte/fond 5.9:1, bouton 19.3:1.

```css
:root {
  --fond: #3592B5;
  --surface: #EBF9FF;
  --texte: #000000;
  --texte-doux: #1A1A1A;
  --section: #4D0009;
  --sur-section: #E7F8FF;
  --bouton: #000000;
  --sur-bouton: #E7F8FF;
  --accent: #FFC74A;
  --sur-accent: #000000;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COIF-06, sans autre couleur ni dégradé. Fond #3592B5, texte #000000, texte secondaire #1A1A1A. Sections alternées #4D0009 (texte #E7F8FF). Cartes #EBF9FF. Boutons #000000 (texte #E7F8FF). Accent #FFC74A en petites touches (5 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## COIF-07 · Bleu ciel & Chocolat II

*Fond coloré · Premium* — Un grand aplat bleu ciel : la marque est reconnaissable de loin. Le chocolat calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#59BBF3` | Bleu ciel | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#592521` | Chocolat | 20 % | bandeaux, sections alternées, pied de page | `#EEF8FF` |
| Texte | `#001A29` | Bleu abysse | 13 % | titres et paragraphes |  |
| Bouton | `#592521` | Chocolat | 7 % | boutons d’action, une seule couleur pour tous | `#EEF8FF` |
| Accent | `#E7BE2D` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001A29` |
| Surface | `#EBF7FF` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#2A4657` | Vert bouteille | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : Le bleu ciel en fond du haut de page, puis alternez avec des sections chocolat. Bouton chocolat, et le jaune soleil une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 8.3:1, bouton 11.4:1.

```css
:root {
  --fond: #59BBF3;
  --surface: #EBF7FF;
  --texte: #001A29;
  --texte-doux: #2A4657;
  --section: #592521;
  --sur-section: #EEF8FF;
  --bouton: #592521;
  --sur-bouton: #EEF8FF;
  --accent: #E7BE2D;
  --sur-accent: #001A29;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COIF-07, sans autre couleur ni dégradé. Fond #59BBF3, texte #001A29, texte secondaire #2A4657. Sections alternées #592521 (texte #EEF8FF). Cartes #EBF7FF. Boutons #592521 (texte #EEF8FF). Accent #E7BE2D en petites touches (5 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.

## COIF-08 · Rose pâle & Lilas

*Fond teinté · Minimaliste · Hors des sentiers (audacieuse)* — Fond rose pâle pour la lecture, aplats lilas pour les moments forts, sarcelle pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F3D3E9` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D694C5` | Lilas | 25 % | bandeaux, sections alternées, pied de page | `#281724` |
| Texte | `#281724` | Prune nuit | 13 % | titres et paragraphes |  |
| Bouton | `#7E2D1B` | Acajou | 7 % | boutons d’action, une seule couleur pour tous | `#F9EEE2` |
| Accent | `#008BBA` | Sarcelle | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#FBF3F8` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#675262` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en lilas. Le bouton acajou doit être le seul élément de sa couleur. Une seule couleur vive suffit : le sarcelle devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 12.4:1, bouton 8.1:1.

```css
:root {
  --fond: #F3D3E9;
  --surface: #FBF3F8;
  --texte: #281724;
  --texte-doux: #675262;
  --section: #D694C5;
  --sur-section: #281724;
  --bouton: #7E2D1B;
  --sur-bouton: #F9EEE2;
  --accent: #008BBA;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COIF-08, sans autre couleur ni dégradé. Fond #F3D3E9, texte #281724, texte secondaire #675262. Sections alternées #D694C5 (texte #281724). Cartes #FBF3F8. Boutons #7E2D1B (texte #F9EEE2). Accent #008BBA en petites touches (5 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## COIF-09 · Corail & Orchidée

*Fond blanc · Audacieuse · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au orchidée : affirmé sans être bruyant, avec un bouton corail qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C55AAD` | Orchidée | 28 % | bandeaux, sections alternées, pied de page | `#210E1C` |
| Texte | `#210E1C` | Prune nuit | 12 % | titres et paragraphes |  |
| Bouton | `#ED8261` | Corail | 6 % | boutons d’action, une seule couleur pour tous | `#210E1C` |
| Accent | `#0076A5` | Bleu canard | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#F9F2F7` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6D5565` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau orchidée en haut ou au milieu de page (et en pied de page). Bouton corail, accent bleu canard sur les badges. Osez le titre géant en haut de page et un seul bouton corail par écran.

**Lisibilité vérifiée** : texte/fond 18.4:1, bouton 7.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F9F2F7;
  --texte: #210E1C;
  --texte-doux: #6D5565;
  --section: #C55AAD;
  --sur-section: #210E1C;
  --bouton: #ED8261;
  --sur-bouton: #210E1C;
  --accent: #0076A5;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COIF-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #210E1C, texte secondaire #6D5565. Sections alternées #C55AAD (texte #210E1C). Cartes #F9F2F7. Boutons #ED8261 (texte #210E1C). Accent #0076A5 en petites touches (4 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## COIF-10 · Bordeaux & Prune

*Fond blanc · Premium · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au prune : affirmé sans être bruyant, avec un bouton bordeaux qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#4B2B42` | Prune | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#1E0818` | Prune nuit | 12 % | titres et paragraphes |  |
| Bouton | `#701B09` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#007EB5` | Bleu canard | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#FAF2F7` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6C5062` | Mûre | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau prune en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent bleu canard sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 19.0:1, bouton 11.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FAF2F7;
  --texte: #1E0818;
  --texte-doux: #6C5062;
  --section: #4B2B42;
  --sur-section: #FFFFFF;
  --bouton: #701B09;
  --sur-bouton: #FFFFFF;
  --accent: #007EB5;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COIF-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1E0818, texte secondaire #6C5062. Sections alternées #4B2B42 (texte #FFFFFF). Cartes #FAF2F7. Boutons #701B09 (texte #FFFFFF). Accent #007EB5 en petites touches (4 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.
