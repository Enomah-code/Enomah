# Pâtisserie & boulangerie (PATI) · famille Restauration & alimentation

Idéal pour : pâtissiers, boulangeries, cake designers.

Duos de polices conseillés : FOURNIL (Gloock + Karla), GOURMAND (Baloo 2 + Nunito), ECRIN (Gilda Display + Mulish).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| PATI-01 | Chocolat & Tabac | Fond blanc | Douce | `#FFFFFF` / `#794C00` / `#432800` |
| PATI-02 | Chocolat & Rose bonbon | Fond profond | Chaleureuse | `#4C3107` / `#FA6E96` / `#92C976` |
| PATI-03 | Chocolat & Rose pâle | Fond profond | Douce | `#502C0B` / `#FAD4DD` / `#F69CB3` |
| PATI-04 | Pêche & Caramel | Fond teinté | Chaleureuse | `#FFCCCD` / `#B87D24` / `#78001F` |
| PATI-05 | Bordeaux & Chocolat | Fond blanc | Douce | `#FFFFFF` / `#462800` / `#670C32` |
| PATI-06 | Olive nuit & Ocre | Fond blanc | Chaleureuse | `#FFFFFF` / `#BD7B00` / `#2F1B00` |
| PATI-07 | Lin & Or | Fond teinté | Douce | `#E7E1D1` / `#CF9563` / `#603300` |
| PATI-08 | Bissap & Moutarde | Fond blanc | Douce · audacieuse | `#FFFFFF` / `#C5A223` / `#73335B` |
| PATI-09 | Moutarde & Jaune pâle | Fond coloré | Chaleureuse · audacieuse | `#C29500` / `#FCEBCF` / `#4F2900` |
| PATI-10 | Menthe & Chocolat | Fond coloré | Douce · audacieuse | `#93E9DA` / `#492F35` / `#492F35` |

## PATI-01 · Chocolat & Tabac

*Fond blanc · Douce* — Un fond blanc net pour lire, et un grand aplat tabac qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#794C00` | Tabac | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#21170C` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#432800` | Chocolat | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#38A14A` | Vert prairie | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#21170C` |
| Surface | `#FEF5EB` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6A5E51` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo FOURNIL) : titres **Gloock** 400, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Gloock&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau tabac en haut ou au milieu de page (et en pied de page). Bouton chocolat, accent vert prairie sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 17.6:1, bouton 13.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF5EB;
  --texte: #21170C;
  --texte-doux: #6A5E51;
  --section: #794C00;
  --sur-section: #FFFFFF;
  --bouton: #432800;
  --sur-bouton: #FFFFFF;
  --accent: #38A14A;
  --sur-accent: #21170C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PATI-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #21170C, texte secondaire #6A5E51. Sections alternées #794C00 (texte #FFFFFF). Cartes #FEF5EB. Boutons #432800 (texte #FFFFFF). Accent #38A14A en petites touches (4 % de l’écran). Polices Google Fonts : titres Gloock 400, texte Karla 400.

## PATI-02 · Chocolat & Rose bonbon

*Fond profond · Chaleureuse* — Un fond chocolat qui reste coloré, jamais noir : élégant, avec un rose bonbon qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#4C3107` | Chocolat | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FA6E96` | Rose bonbon | 20 % | bandeaux, sections alternées, pied de page | `#15120F` |
| Texte | `#FBF0E6` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#92C976` | Pistache | 8 % | boutons d’action, une seule couleur pour tous | `#4C3107` |
| Accent | `#9ADD78` | Vert lime | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#4C3107` |
| Surface | `#664C2B` | Tabac | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B4AAA0` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo GOURMAND) : titres **Baloo 2** 800, texte **Nunito** 400. Lien : https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&family=Nunito:wght@400;600&display=swap

**Comment faire** : Fond chocolat partout, sections rose bonbon pour les témoignages ou les prix. Le bouton pistache est la seule zone claire et vive. Placez le rose bonbon derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 10.7:1, bouton 6.2:1.

```css
:root {
  --fond: #4C3107;
  --surface: #664C2B;
  --texte: #FBF0E6;
  --texte-doux: #B4AAA0;
  --section: #FA6E96;
  --sur-section: #15120F;
  --bouton: #92C976;
  --sur-bouton: #4C3107;
  --accent: #9ADD78;
  --sur-accent: #4C3107;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PATI-02, sans autre couleur ni dégradé. Fond #4C3107, texte #FBF0E6, texte secondaire #B4AAA0. Sections alternées #FA6E96 (texte #15120F). Cartes #664C2B. Boutons #92C976 (texte #4C3107). Accent #9ADD78 en petites touches (5 % de l’écran). Polices Google Fonts : titres Baloo 2 800, texte Nunito 400.

## PATI-03 · Chocolat & Rose pâle

*Fond profond · Douce* — Un fond chocolat qui reste coloré, jamais noir : élégant, avec un rose pâle qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#502C0B` | Chocolat | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FAD4DD` | Rose pâle | 20 % | bandeaux, sections alternées, pied de page | `#502C0B` |
| Texte | `#FFF4EC` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#F69CB3` | Rose bonbon | 8 % | boutons d’action, une seule couleur pour tous | `#502C0B` |
| Accent | `#5C9F45` | Vert gazon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#68462A` | Châtaigne | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B6ACA4` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Fond chocolat partout, sections rose pâle pour les témoignages ou les prix. Le bouton rose bonbon est la seule zone claire et vive. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 11.4:1, bouton 6.1:1.

```css
:root {
  --fond: #502C0B;
  --surface: #68462A;
  --texte: #FFF4EC;
  --texte-doux: #B6ACA4;
  --section: #FAD4DD;
  --sur-section: #502C0B;
  --bouton: #F69CB3;
  --sur-bouton: #502C0B;
  --accent: #5C9F45;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PATI-03, sans autre couleur ni dégradé. Fond #502C0B, texte #FFF4EC, texte secondaire #B6ACA4. Sections alternées #FAD4DD (texte #502C0B). Cartes #68462A. Boutons #F69CB3 (texte #502C0B). Accent #5C9F45 en petites touches (5 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## PATI-04 · Pêche & Caramel

*Fond teinté · Chaleureuse* — Fond pêche pour la lecture, aplats caramel pour les moments forts, vert prairie pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFCCCD` | Pêche | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#B87D24` | Caramel | 25 % | bandeaux, sections alternées, pied de page | `#230709` |
| Texte | `#230709` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#78001F` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#FFF1E1` |
| Accent | `#26A130` | Vert prairie | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#230709` |
| Surface | `#FEF0F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#684545` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo FOURNIL) : titres **Gloock** 400, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Gloock&family=Karla:wght@400;600&display=swap

**Comment faire** : Gardez le pêche comme fond général, une section sur deux en caramel. Le bouton bordeaux doit être le seul élément de sa couleur. Placez le caramel derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 13.4:1, bouton 10.4:1.

```css
:root {
  --fond: #FFCCCD;
  --surface: #FEF0F0;
  --texte: #230709;
  --texte-doux: #684545;
  --section: #B87D24;
  --sur-section: #230709;
  --bouton: #78001F;
  --sur-bouton: #FFF1E1;
  --accent: #26A130;
  --sur-accent: #230709;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PATI-04, sans autre couleur ni dégradé. Fond #FFCCCD, texte #230709, texte secondaire #684545. Sections alternées #B87D24 (texte #230709). Cartes #FEF0F0. Boutons #78001F (texte #FFF1E1). Accent #26A130 en petites touches (5 % de l’écran). Polices Google Fonts : titres Gloock 400, texte Karla 400.

## PATI-05 · Bordeaux & Chocolat

*Fond blanc · Douce* — Un fond blanc net pour lire, et un grand aplat chocolat qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#462800` | Chocolat | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#1C0D00` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#670C32` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#699A43` | Vert moringa | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1C0D00` |
| Surface | `#FCF4EB` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#685642` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo GOURMAND) : titres **Baloo 2** 800, texte **Nunito** 400. Lien : https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&family=Nunito:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau chocolat en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent vert moringa sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 19.0:1, bouton 12.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF4EB;
  --texte: #1C0D00;
  --texte-doux: #685642;
  --section: #462800;
  --sur-section: #FFFFFF;
  --bouton: #670C32;
  --sur-bouton: #FFFFFF;
  --accent: #699A43;
  --sur-accent: #1C0D00;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PATI-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1C0D00, texte secondaire #685642. Sections alternées #462800 (texte #FFFFFF). Cartes #FCF4EB. Boutons #670C32 (texte #FFFFFF). Accent #699A43 en petites touches (4 % de l’écran). Polices Google Fonts : titres Baloo 2 800, texte Nunito 400.

## PATI-06 · Olive nuit & Ocre

*Fond blanc · Chaleureuse* — Blanc pour lire, ocre pour marquer, vert gazon pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#BD7B00` | Ocre | 28 % | bandeaux, sections alternées, pied de page | `#2F1B00` |
| Texte | `#2F1B00` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#2F1B00` | Olive nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#59B02A` | Vert gazon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2F1B00` |
| Surface | `#FBF5EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#786144` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo FOURNIL) : titres **Gloock** 400, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Gloock&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau ocre en haut ou au milieu de page (et en pied de page). Bouton olive nuit, accent vert gazon sur les badges. Placez l’ocre derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 16.4:1, bouton 16.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF5EE;
  --texte: #2F1B00;
  --texte-doux: #786144;
  --section: #BD7B00;
  --sur-section: #2F1B00;
  --bouton: #2F1B00;
  --sur-bouton: #FFFFFF;
  --accent: #59B02A;
  --sur-accent: #2F1B00;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PATI-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2F1B00, texte secondaire #786144. Sections alternées #BD7B00 (texte #2F1B00). Cartes #FBF5EE. Boutons #2F1B00 (texte #FFFFFF). Accent #59B02A en petites touches (4 % de l’écran). Polices Google Fonts : titres Gloock 400, texte Karla 400.

## PATI-07 · Lin & Or

*Fond teinté · Douce* — Un fond lin, doux mais coloré, porte un texte bordeaux nuit très lisible ; l’or s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E7E1D1` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#CF9563` | Or | 25 % | bandeaux, sections alternées, pied de page | `#29060E` |
| Texte | `#29060E` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#603300` | Café | 7 % | boutons d’action, une seule couleur pour tous | `#FFF2E8` |
| Accent | `#7EBC60` | Vert pomme | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#29060E` |
| Surface | `#F9F7F3` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#70464C` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en or. Le bouton café doit être le seul élément de sa couleur. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 14.3:1, bouton 9.7:1.

```css
:root {
  --fond: #E7E1D1;
  --surface: #F9F7F3;
  --texte: #29060E;
  --texte-doux: #70464C;
  --section: #CF9563;
  --sur-section: #29060E;
  --bouton: #603300;
  --sur-bouton: #FFF2E8;
  --accent: #7EBC60;
  --sur-accent: #29060E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PATI-07, sans autre couleur ni dégradé. Fond #E7E1D1, texte #29060E, texte secondaire #70464C. Sections alternées #CF9563 (texte #29060E). Cartes #F9F7F3. Boutons #603300 (texte #FFF2E8). Accent #7EBC60 en petites touches (5 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## PATI-08 · Bissap & Moutarde

*Fond blanc · Douce · Hors des sentiers (audacieuse)* — Blanc pour lire, moutarde pour marquer, pêche pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C5A223` | Moutarde | 28 % | bandeaux, sections alternées, pied de page | `#181304` |
| Texte | `#181304` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#73335B` | Bissap | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC193` | Pêche | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#181304` |
| Surface | `#F8F6ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#615B49` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo GOURMAND) : titres **Baloo 2** 800, texte **Nunito** 400. Lien : https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&family=Nunito:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau moutarde en haut ou au milieu de page (et en pied de page). Bouton bissap, accent pêche sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 18.5:1, bouton 8.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F8F6ED;
  --texte: #181304;
  --texte-doux: #615B49;
  --section: #C5A223;
  --sur-section: #181304;
  --bouton: #73335B;
  --sur-bouton: #FFFFFF;
  --accent: #FFC193;
  --sur-accent: #181304;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PATI-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #181304, texte secondaire #615B49. Sections alternées #C5A223 (texte #181304). Cartes #F8F6ED. Boutons #73335B (texte #FFFFFF). Accent #FFC193 en petites touches (4 % de l’écran). Polices Google Fonts : titres Baloo 2 800, texte Nunito 400.

## PATI-09 · Moutarde & Jaune pâle

*Fond coloré · Chaleureuse · Hors des sentiers (audacieuse)* — Le moutarde occupe l’espace comme une affiche ; l’abricot n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C29500` | Moutarde | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FCEBCF` | Jaune pâle | 20 % | bandeaux, sections alternées, pied de page | `#1C0817` |
| Texte | `#1C0817` | Prune nuit | 13 % | titres et paragraphes |  |
| Bouton | `#4F2900` | Chocolat | 7 % | boutons d’action, une seule couleur pour tous | `#FBF3E0` |
| Accent | `#FFBE88` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1C0817` |
| Surface | `#FCF5E7` | Crème | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#40293A` | Aubergine | — | légendes, dates, textes secondaires |  |

**Polices** (duo FOURNIL) : titres **Gloock** 400, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Gloock&family=Karla:wght@400;600&display=swap

**Comment faire** : Le moutarde en fond du haut de page, puis alternez avec des sections jaune pâle. Bouton chocolat, et l’abricot une seule fois par écran. Placez le jaune pâle derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 6.9:1, bouton 11.5:1.

```css
:root {
  --fond: #C29500;
  --surface: #FCF5E7;
  --texte: #1C0817;
  --texte-doux: #40293A;
  --section: #FCEBCF;
  --sur-section: #1C0817;
  --bouton: #4F2900;
  --sur-bouton: #FBF3E0;
  --accent: #FFBE88;
  --sur-accent: #1C0817;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PATI-09, sans autre couleur ni dégradé. Fond #C29500, texte #1C0817, texte secondaire #40293A. Sections alternées #FCEBCF (texte #1C0817). Cartes #FCF5E7. Boutons #4F2900 (texte #FBF3E0). Accent #FFBE88 en petites touches (5 % de l’écran). Polices Google Fonts : titres Gloock 400, texte Karla 400.

## PATI-10 · Menthe & Chocolat

*Fond coloré · Douce · Hors des sentiers (audacieuse)* — Le menthe occupe l’espace comme une affiche ; l’abricot n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#93E9DA` | Menthe | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#492F35` | Chocolat | 20 % | bandeaux, sections alternées, pied de page | `#FCF1E2` |
| Texte | `#30151C` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#492F35` | Chocolat | 7 % | boutons d’action, une seule couleur pour tous | `#FCF1E2` |
| Accent | `#FFBB7C` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#30151C` |
| Surface | `#E9FBF8` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6E4E55` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Le menthe en fond du haut de page, puis alternez avec des sections chocolat. Bouton chocolat, et l’abricot une seule fois par écran. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 11.9:1, bouton 10.8:1.

```css
:root {
  --fond: #93E9DA;
  --surface: #E9FBF8;
  --texte: #30151C;
  --texte-doux: #6E4E55;
  --section: #492F35;
  --sur-section: #FCF1E2;
  --bouton: #492F35;
  --sur-bouton: #FCF1E2;
  --accent: #FFBB7C;
  --sur-accent: #30151C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PATI-10, sans autre couleur ni dégradé. Fond #93E9DA, texte #30151C, texte secondaire #6E4E55. Sections alternées #492F35 (texte #FCF1E2). Cartes #E9FBF8. Boutons #492F35 (texte #FCF1E2). Accent #FFBB7C en petites touches (5 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.
