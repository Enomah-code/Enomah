# Photo, vidéo & création (PHOT) · famille Tourisme, culture & événementiel

Idéal pour : photographes, vidéastes, créateurs de contenu.

Duos de polices conseillés : STUDIO (Chivo + Chivo Mono), FACADE (Darker Grotesque + Hanken Grotesk), BIJOU (Bodoni Moda + Jost).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| PHOT-01 | Rose pâle & Rouille | Fond teinté | Minimaliste | `#FFD4D1` / `#9B3738` / `#004657` |
| PHOT-02 | Mandarine & Lagon II | Fond blanc | Premium | `#FFFFFF` / `#54B7D2` / `#E28740` |
| PHOT-03 | Bleu pétrole & Ocre | Fond blanc | Audacieuse | `#FFFFFF` / `#D6812E` / `#004E5A` |
| PHOT-04 | Bordeaux & Lagon | Fond profond | Minimaliste | `#5C0417` / `#5FC1DD` / `#E39A71` |
| PHOT-05 | Bordeaux nuit & Rouille | Fond blanc | Premium | `#FFFFFF` / `#A03322` / `#2E1713` |
| PHOT-06 | Bleu pétrole & Bordeaux | Fond blanc | Audacieuse | `#FFFFFF` / `#570E16` / `#005866` |
| PHOT-07 | Bordeaux & Lagon II | Fond profond | Minimaliste | `#620315` / `#51B8CF` / `#80E6FD` |
| PHOT-08 | Jaune soleil & Vert sapin II | Fond coloré | Audacieuse · audacieuse | `#E0C500` / `#003F4E` / `#003F4E` |
| PHOT-09 | Vert d'eau & Vert jade | Fond teinté | Premium · audacieuse | `#AFE7E4` / `#289E9B` / `#773638` |
| PHOT-10 | Jaune soleil & Bleu pâle | Fond coloré | Audacieuse · audacieuse | `#E1BE47` / `#CFF3FF` / `#000000` |

## PHOT-01 · Rose pâle & Rouille

*Fond teinté · Minimaliste* — Le rose pâle donne à la page une douceur colorée : elle respire, et le rouille donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFD4D1` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#9B3738` | Rouille | 25 % | bandeaux, sections alternées, pied de page | `#FFEBE9` |
| Texte | `#310C0C` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#004657` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#FFEBE9` |
| Accent | `#FF9F6E` | Saumon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#310C0C` |
| Surface | `#FEF3F2` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#764A47` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en rouille. Le bouton vert bouteille doit être le seul élément de sa couleur. Une seule couleur vive suffit : le saumon devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 13.1:1, bouton 9.1:1.

```css
:root {
  --fond: #FFD4D1;
  --surface: #FEF3F2;
  --texte: #310C0C;
  --texte-doux: #764A47;
  --section: #9B3738;
  --sur-section: #FFEBE9;
  --bouton: #004657;
  --sur-bouton: #FFEBE9;
  --accent: #FF9F6E;
  --sur-accent: #310C0C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHOT-01, sans autre couleur ni dégradé. Fond #FFD4D1, texte #310C0C, texte secondaire #764A47. Sections alternées #9B3738 (texte #FFEBE9). Cartes #FEF3F2. Boutons #004657 (texte #FFEBE9). Accent #FF9F6E en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## PHOT-02 · Mandarine & Lagon II

*Fond blanc · Premium* — Un fond blanc net pour lire, et un grand aplat lagon qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#54B7D2` | Lagon | 28 % | bandeaux, sections alternées, pied de page | `#00212A` |
| Texte | `#00212A` | Pétrole nuit | 12 % | titres et paragraphes |  |
| Bouton | `#E28740` | Mandarine | 6 % | boutons d’action, une seule couleur pour tous | `#00212A` |
| Accent | `#D1442F` | Rouge vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#EEF8FC` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#486973` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau lagon en haut ou au milieu de page (et en pied de page). Bouton mandarine, accent rouge vif sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 16.8:1, bouton 6.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF8FC;
  --texte: #00212A;
  --texte-doux: #486973;
  --section: #54B7D2;
  --sur-section: #00212A;
  --bouton: #E28740;
  --sur-bouton: #00212A;
  --accent: #D1442F;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHOT-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #00212A, texte secondaire #486973. Sections alternées #54B7D2 (texte #00212A). Cartes #EEF8FC. Boutons #E28740 (texte #00212A). Accent #D1442F en petites touches (4 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## PHOT-03 · Bleu pétrole & Ocre

*Fond blanc · Audacieuse* — Un fond blanc net pour lire, et un grand aplat ocre qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D6812E` | Ocre | 28 % | bandeaux, sections alternées, pied de page | `#291503` |
| Texte | `#291503` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004E5A` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#E1634D` | Terracotta | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#291503` |
| Surface | `#FDF5EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#745C47` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau ocre en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent terracotta sur les badges. Osez le titre géant en haut de page et un seul bouton bleu pétrole par écran.

**Lisibilité vérifiée** : texte/fond 17.5:1, bouton 9.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FDF5EE;
  --texte: #291503;
  --texte-doux: #745C47;
  --section: #D6812E;
  --sur-section: #291503;
  --bouton: #004E5A;
  --sur-bouton: #FFFFFF;
  --accent: #E1634D;
  --sur-accent: #291503;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHOT-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #291503, texte secondaire #745C47. Sections alternées #D6812E (texte #291503). Cartes #FDF5EE. Boutons #004E5A (texte #FFFFFF). Accent #E1634D en petites touches (4 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## PHOT-04 · Bordeaux & Lagon

*Fond profond · Minimaliste* — Le bordeaux pose une atmosphère de soirée ; le texte crème reste confortable et l’abricot signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#5C0417` | Bordeaux | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#5FC1DD` | Lagon | 20 % | bandeaux, sections alternées, pied de page | `#5C0417` |
| Texte | `#F8F0E2` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#E39A71` | Saumon | 8 % | boutons d’action, une seule couleur pour tous | `#5C0417` |
| Accent | `#FFB387` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#5C0417` |
| Surface | `#71272E` | Bordeaux | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AEA699` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Fond bordeaux partout, sections lagon pour les témoignages ou les prix. Le bouton saumon est la seule zone claire et vive. Une seule couleur vive suffit : l’abricot devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 12.5:1, bouton 6.1:1.

```css
:root {
  --fond: #5C0417;
  --surface: #71272E;
  --texte: #F8F0E2;
  --texte-doux: #AEA699;
  --section: #5FC1DD;
  --sur-section: #5C0417;
  --bouton: #E39A71;
  --sur-bouton: #5C0417;
  --accent: #FFB387;
  --sur-accent: #5C0417;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHOT-04, sans autre couleur ni dégradé. Fond #5C0417, texte #F8F0E2, texte secondaire #AEA699. Sections alternées #5FC1DD (texte #5C0417). Cartes #71272E. Boutons #E39A71 (texte #5C0417). Accent #FFB387 en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## PHOT-05 · Bordeaux nuit & Rouille

*Fond blanc · Premium* — Le blanc laisse toute la place au rouille : affirmé sans être bruyant, avec un bouton bordeaux nuit qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#A03322` | Rouille | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#2E1713` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#2E1713` | Bordeaux nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC098` | Pêche | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2E1713` |
| Surface | `#FFF2EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#795C57` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau rouille en haut ou au milieu de page (et en pied de page). Bouton bordeaux nuit, accent pêche sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 16.8:1, bouton 16.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF2EF;
  --texte: #2E1713;
  --texte-doux: #795C57;
  --section: #A03322;
  --sur-section: #FFFFFF;
  --bouton: #2E1713;
  --sur-bouton: #FFFFFF;
  --accent: #FFC098;
  --sur-accent: #2E1713;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHOT-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2E1713, texte secondaire #795C57. Sections alternées #A03322 (texte #FFFFFF). Cartes #FFF2EF. Boutons #2E1713 (texte #FFFFFF). Accent #FFC098 en petites touches (4 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## PHOT-06 · Bleu pétrole & Bordeaux

*Fond blanc · Audacieuse* — Blanc pour lire, bordeaux pour marquer, mandarine pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#570E16` | Bordeaux | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#270C0D` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#005866` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FC8645` | Mandarine | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#270C0D` |
| Surface | `#FCF2F2` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#755353` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bordeaux en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent mandarine sur les badges. Osez le titre géant en haut de page et un seul bouton bleu pétrole par écran.

**Lisibilité vérifiée** : texte/fond 18.3:1, bouton 8.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF2F2;
  --texte: #270C0D;
  --texte-doux: #755353;
  --section: #570E16;
  --sur-section: #FFFFFF;
  --bouton: #005866;
  --sur-bouton: #FFFFFF;
  --accent: #FC8645;
  --sur-accent: #270C0D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHOT-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #270C0D, texte secondaire #755353. Sections alternées #570E16 (texte #FFFFFF). Cartes #FCF2F2. Boutons #005866 (texte #FFFFFF). Accent #FC8645 en petites touches (4 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## PHOT-07 · Bordeaux & Lagon II

*Fond profond · Minimaliste* — Le bordeaux pose une atmosphère de soirée ; le texte albâtre reste confortable et l’abricot signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#620315` | Bordeaux | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#51B8CF` | Lagon | 20 % | bandeaux, sections alternées, pied de page | `#620315` |
| Texte | `#FDEDEC` | Albâtre | 12 % | titres et paragraphes |  |
| Bouton | `#80E6FD` | Aqua | 8 % | boutons d’action, une seule couleur pour tous | `#620315` |
| Accent | `#FFBE83` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#620315` |
| Surface | `#76262C` | Acajou | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B4A5A4` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Fond bordeaux partout, sections lagon pour les témoignages ou les prix. Le bouton aqua est la seule zone claire et vive. Une seule couleur vive suffit : l’abricot devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 12.0:1, bouton 9.5:1.

```css
:root {
  --fond: #620315;
  --surface: #76262C;
  --texte: #FDEDEC;
  --texte-doux: #B4A5A4;
  --section: #51B8CF;
  --sur-section: #620315;
  --bouton: #80E6FD;
  --sur-bouton: #620315;
  --accent: #FFBE83;
  --sur-accent: #620315;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHOT-07, sans autre couleur ni dégradé. Fond #620315, texte #FDEDEC, texte secondaire #B4A5A4. Sections alternées #51B8CF (texte #620315). Cartes #76262C. Boutons #80E6FD (texte #620315). Accent #FFBE83 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## PHOT-08 · Jaune soleil & Vert sapin II

*Fond coloré · Audacieuse · Hors des sentiers (audacieuse)* — Le jaune soleil occupe l’espace comme une affiche ; le hibiscus n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E0C500` | Jaune soleil | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003F4E` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#FFF5E2` |
| Texte | `#231F07` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#003F4E` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#FFF5E2` |
| Accent | `#CE3C47` | Hibiscus | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#F6F4E5` | Crème | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#555138` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Le jaune soleil en fond du haut de page, puis alternez avec des sections vert sapin. Bouton vert sapin, et le hibiscus une seule fois par écran. Osez le titre géant en haut de page et un seul bouton vert sapin par écran.

**Lisibilité vérifiée** : texte/fond 9.6:1, bouton 10.7:1.

```css
:root {
  --fond: #E0C500;
  --surface: #F6F4E5;
  --texte: #231F07;
  --texte-doux: #555138;
  --section: #003F4E;
  --sur-section: #FFF5E2;
  --bouton: #003F4E;
  --sur-bouton: #FFF5E2;
  --accent: #CE3C47;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHOT-08, sans autre couleur ni dégradé. Fond #E0C500, texte #231F07, texte secondaire #555138. Sections alternées #003F4E (texte #FFF5E2). Cartes #F6F4E5. Boutons #003F4E (texte #FFF5E2). Accent #CE3C47 en petites touches (5 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## PHOT-09 · Vert d'eau & Vert jade

*Fond teinté · Premium · Hors des sentiers (audacieuse)* — Le vert d’eau donne à la page une douceur colorée : elle respire, et le vert jade donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#AFE7E4` | Vert d'eau | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#289E9B` | Vert jade | 25 % | bandeaux, sections alternées, pied de page | `#1D0A0B` |
| Texte | `#1D0A0B` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#773638` | Acajou | 7 % | boutons d’action, une seule couleur pour tous | `#FAF3E7` |
| Accent | `#FFC08E` | Pêche | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1D0A0B` |
| Surface | `#ECFAF9` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5F4748` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Gardez le vert d’eau comme fond général, une section sur deux en vert jade. Le bouton acajou doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 14.0:1, bouton 8.0:1.

```css
:root {
  --fond: #AFE7E4;
  --surface: #ECFAF9;
  --texte: #1D0A0B;
  --texte-doux: #5F4748;
  --section: #289E9B;
  --sur-section: #1D0A0B;
  --bouton: #773638;
  --sur-bouton: #FAF3E7;
  --accent: #FFC08E;
  --sur-accent: #1D0A0B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHOT-09, sans autre couleur ni dégradé. Fond #AFE7E4, texte #1D0A0B, texte secondaire #5F4748. Sections alternées #289E9B (texte #1D0A0B). Cartes #ECFAF9. Boutons #773638 (texte #FAF3E7). Accent #FFC08E en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## PHOT-10 · Jaune soleil & Bleu pâle

*Fond coloré · Audacieuse · Hors des sentiers (audacieuse)* — Un grand aplat jaune soleil : la marque est reconnaissable de loin. Le bleu pâle calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E1BE47` | Jaune soleil | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#CFF3FF` | Bleu pâle | 20 % | bandeaux, sections alternées, pied de page | `#000000` |
| Texte | `#000000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000000` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#F4F1E5` |
| Accent | `#CB4145` | Hibiscus | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#FCF7E8` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#2A2A2A` | Anthracite | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Le jaune soleil en fond du haut de page, puis alternez avec des sections bleu pâle. Bouton ébène, et le hibiscus une seule fois par écran. Osez le titre géant en haut de page et un seul bouton ébène par écran.

**Lisibilité vérifiée** : texte/fond 11.7:1, bouton 18.6:1.

```css
:root {
  --fond: #E1BE47;
  --surface: #FCF7E8;
  --texte: #000000;
  --texte-doux: #2A2A2A;
  --section: #CFF3FF;
  --sur-section: #000000;
  --bouton: #000000;
  --sur-bouton: #F4F1E5;
  --accent: #CB4145;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHOT-10, sans autre couleur ni dégradé. Fond #E1BE47, texte #000000, texte secondaire #2A2A2A. Sections alternées #CFF3FF (texte #000000). Cartes #FCF7E8. Boutons #000000 (texte #F4F1E5). Accent #CB4145 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.
