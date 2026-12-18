# Restaurant & gastronomie (REST) · famille Restauration & alimentation

Idéal pour : restaurants, chefs, tables d'hôtes.

Duos de polices conseillés : BRAISE (Young Serif + Work Sans), VILLEGIATURE (Spectral + Karla), FOURNIL (Gloock + Karla).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| REST-01 | Karité & Cannelle | Fond teinté | Premium | `#F2D9B8` / `#91404D` / `#290B10` |
| REST-02 | Grenat & Ocre | Fond blanc | Chaleureuse | `#FFFFFF` / `#D9882F` / `#982034` |
| REST-03 | Pistache & Corail | Fond coloré | Nature | `#93D884` / `#E17A52` / `#142111` |
| REST-04 | Ambre & Cacao | Fond coloré | Premium | `#D78F4A` / `#421118` / `#0D4305` |
| REST-05 | Bordeaux & Rouge carmin | Fond blanc | Chaleureuse | `#FFFFFF` / `#AA1745` / `#640925` |
| REST-06 | Bordeaux nuit & Vert pomme | Fond profond | Nature | `#420012` / `#7DC266` / `#A4E98E` |
| REST-07 | Bordeaux & Jaune soleil | Fond profond | Premium | `#58101F` / `#FCBC53` / `#FCBC53` |
| REST-08 | Pêche & Mandarine | Fond teinté | Chaleureuse · audacieuse | `#FFD5BC` / `#DF8140` / `#00502E` |
| REST-09 | Vert palmier & Mandarine II | Fond blanc | Premium · audacieuse | `#FFFFFF` / `#EA8751` / `#136235` |
| REST-10 | Vert bouteille & Vert jade | Fond blanc | Nature · audacieuse | `#FFFFFF` / `#229B97` / `#004543` |

## REST-01 · Karité & Cannelle

*Fond teinté · Premium* — Un fond karité, doux mais coloré, porte un texte bordeaux nuit très lisible ; le cannelle s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F2D9B8` | Karité | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#91404D` | Cannelle | 25 % | bandeaux, sections alternées, pied de page | `#FFF0F1` |
| Texte | `#290B10` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#290B10` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FFF0F1` |
| Accent | `#679728` | Vert moringa | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#290B10` |
| Surface | `#FCF6EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6D484C` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo BRAISE) : titres **Young Serif** 400, texte **Work Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@400;600&display=swap

**Comment faire** : Gardez le karité comme fond général, une section sur deux en cannelle. Le bouton bordeaux nuit doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 13.4:1, bouton 16.5:1.

```css
:root {
  --fond: #F2D9B8;
  --surface: #FCF6EE;
  --texte: #290B10;
  --texte-doux: #6D484C;
  --section: #91404D;
  --sur-section: #FFF0F1;
  --bouton: #290B10;
  --sur-bouton: #FFF0F1;
  --accent: #679728;
  --sur-accent: #290B10;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES REST-01, sans autre couleur ni dégradé. Fond #F2D9B8, texte #290B10, texte secondaire #6D484C. Sections alternées #91404D (texte #FFF0F1). Cartes #FCF6EE. Boutons #290B10 (texte #FFF0F1). Accent #679728 en petites touches (5 % de l’écran). Polices Google Fonts : titres Young Serif 400, texte Work Sans 400.

## REST-02 · Grenat & Ocre

*Fond blanc · Chaleureuse* — Blanc pour lire, ocre pour marquer, vert gazon pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D9882F` | Ocre | 28 % | bandeaux, sections alternées, pied de page | `#261606` |
| Texte | `#261606` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#982034` | Grenat | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#5CB336` | Vert gazon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#261606` |
| Surface | `#FEF4EC` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#705D4B` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau ocre en haut ou au milieu de page (et en pied de page). Bouton grenat, accent vert gazon sur les badges. Placez l’ocre derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 17.5:1, bouton 8.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF4EC;
  --texte: #261606;
  --texte-doux: #705D4B;
  --section: #D9882F;
  --sur-section: #261606;
  --bouton: #982034;
  --sur-bouton: #FFFFFF;
  --accent: #5CB336;
  --sur-accent: #261606;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES REST-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #261606, texte secondaire #705D4B. Sections alternées #D9882F (texte #261606). Cartes #FEF4EC. Boutons #982034 (texte #FFFFFF). Accent #5CB336 en petites touches (4 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## REST-03 · Pistache & Corail

*Fond coloré · Nature* — Le pistache occupe l’espace comme une affiche ; le jaune soleil n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#93D884` | Pistache | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E17A52` | Corail | 20 % | bandeaux, sections alternées, pied de page | `#142111` |
| Texte | `#142111` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#142111` | Olive nuit | 7 % | boutons d’action, une seule couleur pour tous | `#E9F8E6` |
| Accent | `#FCC644` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#142111` |
| Surface | `#EFF9ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#475644` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo FOURNIL) : titres **Gloock** 400, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Gloock&family=Karla:wght@400;600&display=swap

**Comment faire** : Le pistache en fond du haut de page, puis alternez avec des sections corail. Bouton olive nuit, et le jaune soleil une seule fois par écran. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 9.9:1, bouton 15.2:1.

```css
:root {
  --fond: #93D884;
  --surface: #EFF9ED;
  --texte: #142111;
  --texte-doux: #475644;
  --section: #E17A52;
  --sur-section: #142111;
  --bouton: #142111;
  --sur-bouton: #E9F8E6;
  --accent: #FCC644;
  --sur-accent: #142111;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES REST-03, sans autre couleur ni dégradé. Fond #93D884, texte #142111, texte secondaire #475644. Sections alternées #E17A52 (texte #142111). Cartes #EFF9ED. Boutons #142111 (texte #E9F8E6). Accent #FCC644 en petites touches (5 % de l’écran). Polices Google Fonts : titres Gloock 400, texte Karla 400.

## REST-04 · Ambre & Cacao

*Fond coloré · Premium* — L’ambre occupe l’espace comme une affiche ; le pistache n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#D78F4A` | Ambre | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#421118` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#FAF2E4` |
| Texte | `#1F0B0D` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#0D4305` | Vert forêt | 7 % | boutons d’action, une seule couleur pour tous | `#FAF2E4` |
| Accent | `#95DF8A` | Pistache | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1F0B0D` |
| Surface | `#FFF3E9` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#452D2F` | Chocolat | — | légendes, dates, textes secondaires |  |

**Polices** (duo BRAISE) : titres **Young Serif** 400, texte **Work Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@400;600&display=swap

**Comment faire** : L’ambre en fond du haut de page, puis alternez avec des sections cacao. Bouton vert forêt, et le pistache une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 7.1:1, bouton 10.4:1.

```css
:root {
  --fond: #D78F4A;
  --surface: #FFF3E9;
  --texte: #1F0B0D;
  --texte-doux: #452D2F;
  --section: #421118;
  --sur-section: #FAF2E4;
  --bouton: #0D4305;
  --sur-bouton: #FAF2E4;
  --accent: #95DF8A;
  --sur-accent: #1F0B0D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES REST-04, sans autre couleur ni dégradé. Fond #D78F4A, texte #1F0B0D, texte secondaire #452D2F. Sections alternées #421118 (texte #FAF2E4). Cartes #FFF3E9. Boutons #0D4305 (texte #FAF2E4). Accent #95DF8A en petites touches (5 % de l’écran). Polices Google Fonts : titres Young Serif 400, texte Work Sans 400.

## REST-05 · Bordeaux & Rouge carmin

*Fond blanc · Chaleureuse* — Blanc pour lire, rouge carmin pour marquer, vert gazon pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#AA1745` | Rouge carmin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#2C0810` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#640925` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#69A600` | Vert gazon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2C0810` |
| Surface | `#FEF3F4` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#7C5056` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau rouge carmin en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent vert gazon sur les badges. Placez le rouge carmin derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 18.3:1, bouton 13.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF3F4;
  --texte: #2C0810;
  --texte-doux: #7C5056;
  --section: #AA1745;
  --sur-section: #FFFFFF;
  --bouton: #640925;
  --sur-bouton: #FFFFFF;
  --accent: #69A600;
  --sur-accent: #2C0810;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES REST-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2C0810, texte secondaire #7C5056. Sections alternées #AA1745 (texte #FFFFFF). Cartes #FEF3F4. Boutons #640925 (texte #FFFFFF). Accent #69A600 en petites touches (4 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## REST-06 · Bordeaux nuit & Vert pomme

*Fond profond · Nature* — Le bordeaux nuit pose une atmosphère de soirée ; le texte nacre reste confortable et le vert gazon signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#420012` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7DC266` | Vert pomme | 20 % | bandeaux, sections alternées, pied de page | `#420012` |
| Texte | `#FEEFF0` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#A4E98E` | Vert lime | 8 % | boutons d’action, une seule couleur pour tous | `#420012` |
| Accent | `#5BA541` | Vert gazon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#420012` |
| Surface | `#541A24` | Chocolat | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AC9E9F` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo BRAISE) : titres **Young Serif** 400, texte **Work Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@400;600&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections vert pomme pour les témoignages ou les prix. Le bouton vert lime est la seule zone claire et vive. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 15.2:1, bouton 11.8:1.

```css
:root {
  --fond: #420012;
  --surface: #541A24;
  --texte: #FEEFF0;
  --texte-doux: #AC9E9F;
  --section: #7DC266;
  --sur-section: #420012;
  --bouton: #A4E98E;
  --sur-bouton: #420012;
  --accent: #5BA541;
  --sur-accent: #420012;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES REST-06, sans autre couleur ni dégradé. Fond #420012, texte #FEEFF0, texte secondaire #AC9E9F. Sections alternées #7DC266 (texte #420012). Cartes #541A24. Boutons #A4E98E (texte #420012). Accent #5BA541 en petites touches (5 % de l’écran). Polices Google Fonts : titres Young Serif 400, texte Work Sans 400.

## REST-07 · Bordeaux & Jaune soleil

*Fond profond · Premium* — Le bordeaux pose une atmosphère de soirée ; le texte nacre reste confortable et le vert pomme signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#58101F` | Bordeaux | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FCBC53` | Jaune soleil | 20 % | bandeaux, sections alternées, pied de page | `#58101F` |
| Texte | `#FFEEEE` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#FCBC53` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#58101F` |
| Accent | `#8CB75C` | Vert pomme | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#58101F` |
| Surface | `#6C2B34` | Bordeaux | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B4A4A4` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo FOURNIL) : titres **Gloock** 400, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Gloock&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond bordeaux partout, sections jaune soleil pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 12.4:1, bouton 8.3:1.

```css
:root {
  --fond: #58101F;
  --surface: #6C2B34;
  --texte: #FFEEEE;
  --texte-doux: #B4A4A4;
  --section: #FCBC53;
  --sur-section: #58101F;
  --bouton: #FCBC53;
  --sur-bouton: #58101F;
  --accent: #8CB75C;
  --sur-accent: #58101F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES REST-07, sans autre couleur ni dégradé. Fond #58101F, texte #FFEEEE, texte secondaire #B4A4A4. Sections alternées #FCBC53 (texte #58101F). Cartes #6C2B34. Boutons #FCBC53 (texte #58101F). Accent #8CB75C en petites touches (5 % de l’écran). Polices Google Fonts : titres Gloock 400, texte Karla 400.

## REST-08 · Pêche & Mandarine

*Fond teinté · Chaleureuse · Hors des sentiers (audacieuse)* — Fond pêche pour la lecture, aplats mandarine pour les moments forts, framboise pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFD5BC` | Pêche | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#DF8140` | Mandarine | 25 % | bandeaux, sections alternées, pied de page | `#06190E` |
| Texte | `#06190E` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#00502E` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#FFF2E3` |
| Accent | `#CC3363` | Framboise | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#FFF4EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#44594B` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Gardez le pêche comme fond général, une section sur deux en mandarine. Le bouton vert bouteille doit être le seul élément de sa couleur. Placez le mandarine derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 13.4:1, bouton 8.7:1.

```css
:root {
  --fond: #FFD5BC;
  --surface: #FFF4EE;
  --texte: #06190E;
  --texte-doux: #44594B;
  --section: #DF8140;
  --sur-section: #06190E;
  --bouton: #00502E;
  --sur-bouton: #FFF2E3;
  --accent: #CC3363;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES REST-08, sans autre couleur ni dégradé. Fond #FFD5BC, texte #06190E, texte secondaire #44594B. Sections alternées #DF8140 (texte #06190E). Cartes #FFF4EE. Boutons #00502E (texte #FFF2E3). Accent #CC3363 en petites touches (5 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## REST-09 · Vert palmier & Mandarine II

*Fond blanc · Premium · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat mandarine qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#EA8751` | Mandarine | 28 % | bandeaux, sections alternées, pied de page | `#2B1509` |
| Texte | `#2B1509` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#136235` | Vert palmier | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D2325B` | Hibiscus | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#F9F2EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#765B4D` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo BRAISE) : titres **Young Serif** 400, texte **Work Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau mandarine en haut ou au milieu de page (et en pied de page). Bouton vert palmier, accent hibiscus sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 17.3:1, bouton 7.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F9F2EE;
  --texte: #2B1509;
  --texte-doux: #765B4D;
  --section: #EA8751;
  --sur-section: #2B1509;
  --bouton: #136235;
  --sur-bouton: #FFFFFF;
  --accent: #D2325B;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES REST-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2B1509, texte secondaire #765B4D. Sections alternées #EA8751 (texte #2B1509). Cartes #F9F2EE. Boutons #136235 (texte #FFFFFF). Accent #D2325B en petites touches (4 % de l’écran). Polices Google Fonts : titres Young Serif 400, texte Work Sans 400.

## REST-10 · Vert bouteille & Vert jade

*Fond blanc · Nature · Hors des sentiers (audacieuse)* — Blanc pour lire, vert jade pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#229B97` | Vert jade | 28 % | bandeaux, sections alternées, pied de page | `#001A19` |
| Texte | `#001A19` | Pétrole nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004543` | Vert bouteille | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F0BB00` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001A19` |
| Surface | `#EBFAF9` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#476362` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo FOURNIL) : titres **Gloock** 400, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Gloock&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert jade en haut ou au milieu de page (et en pied de page). Bouton vert bouteille, accent jaune soleil sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 18.1:1, bouton 10.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EBFAF9;
  --texte: #001A19;
  --texte-doux: #476362;
  --section: #229B97;
  --sur-section: #001A19;
  --bouton: #004543;
  --sur-bouton: #FFFFFF;
  --accent: #F0BB00;
  --sur-accent: #001A19;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES REST-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001A19, texte secondaire #476362. Sections alternées #229B97 (texte #001A19). Cartes #EBFAF9. Boutons #004543 (texte #FFFFFF). Accent #F0BB00 en petites touches (4 % de l’écran). Polices Google Fonts : titres Gloock 400, texte Karla 400.
