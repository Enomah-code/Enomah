# Investissement & bourse (INVS) · famille Finance, droit & conseil

Idéal pour : gestion de patrimoine, trading, crowdfunding.

Duos de polices conseillés : REVUE (Instrument Serif + Instrument Sans), LEDGER (Space Grotesk + Space Grotesk), BIJOU (Bodoni Moda + Jost).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| INVS-01 | Vert nuit & Sable III | Fond profond | Premium | `#00271A` / `#F3D8BA` / `#59BFFF` |
| INVS-02 | Vert nuit & Bleu ciel II | Fond profond | Tech | `#002313` / `#81B7DE` / `#E5BE30` |
| INVS-03 | Ébène & Vert émeraude | Fond blanc | Sobre | `#FFFFFF` / `#437F60` / `#00150A` |
| INVS-04 | Bleu indigo & Bleu denim | Fond blanc | Premium | `#FFFFFF` / `#1F5F9E` / `#003F74` |
| INVS-05 | Bleu horizon & Menthe pâle II | Fond coloré | Tech | `#6A93BF` / `#CDF5E5` / `#000E09` |
| INVS-06 | Bleu glacier & Bleu horizon II | Fond teinté | Sobre | `#C2E1FF` / `#7BA8D3` / `#003E28` |
| INVS-07 | Pervenche & Vert sapin | Fond coloré | Premium | `#6389B5` / `#104032` / `#000001` |
| INVS-08 | Bleu indigo & Chocolat | Fond blanc | Tech · audacieuse | `#FFFFFF` / `#521711` / `#03477E` |
| INVS-09 | Bordeaux & Acajou | Fond blanc | Sobre · audacieuse | `#FFFFFF` / `#7D3035` / `#5F0719` |
| INVS-10 | Vert amande & Kaki | Fond teinté | Tech · audacieuse | `#CAE2BD` / `#7F9E6C` / `#081800` |

## INVS-01 · Vert nuit & Sable III

*Fond profond · Premium* — Le vert nuit profond crée une ambiance feutrée ; le bleu ciel du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#00271A` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F3D8BA` | Sable | 20 % | bandeaux, sections alternées, pied de page | `#00271A` |
| Texte | `#FCF2E8` | Albâtre | 12 % | titres et paragraphes |  |
| Bouton | `#59BFFF` | Bleu ciel | 8 % | boutons d’action, une seule couleur pour tous | `#00271A` |
| Accent | `#E8BA00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00271A` |
| Surface | `#1F4033` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AAA197` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections sable pour les témoignages ou les prix. Le bouton bleu ciel est la seule zone claire et vive. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 14.6:1, bouton 7.9:1.

```css
:root {
  --fond: #00271A;
  --surface: #1F4033;
  --texte: #FCF2E8;
  --texte-doux: #AAA197;
  --section: #F3D8BA;
  --sur-section: #00271A;
  --bouton: #59BFFF;
  --sur-bouton: #00271A;
  --accent: #E8BA00;
  --sur-accent: #00271A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES INVS-01, sans autre couleur ni dégradé. Fond #00271A, texte #FCF2E8, texte secondaire #AAA197. Sections alternées #F3D8BA (texte #00271A). Cartes #1F4033. Boutons #59BFFF (texte #00271A). Accent #E8BA00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## INVS-02 · Vert nuit & Bleu ciel II

*Fond profond · Tech* — Le vert nuit profond crée une ambiance feutrée ; le jaune soleil du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002313` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#81B7DE` | Bleu ciel | 20 % | bandeaux, sections alternées, pied de page | `#002313` |
| Texte | `#E5FBEE` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#E5BE30` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#002313` |
| Accent | `#E9C11A` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002313` |
| Surface | `#183627` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#92A79B` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Fond vert nuit partout, sections bleu ciel pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Utilisez le jaune soleil pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 15.5:1, bouton 9.4:1.

```css
:root {
  --fond: #002313;
  --surface: #183627;
  --texte: #E5FBEE;
  --texte-doux: #92A79B;
  --section: #81B7DE;
  --sur-section: #002313;
  --bouton: #E5BE30;
  --sur-bouton: #002313;
  --accent: #E9C11A;
  --sur-accent: #002313;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES INVS-02, sans autre couleur ni dégradé. Fond #002313, texte #E5FBEE, texte secondaire #92A79B. Sections alternées #81B7DE (texte #002313). Cartes #183627. Boutons #E5BE30 (texte #002313). Accent #E9C11A en petites touches (5 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## INVS-03 · Ébène & Vert émeraude

*Fond blanc · Sobre* — Le blanc laisse toute la place au vert émeraude : affirmé sans être bruyant, avec un bouton ébène qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#437F60` | Vert émeraude | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#00150A` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#00150A` | Ébène | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FDC000` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00150A` |
| Surface | `#EFF6F2` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#466051` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert émeraude en haut ou au milieu de page (et en pied de page). Bouton ébène, accent jaune soleil sur les badges. La sobriété vient de la retenue : un seul aplat vert émeraude par page suffit.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 18.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF6F2;
  --texte: #00150A;
  --texte-doux: #466051;
  --section: #437F60;
  --sur-section: #FFFFFF;
  --bouton: #00150A;
  --sur-bouton: #FFFFFF;
  --accent: #FDC000;
  --sur-accent: #00150A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES INVS-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #00150A, texte secondaire #466051. Sections alternées #437F60 (texte #FFFFFF). Cartes #EFF6F2. Boutons #00150A (texte #FFFFFF). Accent #FDC000 en petites touches (4 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## INVS-04 · Bleu indigo & Bleu denim

*Fond blanc · Premium* — Blanc pour lire, bleu denim pour marquer, abricot pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#1F5F9E` | Bleu denim | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0B1E33` | Encre | 12 % | titres et paragraphes |  |
| Bouton | `#003F74` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFBE87` | Abricot | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0B1E33` |
| Surface | `#EFF4FA` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#50657E` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu denim en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent abricot sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 16.8:1, bouton 10.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF4FA;
  --texte: #0B1E33;
  --texte-doux: #50657E;
  --section: #1F5F9E;
  --sur-section: #FFFFFF;
  --bouton: #003F74;
  --sur-bouton: #FFFFFF;
  --accent: #FFBE87;
  --sur-accent: #0B1E33;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES INVS-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0B1E33, texte secondaire #50657E. Sections alternées #1F5F9E (texte #FFFFFF). Cartes #EFF4FA. Boutons #003F74 (texte #FFFFFF). Accent #FFBE87 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## INVS-05 · Bleu horizon & Menthe pâle II

*Fond coloré · Tech* — Un grand aplat bleu horizon : la marque est reconnaissable de loin. Le menthe pâle calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#6A93BF` | Bleu horizon | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#CDF5E5` | Menthe pâle | 20 % | bandeaux, sections alternées, pied de page | `#000E09` |
| Texte | `#000E09` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000E09` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#EAF3FE` |
| Accent | `#FFA671` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000E09` |
| Surface | `#ECF5FF` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#162923` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Le bleu horizon en fond du haut de page, puis alternez avec des sections menthe pâle. Bouton ébène, et l’abricot une seule fois par écran. Utilisez l’abricot pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 6.1:1, bouton 17.6:1.

```css
:root {
  --fond: #6A93BF;
  --surface: #ECF5FF;
  --texte: #000E09;
  --texte-doux: #162923;
  --section: #CDF5E5;
  --sur-section: #000E09;
  --bouton: #000E09;
  --sur-bouton: #EAF3FE;
  --accent: #FFA671;
  --sur-accent: #000E09;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES INVS-05, sans autre couleur ni dégradé. Fond #6A93BF, texte #000E09, texte secondaire #162923. Sections alternées #CDF5E5 (texte #000E09). Cartes #ECF5FF. Boutons #000E09 (texte #EAF3FE). Accent #FFA671 en petites touches (5 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## INVS-06 · Bleu glacier & Bleu horizon II

*Fond teinté · Sobre* — Fond bleu glacier pour la lecture, aplats bleu horizon pour les moments forts, pêche pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C2E1FF` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7BA8D3` | Bleu horizon | 25 % | bandeaux, sections alternées, pied de page | `#001B0F` |
| Texte | `#001B0F` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#003E28` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#E5F3FF` |
| Accent | `#FFBF97` | Pêche | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001B0F` |
| Surface | `#EFF7FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3D5B4C` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en bleu horizon. Le bouton vert sapin doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat bleu horizon par page suffit.

**Lisibilité vérifiée** : texte/fond 13.3:1, bouton 10.8:1.

```css
:root {
  --fond: #C2E1FF;
  --surface: #EFF7FF;
  --texte: #001B0F;
  --texte-doux: #3D5B4C;
  --section: #7BA8D3;
  --sur-section: #001B0F;
  --bouton: #003E28;
  --sur-bouton: #E5F3FF;
  --accent: #FFBF97;
  --sur-accent: #001B0F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES INVS-06, sans autre couleur ni dégradé. Fond #C2E1FF, texte #001B0F, texte secondaire #3D5B4C. Sections alternées #7BA8D3 (texte #001B0F). Cartes #EFF7FF. Boutons #003E28 (texte #E5F3FF). Accent #FFBF97 en petites touches (5 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## INVS-07 · Pervenche & Vert sapin

*Fond coloré · Premium* — Un grand aplat pervenche : la marque est reconnaissable de loin. Le vert sapin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#6389B5` | Pervenche | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#104032` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#E9F2FE` |
| Texte | `#000001` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000001` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#E9F2FE` |
| Accent | `#FFB18B` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000001` |
| Surface | `#EEF6FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#171C26` | Encre | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Le pervenche en fond du haut de page, puis alternez avec des sections vert sapin. Bouton ébène, et l’abricot une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 5.8:1, bouton 18.6:1.

```css
:root {
  --fond: #6389B5;
  --surface: #EEF6FF;
  --texte: #000001;
  --texte-doux: #171C26;
  --section: #104032;
  --sur-section: #E9F2FE;
  --bouton: #000001;
  --sur-bouton: #E9F2FE;
  --accent: #FFB18B;
  --sur-accent: #000001;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES INVS-07, sans autre couleur ni dégradé. Fond #6389B5, texte #000001, texte secondaire #171C26. Sections alternées #104032 (texte #E9F2FE). Cartes #EEF6FF. Boutons #000001 (texte #E9F2FE). Accent #FFB18B en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## INVS-08 · Bleu indigo & Chocolat

*Fond blanc · Tech · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au chocolat : affirmé sans être bruyant, avec un bouton bleu indigo qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#521711` | Chocolat | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#2F0E0A` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#03477E` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#00E2A2` | Vert menthe vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2F0E0A` |
| Surface | `#FFF3F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#7D554F` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau chocolat en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent vert menthe vif sur les badges. Utilisez le vert menthe vif pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 17.7:1, bouton 9.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF3F1;
  --texte: #2F0E0A;
  --texte-doux: #7D554F;
  --section: #521711;
  --sur-section: #FFFFFF;
  --bouton: #03477E;
  --sur-bouton: #FFFFFF;
  --accent: #00E2A2;
  --sur-accent: #2F0E0A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES INVS-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2F0E0A, texte secondaire #7D554F. Sections alternées #521711 (texte #FFFFFF). Cartes #FFF3F1. Boutons #03477E (texte #FFFFFF). Accent #00E2A2 en petites touches (4 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## INVS-09 · Bordeaux & Acajou

*Fond blanc · Sobre · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat acajou qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7D3035` | Acajou | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#1C0C0D` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#5F0719` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#41E4A8` | Turquoise vive | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1C0C0D` |
| Surface | `#FEF3F3` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#695454` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau acajou en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent turquoise vive sur les badges. La sobriété vient de la retenue : un seul aplat acajou par page suffit.

**Lisibilité vérifiée** : texte/fond 19.0:1, bouton 13.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF3F3;
  --texte: #1C0C0D;
  --texte-doux: #695454;
  --section: #7D3035;
  --sur-section: #FFFFFF;
  --bouton: #5F0719;
  --sur-bouton: #FFFFFF;
  --accent: #41E4A8;
  --sur-accent: #1C0C0D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES INVS-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1C0C0D, texte secondaire #695454. Sections alternées #7D3035 (texte #FFFFFF). Cartes #FEF3F3. Boutons #5F0719 (texte #FFFFFF). Accent #41E4A8 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## INVS-10 · Vert amande & Kaki

*Fond teinté · Tech · Hors des sentiers (audacieuse)* — Le vert amande donne à la page une douceur colorée : elle respire, et le kaki donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CAE2BD` | Vert amande | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7F9E6C` | Kaki | 25 % | bandeaux, sections alternées, pied de page | `#081800` |
| Texte | `#081800` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#081800` | Olive nuit | 7 % | boutons d’action, une seule couleur pour tous | `#F9F2DE` |
| Accent | `#FF9F83` | Saumon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#081800` |
| Surface | `#F4FAF1` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#445738` | Vert forêt | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Gardez le vert amande comme fond général, une section sur deux en kaki. Le bouton olive nuit doit être le seul élément de sa couleur. Utilisez le saumon pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 13.3:1, bouton 16.5:1.

```css
:root {
  --fond: #CAE2BD;
  --surface: #F4FAF1;
  --texte: #081800;
  --texte-doux: #445738;
  --section: #7F9E6C;
  --sur-section: #081800;
  --bouton: #081800;
  --sur-bouton: #F9F2DE;
  --accent: #FF9F83;
  --sur-accent: #081800;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES INVS-10, sans autre couleur ni dégradé. Fond #CAE2BD, texte #081800, texte secondaire #445738. Sections alternées #7F9E6C (texte #081800). Cartes #F4FAF1. Boutons #081800 (texte #F9F2DE). Accent #FF9F83 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.
