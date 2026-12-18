# Agence de voyage & tourisme (VOYG) · famille Tourisme, culture & événementiel

Idéal pour : agences de voyage, guides, écotourisme.

Duos de polices conseillés : VILLEGIATURE (Spectral + Karla), DEFILE (Syne + Epilogue), SNACK (Shrikhand + DM Sans).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| VOYG-01 | Bleu pétrole & Vert émeraude | Fond blanc | Solaire | `#FFFFFF` / `#00905A` / `#005562` |
| VOYG-02 | Menthe pâle & Vert palmier | Fond teinté | Audacieuse | `#C3FBE1` / `#007755` / `#00140B` |
| VOYG-03 | Vert nuit & Lagon II | Fond profond | Douce | `#002410` / `#65BED4` / `#814E45` |
| VOYG-04 | Mandarine & Lagon | Fond blanc | Solaire | `#FFFFFF` / `#51B5D0` / `#E28640` |
| VOYG-05 | Orange fluo & Lin | Fond coloré | Audacieuse | `#E9731A` / `#EFE7D4` / `#00341F` |
| VOYG-06 | Vert sapin & Aqua | Fond profond | Douce | `#123827` / `#89D4E8` / `#FFB2A2` |
| VOYG-07 | Vert bouteille & Vert nuit | Fond blanc | Solaire | `#FFFFFF` / `#002D15` / `#004A27` |
| VOYG-08 | Vanille & Jaune soleil II | Fond teinté | Solaire · audacieuse | `#EEE9BC` / `#D5C334` / `#00525F` |
| VOYG-09 | Ébène & Jaune soleil | Fond blanc | Audacieuse · audacieuse | `#FFFFFF` / `#F1C652` / `#161003` |
| VOYG-10 | Jaune soleil & Crème | Fond coloré | Solaire · audacieuse | `#E2CF00` / `#F5EED9` / `#141204` |

## VOYG-01 · Bleu pétrole & Vert émeraude

*Fond blanc · Solaire* — Blanc pour lire, vert émeraude pour marquer, terracotta pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00905A` | Vert émeraude | 28 % | bandeaux, sections alternées, pied de page | `#15120F` |
| Texte | `#001B0C` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#005562` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#DE6148` | Terracotta | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001B0C` |
| Surface | `#F0F7F3` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#476552` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert émeraude en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent terracotta sur les badges. Alternez des sections vert émeraude et blanc pour rythmer la page ; le terracotta fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 18.1:1, bouton 8.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F7F3;
  --texte: #001B0C;
  --texte-doux: #476552;
  --section: #00905A;
  --sur-section: #15120F;
  --bouton: #005562;
  --sur-bouton: #FFFFFF;
  --accent: #DE6148;
  --sur-accent: #001B0C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES VOYG-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001B0C, texte secondaire #476552. Sections alternées #00905A (texte #15120F). Cartes #F0F7F3. Boutons #005562 (texte #FFFFFF). Accent #DE6148 en petites touches (4 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## VOYG-02 · Menthe pâle & Vert palmier

*Fond teinté · Audacieuse* — Fond menthe pâle pour la lecture, aplats vert palmier pour les moments forts, abricot pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C3FBE1` | Menthe pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#007755` | Vert palmier | 25 % | bandeaux, sections alternées, pied de page | `#E9F6F0` |
| Texte | `#00140B` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#00140B` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#E9F6F0` |
| Accent | `#FFB299` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00140B` |
| Surface | `#EEFBF5` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#40594D` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : Gardez le menthe pâle comme fond général, une section sur deux en vert palmier. Le bouton ébène doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton ébène par écran.

**Lisibilité vérifiée** : texte/fond 16.5:1, bouton 17.1:1.

```css
:root {
  --fond: #C3FBE1;
  --surface: #EEFBF5;
  --texte: #00140B;
  --texte-doux: #40594D;
  --section: #007755;
  --sur-section: #E9F6F0;
  --bouton: #00140B;
  --sur-bouton: #E9F6F0;
  --accent: #FFB299;
  --sur-accent: #00140B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES VOYG-02, sans autre couleur ni dégradé. Fond #C3FBE1, texte #00140B, texte secondaire #40594D. Sections alternées #007755 (texte #E9F6F0). Cartes #EEFBF5. Boutons #00140B (texte #E9F6F0). Accent #FFB299 en petites touches (5 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.

## VOYG-03 · Vert nuit & Lagon II

*Fond profond · Douce* — Un fond vert nuit qui reste coloré, jamais noir : élégant, avec un lagon qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002410` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#65BED4` | Lagon | 20 % | bandeaux, sections alternées, pied de page | `#002410` |
| Texte | `#E3F6E8` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#814E45` | Moka | 8 % | boutons d’action, une seule couleur pour tous | `#E3F6E8` |
| Accent | `#D24433` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#1B3A27` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#92A497` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo SNACK) : titres **Shrikhand** 400, texte **DM Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Shrikhand&family=DM+Sans:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections lagon pour les témoignages ou les prix. Le bouton moka est la seule zone claire et vive. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 14.8:1, bouton 6.0:1.

```css
:root {
  --fond: #002410;
  --surface: #1B3A27;
  --texte: #E3F6E8;
  --texte-doux: #92A497;
  --section: #65BED4;
  --sur-section: #002410;
  --bouton: #814E45;
  --sur-bouton: #E3F6E8;
  --accent: #D24433;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES VOYG-03, sans autre couleur ni dégradé. Fond #002410, texte #E3F6E8, texte secondaire #92A497. Sections alternées #65BED4 (texte #002410). Cartes #1B3A27. Boutons #814E45 (texte #E3F6E8). Accent #D24433 en petites touches (5 % de l’écran). Polices Google Fonts : titres Shrikhand 400, texte DM Sans 400.

## VOYG-04 · Mandarine & Lagon

*Fond blanc · Solaire* — Un fond blanc net pour lire, et un grand aplat lagon qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#51B5D0` | Lagon | 28 % | bandeaux, sections alternées, pied de page | `#05181D` |
| Texte | `#05181D` | Pétrole nuit | 12 % | titres et paragraphes |  |
| Bouton | `#E28640` | Mandarine | 6 % | boutons d’action, une seule couleur pour tous | `#05181D` |
| Accent | `#00A062` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#05181D` |
| Surface | `#EBF9FD` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4C6167` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau lagon en haut ou au milieu de page (et en pied de page). Bouton mandarine, accent vert jade sur les badges. Alternez des sections lagon et blanc pour rythmer la page ; le vert jade fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 18.2:1, bouton 6.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EBF9FD;
  --texte: #05181D;
  --texte-doux: #4C6167;
  --section: #51B5D0;
  --sur-section: #05181D;
  --bouton: #E28640;
  --sur-bouton: #05181D;
  --accent: #00A062;
  --sur-accent: #05181D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES VOYG-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #05181D, texte secondaire #4C6167. Sections alternées #51B5D0 (texte #05181D). Cartes #EBF9FD. Boutons #E28640 (texte #05181D). Accent #00A062 en petites touches (4 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## VOYG-05 · Orange fluo & Lin

*Fond coloré · Audacieuse* — L’orange fluo occupe l’espace comme une affiche ; le turquoise vive n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E9731A` | Orange fluo | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#EFE7D4` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#000405` |
| Texte | `#000405` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#00341F` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#FCF6E8` |
| Accent | `#00EFA0` | Turquoise vive | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000405` |
| Surface | `#FFF2EC` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#222E30` | Anthracite | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : L’orange fluo en fond du haut de page, puis alternez avec des sections lin. Bouton vert sapin, et le turquoise vive une seule fois par écran. Osez le titre géant en haut de page et un seul bouton vert sapin par écran.

**Lisibilité vérifiée** : texte/fond 6.8:1, bouton 12.9:1.

```css
:root {
  --fond: #E9731A;
  --surface: #FFF2EC;
  --texte: #000405;
  --texte-doux: #222E30;
  --section: #EFE7D4;
  --sur-section: #000405;
  --bouton: #00341F;
  --sur-bouton: #FCF6E8;
  --accent: #00EFA0;
  --sur-accent: #000405;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES VOYG-05, sans autre couleur ni dégradé. Fond #E9731A, texte #000405, texte secondaire #222E30. Sections alternées #EFE7D4 (texte #000405). Cartes #FFF2EC. Boutons #00341F (texte #FCF6E8). Accent #00EFA0 en petites touches (5 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.

## VOYG-06 · Vert sapin & Aqua

*Fond profond · Douce* — Le vert sapin pose une atmosphère de soirée ; le texte nacre reste confortable et le terracotta signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#123827` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#89D4E8` | Aqua | 20 % | bandeaux, sections alternées, pied de page | `#123827` |
| Texte | `#FAF5E8` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#FFB2A2` | Rose poudré | 8 % | boutons d’action, une seule couleur pour tous | `#123827` |
| Accent | `#E0634C` | Terracotta | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#2B4C3C` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AFAA9E` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections aqua pour les témoignages ou les prix. Le bouton rose poudré est la seule zone claire et vive. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 11.9:1, bouton 7.5:1.

```css
:root {
  --fond: #123827;
  --surface: #2B4C3C;
  --texte: #FAF5E8;
  --texte-doux: #AFAA9E;
  --section: #89D4E8;
  --sur-section: #123827;
  --bouton: #FFB2A2;
  --sur-bouton: #123827;
  --accent: #E0634C;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES VOYG-06, sans autre couleur ni dégradé. Fond #123827, texte #FAF5E8, texte secondaire #AFAA9E. Sections alternées #89D4E8 (texte #123827). Cartes #2B4C3C. Boutons #FFB2A2 (texte #123827). Accent #E0634C en petites touches (5 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## VOYG-07 · Vert bouteille & Vert nuit

*Fond blanc · Solaire* — Un fond blanc net pour lire, et un grand aplat vert nuit qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#002D15` | Vert nuit | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0B180F` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#004A27` | Vert bouteille | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FE8456` | Mandarine | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0B180F` |
| Surface | `#F0F6F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#526156` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SNACK) : titres **Shrikhand** 400, texte **DM Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Shrikhand&family=DM+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert nuit en haut ou au milieu de page (et en pied de page). Bouton vert bouteille, accent mandarine sur les badges. Alternez des sections vert nuit et blanc pour rythmer la page ; le mandarine fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 18.2:1, bouton 10.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F6F1;
  --texte: #0B180F;
  --texte-doux: #526156;
  --section: #002D15;
  --sur-section: #FFFFFF;
  --bouton: #004A27;
  --sur-bouton: #FFFFFF;
  --accent: #FE8456;
  --sur-accent: #0B180F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES VOYG-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0B180F, texte secondaire #526156. Sections alternées #002D15 (texte #FFFFFF). Cartes #F0F6F1. Boutons #004A27 (texte #FFFFFF). Accent #FE8456 en petites touches (4 % de l’écran). Polices Google Fonts : titres Shrikhand 400, texte DM Sans 400.

## VOYG-08 · Vanille & Jaune soleil II

*Fond teinté · Solaire · Hors des sentiers (audacieuse)* — Le vanille donne à la page une douceur colorée : elle respire, et le jaune soleil donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#EEE9BC` | Vanille | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D5C334` | Jaune soleil | 25 % | bandeaux, sections alternées, pied de page | `#141000` |
| Texte | `#141000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#00525F` | Bleu pétrole | 7 % | boutons d’action, une seule couleur pour tous | `#F4F2DE` |
| Accent | `#CD473A` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#F7F6EB` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#56523B` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : Gardez le vanille comme fond général, une section sur deux en jaune soleil. Le bouton bleu pétrole doit être le seul élément de sa couleur. Alternez des sections jaune soleil et vanille pour rythmer la page ; le rouge vif fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 15.4:1, bouton 7.8:1.

```css
:root {
  --fond: #EEE9BC;
  --surface: #F7F6EB;
  --texte: #141000;
  --texte-doux: #56523B;
  --section: #D5C334;
  --sur-section: #141000;
  --bouton: #00525F;
  --sur-bouton: #F4F2DE;
  --accent: #CD473A;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES VOYG-08, sans autre couleur ni dégradé. Fond #EEE9BC, texte #141000, texte secondaire #56523B. Sections alternées #D5C334 (texte #141000). Cartes #F7F6EB. Boutons #00525F (texte #F4F2DE). Accent #CD473A en petites touches (5 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.

## VOYG-09 · Ébène & Jaune soleil

*Fond blanc · Audacieuse · Hors des sentiers (audacieuse)* — Blanc pour lire, jaune soleil pour marquer, brique pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F1C652` | Jaune soleil | 28 % | bandeaux, sections alternées, pied de page | `#161003` |
| Texte | `#161003` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#161003` | Ébène | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#C3443B` | Brique | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#FAF6EA` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#605947` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau jaune soleil en haut ou au milieu de page (et en pied de page). Bouton ébène, accent brique sur les badges. Osez le titre géant en haut de page et un seul bouton ébène par écran.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 18.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FAF6EA;
  --texte: #161003;
  --texte-doux: #605947;
  --section: #F1C652;
  --sur-section: #161003;
  --bouton: #161003;
  --sur-bouton: #FFFFFF;
  --accent: #C3443B;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES VOYG-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #161003, texte secondaire #605947. Sections alternées #F1C652 (texte #161003). Cartes #FAF6EA. Boutons #161003 (texte #FFFFFF). Accent #C3443B en petites touches (4 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## VOYG-10 · Jaune soleil & Crème

*Fond coloré · Solaire · Hors des sentiers (audacieuse)* — Le jaune soleil en plein écran fait toute l’identité ; l’ébène donne la force du texte et le crème structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E2CF00` | Jaune soleil | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F5EED9` | Crème | 20 % | bandeaux, sections alternées, pied de page | `#141204` |
| Texte | `#141204` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#141204` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#F5F1E4` |
| Accent | `#C94741` | Brique | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#F8F7E8` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4E4C3A` | Café | — | légendes, dates, textes secondaires |  |

**Polices** (duo SNACK) : titres **Shrikhand** 400, texte **DM Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Shrikhand&family=DM+Sans:wght@400;600&display=swap

**Comment faire** : Le jaune soleil en fond du haut de page, puis alternez avec des sections crème. Bouton ébène, et le brique une seule fois par écran. Alternez des sections crème et jaune soleil pour rythmer la page ; le brique fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 11.8:1, bouton 16.6:1.

```css
:root {
  --fond: #E2CF00;
  --surface: #F8F7E8;
  --texte: #141204;
  --texte-doux: #4E4C3A;
  --section: #F5EED9;
  --sur-section: #141204;
  --bouton: #141204;
  --sur-bouton: #F5F1E4;
  --accent: #C94741;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES VOYG-10, sans autre couleur ni dégradé. Fond #E2CF00, texte #141204, texte secondaire #4E4C3A. Sections alternées #F5EED9 (texte #141204). Cartes #F8F7E8. Boutons #141204 (texte #F5F1E4). Accent #C94741 en petites touches (5 % de l’écran). Polices Google Fonts : titres Shrikhand 400, texte DM Sans 400.
