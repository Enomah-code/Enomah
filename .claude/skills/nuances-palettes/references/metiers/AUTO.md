# Automobile & garage (AUTO) · famille Bâtiment, industrie & mobilité

Idéal pour : garages, concessionnaires, location, VTC.

Duos de polices conseillés : ATELIER (Big Shoulders Display + IBM Plex Sans), SIGNAL (Anton + Barlow), TERRAIN (Dela Gothic One + Space Grotesk).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| AUTO-01 | Aqua & Bordeaux | Fond coloré | Audacieuse | `#69D6DC` / `#671212` / `#260E0B` |
| AUTO-02 | Bleu ciel & Rose pâle | Fond coloré | Premium | `#90C9FB` / `#F3E1DE` / `#220906` |
| AUTO-03 | Grenat & Bleu canard | Fond blanc | Tech | `#FFFFFF` / `#0076A8` / `#962330` |
| AUTO-04 | Bordeaux nuit & Brique | Fond blanc | Audacieuse | `#FFFFFF` / `#BC4739` / `#341915` |
| AUTO-05 | Sable & Eucalyptus | Fond teinté | Premium | `#EED6BD` / `#1492A0` / `#872C32` |
| AUTO-06 | Grenat & Vert bouteille | Fond blanc | Tech | `#FFFFFF` / `#00454D` / `#8B1A22` |
| AUTO-07 | Bleu glacier & Bleu canard II | Fond teinté | Audacieuse | `#B3E1FF` / `#007DB3` / `#931021` |
| AUTO-08 | Bordeaux & Aqua | Fond profond | Audacieuse · audacieuse | `#580219` / `#62CFCB` / `#F5C700` |
| AUTO-09 | Bordeaux nuit & Sable | Fond profond | Audacieuse · audacieuse | `#430011` / `#E8D7C1` / `#5BC6D5` |
| AUTO-10 | Vert sapin & Vert mousse | Fond blanc | Premium · audacieuse | `#FFFFFF` / `#397F48` / `#004317` |

## AUTO-01 · Aqua & Bordeaux

*Fond coloré · Audacieuse* — Un grand aplat aqua : la marque est reconnaissable de loin. Le bordeaux calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#69D6DC` | Aqua | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#671212` | Bordeaux | 20 % | bandeaux, sections alternées, pied de page | `#E0F6F7` |
| Texte | `#260E0B` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#260E0B` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#E0F6F7` |
| Accent | `#FFC220` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#260E0B` |
| Surface | `#E8FBFB` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#60433F` | Café | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : L’aqua en fond du haut de page, puis alternez avec des sections bordeaux. Bouton bordeaux nuit, et le jaune soleil une seule fois par écran. Osez le titre géant en haut de page et un seul bouton bordeaux nuit par écran.

**Lisibilité vérifiée** : texte/fond 10.7:1, bouton 16.3:1.

```css
:root {
  --fond: #69D6DC;
  --surface: #E8FBFB;
  --texte: #260E0B;
  --texte-doux: #60433F;
  --section: #671212;
  --sur-section: #E0F6F7;
  --bouton: #260E0B;
  --sur-bouton: #E0F6F7;
  --accent: #FFC220;
  --sur-accent: #260E0B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AUTO-01, sans autre couleur ni dégradé. Fond #69D6DC, texte #260E0B, texte secondaire #60433F. Sections alternées #671212 (texte #E0F6F7). Cartes #E8FBFB. Boutons #260E0B (texte #E0F6F7). Accent #FFC220 en petites touches (5 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.

## AUTO-02 · Bleu ciel & Rose pâle

*Fond coloré · Premium* — Le bleu ciel occupe l’espace comme une affiche ; le jaune soleil n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#90C9FB` | Bleu ciel | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F3E1DE` | Rose pâle | 20 % | bandeaux, sections alternées, pied de page | `#220906` |
| Texte | `#220906` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#220906` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#EBF5FF` |
| Accent | `#EFC53E` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#220906` |
| Surface | `#EFF8FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5E403A` | Café | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Le bleu ciel en fond du haut de page, puis alternez avec des sections rose pâle. Bouton bordeaux nuit, et le jaune soleil une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 10.8:1, bouton 17.2:1.

```css
:root {
  --fond: #90C9FB;
  --surface: #EFF8FF;
  --texte: #220906;
  --texte-doux: #5E403A;
  --section: #F3E1DE;
  --sur-section: #220906;
  --bouton: #220906;
  --sur-bouton: #EBF5FF;
  --accent: #EFC53E;
  --sur-accent: #220906;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AUTO-02, sans autre couleur ni dégradé. Fond #90C9FB, texte #220906, texte secondaire #5E403A. Sections alternées #F3E1DE (texte #220906). Cartes #EFF8FF. Boutons #220906 (texte #EBF5FF). Accent #EFC53E en petites touches (5 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.

## AUTO-03 · Grenat & Bleu canard

*Fond blanc · Tech* — Un fond blanc net pour lire, et un grand aplat bleu canard qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#0076A8` | Bleu canard | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#001623` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#962330` | Grenat | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC650` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001623` |
| Surface | `#EEF8FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#45606F` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu canard en haut ou au milieu de page (et en pied de page). Bouton grenat, accent jaune soleil sur les badges. Utilisez le jaune soleil pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 18.4:1, bouton 8.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF8FF;
  --texte: #001623;
  --texte-doux: #45606F;
  --section: #0076A8;
  --sur-section: #FFFFFF;
  --bouton: #962330;
  --sur-bouton: #FFFFFF;
  --accent: #FFC650;
  --sur-accent: #001623;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AUTO-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001623, texte secondaire #45606F. Sections alternées #0076A8 (texte #FFFFFF). Cartes #EEF8FF. Boutons #962330 (texte #FFFFFF). Accent #FFC650 en petites touches (4 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## AUTO-04 · Bordeaux nuit & Brique

*Fond blanc · Audacieuse* — Un fond blanc net pour lire, et un grand aplat brique qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#BC4739` | Brique | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#341915` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#341915` | Bordeaux nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FACA23` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#341915` |
| Surface | `#FEF1EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#7E5E58` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau brique en haut ou au milieu de page (et en pied de page). Bouton bordeaux nuit, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton bordeaux nuit par écran.

**Lisibilité vérifiée** : texte/fond 16.2:1, bouton 16.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF1EF;
  --texte: #341915;
  --texte-doux: #7E5E58;
  --section: #BC4739;
  --sur-section: #FFFFFF;
  --bouton: #341915;
  --sur-bouton: #FFFFFF;
  --accent: #FACA23;
  --sur-accent: #341915;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AUTO-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #341915, texte secondaire #7E5E58. Sections alternées #BC4739 (texte #FFFFFF). Cartes #FEF1EF. Boutons #341915 (texte #FFFFFF). Accent #FACA23 en petites touches (4 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.

## AUTO-05 · Sable & Eucalyptus

*Fond teinté · Premium* — Le sable donne à la page une douceur colorée : elle respire, et l’eucalyptus donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#EED6BD` | Sable | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#1492A0` | Eucalyptus | 25 % | bandeaux, sections alternées, pied de page | `#250709` |
| Texte | `#250709` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#872C32` | Grenat | 7 % | boutons d’action, une seule couleur pour tous | `#E6F6F9` |
| Accent | `#F1C200` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#250709` |
| Surface | `#FCF6EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6A4545` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Gardez le sable comme fond général, une section sur deux en eucalyptus. Le bouton grenat doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 13.5:1, bouton 7.8:1.

```css
:root {
  --fond: #EED6BD;
  --surface: #FCF6EF;
  --texte: #250709;
  --texte-doux: #6A4545;
  --section: #1492A0;
  --sur-section: #250709;
  --bouton: #872C32;
  --sur-bouton: #E6F6F9;
  --accent: #F1C200;
  --sur-accent: #250709;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AUTO-05, sans autre couleur ni dégradé. Fond #EED6BD, texte #250709, texte secondaire #6A4545. Sections alternées #1492A0 (texte #250709). Cartes #FCF6EF. Boutons #872C32 (texte #E6F6F9). Accent #F1C200 en petites touches (5 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.

## AUTO-06 · Grenat & Vert bouteille

*Fond blanc · Tech* — Blanc pour lire, vert bouteille pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00454D` | Vert bouteille | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#001619` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#8B1A22` | Grenat | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#EFC62F` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001619` |
| Surface | `#EEF9FB` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#466063` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert bouteille en haut ou au milieu de page (et en pied de page). Bouton grenat, accent jaune soleil sur les badges. Utilisez le jaune soleil pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 18.6:1, bouton 9.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF9FB;
  --texte: #001619;
  --texte-doux: #466063;
  --section: #00454D;
  --sur-section: #FFFFFF;
  --bouton: #8B1A22;
  --sur-bouton: #FFFFFF;
  --accent: #EFC62F;
  --sur-accent: #001619;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AUTO-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001619, texte secondaire #466063. Sections alternées #00454D (texte #FFFFFF). Cartes #EEF9FB. Boutons #8B1A22 (texte #FFFFFF). Accent #EFC62F en petites touches (4 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.

## AUTO-07 · Bleu glacier & Bleu canard II

*Fond teinté · Audacieuse* — Fond bleu glacier pour la lecture, aplats bleu canard pour les moments forts, abricot pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#B3E1FF` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#007DB3` | Bleu canard | 25 % | bandeaux, sections alternées, pied de page | `#FFFDF8` |
| Texte | `#06151E` | Bleu abysse | 13 % | titres et paragraphes |  |
| Bouton | `#931021` | Grenat | 7 % | boutons d’action, une seule couleur pour tous | `#FAF4E7` |
| Accent | `#FFAD77` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#06151E` |
| Surface | `#EAF5FD` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#42535E` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en bleu canard. Le bouton grenat doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton grenat par écran.

**Lisibilité vérifiée** : texte/fond 13.3:1, bouton 8.2:1.

```css
:root {
  --fond: #B3E1FF;
  --surface: #EAF5FD;
  --texte: #06151E;
  --texte-doux: #42535E;
  --section: #007DB3;
  --sur-section: #FFFDF8;
  --bouton: #931021;
  --sur-bouton: #FAF4E7;
  --accent: #FFAD77;
  --sur-accent: #06151E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AUTO-07, sans autre couleur ni dégradé. Fond #B3E1FF, texte #06151E, texte secondaire #42535E. Sections alternées #007DB3 (texte #FFFDF8). Cartes #EAF5FD. Boutons #931021 (texte #FAF4E7). Accent #FFAD77 en petites touches (5 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## AUTO-08 · Bordeaux & Aqua

*Fond profond · Audacieuse · Hors des sentiers (audacieuse)* — Le bordeaux pose une atmosphère de soirée ; le texte albâtre reste confortable et le jaune soleil signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#580219` | Bordeaux | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#62CFCB` | Aqua | 20 % | bandeaux, sections alternées, pied de page | `#580219` |
| Texte | `#FFECED` | Albâtre | 12 % | titres et paragraphes |  |
| Bouton | `#F5C700` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#580219` |
| Accent | `#F3C500` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#580219` |
| Surface | `#732934` | Bordeaux | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B3A1A2` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Fond bordeaux partout, sections aqua pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Osez le titre géant en haut de page et un seul bouton jaune soleil par écran.

**Lisibilité vérifiée** : texte/fond 12.8:1, bouton 9.1:1.

```css
:root {
  --fond: #580219;
  --surface: #732934;
  --texte: #FFECED;
  --texte-doux: #B3A1A2;
  --section: #62CFCB;
  --sur-section: #580219;
  --bouton: #F5C700;
  --sur-bouton: #580219;
  --accent: #F3C500;
  --sur-accent: #580219;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AUTO-08, sans autre couleur ni dégradé. Fond #580219, texte #FFECED, texte secondaire #B3A1A2. Sections alternées #62CFCB (texte #580219). Cartes #732934. Boutons #F5C700 (texte #580219). Accent #F3C500 en petites touches (5 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.

## AUTO-09 · Bordeaux nuit & Sable

*Fond profond · Audacieuse · Hors des sentiers (audacieuse)* — Un fond bordeaux nuit qui reste coloré, jamais noir : élégant, avec un sable qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#430011` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E8D7C1` | Sable | 20 % | bandeaux, sections alternées, pied de page | `#430011` |
| Texte | `#FBEFDF` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#5BC6D5` | Lagon | 8 % | boutons d’action, une seule couleur pour tous | `#430011` |
| Accent | `#EBC129` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#430011` |
| Surface | `#5B1F28` | Bordeaux | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AA9F90` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections sable pour les témoignages ou les prix. Le bouton lagon est la seule zone claire et vive. Osez le titre géant en haut de page et un seul bouton lagon par écran.

**Lisibilité vérifiée** : texte/fond 14.8:1, bouton 8.4:1.

```css
:root {
  --fond: #430011;
  --surface: #5B1F28;
  --texte: #FBEFDF;
  --texte-doux: #AA9F90;
  --section: #E8D7C1;
  --sur-section: #430011;
  --bouton: #5BC6D5;
  --sur-bouton: #430011;
  --accent: #EBC129;
  --sur-accent: #430011;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AUTO-09, sans autre couleur ni dégradé. Fond #430011, texte #FBEFDF, texte secondaire #AA9F90. Sections alternées #E8D7C1 (texte #430011). Cartes #5B1F28. Boutons #5BC6D5 (texte #430011). Accent #EBC129 en petites touches (5 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.

## AUTO-10 · Vert sapin & Vert mousse

*Fond blanc · Premium · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat vert mousse qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#397F48` | Vert mousse | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#001D06` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004317` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFB48E` | Abricot | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001D06` |
| Surface | `#EDF7EE` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#47674B` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert mousse en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent abricot sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 17.8:1, bouton 11.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EDF7EE;
  --texte: #001D06;
  --texte-doux: #47674B;
  --section: #397F48;
  --sur-section: #FFFFFF;
  --bouton: #004317;
  --sur-bouton: #FFFFFF;
  --accent: #FFB48E;
  --sur-accent: #001D06;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AUTO-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001D06, texte secondaire #47674B. Sections alternées #397F48 (texte #FFFFFF). Cartes #EDF7EE. Boutons #004317 (texte #FFFFFF). Accent #FFB48E en petites touches (4 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.
