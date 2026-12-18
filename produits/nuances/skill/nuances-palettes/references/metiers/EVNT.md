# Événementiel & mariage (EVNT) · famille Tourisme, culture & événementiel

Idéal pour : wedding planners, décorateurs, salles.

Duos de polices conseillés : ECRIN (Gilda Display + Mulish), BIJOU (Bodoni Moda + Jost), AFFICHE (Unbounded + Space Mono).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| EVNT-01 | Vert palmier & Brique | Fond blanc | Premium | `#FFFFFF` / `#B54756` / `#00644A` |
| EVNT-02 | Rose poudré & Vert sapin | Fond coloré | Douce | `#F6B5B4` / `#18402D` / `#2D0E0F` |
| EVNT-03 | Aubergine & Jaune soleil | Fond profond | Audacieuse | `#45174A` / `#FFBE4B` / `#FFC6C0` |
| EVNT-04 | Rose pâle & Rose orchidée | Fond teinté | Premium | `#FAD4EF` / `#E090CC` / `#5F1B52` |
| EVNT-05 | Vert sapin & Corail | Fond blanc | Douce | `#FFFFFF` / `#F37B8A` / `#003B28` |
| EVNT-06 | Vert nuit & Rose orchidée | Fond profond | Audacieuse | `#00230F` / `#F771C9` / `#FFBCE4` |
| EVNT-07 | Mûre & Aubergine | Fond blanc | Premium | `#FFFFFF` / `#4B1D49` / `#723870` |
| EVNT-08 | Menthe & Aubergine II | Fond coloré | Douce · audacieuse | `#8BDDB9` / `#3B1929` / `#3B1929` |
| EVNT-09 | Violine & Vert jade | Fond blanc | Audacieuse · audacieuse | `#FFFFFF` / `#3F9E81` / `#8E1E69` |
| EVNT-10 | Rose pâle & Vert jade | Fond teinté | Douce · audacieuse | `#E8D4DC` / `#69A182` / `#220514` |

## EVNT-01 · Vert palmier & Brique

*Fond blanc · Premium* — Blanc pour lire, brique pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#B54756` | Brique | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#291113` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#00644A` | Vert palmier | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F0BD32` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#291113` |
| Surface | `#FFF2F3` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#755759` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau brique en haut ou au milieu de page (et en pied de page). Bouton vert palmier, accent jaune soleil sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 17.7:1, bouton 7.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF2F3;
  --texte: #291113;
  --texte-doux: #755759;
  --section: #B54756;
  --sur-section: #FFFFFF;
  --bouton: #00644A;
  --sur-bouton: #FFFFFF;
  --accent: #F0BD32;
  --sur-accent: #291113;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES EVNT-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #291113, texte secondaire #755759. Sections alternées #B54756 (texte #FFFFFF). Cartes #FFF2F3. Boutons #00644A (texte #FFFFFF). Accent #F0BD32 en petites touches (4 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## EVNT-02 · Rose poudré & Vert sapin

*Fond coloré · Douce* — Un grand aplat rose poudré : la marque est reconnaissable de loin. Le vert sapin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F6B5B4` | Rose poudré | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#18402D` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#FCF3EA` |
| Texte | `#2D0E0F` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#2D0E0F` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FCF3EA` |
| Accent | `#FCC847` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2D0E0F` |
| Surface | `#FFF6F5` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6A4544` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Le rose poudré en fond du haut de page, puis alternez avec des sections vert sapin. Bouton bordeaux nuit, et le jaune soleil une seule fois par écran. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 10.3:1, bouton 16.2:1.

```css
:root {
  --fond: #F6B5B4;
  --surface: #FFF6F5;
  --texte: #2D0E0F;
  --texte-doux: #6A4544;
  --section: #18402D;
  --sur-section: #FCF3EA;
  --bouton: #2D0E0F;
  --sur-bouton: #FCF3EA;
  --accent: #FCC847;
  --sur-accent: #2D0E0F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES EVNT-02, sans autre couleur ni dégradé. Fond #F6B5B4, texte #2D0E0F, texte secondaire #6A4544. Sections alternées #18402D (texte #FCF3EA). Cartes #FFF6F5. Boutons #2D0E0F (texte #FCF3EA). Accent #FCC847 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## EVNT-03 · Aubergine & Jaune soleil

*Fond profond · Audacieuse* — L’aubergine pose une atmosphère de soirée ; le texte crème reste confortable et le brique signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#45174A` | Aubergine | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FFBE4B` | Jaune soleil | 20 % | bandeaux, sections alternées, pied de page | `#45174A` |
| Texte | `#FCF4E3` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#FFC6C0` | Pêche | 8 % | boutons d’action, une seule couleur pour tous | `#45174A` |
| Accent | `#C94A45` | Brique | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#5A305E` | Prune | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B0A899` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Fond aubergine partout, sections jaune soleil pour les témoignages ou les prix. Le bouton pêche est la seule zone claire et vive. Osez le titre géant en haut de page et un seul bouton pêche par écran.

**Lisibilité vérifiée** : texte/fond 13.0:1, bouton 9.6:1.

```css
:root {
  --fond: #45174A;
  --surface: #5A305E;
  --texte: #FCF4E3;
  --texte-doux: #B0A899;
  --section: #FFBE4B;
  --sur-section: #45174A;
  --bouton: #FFC6C0;
  --sur-bouton: #45174A;
  --accent: #C94A45;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES EVNT-03, sans autre couleur ni dégradé. Fond #45174A, texte #FCF4E3, texte secondaire #B0A899. Sections alternées #FFBE4B (texte #45174A). Cartes #5A305E. Boutons #FFC6C0 (texte #45174A). Accent #C94A45 en petites touches (5 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## EVNT-04 · Rose pâle & Rose orchidée

*Fond teinté · Premium* — Le rose pâle donne à la page une douceur colorée : elle respire, et le rose orchidée donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FAD4EF` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E090CC` | Rose orchidée | 25 % | bandeaux, sections alternées, pied de page | `#291A00` |
| Texte | `#291A00` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#5F1B52` | Prune | 7 % | boutons d’action, une seule couleur pour tous | `#FFF3E0` |
| Accent | `#CE343E` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#FBF1F8` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#69583B` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en rose orchidée. Le bouton prune doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 12.7:1, bouton 10.8:1.

```css
:root {
  --fond: #FAD4EF;
  --surface: #FBF1F8;
  --texte: #291A00;
  --texte-doux: #69583B;
  --section: #E090CC;
  --sur-section: #291A00;
  --bouton: #5F1B52;
  --sur-bouton: #FFF3E0;
  --accent: #CE343E;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES EVNT-04, sans autre couleur ni dégradé. Fond #FAD4EF, texte #291A00, texte secondaire #69583B. Sections alternées #E090CC (texte #291A00). Cartes #FBF1F8. Boutons #5F1B52 (texte #FFF3E0). Accent #CE343E en petites touches (5 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## EVNT-05 · Vert sapin & Corail

*Fond blanc · Douce* — Blanc pour lire, corail pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F37B8A` | Corail | 28 % | bandeaux, sections alternées, pied de page | `#34161A` |
| Texte | `#34161A` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#003B28` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC05B` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#34161A` |
| Surface | `#FDF4F5` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#7F5B5E` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau corail en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent jaune soleil sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 16.5:1, bouton 12.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FDF4F5;
  --texte: #34161A;
  --texte-doux: #7F5B5E;
  --section: #F37B8A;
  --sur-section: #34161A;
  --bouton: #003B28;
  --sur-bouton: #FFFFFF;
  --accent: #FFC05B;
  --sur-accent: #34161A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES EVNT-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #34161A, texte secondaire #7F5B5E. Sections alternées #F37B8A (texte #34161A). Cartes #FDF4F5. Boutons #003B28 (texte #FFFFFF). Accent #FFC05B en petites touches (4 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## EVNT-06 · Vert nuit & Rose orchidée

*Fond profond · Audacieuse* — Le vert nuit profond crée une ambiance feutrée ; le rose poudré du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#00230F` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F771C9` | Rose orchidée | 20 % | bandeaux, sections alternées, pied de page | `#00230F` |
| Texte | `#E9F5ED` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#FFBCE4` | Rose poudré | 8 % | boutons d’action, une seule couleur pour tous | `#00230F` |
| Accent | `#FFC24C` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00230F` |
| Surface | `#1A3825` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#97A29B` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections rose orchidée pour les témoignages ou les prix. Le bouton rose poudré est la seule zone claire et vive. Osez le titre géant en haut de page et un seul bouton rose poudré par écran.

**Lisibilité vérifiée** : texte/fond 15.0:1, bouton 10.9:1.

```css
:root {
  --fond: #00230F;
  --surface: #1A3825;
  --texte: #E9F5ED;
  --texte-doux: #97A29B;
  --section: #F771C9;
  --sur-section: #00230F;
  --bouton: #FFBCE4;
  --sur-bouton: #00230F;
  --accent: #FFC24C;
  --sur-accent: #00230F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES EVNT-06, sans autre couleur ni dégradé. Fond #00230F, texte #E9F5ED, texte secondaire #97A29B. Sections alternées #F771C9 (texte #00230F). Cartes #1A3825. Boutons #FFBCE4 (texte #00230F). Accent #FFC24C en petites touches (5 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## EVNT-07 · Mûre & Aubergine

*Fond blanc · Premium* — Le blanc laisse toute la place au aubergine : affirmé sans être bruyant, avec un bouton mûre qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#4B1D49` | Aubergine | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#241723` | Prune nuit | 12 % | titres et paragraphes |  |
| Bouton | `#723870` | Mûre | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#CC3E58` | Hibiscus | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#FAF4F9` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6C5D6B` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau aubergine en haut ou au milieu de page (et en pied de page). Bouton mûre, accent hibiscus sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 17.2:1, bouton 8.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FAF4F9;
  --texte: #241723;
  --texte-doux: #6C5D6B;
  --section: #4B1D49;
  --sur-section: #FFFFFF;
  --bouton: #723870;
  --sur-bouton: #FFFFFF;
  --accent: #CC3E58;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES EVNT-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #241723, texte secondaire #6C5D6B. Sections alternées #4B1D49 (texte #FFFFFF). Cartes #FAF4F9. Boutons #723870 (texte #FFFFFF). Accent #CC3E58 en petites touches (4 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## EVNT-08 · Menthe & Aubergine II

*Fond coloré · Douce · Hors des sentiers (audacieuse)* — Le menthe occupe l’espace comme une affiche ; le jaune soleil n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#8BDDB9` | Menthe | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#3B1929` | Aubergine | 20 % | bandeaux, sections alternées, pied de page | `#FCF6E4` |
| Texte | `#002014` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#3B1929` | Aubergine | 7 % | boutons d’action, une seule couleur pour tous | `#FCF6E4` |
| Accent | `#FFBB2C` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002014` |
| Surface | `#ECFCF4` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#38594A` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Le menthe en fond du haut de page, puis alternez avec des sections aubergine. Bouton aubergine, et le jaune soleil une seule fois par écran. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 10.8:1, bouton 14.3:1.

```css
:root {
  --fond: #8BDDB9;
  --surface: #ECFCF4;
  --texte: #002014;
  --texte-doux: #38594A;
  --section: #3B1929;
  --sur-section: #FCF6E4;
  --bouton: #3B1929;
  --sur-bouton: #FCF6E4;
  --accent: #FFBB2C;
  --sur-accent: #002014;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES EVNT-08, sans autre couleur ni dégradé. Fond #8BDDB9, texte #002014, texte secondaire #38594A. Sections alternées #3B1929 (texte #FCF6E4). Cartes #ECFCF4. Boutons #3B1929 (texte #FCF6E4). Accent #FFBB2C en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## EVNT-09 · Violine & Vert jade

*Fond blanc · Audacieuse · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat vert jade qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#3F9E81` | Vert jade | 28 % | bandeaux, sections alternées, pied de page | `#0F241D` |
| Texte | `#0F241D` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#8E1E69` | Violine | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC64B` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0F241D` |
| Surface | `#ECF8F3` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#546B62` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert jade en haut ou au milieu de page (et en pied de page). Bouton violine, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton violine par écran.

**Lisibilité vérifiée** : texte/fond 16.3:1, bouton 8.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #ECF8F3;
  --texte: #0F241D;
  --texte-doux: #546B62;
  --section: #3F9E81;
  --sur-section: #0F241D;
  --bouton: #8E1E69;
  --sur-bouton: #FFFFFF;
  --accent: #FFC64B;
  --sur-accent: #0F241D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES EVNT-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0F241D, texte secondaire #546B62. Sections alternées #3F9E81 (texte #0F241D). Cartes #ECF8F3. Boutons #8E1E69 (texte #FFFFFF). Accent #FFC64B en petites touches (4 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## EVNT-10 · Rose pâle & Vert jade

*Fond teinté · Douce · Hors des sentiers (audacieuse)* — Fond rose pâle pour la lecture, aplats vert jade pour les moments forts, jaune soleil pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E8D4DC` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#69A182` | Vert jade | 25 % | bandeaux, sections alternées, pied de page | `#220514` |
| Texte | `#220514` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#220514` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#EBF8F0` |
| Accent | `#FFBB3E` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#220514` |
| Surface | `#F8F3F5` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#664252` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en vert jade. Le bouton bordeaux nuit doit être le seul élément de sa couleur. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 13.5:1, bouton 17.5:1.

```css
:root {
  --fond: #E8D4DC;
  --surface: #F8F3F5;
  --texte: #220514;
  --texte-doux: #664252;
  --section: #69A182;
  --sur-section: #220514;
  --bouton: #220514;
  --sur-bouton: #EBF8F0;
  --accent: #FFBB3E;
  --sur-accent: #220514;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES EVNT-10, sans autre couleur ni dégradé. Fond #E8D4DC, texte #220514, texte secondaire #664252. Sections alternées #69A182 (texte #220514). Cartes #F8F3F5. Boutons #220514 (texte #EBF8F0). Accent #FFBB3E en petites touches (5 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.
