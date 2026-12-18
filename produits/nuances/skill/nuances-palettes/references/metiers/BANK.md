# Banque & microfinance (BANK) · famille Finance, droit & conseil

Idéal pour : banques, SFD, coopératives d'épargne.

Duos de polices conseillés : TOGE (DM Serif Display + Libre Franklin), RESEAU (Red Hat Display + Red Hat Text), REVUE (Instrument Serif + Instrument Sans).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| BANK-01 | Vert sapin & Abricot | Fond profond | Sobre | `#003C28` / `#DDC088` / `#A1D0FF` |
| BANK-02 | Vert jade & Jaune soleil | Fond coloré | Premium | `#5A997C` / `#F0C14F` / `#000F07` |
| BANK-03 | Bleu indigo & Vert sauge | Fond blanc | Chaleureuse | `#FFFFFF` / `#7FBB98` / `#144881` |
| BANK-04 | Ébène & Vert sapin | Fond blanc | Sobre | `#FFFFFF` / `#00371F` / `#001508` |
| BANK-05 | Aqua & Lin II | Fond coloré | Premium | `#86CEB7` / `#F8E7C8` / `#003968` |
| BANK-06 | Vert sapin & Vanille II | Fond profond | Chaleureuse | `#003B2A` / `#F9E5BC` / `#F4BE34` |
| BANK-07 | Lin & Vert émeraude II | Fond teinté | Sobre | `#D0EBDA` / `#46805F` / `#195A3A` |
| BANK-08 | Bordeaux & Eucalyptus | Fond blanc | Chaleureuse · audacieuse | `#FFFFFF` / `#3C8C81` / `#700E1D` |
| BANK-09 | Vert pâle & Lagon | Fond teinté | Premium · audacieuse | `#CEECD8` / `#70BBD0` / `#001809` |
| BANK-10 | Vert bouteille & Turquoise | Fond blanc | Premium · audacieuse | `#FFFFFF` / `#5AA7B8` / `#005D43` |

## BANK-01 · Vert sapin & Abricot

*Fond profond · Sobre* — Le vert sapin profond crée une ambiance feutrée ; le bleu ciel du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#003C28` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#DDC088` | Abricot | 20 % | bandeaux, sections alternées, pied de page | `#003C28` |
| Texte | `#FFF3E4` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#A1D0FF` | Bleu ciel | 8 % | boutons d’action, une seule couleur pour tous | `#003C28` |
| Accent | `#1A78C4` | Bleu canard | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#23513D` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B4A99B` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections abricot pour les témoignages ou les prix. Le bouton bleu ciel est la seule zone claire et vive. La sobriété vient de la retenue : un seul aplat abricot par page suffit.

**Lisibilité vérifiée** : texte/fond 11.4:1, bouton 7.7:1.

```css
:root {
  --fond: #003C28;
  --surface: #23513D;
  --texte: #FFF3E4;
  --texte-doux: #B4A99B;
  --section: #DDC088;
  --sur-section: #003C28;
  --bouton: #A1D0FF;
  --sur-bouton: #003C28;
  --accent: #1A78C4;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BANK-01, sans autre couleur ni dégradé. Fond #003C28, texte #FFF3E4, texte secondaire #B4A99B. Sections alternées #DDC088 (texte #003C28). Cartes #23513D. Boutons #A1D0FF (texte #003C28). Accent #1A78C4 en petites touches (5 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## BANK-02 · Vert jade & Jaune soleil

*Fond coloré · Premium* — Un grand aplat vert jade : la marque est reconnaissable de loin. Le jaune soleil calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#5A997C` | Vert jade | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F0C14F` | Jaune soleil | 20 % | bandeaux, sections alternées, pied de page | `#000F07` |
| Texte | `#000F07` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000F07` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#F8EFE6` |
| Accent | `#0875C5` | Bleu canard | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#ECFCF3` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#14281F` | Vert nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Le vert jade en fond du haut de page, puis alternez avec des sections jaune soleil. Bouton ébène, et le bleu canard une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 5.9:1, bouton 17.2:1.

```css
:root {
  --fond: #5A997C;
  --surface: #ECFCF3;
  --texte: #000F07;
  --texte-doux: #14281F;
  --section: #F0C14F;
  --sur-section: #000F07;
  --bouton: #000F07;
  --sur-bouton: #F8EFE6;
  --accent: #0875C5;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BANK-02, sans autre couleur ni dégradé. Fond #5A997C, texte #000F07, texte secondaire #14281F. Sections alternées #F0C14F (texte #000F07). Cartes #ECFCF3. Boutons #000F07 (texte #F8EFE6). Accent #0875C5 en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## BANK-03 · Bleu indigo & Vert sauge

*Fond blanc · Chaleureuse* — Un fond blanc net pour lire, et un grand aplat vert sauge qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7FBB98` | Vert sauge | 28 % | bandeaux, sections alternées, pied de page | `#06160D` |
| Texte | `#06160D` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#144881` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FCC438` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#06160D` |
| Surface | `#ECF6F0` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4D6054` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sauge en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent jaune soleil sur les badges. Placez le vert sauge derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 18.6:1, bouton 9.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #ECF6F0;
  --texte: #06160D;
  --texte-doux: #4D6054;
  --section: #7FBB98;
  --sur-section: #06160D;
  --bouton: #144881;
  --sur-bouton: #FFFFFF;
  --accent: #FCC438;
  --sur-accent: #06160D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BANK-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #06160D, texte secondaire #4D6054. Sections alternées #7FBB98 (texte #06160D). Cartes #ECF6F0. Boutons #144881 (texte #FFFFFF). Accent #FCC438 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## BANK-04 · Ébène & Vert sapin

*Fond blanc · Sobre* — Blanc pour lire, vert sapin pour marquer, bleu cobalt pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00371F` | Vert sapin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#001508` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#001508` | Ébène | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#1B6DC4` | Bleu cobalt | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#ECF8F0` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#46604F` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sapin en haut ou au milieu de page (et en pied de page). Bouton ébène, accent bleu cobalt sur les badges. La sobriété vient de la retenue : un seul aplat vert sapin par page suffit.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 18.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #ECF8F0;
  --texte: #001508;
  --texte-doux: #46604F;
  --section: #00371F;
  --sur-section: #FFFFFF;
  --bouton: #001508;
  --sur-bouton: #FFFFFF;
  --accent: #1B6DC4;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BANK-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001508, texte secondaire #46604F. Sections alternées #00371F (texte #FFFFFF). Cartes #ECF8F0. Boutons #001508 (texte #FFFFFF). Accent #1B6DC4 en petites touches (4 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## BANK-05 · Aqua & Lin II

*Fond coloré · Premium* — Un grand aplat aqua : la marque est reconnaissable de loin. Le lin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#86CEB7` | Aqua | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F8E7C8` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#1B1303` |
| Texte | `#1B1303` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#003968` | Bleu marine | 7 % | boutons d’action, une seule couleur pour tous | `#E5F5F0` |
| Accent | `#0471C4` | Bleu cobalt | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#E9FAF4` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#514834` | Café | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : L’aqua en fond du haut de page, puis alternez avec des sections lin. Bouton bleu marine, et le bleu cobalt une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 10.1:1, bouton 10.4:1.

```css
:root {
  --fond: #86CEB7;
  --surface: #E9FAF4;
  --texte: #1B1303;
  --texte-doux: #514834;
  --section: #F8E7C8;
  --sur-section: #1B1303;
  --bouton: #003968;
  --sur-bouton: #E5F5F0;
  --accent: #0471C4;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BANK-05, sans autre couleur ni dégradé. Fond #86CEB7, texte #1B1303, texte secondaire #514834. Sections alternées #F8E7C8 (texte #1B1303). Cartes #E9FAF4. Boutons #003968 (texte #E5F5F0). Accent #0471C4 en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## BANK-06 · Vert sapin & Vanille II

*Fond profond · Chaleureuse* — Le vert sapin pose une atmosphère de soirée ; le texte crème reste confortable et le bleu cobalt signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#003B2A` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F9E5BC` | Vanille | 20 % | bandeaux, sections alternées, pied de page | `#003B2A` |
| Texte | `#F8F2E0` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#F4BE34` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#003B2A` |
| Accent | `#256ABE` | Bleu cobalt | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#F8F2E0` |
| Surface | `#255242` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AEA998` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections vanille pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Placez le vanille derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 11.3:1, bouton 7.4:1.

```css
:root {
  --fond: #003B2A;
  --surface: #255242;
  --texte: #F8F2E0;
  --texte-doux: #AEA998;
  --section: #F9E5BC;
  --sur-section: #003B2A;
  --bouton: #F4BE34;
  --sur-bouton: #003B2A;
  --accent: #256ABE;
  --sur-accent: #F8F2E0;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BANK-06, sans autre couleur ni dégradé. Fond #003B2A, texte #F8F2E0, texte secondaire #AEA998. Sections alternées #F9E5BC (texte #003B2A). Cartes #255242. Boutons #F4BE34 (texte #003B2A). Accent #256ABE en petites touches (5 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## BANK-07 · Lin & Vert émeraude II

*Fond teinté · Sobre* — Un fond lin, doux mais coloré, porte un texte ébène très lisible ; le vert émeraude s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#D0EBDA` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#46805F` | Vert émeraude | 25 % | bandeaux, sections alternées, pied de page | `#FFFDF8` |
| Texte | `#001609` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#195A3A` | Vert forêt | 7 % | boutons d’action, une seule couleur pour tous | `#FEF0E2` |
| Accent | `#3275C8` | Pervenche | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#F1F7F3` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3E5848` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en vert émeraude. Le bouton vert forêt doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat vert émeraude par page suffit.

**Lisibilité vérifiée** : texte/fond 14.8:1, bouton 7.3:1.

```css
:root {
  --fond: #D0EBDA;
  --surface: #F1F7F3;
  --texte: #001609;
  --texte-doux: #3E5848;
  --section: #46805F;
  --sur-section: #FFFDF8;
  --bouton: #195A3A;
  --sur-bouton: #FEF0E2;
  --accent: #3275C8;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BANK-07, sans autre couleur ni dégradé. Fond #D0EBDA, texte #001609, texte secondaire #3E5848. Sections alternées #46805F (texte #FFFDF8). Cartes #F1F7F3. Boutons #195A3A (texte #FEF0E2). Accent #3275C8 en petites touches (5 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## BANK-08 · Bordeaux & Eucalyptus

*Fond blanc · Chaleureuse · Hors des sentiers (audacieuse)* — Blanc pour lire, eucalyptus pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#3C8C81` | Eucalyptus | 28 % | bandeaux, sections alternées, pied de page | `#15120F` |
| Texte | `#00221E` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#700E1D` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FAC222` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00221E` |
| Surface | `#EDF9F7` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#486A65` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau eucalyptus en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent jaune soleil sur les badges. Placez l’eucalyptus derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 16.8:1, bouton 11.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EDF9F7;
  --texte: #00221E;
  --texte-doux: #486A65;
  --section: #3C8C81;
  --sur-section: #15120F;
  --bouton: #700E1D;
  --sur-bouton: #FFFFFF;
  --accent: #FAC222;
  --sur-accent: #00221E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BANK-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #00221E, texte secondaire #486A65. Sections alternées #3C8C81 (texte #15120F). Cartes #EDF9F7. Boutons #700E1D (texte #FFFFFF). Accent #FAC222 en petites touches (4 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## BANK-09 · Vert pâle & Lagon

*Fond teinté · Premium · Hors des sentiers (audacieuse)* — Le vert pâle donne à la page une douceur colorée : elle respire, et le lagon donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CEECD8` | Vert pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#70BBD0` | Lagon | 25 % | bandeaux, sections alternées, pied de page | `#001809` |
| Texte | `#001809` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#001809` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#FBF3E1` |
| Accent | `#FEC000` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001809` |
| Surface | `#F2F9F4` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3E5A48` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Gardez le vert pâle comme fond général, une section sur deux en lagon. Le bouton ébène doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 14.6:1, bouton 16.8:1.

```css
:root {
  --fond: #CEECD8;
  --surface: #F2F9F4;
  --texte: #001809;
  --texte-doux: #3E5A48;
  --section: #70BBD0;
  --sur-section: #001809;
  --bouton: #001809;
  --sur-bouton: #FBF3E1;
  --accent: #FEC000;
  --sur-accent: #001809;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BANK-09, sans autre couleur ni dégradé. Fond #CEECD8, texte #001809, texte secondaire #3E5A48. Sections alternées #70BBD0 (texte #001809). Cartes #F2F9F4. Boutons #001809 (texte #FBF3E1). Accent #FEC000 en petites touches (5 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## BANK-10 · Vert bouteille & Turquoise

*Fond blanc · Premium · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat turquoise qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#5AA7B8` | Turquoise | 28 % | bandeaux, sections alternées, pied de page | `#00161B` |
| Texte | `#00161B` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#005D43` | Vert bouteille | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC370` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00161B` |
| Surface | `#EBF8FC` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#466066` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau turquoise en haut ou au milieu de page (et en pied de page). Bouton vert bouteille, accent jaune soleil sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 18.6:1, bouton 7.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EBF8FC;
  --texte: #00161B;
  --texte-doux: #466066;
  --section: #5AA7B8;
  --sur-section: #00161B;
  --bouton: #005D43;
  --sur-bouton: #FFFFFF;
  --accent: #FFC370;
  --sur-accent: #00161B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BANK-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #00161B, texte secondaire #466066. Sections alternées #5AA7B8 (texte #00161B). Cartes #EBF8FC. Boutons #005D43 (texte #FFFFFF). Accent #FFC370 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.
