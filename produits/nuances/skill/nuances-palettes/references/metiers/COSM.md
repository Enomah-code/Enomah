# Cosmétiques & skincare (COSM) · famille Mode, beauté & lifestyle

Idéal pour : soins, savons, karité, cosmétique naturelle.

Duos de polices conseillés : SEVE (Fraunces + Figtree), ECRIN (Gilda Display + Mulish), BIJOU (Bodoni Moda + Jost).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| COSM-01 | Rose pâle & Chocolat | Fond coloré | Douce | `#FFC8DF` / `#473321` / `#473321` |
| COSM-02 | Lin & Mauve | Fond teinté | Premium | `#FFD9BE` / `#BA6B93` / `#512800` |
| COSM-03 | Chocolat & Vert gazon | Fond profond | Nature | `#4C2800` / `#7FAF5A` / `#FF9D86` |
| COSM-04 | Châtaigne & Prune | Fond blanc | Douce | `#FFFFFF` / `#562A48` / `#6E4600` |
| COSM-05 | Châtaigne & Lilas | Fond blanc | Premium | `#FFFFFF` / `#D78DC0` / `#6A3800` |
| COSM-06 | Mauve & Lin | Fond coloré | Nature | `#C96B97` / `#F2E3C2` / `#1D4000` |
| COSM-07 | Chocolat & Sable | Fond profond | Douce | `#523210` / `#E4D5B6` / `#A2D590` |
| COSM-08 | Prune & Vert palmier | Fond blanc | Nature · audacieuse | `#FFFFFF` / `#367500` / `#59054A` |
| COSM-09 | Bissap & Vert sapin | Fond blanc | Douce · audacieuse | `#FFFFFF` / `#234006` / `#712959` |
| COSM-10 | Rose pâle & Vert mousse | Fond teinté | Nature · audacieuse | `#EDD1DD` / `#3F790B` / `#0A1D00` |

## COSM-01 · Rose pâle & Chocolat

*Fond coloré · Douce* — Un grand aplat rose pâle : la marque est reconnaissable de loin. Le chocolat calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFC8DF` | Rose pâle | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#473321` | Chocolat | 20 % | bandeaux, sections alternées, pied de page | `#FCF3E2` |
| Texte | `#29151F` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#473321` | Chocolat | 7 % | boutons d’action, une seule couleur pour tous | `#FCF3E2` |
| Accent | `#82D485` | Pistache | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#29151F` |
| Surface | `#FFF0F6` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#68505B` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Le rose pâle en fond du haut de page, puis alternez avec des sections chocolat. Bouton chocolat, et le pistache une seule fois par écran. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 11.9:1, bouton 10.8:1.

```css
:root {
  --fond: #FFC8DF;
  --surface: #FFF0F6;
  --texte: #29151F;
  --texte-doux: #68505B;
  --section: #473321;
  --sur-section: #FCF3E2;
  --bouton: #473321;
  --sur-bouton: #FCF3E2;
  --accent: #82D485;
  --sur-accent: #29151F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COSM-01, sans autre couleur ni dégradé. Fond #FFC8DF, texte #29151F, texte secondaire #68505B. Sections alternées #473321 (texte #FCF3E2). Cartes #FFF0F6. Boutons #473321 (texte #FCF3E2). Accent #82D485 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## COSM-02 · Lin & Mauve

*Fond teinté · Premium* — Le lin donne à la page une douceur colorée : elle respire, et le mauve donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFD9BE` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#BA6B93` | Mauve | 25 % | bandeaux, sections alternées, pied de page | `#240C18` |
| Texte | `#240C18` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#512800` | Chocolat | 7 % | boutons d’action, une seule couleur pour tous | `#FFF3F8` |
| Accent | `#ACE388` | Vert lime | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#240C18` |
| Surface | `#FFF6F0` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#684A58` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en mauve. Le bouton chocolat doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 14.0:1, bouton 11.8:1.

```css
:root {
  --fond: #FFD9BE;
  --surface: #FFF6F0;
  --texte: #240C18;
  --texte-doux: #684A58;
  --section: #BA6B93;
  --sur-section: #240C18;
  --bouton: #512800;
  --sur-bouton: #FFF3F8;
  --accent: #ACE388;
  --sur-accent: #240C18;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COSM-02, sans autre couleur ni dégradé. Fond #FFD9BE, texte #240C18, texte secondaire #684A58. Sections alternées #BA6B93 (texte #240C18). Cartes #FFF6F0. Boutons #512800 (texte #FFF3F8). Accent #ACE388 en petites touches (5 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## COSM-03 · Chocolat & Vert gazon

*Fond profond · Nature* — Le chocolat pose une atmosphère de soirée ; le texte crème reste confortable et le terracotta signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#4C2800` | Chocolat | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7FAF5A` | Vert gazon | 20 % | bandeaux, sections alternées, pied de page | `#4C2800` |
| Texte | `#F6F2E5` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#FF9D86` | Saumon | 8 % | boutons d’action, une seule couleur pour tous | `#4C2800` |
| Accent | `#DE5D40` | Terracotta | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#5F3D1D` | Café | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#ADA99D` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Fond chocolat partout, sections vert gazon pour les témoignages ou les prix. Le bouton saumon est la seule zone claire et vive. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 11.6:1, bouton 6.5:1.

```css
:root {
  --fond: #4C2800;
  --surface: #5F3D1D;
  --texte: #F6F2E5;
  --texte-doux: #ADA99D;
  --section: #7FAF5A;
  --sur-section: #4C2800;
  --bouton: #FF9D86;
  --sur-bouton: #4C2800;
  --accent: #DE5D40;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COSM-03, sans autre couleur ni dégradé. Fond #4C2800, texte #F6F2E5, texte secondaire #ADA99D. Sections alternées #7FAF5A (texte #4C2800). Cartes #5F3D1D. Boutons #FF9D86 (texte #4C2800). Accent #DE5D40 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## COSM-04 · Châtaigne & Prune

*Fond blanc · Douce* — Un fond blanc net pour lire, et un grand aplat prune qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#562A48` | Prune | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#1C0F18` | Prune nuit | 12 % | titres et paragraphes |  |
| Bouton | `#6E4600` | Châtaigne | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#95D38A` | Pistache | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1C0F18` |
| Surface | `#F8F2F6` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#675661` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau prune en haut ou au milieu de page (et en pied de page). Bouton châtaigne, accent pistache sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 18.6:1, bouton 8.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F8F2F6;
  --texte: #1C0F18;
  --texte-doux: #675661;
  --section: #562A48;
  --sur-section: #FFFFFF;
  --bouton: #6E4600;
  --sur-bouton: #FFFFFF;
  --accent: #95D38A;
  --sur-accent: #1C0F18;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COSM-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1C0F18, texte secondaire #675661. Sections alternées #562A48 (texte #FFFFFF). Cartes #F8F2F6. Boutons #6E4600 (texte #FFFFFF). Accent #95D38A en petites touches (4 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## COSM-05 · Châtaigne & Lilas

*Fond blanc · Premium* — Blanc pour lire, lilas pour marquer, vert lime pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D78DC0` | Lilas | 28 % | bandeaux, sections alternées, pied de page | `#281923` |
| Texte | `#281923` | Charbon | 12 % | titres et paragraphes |  |
| Bouton | `#6A3800` | Châtaigne | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#9CDA70` | Vert lime | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#281923` |
| Surface | `#FAF4F7` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#705E6A` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau lilas en haut ou au milieu de page (et en pied de page). Bouton châtaigne, accent vert lime sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 16.8:1, bouton 9.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FAF4F7;
  --texte: #281923;
  --texte-doux: #705E6A;
  --section: #D78DC0;
  --sur-section: #281923;
  --bouton: #6A3800;
  --sur-bouton: #FFFFFF;
  --accent: #9CDA70;
  --sur-accent: #281923;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COSM-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #281923, texte secondaire #705E6A. Sections alternées #D78DC0 (texte #281923). Cartes #FAF4F7. Boutons #6A3800 (texte #FFFFFF). Accent #9CDA70 en petites touches (4 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## COSM-06 · Mauve & Lin

*Fond coloré · Nature* — Le mauve en plein écran fait toute l’identité ; l’ébène donne la force du texte et le lin structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C96B97` | Mauve | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F2E3C2` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#030000` |
| Texte | `#030000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#1D4000` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#FBF5E7` |
| Accent | `#8FCD6C` | Vert pomme | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#030000` |
| Surface | `#FFEFF6` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#2C1C1A` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Le mauve en fond du haut de page, puis alternez avec des sections lin. Bouton vert sapin, et le vert pomme une seule fois par écran. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 10.8:1.

```css
:root {
  --fond: #C96B97;
  --surface: #FFEFF6;
  --texte: #030000;
  --texte-doux: #2C1C1A;
  --section: #F2E3C2;
  --sur-section: #030000;
  --bouton: #1D4000;
  --sur-bouton: #FBF5E7;
  --accent: #8FCD6C;
  --sur-accent: #030000;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COSM-06, sans autre couleur ni dégradé. Fond #C96B97, texte #030000, texte secondaire #2C1C1A. Sections alternées #F2E3C2 (texte #030000). Cartes #FFEFF6. Boutons #1D4000 (texte #FBF5E7). Accent #8FCD6C en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## COSM-07 · Chocolat & Sable

*Fond profond · Douce* — Le chocolat profond crée une ambiance feutrée ; le pistache du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#523210` | Chocolat | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E4D5B6` | Sable | 20 % | bandeaux, sections alternées, pied de page | `#523210` |
| Texte | `#FBF2E1` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#A2D590` | Pistache | 8 % | boutons d’action, une seule couleur pour tous | `#523210` |
| Accent | `#CD3512` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FBF2E1` |
| Surface | `#65472A` | Châtaigne | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B5AC9C` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Fond chocolat partout, sections sable pour les témoignages ou les prix. Le bouton pistache est la seule zone claire et vive. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 10.4:1, bouton 6.8:1.

```css
:root {
  --fond: #523210;
  --surface: #65472A;
  --texte: #FBF2E1;
  --texte-doux: #B5AC9C;
  --section: #E4D5B6;
  --sur-section: #523210;
  --bouton: #A2D590;
  --sur-bouton: #523210;
  --accent: #CD3512;
  --sur-accent: #FBF2E1;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COSM-07, sans autre couleur ni dégradé. Fond #523210, texte #FBF2E1, texte secondaire #B5AC9C. Sections alternées #E4D5B6 (texte #523210). Cartes #65472A. Boutons #A2D590 (texte #523210). Accent #CD3512 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## COSM-08 · Prune & Vert palmier

*Fond blanc · Nature · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat vert palmier qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#367500` | Vert palmier | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#14240C` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#59054A` | Prune | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFB56C` | Abricot | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#14240C` |
| Surface | `#F2F8F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#586B50` | Vert olive | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert palmier en haut ou au milieu de page (et en pied de page). Bouton prune, accent abricot sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 16.3:1, bouton 13.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F2F8F0;
  --texte: #14240C;
  --texte-doux: #586B50;
  --section: #367500;
  --sur-section: #FFFFFF;
  --bouton: #59054A;
  --sur-bouton: #FFFFFF;
  --accent: #FFB56C;
  --sur-accent: #14240C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COSM-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #14240C, texte secondaire #586B50. Sections alternées #367500 (texte #FFFFFF). Cartes #F2F8F0. Boutons #59054A (texte #FFFFFF). Accent #FFB56C en petites touches (4 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## COSM-09 · Bissap & Vert sapin

*Fond blanc · Douce · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au vert sapin : affirmé sans être bruyant, avec un bouton bissap qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#234006` | Vert sapin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0C1B02` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#712959` | Bissap | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC183` | Pêche | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0C1B02` |
| Surface | `#F3F6F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#526446` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sapin en haut ou au milieu de page (et en pied de page). Bouton bissap, accent pêche sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 17.9:1, bouton 9.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F3F6F1;
  --texte: #0C1B02;
  --texte-doux: #526446;
  --section: #234006;
  --sur-section: #FFFFFF;
  --bouton: #712959;
  --sur-bouton: #FFFFFF;
  --accent: #FFC183;
  --sur-accent: #0C1B02;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COSM-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0C1B02, texte secondaire #526446. Sections alternées #234006 (texte #FFFFFF). Cartes #F3F6F1. Boutons #712959 (texte #FFFFFF). Accent #FFC183 en petites touches (4 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## COSM-10 · Rose pâle & Vert mousse

*Fond teinté · Nature · Hors des sentiers (audacieuse)* — Le rose pâle donne à la page une douceur colorée : elle respire, et le vert mousse donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#EDD1DD` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#3F790B` | Vert mousse | 25 % | bandeaux, sections alternées, pied de page | `#EEFBE8` |
| Texte | `#0A1D00` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#0A1D00` | Olive nuit | 7 % | boutons d’action, une seule couleur pour tous | `#EEFBE8` |
| Accent | `#FFB96D` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0A1D00` |
| Surface | `#FDF5F8` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#455B39` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en vert mousse. Le bouton olive nuit doit être le seul élément de sa couleur. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 12.4:1, bouton 16.5:1.

```css
:root {
  --fond: #EDD1DD;
  --surface: #FDF5F8;
  --texte: #0A1D00;
  --texte-doux: #455B39;
  --section: #3F790B;
  --sur-section: #EEFBE8;
  --bouton: #0A1D00;
  --sur-bouton: #EEFBE8;
  --accent: #FFB96D;
  --sur-accent: #0A1D00;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES COSM-10, sans autre couleur ni dégradé. Fond #EDD1DD, texte #0A1D00, texte secondaire #455B39. Sections alternées #3F790B (texte #EEFBE8). Cartes #FDF5F8. Boutons #0A1D00 (texte #EEFBE8). Accent #FFB96D en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.
