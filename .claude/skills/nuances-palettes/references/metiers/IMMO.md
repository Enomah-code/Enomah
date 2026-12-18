# Immobilier (IMMO) · famille Finance, droit & conseil

Idéal pour : agences immobilières, promoteurs, syndics.

Duos de polices conseillés : FACADE (Darker Grotesque + Hanken Grotesk), VILLEGIATURE (Spectral + Karla), REVUE (Instrument Serif + Instrument Sans).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| IMMO-01 | Acajou & Corail | Fond blanc | Premium | `#FFFFFF` / `#E97D62` / `#712513` |
| IMMO-02 | Ocre & Bleu pétrole | Fond blanc | Chaleureuse | `#FFFFFF` / `#005F7B` / `#D8862F` |
| IMMO-03 | Vert bouteille & Rouille | Fond blanc | Sobre | `#FFFFFF` / `#A6381E` / `#004527` |
| IMMO-04 | Vert d'eau & Saumon | Fond teinté | Premium | `#C3E7D1` / `#F28F6E` / `#005B37` |
| IMMO-05 | Vert nuit & Ocre | Fond profond | Chaleureuse | `#002718` / `#D68C40` / `#FFBB7A` |
| IMMO-06 | Lin & Vert émeraude III | Fond teinté | Sobre | `#F0DDCF` / `#2C8B6C` / `#D8852F` |
| IMMO-07 | Corail & Chocolat | Fond blanc | Premium | `#FFFFFF` / `#572D23` / `#E97D62` |
| IMMO-08 | Bordeaux & Ambre | Fond profond | Sobre · audacieuse | `#56000C` / `#D49566` / `#8ADDB0` |
| IMMO-09 | Vert jade & Chocolat | Fond coloré | Premium · audacieuse | `#279D9A` / `#48261F` / `#48261F` |
| IMMO-10 | Aqua & Cacao II | Fond coloré | Premium · audacieuse | `#6CCFCA` / `#441C13` / `#441C13` |

## IMMO-01 · Acajou & Corail

*Fond blanc · Premium* — Un fond blanc net pour lire, et un grand aplat corail qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E97D62` | Corail | 28 % | bandeaux, sections alternées, pied de page | `#1E0E0A` |
| Texte | `#1E0E0A` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#712513` | Acajou | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#2294B8` | Eucalyptus | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1E0E0A` |
| Surface | `#FBF3F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6A5650` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau corail en haut ou au milieu de page (et en pied de page). Bouton acajou, accent eucalyptus sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 18.7:1, bouton 10.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF3F1;
  --texte: #1E0E0A;
  --texte-doux: #6A5650;
  --section: #E97D62;
  --sur-section: #1E0E0A;
  --bouton: #712513;
  --sur-bouton: #FFFFFF;
  --accent: #2294B8;
  --sur-accent: #1E0E0A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES IMMO-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1E0E0A, texte secondaire #6A5650. Sections alternées #E97D62 (texte #1E0E0A). Cartes #FBF3F1. Boutons #712513 (texte #FFFFFF). Accent #2294B8 en petites touches (4 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## IMMO-02 · Ocre & Bleu pétrole

*Fond blanc · Chaleureuse* — Le blanc laisse toute la place au bleu pétrole : affirmé sans être bruyant, avec un bouton ocre qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#005F7B` | Bleu pétrole | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#002532` | Pétrole nuit | 12 % | titres et paragraphes |  |
| Bouton | `#D8862F` | Ocre | 6 % | boutons d’action, une seule couleur pour tous | `#002532` |
| Accent | `#D73F38` | Rouge vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#EFF7FA` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#486C7B` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu pétrole en haut ou au milieu de page (et en pied de page). Bouton ocre, accent rouge vif sur les badges. Placez le bleu pétrole derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 16.0:1, bouton 5.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF7FA;
  --texte: #002532;
  --texte-doux: #486C7B;
  --section: #005F7B;
  --sur-section: #FFFFFF;
  --bouton: #D8862F;
  --sur-bouton: #002532;
  --accent: #D73F38;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES IMMO-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #002532, texte secondaire #486C7B. Sections alternées #005F7B (texte #FFFFFF). Cartes #EFF7FA. Boutons #D8862F (texte #002532). Accent #D73F38 en petites touches (4 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## IMMO-03 · Vert bouteille & Rouille

*Fond blanc · Sobre* — Blanc pour lire, rouille pour marquer, bleu canard pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#A6381E` | Rouille | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#22120E` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004527` | Vert bouteille | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#00759D` | Bleu canard | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#FCF2EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6D5954` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau rouille en haut ou au milieu de page (et en pied de page). Bouton vert bouteille, accent bleu canard sur les badges. La sobriété vient de la retenue : un seul aplat rouille par page suffit.

**Lisibilité vérifiée** : texte/fond 18.1:1, bouton 11.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF2EF;
  --texte: #22120E;
  --texte-doux: #6D5954;
  --section: #A6381E;
  --sur-section: #FFFFFF;
  --bouton: #004527;
  --sur-bouton: #FFFFFF;
  --accent: #00759D;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES IMMO-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #22120E, texte secondaire #6D5954. Sections alternées #A6381E (texte #FFFFFF). Cartes #FCF2EF. Boutons #004527 (texte #FFFFFF). Accent #00759D en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## IMMO-04 · Vert d'eau & Saumon

*Fond teinté · Premium* — Un fond vert d’eau, doux mais coloré, porte un texte brun nuit très lisible ; le saumon s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C3E7D1` | Vert d'eau | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F28F6E` | Saumon | 25 % | bandeaux, sections alternées, pied de page | `#2C150D` |
| Texte | `#2C150D` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#005B37` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#FDF3E2` |
| Accent | `#40BCE1` | Lagon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2C150D` |
| Surface | `#F0F9F3` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6D5147` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Gardez le vert d’eau comme fond général, une section sur deux en saumon. Le bouton vert bouteille doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 12.8:1, bouton 7.5:1.

```css
:root {
  --fond: #C3E7D1;
  --surface: #F0F9F3;
  --texte: #2C150D;
  --texte-doux: #6D5147;
  --section: #F28F6E;
  --sur-section: #2C150D;
  --bouton: #005B37;
  --sur-bouton: #FDF3E2;
  --accent: #40BCE1;
  --sur-accent: #2C150D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES IMMO-04, sans autre couleur ni dégradé. Fond #C3E7D1, texte #2C150D, texte secondaire #6D5147. Sections alternées #F28F6E (texte #2C150D). Cartes #F0F9F3. Boutons #005B37 (texte #FDF3E2). Accent #40BCE1 en petites touches (5 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## IMMO-05 · Vert nuit & Ocre

*Fond profond · Chaleureuse* — Le vert nuit pose une atmosphère de soirée ; le texte albâtre reste confortable et l’orange brûlé signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002718` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D68C40` | Ocre | 20 % | bandeaux, sections alternées, pied de page | `#002718` |
| Texte | `#F7F3E7` | Albâtre | 12 % | titres et paragraphes |  |
| Bouton | `#FFBB7A` | Abricot | 8 % | boutons d’action, une seule couleur pour tous | `#002718` |
| Accent | `#CC3E18` | Orange brûlé | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#1E3E30` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A5A297` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections ocre pour les témoignages ou les prix. Le bouton abricot est la seule zone claire et vive. Placez l’ocre derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 14.5:1, bouton 9.7:1.

```css
:root {
  --fond: #002718;
  --surface: #1E3E30;
  --texte: #F7F3E7;
  --texte-doux: #A5A297;
  --section: #D68C40;
  --sur-section: #002718;
  --bouton: #FFBB7A;
  --sur-bouton: #002718;
  --accent: #CC3E18;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES IMMO-05, sans autre couleur ni dégradé. Fond #002718, texte #F7F3E7, texte secondaire #A5A297. Sections alternées #D68C40 (texte #002718). Cartes #1E3E30. Boutons #FFBB7A (texte #002718). Accent #CC3E18 en petites touches (5 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## IMMO-06 · Lin & Vert émeraude III

*Fond teinté · Sobre* — Fond lin pour la lecture, aplats vert émeraude pour les moments forts, saumon pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F0DDCF` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#2C8B6C` | Vert émeraude | 25 % | bandeaux, sections alternées, pied de page | `#15120F` |
| Texte | `#1D1005` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#D8852F` | Ocre | 7 % | boutons d’action, une seule couleur pour tous | `#1D1005` |
| Accent | `#FF9677` | Saumon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1D1005` |
| Surface | `#FCF7F4` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5F4F42` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en vert émeraude. Le bouton ocre doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat vert émeraude par page suffit.

**Lisibilité vérifiée** : texte/fond 14.1:1, bouton 6.5:1.

```css
:root {
  --fond: #F0DDCF;
  --surface: #FCF7F4;
  --texte: #1D1005;
  --texte-doux: #5F4F42;
  --section: #2C8B6C;
  --sur-section: #15120F;
  --bouton: #D8852F;
  --sur-bouton: #1D1005;
  --accent: #FF9677;
  --sur-accent: #1D1005;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES IMMO-06, sans autre couleur ni dégradé. Fond #F0DDCF, texte #1D1005, texte secondaire #5F4F42. Sections alternées #2C8B6C (texte #15120F). Cartes #FCF7F4. Boutons #D8852F (texte #1D1005). Accent #FF9677 en petites touches (5 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## IMMO-07 · Corail & Chocolat

*Fond blanc · Premium* — Le blanc laisse toute la place au chocolat : affirmé sans être bruyant, avec un bouton corail qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#572D23` | Chocolat | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#2C0F08` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#E97D62` | Corail | 6 % | boutons d’action, une seule couleur pour tous | `#2C0F08` |
| Accent | `#2590B3` | Eucalyptus | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2C0F08` |
| Surface | `#FBF3F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#7A564D` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau chocolat en haut ou au milieu de page (et en pied de page). Bouton corail, accent eucalyptus sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 17.8:1, bouton 6.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF3F1;
  --texte: #2C0F08;
  --texte-doux: #7A564D;
  --section: #572D23;
  --sur-section: #FFFFFF;
  --bouton: #E97D62;
  --sur-bouton: #2C0F08;
  --accent: #2590B3;
  --sur-accent: #2C0F08;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES IMMO-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2C0F08, texte secondaire #7A564D. Sections alternées #572D23 (texte #FFFFFF). Cartes #FBF3F1. Boutons #E97D62 (texte #2C0F08). Accent #2590B3 en petites touches (4 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.

## IMMO-08 · Bordeaux & Ambre

*Fond profond · Sobre · Hors des sentiers (audacieuse)* — Le bordeaux pose une atmosphère de soirée ; le texte nacre reste confortable et le menthe signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#56000C` | Bordeaux | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D49566` | Ambre | 20 % | bandeaux, sections alternées, pied de page | `#56000C` |
| Texte | `#FFF0EF` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#8ADDB0` | Menthe | 8 % | boutons d’action, une seule couleur pour tous | `#56000C` |
| Accent | `#82E0AE` | Menthe | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#56000C` |
| Surface | `#6B2224` | Bordeaux | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B1A3A3` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond bordeaux partout, sections ambre pour les témoignages ou les prix. Le bouton menthe est la seule zone claire et vive. La sobriété vient de la retenue : un seul aplat ambre par page suffit.

**Lisibilité vérifiée** : texte/fond 13.5:1, bouton 9.3:1.

```css
:root {
  --fond: #56000C;
  --surface: #6B2224;
  --texte: #FFF0EF;
  --texte-doux: #B1A3A3;
  --section: #D49566;
  --sur-section: #56000C;
  --bouton: #8ADDB0;
  --sur-bouton: #56000C;
  --accent: #82E0AE;
  --sur-accent: #56000C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES IMMO-08, sans autre couleur ni dégradé. Fond #56000C, texte #FFF0EF, texte secondaire #B1A3A3. Sections alternées #D49566 (texte #56000C). Cartes #6B2224. Boutons #8ADDB0 (texte #56000C). Accent #82E0AE en petites touches (5 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## IMMO-09 · Vert jade & Chocolat

*Fond coloré · Premium · Hors des sentiers (audacieuse)* — Le vert jade occupe l’espace comme une affiche ; le jaune soleil n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#279D9A` | Vert jade | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#48261F` | Chocolat | 20 % | bandeaux, sections alternées, pied de page | `#FDEEDC` |
| Texte | `#1A0503` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#48261F` | Chocolat | 7 % | boutons d’action, une seule couleur pour tous | `#FDEEDC` |
| Accent | `#E3C636` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1A0503` |
| Surface | `#E9FCFB` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#381F1B` | Cacao | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Le vert jade en fond du haut de page, puis alternez avec des sections chocolat. Bouton chocolat, et le jaune soleil une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 11.7:1.

```css
:root {
  --fond: #279D9A;
  --surface: #E9FCFB;
  --texte: #1A0503;
  --texte-doux: #381F1B;
  --section: #48261F;
  --sur-section: #FDEEDC;
  --bouton: #48261F;
  --sur-bouton: #FDEEDC;
  --accent: #E3C636;
  --sur-accent: #1A0503;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES IMMO-09, sans autre couleur ni dégradé. Fond #279D9A, texte #1A0503, texte secondaire #381F1B. Sections alternées #48261F (texte #FDEEDC). Cartes #E9FCFB. Boutons #48261F (texte #FDEEDC). Accent #E3C636 en petites touches (5 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## IMMO-10 · Aqua & Cacao II

*Fond coloré · Premium · Hors des sentiers (audacieuse)* — Un grand aplat aqua : la marque est reconnaissable de loin. Le cacao calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#6CCFCA` | Aqua | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#441C13` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#E2F8F6` |
| Texte | `#002322` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#441C13` | Cacao | 7 % | boutons d’action, une seule couleur pour tous | `#E2F8F6` |
| Accent | `#CDAD00` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002322` |
| Surface | `#E7FAF9` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#2F514F` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo REVUE) : titres **Instrument Serif** 400, texte **Instrument Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Instrument+Sans:wght@400;600&display=swap

**Comment faire** : L’aqua en fond du haut de page, puis alternez avec des sections cacao. Bouton cacao, et le moutarde une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 9.0:1, bouton 13.4:1.

```css
:root {
  --fond: #6CCFCA;
  --surface: #E7FAF9;
  --texte: #002322;
  --texte-doux: #2F514F;
  --section: #441C13;
  --sur-section: #E2F8F6;
  --bouton: #441C13;
  --sur-bouton: #E2F8F6;
  --accent: #CDAD00;
  --sur-accent: #002322;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES IMMO-10, sans autre couleur ni dégradé. Fond #6CCFCA, texte #002322, texte secondaire #2F514F. Sections alternées #441C13 (texte #E2F8F6). Cartes #E7FAF9. Boutons #441C13 (texte #E2F8F6). Accent #CDAD00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Instrument Serif 400, texte Instrument Sans 400.
