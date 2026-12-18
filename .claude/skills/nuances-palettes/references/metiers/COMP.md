# Expertise comptable (COMP) · famille Finance, droit & conseil

Idéal pour : comptables, fiscalistes, auditeurs.

Duos de polices conseillés : REVUE (Instrument Serif + Instrument Sans), TOGE (DM Serif Display + Libre Franklin), QUOTIDIEN (Schibsted Grotesk + Schibsted Grotesk).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| COMP-01 | Vert palmier & Vert sapin II | Fond blanc | Sobre | `#FFFFFF` / `#0E3A1F` / `#21643A` |
| COMP-02 | Turquoise & Jaune soleil | Fond coloré | Minimaliste | `#52A0B0` / `#FCBE54` / `#4C1611` |
| COMP-03 | Vert palmier & Vert émeraude | Fond blanc | Premium | `#FFFFFF` / `#498261` / `#00643B` |
| COMP-04 | Menthe & Bleu marine | Fond coloré | Sobre | `#A6DDB5` / `#003D57` / `#001E0B` |
| COMP-05 | Vert sapin & Bleu ciel | Fond profond | Minimaliste | `#163825` / `#87C0E6` / `#EFD184` |
| COMP-06 | Vert sapin & Bleu pétrole | Fond blanc | Premium | `#FFFFFF` / `#006673` / `#00434C` |
| COMP-07 | Vert d'eau & Eucalyptus | Fond teinté | Sobre | `#CAE5D6` / `#4E8CAB` / `#034C31` |
| COMP-08 | Bordeaux nuit & Cacao | Fond blanc | Sobre · audacieuse | `#FFFFFF` / `#48121C` / `#230409` |
| COMP-09 | Bordeaux nuit & Bleu horizon | Fond profond | Minimaliste · audacieuse | `#490012` / `#69A8C8` / `#59CBFF` |
| COMP-10 | Lin & Acajou | Fond teinté | Minimaliste · audacieuse | `#EDE0CC` / `#852825` / `#004968` |

## COMP-01 · Vert palmier & Vert sapin II

*Fond blanc · Sobre* — Le blanc laisse toute la place au vert sapin : affirmé sans être bruyant, avec un bouton vert palmier qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#0E3A1F` | Vert sapin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#132217` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#21643A` | Vert palmier | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F9C900` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#132217` |
| Surface | `#F2F8F3` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#58695C` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sapin en haut ou au milieu de page (et en pied de page). Bouton vert palmier, accent jaune soleil sur les badges. La sobriété vient de la retenue : un seul aplat vert sapin par page suffit.

**Lisibilité vérifiée** : texte/fond 16.6:1, bouton 7.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F2F8F3;
  --texte: #132217;
  --texte-doux: #58695C;
  --section: #0E3A1F;
  --sur-section: #FFFFFF;
  --bouton: #21643A;
  --sur-bouton: #FFFFFF;
  --accent: #F9C900;
  --sur-accent: #132217;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COMP-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #132217, texte secondaire #58695C. Sections alternées #0E3A1F (texte #FFFFFF). Cartes #F2F8F3. Boutons #21643A (texte #FFFFFF). Accent #F9C900 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## COMP-02 · Turquoise & Jaune soleil

*Fond coloré · Minimaliste* — Le turquoise en plein écran fait toute l’identité ; le pétrole nuit donne la force du texte et le jaune soleil structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#52A0B0` | Turquoise | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FCBE54` | Jaune soleil | 20 % | bandeaux, sections alternées, pied de page | `#001A1F` |
| Texte | `#001A1F` | Pétrole nuit | 13 % | titres et paragraphes |  |
| Bouton | `#4C1611` | Cacao | 7 % | boutons d’action, une seule couleur pour tous | `#DDF8FE` |
| Accent | `#D14538` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#E8FAFE` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#153036` | Anthracite | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Le turquoise en fond du haut de page, puis alternez avec des sections jaune soleil. Bouton cacao, et le rouge vif une seule fois par écran. Une seule couleur vive suffit : le rouge vif devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 13.2:1.

```css
:root {
  --fond: #52A0B0;
  --surface: #E8FAFE;
  --texte: #001A1F;
  --texte-doux: #153036;
  --section: #FCBE54;
  --sur-section: #001A1F;
  --bouton: #4C1611;
  --sur-bouton: #DDF8FE;
  --accent: #D14538;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COMP-02, sans autre couleur ni dégradé. Fond #52A0B0, texte #001A1F, texte secondaire #153036. Sections alternées #FCBE54 (texte #001A1F). Cartes #E8FAFE. Boutons #4C1611 (texte #DDF8FE). Accent #D14538 en petites touches (5 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## COMP-03 · Vert palmier & Vert émeraude

*Fond blanc · Premium* — Le blanc laisse toute la place au vert émeraude : affirmé sans être bruyant, avec un bouton vert palmier qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#498261` | Vert émeraude | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#11261A` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#00643B` | Vert palmier | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F6BE00` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#11261A` |
| Surface | `#ECF7F0` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#556D5E` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert émeraude en haut ou au milieu de page (et en pied de page). Bouton vert palmier, accent jaune soleil sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 16.0:1, bouton 7.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #ECF7F0;
  --texte: #11261A;
  --texte-doux: #556D5E;
  --section: #498261;
  --sur-section: #FFFFFF;
  --bouton: #00643B;
  --sur-bouton: #FFFFFF;
  --accent: #F6BE00;
  --sur-accent: #11261A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COMP-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #11261A, texte secondaire #556D5E. Sections alternées #498261 (texte #FFFFFF). Cartes #ECF7F0. Boutons #00643B (texte #FFFFFF). Accent #F6BE00 en petites touches (4 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).

## COMP-04 · Menthe & Bleu marine

*Fond coloré · Sobre* — Le menthe en plein écran fait toute l’identité ; le vert nuit donne la force du texte et le bleu marine structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#A6DDB5` | Menthe | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003D57` | Bleu marine | 20 % | bandeaux, sections alternées, pied de page | `#E4F6E8` |
| Texte | `#001E0B` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#001E0B` | Vert nuit | 7 % | boutons d’action, une seule couleur pour tous | `#E4F6E8` |
| Accent | `#FBC300` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001E0B` |
| Surface | `#EDFBF1` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#395942` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Le menthe en fond du haut de page, puis alternez avec des sections bleu marine. Bouton vert nuit, et le jaune soleil une seule fois par écran. La sobriété vient de la retenue : un seul aplat bleu marine par page suffit.

**Lisibilité vérifiée** : texte/fond 11.4:1, bouton 15.7:1.

```css
:root {
  --fond: #A6DDB5;
  --surface: #EDFBF1;
  --texte: #001E0B;
  --texte-doux: #395942;
  --section: #003D57;
  --sur-section: #E4F6E8;
  --bouton: #001E0B;
  --sur-bouton: #E4F6E8;
  --accent: #FBC300;
  --sur-accent: #001E0B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COMP-04, sans autre couleur ni dégradé. Fond #A6DDB5, texte #001E0B, texte secondaire #395942. Sections alternées #003D57 (texte #E4F6E8). Cartes #EDFBF1. Boutons #001E0B (texte #E4F6E8). Accent #FBC300 en petites touches (5 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## COMP-05 · Vert sapin & Bleu ciel

*Fond profond · Minimaliste* — Un fond vert sapin qui reste coloré, jamais noir : élégant, avec un bleu ciel qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#163825` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#87C0E6` | Bleu ciel | 20 % | bandeaux, sections alternées, pied de page | `#163825` |
| Texte | `#EDFAF2` | Porcelaine | 12 % | titres et paragraphes |  |
| Bouton | `#EFD184` | Karité | 8 % | boutons d’action, une seule couleur pour tous | `#163825` |
| Accent | `#F7C300` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#163825` |
| Surface | `#32503E` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A2AFA7` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections bleu ciel pour les témoignages ou les prix. Le bouton karité est la seule zone claire et vive. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 12.0:1, bouton 8.7:1.

```css
:root {
  --fond: #163825;
  --surface: #32503E;
  --texte: #EDFAF2;
  --texte-doux: #A2AFA7;
  --section: #87C0E6;
  --sur-section: #163825;
  --bouton: #EFD184;
  --sur-bouton: #163825;
  --accent: #F7C300;
  --sur-accent: #163825;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COMP-05, sans autre couleur ni dégradé. Fond #163825, texte #EDFAF2, texte secondaire #A2AFA7. Sections alternées #87C0E6 (texte #163825). Cartes #32503E. Boutons #EFD184 (texte #163825). Accent #F7C300 en petites touches (5 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## COMP-06 · Vert sapin & Bleu pétrole

*Fond blanc · Premium* — Le blanc laisse toute la place au bleu pétrole : affirmé sans être bruyant, avec un bouton vert sapin qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#006673` | Bleu pétrole | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#001A1E` | Pétrole nuit | 12 % | titres et paragraphes |  |
| Bouton | `#00434C` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D03D41` | Hibiscus | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#EBF8FB` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#476368` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu pétrole en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent hibiscus sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 18.0:1, bouton 11.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EBF8FB;
  --texte: #001A1E;
  --texte-doux: #476368;
  --section: #006673;
  --sur-section: #FFFFFF;
  --bouton: #00434C;
  --sur-bouton: #FFFFFF;
  --accent: #D03D41;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COMP-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001A1E, texte secondaire #476368. Sections alternées #006673 (texte #FFFFFF). Cartes #EBF8FB. Boutons #00434C (texte #FFFFFF). Accent #D03D41 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## COMP-07 · Vert d'eau & Eucalyptus

*Fond teinté · Sobre* — Un fond vert d’eau, doux mais coloré, porte un texte bleu abysse très lisible ; l’eucalyptus s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CAE5D6` | Vert d'eau | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#4E8CAB` | Eucalyptus | 25 % | bandeaux, sections alternées, pied de page | `#001925` |
| Texte | `#001925` | Bleu abysse | 13 % | titres et paragraphes |  |
| Bouton | `#034C31` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#F7F1DB` |
| Accent | `#F6BE00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001925` |
| Surface | `#F2F9F5` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3C5866` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Gardez le vert d’eau comme fond général, une section sur deux en eucalyptus. Le bouton vert bouteille doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat eucalyptus par page suffit.

**Lisibilité vérifiée** : texte/fond 13.5:1, bouton 8.9:1.

```css
:root {
  --fond: #CAE5D6;
  --surface: #F2F9F5;
  --texte: #001925;
  --texte-doux: #3C5866;
  --section: #4E8CAB;
  --sur-section: #001925;
  --bouton: #034C31;
  --sur-bouton: #F7F1DB;
  --accent: #F6BE00;
  --sur-accent: #001925;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COMP-07, sans autre couleur ni dégradé. Fond #CAE5D6, texte #001925, texte secondaire #3C5866. Sections alternées #4E8CAB (texte #001925). Cartes #F2F9F5. Boutons #034C31 (texte #F7F1DB). Accent #F6BE00 en petites touches (5 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).

## COMP-08 · Bordeaux nuit & Cacao

*Fond blanc · Sobre · Hors des sentiers (audacieuse)* — Blanc pour lire, cacao pour marquer, vert jade pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#48121C` | Cacao | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#230409` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#230409` | Bordeaux nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#009D8D` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#230409` |
| Surface | `#FFF3F4` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#744C50` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau cacao en haut ou au milieu de page (et en pied de page). Bouton bordeaux nuit, accent vert jade sur les badges. La sobriété vient de la retenue : un seul aplat cacao par page suffit.

**Lisibilité vérifiée** : texte/fond 19.2:1, bouton 19.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF3F4;
  --texte: #230409;
  --texte-doux: #744C50;
  --section: #48121C;
  --sur-section: #FFFFFF;
  --bouton: #230409;
  --sur-bouton: #FFFFFF;
  --accent: #009D8D;
  --sur-accent: #230409;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COMP-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #230409, texte secondaire #744C50. Sections alternées #48121C (texte #FFFFFF). Cartes #FFF3F4. Boutons #230409 (texte #FFFFFF). Accent #009D8D en petites touches (4 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## COMP-09 · Bordeaux nuit & Bleu horizon

*Fond profond · Minimaliste · Hors des sentiers (audacieuse)* — Le bordeaux nuit pose une atmosphère de soirée ; le texte crème reste confortable et le vert jade signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#490012` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#69A8C8` | Bleu horizon | 20 % | bandeaux, sections alternées, pied de page | `#490012` |
| Texte | `#FFF2DE` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#59CBFF` | Bleu ciel | 8 % | boutons d’action, une seule couleur pour tous | `#490012` |
| Accent | `#009892` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#490012` |
| Surface | `#64242C` | Bordeaux | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AEA290` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections bleu horizon pour les témoignages ou les prix. Le bouton bleu ciel est la seule zone claire et vive. Une seule couleur vive suffit : le vert jade devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 14.7:1, bouton 8.8:1.

```css
:root {
  --fond: #490012;
  --surface: #64242C;
  --texte: #FFF2DE;
  --texte-doux: #AEA290;
  --section: #69A8C8;
  --sur-section: #490012;
  --bouton: #59CBFF;
  --sur-bouton: #490012;
  --accent: #009892;
  --sur-accent: #490012;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COMP-09, sans autre couleur ni dégradé. Fond #490012, texte #FFF2DE, texte secondaire #AEA290. Sections alternées #69A8C8 (texte #490012). Cartes #64242C. Boutons #59CBFF (texte #490012). Accent #009892 en petites touches (5 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## COMP-10 · Lin & Acajou

*Fond teinté · Minimaliste · Hors des sentiers (audacieuse)* — Un fond lin, doux mais coloré, porte un texte bordeaux nuit très lisible ; l’acajou s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#EDE0CC` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#852825` | Acajou | 25 % | bandeaux, sections alternées, pied de page | `#F6F1DC` |
| Texte | `#240807` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#004968` | Bleu pétrole | 7 % | boutons d’action, une seule couleur pour tous | `#F6F1DC` |
| Accent | `#009A8D` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#240807` |
| Surface | `#F9F6F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6B4844` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en acajou. Le bouton bleu pétrole doit être le seul élément de sa couleur. Une seule couleur vive suffit : le vert jade devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 14.5:1, bouton 8.6:1.

```css
:root {
  --fond: #EDE0CC;
  --surface: #F9F6F1;
  --texte: #240807;
  --texte-doux: #6B4844;
  --section: #852825;
  --sur-section: #F6F1DC;
  --bouton: #004968;
  --sur-bouton: #F6F1DC;
  --accent: #009A8D;
  --sur-accent: #240807;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COMP-10, sans autre couleur ni dégradé. Fond #EDE0CC, texte #240807, texte secondaire #6B4844. Sections alternées #852825 (texte #F6F1DC). Cartes #F9F6F1. Boutons #004968 (texte #F6F1DC). Accent #009A8D en petites touches (5 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).
