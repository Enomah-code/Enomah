# Nettoyage & services à domicile (SERV) · famille Commerce, services & société

Idéal pour : pressing, ménage, plomberie, dépannage.

Duos de polices conseillés : SERVICE (Familjen Grotesk + Familjen Grotesk), SOIN (Lexend + Lexend), CIVIQUE (Public Sans + Public Sans).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| SERV-01 | Bleu denim & Bleu marine | Fond blanc | Douce | `#FFFFFF` / `#01375E` / `#045893` |
| SERV-02 | Bleu glacier & Bleu azur II | Fond teinté | Sobre | `#C7DEF1` / `#1E83C2` / `#024E7A` |
| SERV-03 | Bleu marine & Sarcelle | Fond blanc | Solaire | `#FFFFFF` / `#008BBD` / `#00415B` |
| SERV-04 | Aqua & Vert nuit | Fond coloré | Douce | `#6CD8E2` / `#0D270B` / `#0D270B` |
| SERV-05 | Bleu glacier & Pistache II | Fond teinté | Sobre | `#B8E7E8` / `#86C47B` / `#031701` |
| SERV-06 | Vert sapin & Lagon | Fond profond | Solaire | `#02370D` / `#5CC9CA` / `#FFBA97` |
| SERV-07 | Bleu pétrole & Vert moringa | Fond blanc | Douce | `#FFFFFF` / `#538F47` / `#00565A` |
| SERV-08 | Vert sapin & Pêche | Fond blanc | Sobre · audacieuse | `#FFFFFF` / `#00423F` / `#00423F` |
| SERV-09 | Vert gazon & Vert sapin | Fond coloré | Solaire · audacieuse | `#7FA746` / `#003E42` / `#17200A` |
| SERV-10 | Vert sapin & Bleu glacier V | Fond profond | Douce · audacieuse | `#003C36` / `#C2E1FE` / `#E4A37F` |

## SERV-01 · Bleu denim & Bleu marine

*Fond blanc · Douce* — Un fond blanc net pour lire, et un grand aplat bleu marine qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#01375E` | Bleu marine | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0B1620` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#045893` | Bleu denim | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#379E5C` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0B1620` |
| Surface | `#EFF5FB` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#515E6B` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu marine en haut ou au milieu de page (et en pied de page). Bouton bleu denim, accent vert jade sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 18.3:1, bouton 7.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF5FB;
  --texte: #0B1620;
  --texte-doux: #515E6B;
  --section: #01375E;
  --sur-section: #FFFFFF;
  --bouton: #045893;
  --sur-bouton: #FFFFFF;
  --accent: #379E5C;
  --sur-accent: #0B1620;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SERV-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0B1620, texte secondaire #515E6B. Sections alternées #01375E (texte #FFFFFF). Cartes #EFF5FB. Boutons #045893 (texte #FFFFFF). Accent #379E5C en petites touches (4 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## SERV-02 · Bleu glacier & Bleu azur II

*Fond teinté · Sobre* — Le bleu glacier donne à la page une douceur colorée : elle respire, et le bleu azur donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C7DEF1` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#1E83C2` | Bleu azur | 25 % | bandeaux, sections alternées, pied de page | `#15120F` |
| Texte | `#001A2D` | Bleu abysse | 13 % | titres et paragraphes |  |
| Bouton | `#024E7A` | Bleu indigo | 7 % | boutons d’action, une seule couleur pour tous | `#EDF7FF` |
| Accent | `#83D16A` | Vert pomme | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001A2D` |
| Surface | `#F0F6FB` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3B586E` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en bleu azur. Le bouton bleu indigo doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat bleu azur par page suffit.

**Lisibilité vérifiée** : texte/fond 12.8:1, bouton 8.2:1.

```css
:root {
  --fond: #C7DEF1;
  --surface: #F0F6FB;
  --texte: #001A2D;
  --texte-doux: #3B586E;
  --section: #1E83C2;
  --sur-section: #15120F;
  --bouton: #024E7A;
  --sur-bouton: #EDF7FF;
  --accent: #83D16A;
  --sur-accent: #001A2D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SERV-02, sans autre couleur ni dégradé. Fond #C7DEF1, texte #001A2D, texte secondaire #3B586E. Sections alternées #1E83C2 (texte #15120F). Cartes #F0F6FB. Boutons #024E7A (texte #EDF7FF). Accent #83D16A en petites touches (5 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## SERV-03 · Bleu marine & Sarcelle

*Fond blanc · Solaire* — Blanc pour lire, sarcelle pour marquer, vert pomme pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#008BBD` | Sarcelle | 28 % | bandeaux, sections alternées, pied de page | `#15120F` |
| Texte | `#00202F` | Pétrole nuit | 12 % | titres et paragraphes |  |
| Bouton | `#00415B` | Bleu marine | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#74C855` | Vert pomme | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00202F` |
| Surface | `#F0F7FC` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#47687A` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo CIVIQUE) : titres **Public Sans** 800, texte **Public Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau sarcelle en haut ou au milieu de page (et en pied de page). Bouton bleu marine, accent vert pomme sur les badges. Alternez des sections sarcelle et blanc pour rythmer la page ; le vert pomme fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 16.8:1, bouton 11.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F7FC;
  --texte: #00202F;
  --texte-doux: #47687A;
  --section: #008BBD;
  --sur-section: #15120F;
  --bouton: #00415B;
  --sur-bouton: #FFFFFF;
  --accent: #74C855;
  --sur-accent: #00202F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SERV-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #00202F, texte secondaire #47687A. Sections alternées #008BBD (texte #15120F). Cartes #F0F7FC. Boutons #00415B (texte #FFFFFF). Accent #74C855 en petites touches (4 % de l’écran). Police Google Fonts : Public Sans (titres 800, texte 400).

## SERV-04 · Aqua & Vert nuit

*Fond coloré · Douce* — L’aqua en plein écran fait toute l’identité ; le vert nuit donne la force du texte et le vert nuit structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#6CD8E2` | Aqua | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#0D270B` | Vert nuit | 20 % | bandeaux, sections alternées, pied de page | `#F9F4E7` |
| Texte | `#112510` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#0D270B` | Vert nuit | 7 % | boutons d’action, une seule couleur pour tous | `#F9F4E7` |
| Accent | `#E3BB2A` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#112510` |
| Surface | `#EAFDFE` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#425840` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : L’aqua en fond du haut de page, puis alternez avec des sections vert nuit. Bouton vert nuit, et le jaune soleil une seule fois par écran. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 9.7:1, bouton 14.6:1.

```css
:root {
  --fond: #6CD8E2;
  --surface: #EAFDFE;
  --texte: #112510;
  --texte-doux: #425840;
  --section: #0D270B;
  --sur-section: #F9F4E7;
  --bouton: #0D270B;
  --sur-bouton: #F9F4E7;
  --accent: #E3BB2A;
  --sur-accent: #112510;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SERV-04, sans autre couleur ni dégradé. Fond #6CD8E2, texte #112510, texte secondaire #425840. Sections alternées #0D270B (texte #F9F4E7). Cartes #EAFDFE. Boutons #0D270B (texte #F9F4E7). Accent #E3BB2A en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## SERV-05 · Bleu glacier & Pistache II

*Fond teinté · Sobre* — Le bleu glacier donne à la page une douceur colorée : elle respire, et le pistache donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#B8E7E8` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#86C47B` | Pistache | 25 % | bandeaux, sections alternées, pied de page | `#031701` |
| Texte | `#031701` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#031701` | Olive nuit | 7 % | boutons d’action, une seule couleur pour tous | `#EFF8ED` |
| Accent | `#FFAB75` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#031701` |
| Surface | `#EDF8F8` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3F583B` | Vert forêt | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en pistache. Le bouton olive nuit doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat pistache par page suffit.

**Lisibilité vérifiée** : texte/fond 13.9:1, bouton 17.1:1.

```css
:root {
  --fond: #B8E7E8;
  --surface: #EDF8F8;
  --texte: #031701;
  --texte-doux: #3F583B;
  --section: #86C47B;
  --sur-section: #031701;
  --bouton: #031701;
  --sur-bouton: #EFF8ED;
  --accent: #FFAB75;
  --sur-accent: #031701;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SERV-05, sans autre couleur ni dégradé. Fond #B8E7E8, texte #031701, texte secondaire #3F583B. Sections alternées #86C47B (texte #031701). Cartes #EDF8F8. Boutons #031701 (texte #EFF8ED). Accent #FFAB75 en petites touches (5 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## SERV-06 · Vert sapin & Lagon

*Fond profond · Solaire* — Un fond vert sapin qui reste coloré, jamais noir : élégant, avec un lagon qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#02370D` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#5CC9CA` | Lagon | 20 % | bandeaux, sections alternées, pied de page | `#02370D` |
| Texte | `#EDF8ED` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#FFBA97` | Abricot | 8 % | boutons d’action, une seule couleur pour tous | `#02370D` |
| Accent | `#FFA576` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#02370D` |
| Surface | `#224D27` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A1ACA1` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond vert sapin partout, sections lagon pour les témoignages ou les prix. Le bouton abricot est la seule zone claire et vive. Alternez des sections lagon et vert sapin pour rythmer la page ; l’abricot fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 12.4:1, bouton 8.2:1.

```css
:root {
  --fond: #02370D;
  --surface: #224D27;
  --texte: #EDF8ED;
  --texte-doux: #A1ACA1;
  --section: #5CC9CA;
  --sur-section: #02370D;
  --bouton: #FFBA97;
  --sur-bouton: #02370D;
  --accent: #FFA576;
  --sur-accent: #02370D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SERV-06, sans autre couleur ni dégradé. Fond #02370D, texte #EDF8ED, texte secondaire #A1ACA1. Sections alternées #5CC9CA (texte #02370D). Cartes #224D27. Boutons #FFBA97 (texte #02370D). Accent #FFA576 en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## SERV-07 · Bleu pétrole & Vert moringa

*Fond blanc · Douce* — Le blanc laisse toute la place au vert moringa : affirmé sans être bruyant, avec un bouton bleu pétrole qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#538F47` | Vert moringa | 28 % | bandeaux, sections alternées, pied de page | `#061703` |
| Texte | `#061703` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#00565A` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFBB83` | Abricot | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#061703` |
| Surface | `#F0F6EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4D6148` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo CIVIQUE) : titres **Public Sans** 800, texte **Public Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert moringa en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent abricot sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 18.6:1, bouton 8.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F6EF;
  --texte: #061703;
  --texte-doux: #4D6148;
  --section: #538F47;
  --sur-section: #061703;
  --bouton: #00565A;
  --sur-bouton: #FFFFFF;
  --accent: #FFBB83;
  --sur-accent: #061703;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SERV-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #061703, texte secondaire #4D6148. Sections alternées #538F47 (texte #061703). Cartes #F0F6EF. Boutons #00565A (texte #FFFFFF). Accent #FFBB83 en petites touches (4 % de l’écran). Police Google Fonts : Public Sans (titres 800, texte 400).

## SERV-08 · Vert sapin & Pêche

*Fond blanc · Sobre · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au vert sapin : affirmé sans être bruyant, avec un bouton vert sapin qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00423F` | Vert sapin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0B2120` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#00423F` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC197` | Pêche | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0B2120` |
| Surface | `#EDF9F8` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#516867` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sapin en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent pêche sur les badges. La sobriété vient de la retenue : un seul aplat vert sapin par page suffit.

**Lisibilité vérifiée** : texte/fond 16.8:1, bouton 11.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EDF9F8;
  --texte: #0B2120;
  --texte-doux: #516867;
  --section: #00423F;
  --sur-section: #FFFFFF;
  --bouton: #00423F;
  --sur-bouton: #FFFFFF;
  --accent: #FFC197;
  --sur-accent: #0B2120;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SERV-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0B2120, texte secondaire #516867. Sections alternées #00423F (texte #FFFFFF). Cartes #EDF9F8. Boutons #00423F (texte #FFFFFF). Accent #FFC197 en petites touches (4 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## SERV-09 · Vert gazon & Vert sapin

*Fond coloré · Solaire · Hors des sentiers (audacieuse)* — Le vert gazon en plein écran fait toute l’identité ; l’olive nuit donne la force du texte et le vert sapin structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#7FA746` | Vert gazon | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003E42` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#EEF4E7` |
| Texte | `#17200A` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#17200A` | Olive nuit | 7 % | boutons d’action, une seule couleur pour tous | `#EEF4E7` |
| Accent | `#DCBE00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#17200A` |
| Surface | `#F1F8EA` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#29331C` | Vert sapin | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Le vert gazon en fond du haut de page, puis alternez avec des sections vert sapin. Bouton olive nuit, et le jaune soleil une seule fois par écran. Alternez des sections vert sapin et vert gazon pour rythmer la page ; le jaune soleil fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 15.0:1.

```css
:root {
  --fond: #7FA746;
  --surface: #F1F8EA;
  --texte: #17200A;
  --texte-doux: #29331C;
  --section: #003E42;
  --sur-section: #EEF4E7;
  --bouton: #17200A;
  --sur-bouton: #EEF4E7;
  --accent: #DCBE00;
  --sur-accent: #17200A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SERV-09, sans autre couleur ni dégradé. Fond #7FA746, texte #17200A, texte secondaire #29331C. Sections alternées #003E42 (texte #EEF4E7). Cartes #F1F8EA. Boutons #17200A (texte #EEF4E7). Accent #DCBE00 en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## SERV-10 · Vert sapin & Bleu glacier V

*Fond profond · Douce · Hors des sentiers (audacieuse)* — Le vert sapin profond crée une ambiance feutrée ; le saumon du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#003C36` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C2E1FE` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#003C36` |
| Texte | `#E0FCF7` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#E4A37F` | Saumon | 8 % | boutons d’action, une seule couleur pour tous | `#003C36` |
| Accent | `#FFAC7F` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#003C36` |
| Surface | `#26534D` | Bleu pétrole | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#98B2AD` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo CIVIQUE) : titres **Public Sans** 800, texte **Public Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;800&display=swap

**Comment faire** : Fond vert sapin partout, sections bleu glacier pour les témoignages ou les prix. Le bouton saumon est la seule zone claire et vive. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 11.4:1, bouton 5.8:1.

```css
:root {
  --fond: #003C36;
  --surface: #26534D;
  --texte: #E0FCF7;
  --texte-doux: #98B2AD;
  --section: #C2E1FE;
  --sur-section: #003C36;
  --bouton: #E4A37F;
  --sur-bouton: #003C36;
  --accent: #FFAC7F;
  --sur-accent: #003C36;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SERV-10, sans autre couleur ni dégradé. Fond #003C36, texte #E0FCF7, texte secondaire #98B2AD. Sections alternées #C2E1FE (texte #003C36). Cartes #26534D. Boutons #E4A37F (texte #003C36). Accent #FFAC7F en petites touches (5 % de l’écran). Police Google Fonts : Public Sans (titres 800, texte 400).
