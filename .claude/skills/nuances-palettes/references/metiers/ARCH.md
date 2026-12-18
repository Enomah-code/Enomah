# Architecture & design d'intérieur (ARCH) · famille Bâtiment, industrie & mobilité

Idéal pour : architectes, urbanistes, designers.

Duos de polices conseillés : FACADE (Darker Grotesque + Hanken Grotesk), REVUE (Instrument Serif + Instrument Sans), STUDIO (Chivo + Chivo Mono).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| ARCH-01 | Bleu pétrole & Rouille | Fond blanc | Minimaliste | `#FFFFFF` / `#9F5216` / `#005A5E` |
| ARCH-02 | Acajou & Bleu pétrole | Fond blanc | Premium | `#FFFFFF` / `#006A6B` / `#773800` |
| ARCH-03 | Bleu glacier & Ocre | Fond teinté | Nature | `#B9E5EB` / `#C6824A` / `#512900` |
| ARCH-04 | Caramel & Vert sapin | Fond coloré | Minimaliste | `#BE7644` / `#004142` / `#56210B` |
| ARCH-05 | Vert gazon & Cacao II | Fond coloré | Premium | `#78A960` / `#3C1B06` / `#004041` |
| ARCH-06 | Chocolat & Cannelle | Fond blanc | Nature | `#FFFFFF` / `#804400` / `#552B00` |
| ARCH-07 | Châtaigne & Vert sauge | Fond blanc | Minimaliste | `#FFFFFF` / `#94B56A` / `#793E00` |
| ARCH-08 | Chocolat & Aqua II | Fond profond | Nature · audacieuse | `#502D24` / `#66D3D4` / `#E5DA7D` |
| ARCH-09 | Sable & Terracotta | Fond teinté | Minimaliste · audacieuse | `#F3D4CC` / `#D47055` / `#004043` |
| ARCH-10 | Chocolat & Bleu glacier | Fond profond | Premium · audacieuse | `#572D21` / `#C1EAEC` / `#BFAB59` |

## ARCH-01 · Bleu pétrole & Rouille

*Fond blanc · Minimaliste* — Un fond blanc net pour lire, et un grand aplat rouille qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#9F5216` | Rouille | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#2D1C11` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#005A5E` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FF8762` | Mandarine | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2D1C11` |
| Surface | `#FDF4EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#766154` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau rouille en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent mandarine sur les badges. Une seule couleur vive suffit : le mandarine devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 16.3:1, bouton 8.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FDF4EF;
  --texte: #2D1C11;
  --texte-doux: #766154;
  --section: #9F5216;
  --sur-section: #FFFFFF;
  --bouton: #005A5E;
  --sur-bouton: #FFFFFF;
  --accent: #FF8762;
  --sur-accent: #2D1C11;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARCH-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2D1C11, texte secondaire #766154. Sections alternées #9F5216 (texte #FFFFFF). Cartes #FDF4EF. Boutons #005A5E (texte #FFFFFF). Accent #FF8762 en petites touches (4 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## ARCH-02 · Acajou & Bleu pétrole

*Fond blanc · Premium* — Blanc pour lire, bleu pétrole pour marquer, moutarde pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#006A6B` | Bleu pétrole | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#001415` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#773800` | Acajou | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#A7A100` | Moutarde | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001415` |
| Surface | `#E9F8F7` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#455E5F` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu pétrole en haut ou au milieu de page (et en pied de page). Bouton acajou, accent moutarde sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 8.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #E9F8F7;
  --texte: #001415;
  --texte-doux: #455E5F;
  --section: #006A6B;
  --sur-section: #FFFFFF;
  --bouton: #773800;
  --sur-bouton: #FFFFFF;
  --accent: #A7A100;
  --sur-accent: #001415;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARCH-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001415, texte secondaire #455E5F. Sections alternées #006A6B (texte #FFFFFF). Cartes #E9F8F7. Boutons #773800 (texte #FFFFFF). Accent #A7A100 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## ARCH-03 · Bleu glacier & Ocre

*Fond teinté · Nature* — Le bleu glacier donne à la page une douceur colorée : elle respire, et l’ocre donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#B9E5EB` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C6824A` | Ocre | 25 % | bandeaux, sections alternées, pied de page | `#281100` |
| Texte | `#281100` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#512900` | Chocolat | 7 % | boutons d’action, une seule couleur pour tous | `#FDF0E3` |
| Accent | `#FE8A62` | Mandarine | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#281100` |
| Surface | `#EEF8FA` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6A4E39` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en ocre. Le bouton chocolat doit être le seul élément de sa couleur. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 13.2:1, bouton 11.2:1.

```css
:root {
  --fond: #B9E5EB;
  --surface: #EEF8FA;
  --texte: #281100;
  --texte-doux: #6A4E39;
  --section: #C6824A;
  --sur-section: #281100;
  --bouton: #512900;
  --sur-bouton: #FDF0E3;
  --accent: #FE8A62;
  --sur-accent: #281100;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARCH-03, sans autre couleur ni dégradé. Fond #B9E5EB, texte #281100, texte secondaire #6A4E39. Sections alternées #C6824A (texte #281100). Cartes #EEF8FA. Boutons #512900 (texte #FDF0E3). Accent #FE8A62 en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## ARCH-04 · Caramel & Vert sapin

*Fond coloré · Minimaliste* — Un grand aplat caramel : la marque est reconnaissable de loin. Le vert sapin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#BE7644` | Caramel | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#004142` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#FEEEDD` |
| Texte | `#000000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#56210B` | Chocolat | 7 % | boutons d’action, une seule couleur pour tous | `#FEEEDD` |
| Accent | `#FF946C` | Saumon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000000` |
| Surface | `#FFF3EC` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1B1B1B` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Le caramel en fond du haut de page, puis alternez avec des sections vert sapin. Bouton chocolat, et le saumon une seule fois par écran. Une seule couleur vive suffit : le saumon devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 5.9:1, bouton 11.4:1.

```css
:root {
  --fond: #BE7644;
  --surface: #FFF3EC;
  --texte: #000000;
  --texte-doux: #1B1B1B;
  --section: #004142;
  --sur-section: #FEEEDD;
  --bouton: #56210B;
  --sur-bouton: #FEEEDD;
  --accent: #FF946C;
  --sur-accent: #000000;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARCH-04, sans autre couleur ni dégradé. Fond #BE7644, texte #000000, texte secondaire #1B1B1B. Sections alternées #004142 (texte #FEEEDD). Cartes #FFF3EC. Boutons #56210B (texte #FEEEDD). Accent #FF946C en petites touches (5 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## ARCH-05 · Vert gazon & Cacao II

*Fond coloré · Premium* — Le vert gazon occupe l’espace comme une affiche ; le vert jade n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#78A960` | Vert gazon | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#3C1B06` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#FEEEDE` |
| Texte | `#172112` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#004041` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#FEEEDE` |
| Accent | `#009B9D` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#172112` |
| Surface | `#EEF8EA` | Vert pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#293424` | Vert sapin | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Le vert gazon en fond du haut de page, puis alternez avec des sections cacao. Bouton vert sapin, et le vert jade une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 6.1:1, bouton 10.2:1.

```css
:root {
  --fond: #78A960;
  --surface: #EEF8EA;
  --texte: #172112;
  --texte-doux: #293424;
  --section: #3C1B06;
  --sur-section: #FEEEDE;
  --bouton: #004041;
  --sur-bouton: #FEEEDE;
  --accent: #009B9D;
  --sur-accent: #172112;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARCH-05, sans autre couleur ni dégradé. Fond #78A960, texte #172112, texte secondaire #293424. Sections alternées #3C1B06 (texte #FEEEDE). Cartes #EEF8EA. Boutons #004041 (texte #FEEEDE). Accent #009B9D en petites touches (5 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## ARCH-06 · Chocolat & Cannelle

*Fond blanc · Nature* — Blanc pour lire, cannelle pour marquer, rouge vif pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#804400` | Cannelle | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#2B1D13` | Charbon | 12 % | titres et paragraphes |  |
| Bouton | `#552B00` | Chocolat | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D03B2D` | Rouge vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#FCF5F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#736256` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau cannelle en haut ou au milieu de page (et en pied de page). Bouton chocolat, accent rouge vif sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 16.3:1, bouton 12.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF5F0;
  --texte: #2B1D13;
  --texte-doux: #736256;
  --section: #804400;
  --sur-section: #FFFFFF;
  --bouton: #552B00;
  --sur-bouton: #FFFFFF;
  --accent: #D03B2D;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARCH-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2B1D13, texte secondaire #736256. Sections alternées #804400 (texte #FFFFFF). Cartes #FCF5F0. Boutons #552B00 (texte #FFFFFF). Accent #D03B2D en petites touches (4 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## ARCH-07 · Châtaigne & Vert sauge

*Fond blanc · Minimaliste* — Un fond blanc net pour lire, et un grand aplat vert sauge qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#94B56A` | Vert sauge | 28 % | bandeaux, sections alternées, pied de page | `#0E1900` |
| Texte | `#0E1900` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#793E00` | Châtaigne | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#009597` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0E1900` |
| Surface | `#F2F5EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#546343` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sauge en haut ou au milieu de page (et en pied de page). Bouton châtaigne, accent vert jade sur les badges. Une seule couleur vive suffit : le vert jade devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 18.1:1, bouton 8.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F2F5EF;
  --texte: #0E1900;
  --texte-doux: #546343;
  --section: #94B56A;
  --sur-section: #0E1900;
  --bouton: #793E00;
  --sur-bouton: #FFFFFF;
  --accent: #009597;
  --sur-accent: #0E1900;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARCH-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0E1900, texte secondaire #546343. Sections alternées #94B56A (texte #0E1900). Cartes #F2F5EF. Boutons #793E00 (texte #FFFFFF). Accent #009597 en petites touches (4 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## ARCH-08 · Chocolat & Aqua II

*Fond profond · Nature · Hors des sentiers (audacieuse)* — Un fond chocolat qui reste coloré, jamais noir : élégant, avec un aqua qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#502D24` | Chocolat | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#66D3D4` | Aqua | 20 % | bandeaux, sections alternées, pied de page | `#502D24` |
| Texte | `#FFF1ED` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#E5DA7D` | Citron | 8 % | boutons d’action, une seule couleur pour tous | `#502D24` |
| Accent | `#C5B500` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#502D24` |
| Surface | `#66443C` | Châtaigne | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B7AAA6` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond chocolat partout, sections aqua pour les témoignages ou les prix. Le bouton citron est la seule zone claire et vive. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 10.9:1, bouton 8.4:1.

```css
:root {
  --fond: #502D24;
  --surface: #66443C;
  --texte: #FFF1ED;
  --texte-doux: #B7AAA6;
  --section: #66D3D4;
  --sur-section: #502D24;
  --bouton: #E5DA7D;
  --sur-bouton: #502D24;
  --accent: #C5B500;
  --sur-accent: #502D24;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARCH-08, sans autre couleur ni dégradé. Fond #502D24, texte #FFF1ED, texte secondaire #B7AAA6. Sections alternées #66D3D4 (texte #502D24). Cartes #66443C. Boutons #E5DA7D (texte #502D24). Accent #C5B500 en petites touches (5 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## ARCH-09 · Sable & Terracotta

*Fond teinté · Minimaliste · Hors des sentiers (audacieuse)* — Le sable donne à la page une douceur colorée : elle respire, et le terracotta donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F3D4CC` | Sable | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D47055` | Terracotta | 25 % | bandeaux, sections alternées, pied de page | `#0A2325` |
| Texte | `#0A2325` | Pétrole nuit | 13 % | titres et paragraphes |  |
| Bouton | `#004043` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#FFF2EE` |
| Accent | `#948F32` | Laiton | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0A2325` |
| Surface | `#FBF3F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#465F62` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Gardez le sable comme fond général, une section sur deux en terracotta. Le bouton vert sapin doit être le seul élément de sa couleur. Une seule couleur vive suffit : le laiton devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 11.8:1, bouton 10.6:1.

```css
:root {
  --fond: #F3D4CC;
  --surface: #FBF3F1;
  --texte: #0A2325;
  --texte-doux: #465F62;
  --section: #D47055;
  --sur-section: #0A2325;
  --bouton: #004043;
  --sur-bouton: #FFF2EE;
  --accent: #948F32;
  --sur-accent: #0A2325;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARCH-09, sans autre couleur ni dégradé. Fond #F3D4CC, texte #0A2325, texte secondaire #465F62. Sections alternées #D47055 (texte #0A2325). Cartes #FBF3F1. Boutons #004043 (texte #FFF2EE). Accent #948F32 en petites touches (5 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## ARCH-10 · Chocolat & Bleu glacier

*Fond profond · Premium · Hors des sentiers (audacieuse)* — Le chocolat pose une atmosphère de soirée ; le texte crème reste confortable et le moutarde signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#572D21` | Chocolat | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C1EAEC` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#572D21` |
| Texte | `#FEEFE0` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#BFAB59` | Or | 8 % | boutons d’action, une seule couleur pour tous | `#572D21` |
| Accent | `#D0B000` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#572D21` |
| Surface | `#6E463A` | Châtaigne | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B8AA9C` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Fond chocolat partout, sections bleu glacier pour les témoignages ou les prix. Le bouton or est la seule zone claire et vive. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 10.3:1, bouton 5.1:1.

```css
:root {
  --fond: #572D21;
  --surface: #6E463A;
  --texte: #FEEFE0;
  --texte-doux: #B8AA9C;
  --section: #C1EAEC;
  --sur-section: #572D21;
  --bouton: #BFAB59;
  --sur-bouton: #572D21;
  --accent: #D0B000;
  --sur-accent: #572D21;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARCH-10, sans autre couleur ni dégradé. Fond #572D21, texte #FEEFE0, texte secondaire #B8AA9C. Sections alternées #C1EAEC (texte #572D21). Cartes #6E463A. Boutons #BFAB59 (texte #572D21). Accent #D0B000 en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.
