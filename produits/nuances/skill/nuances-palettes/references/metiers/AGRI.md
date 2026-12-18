# Agriculture & agro-business (AGRI) · famille Bâtiment, industrie & mobilité

Idéal pour : coopératives, élevage, transformation agricole.

Duos de polices conseillés : ETABLI (Zilla Slab + Source Sans 3), SEVE (Fraunces + Figtree), SIGNAL (Anton + Barlow).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| AGRI-01 | Café & Moutarde | Fond blanc | Nature | `#FFFFFF` / `#BE9900` / `#4B3A00` |
| AGRI-02 | Chocolat & Vert amande | Fond profond | Solaire | `#463300` / `#CEDCC1` / `#95D338` |
| AGRI-03 | Vert palmier & Cacao | Fond blanc | Chaleureuse | `#FFFFFF` / `#332500` / `#3D5800` |
| AGRI-04 | Vert forêt & Laiton | Fond blanc | Nature | `#FFFFFF` / `#A7832B` / `#2B541A` |
| AGRI-05 | Laiton & Vert pâle | Fond coloré | Solaire | `#AB8500` / `#E3F0D9` / `#030200` |
| AGRI-06 | Vanille & Kaki | Fond teinté | Chaleureuse | `#F4E3AD` / `#957900` / `#1F1700` |
| AGRI-07 | Laiton & Lin | Fond coloré | Nature | `#AF7E00` / `#ECE2CC` / `#ECE2CC` |
| AGRI-08 | Chocolat & Vert nuit | Fond blanc | Chaleureuse · audacieuse | `#FFFFFF` / `#002C1D` / `#423200` |
| AGRI-09 | Vert amande & Rouille | Fond teinté | Nature · audacieuse | `#CEE3C4` / `#993A39` / `#224508` |
| AGRI-10 | Vert nuit & Sable IV | Fond profond | Solaire · audacieuse | `#002E1D` / `#E1D5B5` / `#FCCC00` |

## AGRI-01 · Café & Moutarde

*Fond blanc · Nature* — Blanc pour lire, moutarde pour marquer, orange brûlé pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#BE9900` | Moutarde | 28 % | bandeaux, sections alternées, pied de page | `#1A1200` |
| Texte | `#1A1200` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#4B3A00` | Café | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#E1522E` | Orange brûlé | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1A1200` |
| Surface | `#F7F4EA` | Albâtre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#645A43` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo ETABLI) : titres **Zilla Slab** 700, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@700&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau moutarde en haut ou au milieu de page (et en pied de page). Bouton café, accent orange brûlé sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 18.6:1, bouton 11.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F7F4EA;
  --texte: #1A1200;
  --texte-doux: #645A43;
  --section: #BE9900;
  --sur-section: #1A1200;
  --bouton: #4B3A00;
  --sur-bouton: #FFFFFF;
  --accent: #E1522E;
  --sur-accent: #1A1200;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGRI-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1A1200, texte secondaire #645A43. Sections alternées #BE9900 (texte #1A1200). Cartes #F7F4EA. Boutons #4B3A00 (texte #FFFFFF). Accent #E1522E en petites touches (4 % de l’écran). Polices Google Fonts : titres Zilla Slab 700, texte Source Sans 3 400.

## AGRI-02 · Chocolat & Vert amande

*Fond profond · Solaire* — Un fond chocolat qui reste coloré, jamais noir : élégant, avec un vert amande qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#463300` | Chocolat | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#CEDCC1` | Vert amande | 20 % | bandeaux, sections alternées, pied de page | `#463300` |
| Texte | `#F9F1E0` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#95D338` | Vert pomme | 8 % | boutons d’action, une seule couleur pour tous | `#463300` |
| Accent | `#FFB7A3` | Rose poudré | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#463300` |
| Surface | `#5A4820` | Café | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B2AA9A` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond chocolat partout, sections vert amande pour les témoignages ou les prix. Le bouton vert pomme est la seule zone claire et vive. Alternez des sections vert amande et chocolat pour rythmer la page ; le rose poudré fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 10.8:1, bouton 6.7:1.

```css
:root {
  --fond: #463300;
  --surface: #5A4820;
  --texte: #F9F1E0;
  --texte-doux: #B2AA9A;
  --section: #CEDCC1;
  --sur-section: #463300;
  --bouton: #95D338;
  --sur-bouton: #463300;
  --accent: #FFB7A3;
  --sur-accent: #463300;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGRI-02, sans autre couleur ni dégradé. Fond #463300, texte #F9F1E0, texte secondaire #B2AA9A. Sections alternées #CEDCC1 (texte #463300). Cartes #5A4820. Boutons #95D338 (texte #463300). Accent #FFB7A3 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## AGRI-03 · Vert palmier & Cacao

*Fond blanc · Chaleureuse* — Un fond blanc net pour lire, et un grand aplat cacao qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#332500` | Cacao | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#1C1200` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#3D5800` | Vert palmier | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFAB94` | Abricot | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1C1200` |
| Surface | `#FAF6EC` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#665A43` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau cacao en haut ou au milieu de page (et en pied de page). Bouton vert palmier, accent abricot sur les badges. Placez le cacao derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 18.5:1, bouton 8.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FAF6EC;
  --texte: #1C1200;
  --texte-doux: #665A43;
  --section: #332500;
  --sur-section: #FFFFFF;
  --bouton: #3D5800;
  --sur-bouton: #FFFFFF;
  --accent: #FFAB94;
  --sur-accent: #1C1200;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGRI-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1C1200, texte secondaire #665A43. Sections alternées #332500 (texte #FFFFFF). Cartes #FAF6EC. Boutons #3D5800 (texte #FFFFFF). Accent #FFAB94 en petites touches (4 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.

## AGRI-04 · Vert forêt & Laiton

*Fond blanc · Nature* — Blanc pour lire, laiton pour marquer, brique pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#A7832B` | Laiton | 28 % | bandeaux, sections alternées, pied de page | `#211600` |
| Texte | `#211600` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#2B541A` | Vert forêt | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#C93A39` | Brique | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#FBF5EA` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6B5E43` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo ETABLI) : titres **Zilla Slab** 700, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@700&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau laiton en haut ou au milieu de page (et en pied de page). Bouton vert forêt, accent brique sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 17.8:1, bouton 8.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF5EA;
  --texte: #211600;
  --texte-doux: #6B5E43;
  --section: #A7832B;
  --sur-section: #211600;
  --bouton: #2B541A;
  --sur-bouton: #FFFFFF;
  --accent: #C93A39;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGRI-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #211600, texte secondaire #6B5E43. Sections alternées #A7832B (texte #211600). Cartes #FBF5EA. Boutons #2B541A (texte #FFFFFF). Accent #C93A39 en petites touches (4 % de l’écran). Polices Google Fonts : titres Zilla Slab 700, texte Source Sans 3 400.

## AGRI-05 · Laiton & Vert pâle

*Fond coloré · Solaire* — Le laiton en plein écran fait toute l’identité ; l’ébène donne la force du texte et le vert pâle structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#AB8500` | Laiton | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E3F0D9` | Vert pâle | 20 % | bandeaux, sections alternées, pied de page | `#030200` |
| Texte | `#030200` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#030200` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#FCF7E1` |
| Accent | `#D34840` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#030200` |
| Surface | `#FCF6E8` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#242118` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Le laiton en fond du haut de page, puis alternez avec des sections vert pâle. Bouton ébène, et le rouge vif une seule fois par écran. Alternez des sections vert pâle et laiton pour rythmer la page ; le rouge vif fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 19.3:1.

```css
:root {
  --fond: #AB8500;
  --surface: #FCF6E8;
  --texte: #030200;
  --texte-doux: #242118;
  --section: #E3F0D9;
  --sur-section: #030200;
  --bouton: #030200;
  --sur-bouton: #FCF7E1;
  --accent: #D34840;
  --sur-accent: #030200;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGRI-05, sans autre couleur ni dégradé. Fond #AB8500, texte #030200, texte secondaire #242118. Sections alternées #E3F0D9 (texte #030200). Cartes #FCF6E8. Boutons #030200 (texte #FCF7E1). Accent #D34840 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## AGRI-06 · Vanille & Kaki

*Fond teinté · Chaleureuse* — Un fond vanille, doux mais coloré, porte un texte olive nuit très lisible ; le kaki s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F4E3AD` | Vanille | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#957900` | Kaki | 25 % | bandeaux, sections alternées, pied de page | `#15120F` |
| Texte | `#1F1700` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#1F1700` | Olive nuit | 7 % | boutons d’action, une seule couleur pour tous | `#F6F1E3` |
| Accent | `#DC5A3A` | Terracotta | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1F1700` |
| Surface | `#F9F5E7` | Crème | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#60573B` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo ETABLI) : titres **Zilla Slab** 700, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@700&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Gardez le vanille comme fond général, une section sur deux en kaki. Le bouton olive nuit doit être le seul élément de sa couleur. Placez le kaki derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 13.9:1, bouton 15.8:1.

```css
:root {
  --fond: #F4E3AD;
  --surface: #F9F5E7;
  --texte: #1F1700;
  --texte-doux: #60573B;
  --section: #957900;
  --sur-section: #15120F;
  --bouton: #1F1700;
  --sur-bouton: #F6F1E3;
  --accent: #DC5A3A;
  --sur-accent: #1F1700;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGRI-06, sans autre couleur ni dégradé. Fond #F4E3AD, texte #1F1700, texte secondaire #60573B. Sections alternées #957900 (texte #15120F). Cartes #F9F5E7. Boutons #1F1700 (texte #F6F1E3). Accent #DC5A3A en petites touches (5 % de l’écran). Polices Google Fonts : titres Zilla Slab 700, texte Source Sans 3 400.

## AGRI-07 · Laiton & Lin

*Fond coloré · Nature* — Un grand aplat laiton : la marque est reconnaissable de loin. Le lin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#AF7E00` | Laiton | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#ECE2CC` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#000000` |
| Texte | `#000000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#ECE2CC` | Lin | 7 % | boutons d’action, une seule couleur pour tous | `#000000` |
| Accent | `#D14C2D` | Orange brûlé | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000000` |
| Surface | `#FBF3E5` | Crème | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1A1A1A` | Brun nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Le laiton en fond du haut de page, puis alternez avec des sections lin. Bouton lin, et l’orange brûlé une seule fois par écran. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 5.8:1, bouton 16.3:1.

```css
:root {
  --fond: #AF7E00;
  --surface: #FBF3E5;
  --texte: #000000;
  --texte-doux: #1A1A1A;
  --section: #ECE2CC;
  --sur-section: #000000;
  --bouton: #ECE2CC;
  --sur-bouton: #000000;
  --accent: #D14C2D;
  --sur-accent: #000000;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGRI-07, sans autre couleur ni dégradé. Fond #AF7E00, texte #000000, texte secondaire #1A1A1A. Sections alternées #ECE2CC (texte #000000). Cartes #FBF3E5. Boutons #ECE2CC (texte #000000). Accent #D14C2D en petites touches (5 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.

## AGRI-08 · Chocolat & Vert nuit

*Fond blanc · Chaleureuse · Hors des sentiers (audacieuse)* — Blanc pour lire, vert nuit pour marquer, rouge vif pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#002C1D` | Vert nuit | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#10221A` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#423200` | Chocolat | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D43D21` | Rouge vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#F0F9F5` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#55695F` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert nuit en haut ou au milieu de page (et en pied de page). Bouton chocolat, accent rouge vif sur les badges. Placez le vert nuit derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 16.6:1, bouton 12.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F9F5;
  --texte: #10221A;
  --texte-doux: #55695F;
  --section: #002C1D;
  --sur-section: #FFFFFF;
  --bouton: #423200;
  --sur-bouton: #FFFFFF;
  --accent: #D43D21;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGRI-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #10221A, texte secondaire #55695F. Sections alternées #002C1D (texte #FFFFFF). Cartes #F0F9F5. Boutons #423200 (texte #FFFFFF). Accent #D43D21 en petites touches (4 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## AGRI-09 · Vert amande & Rouille

*Fond teinté · Nature · Hors des sentiers (audacieuse)* — Le vert amande donne à la page une douceur colorée : elle respire, et le rouille donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CEE3C4` | Vert amande | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#993A39` | Rouille | 25 % | bandeaux, sections alternées, pied de page | `#FFEBE9` |
| Texte | `#091603` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#224508` | Vert forêt | 7 % | boutons d’action, une seule couleur pour tous | `#FFEBE9` |
| Accent | `#E0CE00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#091603` |
| Surface | `#F4F9F2` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#46553E` | Vert forêt | — | légendes, dates, textes secondaires |  |

**Polices** (duo ETABLI) : titres **Zilla Slab** 700, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@700&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Gardez le vert amande comme fond général, une section sur deux en rouille. Le bouton vert forêt doit être le seul élément de sa couleur. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 13.7:1, bouton 9.5:1.

```css
:root {
  --fond: #CEE3C4;
  --surface: #F4F9F2;
  --texte: #091603;
  --texte-doux: #46553E;
  --section: #993A39;
  --sur-section: #FFEBE9;
  --bouton: #224508;
  --sur-bouton: #FFEBE9;
  --accent: #E0CE00;
  --sur-accent: #091603;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGRI-09, sans autre couleur ni dégradé. Fond #CEE3C4, texte #091603, texte secondaire #46553E. Sections alternées #993A39 (texte #FFEBE9). Cartes #F4F9F2. Boutons #224508 (texte #FFEBE9). Accent #E0CE00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Zilla Slab 700, texte Source Sans 3 400.

## AGRI-10 · Vert nuit & Sable IV

*Fond profond · Solaire · Hors des sentiers (audacieuse)* — Un fond vert nuit qui reste coloré, jamais noir : élégant, avec un sable qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002E1D` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E1D5B5` | Sable | 20 % | bandeaux, sections alternées, pied de page | `#002E1D` |
| Texte | `#FEF4E3` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#FCCC00` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#002E1D` |
| Accent | `#C6483C` | Brique | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#1D4231` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AEA595` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections sable pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Alternez des sections sable et vert nuit pour rythmer la page ; le brique fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 13.7:1, bouton 9.8:1.

```css
:root {
  --fond: #002E1D;
  --surface: #1D4231;
  --texte: #FEF4E3;
  --texte-doux: #AEA595;
  --section: #E1D5B5;
  --sur-section: #002E1D;
  --bouton: #FCCC00;
  --sur-bouton: #002E1D;
  --accent: #C6483C;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGRI-10, sans autre couleur ni dégradé. Fond #002E1D, texte #FEF4E3, texte secondaire #AEA595. Sections alternées #E1D5B5 (texte #002E1D). Cartes #1D4231. Boutons #FCCC00 (texte #002E1D). Accent #C6483C en petites touches (5 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.
