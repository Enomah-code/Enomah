# Cabinet d'avocats & notaires (JURI) · famille Finance, droit & conseil

Idéal pour : avocats, notaires, huissiers.

Duos de polices conseillés : TOGE (DM Serif Display + Libre Franklin), PARCHEMIN (Libre Caslon Display + Source Sans 3), GAZETTE (Newsreader + Newsreader).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| JURI-01 | Bleu glacier & Pervenche | Fond teinté | Premium | `#D4E7FF` / `#688DBA` / `#600017` |
| JURI-02 | Bordeaux & Bleu marine | Fond blanc | Sobre | `#FFFFFF` / `#1F3F5E` / `#5C1422` |
| JURI-03 | Pistache & Chocolat | Fond coloré | Minimaliste | `#92CAA3` / `#521618` / `#521618` |
| JURI-04 | Vert sapin & Vert palmier | Fond blanc | Premium | `#FFFFFF` / `#006346` / `#003C29` |
| JURI-05 | Bleu indigo & Bleu horizon | Fond blanc | Sobre | `#FFFFFF` / `#6A96C1` / `#004171` |
| JURI-06 | Bleu ciel & Chocolat | Fond coloré | Minimaliste | `#A6D1FF` / `#521520` / `#210409` |
| JURI-07 | Bordeaux & Bleu horizon | Fond blanc | Premium | `#FFFFFF` / `#7EB0D9` / `#541425` |
| JURI-08 | Olive nuit & Acajou | Fond profond | Minimaliste · audacieuse | `#1B2B0F` / `#7C3134` / `#EBC478` |
| JURI-09 | Olive nuit & Lin | Fond profond | Minimaliste · audacieuse | `#152100` / `#ECE0CB` / `#FCBB53` |
| JURI-10 | Vert amande & Vert sauge | Fond teinté | Premium · audacieuse | `#CFE6BB` / `#95B07B` / `#6A2A2E` |

## JURI-01 · Bleu glacier & Pervenche

*Fond teinté · Premium* — Un fond bleu glacier, doux mais coloré, porte un texte bordeaux nuit très lisible ; le pervenche s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#D4E7FF` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#688DBA` | Pervenche | 25 % | bandeaux, sections alternées, pied de page | `#2A0C0E` |
| Texte | `#2A0C0E` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#600017` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#EDF5FF` |
| Accent | `#FFC35E` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2A0C0E` |
| Surface | `#F2F7FD` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#704C4C` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en pervenche. Le bouton bordeaux doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 14.4:1, bouton 12.7:1.

```css
:root {
  --fond: #D4E7FF;
  --surface: #F2F7FD;
  --texte: #2A0C0E;
  --texte-doux: #704C4C;
  --section: #688DBA;
  --sur-section: #2A0C0E;
  --bouton: #600017;
  --sur-bouton: #EDF5FF;
  --accent: #FFC35E;
  --sur-accent: #2A0C0E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES JURI-01, sans autre couleur ni dégradé. Fond #D4E7FF, texte #2A0C0E, texte secondaire #704C4C. Sections alternées #688DBA (texte #2A0C0E). Cartes #F2F7FD. Boutons #600017 (texte #EDF5FF). Accent #FFC35E en petites touches (5 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## JURI-02 · Bordeaux & Bleu marine

*Fond blanc · Sobre* — Blanc pour lire, bleu marine pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#1F3F5E` | Bleu marine | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#00172E` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#5C1422` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFBC5E` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00172E` |
| Surface | `#EDF5FD` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#45607C` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo PARCHEMIN) : titres **Libre Caslon Display** 400, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu marine en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent jaune soleil sur les badges. La sobriété vient de la retenue : un seul aplat bleu marine par page suffit.

**Lisibilité vérifiée** : texte/fond 18.1:1, bouton 13.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EDF5FD;
  --texte: #00172E;
  --texte-doux: #45607C;
  --section: #1F3F5E;
  --sur-section: #FFFFFF;
  --bouton: #5C1422;
  --sur-bouton: #FFFFFF;
  --accent: #FFBC5E;
  --sur-accent: #00172E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES JURI-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #00172E, texte secondaire #45607C. Sections alternées #1F3F5E (texte #FFFFFF). Cartes #EDF5FD. Boutons #5C1422 (texte #FFFFFF). Accent #FFBC5E en petites touches (4 % de l’écran). Polices Google Fonts : titres Libre Caslon Display 400, texte Source Sans 3 400.

## JURI-03 · Pistache & Chocolat

*Fond coloré · Minimaliste* — Un grand aplat pistache : la marque est reconnaissable de loin. Le chocolat calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#92CAA3` | Pistache | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#521618` | Chocolat | 20 % | bandeaux, sections alternées, pied de page | `#FCEEDF` |
| Texte | `#102216` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#521618` | Chocolat | 7 % | boutons d’action, une seule couleur pour tous | `#FCEEDF` |
| Accent | `#F5BE00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#102216` |
| Surface | `#EEFCF2` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3C4F41` | Vert forêt | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Le pistache en fond du haut de page, puis alternez avec des sections chocolat. Bouton chocolat, et le jaune soleil une seule fois par écran. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 8.9:1, bouton 12.4:1.

```css
:root {
  --fond: #92CAA3;
  --surface: #EEFCF2;
  --texte: #102216;
  --texte-doux: #3C4F41;
  --section: #521618;
  --sur-section: #FCEEDF;
  --bouton: #521618;
  --sur-bouton: #FCEEDF;
  --accent: #F5BE00;
  --sur-accent: #102216;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES JURI-03, sans autre couleur ni dégradé. Fond #92CAA3, texte #102216, texte secondaire #3C4F41. Sections alternées #521618 (texte #FCEEDF). Cartes #EEFCF2. Boutons #521618 (texte #FCEEDF). Accent #F5BE00 en petites touches (5 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## JURI-04 · Vert sapin & Vert palmier

*Fond blanc · Premium* — Le blanc laisse toute la place au vert palmier : affirmé sans être bruyant, avec un bouton vert sapin qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#006346` | Vert palmier | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#14251E` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#003C29` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC44E` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#14251E` |
| Surface | `#EDF7F2` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#586B63` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert palmier en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent jaune soleil sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 16.0:1, bouton 12.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EDF7F2;
  --texte: #14251E;
  --texte-doux: #586B63;
  --section: #006346;
  --sur-section: #FFFFFF;
  --bouton: #003C29;
  --sur-bouton: #FFFFFF;
  --accent: #FFC44E;
  --sur-accent: #14251E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES JURI-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #14251E, texte secondaire #586B63. Sections alternées #006346 (texte #FFFFFF). Cartes #EDF7F2. Boutons #003C29 (texte #FFFFFF). Accent #FFC44E en petites touches (4 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## JURI-05 · Bleu indigo & Bleu horizon

*Fond blanc · Sobre* — Blanc pour lire, bleu horizon pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#6A96C1` | Bleu horizon | 28 % | bandeaux, sections alternées, pied de page | `#0D1F31` |
| Texte | `#0D1F31` | Encre | 12 % | titres et paragraphes |  |
| Bouton | `#004171` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FCC027` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0D1F31` |
| Surface | `#F0F6FC` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#52667C` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo PARCHEMIN) : titres **Libre Caslon Display** 400, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu horizon en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent jaune soleil sur les badges. La sobriété vient de la retenue : un seul aplat bleu horizon par page suffit.

**Lisibilité vérifiée** : texte/fond 16.7:1, bouton 10.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F6FC;
  --texte: #0D1F31;
  --texte-doux: #52667C;
  --section: #6A96C1;
  --sur-section: #0D1F31;
  --bouton: #004171;
  --sur-bouton: #FFFFFF;
  --accent: #FCC027;
  --sur-accent: #0D1F31;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES JURI-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0D1F31, texte secondaire #52667C. Sections alternées #6A96C1 (texte #0D1F31). Cartes #F0F6FC. Boutons #004171 (texte #FFFFFF). Accent #FCC027 en petites touches (4 % de l’écran). Polices Google Fonts : titres Libre Caslon Display 400, texte Source Sans 3 400.

## JURI-06 · Bleu ciel & Chocolat

*Fond coloré · Minimaliste* — Un grand aplat bleu ciel : la marque est reconnaissable de loin. Le chocolat calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#A6D1FF` | Bleu ciel | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#521520` | Chocolat | 20 % | bandeaux, sections alternées, pied de page | `#E7F3FF` |
| Texte | `#210409` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#210409` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#E7F3FF` |
| Accent | `#FFC576` | Pêche | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#210409` |
| Surface | `#F3F9FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#623D42` | Café | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Le bleu ciel en fond du haut de page, puis alternez avec des sections chocolat. Bouton bordeaux nuit, et le pêche une seule fois par écran. Une seule couleur vive suffit : le pêche devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 12.1:1, bouton 17.2:1.

```css
:root {
  --fond: #A6D1FF;
  --surface: #F3F9FF;
  --texte: #210409;
  --texte-doux: #623D42;
  --section: #521520;
  --sur-section: #E7F3FF;
  --bouton: #210409;
  --sur-bouton: #E7F3FF;
  --accent: #FFC576;
  --sur-accent: #210409;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES JURI-06, sans autre couleur ni dégradé. Fond #A6D1FF, texte #210409, texte secondaire #623D42. Sections alternées #521520 (texte #E7F3FF). Cartes #F3F9FF. Boutons #210409 (texte #E7F3FF). Accent #FFC576 en petites touches (5 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## JURI-07 · Bordeaux & Bleu horizon

*Fond blanc · Premium* — Blanc pour lire, bleu horizon pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7EB0D9` | Bleu horizon | 28 % | bandeaux, sections alternées, pied de page | `#0F2332` |
| Texte | `#0F2332` | Bleu nuit | 12 % | titres et paragraphes |  |
| Bouton | `#541425` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC530` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0F2332` |
| Surface | `#F0F8FE` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#53697B` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu horizon en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent jaune soleil sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 16.1:1, bouton 14.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F8FE;
  --texte: #0F2332;
  --texte-doux: #53697B;
  --section: #7EB0D9;
  --sur-section: #0F2332;
  --bouton: #541425;
  --sur-bouton: #FFFFFF;
  --accent: #FFC530;
  --sur-accent: #0F2332;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES JURI-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0F2332, texte secondaire #53697B. Sections alternées #7EB0D9 (texte #0F2332). Cartes #F0F8FE. Boutons #541425 (texte #FFFFFF). Accent #FFC530 en petites touches (4 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## JURI-08 · Olive nuit & Acajou

*Fond profond · Minimaliste · Hors des sentiers (audacieuse)* — L’olive nuit profond crée une ambiance feutrée ; l’abricot du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#1B2B0F` | Olive nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7C3134` | Acajou | 20 % | bandeaux, sections alternées, pied de page | `#FAF0E6` |
| Texte | `#FAF0E6` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#EBC478` | Abricot | 8 % | boutons d’action, une seule couleur pour tous | `#1B2B0F` |
| Accent | `#FFC443` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1B2B0F` |
| Surface | `#324228` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#ABA299` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo PARCHEMIN) : titres **Libre Caslon Display** 400, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Fond olive nuit partout, sections acajou pour les témoignages ou les prix. Le bouton abricot est la seule zone claire et vive. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 13.3:1, bouton 9.1:1.

```css
:root {
  --fond: #1B2B0F;
  --surface: #324228;
  --texte: #FAF0E6;
  --texte-doux: #ABA299;
  --section: #7C3134;
  --sur-section: #FAF0E6;
  --bouton: #EBC478;
  --sur-bouton: #1B2B0F;
  --accent: #FFC443;
  --sur-accent: #1B2B0F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES JURI-08, sans autre couleur ni dégradé. Fond #1B2B0F, texte #FAF0E6, texte secondaire #ABA299. Sections alternées #7C3134 (texte #FAF0E6). Cartes #324228. Boutons #EBC478 (texte #1B2B0F). Accent #FFC443 en petites touches (5 % de l’écran). Polices Google Fonts : titres Libre Caslon Display 400, texte Source Sans 3 400.

## JURI-09 · Olive nuit & Lin

*Fond profond · Minimaliste · Hors des sentiers (audacieuse)* — Un fond olive nuit qui reste coloré, jamais noir : élégant, avec un lin qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#152100` | Olive nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#ECE0CB` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#152100` |
| Texte | `#F3F8EC` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#FCBB53` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#152100` |
| Accent | `#FFC365` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#152100` |
| Surface | `#2C3819` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#9FA499` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Fond olive nuit partout, sections lin pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 15.6:1, bouton 9.9:1.

```css
:root {
  --fond: #152100;
  --surface: #2C3819;
  --texte: #F3F8EC;
  --texte-doux: #9FA499;
  --section: #ECE0CB;
  --sur-section: #152100;
  --bouton: #FCBB53;
  --sur-bouton: #152100;
  --accent: #FFC365;
  --sur-accent: #152100;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES JURI-09, sans autre couleur ni dégradé. Fond #152100, texte #F3F8EC, texte secondaire #9FA499. Sections alternées #ECE0CB (texte #152100). Cartes #2C3819. Boutons #FCBB53 (texte #152100). Accent #FFC365 en petites touches (5 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## JURI-10 · Vert amande & Vert sauge

*Fond teinté · Premium · Hors des sentiers (audacieuse)* — Le vert amande donne à la page une douceur colorée : elle respire, et le vert sauge donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CFE6BB` | Vert amande | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#95B07B` | Vert sauge | 25 % | bandeaux, sections alternées, pied de page | `#1C2315` |
| Texte | `#1C2315` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#6A2A2E` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#FBF3E1` |
| Accent | `#FAC000` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1C2315` |
| Surface | `#F1F6EC` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#575F4F` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Gardez le vert amande comme fond général, une section sur deux en vert sauge. Le bouton bordeaux doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 12.1:1, bouton 9.6:1.

```css
:root {
  --fond: #CFE6BB;
  --surface: #F1F6EC;
  --texte: #1C2315;
  --texte-doux: #575F4F;
  --section: #95B07B;
  --sur-section: #1C2315;
  --bouton: #6A2A2E;
  --sur-bouton: #FBF3E1;
  --accent: #FAC000;
  --sur-accent: #1C2315;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES JURI-10, sans autre couleur ni dégradé. Fond #CFE6BB, texte #1C2315, texte secondaire #575F4F. Sections alternées #95B07B (texte #1C2315). Cartes #F1F6EC. Boutons #6A2A2E (texte #FBF3E1). Accent #FAC000 en petites touches (5 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).
