# Bar, lounge & boîte de nuit (BARL) · famille Restauration & alimentation

Idéal pour : bars, lounges, clubs, rooftops.

Duos de polices conseillés : AFFICHE (Unbounded + Space Mono), BIJOU (Bodoni Moda + Jost), TERRAIN (Dela Gothic One + Space Grotesk).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| BARL-01 | Bordeaux nuit & Jaune soleil III | Fond profond | Premium | `#370023` / `#F1C249` / `#5AC7CE` |
| BARL-02 | Bissap & Aubergine | Fond blanc | Tech | `#FFFFFF` / `#4C1339` / `#7D195E` |
| BARL-03 | Rose pâle & Magenta | Fond teinté | Audacieuse | `#FFCCE5` / `#AF307F` / `#6F2351` |
| BARL-04 | Mauve & Pêche pâle | Fond coloré | Premium | `#C46C97` / `#F7EBDB` / `#000000` |
| BARL-05 | Aubergine & Sable | Fond profond | Tech | `#4B0232` / `#E8DCC2` / `#FFCF60` |
| BARL-06 | Vert sapin & Rose bonbon | Fond profond | Audacieuse | `#003522` / `#E882BE` / `#F4C136` |
| BARL-07 | Vert sapin & Rose poudré | Fond profond | Premium | `#013A2A` / `#F1CAD7` / `#FF9CBF` |
| BARL-08 | Sable & Rose orchidée | Fond teinté | Tech · audacieuse | `#E5D9BE` / `#D087C9` / `#691865` |
| BARL-09 | Violet profond & Améthyste | Fond blanc | Tech · audacieuse | `#FFFFFF` / `#A459AA` / `#53005A` |
| BARL-10 | Glycine & Jaune soleil | Fond coloré | Premium · audacieuse | `#BC87C2` / `#EFBD4B` / `#004748` |

## BARL-01 · Bordeaux nuit & Jaune soleil III

*Fond profond · Premium* — Le bordeaux nuit pose une atmosphère de soirée ; le texte crème reste confortable et l’eucalyptus signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#370023` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F1C249` | Jaune soleil | 20 % | bandeaux, sections alternées, pied de page | `#370023` |
| Texte | `#FCF0E2` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#5AC7CE` | Lagon | 8 % | boutons d’action, une seule couleur pour tous | `#370023` |
| Accent | `#00929A` | Eucalyptus | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#370023` |
| Surface | `#4B1936` | Aubergine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A89D90` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections jaune soleil pour les témoignages ou les prix. Le bouton lagon est la seule zone claire et vive. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 15.8:1, bouton 8.8:1.

```css
:root {
  --fond: #370023;
  --surface: #4B1936;
  --texte: #FCF0E2;
  --texte-doux: #A89D90;
  --section: #F1C249;
  --sur-section: #370023;
  --bouton: #5AC7CE;
  --sur-bouton: #370023;
  --accent: #00929A;
  --sur-accent: #370023;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BARL-01, sans autre couleur ni dégradé. Fond #370023, texte #FCF0E2, texte secondaire #A89D90. Sections alternées #F1C249 (texte #370023). Cartes #4B1936. Boutons #5AC7CE (texte #370023). Accent #00929A en petites touches (5 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## BARL-02 · Bissap & Aubergine

*Fond blanc · Tech* — Le blanc laisse toute la place au aubergine : affirmé sans être bruyant, avec un bouton bissap qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#4C1339` | Aubergine | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#281A22` | Charbon | 12 % | titres et paragraphes |  |
| Bouton | `#7D195E` | Bissap | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#00999C` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#281A22` |
| Surface | `#FAF3F7` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#705F68` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau aubergine en haut ou au milieu de page (et en pied de page). Bouton bissap, accent vert jade sur les badges. Utilisez le vert jade pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 16.7:1, bouton 9.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FAF3F7;
  --texte: #281A22;
  --texte-doux: #705F68;
  --section: #4C1339;
  --sur-section: #FFFFFF;
  --bouton: #7D195E;
  --sur-bouton: #FFFFFF;
  --accent: #00999C;
  --sur-accent: #281A22;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BARL-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #281A22, texte secondaire #705F68. Sections alternées #4C1339 (texte #FFFFFF). Cartes #FAF3F7. Boutons #7D195E (texte #FFFFFF). Accent #00999C en petites touches (4 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## BARL-03 · Rose pâle & Magenta

*Fond teinté · Audacieuse* — Fond rose pâle pour la lecture, aplats magenta pour les moments forts, vert jade pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFCCE5` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#AF307F` | Magenta | 25 % | bandeaux, sections alternées, pied de page | `#FEF6E8` |
| Texte | `#241800` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#6F2351` | Bissap | 7 % | boutons d’action, une seule couleur pour tous | `#FEF6E8` |
| Accent | `#159EA2` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#241800` |
| Surface | `#FDF0F6` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#63553A` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en magenta. Le bouton bissap doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton bissap par écran.

**Lisibilité vérifiée** : texte/fond 12.5:1, bouton 9.6:1.

```css
:root {
  --fond: #FFCCE5;
  --surface: #FDF0F6;
  --texte: #241800;
  --texte-doux: #63553A;
  --section: #AF307F;
  --sur-section: #FEF6E8;
  --bouton: #6F2351;
  --sur-bouton: #FEF6E8;
  --accent: #159EA2;
  --sur-accent: #241800;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BARL-03, sans autre couleur ni dégradé. Fond #FFCCE5, texte #241800, texte secondaire #63553A. Sections alternées #AF307F (texte #FEF6E8). Cartes #FDF0F6. Boutons #6F2351 (texte #FEF6E8). Accent #159EA2 en petites touches (5 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## BARL-04 · Mauve & Pêche pâle

*Fond coloré · Premium* — Le mauve occupe l’espace comme une affiche ; le turquoise n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C46C97` | Mauve | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F7EBDB` | Pêche pâle | 20 % | bandeaux, sections alternées, pied de page | `#000000` |
| Texte | `#000000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000000` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#FDF6E2` |
| Accent | `#00A0A7` | Turquoise | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000000` |
| Surface | `#FFF2F7` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1C1C1C` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Le mauve en fond du haut de page, puis alternez avec des sections pêche pâle. Bouton ébène, et le turquoise une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 5.9:1, bouton 19.5:1.

```css
:root {
  --fond: #C46C97;
  --surface: #FFF2F7;
  --texte: #000000;
  --texte-doux: #1C1C1C;
  --section: #F7EBDB;
  --sur-section: #000000;
  --bouton: #000000;
  --sur-bouton: #FDF6E2;
  --accent: #00A0A7;
  --sur-accent: #000000;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BARL-04, sans autre couleur ni dégradé. Fond #C46C97, texte #000000, texte secondaire #1C1C1C. Sections alternées #F7EBDB (texte #000000). Cartes #FFF2F7. Boutons #000000 (texte #FDF6E2). Accent #00A0A7 en petites touches (5 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## BARL-05 · Aubergine & Sable

*Fond profond · Tech* — L’aubergine pose une atmosphère de soirée ; le texte nacre reste confortable et le vert jade signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#4B0232` | Aubergine | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E8DCC2` | Sable | 20 % | bandeaux, sections alternées, pied de page | `#4B0232` |
| Texte | `#FFF0F7` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#FFCF60` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#4B0232` |
| Accent | `#009AA4` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#4B0232` |
| Surface | `#622347` | Prune | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B0A2A9` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Fond aubergine partout, sections sable pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Utilisez le vert jade pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 14.1:1, bouton 10.6:1.

```css
:root {
  --fond: #4B0232;
  --surface: #622347;
  --texte: #FFF0F7;
  --texte-doux: #B0A2A9;
  --section: #E8DCC2;
  --sur-section: #4B0232;
  --bouton: #FFCF60;
  --sur-bouton: #4B0232;
  --accent: #009AA4;
  --sur-accent: #4B0232;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BARL-05, sans autre couleur ni dégradé. Fond #4B0232, texte #FFF0F7, texte secondaire #B0A2A9. Sections alternées #E8DCC2 (texte #4B0232). Cartes #622347. Boutons #FFCF60 (texte #4B0232). Accent #009AA4 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## BARL-06 · Vert sapin & Rose bonbon

*Fond profond · Audacieuse* — Le vert sapin profond crée une ambiance feutrée ; le jaune soleil du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#003522` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E882BE` | Rose bonbon | 20 % | bandeaux, sections alternées, pied de page | `#003522` |
| Texte | `#E4FBEF` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#F4C136` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#003522` |
| Accent | `#F2BD2C` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#003522` |
| Surface | `#1F4836` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#98AEA3` | Vert sauge | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Fond vert sapin partout, sections rose bonbon pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Osez le titre géant en haut de page et un seul bouton jaune soleil par écran.

**Lisibilité vérifiée** : texte/fond 12.6:1, bouton 8.2:1.

```css
:root {
  --fond: #003522;
  --surface: #1F4836;
  --texte: #E4FBEF;
  --texte-doux: #98AEA3;
  --section: #E882BE;
  --sur-section: #003522;
  --bouton: #F4C136;
  --sur-bouton: #003522;
  --accent: #F2BD2C;
  --sur-accent: #003522;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BARL-06, sans autre couleur ni dégradé. Fond #003522, texte #E4FBEF, texte secondaire #98AEA3. Sections alternées #E882BE (texte #003522). Cartes #1F4836. Boutons #F4C136 (texte #003522). Accent #F2BD2C en petites touches (5 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## BARL-07 · Vert sapin & Rose poudré

*Fond profond · Premium* — Le vert sapin profond crée une ambiance feutrée ; le rose bonbon du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#013A2A` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F1CAD7` | Rose poudré | 20 % | bandeaux, sections alternées, pied de page | `#013A2A` |
| Texte | `#FFF1E1` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#FF9CBF` | Rose bonbon | 8 % | boutons d’action, une seule couleur pour tous | `#013A2A` |
| Accent | `#FFC373` | Pêche | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#013A2A` |
| Surface | `#285343` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B4A798` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections rose poudré pour les témoignages ou les prix. Le bouton rose bonbon est la seule zone claire et vive. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 11.5:1, bouton 6.6:1.

```css
:root {
  --fond: #013A2A;
  --surface: #285343;
  --texte: #FFF1E1;
  --texte-doux: #B4A798;
  --section: #F1CAD7;
  --sur-section: #013A2A;
  --bouton: #FF9CBF;
  --sur-bouton: #013A2A;
  --accent: #FFC373;
  --sur-accent: #013A2A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BARL-07, sans autre couleur ni dégradé. Fond #013A2A, texte #FFF1E1, texte secondaire #B4A798. Sections alternées #F1CAD7 (texte #013A2A). Cartes #285343. Boutons #FF9CBF (texte #013A2A). Accent #FFC373 en petites touches (5 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## BARL-08 · Sable & Rose orchidée

*Fond teinté · Tech · Hors des sentiers (audacieuse)* — Un fond sable, doux mais coloré, porte un texte olive nuit très lisible ; le rose orchidée s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E5D9BE` | Sable | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D087C9` | Rose orchidée | 25 % | bandeaux, sections alternées, pied de page | `#201600` |
| Texte | `#201600` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#691865` | Prune | 7 % | boutons d’action, une seule couleur pour tous | `#FBF4E8` |
| Accent | `#009788` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#201600` |
| Surface | `#F7F4ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5E5339` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Gardez le sable comme fond général, une section sur deux en rose orchidée. Le bouton prune doit être le seul élément de sa couleur. Utilisez le vert jade pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 12.8:1, bouton 10.0:1.

```css
:root {
  --fond: #E5D9BE;
  --surface: #F7F4ED;
  --texte: #201600;
  --texte-doux: #5E5339;
  --section: #D087C9;
  --sur-section: #201600;
  --bouton: #691865;
  --sur-bouton: #FBF4E8;
  --accent: #009788;
  --sur-accent: #201600;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BARL-08, sans autre couleur ni dégradé. Fond #E5D9BE, texte #201600, texte secondaire #5E5339. Sections alternées #D087C9 (texte #201600). Cartes #F7F4ED. Boutons #691865 (texte #FBF4E8). Accent #009788 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## BARL-09 · Violet profond & Améthyste

*Fond blanc · Tech · Hors des sentiers (audacieuse)* — Blanc pour lire, améthyste pour marquer, vert jade pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#A459AA` | Améthyste | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#1E0F1F` | Prune nuit | 12 % | titres et paragraphes |  |
| Bouton | `#53005A` | Violet profond | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#009395` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1E0F1F` |
| Surface | `#FAF2FB` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#685669` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau améthyste en haut ou au milieu de page (et en pied de page). Bouton violet profond, accent vert jade sur les badges. Utilisez le vert jade pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 18.4:1, bouton 13.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FAF2FB;
  --texte: #1E0F1F;
  --texte-doux: #685669;
  --section: #A459AA;
  --sur-section: #FFFFFF;
  --bouton: #53005A;
  --sur-bouton: #FFFFFF;
  --accent: #009395;
  --sur-accent: #1E0F1F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BARL-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1E0F1F, texte secondaire #685669. Sections alternées #A459AA (texte #FFFFFF). Cartes #FAF2FB. Boutons #53005A (texte #FFFFFF). Accent #009395 en petites touches (4 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## BARL-10 · Glycine & Jaune soleil

*Fond coloré · Premium · Hors des sentiers (audacieuse)* — Le glycine en plein écran fait toute l’identité ; le prune nuit donne la force du texte et le jaune soleil structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#BC87C2` | Glycine | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#EFBD4B` | Jaune soleil | 20 % | bandeaux, sections alternées, pied de page | `#221424` |
| Texte | `#221424` | Prune nuit | 13 % | titres et paragraphes |  |
| Bouton | `#004748` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#FDF5EB` |
| Accent | `#009597` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#221424` |
| Surface | `#FCF0FD` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3A2B3D` | Aubergine | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Le glycine en fond du haut de page, puis alternez avec des sections jaune soleil. Bouton vert bouteille, et le vert jade une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 6.2:1, bouton 9.7:1.

```css
:root {
  --fond: #BC87C2;
  --surface: #FCF0FD;
  --texte: #221424;
  --texte-doux: #3A2B3D;
  --section: #EFBD4B;
  --sur-section: #221424;
  --bouton: #004748;
  --sur-bouton: #FDF5EB;
  --accent: #009597;
  --sur-accent: #221424;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BARL-10, sans autre couleur ni dégradé. Fond #BC87C2, texte #221424, texte secondaire #3A2B3D. Sections alternées #EFBD4B (texte #221424). Cartes #FCF0FD. Boutons #004748 (texte #FDF5EB). Accent #009597 en petites touches (5 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.
