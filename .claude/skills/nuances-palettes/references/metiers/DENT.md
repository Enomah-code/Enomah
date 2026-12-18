# Cabinet dentaire (DENT) · famille Santé & bien-être

Idéal pour : dentistes, orthodontistes.

Duos de polices conseillés : SOIN (Lexend + Lexend), COMPTINE (Fredoka + Atkinson Hyperlegible), RESEAU (Red Hat Display + Red Hat Text).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| DENT-01 | Bleu glacier & Eucalyptus II | Fond teinté | Douce | `#C5E4E5` / `#429597` / `#005B67` |
| DENT-02 | Vert pâle & Vert jade II | Fond teinté | Sobre | `#D4ECDB` / `#6EA580` / `#004A4D` |
| DENT-03 | Vert nuit & Aqua | Fond profond | Minimaliste | `#002B1A` / `#8BDBD3` / `#F1C955` |
| DENT-04 | Bleu pétrole & Eucalyptus II | Fond blanc | Douce | `#FFFFFF` / `#398D8C` / `#006060` |
| DENT-05 | Turquoise & Vert sapin | Fond coloré | Sobre | `#4E9EAA` / `#013E3E` / `#5C160C` |
| DENT-06 | Vert sapin & Vanille III | Fond profond | Minimaliste | `#003222` / `#F5E4BC` / `#65CFC5` |
| DENT-07 | Bleu pétrole & Vert sapin III | Fond blanc | Douce | `#FFFFFF` / `#00403C` / `#005F5A` |
| DENT-08 | Vert sapin & Bleu horizon III | Fond blanc | Douce · audacieuse | `#FFFFFF` / `#60A1BF` / `#003E24` |
| DENT-09 | Eucalyptus & Bleu glacier | Fond coloré | Sobre · audacieuse | `#4E90AD` / `#D1E4DB` / `#000000` |
| DENT-10 | Vert bouteille & Bleu canard | Fond blanc | Douce · audacieuse | `#FFFFFF` / `#006D8A` / `#00475C` |

## DENT-01 · Bleu glacier & Eucalyptus II

*Fond teinté · Douce* — Fond bleu glacier pour la lecture, aplats eucalyptus pour les moments forts, turquoise vive pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C5E4E5` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#429597` | Eucalyptus | 25 % | bandeaux, sections alternées, pied de page | `#0A2021` |
| Texte | `#0A2021` | Pétrole nuit | 13 % | titres et paragraphes |  |
| Bouton | `#005B67` | Bleu pétrole | 7 % | boutons d’action, une seule couleur pour tous | `#E1F6F6` |
| Accent | `#62E49A` | Turquoise vive | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0A2021` |
| Surface | `#F0F8F8` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#465D5E` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en eucalyptus. Le bouton bleu pétrole doit être le seul élément de sa couleur. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 12.6:1, bouton 7.0:1.

```css
:root {
  --fond: #C5E4E5;
  --surface: #F0F8F8;
  --texte: #0A2021;
  --texte-doux: #465D5E;
  --section: #429597;
  --sur-section: #0A2021;
  --bouton: #005B67;
  --sur-bouton: #E1F6F6;
  --accent: #62E49A;
  --sur-accent: #0A2021;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DENT-01, sans autre couleur ni dégradé. Fond #C5E4E5, texte #0A2021, texte secondaire #465D5E. Sections alternées #429597 (texte #0A2021). Cartes #F0F8F8. Boutons #005B67 (texte #E1F6F6). Accent #62E49A en petites touches (5 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## DENT-02 · Vert pâle & Vert jade II

*Fond teinté · Sobre* — Le vert pâle donne à la page une douceur colorée : elle respire, et le vert jade donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#D4ECDB` | Vert pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#6EA580` | Vert jade | 25 % | bandeaux, sections alternées, pied de page | `#002728` |
| Texte | `#002728` | Pétrole nuit | 13 % | titres et paragraphes |  |
| Bouton | `#004A4D` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#FFF3E2` |
| Accent | `#FFC753` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002728` |
| Surface | `#F3F9F5` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#416667` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo COMPTINE) : titres **Fredoka** 600, texte **Atkinson Hyperlegible** 400. Lien : https://fonts.googleapis.com/css2?family=Fredoka:wght@600&family=Atkinson+Hyperlegible:wght@400;700&display=swap

**Comment faire** : Gardez le vert pâle comme fond général, une section sur deux en vert jade. Le bouton vert bouteille doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat vert jade par page suffit.

**Lisibilité vérifiée** : texte/fond 12.7:1, bouton 9.2:1.

```css
:root {
  --fond: #D4ECDB;
  --surface: #F3F9F5;
  --texte: #002728;
  --texte-doux: #416667;
  --section: #6EA580;
  --sur-section: #002728;
  --bouton: #004A4D;
  --sur-bouton: #FFF3E2;
  --accent: #FFC753;
  --sur-accent: #002728;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DENT-02, sans autre couleur ni dégradé. Fond #D4ECDB, texte #002728, texte secondaire #416667. Sections alternées #6EA580 (texte #002728). Cartes #F3F9F5. Boutons #004A4D (texte #FFF3E2). Accent #FFC753 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fredoka 600, texte Atkinson Hyperlegible 400.

## DENT-03 · Vert nuit & Aqua

*Fond profond · Minimaliste* — Le vert nuit pose une atmosphère de soirée ; le texte menthe pâle reste confortable et le jaune soleil signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002B1A` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#8BDBD3` | Aqua | 20 % | bandeaux, sections alternées, pied de page | `#002B1A` |
| Texte | `#E8F7EF` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#F1C955` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#002B1A` |
| Accent | `#F0C128` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002B1A` |
| Surface | `#214433` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#99A7A0` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections aqua pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 14.0:1, bouton 9.7:1.

```css
:root {
  --fond: #002B1A;
  --surface: #214433;
  --texte: #E8F7EF;
  --texte-doux: #99A7A0;
  --section: #8BDBD3;
  --sur-section: #002B1A;
  --bouton: #F1C955;
  --sur-bouton: #002B1A;
  --accent: #F0C128;
  --sur-accent: #002B1A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DENT-03, sans autre couleur ni dégradé. Fond #002B1A, texte #E8F7EF, texte secondaire #99A7A0. Sections alternées #8BDBD3 (texte #002B1A). Cartes #214433. Boutons #F1C955 (texte #002B1A). Accent #F0C128 en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## DENT-04 · Bleu pétrole & Eucalyptus II

*Fond blanc · Douce* — Le blanc laisse toute la place au eucalyptus : affirmé sans être bruyant, avec un bouton bleu pétrole qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#398D8C` | Eucalyptus | 28 % | bandeaux, sections alternées, pied de page | `#001414` |
| Texte | `#001414` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#006060` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#6CC991` | Vert menthe vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001414` |
| Surface | `#EBF7F7` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#465E5E` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau eucalyptus en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent vert menthe vif sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 7.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EBF7F7;
  --texte: #001414;
  --texte-doux: #465E5E;
  --section: #398D8C;
  --sur-section: #001414;
  --bouton: #006060;
  --sur-bouton: #FFFFFF;
  --accent: #6CC991;
  --sur-accent: #001414;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DENT-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001414, texte secondaire #465E5E. Sections alternées #398D8C (texte #001414). Cartes #EBF7F7. Boutons #006060 (texte #FFFFFF). Accent #6CC991 en petites touches (4 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## DENT-05 · Turquoise & Vert sapin

*Fond coloré · Sobre* — Le turquoise en plein écran fait toute l’identité ; l’ébène donne la force du texte et le vert sapin structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#4E9EAA` | Turquoise | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#013E3E` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#E0FAFE` |
| Texte | `#001616` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#5C160C` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#E0FAFE` |
| Accent | `#DA4A35` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#E8FAFD` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#142D2D` | Anthracite | — | légendes, dates, textes secondaires |  |

**Polices** (duo COMPTINE) : titres **Fredoka** 600, texte **Atkinson Hyperlegible** 400. Lien : https://fonts.googleapis.com/css2?family=Fredoka:wght@600&family=Atkinson+Hyperlegible:wght@400;700&display=swap

**Comment faire** : Le turquoise en fond du haut de page, puis alternez avec des sections vert sapin. Bouton bordeaux, et le rouge vif une seule fois par écran. La sobriété vient de la retenue : un seul aplat vert sapin par page suffit.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 12.2:1.

```css
:root {
  --fond: #4E9EAA;
  --surface: #E8FAFD;
  --texte: #001616;
  --texte-doux: #142D2D;
  --section: #013E3E;
  --sur-section: #E0FAFE;
  --bouton: #5C160C;
  --sur-bouton: #E0FAFE;
  --accent: #DA4A35;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DENT-05, sans autre couleur ni dégradé. Fond #4E9EAA, texte #001616, texte secondaire #142D2D. Sections alternées #013E3E (texte #E0FAFE). Cartes #E8FAFD. Boutons #5C160C (texte #E0FAFE). Accent #DA4A35 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fredoka 600, texte Atkinson Hyperlegible 400.

## DENT-06 · Vert sapin & Vanille III

*Fond profond · Minimaliste* — Le vert sapin pose une atmosphère de soirée ; le texte crème reste confortable et le jaune soleil signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#003222` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F5E4BC` | Vanille | 20 % | bandeaux, sections alternées, pied de page | `#003222` |
| Texte | `#FBF4E4` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#65CFC5` | Aqua | 8 % | boutons d’action, une seule couleur pour tous | `#003222` |
| Accent | `#EEC535` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#003222` |
| Surface | `#224939` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#ADA697` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections vanille pour les témoignages ou les prix. Le bouton aqua est la seule zone claire et vive. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 13.0:1, bouton 7.6:1.

```css
:root {
  --fond: #003222;
  --surface: #224939;
  --texte: #FBF4E4;
  --texte-doux: #ADA697;
  --section: #F5E4BC;
  --sur-section: #003222;
  --bouton: #65CFC5;
  --sur-bouton: #003222;
  --accent: #EEC535;
  --sur-accent: #003222;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DENT-06, sans autre couleur ni dégradé. Fond #003222, texte #FBF4E4, texte secondaire #ADA697. Sections alternées #F5E4BC (texte #003222). Cartes #224939. Boutons #65CFC5 (texte #003222). Accent #EEC535 en petites touches (5 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## DENT-07 · Bleu pétrole & Vert sapin III

*Fond blanc · Douce* — Blanc pour lire, vert sapin pour marquer, vert menthe vif pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00403C` | Vert sapin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#001412` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#005F5A` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#57CE94` | Vert menthe vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001412` |
| Surface | `#EFF7F6` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#465E5B` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sapin en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent vert menthe vif sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 7.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF7F6;
  --texte: #001412;
  --texte-doux: #465E5B;
  --section: #00403C;
  --sur-section: #FFFFFF;
  --bouton: #005F5A;
  --sur-bouton: #FFFFFF;
  --accent: #57CE94;
  --sur-accent: #001412;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DENT-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001412, texte secondaire #465E5B. Sections alternées #00403C (texte #FFFFFF). Cartes #EFF7F6. Boutons #005F5A (texte #FFFFFF). Accent #57CE94 en petites touches (4 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## DENT-08 · Vert sapin & Bleu horizon III

*Fond blanc · Douce · Hors des sentiers (audacieuse)* — Blanc pour lire, bleu horizon pour marquer, saumon pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#60A1BF` | Bleu horizon | 28 % | bandeaux, sections alternées, pied de page | `#002635` |
| Texte | `#002635` | Bleu nuit | 12 % | titres et paragraphes |  |
| Bouton | `#003E24` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFA087` | Saumon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002635` |
| Surface | `#EFF8FD` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#486D7E` | Bleu acier | — | légendes, dates, textes secondaires |  |

**Polices** (duo COMPTINE) : titres **Fredoka** 600, texte **Atkinson Hyperlegible** 400. Lien : https://fonts.googleapis.com/css2?family=Fredoka:wght@600&family=Atkinson+Hyperlegible:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu horizon en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent saumon sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 15.8:1, bouton 12.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF8FD;
  --texte: #002635;
  --texte-doux: #486D7E;
  --section: #60A1BF;
  --sur-section: #002635;
  --bouton: #003E24;
  --sur-bouton: #FFFFFF;
  --accent: #FFA087;
  --sur-accent: #002635;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DENT-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #002635, texte secondaire #486D7E. Sections alternées #60A1BF (texte #002635). Cartes #EFF8FD. Boutons #003E24 (texte #FFFFFF). Accent #FFA087 en petites touches (4 % de l’écran). Polices Google Fonts : titres Fredoka 600, texte Atkinson Hyperlegible 400.

## DENT-09 · Eucalyptus & Bleu glacier

*Fond coloré · Sobre · Hors des sentiers (audacieuse)* — L’eucalyptus occupe l’espace comme une affiche ; le brique n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#4E90AD` | Eucalyptus | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D1E4DB` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#000000` |
| Texte | `#000000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000000` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#ECF8FF` |
| Accent | `#C5433F` | Brique | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#F0FAFF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1A1A1A` | Brun nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : L’eucalyptus en fond du haut de page, puis alternez avec des sections bleu glacier. Bouton ébène, et le brique une seule fois par écran. La sobriété vient de la retenue : un seul aplat bleu glacier par page suffit.

**Lisibilité vérifiée** : texte/fond 5.9:1, bouton 19.4:1.

```css
:root {
  --fond: #4E90AD;
  --surface: #F0FAFF;
  --texte: #000000;
  --texte-doux: #1A1A1A;
  --section: #D1E4DB;
  --sur-section: #000000;
  --bouton: #000000;
  --sur-bouton: #ECF8FF;
  --accent: #C5433F;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DENT-09, sans autre couleur ni dégradé. Fond #4E90AD, texte #000000, texte secondaire #1A1A1A. Sections alternées #D1E4DB (texte #000000). Cartes #F0FAFF. Boutons #000000 (texte #ECF8FF). Accent #C5433F en petites touches (5 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## DENT-10 · Vert bouteille & Bleu canard

*Fond blanc · Douce · Hors des sentiers (audacieuse)* — Blanc pour lire, bleu canard pour marquer, corail pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#006D8A` | Bleu canard | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#00161F` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#00475C` | Vert bouteille | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FF8262` | Corail | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00161F` |
| Surface | `#ECF7FC` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#46606B` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu canard en haut ou au milieu de page (et en pied de page). Bouton vert bouteille, accent corail sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 18.5:1, bouton 10.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #ECF7FC;
  --texte: #00161F;
  --texte-doux: #46606B;
  --section: #006D8A;
  --sur-section: #FFFFFF;
  --bouton: #00475C;
  --sur-bouton: #FFFFFF;
  --accent: #FF8262;
  --sur-accent: #00161F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DENT-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #00161F, texte secondaire #46606B. Sections alternées #006D8A (texte #FFFFFF). Cartes #ECF7FC. Boutons #00475C (texte #FFFFFF). Accent #FF8262 en petites touches (4 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.
