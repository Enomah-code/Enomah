# Administration & collectivité (PUBL) · famille Commerce, services & société

Idéal pour : mairies, services publics, agences d'État.

Duos de polices conseillés : CIVIQUE (Public Sans + Public Sans), RESEAU (Red Hat Display + Red Hat Text), PARCHEMIN (Libre Caslon Display + Source Sans 3).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| PUBL-01 | Vert sapin & Karité II | Fond profond | Sobre | `#0B3C19` / `#E7DEBE` / `#62B9F8` |
| PUBL-02 | Bleu marine & Vert sapin | Fond blanc | Chaleureuse | `#FFFFFF` / `#003207` / `#004365` |
| PUBL-03 | Bleu horizon & Vert nuit | Fond coloré | Sobre | `#729EC9` / `#142E13` / `#021502` |
| PUBL-04 | Bleu indigo & Vert moringa | Fond blanc | Chaleureuse | `#FFFFFF` / `#668E60` / `#00487C` |
| PUBL-05 | Vert nuit & Karité II | Fond profond | Sobre | `#082306` / `#E6D9B5` / `#A9D2FF` |
| PUBL-06 | Vert pâle & Vert sauge | Fond teinté | Chaleureuse | `#D3F2CE` / `#93BC8D` / `#054400` |
| PUBL-07 | Vert palmier & Bleu denim | Fond blanc | Sobre | `#FFFFFF` / `#145291` / `#005E2A` |
| PUBL-08 | Bleu indigo & Vert palmier II | Fond blanc | Sobre · audacieuse | `#FFFFFF` / `#20601C` / `#004E82` |
| PUBL-09 | Vert amande & Vert mousse | Fond teinté | Chaleureuse · audacieuse | `#C1EEC4` / `#4D7A51` / `#0C5E21` |
| PUBL-10 | Vert sauge & Karité | Fond coloré | Sobre · audacieuse | `#7AA97E` / `#F0DDBF` / `#09260D` |

## PUBL-01 · Vert sapin & Karité II

*Fond profond · Sobre* — Un fond vert sapin qui reste coloré, jamais noir : élégant, avec un karité qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#0B3C19` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E7DEBE` | Karité | 20 % | bandeaux, sections alternées, pied de page | `#0B3C19` |
| Texte | `#F6F2E5` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#62B9F8` | Bleu ciel | 8 % | boutons d’action, une seule couleur pour tous | `#0B3C19` |
| Accent | `#FFC051` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0B3C19` |
| Surface | `#2D5535` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#ADA99D` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo CIVIQUE) : titres **Public Sans** 800, texte **Public Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;800&display=swap

**Comment faire** : Fond vert sapin partout, sections karité pour les témoignages ou les prix. Le bouton bleu ciel est la seule zone claire et vive. La sobriété vient de la retenue : un seul aplat karité par page suffit.

**Lisibilité vérifiée** : texte/fond 11.2:1, bouton 5.9:1.

```css
:root {
  --fond: #0B3C19;
  --surface: #2D5535;
  --texte: #F6F2E5;
  --texte-doux: #ADA99D;
  --section: #E7DEBE;
  --sur-section: #0B3C19;
  --bouton: #62B9F8;
  --sur-bouton: #0B3C19;
  --accent: #FFC051;
  --sur-accent: #0B3C19;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PUBL-01, sans autre couleur ni dégradé. Fond #0B3C19, texte #F6F2E5, texte secondaire #ADA99D. Sections alternées #E7DEBE (texte #0B3C19). Cartes #2D5535. Boutons #62B9F8 (texte #0B3C19). Accent #FFC051 en petites touches (5 % de l’écran). Police Google Fonts : Public Sans (titres 800, texte 400).

## PUBL-02 · Bleu marine & Vert sapin

*Fond blanc · Chaleureuse* — Un fond blanc net pour lire, et un grand aplat vert sapin qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003207` | Vert sapin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#051C07` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004365` | Bleu marine | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC326` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#051C07` |
| Surface | `#F3F8F3` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4C664D` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sapin en haut ou au milieu de page (et en pied de page). Bouton bleu marine, accent jaune soleil sur les badges. Placez le vert sapin derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 17.9:1, bouton 10.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F3F8F3;
  --texte: #051C07;
  --texte-doux: #4C664D;
  --section: #003207;
  --sur-section: #FFFFFF;
  --bouton: #004365;
  --sur-bouton: #FFFFFF;
  --accent: #FFC326;
  --sur-accent: #051C07;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PUBL-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #051C07, texte secondaire #4C664D. Sections alternées #003207 (texte #FFFFFF). Cartes #F3F8F3. Boutons #004365 (texte #FFFFFF). Accent #FFC326 en petites touches (4 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## PUBL-03 · Bleu horizon & Vert nuit

*Fond coloré · Sobre* — Le bleu horizon occupe l’espace comme une affiche ; le jaune soleil n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#729EC9` | Bleu horizon | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#142E13` | Vert nuit | 20 % | bandeaux, sections alternées, pied de page | `#EDF6FF` |
| Texte | `#021502` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#021502` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#EDF6FF` |
| Accent | `#F1C600` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#021502` |
| Surface | `#EBF5FF` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1E351D` | Vert sapin | — | légendes, dates, textes secondaires |  |

**Polices** (duo PARCHEMIN) : titres **Libre Caslon Display** 400, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Le bleu horizon en fond du haut de page, puis alternez avec des sections vert nuit. Bouton ébène, et le jaune soleil une seule fois par écran. La sobriété vient de la retenue : un seul aplat vert nuit par page suffit.

**Lisibilité vérifiée** : texte/fond 6.7:1, bouton 17.3:1.

```css
:root {
  --fond: #729EC9;
  --surface: #EBF5FF;
  --texte: #021502;
  --texte-doux: #1E351D;
  --section: #142E13;
  --sur-section: #EDF6FF;
  --bouton: #021502;
  --sur-bouton: #EDF6FF;
  --accent: #F1C600;
  --sur-accent: #021502;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PUBL-03, sans autre couleur ni dégradé. Fond #729EC9, texte #021502, texte secondaire #1E351D. Sections alternées #142E13 (texte #EDF6FF). Cartes #EBF5FF. Boutons #021502 (texte #EDF6FF). Accent #F1C600 en petites touches (5 % de l’écran). Polices Google Fonts : titres Libre Caslon Display 400, texte Source Sans 3 400.

## PUBL-04 · Bleu indigo & Vert moringa

*Fond blanc · Chaleureuse* — Un fond blanc net pour lire, et un grand aplat vert moringa qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#668E60` | Vert moringa | 28 % | bandeaux, sections alternées, pied de page | `#111B10` |
| Texte | `#111B10` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#00487C` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FBC600` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#111B10` |
| Surface | `#F3F8F2` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#576356` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo CIVIQUE) : titres **Public Sans** 800, texte **Public Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert moringa en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent jaune soleil sur les badges. Placez le vert moringa derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 17.7:1, bouton 9.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F3F8F2;
  --texte: #111B10;
  --texte-doux: #576356;
  --section: #668E60;
  --sur-section: #111B10;
  --bouton: #00487C;
  --sur-bouton: #FFFFFF;
  --accent: #FBC600;
  --sur-accent: #111B10;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PUBL-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #111B10, texte secondaire #576356. Sections alternées #668E60 (texte #111B10). Cartes #F3F8F2. Boutons #00487C (texte #FFFFFF). Accent #FBC600 en petites touches (4 % de l’écran). Police Google Fonts : Public Sans (titres 800, texte 400).

## PUBL-05 · Vert nuit & Karité II

*Fond profond · Sobre* — Un fond vert nuit qui reste coloré, jamais noir : élégant, avec un karité qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#082306` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E6D9B5` | Karité | 20 % | bandeaux, sections alternées, pied de page | `#082306` |
| Texte | `#FBF6E4` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#A9D2FF` | Bleu ciel | 8 % | boutons d’action, une seule couleur pour tous | `#082306` |
| Accent | `#FBC635` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#082306` |
| Surface | `#1E361C` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A7A291` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections karité pour les témoignages ou les prix. Le bouton bleu ciel est la seule zone claire et vive. La sobriété vient de la retenue : un seul aplat karité par page suffit.

**Lisibilité vérifiée** : texte/fond 15.5:1, bouton 10.7:1.

```css
:root {
  --fond: #082306;
  --surface: #1E361C;
  --texte: #FBF6E4;
  --texte-doux: #A7A291;
  --section: #E6D9B5;
  --sur-section: #082306;
  --bouton: #A9D2FF;
  --sur-bouton: #082306;
  --accent: #FBC635;
  --sur-accent: #082306;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PUBL-05, sans autre couleur ni dégradé. Fond #082306, texte #FBF6E4, texte secondaire #A7A291. Sections alternées #E6D9B5 (texte #082306). Cartes #1E361C. Boutons #A9D2FF (texte #082306). Accent #FBC635 en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## PUBL-06 · Vert pâle & Vert sauge

*Fond teinté · Chaleureuse* — Un fond vert pâle, doux mais coloré, porte un texte olive nuit très lisible ; le vert sauge s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#D3F2CE` | Vert pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#93BC8D` | Vert sauge | 25 % | bandeaux, sections alternées, pied de page | `#061D04` |
| Texte | `#061D04` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#054400` | Vert forêt | 7 % | boutons d’action, une seule couleur pour tous | `#FBF3E7` |
| Accent | `#E0BA2A` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#061D04` |
| Surface | `#F3FBF1` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#466042` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo CIVIQUE) : titres **Public Sans** 800, texte **Public Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;800&display=swap

**Comment faire** : Gardez le vert pâle comme fond général, une section sur deux en vert sauge. Le bouton vert forêt doit être le seul élément de sa couleur. Placez le vert sauge derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 14.6:1, bouton 10.4:1.

```css
:root {
  --fond: #D3F2CE;
  --surface: #F3FBF1;
  --texte: #061D04;
  --texte-doux: #466042;
  --section: #93BC8D;
  --sur-section: #061D04;
  --bouton: #054400;
  --sur-bouton: #FBF3E7;
  --accent: #E0BA2A;
  --sur-accent: #061D04;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PUBL-06, sans autre couleur ni dégradé. Fond #D3F2CE, texte #061D04, texte secondaire #466042. Sections alternées #93BC8D (texte #061D04). Cartes #F3FBF1. Boutons #054400 (texte #FBF3E7). Accent #E0BA2A en petites touches (5 % de l’écran). Police Google Fonts : Public Sans (titres 800, texte 400).

## PUBL-07 · Vert palmier & Bleu denim

*Fond blanc · Sobre* — Le blanc laisse toute la place au bleu denim : affirmé sans être bruyant, avec un bouton vert palmier qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#145291` | Bleu denim | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#021227` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#005E2A` | Vert palmier | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#E7BD00` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#021227` |
| Surface | `#EEF5FC` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#475C76` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo PARCHEMIN) : titres **Libre Caslon Display** 400, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu denim en haut ou au milieu de page (et en pied de page). Bouton vert palmier, accent jaune soleil sur les badges. La sobriété vient de la retenue : un seul aplat bleu denim par page suffit.

**Lisibilité vérifiée** : texte/fond 18.8:1, bouton 8.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF5FC;
  --texte: #021227;
  --texte-doux: #475C76;
  --section: #145291;
  --sur-section: #FFFFFF;
  --bouton: #005E2A;
  --sur-bouton: #FFFFFF;
  --accent: #E7BD00;
  --sur-accent: #021227;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PUBL-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #021227, texte secondaire #475C76. Sections alternées #145291 (texte #FFFFFF). Cartes #EEF5FC. Boutons #005E2A (texte #FFFFFF). Accent #E7BD00 en petites touches (4 % de l’écran). Polices Google Fonts : titres Libre Caslon Display 400, texte Source Sans 3 400.

## PUBL-08 · Bleu indigo & Vert palmier II

*Fond blanc · Sobre · Hors des sentiers (audacieuse)* — Blanc pour lire, vert palmier pour marquer, terracotta pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#20601C` | Vert palmier | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0C230A` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004E82` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D25249` | Terracotta | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#EFF8EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#526B4F` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert palmier en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent terracotta sur les badges. La sobriété vient de la retenue : un seul aplat vert palmier par page suffit.

**Lisibilité vérifiée** : texte/fond 16.7:1, bouton 8.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF8EE;
  --texte: #0C230A;
  --texte-doux: #526B4F;
  --section: #20601C;
  --sur-section: #FFFFFF;
  --bouton: #004E82;
  --sur-bouton: #FFFFFF;
  --accent: #D25249;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PUBL-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0C230A, texte secondaire #526B4F. Sections alternées #20601C (texte #FFFFFF). Cartes #EFF8EE. Boutons #004E82 (texte #FFFFFF). Accent #D25249 en petites touches (4 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## PUBL-09 · Vert amande & Vert mousse

*Fond teinté · Chaleureuse · Hors des sentiers (audacieuse)* — Le vert amande donne à la page une douceur colorée : elle respire, et le vert mousse donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C1EEC4` | Vert amande | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#4D7A51` | Vert mousse | 25 % | bandeaux, sections alternées, pied de page | `#FBF5E5` |
| Texte | `#0A1E34` | Encre | 13 % | titres et paragraphes |  |
| Bouton | `#0C5E21` | Vert palmier | 7 % | boutons d’action, une seule couleur pour tous | `#FBF5E5` |
| Accent | `#CD3E41` | Hibiscus | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#EDF9EE` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#465C76` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo CIVIQUE) : titres **Public Sans** 800, texte **Public Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;800&display=swap

**Comment faire** : Gardez le vert amande comme fond général, une section sur deux en vert mousse. Le bouton vert palmier doit être le seul élément de sa couleur. Placez le vert mousse derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 13.1:1, bouton 7.3:1.

```css
:root {
  --fond: #C1EEC4;
  --surface: #EDF9EE;
  --texte: #0A1E34;
  --texte-doux: #465C76;
  --section: #4D7A51;
  --sur-section: #FBF5E5;
  --bouton: #0C5E21;
  --sur-bouton: #FBF5E5;
  --accent: #CD3E41;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PUBL-09, sans autre couleur ni dégradé. Fond #C1EEC4, texte #0A1E34, texte secondaire #465C76. Sections alternées #4D7A51 (texte #FBF5E5). Cartes #EDF9EE. Boutons #0C5E21 (texte #FBF5E5). Accent #CD3E41 en petites touches (5 % de l’écran). Police Google Fonts : Public Sans (titres 800, texte 400).

## PUBL-10 · Vert sauge & Karité

*Fond coloré · Sobre · Hors des sentiers (audacieuse)* — Un grand aplat vert sauge : la marque est reconnaissable de loin. Le karité calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#7AA97E` | Vert sauge | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F0DDBF` | Karité | 20 % | bandeaux, sections alternées, pied de page | `#09260D` |
| Texte | `#09260D` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#09260D` | Vert nuit | 7 % | boutons d’action, une seule couleur pour tous | `#F8F1E6` |
| Accent | `#D85B41` | Terracotta | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#EDF9ED` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1D3A20` | Vert sapin | — | légendes, dates, textes secondaires |  |

**Polices** (duo PARCHEMIN) : titres **Libre Caslon Display** 400, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Le vert sauge en fond du haut de page, puis alternez avec des sections karité. Bouton vert nuit, et le terracotta une seule fois par écran. La sobriété vient de la retenue : un seul aplat karité par page suffit.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 14.5:1.

```css
:root {
  --fond: #7AA97E;
  --surface: #EDF9ED;
  --texte: #09260D;
  --texte-doux: #1D3A20;
  --section: #F0DDBF;
  --sur-section: #09260D;
  --bouton: #09260D;
  --sur-bouton: #F8F1E6;
  --accent: #D85B41;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PUBL-10, sans autre couleur ni dégradé. Fond #7AA97E, texte #09260D, texte secondaire #1D3A20. Sections alternées #F0DDBF (texte #09260D). Cartes #EDF9ED. Boutons #09260D (texte #F8F1E6). Accent #D85B41 en petites touches (5 % de l’écran). Polices Google Fonts : titres Libre Caslon Display 400, texte Source Sans 3 400.
