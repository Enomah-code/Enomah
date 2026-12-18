# Jeux vidéo & e-sport (GAME) · famille Tech & numérique

Idéal pour : jeux, streaming, compétitions.

Duos de polices conseillés : AFFICHE (Unbounded + Space Mono), TERRAIN (Dela Gothic One + Space Grotesk), TRIBUNE (Bebas Neue + Archivo).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| GAME-01 | Vert pâle & Vert émeraude | Fond teinté | Tech | `#D0F1CA` / `#328E1F` / `#146000` |
| GAME-02 | Aqua & Bleu marine | Fond coloré | Audacieuse | `#69D6D2` / `#1B316A` / `#1B316A` |
| GAME-03 | Vert nuit & Sable II | Fond profond | Tech | `#032810` / `#E2D1BE` / `#70B2FF` |
| GAME-04 | Bleu glacier & Rouge carmin | Fond teinté | Audacieuse | `#D0E0F8` / `#AC1730` / `#034194` |
| GAME-05 | Bordeaux nuit & Grenat | Fond blanc | Tech | `#FFFFFF` / `#970006` / `#2A0907` |
| GAME-06 | Outremer & Vert palmier | Fond blanc | Audacieuse | `#FFFFFF` / `#006200` / `#00276F` |
| GAME-07 | Vert prairie & Lin | Fond coloré | Tech | `#54A23F` / `#F1EAD9` / `#F1EAD9` |
| GAME-08 | Prune & Lin | Fond profond | Tech · audacieuse | `#5B073B` / `#F4E3C9` / `#E6C433` |
| GAME-09 | Bleu pétrole & Prune | Fond blanc | Audacieuse · audacieuse | `#FFFFFF` / `#5C084A` / `#005D65` |
| GAME-10 | Bissap & Bleu pétrole | Fond blanc | Audacieuse · audacieuse | `#FFFFFF` / `#006260` / `#890062` |

## GAME-01 · Vert pâle & Vert émeraude

*Fond teinté · Tech* — Un fond vert pâle, doux mais coloré, porte un texte olive nuit très lisible ; le vert émeraude s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#D0F1CA` | Vert pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#328E1F` | Vert émeraude | 25 % | bandeaux, sections alternées, pied de page | `#15120F` |
| Texte | `#111F0E` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#146000` | Vert palmier | 7 % | boutons d’action, une seule couleur pour tous | `#EFF8ED` |
| Accent | `#FF79DA` | Rose orchidée | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#111F0E` |
| Surface | `#F1FAF0` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4F5F4B` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Gardez le vert pâle comme fond général, une section sur deux en vert émeraude. Le bouton vert palmier doit être le seul élément de sa couleur. Utilisez le rose orchidée pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 14.0:1, bouton 7.1:1.

```css
:root {
  --fond: #D0F1CA;
  --surface: #F1FAF0;
  --texte: #111F0E;
  --texte-doux: #4F5F4B;
  --section: #328E1F;
  --sur-section: #15120F;
  --bouton: #146000;
  --sur-bouton: #EFF8ED;
  --accent: #FF79DA;
  --sur-accent: #111F0E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES GAME-01, sans autre couleur ni dégradé. Fond #D0F1CA, texte #111F0E, texte secondaire #4F5F4B. Sections alternées #328E1F (texte #15120F). Cartes #F1FAF0. Boutons #146000 (texte #EFF8ED). Accent #FF79DA en petites touches (5 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## GAME-02 · Aqua & Bleu marine

*Fond coloré · Audacieuse* — L’aqua occupe l’espace comme une affiche ; le terracotta n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#69D6D2` | Aqua | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#1B316A` | Bleu marine | 20 % | bandeaux, sections alternées, pied de page | `#FFF4E3` |
| Texte | `#001F1E` | Pétrole nuit | 13 % | titres et paragraphes |  |
| Bouton | `#1B316A` | Bleu marine | 7 % | boutons d’action, une seule couleur pour tous | `#FFF4E3` |
| Accent | `#D5503D` | Terracotta | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#E8FBFA` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#365553` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : L’aqua en fond du haut de page, puis alternez avec des sections bleu marine. Bouton bleu marine, et le terracotta une seule fois par écran. Osez le titre géant en haut de page et un seul bouton bleu marine par écran.

**Lisibilité vérifiée** : texte/fond 10.0:1, bouton 11.4:1.

```css
:root {
  --fond: #69D6D2;
  --surface: #E8FBFA;
  --texte: #001F1E;
  --texte-doux: #365553;
  --section: #1B316A;
  --sur-section: #FFF4E3;
  --bouton: #1B316A;
  --sur-bouton: #FFF4E3;
  --accent: #D5503D;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES GAME-02, sans autre couleur ni dégradé. Fond #69D6D2, texte #001F1E, texte secondaire #365553. Sections alternées #1B316A (texte #FFF4E3). Cartes #E8FBFA. Boutons #1B316A (texte #FFF4E3). Accent #D5503D en petites touches (5 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## GAME-03 · Vert nuit & Sable II

*Fond profond · Tech* — Un fond vert nuit qui reste coloré, jamais noir : élégant, avec un sable qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#032810` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E2D1BE` | Sable | 20 % | bandeaux, sections alternées, pied de page | `#032810` |
| Texte | `#FBF1E7` | Albâtre | 12 % | titres et paragraphes |  |
| Bouton | `#70B2FF` | Bleu horizon | 8 % | boutons d’action, une seule couleur pour tous | `#032810` |
| Accent | `#BC3C8B` | Fuchsia | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FBF1E7` |
| Surface | `#203F28` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A9A097` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo TRIBUNE) : titres **Bebas Neue** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Archivo:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections sable pour les témoignages ou les prix. Le bouton bleu horizon est la seule zone claire et vive. Utilisez le fuchsia pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 14.3:1, bouton 7.2:1.

```css
:root {
  --fond: #032810;
  --surface: #203F28;
  --texte: #FBF1E7;
  --texte-doux: #A9A097;
  --section: #E2D1BE;
  --sur-section: #032810;
  --bouton: #70B2FF;
  --sur-bouton: #032810;
  --accent: #BC3C8B;
  --sur-accent: #FBF1E7;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES GAME-03, sans autre couleur ni dégradé. Fond #032810, texte #FBF1E7, texte secondaire #A9A097. Sections alternées #E2D1BE (texte #032810). Cartes #203F28. Boutons #70B2FF (texte #032810). Accent #BC3C8B en petites touches (5 % de l’écran). Polices Google Fonts : titres Bebas Neue 400, texte Archivo 400.

## GAME-04 · Bleu glacier & Rouge carmin

*Fond teinté · Audacieuse* — Fond bleu glacier pour la lecture, aplats rouge carmin pour les moments forts, jaune soleil pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#D0E0F8` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#AC1730` | Rouge carmin | 25 % | bandeaux, sections alternées, pied de page | `#FFF3E9` |
| Texte | `#2B1818` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#034194` | Bleu indigo | 7 % | boutons d’action, une seule couleur pour tous | `#FFF3E9` |
| Accent | `#EFBE39` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2B1818` |
| Surface | `#F3F7FD` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6B5453` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en rouge carmin. Le bouton bleu indigo doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton bleu indigo par écran.

**Lisibilité vérifiée** : texte/fond 12.6:1, bouton 8.8:1.

```css
:root {
  --fond: #D0E0F8;
  --surface: #F3F7FD;
  --texte: #2B1818;
  --texte-doux: #6B5453;
  --section: #AC1730;
  --sur-section: #FFF3E9;
  --bouton: #034194;
  --sur-bouton: #FFF3E9;
  --accent: #EFBE39;
  --sur-accent: #2B1818;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES GAME-04, sans autre couleur ni dégradé. Fond #D0E0F8, texte #2B1818, texte secondaire #6B5453. Sections alternées #AC1730 (texte #FFF3E9). Cartes #F3F7FD. Boutons #034194 (texte #FFF3E9). Accent #EFBE39 en petites touches (5 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## GAME-05 · Bordeaux nuit & Grenat

*Fond blanc · Tech* — Blanc pour lire, grenat pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#970006` | Grenat | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#2A0907` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#2A0907` | Bordeaux nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#DEC01F` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2A0907` |
| Surface | `#FDF2F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#7A514C` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau grenat en haut ou au milieu de page (et en pied de page). Bouton bordeaux nuit, accent jaune soleil sur les badges. Utilisez le jaune soleil pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 18.4:1, bouton 18.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FDF2F1;
  --texte: #2A0907;
  --texte-doux: #7A514C;
  --section: #970006;
  --sur-section: #FFFFFF;
  --bouton: #2A0907;
  --sur-bouton: #FFFFFF;
  --accent: #DEC01F;
  --sur-accent: #2A0907;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES GAME-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2A0907, texte secondaire #7A514C. Sections alternées #970006 (texte #FFFFFF). Cartes #FDF2F1. Boutons #2A0907 (texte #FFFFFF). Accent #DEC01F en petites touches (4 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## GAME-06 · Outremer & Vert palmier

*Fond blanc · Audacieuse* — Un fond blanc net pour lire, et un grand aplat vert palmier qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#006200` | Vert palmier | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#061305` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#00276F` | Outremer | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FF92E0` | Rose orchidée | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#061305` |
| Surface | `#F2F9F1` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4D5D4B` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert palmier en haut ou au milieu de page (et en pied de page). Bouton outremer, accent rose orchidée sur les badges. Osez le titre géant en haut de page et un seul bouton outremer par écran.

**Lisibilité vérifiée** : texte/fond 19.0:1, bouton 13.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F2F9F1;
  --texte: #061305;
  --texte-doux: #4D5D4B;
  --section: #006200;
  --sur-section: #FFFFFF;
  --bouton: #00276F;
  --sur-bouton: #FFFFFF;
  --accent: #FF92E0;
  --sur-accent: #061305;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES GAME-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #061305, texte secondaire #4D5D4B. Sections alternées #006200 (texte #FFFFFF). Cartes #F2F9F1. Boutons #00276F (texte #FFFFFF). Accent #FF92E0 en petites touches (4 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## GAME-07 · Vert prairie & Lin

*Fond coloré · Tech* — Le vert prairie en plein écran fait toute l’identité ; l’ébène donne la force du texte et le lin structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#54A23F` | Vert prairie | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F1EAD9` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#011200` |
| Texte | `#011200` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#F1EAD9` | Lin | 7 % | boutons d’action, une seule couleur pour tous | `#011200` |
| Accent | `#EB8DD1` | Rose orchidée | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#011200` |
| Surface | `#F0FAED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#162C13` | Vert nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo TRIBUNE) : titres **Bebas Neue** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Archivo:wght@400;600&display=swap

**Comment faire** : Le vert prairie en fond du haut de page, puis alternez avec des sections lin. Bouton lin, et le rose orchidée une seule fois par écran. Utilisez le rose orchidée pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 6.1:1, bouton 16.1:1.

```css
:root {
  --fond: #54A23F;
  --surface: #F0FAED;
  --texte: #011200;
  --texte-doux: #162C13;
  --section: #F1EAD9;
  --sur-section: #011200;
  --bouton: #F1EAD9;
  --sur-bouton: #011200;
  --accent: #EB8DD1;
  --sur-accent: #011200;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES GAME-07, sans autre couleur ni dégradé. Fond #54A23F, texte #011200, texte secondaire #162C13. Sections alternées #F1EAD9 (texte #011200). Cartes #F0FAED. Boutons #F1EAD9 (texte #011200). Accent #EB8DD1 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bebas Neue 400, texte Archivo 400.

## GAME-08 · Prune & Lin

*Fond profond · Tech · Hors des sentiers (audacieuse)* — Le prune pose une atmosphère de soirée ; le texte nacre reste confortable et le jaune soleil signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#5B073B` | Prune | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F4E3C9` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#5B073B` |
| Texte | `#FFF0F7` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#E6C433` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#5B073B` |
| Accent | `#EFC900` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#5B073B` |
| Surface | `#742B53` | Bissap | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B4A6AD` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond prune partout, sections lin pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Utilisez le jaune soleil pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 12.4:1, bouton 8.0:1.

```css
:root {
  --fond: #5B073B;
  --surface: #742B53;
  --texte: #FFF0F7;
  --texte-doux: #B4A6AD;
  --section: #F4E3C9;
  --sur-section: #5B073B;
  --bouton: #E6C433;
  --sur-bouton: #5B073B;
  --accent: #EFC900;
  --sur-accent: #5B073B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES GAME-08, sans autre couleur ni dégradé. Fond #5B073B, texte #FFF0F7, texte secondaire #B4A6AD. Sections alternées #F4E3C9 (texte #5B073B). Cartes #742B53. Boutons #E6C433 (texte #5B073B). Accent #EFC900 en petites touches (5 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## GAME-09 · Bleu pétrole & Prune

*Fond blanc · Audacieuse · Hors des sentiers (audacieuse)* — Blanc pour lire, prune pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#5C084A` | Prune | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#1D0E18` | Prune nuit | 12 % | titres et paragraphes |  |
| Bouton | `#005D65` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F2C630` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1D0E18` |
| Surface | `#FBF3F8` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#685561` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau prune en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton bleu pétrole par écran.

**Lisibilité vérifiée** : texte/fond 18.6:1, bouton 7.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF3F8;
  --texte: #1D0E18;
  --texte-doux: #685561;
  --section: #5C084A;
  --sur-section: #FFFFFF;
  --bouton: #005D65;
  --sur-bouton: #FFFFFF;
  --accent: #F2C630;
  --sur-accent: #1D0E18;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES GAME-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1D0E18, texte secondaire #685561. Sections alternées #5C084A (texte #FFFFFF). Cartes #FBF3F8. Boutons #005D65 (texte #FFFFFF). Accent #F2C630 en petites touches (4 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## GAME-10 · Bissap & Bleu pétrole

*Fond blanc · Audacieuse · Hors des sentiers (audacieuse)* — Blanc pour lire, bleu pétrole pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#006260` | Bleu pétrole | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#002423` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#890062` | Bissap | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F6C700` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002423` |
| Surface | `#E9F7F6` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#486C6A` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo TRIBUNE) : titres **Bebas Neue** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Archivo:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu pétrole en haut ou au milieu de page (et en pied de page). Bouton bissap, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton bissap par écran.

**Lisibilité vérifiée** : texte/fond 16.4:1, bouton 9.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #E9F7F6;
  --texte: #002423;
  --texte-doux: #486C6A;
  --section: #006260;
  --sur-section: #FFFFFF;
  --bouton: #890062;
  --sur-bouton: #FFFFFF;
  --accent: #F6C700;
  --sur-accent: #002423;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES GAME-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #002423, texte secondaire #486C6A. Sections alternées #006260 (texte #FFFFFF). Cartes #E9F7F6. Boutons #890062 (texte #FFFFFF). Accent #F6C700 en petites touches (4 % de l’écran). Polices Google Fonts : titres Bebas Neue 400, texte Archivo 400.
