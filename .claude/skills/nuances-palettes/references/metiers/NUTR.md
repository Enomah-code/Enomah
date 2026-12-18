# Nutrition & diététique (NUTR) · famille Santé & bien-être

Idéal pour : diététiciens, jus, compléments.

Duos de polices conseillés : SEVE (Fraunces + Figtree), TORREFACTION (Caprasimo + Rethink Sans), SOIN (Lexend + Lexend).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| NUTR-01 | Mandarine & Vert palmier | Fond blanc | Nature | `#FFFFFF` / `#226412` / `#EA8751` |
| NUTR-02 | Vert prairie & Jaune soleil | Fond coloré | Solaire | `#40B538` / `#E3CC54` / `#0C1D0A` |
| NUTR-03 | Vert palmier & Mandarine | Fond blanc | Douce | `#FFFFFF` / `#DE7F40` / `#205F23` |
| NUTR-04 | Vert sapin & Jaune soleil | Fond profond | Nature | `#18361F` / `#E3C447` / `#FFC5B5` |
| NUTR-05 | Karité & Mandarine | Fond teinté | Solaire | `#F8D2A9` / `#E0832C` / `#145800` |
| NUTR-06 | Vert nuit & Vieux rose | Fond profond | Douce | `#10280C` / `#CF9476` / `#FFBF9F` |
| NUTR-07 | Lin & Pistache | Fond teinté | Nature | `#FADEC7` / `#90BE77` / `#D8862F` |
| NUTR-08 | Menthe & Aubergine | Fond coloré | Solaire · audacieuse | `#7CE9BB` / `#4A1E34` / `#220314` |
| NUTR-09 | Vert sapin & Bois de rose | Fond blanc | Nature · audacieuse | `#FFFFFF` / `#A75357` / `#023A02` |
| NUTR-10 | Vert sapin & Chocolat | Fond blanc | Nature · audacieuse | `#FFFFFF` / `#521015` / `#113B00` |

## NUTR-01 · Mandarine & Vert palmier

*Fond blanc · Nature* — Un fond blanc net pour lire, et un grand aplat vert palmier qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#226412` | Vert palmier | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#081C05` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#EA8751` | Mandarine | 6 % | boutons d’action, une seule couleur pour tous | `#081C05` |
| Accent | `#E0D14B` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#081C05` |
| Surface | `#EFF6EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4F654A` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert palmier en haut ou au milieu de page (et en pied de page). Bouton mandarine, accent jaune soleil sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 17.8:1, bouton 6.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF6EE;
  --texte: #081C05;
  --texte-doux: #4F654A;
  --section: #226412;
  --sur-section: #FFFFFF;
  --bouton: #EA8751;
  --sur-bouton: #081C05;
  --accent: #E0D14B;
  --sur-accent: #081C05;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES NUTR-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #081C05, texte secondaire #4F654A. Sections alternées #226412 (texte #FFFFFF). Cartes #EFF6EE. Boutons #EA8751 (texte #081C05). Accent #E0D14B en petites touches (4 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## NUTR-02 · Vert prairie & Jaune soleil

*Fond coloré · Solaire* — Un grand aplat vert prairie : la marque est reconnaissable de loin. Le jaune soleil calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#40B538` | Vert prairie | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E3CC54` | Jaune soleil | 20 % | bandeaux, sections alternées, pied de page | `#0C1D0A` |
| Texte | `#0C1D0A` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#0C1D0A` | Olive nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FFF2E5` |
| Accent | `#CF4424` | Orange brûlé | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#F0FBEF` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#253723` | Vert sapin | — | légendes, dates, textes secondaires |  |

**Polices** (duo TORREFACTION) : titres **Caprasimo** 400, texte **Rethink Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Caprasimo&family=Rethink+Sans:wght@400;600&display=swap

**Comment faire** : Le vert prairie en fond du haut de page, puis alternez avec des sections jaune soleil. Bouton olive nuit, et l’orange brûlé une seule fois par écran. Alternez des sections jaune soleil et vert prairie pour rythmer la page ; l’orange brûlé fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 6.6:1, bouton 16.0:1.

```css
:root {
  --fond: #40B538;
  --surface: #F0FBEF;
  --texte: #0C1D0A;
  --texte-doux: #253723;
  --section: #E3CC54;
  --sur-section: #0C1D0A;
  --bouton: #0C1D0A;
  --sur-bouton: #FFF2E5;
  --accent: #CF4424;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES NUTR-02, sans autre couleur ni dégradé. Fond #40B538, texte #0C1D0A, texte secondaire #253723. Sections alternées #E3CC54 (texte #0C1D0A). Cartes #F0FBEF. Boutons #0C1D0A (texte #FFF2E5). Accent #CF4424 en petites touches (5 % de l’écran). Polices Google Fonts : titres Caprasimo 400, texte Rethink Sans 400.

## NUTR-03 · Vert palmier & Mandarine

*Fond blanc · Douce* — Le blanc laisse toute la place au mandarine : affirmé sans être bruyant, avec un bouton vert palmier qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#DE7F40` | Mandarine | 28 % | bandeaux, sections alternées, pied de page | `#231005` |
| Texte | `#231005` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#205F23` | Vert palmier | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#CCAD00` | Moutarde | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#231005` |
| Surface | `#FBF1EC` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6F574A` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau mandarine en haut ou au milieu de page (et en pied de page). Bouton vert palmier, accent moutarde sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 18.3:1, bouton 7.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF1EC;
  --texte: #231005;
  --texte-doux: #6F574A;
  --section: #DE7F40;
  --sur-section: #231005;
  --bouton: #205F23;
  --sur-bouton: #FFFFFF;
  --accent: #CCAD00;
  --sur-accent: #231005;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES NUTR-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #231005, texte secondaire #6F574A. Sections alternées #DE7F40 (texte #231005). Cartes #FBF1EC. Boutons #205F23 (texte #FFFFFF). Accent #CCAD00 en petites touches (4 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## NUTR-04 · Vert sapin & Jaune soleil

*Fond profond · Nature* — Un fond vert sapin qui reste coloré, jamais noir : élégant, avec un jaune soleil qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#18361F` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E3C447` | Jaune soleil | 20 % | bandeaux, sections alternées, pied de page | `#18361F` |
| Texte | `#ECF7EE` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#FFC5B5` | Pêche | 8 % | boutons d’action, une seule couleur pour tous | `#18361F` |
| Accent | `#FFAB95` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#18361F` |
| Surface | `#304B35` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A2ACA3` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections jaune soleil pour les témoignages ou les prix. Le bouton pêche est la seule zone claire et vive. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 12.0:1, bouton 8.8:1.

```css
:root {
  --fond: #18361F;
  --surface: #304B35;
  --texte: #ECF7EE;
  --texte-doux: #A2ACA3;
  --section: #E3C447;
  --sur-section: #18361F;
  --bouton: #FFC5B5;
  --sur-bouton: #18361F;
  --accent: #FFAB95;
  --sur-accent: #18361F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES NUTR-04, sans autre couleur ni dégradé. Fond #18361F, texte #ECF7EE, texte secondaire #A2ACA3. Sections alternées #E3C447 (texte #18361F). Cartes #304B35. Boutons #FFC5B5 (texte #18361F). Accent #FFAB95 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## NUTR-05 · Karité & Mandarine

*Fond teinté · Solaire* — Fond karité pour la lecture, aplats mandarine pour les moments forts, brique pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F8D2A9` | Karité | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E0832C` | Mandarine | 25 % | bandeaux, sections alternées, pied de page | `#2A1707` |
| Texte | `#2A1707` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#145800` | Vert forêt | 7 % | boutons d’action, une seule couleur pour tous | `#FAEFE3` |
| Accent | `#C24431` | Brique | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#FEF5EA` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#695241` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo TORREFACTION) : titres **Caprasimo** 400, texte **Rethink Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Caprasimo&family=Rethink+Sans:wght@400;600&display=swap

**Comment faire** : Gardez le karité comme fond général, une section sur deux en mandarine. Le bouton vert forêt doit être le seul élément de sa couleur. Alternez des sections mandarine et karité pour rythmer la page ; le brique fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 12.1:1, bouton 7.6:1.

```css
:root {
  --fond: #F8D2A9;
  --surface: #FEF5EA;
  --texte: #2A1707;
  --texte-doux: #695241;
  --section: #E0832C;
  --sur-section: #2A1707;
  --bouton: #145800;
  --sur-bouton: #FAEFE3;
  --accent: #C24431;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES NUTR-05, sans autre couleur ni dégradé. Fond #F8D2A9, texte #2A1707, texte secondaire #695241. Sections alternées #E0832C (texte #2A1707). Cartes #FEF5EA. Boutons #145800 (texte #FAEFE3). Accent #C24431 en petites touches (5 % de l’écran). Polices Google Fonts : titres Caprasimo 400, texte Rethink Sans 400.

## NUTR-06 · Vert nuit & Vieux rose

*Fond profond · Douce* — Le vert nuit pose une atmosphère de soirée ; le texte crème reste confortable et le jaune soleil signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#10280C` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#CF9476` | Vieux rose | 20 % | bandeaux, sections alternées, pied de page | `#10280C` |
| Texte | `#FEF0E2` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#FFBF9F` | Pêche | 8 % | boutons d’action, une seule couleur pour tous | `#10280C` |
| Accent | `#F4BF00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#10280C` |
| Surface | `#2B4127` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#ADA093` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections vieux rose pour les témoignages ou les prix. Le bouton pêche est la seule zone claire et vive. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 14.1:1, bouton 9.9:1.

```css
:root {
  --fond: #10280C;
  --surface: #2B4127;
  --texte: #FEF0E2;
  --texte-doux: #ADA093;
  --section: #CF9476;
  --sur-section: #10280C;
  --bouton: #FFBF9F;
  --sur-bouton: #10280C;
  --accent: #F4BF00;
  --sur-accent: #10280C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES NUTR-06, sans autre couleur ni dégradé. Fond #10280C, texte #FEF0E2, texte secondaire #ADA093. Sections alternées #CF9476 (texte #10280C). Cartes #2B4127. Boutons #FFBF9F (texte #10280C). Accent #F4BF00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## NUTR-07 · Lin & Pistache

*Fond teinté · Nature* — Fond lin pour la lecture, aplats pistache pour les moments forts, moutarde pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FADEC7` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#90BE77` | Pistache | 25 % | bandeaux, sections alternées, pied de page | `#132408` |
| Texte | `#132408` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#D8862F` | Ocre | 7 % | boutons d’action, une seule couleur pour tous | `#132408` |
| Accent | `#CAB900` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#132408` |
| Surface | `#FDF6F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4F6345` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en pistache. Le bouton ocre doit être le seul élément de sa couleur. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 12.7:1, bouton 5.7:1.

```css
:root {
  --fond: #FADEC7;
  --surface: #FDF6F0;
  --texte: #132408;
  --texte-doux: #4F6345;
  --section: #90BE77;
  --sur-section: #132408;
  --bouton: #D8862F;
  --sur-bouton: #132408;
  --accent: #CAB900;
  --sur-accent: #132408;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES NUTR-07, sans autre couleur ni dégradé. Fond #FADEC7, texte #132408, texte secondaire #4F6345. Sections alternées #90BE77 (texte #132408). Cartes #FDF6F0. Boutons #D8862F (texte #132408). Accent #CAB900 en petites touches (5 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## NUTR-08 · Menthe & Aubergine

*Fond coloré · Solaire · Hors des sentiers (audacieuse)* — Le menthe en plein écran fait toute l’identité ; le bordeaux nuit donne la force du texte et l’aubergine structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#7CE9BB` | Menthe | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#4A1E34` | Aubergine | 20 % | bandeaux, sections alternées, pied de page | `#FFF2E6` |
| Texte | `#220314` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#220314` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FFF2E6` |
| Accent | `#FFAF79` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#220314` |
| Surface | `#EBFBF3` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#643D50` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo TORREFACTION) : titres **Caprasimo** 400, texte **Rethink Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Caprasimo&family=Rethink+Sans:wght@400;600&display=swap

**Comment faire** : Le menthe en fond du haut de page, puis alternez avec des sections aubergine. Bouton bordeaux nuit, et l’abricot une seule fois par écran. Alternez des sections aubergine et menthe pour rythmer la page ; l’abricot fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 13.0:1, bouton 17.5:1.

```css
:root {
  --fond: #7CE9BB;
  --surface: #EBFBF3;
  --texte: #220314;
  --texte-doux: #643D50;
  --section: #4A1E34;
  --sur-section: #FFF2E6;
  --bouton: #220314;
  --sur-bouton: #FFF2E6;
  --accent: #FFAF79;
  --sur-accent: #220314;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES NUTR-08, sans autre couleur ni dégradé. Fond #7CE9BB, texte #220314, texte secondaire #643D50. Sections alternées #4A1E34 (texte #FFF2E6). Cartes #EBFBF3. Boutons #220314 (texte #FFF2E6). Accent #FFAF79 en petites touches (5 % de l’écran). Polices Google Fonts : titres Caprasimo 400, texte Rethink Sans 400.

## NUTR-09 · Vert sapin & Bois de rose

*Fond blanc · Nature · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au bois de rose : affirmé sans être bruyant, avec un bouton vert sapin qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#A75357` | Bois de rose | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#330F12` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#023A02` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D6B400` | Safran | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#330F12` |
| Surface | `#FFF3F3` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#815556` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bois de rose en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent safran sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 17.2:1, bouton 13.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF3F3;
  --texte: #330F12;
  --texte-doux: #815556;
  --section: #A75357;
  --sur-section: #FFFFFF;
  --bouton: #023A02;
  --sur-bouton: #FFFFFF;
  --accent: #D6B400;
  --sur-accent: #330F12;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES NUTR-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #330F12, texte secondaire #815556. Sections alternées #A75357 (texte #FFFFFF). Cartes #FFF3F3. Boutons #023A02 (texte #FFFFFF). Accent #D6B400 en petites touches (4 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## NUTR-10 · Vert sapin & Chocolat

*Fond blanc · Nature · Hors des sentiers (audacieuse)* — Blanc pour lire, chocolat pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#521015` | Chocolat | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#220909` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#113B00` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#DBC73A` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#220909` |
| Surface | `#FBF2F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#71514F` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau chocolat en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent jaune soleil sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 12.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF2F1;
  --texte: #220909;
  --texte-doux: #71514F;
  --section: #521015;
  --sur-section: #FFFFFF;
  --bouton: #113B00;
  --sur-bouton: #FFFFFF;
  --accent: #DBC73A;
  --sur-accent: #220909;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES NUTR-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #220909, texte secondaire #71514F. Sections alternées #521015 (texte #FFFFFF). Cartes #FBF2F1. Boutons #113B00 (texte #FFFFFF). Accent #DBC73A en petites touches (4 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).
