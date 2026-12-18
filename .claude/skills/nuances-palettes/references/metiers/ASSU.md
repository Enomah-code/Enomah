# Assurance & mutuelle (ASSU) · famille Finance, droit & conseil

Idéal pour : assureurs, mutuelles de santé.

Duos de polices conseillés : RESEAU (Red Hat Display + Red Hat Text), SOIN (Lexend + Lexend), TOGE (DM Serif Display + Libre Franklin).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| ASSU-01 | Bleu ciel & Menthe pâle | Fond coloré | Sobre | `#7EBADD` / `#CFF0E6` / `#571C0E` |
| ASSU-02 | Vert sapin & Bleu glacier II | Fond profond | Douce | `#073824` / `#C8EBFB` / `#6CB7D8` |
| ASSU-03 | Bordeaux & Bleu denim | Fond blanc | Premium | `#FFFFFF` / `#005B88` / `#5E000E` |
| ASSU-04 | Bleu pétrole & Bleu horizon | Fond blanc | Sobre | `#FFFFFF` / `#71B3D1` / `#005671` |
| ASSU-05 | Sable & Bleu horizon | Fond teinté | Douce | `#E8DBC7` / `#5F92B7` / `#2F1510` |
| ASSU-06 | Bleu horizon & Cacao | Fond coloré | Premium | `#6F99C5` / `#421212` / `#00513F` |
| ASSU-07 | Vert nuit & Bleu horizon | Fond profond | Sobre | `#002312` / `#6FB2CF` / `#8DDBFD` |
| ASSU-08 | Vert sapin & Vert sauge | Fond blanc | Douce · audacieuse | `#FFFFFF` / `#87AD7D` / `#0E3B00` |
| ASSU-09 | Bleu pétrole & Vert sapin | Fond blanc | Douce · audacieuse | `#FFFFFF` / `#003F3F` / `#006261` |
| ASSU-10 | Bleu glacier & Sarcelle II | Fond teinté | Douce · audacieuse | `#CFE4F6` / `#237A78` / `#105A58` |

## ASSU-01 · Bleu ciel & Menthe pâle

*Fond coloré · Sobre* — Un grand aplat bleu ciel : la marque est reconnaissable de loin. Le menthe pâle calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#7EBADD` | Bleu ciel | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#CFF0E6` | Menthe pâle | 20 % | bandeaux, sections alternées, pied de page | `#00121E` |
| Texte | `#00121E` | Bleu abysse | 13 % | titres et paragraphes |  |
| Bouton | `#571C0E` | Chocolat | 7 % | boutons d’action, une seule couleur pour tous | `#E8F5FC` |
| Accent | `#E46444` | Corail | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00121E` |
| Surface | `#EBF7FF` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#2E4553` | Vert bouteille | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Le bleu ciel en fond du haut de page, puis alternez avec des sections menthe pâle. Bouton chocolat, et le corail une seule fois par écran. La sobriété vient de la retenue : un seul aplat menthe pâle par page suffit.

**Lisibilité vérifiée** : texte/fond 9.0:1, bouton 12.0:1.

```css
:root {
  --fond: #7EBADD;
  --surface: #EBF7FF;
  --texte: #00121E;
  --texte-doux: #2E4553;
  --section: #CFF0E6;
  --sur-section: #00121E;
  --bouton: #571C0E;
  --sur-bouton: #E8F5FC;
  --accent: #E46444;
  --sur-accent: #00121E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ASSU-01, sans autre couleur ni dégradé. Fond #7EBADD, texte #00121E, texte secondaire #2E4553. Sections alternées #CFF0E6 (texte #00121E). Cartes #EBF7FF. Boutons #571C0E (texte #E8F5FC). Accent #E46444 en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## ASSU-02 · Vert sapin & Bleu glacier II

*Fond profond · Douce* — Le vert sapin profond crée une ambiance feutrée ; le lagon du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#073824` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C8EBFB` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#073824` |
| Texte | `#E7FCF0` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#6CB7D8` | Lagon | 8 % | boutons d’action, une seule couleur pour tous | `#073824` |
| Accent | `#FDC900` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#073824` |
| Surface | `#2B523E` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#9CB0A5` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections bleu glacier pour les témoignages ou les prix. Le bouton lagon est la seule zone claire et vive. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 12.2:1, bouton 5.9:1.

```css
:root {
  --fond: #073824;
  --surface: #2B523E;
  --texte: #E7FCF0;
  --texte-doux: #9CB0A5;
  --section: #C8EBFB;
  --sur-section: #073824;
  --bouton: #6CB7D8;
  --sur-bouton: #073824;
  --accent: #FDC900;
  --sur-accent: #073824;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ASSU-02, sans autre couleur ni dégradé. Fond #073824, texte #E7FCF0, texte secondaire #9CB0A5. Sections alternées #C8EBFB (texte #073824). Cartes #2B523E. Boutons #6CB7D8 (texte #073824). Accent #FDC900 en petites touches (5 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## ASSU-03 · Bordeaux & Bleu denim

*Fond blanc · Premium* — Blanc pour lire, bleu denim pour marquer, vert jade pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#005B88` | Bleu denim | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#00192A` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#5E000E` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#009888` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00192A` |
| Surface | `#EFF6FB` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#466277` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu denim en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent vert jade sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 17.9:1, bouton 14.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF6FB;
  --texte: #00192A;
  --texte-doux: #466277;
  --section: #005B88;
  --sur-section: #FFFFFF;
  --bouton: #5E000E;
  --sur-bouton: #FFFFFF;
  --accent: #009888;
  --sur-accent: #00192A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ASSU-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #00192A, texte secondaire #466277. Sections alternées #005B88 (texte #FFFFFF). Cartes #EFF6FB. Boutons #5E000E (texte #FFFFFF). Accent #009888 en petites touches (4 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## ASSU-04 · Bleu pétrole & Bleu horizon

*Fond blanc · Sobre* — Un fond blanc net pour lire, et un grand aplat bleu horizon qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#71B3D1` | Bleu horizon | 28 % | bandeaux, sections alternées, pied de page | `#001924` |
| Texte | `#001924` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#005671` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#E2634B` | Terracotta | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001924` |
| Surface | `#EEF7FB` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#46626F` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu horizon en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent terracotta sur les badges. La sobriété vient de la retenue : un seul aplat bleu horizon par page suffit.

**Lisibilité vérifiée** : texte/fond 18.0:1, bouton 8.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF7FB;
  --texte: #001924;
  --texte-doux: #46626F;
  --section: #71B3D1;
  --sur-section: #001924;
  --bouton: #005671;
  --sur-bouton: #FFFFFF;
  --accent: #E2634B;
  --sur-accent: #001924;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ASSU-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001924, texte secondaire #46626F. Sections alternées #71B3D1 (texte #001924). Cartes #EEF7FB. Boutons #005671 (texte #FFFFFF). Accent #E2634B en petites touches (4 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## ASSU-05 · Sable & Bleu horizon

*Fond teinté · Douce* — Le sable donne à la page une douceur colorée : elle respire, et le bleu horizon donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E8DBC7` | Sable | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#5F92B7` | Bleu horizon | 25 % | bandeaux, sections alternées, pied de page | `#2F1510` |
| Texte | `#2F1510` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#2F1510` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FDF0E0` |
| Accent | `#2B957A` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2F1510` |
| Surface | `#F8F5F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#70514A` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Gardez le sable comme fond général, une section sur deux en bleu horizon. Le bouton bordeaux nuit doit être le seul élément de sa couleur. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 12.5:1, bouton 15.1:1.

```css
:root {
  --fond: #E8DBC7;
  --surface: #F8F5F0;
  --texte: #2F1510;
  --texte-doux: #70514A;
  --section: #5F92B7;
  --sur-section: #2F1510;
  --bouton: #2F1510;
  --sur-bouton: #FDF0E0;
  --accent: #2B957A;
  --sur-accent: #2F1510;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ASSU-05, sans autre couleur ni dégradé. Fond #E8DBC7, texte #2F1510, texte secondaire #70514A. Sections alternées #5F92B7 (texte #2F1510). Cartes #F8F5F0. Boutons #2F1510 (texte #FDF0E0). Accent #2B957A en petites touches (5 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## ASSU-06 · Bleu horizon & Cacao

*Fond coloré · Premium* — Le bleu horizon occupe l’espace comme une affiche ; le vert jade n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#6F99C5` | Bleu horizon | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#421212` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#FBEEDD` |
| Texte | `#2D0A0A` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#00513F` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#FBEEDD` |
| Accent | `#349C80` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2D0A0A` |
| Surface | `#F1F7FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#46211F` | Cacao | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Le bleu horizon en fond du haut de page, puis alternez avec des sections cacao. Bouton vert bouteille, et le vert jade une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 6.1:1, bouton 8.2:1.

```css
:root {
  --fond: #6F99C5;
  --surface: #F1F7FF;
  --texte: #2D0A0A;
  --texte-doux: #46211F;
  --section: #421212;
  --sur-section: #FBEEDD;
  --bouton: #00513F;
  --sur-bouton: #FBEEDD;
  --accent: #349C80;
  --sur-accent: #2D0A0A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ASSU-06, sans autre couleur ni dégradé. Fond #6F99C5, texte #2D0A0A, texte secondaire #46211F. Sections alternées #421212 (texte #FBEEDD). Cartes #F1F7FF. Boutons #00513F (texte #FBEEDD). Accent #349C80 en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## ASSU-07 · Vert nuit & Bleu horizon

*Fond profond · Sobre* — Un fond vert nuit qui reste coloré, jamais noir : élégant, avec un bleu horizon qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002312` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#6FB2CF` | Bleu horizon | 20 % | bandeaux, sections alternées, pied de page | `#002312` |
| Texte | `#E2F7E9` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#8DDBFD` | Aqua | 8 % | boutons d’action, une seule couleur pour tous | `#002312` |
| Accent | `#F8C300` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002312` |
| Surface | `#1B3928` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#91A497` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections bleu horizon pour les témoignages ou les prix. Le bouton aqua est la seule zone claire et vive. La sobriété vient de la retenue : un seul aplat bleu horizon par page suffit.

**Lisibilité vérifiée** : texte/fond 15.0:1, bouton 11.0:1.

```css
:root {
  --fond: #002312;
  --surface: #1B3928;
  --texte: #E2F7E9;
  --texte-doux: #91A497;
  --section: #6FB2CF;
  --sur-section: #002312;
  --bouton: #8DDBFD;
  --sur-bouton: #002312;
  --accent: #F8C300;
  --sur-accent: #002312;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ASSU-07, sans autre couleur ni dégradé. Fond #002312, texte #E2F7E9, texte secondaire #91A497. Sections alternées #6FB2CF (texte #002312). Cartes #1B3928. Boutons #8DDBFD (texte #002312). Accent #F8C300 en petites touches (5 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## ASSU-08 · Vert sapin & Vert sauge

*Fond blanc · Douce · Hors des sentiers (audacieuse)* — Blanc pour lire, vert sauge pour marquer, rouge vif pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#87AD7D` | Vert sauge | 28 % | bandeaux, sections alternées, pied de page | `#1A2517` |
| Texte | `#1A2517` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#0E3B00` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D43B3A` | Rouge vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#F2F8F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5E6B5B` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sauge en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent rouge vif sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 15.9:1, bouton 12.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F2F8F0;
  --texte: #1A2517;
  --texte-doux: #5E6B5B;
  --section: #87AD7D;
  --sur-section: #1A2517;
  --bouton: #0E3B00;
  --sur-bouton: #FFFFFF;
  --accent: #D43B3A;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ASSU-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1A2517, texte secondaire #5E6B5B. Sections alternées #87AD7D (texte #1A2517). Cartes #F2F8F0. Boutons #0E3B00 (texte #FFFFFF). Accent #D43B3A en petites touches (4 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## ASSU-09 · Bleu pétrole & Vert sapin

*Fond blanc · Douce · Hors des sentiers (audacieuse)* — Blanc pour lire, vert sapin pour marquer, orange brûlé pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003F3F` | Vert sapin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#001615` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#006261` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D85335` | Orange brûlé | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001615` |
| Surface | `#EFF7F7` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#46605E` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sapin en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent orange brûlé sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 18.7:1, bouton 7.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF7F7;
  --texte: #001615;
  --texte-doux: #46605E;
  --section: #003F3F;
  --sur-section: #FFFFFF;
  --bouton: #006261;
  --sur-bouton: #FFFFFF;
  --accent: #D85335;
  --sur-accent: #001615;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ASSU-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001615, texte secondaire #46605E. Sections alternées #003F3F (texte #FFFFFF). Cartes #EFF7F7. Boutons #006261 (texte #FFFFFF). Accent #D85335 en petites touches (4 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## ASSU-10 · Bleu glacier & Sarcelle II

*Fond teinté · Douce · Hors des sentiers (audacieuse)* — Un fond bleu glacier, doux mais coloré, porte un texte bleu abysse très lisible ; le sarcelle s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CFE4F6` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#237A78` | Sarcelle | 25 % | bandeaux, sections alternées, pied de page | `#E4FAF9` |
| Texte | `#001121` | Bleu abysse | 13 % | titres et paragraphes |  |
| Bouton | `#105A58` | Bleu pétrole | 7 % | boutons d’action, une seule couleur pour tous | `#E4FAF9` |
| Accent | `#CA3A18` | Brique | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#F0F5FA` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3C5266` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en sarcelle. Le bouton bleu pétrole doit être le seul élément de sa couleur. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 14.6:1, bouton 7.4:1.

```css
:root {
  --fond: #CFE4F6;
  --surface: #F0F5FA;
  --texte: #001121;
  --texte-doux: #3C5266;
  --section: #237A78;
  --sur-section: #E4FAF9;
  --bouton: #105A58;
  --sur-bouton: #E4FAF9;
  --accent: #CA3A18;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ASSU-10, sans autre couleur ni dégradé. Fond #CFE4F6, texte #001121, texte secondaire #3C5266. Sections alternées #237A78 (texte #E4FAF9). Cartes #F0F5FA. Boutons #105A58 (texte #E4FAF9). Accent #CA3A18 en petites touches (5 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.
