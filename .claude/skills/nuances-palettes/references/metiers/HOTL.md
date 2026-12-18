# Hôtel & résidence (HOTL) · famille Tourisme, culture & événementiel

Idéal pour : hôtels, résidences meublées, Airbnb.

Duos de polices conseillés : VILLEGIATURE (Spectral + Karla), BIJOU (Bodoni Moda + Jost), FACADE (Darker Grotesque + Hanken Grotesk).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| HOTL-01 | Tabac & Vert émeraude | Fond blanc | Premium | `#FFFFFF` / `#259666` / `#704A00` |
| HOTL-02 | Bleu glacier & Bronze | Fond teinté | Douce | `#BEEAEE` / `#9E670D` / `#1F1204` |
| HOTL-03 | Chocolat & Sarcelle | Fond blanc | Chaleureuse | `#FFFFFF` / `#007F82` / `#533300` |
| HOTL-04 | Vert sapin & Caramel | Fond blanc | Premium | `#FFFFFF` / `#B47200` / `#004443` |
| HOTL-05 | Vert sapin & Chocolat II | Fond blanc | Douce | `#FFFFFF` / `#493300` / `#003E44` |
| HOTL-06 | Turquoise vive & Pêche pâle | Fond coloré | Chaleureuse | `#43E4A8` / `#F5EBDE` / `#620C00` |
| HOTL-07 | Cacao & Bleu glacier | Fond profond | Premium | `#412800` / `#C4F1F6` / `#FFB8A6` |
| HOTL-08 | Pêche & Olive nuit | Fond coloré | Douce · audacieuse | `#FFCBCC` / `#2D2007` / `#2D2007` |
| HOTL-09 | Lin & Grenat | Fond teinté | Chaleureuse · audacieuse | `#FEE0BF` / `#9F2C4D` / `#690229` |
| HOTL-10 | Bordeaux nuit & Or | Fond profond | Douce · audacieuse | `#380512` / `#CDA867` / `#EAC992` |

## HOTL-01 · Tabac & Vert émeraude

*Fond blanc · Premium* — Blanc pour lire, vert émeraude pour marquer, saumon pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#259666` | Vert émeraude | 28 % | bandeaux, sections alternées, pied de page | `#00150A` |
| Texte | `#00150A` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#704A00` | Tabac | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FF9C7E` | Saumon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00150A` |
| Surface | `#EDF8F1` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#466051` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert émeraude en haut ou au milieu de page (et en pied de page). Bouton tabac, accent saumon sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 7.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EDF8F1;
  --texte: #00150A;
  --texte-doux: #466051;
  --section: #259666;
  --sur-section: #00150A;
  --bouton: #704A00;
  --sur-bouton: #FFFFFF;
  --accent: #FF9C7E;
  --sur-accent: #00150A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES HOTL-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #00150A, texte secondaire #466051. Sections alternées #259666 (texte #00150A). Cartes #EDF8F1. Boutons #704A00 (texte #FFFFFF). Accent #FF9C7E en petites touches (4 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## HOTL-02 · Bleu glacier & Bronze

*Fond teinté · Douce* — Fond bleu glacier pour la lecture, aplats bronze pour les moments forts, abricot pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#BEEAEE` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#9E670D` | Bronze | 25 % | bandeaux, sections alternées, pied de page | `#FFFDF8` |
| Texte | `#1F1204` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#1F1204` | Brun nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FDF5EB` |
| Accent | `#FFAE98` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1F1204` |
| Surface | `#EFFAFB` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#615140` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en bronze. Le bouton brun nuit doit être le seul élément de sa couleur. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 14.1:1, bouton 17.0:1.

```css
:root {
  --fond: #BEEAEE;
  --surface: #EFFAFB;
  --texte: #1F1204;
  --texte-doux: #615140;
  --section: #9E670D;
  --sur-section: #FFFDF8;
  --bouton: #1F1204;
  --sur-bouton: #FDF5EB;
  --accent: #FFAE98;
  --sur-accent: #1F1204;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES HOTL-02, sans autre couleur ni dégradé. Fond #BEEAEE, texte #1F1204, texte secondaire #615140. Sections alternées #9E670D (texte #FFFDF8). Cartes #EFFAFB. Boutons #1F1204 (texte #FDF5EB). Accent #FFAE98 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## HOTL-03 · Chocolat & Sarcelle

*Fond blanc · Chaleureuse* — Blanc pour lire, sarcelle pour marquer, vert jade pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#007F82` | Sarcelle | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#002021` | Pétrole nuit | 12 % | titres et paragraphes |  |
| Bouton | `#533300` | Chocolat | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#009D75` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002021` |
| Surface | `#EFF7F7` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#486869` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau sarcelle en haut ou au milieu de page (et en pied de page). Bouton chocolat, accent vert jade sur les badges. Placez le sarcelle derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 17.1:1, bouton 11.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF7F7;
  --texte: #002021;
  --texte-doux: #486869;
  --section: #007F82;
  --sur-section: #FFFFFF;
  --bouton: #533300;
  --sur-bouton: #FFFFFF;
  --accent: #009D75;
  --sur-accent: #002021;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES HOTL-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #002021, texte secondaire #486869. Sections alternées #007F82 (texte #FFFFFF). Cartes #EFF7F7. Boutons #533300 (texte #FFFFFF). Accent #009D75 en petites touches (4 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## HOTL-04 · Vert sapin & Caramel

*Fond blanc · Premium* — Le blanc laisse toute la place au caramel : affirmé sans être bruyant, avec un bouton vert sapin qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#B47200` | Caramel | 28 % | bandeaux, sections alternées, pied de page | `#1A0E02` |
| Texte | `#1A0E02` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#004443` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFBFAD` | Pêche | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1A0E02` |
| Surface | `#F8F3ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#665646` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau caramel en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent pêche sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 19.0:1, bouton 11.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F8F3ED;
  --texte: #1A0E02;
  --texte-doux: #665646;
  --section: #B47200;
  --sur-section: #1A0E02;
  --bouton: #004443;
  --sur-bouton: #FFFFFF;
  --accent: #FFBFAD;
  --sur-accent: #1A0E02;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES HOTL-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1A0E02, texte secondaire #665646. Sections alternées #B47200 (texte #1A0E02). Cartes #F8F3ED. Boutons #004443 (texte #FFFFFF). Accent #FFBFAD en petites touches (4 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## HOTL-05 · Vert sapin & Chocolat II

*Fond blanc · Douce* — Un fond blanc net pour lire, et un grand aplat chocolat qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#493300` | Chocolat | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#221909` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#003E44` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FF8863` | Mandarine | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#221909` |
| Surface | `#FBF6ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6A604E` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau chocolat en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent mandarine sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 17.3:1, bouton 11.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF6ED;
  --texte: #221909;
  --texte-doux: #6A604E;
  --section: #493300;
  --sur-section: #FFFFFF;
  --bouton: #003E44;
  --sur-bouton: #FFFFFF;
  --accent: #FF8863;
  --sur-accent: #221909;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES HOTL-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #221909, texte secondaire #6A604E. Sections alternées #493300 (texte #FFFFFF). Cartes #FBF6ED. Boutons #003E44 (texte #FFFFFF). Accent #FF8863 en petites touches (4 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## HOTL-06 · Turquoise vive & Pêche pâle

*Fond coloré · Chaleureuse* — Un grand aplat turquoise vive : la marque est reconnaissable de loin. Le pêche pâle calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#43E4A8` | Turquoise vive | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F5EBDE` | Pêche pâle | 20 % | bandeaux, sections alternées, pied de page | `#0C1F17` |
| Texte | `#0C1F17` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#620C00` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#E8F6EF` |
| Accent | `#D24329` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#EDFDF4` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#41554C` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Le turquoise vive en fond du haut de page, puis alternez avec des sections pêche pâle. Bouton bordeaux, et le rouge vif une seule fois par écran. Placez le pêche pâle derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 10.5:1, bouton 12.0:1.

```css
:root {
  --fond: #43E4A8;
  --surface: #EDFDF4;
  --texte: #0C1F17;
  --texte-doux: #41554C;
  --section: #F5EBDE;
  --sur-section: #0C1F17;
  --bouton: #620C00;
  --sur-bouton: #E8F6EF;
  --accent: #D24329;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES HOTL-06, sans autre couleur ni dégradé. Fond #43E4A8, texte #0C1F17, texte secondaire #41554C. Sections alternées #F5EBDE (texte #0C1F17). Cartes #EDFDF4. Boutons #620C00 (texte #E8F6EF). Accent #D24329 en petites touches (5 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## HOTL-07 · Cacao & Bleu glacier

*Fond profond · Premium* — Le cacao pose une atmosphère de soirée ; le texte crème reste confortable et l’orange brûlé signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#412800` | Cacao | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C4F1F6` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#412800` |
| Texte | `#FCF0E2` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#FFB8A6` | Rose poudré | 8 % | boutons d’action, une seule couleur pour tous | `#412800` |
| Accent | `#C94E30` | Orange brûlé | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#533B1B` | Café | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B1A699` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond cacao partout, sections bleu glacier pour les témoignages ou les prix. Le bouton rose poudré est la seule zone claire et vive. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 12.2:1, bouton 8.3:1.

```css
:root {
  --fond: #412800;
  --surface: #533B1B;
  --texte: #FCF0E2;
  --texte-doux: #B1A699;
  --section: #C4F1F6;
  --sur-section: #412800;
  --bouton: #FFB8A6;
  --sur-bouton: #412800;
  --accent: #C94E30;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES HOTL-07, sans autre couleur ni dégradé. Fond #412800, texte #FCF0E2, texte secondaire #B1A699. Sections alternées #C4F1F6 (texte #412800). Cartes #533B1B. Boutons #FFB8A6 (texte #412800). Accent #C94E30 en petites touches (5 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## HOTL-08 · Pêche & Olive nuit

*Fond coloré · Douce · Hors des sentiers (audacieuse)* — Le pêche occupe l’espace comme une affiche ; le turquoise n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFCBCC` | Pêche | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#2D2007` | Olive nuit | 20 % | bandeaux, sections alternées, pied de page | `#F7EFE3` |
| Texte | `#25070A` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#2D2007` | Olive nuit | 7 % | boutons d’action, une seule couleur pour tous | `#F7EFE3` |
| Accent | `#009EAE` | Turquoise | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#25070A` |
| Surface | `#FFF1F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#694446` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Le pêche en fond du haut de page, puis alternez avec des sections olive nuit. Bouton olive nuit, et le turquoise une seule fois par écran. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 13.2:1, bouton 13.9:1.

```css
:root {
  --fond: #FFCBCC;
  --surface: #FFF1F1;
  --texte: #25070A;
  --texte-doux: #694446;
  --section: #2D2007;
  --sur-section: #F7EFE3;
  --bouton: #2D2007;
  --sur-bouton: #F7EFE3;
  --accent: #009EAE;
  --sur-accent: #25070A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES HOTL-08, sans autre couleur ni dégradé. Fond #FFCBCC, texte #25070A, texte secondaire #694446. Sections alternées #2D2007 (texte #F7EFE3). Cartes #FFF1F1. Boutons #2D2007 (texte #F7EFE3). Accent #009EAE en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## HOTL-09 · Lin & Grenat

*Fond teinté · Chaleureuse · Hors des sentiers (audacieuse)* — Un fond lin, doux mais coloré, porte un texte bordeaux nuit très lisible ; le grenat s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FEE0BF` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#9F2C4D` | Grenat | 25 % | bandeaux, sections alternées, pied de page | `#FFECEF` |
| Texte | `#24090F` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#690229` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#FFECEF` |
| Accent | `#00A3B3` | Turquoise | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#24090F` |
| Surface | `#FCF5EC` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6B494F` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en grenat. Le bouton bordeaux doit être le seul élément de sa couleur. Placez le grenat derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 14.8:1, bouton 11.3:1.

```css
:root {
  --fond: #FEE0BF;
  --surface: #FCF5EC;
  --texte: #24090F;
  --texte-doux: #6B494F;
  --section: #9F2C4D;
  --sur-section: #FFECEF;
  --bouton: #690229;
  --sur-bouton: #FFECEF;
  --accent: #00A3B3;
  --sur-accent: #24090F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES HOTL-09, sans autre couleur ni dégradé. Fond #FEE0BF, texte #24090F, texte secondaire #6B494F. Sections alternées #9F2C4D (texte #FFECEF). Cartes #FCF5EC. Boutons #690229 (texte #FFECEF). Accent #00A3B3 en petites touches (5 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## HOTL-10 · Bordeaux nuit & Or

*Fond profond · Douce · Hors des sentiers (audacieuse)* — Le bordeaux nuit profond crée une ambiance feutrée ; le pêche du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#380512` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#CDA867` | Or | 20 % | bandeaux, sections alternées, pied de page | `#380512` |
| Texte | `#F7F0E5` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#EAC992` | Pêche | 8 % | boutons d’action, une seule couleur pour tous | `#380512` |
| Accent | `#009AA6` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#380512` |
| Surface | `#4B1C24` | Cacao | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A49E94` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections or pour les témoignages ou les prix. Le bouton pêche est la seule zone claire et vive. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 15.5:1, bouton 11.1:1.

```css
:root {
  --fond: #380512;
  --surface: #4B1C24;
  --texte: #F7F0E5;
  --texte-doux: #A49E94;
  --section: #CDA867;
  --sur-section: #380512;
  --bouton: #EAC992;
  --sur-bouton: #380512;
  --accent: #009AA6;
  --sur-accent: #380512;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES HOTL-10, sans autre couleur ni dégradé. Fond #380512, texte #F7F0E5, texte secondaire #A49E94. Sections alternées #CDA867 (texte #380512). Cartes #4B1C24. Boutons #EAC992 (texte #380512). Accent #009AA6 en petites touches (5 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.
