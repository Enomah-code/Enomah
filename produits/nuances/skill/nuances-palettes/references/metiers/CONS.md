# Conseil & consulting (CONS) · famille Finance, droit & conseil

Idéal pour : consultants, cabinets RH, stratégie.

Duos de polices conseillés : REVUE (Instrument Serif + Instrument Sans), QUOTIDIEN (Schibsted Grotesk + Schibsted Grotesk), TOGE (DM Serif Display + Libre Franklin).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| CONS-01 | Ébène & Vert sauge | Fond blanc | Sobre | `#FFFFFF` / `#83B890` / `#041509` |
| CONS-02 | Eucalyptus & Vert nuit | Fond coloré | Premium | `#4891A8` / `#022F0E` / `#022F0E` |
| CONS-03 | Vert sapin & Sable II | Fond profond | Minimaliste | `#003C2A` / `#E4D3AC` / `#81E2FD` |
| CONS-04 | Vert bouteille & Bleu pétrole | Fond blanc | Sobre | `#FFFFFF` / `#005E76` / `#005937` |
| CONS-05 | Bleu horizon & Menthe pâle | Fond coloré | Premium | `#79A1CE` / `#CBF2EE` / `#CBF2EE` |
| CONS-06 | Bleu pétrole & Eucalyptus | Fond blanc | Minimaliste | `#FFFFFF` / `#438DA3` / `#00576B` |
| CONS-07 | Bleu glacier & Eucalyptus | Fond teinté | Sobre | `#BDE4F2` / `#468DA6` / `#00150A` |
| CONS-08 | Lin & Vert olive | Fond teinté | Sobre · audacieuse | `#E1E2CB` / `#6F6F34` / `#323100` |
| CONS-09 | Bleu marine & Jaune soleil | Fond blanc | Minimaliste · audacieuse | `#FFFFFF` / `#D3C64D` / `#063168` |
| CONS-10 | Vert nuit & Bleu glacier III | Fond profond | Sobre · audacieuse | `#002917` / `#B4E6F8` / `#E97D62` |

## CONS-01 · Ébène & Vert sauge

*Fond blanc · Sobre* — Le blanc laisse toute la place au vert sauge : affirmé sans être bruyant, avec un bouton ébène qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#83B890` | Vert sauge | 28 % | bandeaux, sections alternées, pied de page | `#041509` |
| Texte | `#041509` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#041509` | Ébène | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F1C200` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#041509` |
| Surface | `#EEF8F0` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4B5F50` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sauge en haut ou au milieu de page (et en pied de page). Bouton ébène, accent jaune soleil sur les badges. La sobriété vient de la retenue : un seul aplat vert sauge par page suffit.

**Lisibilité vérifiée** : texte/fond 18.8:1, bouton 18.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF8F0;
  --texte: #041509;
  --texte-doux: #4B5F50;
  --section: #83B890;
  --sur-section: #041509;
  --bouton: #041509;
  --sur-bouton: #FFFFFF;
  --accent: #F1C200;
  --sur-accent: #041509;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CONS-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #041509, texte secondaire #4B5F50. Sections alternées #83B890 (texte #041509). Cartes #EEF8F0. Boutons #041509 (texte #FFFFFF). Accent #F1C200 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## CONS-02 · Eucalyptus & Vert nuit

*Fond coloré · Premium* — L’eucalyptus en plein écran fait toute l’identité ; l’ébène donne la force du texte et le vert nuit structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#4891A8` | Eucalyptus | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#022F0E` | Vert nuit | 20 % | bandeaux, sections alternées, pied de page | `#FFF5E6` |
| Texte | `#000000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#022F0E` | Vert nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FFF5E6` |
| Accent | `#FF8D5B` | Mandarine | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000000` |
| Surface | `#E7F9FF` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1A1A1A` | Brun nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : L’eucalyptus en fond du haut de page, puis alternez avec des sections vert nuit. Bouton vert nuit, et le mandarine une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 5.9:1, bouton 13.7:1.

```css
:root {
  --fond: #4891A8;
  --surface: #E7F9FF;
  --texte: #000000;
  --texte-doux: #1A1A1A;
  --section: #022F0E;
  --sur-section: #FFF5E6;
  --bouton: #022F0E;
  --sur-bouton: #FFF5E6;
  --accent: #FF8D5B;
  --sur-accent: #000000;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CONS-02, sans autre couleur ni dégradé. Fond #4891A8, texte #000000, texte secondaire #1A1A1A. Sections alternées #022F0E (texte #FFF5E6). Cartes #E7F9FF. Boutons #022F0E (texte #FFF5E6). Accent #FF8D5B en petites touches (5 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).

## CONS-03 · Vert sapin & Sable II

*Fond profond · Minimaliste* — Le vert sapin pose une atmosphère de soirée ; le texte menthe pâle reste confortable et le jaune soleil signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#003C2A` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E4D3AC` | Sable | 20 % | bandeaux, sections alternées, pied de page | `#003C2A` |
| Texte | `#E7F4EE` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#81E2FD` | Aqua | 8 % | boutons d’action, une seule couleur pour tous | `#003C2A` |
| Accent | `#FCCA00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#003C2A` |
| Surface | `#245240` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#9FACA6` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections sable pour les témoignages ou les prix. Le bouton aqua est la seule zone claire et vive. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 11.1:1, bouton 8.5:1.

```css
:root {
  --fond: #003C2A;
  --surface: #245240;
  --texte: #E7F4EE;
  --texte-doux: #9FACA6;
  --section: #E4D3AC;
  --sur-section: #003C2A;
  --bouton: #81E2FD;
  --sur-bouton: #003C2A;
  --accent: #FCCA00;
  --sur-accent: #003C2A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CONS-03, sans autre couleur ni dégradé. Fond #003C2A, texte #E7F4EE, texte secondaire #9FACA6. Sections alternées #E4D3AC (texte #003C2A). Cartes #245240. Boutons #81E2FD (texte #003C2A). Accent #FCCA00 en petites touches (5 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## CONS-04 · Vert bouteille & Bleu pétrole

*Fond blanc · Sobre* — Blanc pour lire, bleu pétrole pour marquer, saumon pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#005E76` | Bleu pétrole | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#00232E` | Pétrole nuit | 12 % | titres et paragraphes |  |
| Bouton | `#005937` | Vert bouteille | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FF9876` | Saumon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00232E` |
| Surface | `#EEF7FA` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#486A77` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu pétrole en haut ou au milieu de page (et en pied de page). Bouton vert bouteille, accent saumon sur les badges. La sobriété vient de la retenue : un seul aplat bleu pétrole par page suffit.

**Lisibilité vérifiée** : texte/fond 16.4:1, bouton 8.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF7FA;
  --texte: #00232E;
  --texte-doux: #486A77;
  --section: #005E76;
  --sur-section: #FFFFFF;
  --bouton: #005937;
  --sur-bouton: #FFFFFF;
  --accent: #FF9876;
  --sur-accent: #00232E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CONS-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #00232E, texte secondaire #486A77. Sections alternées #005E76 (texte #FFFFFF). Cartes #EEF7FA. Boutons #005937 (texte #FFFFFF). Accent #FF9876 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## CONS-05 · Bleu horizon & Menthe pâle

*Fond coloré · Premium* — Le bleu horizon occupe l’espace comme une affiche ; l’abricot n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#79A1CE` | Bleu horizon | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#CBF2EE` | Menthe pâle | 20 % | bandeaux, sections alternées, pied de page | `#081728` |
| Texte | `#081728` | Bleu abysse | 13 % | titres et paragraphes |  |
| Bouton | `#CBF2EE` | Menthe pâle | 7 % | boutons d’action, une seule couleur pour tous | `#081728` |
| Accent | `#FFB36E` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#081728` |
| Surface | `#EDF5FF` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#253548` | Anthracite | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Le bleu horizon en fond du haut de page, puis alternez avec des sections menthe pâle. Bouton menthe pâle, et l’abricot une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 6.7:1, bouton 15.0:1.

```css
:root {
  --fond: #79A1CE;
  --surface: #EDF5FF;
  --texte: #081728;
  --texte-doux: #253548;
  --section: #CBF2EE;
  --sur-section: #081728;
  --bouton: #CBF2EE;
  --sur-bouton: #081728;
  --accent: #FFB36E;
  --sur-accent: #081728;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CONS-05, sans autre couleur ni dégradé. Fond #79A1CE, texte #081728, texte secondaire #253548. Sections alternées #CBF2EE (texte #081728). Cartes #EDF5FF. Boutons #CBF2EE (texte #081728). Accent #FFB36E en petites touches (5 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).

## CONS-06 · Bleu pétrole & Eucalyptus

*Fond blanc · Minimaliste* — Un fond blanc net pour lire, et un grand aplat eucalyptus qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#438DA3` | Eucalyptus | 28 % | bandeaux, sections alternées, pied de page | `#001D25` |
| Texte | `#001D25` | Pétrole nuit | 12 % | titres et paragraphes |  |
| Bouton | `#00576B` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FF8652` | Mandarine | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001D25` |
| Surface | `#EDF9FC` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#47666F` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau eucalyptus en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent mandarine sur les badges. Une seule couleur vive suffit : le mandarine devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 17.5:1, bouton 8.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EDF9FC;
  --texte: #001D25;
  --texte-doux: #47666F;
  --section: #438DA3;
  --sur-section: #001D25;
  --bouton: #00576B;
  --sur-bouton: #FFFFFF;
  --accent: #FF8652;
  --sur-accent: #001D25;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CONS-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001D25, texte secondaire #47666F. Sections alternées #438DA3 (texte #001D25). Cartes #EDF9FC. Boutons #00576B (texte #FFFFFF). Accent #FF8652 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## CONS-07 · Bleu glacier & Eucalyptus

*Fond teinté · Sobre* — Le bleu glacier donne à la page une douceur colorée : elle respire, et l’eucalyptus donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#BDE4F2` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#468DA6` | Eucalyptus | 25 % | bandeaux, sections alternées, pied de page | `#00150A` |
| Texte | `#00150A` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#00150A` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#E9F9FF` |
| Accent | `#FF8453` | Mandarine | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00150A` |
| Surface | `#EFF9FD` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3C5547` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en eucalyptus. Le bouton ébène doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat eucalyptus par page suffit.

**Lisibilité vérifiée** : texte/fond 14.0:1, bouton 17.5:1.

```css
:root {
  --fond: #BDE4F2;
  --surface: #EFF9FD;
  --texte: #00150A;
  --texte-doux: #3C5547;
  --section: #468DA6;
  --sur-section: #00150A;
  --bouton: #00150A;
  --sur-bouton: #E9F9FF;
  --accent: #FF8453;
  --sur-accent: #00150A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CONS-07, sans autre couleur ni dégradé. Fond #BDE4F2, texte #00150A, texte secondaire #3C5547. Sections alternées #468DA6 (texte #00150A). Cartes #EFF9FD. Boutons #00150A (texte #E9F9FF). Accent #FF8453 en petites touches (5 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## CONS-08 · Lin & Vert olive

*Fond teinté · Sobre · Hors des sentiers (audacieuse)* — Un fond lin, doux mais coloré, porte un texte ébène très lisible ; le vert olive s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E1E2CB` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#6F6F34` | Vert olive | 25 % | bandeaux, sections alternées, pied de page | `#FFF4E8` |
| Texte | `#131200` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#323100` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#FFF4E8` |
| Accent | `#FFA682` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#131200` |
| Surface | `#F5F5EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#52523A` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en vert olive. Le bouton vert sapin doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat vert olive par page suffit.

**Lisibilité vérifiée** : texte/fond 14.3:1, bouton 12.3:1.

```css
:root {
  --fond: #E1E2CB;
  --surface: #F5F5EF;
  --texte: #131200;
  --texte-doux: #52523A;
  --section: #6F6F34;
  --sur-section: #FFF4E8;
  --bouton: #323100;
  --sur-bouton: #FFF4E8;
  --accent: #FFA682;
  --sur-accent: #131200;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CONS-08, sans autre couleur ni dégradé. Fond #E1E2CB, texte #131200, texte secondaire #52523A. Sections alternées #6F6F34 (texte #FFF4E8). Cartes #F5F5EF. Boutons #323100 (texte #FFF4E8). Accent #FFA682 en petites touches (5 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).

## CONS-09 · Bleu marine & Jaune soleil

*Fond blanc · Minimaliste · Hors des sentiers (audacieuse)* — Blanc pour lire, jaune soleil pour marquer, saumon pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D3C64D` | Jaune soleil | 28 % | bandeaux, sections alternées, pied de page | `#1A190A` |
| Texte | `#1A190A` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#063168` | Bleu marine | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FF8967` | Saumon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1A190A` |
| Surface | `#F6F5EC` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#61614F` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau jaune soleil en haut ou au milieu de page (et en pied de page). Bouton bleu marine, accent saumon sur les badges. Une seule couleur vive suffit : le saumon devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 17.7:1, bouton 12.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F6F5EC;
  --texte: #1A190A;
  --texte-doux: #61614F;
  --section: #D3C64D;
  --sur-section: #1A190A;
  --bouton: #063168;
  --sur-bouton: #FFFFFF;
  --accent: #FF8967;
  --sur-accent: #1A190A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CONS-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1A190A, texte secondaire #61614F. Sections alternées #D3C64D (texte #1A190A). Cartes #F6F5EC. Boutons #063168 (texte #FFFFFF). Accent #FF8967 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## CONS-10 · Vert nuit & Bleu glacier III

*Fond profond · Sobre · Hors des sentiers (audacieuse)* — Le vert nuit profond crée une ambiance feutrée ; le corail du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002917` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#B4E6F8` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#002917` |
| Texte | `#E4F8EB` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#E97D62` | Corail | 8 % | boutons d’action, une seule couleur pour tous | `#002917` |
| Accent | `#E45D3C` | Terracotta | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#204230` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#95A79B` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections bleu glacier pour les témoignages ou les prix. Le bouton corail est la seule zone claire et vive. La sobriété vient de la retenue : un seul aplat bleu glacier par page suffit.

**Lisibilité vérifiée** : texte/fond 14.2:1, bouton 5.7:1.

```css
:root {
  --fond: #002917;
  --surface: #204230;
  --texte: #E4F8EB;
  --texte-doux: #95A79B;
  --section: #B4E6F8;
  --sur-section: #002917;
  --bouton: #E97D62;
  --sur-bouton: #002917;
  --accent: #E45D3C;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CONS-10, sans autre couleur ni dégradé. Fond #002917, texte #E4F8EB, texte secondaire #95A79B. Sections alternées #B4E6F8 (texte #002917). Cartes #204230. Boutons #E97D62 (texte #002917). Accent #E45D3C en petites touches (5 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.
