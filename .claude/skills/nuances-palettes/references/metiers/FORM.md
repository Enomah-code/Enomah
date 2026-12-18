# Formation en ligne (FORM) · famille Éducation & formation

Idéal pour : e-learning, infoproduits, académies.

Duos de polices conseillés : RECREE (Bricolage Grotesque + Bricolage Grotesque), QUOTIDIEN (Schibsted Grotesk + Schibsted Grotesk), STUDIO (Chivo + Chivo Mono).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| FORM-01 | Ébène & Mandarine | Fond blanc | Audacieuse | `#FFFFFF` / `#FB7E2D` / `#1C0D06` |
| FORM-02 | Mandarine & Bleu indigo | Fond blanc | Chaleureuse | `#FFFFFF` / `#004E95` / `#EB8851` |
| FORM-03 | Sable & Ocre | Fond teinté | Tech | `#F6D4B8` / `#D8862F` / `#094F9E` |
| FORM-04 | Mandarine & Vert sapin | Fond blanc | Audacieuse | `#FFFFFF` / `#003C38` / `#EB8851` |
| FORM-05 | Lin & Sarcelle | Fond teinté | Chaleureuse | `#FAE1CD` / `#00746A` / `#190E05` |
| FORM-06 | Mandarine & Vert jade | Fond blanc | Tech | `#FFFFFF` / `#1A948B` / `#ED8B51` |
| FORM-07 | Pêche & Vert jade | Fond teinté | Audacieuse | `#FCD3B2` / `#00928F` / `#004E4C` |
| FORM-08 | Terracotta & Vert sapin | Fond coloré | Chaleureuse · audacieuse | `#D06F5B` / `#003F3B` / `#F1C854` |
| FORM-09 | Vert nuit & Rose pâle | Fond profond | Chaleureuse · audacieuse | `#002417` / `#FADAD7` / `#8C4641` |
| FORM-10 | Bleu ciel & Vert sapin III | Fond coloré | Tech · audacieuse | `#61B8FF` / `#003F49` / `#003F49` |

## FORM-01 · Ébène & Mandarine

*Fond blanc · Audacieuse* — Le blanc laisse toute la place au mandarine : affirmé sans être bruyant, avec un bouton ébène qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FB7E2D` | Mandarine | 28 % | bandeaux, sections alternées, pied de page | `#1C0D06` |
| Texte | `#1C0D06` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#1C0D06` | Ébène | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F0CD1A` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1C0D06` |
| Surface | `#FBF2ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#68554C` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau mandarine en haut ou au milieu de page (et en pied de page). Bouton ébène, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton ébène par écran.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 18.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF2ED;
  --texte: #1C0D06;
  --texte-doux: #68554C;
  --section: #FB7E2D;
  --sur-section: #1C0D06;
  --bouton: #1C0D06;
  --sur-bouton: #FFFFFF;
  --accent: #F0CD1A;
  --sur-accent: #1C0D06;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FORM-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1C0D06, texte secondaire #68554C. Sections alternées #FB7E2D (texte #1C0D06). Cartes #FBF2ED. Boutons #1C0D06 (texte #FFFFFF). Accent #F0CD1A en petites touches (4 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## FORM-02 · Mandarine & Bleu indigo

*Fond blanc · Chaleureuse* — Un fond blanc net pour lire, et un grand aplat bleu indigo qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#004E95` | Bleu indigo | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#07192E` | Encre | 12 % | titres et paragraphes |  |
| Bouton | `#EB8851` | Mandarine | 6 % | boutons d’action, une seule couleur pour tous | `#07192E` |
| Accent | `#F5CC00` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#07192E` |
| Surface | `#EFF6FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4D617B` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu indigo en haut ou au milieu de page (et en pied de page). Bouton mandarine, accent jaune soleil sur les badges. Placez le bleu indigo derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 17.7:1, bouton 6.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF6FF;
  --texte: #07192E;
  --texte-doux: #4D617B;
  --section: #004E95;
  --sur-section: #FFFFFF;
  --bouton: #EB8851;
  --sur-bouton: #07192E;
  --accent: #F5CC00;
  --sur-accent: #07192E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FORM-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #07192E, texte secondaire #4D617B. Sections alternées #004E95 (texte #FFFFFF). Cartes #EFF6FF. Boutons #EB8851 (texte #07192E). Accent #F5CC00 en petites touches (4 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).

## FORM-03 · Sable & Ocre

*Fond teinté · Tech* — Fond sable pour la lecture, aplats ocre pour les moments forts, jaune soleil pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F6D4B8` | Sable | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D8862F` | Ocre | 25 % | bandeaux, sections alternées, pied de page | `#081930` |
| Texte | `#081930` | Encre | 13 % | titres et paragraphes |  |
| Bouton | `#094F9E` | Bleu roi | 7 % | boutons d’action, une seule couleur pour tous | `#FFF1E6` |
| Accent | `#E0C50C` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#081930` |
| Surface | `#FEF5EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#435772` | Bleu denim | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Gardez le sable comme fond général, une section sur deux en ocre. Le bouton bleu roi doit être le seul élément de sa couleur. Utilisez le jaune soleil pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 12.6:1, bouton 7.2:1.

```css
:root {
  --fond: #F6D4B8;
  --surface: #FEF5EE;
  --texte: #081930;
  --texte-doux: #435772;
  --section: #D8862F;
  --sur-section: #081930;
  --bouton: #094F9E;
  --sur-bouton: #FFF1E6;
  --accent: #E0C50C;
  --sur-accent: #081930;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FORM-03, sans autre couleur ni dégradé. Fond #F6D4B8, texte #081930, texte secondaire #435772. Sections alternées #D8862F (texte #081930). Cartes #FEF5EE. Boutons #094F9E (texte #FFF1E6). Accent #E0C50C en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## FORM-04 · Mandarine & Vert sapin

*Fond blanc · Audacieuse* — Blanc pour lire, vert sapin pour marquer, hibiscus pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003C38` | Vert sapin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0A2422` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#EB8851` | Mandarine | 6 % | boutons d’action, une seule couleur pour tous | `#0A2422` |
| Accent | `#D03E50` | Hibiscus | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#EEF6F5` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#506B68` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sapin en haut ou au milieu de page (et en pied de page). Bouton mandarine, accent hibiscus sur les badges. Osez le titre géant en haut de page et un seul bouton mandarine par écran.

**Lisibilité vérifiée** : texte/fond 16.3:1, bouton 6.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF6F5;
  --texte: #0A2422;
  --texte-doux: #506B68;
  --section: #003C38;
  --sur-section: #FFFFFF;
  --bouton: #EB8851;
  --sur-bouton: #0A2422;
  --accent: #D03E50;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FORM-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0A2422, texte secondaire #506B68. Sections alternées #003C38 (texte #FFFFFF). Cartes #EEF6F5. Boutons #EB8851 (texte #0A2422). Accent #D03E50 en petites touches (4 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## FORM-05 · Lin & Sarcelle

*Fond teinté · Chaleureuse* — Un fond lin, doux mais coloré, porte un texte ébène très lisible ; le sarcelle s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FAE1CD` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00746A` | Sarcelle | 25 % | bandeaux, sections alternées, pied de page | `#E9F8F5` |
| Texte | `#190E05` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#190E05` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#E9F8F5` |
| Accent | `#D2343D` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#FDF7F2` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5D4F43` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en sarcelle. Le bouton ébène doit être le seul élément de sa couleur. Placez le sarcelle derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 15.1:1, bouton 17.4:1.

```css
:root {
  --fond: #FAE1CD;
  --surface: #FDF7F2;
  --texte: #190E05;
  --texte-doux: #5D4F43;
  --section: #00746A;
  --sur-section: #E9F8F5;
  --bouton: #190E05;
  --sur-bouton: #E9F8F5;
  --accent: #D2343D;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FORM-05, sans autre couleur ni dégradé. Fond #FAE1CD, texte #190E05, texte secondaire #5D4F43. Sections alternées #00746A (texte #E9F8F5). Cartes #FDF7F2. Boutons #190E05 (texte #E9F8F5). Accent #D2343D en petites touches (5 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).

## FORM-06 · Mandarine & Vert jade

*Fond blanc · Tech* — Un fond blanc net pour lire, et un grand aplat vert jade qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#1A948B` | Vert jade | 28 % | bandeaux, sections alternées, pied de page | `#001513` |
| Texte | `#001513` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#ED8B51` | Mandarine | 6 % | boutons d’action, une seule couleur pour tous | `#001513` |
| Accent | `#C5414D` | Hibiscus | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#ECF8F6` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#465F5C` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert jade en haut ou au milieu de page (et en pied de page). Bouton mandarine, accent hibiscus sur les badges. Utilisez le hibiscus pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 18.8:1, bouton 7.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #ECF8F6;
  --texte: #001513;
  --texte-doux: #465F5C;
  --section: #1A948B;
  --sur-section: #001513;
  --bouton: #ED8B51;
  --sur-bouton: #001513;
  --accent: #C5414D;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FORM-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001513, texte secondaire #465F5C. Sections alternées #1A948B (texte #001513). Cartes #ECF8F6. Boutons #ED8B51 (texte #001513). Accent #C5414D en petites touches (4 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## FORM-07 · Pêche & Vert jade

*Fond teinté · Audacieuse* — Un fond pêche, doux mais coloré, porte un texte ébène très lisible ; le vert jade s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FCD3B2` | Pêche | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00928F` | Vert jade | 25 % | bandeaux, sections alternées, pied de page | `#1D0B00` |
| Texte | `#1D0B00` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#004E4C` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#E3F6F5` |
| Accent | `#C74042` | Brique | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#FFF6EF` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#604938` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Gardez le pêche comme fond général, une section sur deux en vert jade. Le bouton vert bouteille doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton vert bouteille par écran.

**Lisibilité vérifiée** : texte/fond 13.7:1, bouton 8.6:1.

```css
:root {
  --fond: #FCD3B2;
  --surface: #FFF6EF;
  --texte: #1D0B00;
  --texte-doux: #604938;
  --section: #00928F;
  --sur-section: #1D0B00;
  --bouton: #004E4C;
  --sur-bouton: #E3F6F5;
  --accent: #C74042;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FORM-07, sans autre couleur ni dégradé. Fond #FCD3B2, texte #1D0B00, texte secondaire #604938. Sections alternées #00928F (texte #1D0B00). Cartes #FFF6EF. Boutons #004E4C (texte #E3F6F5). Accent #C74042 en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## FORM-08 · Terracotta & Vert sapin

*Fond coloré · Chaleureuse · Hors des sentiers (audacieuse)* — Un grand aplat terracotta : la marque est reconnaissable de loin. Le vert sapin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#D06F5B` | Terracotta | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003F3B` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#FFF0DF` |
| Texte | `#000303` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#F1C854` | Jaune soleil | 7 % | boutons d’action, une seule couleur pour tous | `#000303` |
| Accent | `#FEC900` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000303` |
| Surface | `#FFF5F2` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#182222` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Le terracotta en fond du haut de page, puis alternez avec des sections vert sapin. Bouton jaune soleil, et le jaune soleil une seule fois par écran. Placez le vert sapin derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 12.9:1.

```css
:root {
  --fond: #D06F5B;
  --surface: #FFF5F2;
  --texte: #000303;
  --texte-doux: #182222;
  --section: #003F3B;
  --sur-section: #FFF0DF;
  --bouton: #F1C854;
  --sur-bouton: #000303;
  --accent: #FEC900;
  --sur-accent: #000303;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FORM-08, sans autre couleur ni dégradé. Fond #D06F5B, texte #000303, texte secondaire #182222. Sections alternées #003F3B (texte #FFF0DF). Cartes #FFF5F2. Boutons #F1C854 (texte #000303). Accent #FEC900 en petites touches (5 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).

## FORM-09 · Vert nuit & Rose pâle

*Fond profond · Chaleureuse · Hors des sentiers (audacieuse)* — Le vert nuit profond crée une ambiance feutrée ; le cannelle du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002417` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FADAD7` | Rose pâle | 20 % | bandeaux, sections alternées, pied de page | `#002417` |
| Texte | `#FDF5E1` | Jaune pâle | 12 % | titres et paragraphes |  |
| Bouton | `#8C4641` | Cannelle | 8 % | boutons d’action, une seule couleur pour tous | `#FDF5E1` |
| Accent | `#E7D000` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002417` |
| Surface | `#19372B` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A9A28F` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Fond vert nuit partout, sections rose pâle pour les témoignages ou les prix. Le bouton cannelle est la seule zone claire et vive. Placez le rose pâle derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 15.3:1, bouton 6.3:1.

```css
:root {
  --fond: #002417;
  --surface: #19372B;
  --texte: #FDF5E1;
  --texte-doux: #A9A28F;
  --section: #FADAD7;
  --sur-section: #002417;
  --bouton: #8C4641;
  --sur-bouton: #FDF5E1;
  --accent: #E7D000;
  --sur-accent: #002417;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FORM-09, sans autre couleur ni dégradé. Fond #002417, texte #FDF5E1, texte secondaire #A9A28F. Sections alternées #FADAD7 (texte #002417). Cartes #19372B. Boutons #8C4641 (texte #FDF5E1). Accent #E7D000 en petites touches (5 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## FORM-10 · Bleu ciel & Vert sapin III

*Fond coloré · Tech · Hors des sentiers (audacieuse)* — Un grand aplat bleu ciel : la marque est reconnaissable de loin. Le vert sapin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#61B8FF` | Bleu ciel | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003F49` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#FAF1DC` |
| Texte | `#061F32` | Encre | 13 % | titres et paragraphes |  |
| Bouton | `#003F49` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#FAF1DC` |
| Accent | `#FFBCA6` | Pêche | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#061F32` |
| Surface | `#EDF6FF` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#2B4459` | Anthracite | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Le bleu ciel en fond du haut de page, puis alternez avec des sections vert sapin. Bouton vert sapin, et le pêche une seule fois par écran. Utilisez le pêche pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 7.8:1, bouton 10.3:1.

```css
:root {
  --fond: #61B8FF;
  --surface: #EDF6FF;
  --texte: #061F32;
  --texte-doux: #2B4459;
  --section: #003F49;
  --sur-section: #FAF1DC;
  --bouton: #003F49;
  --sur-bouton: #FAF1DC;
  --accent: #FFBCA6;
  --sur-accent: #061F32;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FORM-10, sans autre couleur ni dégradé. Fond #61B8FF, texte #061F32, texte secondaire #2B4459. Sections alternées #003F49 (texte #FAF1DC). Cartes #EDF6FF. Boutons #003F49 (texte #FAF1DC). Accent #FFBCA6 en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.
