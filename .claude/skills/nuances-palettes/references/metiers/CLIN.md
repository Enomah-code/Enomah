# Clinique & centre médical (CLIN) · famille Santé & bien-être

Idéal pour : cliniques, laboratoires, cabinets médicaux.

Duos de polices conseillés : SOIN (Lexend + Lexend), RESEAU (Red Hat Display + Red Hat Text), SEVE (Fraunces + Figtree).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| CLIN-01 | Vert bouteille & Sarcelle | Fond blanc | Douce | `#FFFFFF` / `#247B7E` / `#004A4C` |
| CLIN-02 | Aqua & Vert sapin | Fond coloré | Sobre | `#7ED0CE` / `#0B3623` / `#034767` |
| CLIN-03 | Bleu pétrole & Vert sapin II | Fond blanc | Douce | `#FFFFFF` / `#004349` / `#00614C` |
| CLIN-04 | Vert sapin & Eucalyptus | Fond blanc | Sobre | `#FFFFFF` / `#4A9C9E` / `#004143` |
| CLIN-05 | Bleu glacier & Bleu horizon III | Fond teinté | Douce | `#C1E9ED` / `#6F9DC7` / `#1B4E78` |
| CLIN-06 | Vert sapin & Bleu glacier III | Fond profond | Sobre | `#00321E` / `#B7DEFC` / `#DFC375` |
| CLIN-07 | Bleu ciel & Vert sapin | Fond coloré | Douce | `#A1D9FF` / `#014042` / `#692B2A` |
| CLIN-08 | Vert nuit & Bleu glacier | Fond profond | Sobre · audacieuse | `#00261C` / `#B9EEF9` / `#FFC39A` |
| CLIN-09 | Bleu pétrole & Vert palmier | Fond blanc | Douce · audacieuse | `#FFFFFF` / `#00705E` / `#005062` |
| CLIN-10 | Vert d'eau & Bleu canard | Fond teinté | Douce · audacieuse | `#CBE4D6` / `#1B6F80` / `#005738` |

## CLIN-01 · Vert bouteille & Sarcelle

*Fond blanc · Douce* — Un fond blanc net pour lire, et un grand aplat sarcelle qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#247B7E` | Sarcelle | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#051919` | Pétrole nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004A4C` | Vert bouteille | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#0071A9` | Bleu canard | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#E9F7F7` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4C6262` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau sarcelle en haut ou au milieu de page (et en pied de page). Bouton vert bouteille, accent bleu canard sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 18.1:1, bouton 10.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #E9F7F7;
  --texte: #051919;
  --texte-doux: #4C6262;
  --section: #247B7E;
  --sur-section: #FFFFFF;
  --bouton: #004A4C;
  --sur-bouton: #FFFFFF;
  --accent: #0071A9;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CLIN-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #051919, texte secondaire #4C6262. Sections alternées #247B7E (texte #FFFFFF). Cartes #E9F7F7. Boutons #004A4C (texte #FFFFFF). Accent #0071A9 en petites touches (4 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## CLIN-02 · Aqua & Vert sapin

*Fond coloré · Sobre* — L’aqua en plein écran fait toute l’identité ; le pétrole nuit donne la force du texte et le vert sapin structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#7ED0CE` | Aqua | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#0B3623` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#E0F9F8` |
| Texte | `#041919` | Pétrole nuit | 13 % | titres et paragraphes |  |
| Bouton | `#034767` | Bleu indigo | 7 % | boutons d’action, une seule couleur pour tous | `#E0F9F8` |
| Accent | `#007EB3` | Bleu canard | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#E7FAF9` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#384F4F` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : L’aqua en fond du haut de page, puis alternez avec des sections vert sapin. Bouton bleu indigo, et le bleu canard une seule fois par écran. La sobriété vient de la retenue : un seul aplat vert sapin par page suffit.

**Lisibilité vérifiée** : texte/fond 10.2:1, bouton 9.1:1.

```css
:root {
  --fond: #7ED0CE;
  --surface: #E7FAF9;
  --texte: #041919;
  --texte-doux: #384F4F;
  --section: #0B3623;
  --sur-section: #E0F9F8;
  --bouton: #034767;
  --sur-bouton: #E0F9F8;
  --accent: #007EB3;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CLIN-02, sans autre couleur ni dégradé. Fond #7ED0CE, texte #041919, texte secondaire #384F4F. Sections alternées #0B3623 (texte #E0F9F8). Cartes #E7FAF9. Boutons #034767 (texte #E0F9F8). Accent #007EB3 en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## CLIN-03 · Bleu pétrole & Vert sapin II

*Fond blanc · Douce* — Le blanc laisse toute la place au vert sapin : affirmé sans être bruyant, avec un bouton bleu pétrole qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#004349` | Vert sapin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#001719` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#00614C` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#0076B8` | Bleu canard | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#E9F7F8` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#466163` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sapin en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent bleu canard sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 18.5:1, bouton 7.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #E9F7F8;
  --texte: #001719;
  --texte-doux: #466163;
  --section: #004349;
  --sur-section: #FFFFFF;
  --bouton: #00614C;
  --sur-bouton: #FFFFFF;
  --accent: #0076B8;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CLIN-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001719, texte secondaire #466163. Sections alternées #004349 (texte #FFFFFF). Cartes #E9F7F8. Boutons #00614C (texte #FFFFFF). Accent #0076B8 en petites touches (4 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## CLIN-04 · Vert sapin & Eucalyptus

*Fond blanc · Sobre* — Blanc pour lire, eucalyptus pour marquer, bleu azur pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#4A9C9E` | Eucalyptus | 28 % | bandeaux, sections alternées, pied de page | `#001718` |
| Texte | `#001718` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#004143` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#008CCB` | Bleu azur | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001718` |
| Surface | `#ECFAFA` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#466162` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau eucalyptus en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent bleu azur sur les badges. La sobriété vient de la retenue : un seul aplat eucalyptus par page suffit.

**Lisibilité vérifiée** : texte/fond 18.5:1, bouton 11.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #ECFAFA;
  --texte: #001718;
  --texte-doux: #466162;
  --section: #4A9C9E;
  --sur-section: #001718;
  --bouton: #004143;
  --sur-bouton: #FFFFFF;
  --accent: #008CCB;
  --sur-accent: #001718;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CLIN-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001718, texte secondaire #466162. Sections alternées #4A9C9E (texte #001718). Cartes #ECFAFA. Boutons #004143 (texte #FFFFFF). Accent #008CCB en petites touches (4 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## CLIN-05 · Bleu glacier & Bleu horizon III

*Fond teinté · Douce* — Un fond bleu glacier, doux mais coloré, porte un texte bleu abysse très lisible ; le bleu horizon s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C1E9ED` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#6F9DC7` | Bleu horizon | 25 % | bandeaux, sections alternées, pied de page | `#05131F` |
| Texte | `#05131F` | Bleu abysse | 13 % | titres et paragraphes |  |
| Bouton | `#1B4E78` | Bleu indigo | 7 % | boutons d’action, une seule couleur pour tous | `#EBF5FF` |
| Accent | `#D13234` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#EEF7F8` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#425362` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en bleu horizon. Le bouton bleu indigo doit être le seul élément de sa couleur. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 14.4:1, bouton 7.9:1.

```css
:root {
  --fond: #C1E9ED;
  --surface: #EEF7F8;
  --texte: #05131F;
  --texte-doux: #425362;
  --section: #6F9DC7;
  --sur-section: #05131F;
  --bouton: #1B4E78;
  --sur-bouton: #EBF5FF;
  --accent: #D13234;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CLIN-05, sans autre couleur ni dégradé. Fond #C1E9ED, texte #05131F, texte secondaire #425362. Sections alternées #6F9DC7 (texte #05131F). Cartes #EEF7F8. Boutons #1B4E78 (texte #EBF5FF). Accent #D13234 en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## CLIN-06 · Vert sapin & Bleu glacier III

*Fond profond · Sobre* — Un fond vert sapin qui reste coloré, jamais noir : élégant, avec un bleu glacier qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#00321E` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#B7DEFC` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#00321E` |
| Texte | `#F9F1DF` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#DFC375` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#00321E` |
| Accent | `#EABB00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00321E` |
| Surface | `#234B37` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#ACA494` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections bleu glacier pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. La sobriété vient de la retenue : un seul aplat bleu glacier par page suffit.

**Lisibilité vérifiée** : texte/fond 12.7:1, bouton 8.3:1.

```css
:root {
  --fond: #00321E;
  --surface: #234B37;
  --texte: #F9F1DF;
  --texte-doux: #ACA494;
  --section: #B7DEFC;
  --sur-section: #00321E;
  --bouton: #DFC375;
  --sur-bouton: #00321E;
  --accent: #EABB00;
  --sur-accent: #00321E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CLIN-06, sans autre couleur ni dégradé. Fond #00321E, texte #F9F1DF, texte secondaire #ACA494. Sections alternées #B7DEFC (texte #00321E). Cartes #234B37. Boutons #DFC375 (texte #00321E). Accent #EABB00 en petites touches (5 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## CLIN-07 · Bleu ciel & Vert sapin

*Fond coloré · Douce* — Le bleu ciel occupe l’espace comme une affiche ; le brique n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#A1D9FF` | Bleu ciel | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#014042` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#E6F4FE` |
| Texte | `#061F2E` | Encre | 13 % | titres et paragraphes |  |
| Bouton | `#692B2A` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#E6F4FE` |
| Accent | `#C44647` | Brique | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#E9F6FF` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3F596A` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Le bleu ciel en fond du haut de page, puis alternez avec des sections vert sapin. Bouton bordeaux, et le brique une seule fois par écran. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 11.2:1, bouton 9.5:1.

```css
:root {
  --fond: #A1D9FF;
  --surface: #E9F6FF;
  --texte: #061F2E;
  --texte-doux: #3F596A;
  --section: #014042;
  --sur-section: #E6F4FE;
  --bouton: #692B2A;
  --sur-bouton: #E6F4FE;
  --accent: #C44647;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CLIN-07, sans autre couleur ni dégradé. Fond #A1D9FF, texte #061F2E, texte secondaire #3F596A. Sections alternées #014042 (texte #E6F4FE). Cartes #E9F6FF. Boutons #692B2A (texte #E6F4FE). Accent #C44647 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## CLIN-08 · Vert nuit & Bleu glacier

*Fond profond · Sobre · Hors des sentiers (audacieuse)* — Le vert nuit profond crée une ambiance feutrée ; le pêche du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#00261C` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#B9EEF9` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#00261C` |
| Texte | `#FCF6E9` | Ivoire | 12 % | titres et paragraphes |  |
| Bouton | `#FFC39A` | Pêche | 8 % | boutons d’action, une seule couleur pour tous | `#00261C` |
| Accent | `#FFAF78` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00261C` |
| Surface | `#1D3D33` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A9A397` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections bleu glacier pour les témoignages ou les prix. Le bouton pêche est la seule zone claire et vive. La sobriété vient de la retenue : un seul aplat bleu glacier par page suffit.

**Lisibilité vérifiée** : texte/fond 15.1:1, bouton 10.5:1.

```css
:root {
  --fond: #00261C;
  --surface: #1D3D33;
  --texte: #FCF6E9;
  --texte-doux: #A9A397;
  --section: #B9EEF9;
  --sur-section: #00261C;
  --bouton: #FFC39A;
  --sur-bouton: #00261C;
  --accent: #FFAF78;
  --sur-accent: #00261C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CLIN-08, sans autre couleur ni dégradé. Fond #00261C, texte #FCF6E9, texte secondaire #A9A397. Sections alternées #B9EEF9 (texte #00261C). Cartes #1D3D33. Boutons #FFC39A (texte #00261C). Accent #FFAF78 en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## CLIN-09 · Bleu pétrole & Vert palmier

*Fond blanc · Douce · Hors des sentiers (audacieuse)* — Blanc pour lire, vert palmier pour marquer, abricot pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00705E` | Vert palmier | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#071B16` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#005062` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFB781` | Abricot | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#071B16` |
| Surface | `#EEF8F5` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4E645D` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert palmier en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent abricot sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 17.8:1, bouton 9.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF8F5;
  --texte: #071B16;
  --texte-doux: #4E645D;
  --section: #00705E;
  --sur-section: #FFFFFF;
  --bouton: #005062;
  --sur-bouton: #FFFFFF;
  --accent: #FFB781;
  --sur-accent: #071B16;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CLIN-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #071B16, texte secondaire #4E645D. Sections alternées #00705E (texte #FFFFFF). Cartes #EEF8F5. Boutons #005062 (texte #FFFFFF). Accent #FFB781 en petites touches (4 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## CLIN-10 · Vert d'eau & Bleu canard

*Fond teinté · Douce · Hors des sentiers (audacieuse)* — Fond vert d’eau pour la lecture, aplats bleu canard pour les moments forts, abricot pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CBE4D6` | Vert d'eau | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#1B6F80` | Bleu canard | 25 % | bandeaux, sections alternées, pied de page | `#E9F6FA` |
| Texte | `#001D10` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#005738` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#E9F6FA` |
| Accent | `#FFB6A1` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001D10` |
| Surface | `#EFF6F2` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3D5C4C` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Gardez le vert d’eau comme fond général, une section sur deux en bleu canard. Le bouton vert bouteille doit être le seul élément de sa couleur. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 13.2:1, bouton 7.9:1.

```css
:root {
  --fond: #CBE4D6;
  --surface: #EFF6F2;
  --texte: #001D10;
  --texte-doux: #3D5C4C;
  --section: #1B6F80;
  --sur-section: #E9F6FA;
  --bouton: #005738;
  --sur-bouton: #E9F6FA;
  --accent: #FFB6A1;
  --sur-accent: #001D10;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CLIN-10, sans autre couleur ni dégradé. Fond #CBE4D6, texte #001D10, texte secondaire #3D5C4C. Sections alternées #1B6F80 (texte #E9F6FA). Cartes #EFF6F2. Boutons #005738 (texte #E9F6FA). Accent #FFB6A1 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.
