# Média, presse & podcast (MEDI) · famille Commerce, services & société

Idéal pour : médias en ligne, magazines, podcasts, radios.

Duos de polices conseillés : QUOTIDIEN (Schibsted Grotesk + Schibsted Grotesk), GAZETTE (Newsreader + Newsreader), AFFICHE (Unbounded + Space Mono).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| MEDI-01 | Lin & Brique | Fond teinté | Minimaliste | `#E9E1C6` / `#AB4E3B` / `#713629` |
| MEDI-02 | Bordeaux & Bleu azur | Fond blanc | Audacieuse | `#FFFFFF` / `#007ACB` / `#610400` |
| MEDI-03 | Bleu marine & Acajou | Fond blanc | Sobre | `#FFFFFF` / `#8B2118` / `#003E66` |
| MEDI-04 | Bordeaux nuit & Sable II | Fond profond | Minimaliste | `#3E0018` / `#E1D4AC` / `#E2BF48` |
| MEDI-05 | Bordeaux nuit & Framboise | Fond blanc | Audacieuse | `#FFFFFF` / `#B9205E` / `#250711` |
| MEDI-06 | Pervenche & Lin II | Fond coloré | Sobre | `#588AC5` / `#EEE9D6` / `#000001` |
| MEDI-07 | Bissap & Cacao | Fond blanc | Minimaliste | `#FFFFFF` / `#3F131D` / `#75283A` |
| MEDI-08 | Vert jade & Cacao II | Fond coloré | Sobre · audacieuse | `#439E7E` / `#381B1C` / `#381B1C` |
| MEDI-09 | Vert nuit & Rose pâle II | Fond profond | Minimaliste · audacieuse | `#002B1B` / `#FFD2C9` / `#F6A290` |
| MEDI-10 | Menthe pâle & Vert émeraude | Fond teinté | Audacieuse · audacieuse | `#C1F3D3` / `#009459` / `#861525` |

## MEDI-01 · Lin & Brique

*Fond teinté · Minimaliste* — Le lin donne à la page une douceur colorée : elle respire, et le brique donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E9E1C6` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#AB4E3B` | Brique | 25 % | bandeaux, sections alternées, pied de page | `#F9F5E7` |
| Texte | `#172230` | Bleu nuit | 13 % | titres et paragraphes |  |
| Bouton | `#713629` | Châtaigne | 7 % | boutons d’action, une seule couleur pour tous | `#F9F5E7` |
| Accent | `#DEC917` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#172230` |
| Surface | `#F6F4ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#525F6F` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en brique. Le bouton châtaigne doit être le seul élément de sa couleur. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 12.3:1, bouton 8.5:1.

```css
:root {
  --fond: #E9E1C6;
  --surface: #F6F4ED;
  --texte: #172230;
  --texte-doux: #525F6F;
  --section: #AB4E3B;
  --sur-section: #F9F5E7;
  --bouton: #713629;
  --sur-bouton: #F9F5E7;
  --accent: #DEC917;
  --sur-accent: #172230;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MEDI-01, sans autre couleur ni dégradé. Fond #E9E1C6, texte #172230, texte secondaire #525F6F. Sections alternées #AB4E3B (texte #F9F5E7). Cartes #F6F4ED. Boutons #713629 (texte #F9F5E7). Accent #DEC917 en petites touches (5 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).

## MEDI-02 · Bordeaux & Bleu azur

*Fond blanc · Audacieuse* — Un fond blanc net pour lire, et un grand aplat bleu azur qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#007ACB` | Bleu azur | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#07121D` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#610400` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#EDBB00` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#07121D` |
| Surface | `#F1F6FC` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4E5B69` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu azur en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton bordeaux par écran.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 13.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F1F6FC;
  --texte: #07121D;
  --texte-doux: #4E5B69;
  --section: #007ACB;
  --sur-section: #FFFFFF;
  --bouton: #610400;
  --sur-bouton: #FFFFFF;
  --accent: #EDBB00;
  --sur-accent: #07121D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MEDI-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #07121D, texte secondaire #4E5B69. Sections alternées #007ACB (texte #FFFFFF). Cartes #F1F6FC. Boutons #610400 (texte #FFFFFF). Accent #EDBB00 en petites touches (4 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## MEDI-03 · Bleu marine & Acajou

*Fond blanc · Sobre* — Blanc pour lire, acajou pour marquer, moutarde pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#8B2118` | Acajou | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#311814` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#003E66` | Bleu marine | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#CFB116` | Moutarde | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#311814` |
| Surface | `#FCF3F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#7C5D58` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau acajou en haut ou au milieu de page (et en pied de page). Bouton bleu marine, accent moutarde sur les badges. La sobriété vient de la retenue : un seul aplat acajou par page suffit.

**Lisibilité vérifiée** : texte/fond 16.5:1, bouton 11.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF3F1;
  --texte: #311814;
  --texte-doux: #7C5D58;
  --section: #8B2118;
  --sur-section: #FFFFFF;
  --bouton: #003E66;
  --sur-bouton: #FFFFFF;
  --accent: #CFB116;
  --sur-accent: #311814;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MEDI-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #311814, texte secondaire #7C5D58. Sections alternées #8B2118 (texte #FFFFFF). Cartes #FCF3F1. Boutons #003E66 (texte #FFFFFF). Accent #CFB116 en petites touches (4 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## MEDI-04 · Bordeaux nuit & Sable II

*Fond profond · Minimaliste* — Le bordeaux nuit profond crée une ambiance feutrée ; le jaune soleil du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#3E0018` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E1D4AC` | Sable | 20 % | bandeaux, sections alternées, pied de page | `#3E0018` |
| Texte | `#FFF0F3` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#E2BF48` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#3E0018` |
| Accent | `#E5BC1E` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#3E0018` |
| Surface | `#571F30` | Bordeaux | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AC9EA0` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections sable pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 15.6:1, bouton 9.7:1.

```css
:root {
  --fond: #3E0018;
  --surface: #571F30;
  --texte: #FFF0F3;
  --texte-doux: #AC9EA0;
  --section: #E1D4AC;
  --sur-section: #3E0018;
  --bouton: #E2BF48;
  --sur-bouton: #3E0018;
  --accent: #E5BC1E;
  --sur-accent: #3E0018;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MEDI-04, sans autre couleur ni dégradé. Fond #3E0018, texte #FFF0F3, texte secondaire #AC9EA0. Sections alternées #E1D4AC (texte #3E0018). Cartes #571F30. Boutons #E2BF48 (texte #3E0018). Accent #E5BC1E en petites touches (5 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).

## MEDI-05 · Bordeaux nuit & Framboise

*Fond blanc · Audacieuse* — Le blanc laisse toute la place au framboise : affirmé sans être bruyant, avec un bouton bordeaux nuit qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#B9205E` | Framboise | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#250711` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#250711` | Bordeaux nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FDC400` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#250711` |
| Surface | `#FFF3F5` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#754F58` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau framboise en haut ou au milieu de page (et en pied de page). Bouton bordeaux nuit, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton bordeaux nuit par écran.

**Lisibilité vérifiée** : texte/fond 18.8:1, bouton 18.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF3F5;
  --texte: #250711;
  --texte-doux: #754F58;
  --section: #B9205E;
  --sur-section: #FFFFFF;
  --bouton: #250711;
  --sur-bouton: #FFFFFF;
  --accent: #FDC400;
  --sur-accent: #250711;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MEDI-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #250711, texte secondaire #754F58. Sections alternées #B9205E (texte #FFFFFF). Cartes #FFF3F5. Boutons #250711 (texte #FFFFFF). Accent #FDC400 en petites touches (4 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## MEDI-06 · Pervenche & Lin II

*Fond coloré · Sobre* — Le pervenche occupe l’espace comme une affiche ; le jaune soleil n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#588AC5` | Pervenche | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#EEE9D6` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#000001` |
| Texte | `#000001` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000001` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#F7F3E2` |
| Accent | `#F5C72A` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000001` |
| Surface | `#EFF6FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1A1F29` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Le pervenche en fond du haut de page, puis alternez avec des sections lin. Bouton ébène, et le jaune soleil une seule fois par écran. La sobriété vient de la retenue : un seul aplat lin par page suffit.

**Lisibilité vérifiée** : texte/fond 5.9:1, bouton 18.9:1.

```css
:root {
  --fond: #588AC5;
  --surface: #EFF6FF;
  --texte: #000001;
  --texte-doux: #1A1F29;
  --section: #EEE9D6;
  --sur-section: #000001;
  --bouton: #000001;
  --sur-bouton: #F7F3E2;
  --accent: #F5C72A;
  --sur-accent: #000001;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MEDI-06, sans autre couleur ni dégradé. Fond #588AC5, texte #000001, texte secondaire #1A1F29. Sections alternées #EEE9D6 (texte #000001). Cartes #EFF6FF. Boutons #000001 (texte #F7F3E2). Accent #F5C72A en petites touches (5 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).

## MEDI-07 · Bissap & Cacao

*Fond blanc · Minimaliste* — Blanc pour lire, cacao pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#3F131D` | Cacao | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#271417` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#75283A` | Bissap | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F0BB00` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#271417` |
| Surface | `#FDF2F4` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#725A5D` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau cacao en haut ou au milieu de page (et en pied de page). Bouton bissap, accent jaune soleil sur les badges. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 17.5:1, bouton 9.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FDF2F4;
  --texte: #271417;
  --texte-doux: #725A5D;
  --section: #3F131D;
  --sur-section: #FFFFFF;
  --bouton: #75283A;
  --sur-bouton: #FFFFFF;
  --accent: #F0BB00;
  --sur-accent: #271417;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MEDI-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #271417, texte secondaire #725A5D. Sections alternées #3F131D (texte #FFFFFF). Cartes #FDF2F4. Boutons #75283A (texte #FFFFFF). Accent #F0BB00 en petites touches (4 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## MEDI-08 · Vert jade & Cacao II

*Fond coloré · Sobre · Hors des sentiers (audacieuse)* — Le vert jade occupe l’espace comme une affiche ; le moutarde n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#439E7E` | Vert jade | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#381B1C` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#E7FDF3` |
| Texte | `#000E08` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#381B1C` | Cacao | 7 % | boutons d’action, une seule couleur pour tous | `#E7FDF3` |
| Accent | `#C9AA00` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000E08` |
| Surface | `#E8F9F2` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#172A23` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Le vert jade en fond du haut de page, puis alternez avec des sections cacao. Bouton cacao, et le moutarde une seule fois par écran. La sobriété vient de la retenue : un seul aplat cacao par page suffit.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 14.7:1.

```css
:root {
  --fond: #439E7E;
  --surface: #E8F9F2;
  --texte: #000E08;
  --texte-doux: #172A23;
  --section: #381B1C;
  --sur-section: #E7FDF3;
  --bouton: #381B1C;
  --sur-bouton: #E7FDF3;
  --accent: #C9AA00;
  --sur-accent: #000E08;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MEDI-08, sans autre couleur ni dégradé. Fond #439E7E, texte #000E08, texte secondaire #172A23. Sections alternées #381B1C (texte #E7FDF3). Cartes #E8F9F2. Boutons #381B1C (texte #E7FDF3). Accent #C9AA00 en petites touches (5 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## MEDI-09 · Vert nuit & Rose pâle II

*Fond profond · Minimaliste · Hors des sentiers (audacieuse)* — Le vert nuit profond crée une ambiance feutrée ; le saumon du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002B1B` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FFD2C9` | Rose pâle | 20 % | bandeaux, sections alternées, pied de page | `#002B1B` |
| Texte | `#FAF0E6` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#F6A290` | Saumon | 8 % | boutons d’action, une seule couleur pour tous | `#002B1B` |
| Accent | `#F6CA31` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002B1B` |
| Surface | `#1A3D2E` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AAA198` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond vert nuit partout, sections rose pâle pour les témoignages ou les prix. Le bouton saumon est la seule zone claire et vive. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 13.7:1, bouton 7.7:1.

```css
:root {
  --fond: #002B1B;
  --surface: #1A3D2E;
  --texte: #FAF0E6;
  --texte-doux: #AAA198;
  --section: #FFD2C9;
  --sur-section: #002B1B;
  --bouton: #F6A290;
  --sur-bouton: #002B1B;
  --accent: #F6CA31;
  --sur-accent: #002B1B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MEDI-09, sans autre couleur ni dégradé. Fond #002B1B, texte #FAF0E6, texte secondaire #AAA198. Sections alternées #FFD2C9 (texte #002B1B). Cartes #1A3D2E. Boutons #F6A290 (texte #002B1B). Accent #F6CA31 en petites touches (5 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).

## MEDI-10 · Menthe pâle & Vert émeraude

*Fond teinté · Audacieuse · Hors des sentiers (audacieuse)* — Un fond menthe pâle, doux mais coloré, porte un texte bordeaux nuit très lisible ; le vert émeraude s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C1F3D3` | Menthe pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#009459` | Vert émeraude | 25 % | bandeaux, sections alternées, pied de page | `#271212` |
| Texte | `#271212` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#861525` | Grenat | 7 % | boutons d’action, une seule couleur pour tous | `#E5F8EC` |
| Accent | `#F8CA18` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#271212` |
| Surface | `#EBF7EF` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6B5150` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Gardez le menthe pâle comme fond général, une section sur deux en vert émeraude. Le bouton grenat doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton grenat par écran.

**Lisibilité vérifiée** : texte/fond 14.4:1, bouton 8.8:1.

```css
:root {
  --fond: #C1F3D3;
  --surface: #EBF7EF;
  --texte: #271212;
  --texte-doux: #6B5150;
  --section: #009459;
  --sur-section: #271212;
  --bouton: #861525;
  --sur-bouton: #E5F8EC;
  --accent: #F8CA18;
  --sur-accent: #271212;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MEDI-10, sans autre couleur ni dégradé. Fond #C1F3D3, texte #271212, texte secondaire #6B5150. Sections alternées #009459 (texte #271212). Cartes #EBF7EF. Boutons #861525 (texte #E5F8EC). Accent #F8CA18 en petites touches (5 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.
