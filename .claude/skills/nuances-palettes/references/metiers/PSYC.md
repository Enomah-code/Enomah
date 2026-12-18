# Psychologie & santé mentale (PSYC) · famille Santé & bien-être

Idéal pour : psychologues, thérapeutes, coachs bien-être.

Duos de polices conseillés : SEVE (Fraunces + Figtree), SOIN (Lexend + Lexend), GAZETTE (Newsreader + Newsreader).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| PSYC-01 | Vert forêt & Vert palmier | Fond blanc | Douce | `#FFFFFF` / `#486F08` / `#344F11` |
| PSYC-02 | Ébène & Vert sapin II | Fond blanc | Nature | `#FFFFFF` / `#243C0D` / `#0B1503` |
| PSYC-03 | Olive nuit & Vert pomme | Fond blanc | Chaleureuse | `#FFFFFF` / `#7DBE08` / `#152303` |
| PSYC-04 | Sable & Vert sauge | Fond teinté | Douce | `#E5DBC1` / `#94B766` / `#405521` |
| PSYC-05 | Vert moringa & Lin | Fond coloré | Nature | `#669C43` / `#F1E2C0` / `#602017` |
| PSYC-06 | Vert sapin & Mandarine III | Fond blanc | Douce | `#FFFFFF` / `#E88451` / `#003A1C` |
| PSYC-07 | Vert sapin & Karité | Fond profond | Douce | `#243A08` / `#EED5B1` / `#E79681` |
| PSYC-08 | Corail & Vert pâle | Fond coloré | Nature · audacieuse | `#E27158` / `#DAEDE3` / `#00454A` |
| PSYC-09 | Vert d'eau & Brique | Fond teinté | Nature · audacieuse | `#C3EDD5` / `#A95345` / `#691910` |
| PSYC-10 | Vert sapin & Vieux rose | Fond profond | Douce · audacieuse | `#043A30` / `#D58E75` / `#C0D78E` |

## PSYC-01 · Vert forêt & Vert palmier

*Fond blanc · Douce* — Blanc pour lire, vert palmier pour marquer, orange brûlé pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#486F08` | Vert palmier | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0E1C00` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#344F11` | Vert forêt | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#CD432E` | Orange brûlé | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#F3F7F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#546544` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert palmier en haut ou au milieu de page (et en pied de page). Bouton vert forêt, accent orange brûlé sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 17.7:1, bouton 9.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F3F7F0;
  --texte: #0E1C00;
  --texte-doux: #546544;
  --section: #486F08;
  --sur-section: #FFFFFF;
  --bouton: #344F11;
  --sur-bouton: #FFFFFF;
  --accent: #CD432E;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PSYC-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0E1C00, texte secondaire #546544. Sections alternées #486F08 (texte #FFFFFF). Cartes #F3F7F0. Boutons #344F11 (texte #FFFFFF). Accent #CD432E en petites touches (4 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## PSYC-02 · Ébène & Vert sapin II

*Fond blanc · Nature* — Le blanc laisse toute la place au vert sapin : affirmé sans être bruyant, avec un bouton ébène qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#243C0D` | Vert sapin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0B1503` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#0B1503` | Ébène | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#C94330` | Brique | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#F4F8F2` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#525F48` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sapin en haut ou au milieu de page (et en pied de page). Bouton ébène, accent brique sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 18.7:1, bouton 18.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F4F8F2;
  --texte: #0B1503;
  --texte-doux: #525F48;
  --section: #243C0D;
  --sur-section: #FFFFFF;
  --bouton: #0B1503;
  --sur-bouton: #FFFFFF;
  --accent: #C94330;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PSYC-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0B1503, texte secondaire #525F48. Sections alternées #243C0D (texte #FFFFFF). Cartes #F4F8F2. Boutons #0B1503 (texte #FFFFFF). Accent #C94330 en petites touches (4 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## PSYC-03 · Olive nuit & Vert pomme

*Fond blanc · Chaleureuse* — Un fond blanc net pour lire, et un grand aplat vert pomme qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7DBE08` | Vert pomme | 28 % | bandeaux, sections alternées, pied de page | `#152303` |
| Texte | `#152303` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#152303` | Olive nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFA384` | Saumon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#152303` |
| Surface | `#F3F7EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#596B48` | Vert olive | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert pomme en haut ou au milieu de page (et en pied de page). Bouton olive nuit, accent saumon sur les badges. Placez le vert pomme derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 16.5:1, bouton 16.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F3F7EF;
  --texte: #152303;
  --texte-doux: #596B48;
  --section: #7DBE08;
  --sur-section: #152303;
  --bouton: #152303;
  --sur-bouton: #FFFFFF;
  --accent: #FFA384;
  --sur-accent: #152303;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PSYC-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #152303, texte secondaire #596B48. Sections alternées #7DBE08 (texte #152303). Cartes #F3F7EF. Boutons #152303 (texte #FFFFFF). Accent #FFA384 en petites touches (4 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## PSYC-04 · Sable & Vert sauge

*Fond teinté · Douce* — Fond sable pour la lecture, aplats vert sauge pour les moments forts, saumon pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E5DBC1` | Sable | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#94B766` | Vert sauge | 25 % | bandeaux, sections alternées, pied de page | `#1A230E` |
| Texte | `#1A230E` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#405521` | Vert forêt | 7 % | boutons d’action, une seule couleur pour tous | `#EFF9E4` |
| Accent | `#FF8D64` | Saumon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1A230E` |
| Surface | `#F9F6F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#545F47` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Gardez le sable comme fond général, une section sur deux en vert sauge. Le bouton vert forêt doit être le seul élément de sa couleur. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 11.8:1, bouton 7.6:1.

```css
:root {
  --fond: #E5DBC1;
  --surface: #F9F6F0;
  --texte: #1A230E;
  --texte-doux: #545F47;
  --section: #94B766;
  --sur-section: #1A230E;
  --bouton: #405521;
  --sur-bouton: #EFF9E4;
  --accent: #FF8D64;
  --sur-accent: #1A230E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PSYC-04, sans autre couleur ni dégradé. Fond #E5DBC1, texte #1A230E, texte secondaire #545F47. Sections alternées #94B766 (texte #1A230E). Cartes #F9F6F0. Boutons #405521 (texte #EFF9E4). Accent #FF8D64 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## PSYC-05 · Vert moringa & Lin

*Fond coloré · Nature* — Un grand aplat vert moringa : la marque est reconnaissable de loin. Le lin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#669C43` | Vert moringa | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F1E2C0` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#030D00` |
| Texte | `#030D00` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#602017` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#FBF3DF` |
| Accent | `#D73822` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#F2FBEE` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1C2A15` | Vert nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Le vert moringa en fond du haut de page, puis alternez avec des sections lin. Bouton bordeaux, et le rouge vif une seule fois par écran. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 11.1:1.

```css
:root {
  --fond: #669C43;
  --surface: #F2FBEE;
  --texte: #030D00;
  --texte-doux: #1C2A15;
  --section: #F1E2C0;
  --sur-section: #030D00;
  --bouton: #602017;
  --sur-bouton: #FBF3DF;
  --accent: #D73822;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PSYC-05, sans autre couleur ni dégradé. Fond #669C43, texte #030D00, texte secondaire #1C2A15. Sections alternées #F1E2C0 (texte #030D00). Cartes #F2FBEE. Boutons #602017 (texte #FBF3DF). Accent #D73822 en petites touches (5 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## PSYC-06 · Vert sapin & Mandarine III

*Fond blanc · Douce* — Blanc pour lire, mandarine pour marquer, bleu canard pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E88451` | Mandarine | 28 % | bandeaux, sections alternées, pied de page | `#291810` |
| Texte | `#291810` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#003A1C` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#0079BC` | Bleu canard | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#FEF3EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#735E54` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau mandarine en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent bleu canard sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 17.0:1, bouton 12.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF3EE;
  --texte: #291810;
  --texte-doux: #735E54;
  --section: #E88451;
  --sur-section: #291810;
  --bouton: #003A1C;
  --sur-bouton: #FFFFFF;
  --accent: #0079BC;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PSYC-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #291810, texte secondaire #735E54. Sections alternées #E88451 (texte #291810). Cartes #FEF3EE. Boutons #003A1C (texte #FFFFFF). Accent #0079BC en petites touches (4 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## PSYC-07 · Vert sapin & Karité

*Fond profond · Douce* — Le vert sapin pose une atmosphère de soirée ; le texte crème reste confortable et le terracotta signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#243A08` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#EED5B1` | Karité | 20 % | bandeaux, sections alternées, pied de page | `#243A08` |
| Texte | `#FFF3E1` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#E79681` | Saumon | 8 % | boutons d’action, une seule couleur pour tous | `#243A08` |
| Accent | `#E16243` | Terracotta | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#3C5127` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B5A999` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Fond vert sapin partout, sections karité pour les témoignages ou les prix. Le bouton saumon est la seule zone claire et vive. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 11.4:1, bouton 5.4:1.

```css
:root {
  --fond: #243A08;
  --surface: #3C5127;
  --texte: #FFF3E1;
  --texte-doux: #B5A999;
  --section: #EED5B1;
  --sur-section: #243A08;
  --bouton: #E79681;
  --sur-bouton: #243A08;
  --accent: #E16243;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PSYC-07, sans autre couleur ni dégradé. Fond #243A08, texte #FFF3E1, texte secondaire #B5A999. Sections alternées #EED5B1 (texte #243A08). Cartes #3C5127. Boutons #E79681 (texte #243A08). Accent #E16243 en petites touches (5 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## PSYC-08 · Corail & Vert pâle

*Fond coloré · Nature · Hors des sentiers (audacieuse)* — Le corail occupe l’espace comme une affiche ; le turquoise n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E27158` | Corail | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#DAEDE3` | Vert pâle | 20 % | bandeaux, sections alternées, pied de page | `#250602` |
| Texte | `#250602` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#00454A` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#FEEDDD` |
| Accent | `#00A2AE` | Turquoise | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#250602` |
| Surface | `#FFF5F2` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#411F17` | Cacao | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Le corail en fond du haut de page, puis alternez avec des sections vert pâle. Bouton vert bouteille, et le turquoise une seule fois par écran. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 6.1:1, bouton 9.4:1.

```css
:root {
  --fond: #E27158;
  --surface: #FFF5F2;
  --texte: #250602;
  --texte-doux: #411F17;
  --section: #DAEDE3;
  --sur-section: #250602;
  --bouton: #00454A;
  --sur-bouton: #FEEDDD;
  --accent: #00A2AE;
  --sur-accent: #250602;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PSYC-08, sans autre couleur ni dégradé. Fond #E27158, texte #250602, texte secondaire #411F17. Sections alternées #DAEDE3 (texte #250602). Cartes #FFF5F2. Boutons #00454A (texte #FEEDDD). Accent #00A2AE en petites touches (5 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## PSYC-09 · Vert d'eau & Brique

*Fond teinté · Nature · Hors des sentiers (audacieuse)* — Le vert d’eau donne à la page une douceur colorée : elle respire, et le brique donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C3EDD5` | Vert d'eau | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#A95345` | Brique | 25 % | bandeaux, sections alternées, pied de page | `#FFF1EE` |
| Texte | `#011A0F` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#691910` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#FFF1EE` |
| Accent | `#00959B` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#011A0F` |
| Surface | `#ECF7F0` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3F5B4D` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Gardez le vert d’eau comme fond général, une section sur deux en brique. Le bouton bordeaux doit être le seul élément de sa couleur. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 14.2:1, bouton 10.9:1.

```css
:root {
  --fond: #C3EDD5;
  --surface: #ECF7F0;
  --texte: #011A0F;
  --texte-doux: #3F5B4D;
  --section: #A95345;
  --sur-section: #FFF1EE;
  --bouton: #691910;
  --sur-bouton: #FFF1EE;
  --accent: #00959B;
  --sur-accent: #011A0F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PSYC-09, sans autre couleur ni dégradé. Fond #C3EDD5, texte #011A0F, texte secondaire #3F5B4D. Sections alternées #A95345 (texte #FFF1EE). Cartes #ECF7F0. Boutons #691910 (texte #FFF1EE). Accent #00959B en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## PSYC-10 · Vert sapin & Vieux rose

*Fond profond · Douce · Hors des sentiers (audacieuse)* — Le vert sapin profond crée une ambiance feutrée ; le vert amande du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#043A30` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D58E75` | Vieux rose | 20 % | bandeaux, sections alternées, pied de page | `#043A30` |
| Texte | `#FEF1E6` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#C0D78E` | Vert amande | 8 % | boutons d’action, une seule couleur pour tous | `#043A30` |
| Accent | `#849E3A` | Vert gazon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#2A544A` | Bleu pétrole | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B3A79D` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Fond vert sapin partout, sections vieux rose pour les témoignages ou les prix. Le bouton vert amande est la seule zone claire et vive. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 11.5:1, bouton 8.1:1.

```css
:root {
  --fond: #043A30;
  --surface: #2A544A;
  --texte: #FEF1E6;
  --texte-doux: #B3A79D;
  --section: #D58E75;
  --sur-section: #043A30;
  --bouton: #C0D78E;
  --sur-bouton: #043A30;
  --accent: #849E3A;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PSYC-10, sans autre couleur ni dégradé. Fond #043A30, texte #FEF1E6, texte secondaire #B3A79D. Sections alternées #D58E75 (texte #043A30). Cartes #2A544A. Boutons #C0D78E (texte #043A30). Accent #849E3A en petites touches (5 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).
