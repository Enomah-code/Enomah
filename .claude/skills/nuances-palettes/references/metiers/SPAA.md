# Spa, massage & soins (SPAA) · famille Santé & bien-être

Idéal pour : spas, instituts, hammams.

Duos de polices conseillés : SEVE (Fraunces + Figtree), ECRIN (Gilda Display + Mulish), VILLEGIATURE (Spectral + Karla).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| SPAA-01 | Pêche & Vert sapin | Fond coloré | Douce | `#E8C799` / `#202D03` / `#202D03` |
| SPAA-02 | Châtaigne & Olive nuit | Fond blanc | Premium | `#FFFFFF` / `#182C07` / `#724400` |
| SPAA-03 | Vert sapin & Or | Fond profond | Nature | `#203B05` / `#CB9A5A` / `#FFADE1` |
| SPAA-04 | Vert amande & Cacao | Fond coloré | Douce | `#C0E4B3` / `#3D2501` / `#622E53` |
| SPAA-05 | Bordeaux nuit & Vieux rose | Fond blanc | Premium | `#FFFFFF` / `#CC7777` / `#311616` |
| SPAA-06 | Ébène & Brique | Fond blanc | Nature | `#FFFFFF` / `#BB473C` / `#1E0907` |
| SPAA-07 | Cannelle & Vert palmier II | Fond blanc | Douce | `#FFFFFF` / `#006839` / `#7A4700` |
| SPAA-08 | Rose pâle & Framboise | Fond teinté | Premium · audacieuse | `#EED5DD` / `#AE4775` / `#3E5400` |
| SPAA-09 | Aubergine & Vert sauge | Fond profond | Douce · audacieuse | `#461733` / `#82AE66` / `#FFCA7F` |
| SPAA-10 | Rose pâle & Vieux rose | Fond teinté | Douce · audacieuse | `#F5D1DC` / `#D47E9D` / `#0C1605` |

## SPAA-01 · Pêche & Vert sapin

*Fond coloré · Douce* — Le pêche occupe l’espace comme une affiche ; le rouge vif n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E8C799` | Pêche | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#202D03` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#FBF3E9` |
| Texte | `#1C2213` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#202D03` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#FBF3E9` |
| Accent | `#D0353D` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#FFF6EB` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4F5645` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Le pêche en fond du haut de page, puis alternez avec des sections vert sapin. Bouton vert sapin, et le rouge vif une seule fois par écran. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 10.1:1, bouton 13.3:1.

```css
:root {
  --fond: #E8C799;
  --surface: #FFF6EB;
  --texte: #1C2213;
  --texte-doux: #4F5645;
  --section: #202D03;
  --sur-section: #FBF3E9;
  --bouton: #202D03;
  --sur-bouton: #FBF3E9;
  --accent: #D0353D;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SPAA-01, sans autre couleur ni dégradé. Fond #E8C799, texte #1C2213, texte secondaire #4F5645. Sections alternées #202D03 (texte #FBF3E9). Cartes #FFF6EB. Boutons #202D03 (texte #FBF3E9). Accent #D0353D en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## SPAA-02 · Châtaigne & Olive nuit

*Fond blanc · Premium* — Un fond blanc net pour lire, et un grand aplat olive nuit qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#182C07` | Olive nuit | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0C1506` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#724400` | Châtaigne | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F692D6` | Rose bonbon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0C1506` |
| Surface | `#F0F6EC` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#535E4C` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau olive nuit en haut ou au milieu de page (et en pied de page). Bouton châtaigne, accent rose bonbon sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 18.7:1, bouton 8.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F6EC;
  --texte: #0C1506;
  --texte-doux: #535E4C;
  --section: #182C07;
  --sur-section: #FFFFFF;
  --bouton: #724400;
  --sur-bouton: #FFFFFF;
  --accent: #F692D6;
  --sur-accent: #0C1506;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SPAA-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0C1506, texte secondaire #535E4C. Sections alternées #182C07 (texte #FFFFFF). Cartes #F0F6EC. Boutons #724400 (texte #FFFFFF). Accent #F692D6 en petites touches (4 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## SPAA-03 · Vert sapin & Or

*Fond profond · Nature* — Le vert sapin profond crée une ambiance feutrée ; le rose bonbon du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#203B05` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#CB9A5A` | Or | 20 % | bandeaux, sections alternées, pied de page | `#203B05` |
| Texte | `#EAF5E4` | Vert pâle | 12 % | titres et paragraphes |  |
| Bouton | `#FFADE1` | Rose bonbon | 8 % | boutons d’action, une seule couleur pour tous | `#203B05` |
| Accent | `#C25CA1` | Orchidée | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#395326` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A2AD9D` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections or pour les témoignages ou les prix. Le bouton rose bonbon est la seule zone claire et vive. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 11.1:1, bouton 7.3:1.

```css
:root {
  --fond: #203B05;
  --surface: #395326;
  --texte: #EAF5E4;
  --texte-doux: #A2AD9D;
  --section: #CB9A5A;
  --sur-section: #203B05;
  --bouton: #FFADE1;
  --sur-bouton: #203B05;
  --accent: #C25CA1;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SPAA-03, sans autre couleur ni dégradé. Fond #203B05, texte #EAF5E4, texte secondaire #A2AD9D. Sections alternées #CB9A5A (texte #203B05). Cartes #395326. Boutons #FFADE1 (texte #203B05). Accent #C25CA1 en petites touches (5 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## SPAA-04 · Vert amande & Cacao

*Fond coloré · Douce* — Le vert amande en plein écran fait toute l’identité ; l’olive nuit donne la force du texte et le cacao structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C0E4B3` | Vert amande | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#3D2501` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#F7F2DC` |
| Texte | `#0B1807` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#622E53` | Prune | 7 % | boutons d’action, une seule couleur pour tous | `#F7F2DC` |
| Accent | `#F4A0D9` | Rose bonbon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0B1807` |
| Surface | `#F1FAEE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#465641` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Le vert amande en fond du haut de page, puis alternez avec des sections cacao. Bouton prune, et le rose bonbon une seule fois par écran. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 13.1:1, bouton 9.2:1.

```css
:root {
  --fond: #C0E4B3;
  --surface: #F1FAEE;
  --texte: #0B1807;
  --texte-doux: #465641;
  --section: #3D2501;
  --sur-section: #F7F2DC;
  --bouton: #622E53;
  --sur-bouton: #F7F2DC;
  --accent: #F4A0D9;
  --sur-accent: #0B1807;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SPAA-04, sans autre couleur ni dégradé. Fond #C0E4B3, texte #0B1807, texte secondaire #465641. Sections alternées #3D2501 (texte #F7F2DC). Cartes #F1FAEE. Boutons #622E53 (texte #F7F2DC). Accent #F4A0D9 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## SPAA-05 · Bordeaux nuit & Vieux rose

*Fond blanc · Premium* — Blanc pour lire, vieux rose pour marquer, vert menthe vif pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#CC7777` | Vieux rose | 28 % | bandeaux, sections alternées, pied de page | `#311616` |
| Texte | `#311616` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#311616` | Bordeaux nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#7ADB99` | Vert menthe vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#311616` |
| Surface | `#FEF0EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#7C5B5A` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vieux rose en haut ou au milieu de page (et en pied de page). Bouton bordeaux nuit, accent vert menthe vif sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 16.7:1, bouton 16.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF0EF;
  --texte: #311616;
  --texte-doux: #7C5B5A;
  --section: #CC7777;
  --sur-section: #311616;
  --bouton: #311616;
  --sur-bouton: #FFFFFF;
  --accent: #7ADB99;
  --sur-accent: #311616;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SPAA-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #311616, texte secondaire #7C5B5A. Sections alternées #CC7777 (texte #311616). Cartes #FEF0EF. Boutons #311616 (texte #FFFFFF). Accent #7ADB99 en petites touches (4 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## SPAA-06 · Ébène & Brique

*Fond blanc · Nature* — Blanc pour lire, brique pour marquer, vert jade pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#BB473C` | Brique | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#1E0907` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#1E0907` | Ébène | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#00A069` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1E0907` |
| Surface | `#FFF2F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6C514D` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau brique en haut ou au milieu de page (et en pied de page). Bouton ébène, accent vert jade sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 19.1:1, bouton 19.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF2F0;
  --texte: #1E0907;
  --texte-doux: #6C514D;
  --section: #BB473C;
  --sur-section: #FFFFFF;
  --bouton: #1E0907;
  --sur-bouton: #FFFFFF;
  --accent: #00A069;
  --sur-accent: #1E0907;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SPAA-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1E0907, texte secondaire #6C514D. Sections alternées #BB473C (texte #FFFFFF). Cartes #FFF2F0. Boutons #1E0907 (texte #FFFFFF). Accent #00A069 en petites touches (4 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## SPAA-07 · Cannelle & Vert palmier II

*Fond blanc · Douce* — Un fond blanc net pour lire, et un grand aplat vert palmier qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#006839` | Vert palmier | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#15251B` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#7A4700` | Cannelle | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FF8D6F` | Saumon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15251B` |
| Surface | `#F1F8F3` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#596B5F` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert palmier en haut ou au milieu de page (et en pied de page). Bouton cannelle, accent saumon sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 16.0:1, bouton 7.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F1F8F3;
  --texte: #15251B;
  --texte-doux: #596B5F;
  --section: #006839;
  --sur-section: #FFFFFF;
  --bouton: #7A4700;
  --sur-bouton: #FFFFFF;
  --accent: #FF8D6F;
  --sur-accent: #15251B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SPAA-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #15251B, texte secondaire #596B5F. Sections alternées #006839 (texte #FFFFFF). Cartes #F1F8F3. Boutons #7A4700 (texte #FFFFFF). Accent #FF8D6F en petites touches (4 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## SPAA-08 · Rose pâle & Framboise

*Fond teinté · Premium · Hors des sentiers (audacieuse)* — Fond rose pâle pour la lecture, aplats framboise pour les moments forts, abricot pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#EED5DD` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#AE4775` | Framboise | 25 % | bandeaux, sections alternées, pied de page | `#F6F0E6` |
| Texte | `#250A16` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#3E5400` | Vert forêt | 7 % | boutons d’action, une seule couleur pour tous | `#F6F0E6` |
| Accent | `#FFB86A` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#250A16` |
| Surface | `#F9F3F5` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#684754` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo ECRIN) : titres **Gilda Display** 400, texte **Mulish** 400. Lien : https://fonts.googleapis.com/css2?family=Gilda+Display&family=Mulish:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en framboise. Le bouton vert forêt doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 13.4:1, bouton 7.5:1.

```css
:root {
  --fond: #EED5DD;
  --surface: #F9F3F5;
  --texte: #250A16;
  --texte-doux: #684754;
  --section: #AE4775;
  --sur-section: #F6F0E6;
  --bouton: #3E5400;
  --sur-bouton: #F6F0E6;
  --accent: #FFB86A;
  --sur-accent: #250A16;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SPAA-08, sans autre couleur ni dégradé. Fond #EED5DD, texte #250A16, texte secondaire #684754. Sections alternées #AE4775 (texte #F6F0E6). Cartes #F9F3F5. Boutons #3E5400 (texte #F6F0E6). Accent #FFB86A en petites touches (5 % de l’écran). Polices Google Fonts : titres Gilda Display 400, texte Mulish 400.

## SPAA-09 · Aubergine & Vert sauge

*Fond profond · Douce · Hors des sentiers (audacieuse)* — L’aubergine profond crée une ambiance feutrée ; le pêche du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#461733` | Aubergine | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#82AE66` | Vert sauge | 20 % | bandeaux, sections alternées, pied de page | `#461733` |
| Texte | `#FFEDF6` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#FFCA7F` | Pêche | 8 % | boutons d’action, une seule couleur pour tous | `#461733` |
| Accent | `#FFC166` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#461733` |
| Surface | `#5B2F48` | Prune | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B2A1AA` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond aubergine partout, sections vert sauge pour les témoignages ou les prix. Le bouton pêche est la seule zone claire et vive. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 13.1:1, bouton 9.8:1.

```css
:root {
  --fond: #461733;
  --surface: #5B2F48;
  --texte: #FFEDF6;
  --texte-doux: #B2A1AA;
  --section: #82AE66;
  --sur-section: #461733;
  --bouton: #FFCA7F;
  --sur-bouton: #461733;
  --accent: #FFC166;
  --sur-accent: #461733;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SPAA-09, sans autre couleur ni dégradé. Fond #461733, texte #FFEDF6, texte secondaire #B2A1AA. Sections alternées #82AE66 (texte #461733). Cartes #5B2F48. Boutons #FFCA7F (texte #461733). Accent #FFC166 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## SPAA-10 · Rose pâle & Vieux rose

*Fond teinté · Douce · Hors des sentiers (audacieuse)* — Fond rose pâle pour la lecture, aplats vieux rose pour les moments forts, jaune soleil pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F5D1DC` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D47E9D` | Vieux rose | 25 % | bandeaux, sections alternées, pied de page | `#0C1605` |
| Texte | `#0C1605` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#0C1605` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#FFF3F7` |
| Accent | `#FFBB4A` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0C1605` |
| Surface | `#FDF3F6` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#495540` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en vieux rose. Le bouton ébène doit être le seul élément de sa couleur. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 13.3:1, bouton 17.1:1.

```css
:root {
  --fond: #F5D1DC;
  --surface: #FDF3F6;
  --texte: #0C1605;
  --texte-doux: #495540;
  --section: #D47E9D;
  --sur-section: #0C1605;
  --bouton: #0C1605;
  --sur-bouton: #FFF3F7;
  --accent: #FFBB4A;
  --sur-accent: #0C1605;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SPAA-10, sans autre couleur ni dégradé. Fond #F5D1DC, texte #0C1605, texte secondaire #495540. Sections alternées #D47E9D (texte #0C1605). Cartes #FDF3F6. Boutons #0C1605 (texte #FFF3F7). Accent #FFBB4A en petites touches (5 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.
