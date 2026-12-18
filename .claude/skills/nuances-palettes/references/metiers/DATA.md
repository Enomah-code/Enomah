# IA & data (DATA) · famille Tech & numérique

Idéal pour : intelligence artificielle, analyse de données.

Duos de polices conseillés : LEDGER (Space Grotesk + Space Grotesk), STUDIO (Chivo + Chivo Mono), REVUE (Instrument Serif + Instrument Sans).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| DATA-01 | Vert bouteille & Bleu acier | Fond blanc | Tech | `#FFFFFF` / `#2F6FB8` / `#00513A` |
| DATA-02 | Bleu glacier & Pistache | Fond teinté | Minimaliste | `#C0E7E3` / `#7DC491` / `#13532D` |
| DATA-03 | Vert pâle & Vert jade | Fond teinté | Sobre | `#C7EED9` / `#47906E` / `#012818` |
| DATA-04 | Lagon & Vert sapin | Fond coloré | Tech | `#5BC5D6` / `#003E36` / `#003E36` |
| DATA-05 | Vert menthe vif & Lin | Fond coloré | Minimaliste | `#77D0A9` / `#F2E7D7` / `#032418` |
| DATA-06 | Vert sapin & Bleu glacier | Fond profond | Sobre | `#093C23` / `#BAF2F1` / `#62CAC9` |
| DATA-07 | Vert nuit & Vert jade | Fond blanc | Tech | `#FFFFFF` / `#399474` / `#00281C` |
| DATA-08 | Bleu indigo & Vert gazon | Fond blanc | Tech · audacieuse | `#FFFFFF` / `#7CB000` / `#00407D` |
| DATA-09 | Vert nuit & Karité | Fond profond | Minimaliste · audacieuse | `#152A0D` / `#EBD9B2` / `#8F433B` |
| DATA-10 | Bleu pétrole & Bleu marine | Fond blanc | Sobre · audacieuse | `#FFFFFF` / `#183D68` / `#006064` |

## DATA-01 · Vert bouteille & Bleu acier

*Fond blanc · Tech* — Un fond blanc net pour lire, et un grand aplat bleu acier qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#2F6FB8` | Bleu acier | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0D2137` | Bleu nuit | 12 % | titres et paragraphes |  |
| Bouton | `#00513A` | Vert bouteille | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F7C600` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0D2137` |
| Surface | `#EFF6FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#516882` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu acier en haut ou au milieu de page (et en pied de page). Bouton vert bouteille, accent jaune soleil sur les badges. Utilisez le jaune soleil pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 16.3:1, bouton 9.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF6FF;
  --texte: #0D2137;
  --texte-doux: #516882;
  --section: #2F6FB8;
  --sur-section: #FFFFFF;
  --bouton: #00513A;
  --sur-bouton: #FFFFFF;
  --accent: #F7C600;
  --sur-accent: #0D2137;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DATA-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0D2137, texte secondaire #516882. Sections alternées #2F6FB8 (texte #FFFFFF). Cartes #EFF6FF. Boutons #00513A (texte #FFFFFF). Accent #F7C600 en petites touches (4 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## DATA-02 · Bleu glacier & Pistache

*Fond teinté · Minimaliste* — Un fond bleu glacier, doux mais coloré, porte un texte ébène très lisible ; le pistache s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C0E7E3` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7DC491` | Pistache | 25 % | bandeaux, sections alternées, pied de page | `#001413` |
| Texte | `#001413` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#13532D` | Vert forêt | 7 % | boutons d’action, une seule couleur pour tous | `#FAF0E5` |
| Accent | `#D13D1B` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#EDF6F5` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3C5453` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en pistache. Le bouton vert forêt doit être le seul élément de sa couleur. Une seule couleur vive suffit : le rouge vif devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 14.2:1, bouton 8.1:1.

```css
:root {
  --fond: #C0E7E3;
  --surface: #EDF6F5;
  --texte: #001413;
  --texte-doux: #3C5453;
  --section: #7DC491;
  --sur-section: #001413;
  --bouton: #13532D;
  --sur-bouton: #FAF0E5;
  --accent: #D13D1B;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DATA-02, sans autre couleur ni dégradé. Fond #C0E7E3, texte #001413, texte secondaire #3C5453. Sections alternées #7DC491 (texte #001413). Cartes #EDF6F5. Boutons #13532D (texte #FAF0E5). Accent #D13D1B en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## DATA-03 · Vert pâle & Vert jade

*Fond teinté · Sobre* — Un fond vert pâle, doux mais coloré, porte un texte vert nuit très lisible ; le vert jade s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C7EED9` | Vert pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#47906E` | Vert jade | 25 % | bandeaux, sections alternées, pied de page | `#15120F` |
| Texte | `#012818` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#012818` | Vert nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FAF2E8` |
| Accent | `#DA4D36` | Orange brûlé | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#EDF7F1` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#426754` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Gardez le vert pâle comme fond général, une section sur deux en vert jade. Le bouton vert nuit doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat vert jade par page suffit.

**Lisibilité vérifiée** : texte/fond 12.6:1, bouton 14.4:1.

```css
:root {
  --fond: #C7EED9;
  --surface: #EDF7F1;
  --texte: #012818;
  --texte-doux: #426754;
  --section: #47906E;
  --sur-section: #15120F;
  --bouton: #012818;
  --sur-bouton: #FAF2E8;
  --accent: #DA4D36;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DATA-03, sans autre couleur ni dégradé. Fond #C7EED9, texte #012818, texte secondaire #426754. Sections alternées #47906E (texte #15120F). Cartes #EDF7F1. Boutons #012818 (texte #FAF2E8). Accent #DA4D36 en petites touches (5 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## DATA-04 · Lagon & Vert sapin

*Fond coloré · Tech* — Un grand aplat lagon : la marque est reconnaissable de loin. Le vert sapin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#5BC5D6` | Lagon | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003E36` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#F9F3E7` |
| Texte | `#021A1E` | Pétrole nuit | 13 % | titres et paragraphes |  |
| Bouton | `#003E36` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#F9F3E7` |
| Accent | `#FFB779` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#021A1E` |
| Surface | `#E7F9FD` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#304A4E` | Vert bouteille | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Le lagon en fond du haut de page, puis alternez avec des sections vert sapin. Bouton vert sapin, et l’abricot une seule fois par écran. Utilisez l’abricot pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 8.9:1, bouton 10.9:1.

```css
:root {
  --fond: #5BC5D6;
  --surface: #E7F9FD;
  --texte: #021A1E;
  --texte-doux: #304A4E;
  --section: #003E36;
  --sur-section: #F9F3E7;
  --bouton: #003E36;
  --sur-bouton: #F9F3E7;
  --accent: #FFB779;
  --sur-accent: #021A1E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DATA-04, sans autre couleur ni dégradé. Fond #5BC5D6, texte #021A1E, texte secondaire #304A4E. Sections alternées #003E36 (texte #F9F3E7). Cartes #E7F9FD. Boutons #003E36 (texte #F9F3E7). Accent #FFB779 en petites touches (5 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## DATA-05 · Vert menthe vif & Lin

*Fond coloré · Minimaliste* — Un grand aplat vert menthe vif : la marque est reconnaissable de loin. Le lin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#77D0A9` | Vert menthe vif | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F2E7D7` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#032418` |
| Texte | `#032418` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#032418` | Vert nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FEF2E0` |
| Accent | `#FF9371` | Saumon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#032418` |
| Surface | `#ECFCF4` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#315244` | Vert forêt | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Le vert menthe vif en fond du haut de page, puis alternez avec des sections lin. Bouton vert nuit, et le saumon une seule fois par écran. Une seule couleur vive suffit : le saumon devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 9.0:1, bouton 15.0:1.

```css
:root {
  --fond: #77D0A9;
  --surface: #ECFCF4;
  --texte: #032418;
  --texte-doux: #315244;
  --section: #F2E7D7;
  --sur-section: #032418;
  --bouton: #032418;
  --sur-bouton: #FEF2E0;
  --accent: #FF9371;
  --sur-accent: #032418;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DATA-05, sans autre couleur ni dégradé. Fond #77D0A9, texte #032418, texte secondaire #315244. Sections alternées #F2E7D7 (texte #032418). Cartes #ECFCF4. Boutons #032418 (texte #FEF2E0). Accent #FF9371 en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## DATA-06 · Vert sapin & Bleu glacier

*Fond profond · Sobre* — Le vert sapin pose une atmosphère de soirée ; le texte crème reste confortable et l’orange brûlé signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#093C23` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#BAF2F1` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#093C23` |
| Texte | `#F9F1E5` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#62CAC9` | Lagon | 8 % | boutons d’action, une seule couleur pour tous | `#093C23` |
| Accent | `#C84C37` | Orange brûlé | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#29523A` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B0A89D` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Fond vert sapin partout, sections bleu glacier pour les témoignages ou les prix. Le bouton lagon est la seule zone claire et vive. La sobriété vient de la retenue : un seul aplat bleu glacier par page suffit.

**Lisibilité vérifiée** : texte/fond 11.1:1, bouton 6.4:1.

```css
:root {
  --fond: #093C23;
  --surface: #29523A;
  --texte: #F9F1E5;
  --texte-doux: #B0A89D;
  --section: #BAF2F1;
  --sur-section: #093C23;
  --bouton: #62CAC9;
  --sur-bouton: #093C23;
  --accent: #C84C37;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DATA-06, sans autre couleur ni dégradé. Fond #093C23, texte #F9F1E5, texte secondaire #B0A89D. Sections alternées #BAF2F1 (texte #093C23). Cartes #29523A. Boutons #62CAC9 (texte #093C23). Accent #C84C37 en petites touches (5 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## DATA-07 · Vert nuit & Vert jade

*Fond blanc · Tech* — Un fond blanc net pour lire, et un grand aplat vert jade qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#399474` | Vert jade | 28 % | bandeaux, sections alternées, pied de page | `#15120F` |
| Texte | `#00281C` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#00281C` | Vert nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFA284` | Saumon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00281C` |
| Surface | `#EBF8F2` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#496F61` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert jade en haut ou au milieu de page (et en pied de page). Bouton vert nuit, accent saumon sur les badges. Utilisez le saumon pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 15.9:1, bouton 15.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EBF8F2;
  --texte: #00281C;
  --texte-doux: #496F61;
  --section: #399474;
  --sur-section: #15120F;
  --bouton: #00281C;
  --sur-bouton: #FFFFFF;
  --accent: #FFA284;
  --sur-accent: #00281C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DATA-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #00281C, texte secondaire #496F61. Sections alternées #399474 (texte #15120F). Cartes #EBF8F2. Boutons #00281C (texte #FFFFFF). Accent #FFA284 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## DATA-08 · Bleu indigo & Vert gazon

*Fond blanc · Tech · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat vert gazon qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7CB000` | Vert gazon | 28 % | bandeaux, sections alternées, pied de page | `#182406` |
| Texte | `#182406` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#00407D` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D0362B` | Rouge vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#F2F5EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5C6B4B` | Vert olive | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert gazon en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent rouge vif sur les badges. Utilisez le rouge vif pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 16.2:1, bouton 10.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F2F5EF;
  --texte: #182406;
  --texte-doux: #5C6B4B;
  --section: #7CB000;
  --sur-section: #182406;
  --bouton: #00407D;
  --sur-bouton: #FFFFFF;
  --accent: #D0362B;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DATA-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #182406, texte secondaire #5C6B4B. Sections alternées #7CB000 (texte #182406). Cartes #F2F5EF. Boutons #00407D (texte #FFFFFF). Accent #D0362B en petites touches (4 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## DATA-09 · Vert nuit & Karité

*Fond profond · Minimaliste · Hors des sentiers (audacieuse)* — Un fond vert nuit qui reste coloré, jamais noir : élégant, avec un karité qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#152A0D` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#EBD9B2` | Karité | 20 % | bandeaux, sections alternées, pied de page | `#152A0D` |
| Texte | `#EDF6EA` | Vert pâle | 12 % | titres et paragraphes |  |
| Bouton | `#8F433B` | Cannelle | 8 % | boutons d’action, une seule couleur pour tous | `#EDF6EA` |
| Accent | `#D43F36` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#2C4025` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#9EA69B` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Fond vert nuit partout, sections karité pour les témoignages ou les prix. Le bouton cannelle est la seule zone claire et vive. Une seule couleur vive suffit : le rouge vif devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 13.9:1, bouton 6.3:1.

```css
:root {
  --fond: #152A0D;
  --surface: #2C4025;
  --texte: #EDF6EA;
  --texte-doux: #9EA69B;
  --section: #EBD9B2;
  --sur-section: #152A0D;
  --bouton: #8F433B;
  --sur-bouton: #EDF6EA;
  --accent: #D43F36;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DATA-09, sans autre couleur ni dégradé. Fond #152A0D, texte #EDF6EA, texte secondaire #9EA69B. Sections alternées #EBD9B2 (texte #152A0D). Cartes #2C4025. Boutons #8F433B (texte #EDF6EA). Accent #D43F36 en petites touches (5 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## DATA-10 · Bleu pétrole & Bleu marine

*Fond blanc · Sobre · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat bleu marine qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#183D68` | Bleu marine | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0A131E` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#006064` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#C83E33` | Brique | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#F0F7FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#515C6A` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu marine en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent brique sur les badges. La sobriété vient de la retenue : un seul aplat bleu marine par page suffit.

**Lisibilité vérifiée** : texte/fond 18.7:1, bouton 7.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F7FF;
  --texte: #0A131E;
  --texte-doux: #515C6A;
  --section: #183D68;
  --sur-section: #FFFFFF;
  --bouton: #006064;
  --sur-bouton: #FFFFFF;
  --accent: #C83E33;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES DATA-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0A131E, texte secondaire #515C6A. Sections alternées #183D68 (texte #FFFFFF). Cartes #F0F7FF. Boutons #006064 (texte #FFFFFF). Accent #C83E33 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.
