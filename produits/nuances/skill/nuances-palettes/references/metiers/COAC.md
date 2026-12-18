# Coaching & développement personnel (COAC) · famille Éducation & formation

Idéal pour : coachs, conférenciers, mentors.

Duos de polices conseillés : REVUE (Instrument Serif + Instrument Sans), SEVE (Fraunces + Figtree), DEFILE (Syne + Epilogue).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| COAC-01 | Corail & Vert jade | Fond blanc | Chaleureuse | `#FFFFFF` / `#419D7E` / `#F08661` |
| COAC-02 | Lin & Lagon | Fond teinté | Premium | `#FBD9BF` / `#52B6D1` / `#D7832F` |
| COAC-03 | Vert sapin & Orange fluo | Fond profond | Audacieuse | `#003D2B` / `#FB7732` / `#FFA67E` |
| COAC-04 | Bordeaux nuit & Vert d'eau | Fond profond | Chaleureuse | `#410400` / `#C7E9D3` / `#FFC14E` |
| COAC-05 | Vert d'eau & Vert palmier | Fond teinté | Premium | `#C1EAD4` / `#00764F` / `#DF7752` |
| COAC-06 | Corail & Vert sapin | Fond blanc | Audacieuse | `#FFFFFF` / `#003627` / `#ED8261` |
| COAC-07 | Corail & Vert sapin II | Fond coloré | Chaleureuse | `#E27B51` / `#003324` / `#000000` |
| COAC-08 | Violine & Aubergine | Fond blanc | Chaleureuse · audacieuse | `#FFFFFF` / `#471D3D` / `#811E6C` |
| COAC-09 | Vert bouteille & Magenta | Fond blanc | Audacieuse · audacieuse | `#FFFFFF` / `#A31867` / `#005035` |
| COAC-10 | Rose orchidée & Vert sapin | Fond coloré | Audacieuse · audacieuse | `#E98CCC` / `#004329` / `#004329` |

## COAC-01 · Corail & Vert jade

*Fond blanc · Chaleureuse* — Un fond blanc net pour lire, et un grand aplat vert jade qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#419D7E` | Vert jade | 28 % | bandeaux, sections alternées, pied de page | `#002318` |
| Texte | `#002318` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#F08661` | Corail | 6 % | boutons d’action, une seule couleur pour tous | `#002318` |
| Accent | `#F5BC00` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002318` |
| Surface | `#EEF8F4` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#486B5D` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert jade en haut ou au milieu de page (et en pied de page). Bouton corail, accent jaune soleil sur les badges. Placez le vert jade derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 16.8:1, bouton 6.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF8F4;
  --texte: #002318;
  --texte-doux: #486B5D;
  --section: #419D7E;
  --sur-section: #002318;
  --bouton: #F08661;
  --sur-bouton: #002318;
  --accent: #F5BC00;
  --sur-accent: #002318;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COAC-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #002318, texte secondaire #486B5D. Sections alternées #419D7E (texte #002318). Cartes #EEF8F4. Boutons #F08661 (texte #002318). Accent #F5BC00 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## COAC-02 · Lin & Lagon

*Fond teinté · Premium* — Le lin donne à la page une douceur colorée : elle respire, et le lagon donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FBD9BF` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#52B6D1` | Lagon | 25 % | bandeaux, sections alternées, pied de page | `#221306` |
| Texte | `#221306` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#D7832F` | Ocre | 7 % | boutons d’action, une seule couleur pour tous | `#221306` |
| Accent | `#D45843` | Terracotta | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#221306` |
| Surface | `#FDF5EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#645142` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en lagon. Le bouton ocre doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 13.6:1, bouton 6.2:1.

```css
:root {
  --fond: #FBD9BF;
  --surface: #FDF5EE;
  --texte: #221306;
  --texte-doux: #645142;
  --section: #52B6D1;
  --sur-section: #221306;
  --bouton: #D7832F;
  --sur-bouton: #221306;
  --accent: #D45843;
  --sur-accent: #221306;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COAC-02, sans autre couleur ni dégradé. Fond #FBD9BF, texte #221306, texte secondaire #645142. Sections alternées #52B6D1 (texte #221306). Cartes #FDF5EE. Boutons #D7832F (texte #221306). Accent #D45843 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## COAC-03 · Vert sapin & Orange fluo

*Fond profond · Audacieuse* — Un fond vert sapin qui reste coloré, jamais noir : élégant, avec un orange fluo qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#003D2B` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FB7732` | Orange fluo | 20 % | bandeaux, sections alternées, pied de page | `#003D2B` |
| Texte | `#E5F7EF` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#FFA67E` | Abricot | 8 % | boutons d’action, une seule couleur pour tous | `#003D2B` |
| Accent | `#FBBF1E` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#003D2B` |
| Surface | `#265443` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#9DAEA7` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections orange fluo pour les témoignages ou les prix. Le bouton abricot est la seule zone claire et vive. Osez le titre géant en haut de page et un seul bouton abricot par écran.

**Lisibilité vérifiée** : texte/fond 11.1:1, bouton 6.5:1.

```css
:root {
  --fond: #003D2B;
  --surface: #265443;
  --texte: #E5F7EF;
  --texte-doux: #9DAEA7;
  --section: #FB7732;
  --sur-section: #003D2B;
  --bouton: #FFA67E;
  --sur-bouton: #003D2B;
  --accent: #FBBF1E;
  --sur-accent: #003D2B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COAC-03, sans autre couleur ni dégradé. Fond #003D2B, texte #E5F7EF, texte secondaire #9DAEA7. Sections alternées #FB7732 (texte #003D2B). Cartes #265443. Boutons #FFA67E (texte #003D2B). Accent #FBBF1E en petites touches (5 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.

## COAC-04 · Bordeaux nuit & Vert d'eau

*Fond profond · Chaleureuse* — Un fond bordeaux nuit qui reste coloré, jamais noir : élégant, avec un vert d’eau qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#410400` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C7E9D3` | Vert d'eau | 20 % | bandeaux, sections alternées, pied de page | `#410400` |
| Texte | `#F6F2E6` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#FFC14E` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#410400` |
| Accent | `#FFBC3D` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#410400` |
| Surface | `#551F16` | Chocolat | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A5A196` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections vert d’eau pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Placez le vert d’eau derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 15.1:1, bouton 10.5:1.

```css
:root {
  --fond: #410400;
  --surface: #551F16;
  --texte: #F6F2E6;
  --texte-doux: #A5A196;
  --section: #C7E9D3;
  --sur-section: #410400;
  --bouton: #FFC14E;
  --sur-bouton: #410400;
  --accent: #FFBC3D;
  --sur-accent: #410400;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COAC-04, sans autre couleur ni dégradé. Fond #410400, texte #F6F2E6, texte secondaire #A5A196. Sections alternées #C7E9D3 (texte #410400). Cartes #551F16. Boutons #FFC14E (texte #410400). Accent #FFBC3D en petites touches (5 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## COAC-05 · Vert d'eau & Vert palmier

*Fond teinté · Premium* — Un fond vert d’eau, doux mais coloré, porte un texte bordeaux nuit très lisible ; le vert palmier s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C1EAD4` | Vert d'eau | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00764F` | Vert palmier | 25 % | bandeaux, sections alternées, pied de page | `#E4F5EC` |
| Texte | `#281007` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#DF7752` | Corail | 7 % | boutons d’action, une seule couleur pour tous | `#281007` |
| Accent | `#FEC334` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#281007` |
| Surface | `#EFF9F4` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6B4E43` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Gardez le vert d’eau comme fond général, une section sur deux en vert palmier. Le bouton corail doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 13.7:1, bouton 5.9:1.

```css
:root {
  --fond: #C1EAD4;
  --surface: #EFF9F4;
  --texte: #281007;
  --texte-doux: #6B4E43;
  --section: #00764F;
  --sur-section: #E4F5EC;
  --bouton: #DF7752;
  --sur-bouton: #281007;
  --accent: #FEC334;
  --sur-accent: #281007;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COAC-05, sans autre couleur ni dégradé. Fond #C1EAD4, texte #281007, texte secondaire #6B4E43. Sections alternées #00764F (texte #E4F5EC). Cartes #EFF9F4. Boutons #DF7752 (texte #281007). Accent #FEC334 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## COAC-06 · Corail & Vert sapin

*Fond blanc · Audacieuse* — Blanc pour lire, vert sapin pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003627` | Vert sapin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0F211A` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#ED8261` | Corail | 6 % | boutons d’action, une seule couleur pour tous | `#0F211A` |
| Accent | `#FFBF54` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0F211A` |
| Surface | `#F0F8F4` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#546860` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sapin en haut ou au milieu de page (et en pied de page). Bouton corail, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton corail par écran.

**Lisibilité vérifiée** : texte/fond 16.8:1, bouton 6.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F8F4;
  --texte: #0F211A;
  --texte-doux: #546860;
  --section: #003627;
  --sur-section: #FFFFFF;
  --bouton: #ED8261;
  --sur-bouton: #0F211A;
  --accent: #FFBF54;
  --sur-accent: #0F211A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COAC-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0F211A, texte secondaire #546860. Sections alternées #003627 (texte #FFFFFF). Cartes #F0F8F4. Boutons #ED8261 (texte #0F211A). Accent #FFBF54 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## COAC-07 · Corail & Vert sapin II

*Fond coloré · Chaleureuse* — Le corail occupe l’espace comme une affiche ; le jaune soleil n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E27B51` | Corail | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003324` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#FFF3EF` |
| Texte | `#000000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000000` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#FFF3EF` |
| Accent | `#F4CB43` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000000` |
| Surface | `#FFF2ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#202020` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : Le corail en fond du haut de page, puis alternez avec des sections vert sapin. Bouton ébène, et le jaune soleil une seule fois par écran. Placez le vert sapin derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 7.2:1, bouton 19.3:1.

```css
:root {
  --fond: #E27B51;
  --surface: #FFF2ED;
  --texte: #000000;
  --texte-doux: #202020;
  --section: #003324;
  --sur-section: #FFF3EF;
  --bouton: #000000;
  --sur-bouton: #FFF3EF;
  --accent: #F4CB43;
  --sur-accent: #000000;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COAC-07, sans autre couleur ni dégradé. Fond #E27B51, texte #000000, texte secondaire #202020. Sections alternées #003324 (texte #FFF3EF). Cartes #FFF2ED. Boutons #000000 (texte #FFF3EF). Accent #F4CB43 en petites touches (5 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.

## COAC-08 · Violine & Aubergine

*Fond blanc · Chaleureuse · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat aubergine qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#471D3D` | Aubergine | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#1E0819` | Prune nuit | 12 % | titres et paragraphes |  |
| Bouton | `#811E6C` | Violine | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F9CB00` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1E0819` |
| Surface | `#F9F1F6` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6C5064` | Mûre | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau aubergine en haut ou au milieu de page (et en pied de page). Bouton violine, accent jaune soleil sur les badges. Placez l’aubergine derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 19.0:1, bouton 9.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F9F1F6;
  --texte: #1E0819;
  --texte-doux: #6C5064;
  --section: #471D3D;
  --sur-section: #FFFFFF;
  --bouton: #811E6C;
  --sur-bouton: #FFFFFF;
  --accent: #F9CB00;
  --sur-accent: #1E0819;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COAC-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1E0819, texte secondaire #6C5064. Sections alternées #471D3D (texte #FFFFFF). Cartes #F9F1F6. Boutons #811E6C (texte #FFFFFF). Accent #F9CB00 en petites touches (4 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## COAC-09 · Vert bouteille & Magenta

*Fond blanc · Audacieuse · Hors des sentiers (audacieuse)* — Blanc pour lire, magenta pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#A31867` | Magenta | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#26111A` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#005035` | Vert bouteille | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFBE40` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#26111A` |
| Surface | `#FCF2F6` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#725761` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau magenta en haut ou au milieu de page (et en pied de page). Bouton vert bouteille, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton vert bouteille par écran.

**Lisibilité vérifiée** : texte/fond 17.8:1, bouton 9.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF2F6;
  --texte: #26111A;
  --texte-doux: #725761;
  --section: #A31867;
  --sur-section: #FFFFFF;
  --bouton: #005035;
  --sur-bouton: #FFFFFF;
  --accent: #FFBE40;
  --sur-accent: #26111A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COAC-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #26111A, texte secondaire #725761. Sections alternées #A31867 (texte #FFFFFF). Cartes #FCF2F6. Boutons #005035 (texte #FFFFFF). Accent #FFBE40 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## COAC-10 · Rose orchidée & Vert sapin

*Fond coloré · Audacieuse · Hors des sentiers (audacieuse)* — Le rose orchidée en plein écran fait toute l’identité ; le prune nuit donne la force du texte et le vert sapin structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E98CCC` | Rose orchidée | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#004329` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#FDF1E5` |
| Texte | `#1A0D16` | Prune nuit | 13 % | titres et paragraphes |  |
| Bouton | `#004329` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#FDF1E5` |
| Accent | `#FEBE2C` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1A0D16` |
| Surface | `#FFF3FA` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#483843` | Chocolat | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : Le rose orchidée en fond du haut de page, puis alternez avec des sections vert sapin. Bouton vert sapin, et le jaune soleil une seule fois par écran. Osez le titre géant en haut de page et un seul bouton vert sapin par écran.

**Lisibilité vérifiée** : texte/fond 8.2:1, bouton 10.3:1.

```css
:root {
  --fond: #E98CCC;
  --surface: #FFF3FA;
  --texte: #1A0D16;
  --texte-doux: #483843;
  --section: #004329;
  --sur-section: #FDF1E5;
  --bouton: #004329;
  --sur-bouton: #FDF1E5;
  --accent: #FEBE2C;
  --sur-accent: #1A0D16;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COAC-10, sans autre couleur ni dégradé. Fond #E98CCC, texte #1A0D16, texte secondaire #483843. Sections alternées #004329 (texte #FDF1E5). Cartes #FFF3FA. Boutons #004329 (texte #FDF1E5). Accent #FEBE2C en petites touches (5 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.
