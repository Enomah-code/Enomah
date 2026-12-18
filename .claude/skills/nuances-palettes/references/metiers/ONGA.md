# ONG & association (ONGA) · famille Commerce, services & société

Idéal pour : ONG, fondations, associations caritatives.

Duos de polices conseillés : RECREE (Bricolage Grotesque + Bricolage Grotesque), CIVIQUE (Public Sans + Public Sans), GAZETTE (Newsreader + Newsreader).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| ONGA-01 | Rose pâle & Lagon | Fond teinté | Chaleureuse | `#FFD9C5` / `#55C0D0` / `#004E57` |
| ONGA-02 | Vert moringa & Lin II | Fond coloré | Nature | `#68955B` / `#F5DBC8` / `#040000` |
| ONGA-03 | Vert palmier & Vert prairie | Fond blanc | Solaire | `#FFFFFF` / `#469C38` / `#1B650D` |
| ONGA-04 | Vert sapin & Mandarine | Fond blanc | Chaleureuse | `#FFFFFF` / `#ED8B51` / `#003D0F` |
| ONGA-05 | Vert prairie & Pêche pâle | Fond coloré | Nature | `#3BA155` / `#FAE9D4` / `#004851` |
| ONGA-06 | Vert sapin & Mandarine II | Fond profond | Solaire | `#083D09` / `#EB843C` / `#78E0F2` |
| ONGA-07 | Vert sapin & Sable III | Fond profond | Chaleureuse | `#123B1E` / `#F1D4C2` / `#7AE4F2` |
| ONGA-08 | Ocre & Prune | Fond blanc | Solaire · audacieuse | `#FFFFFF` / `#5E2241` / `#D7832F` |
| ONGA-09 | Rose pâle & Mûre | Fond teinté | Nature · audacieuse | `#EED2DF` / `#933669` / `#4D1A36` |
| ONGA-10 | Ocre & Rose bonbon | Fond blanc | Nature · audacieuse | `#FFFFFF` / `#D386BA` / `#D8852F` |

## ONGA-01 · Rose pâle & Lagon

*Fond teinté · Chaleureuse* — Fond rose pâle pour la lecture, aplats lagon pour les moments forts, vert lime pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFD9C5` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#55C0D0` | Lagon | 25 % | bandeaux, sections alternées, pied de page | `#2F1B10` |
| Texte | `#2F1B10` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#004E57` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#FDF0E3` |
| Accent | `#8DE48B` | Vert lime | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2F1B10` |
| Surface | `#FCF2ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6F574B` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en lagon. Le bouton vert bouteille doit être le seul élément de sa couleur. Placez le lagon derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 12.4:1, bouton 8.4:1.

```css
:root {
  --fond: #FFD9C5;
  --surface: #FCF2ED;
  --texte: #2F1B10;
  --texte-doux: #6F574B;
  --section: #55C0D0;
  --sur-section: #2F1B10;
  --bouton: #004E57;
  --sur-bouton: #FDF0E3;
  --accent: #8DE48B;
  --sur-accent: #2F1B10;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ONGA-01, sans autre couleur ni dégradé. Fond #FFD9C5, texte #2F1B10, texte secondaire #6F574B. Sections alternées #55C0D0 (texte #2F1B10). Cartes #FCF2ED. Boutons #004E57 (texte #FDF0E3). Accent #8DE48B en petites touches (5 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## ONGA-02 · Vert moringa & Lin II

*Fond coloré · Nature* — Le vert moringa en plein écran fait toute l’identité ; l’ébène donne la force du texte et le lin structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#68955B` | Vert moringa | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F5DBC8` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#040000` |
| Texte | `#040000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#040000` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#EFFAEB` |
| Accent | `#0092A9` | Eucalyptus | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#040000` |
| Surface | `#F0FBEE` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#2E1D1A` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo CIVIQUE) : titres **Public Sans** 800, texte **Public Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;800&display=swap

**Comment faire** : Le vert moringa en fond du haut de page, puis alternez avec des sections lin. Bouton ébène, et l’eucalyptus une seule fois par écran. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 19.4:1.

```css
:root {
  --fond: #68955B;
  --surface: #F0FBEE;
  --texte: #040000;
  --texte-doux: #2E1D1A;
  --section: #F5DBC8;
  --sur-section: #040000;
  --bouton: #040000;
  --sur-bouton: #EFFAEB;
  --accent: #0092A9;
  --sur-accent: #040000;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ONGA-02, sans autre couleur ni dégradé. Fond #68955B, texte #040000, texte secondaire #2E1D1A. Sections alternées #F5DBC8 (texte #040000). Cartes #F0FBEE. Boutons #040000 (texte #EFFAEB). Accent #0092A9 en petites touches (5 % de l’écran). Police Google Fonts : Public Sans (titres 800, texte 400).

## ONGA-03 · Vert palmier & Vert prairie

*Fond blanc · Solaire* — Un fond blanc net pour lire, et un grand aplat vert prairie qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#469C38` | Vert prairie | 28 % | bandeaux, sections alternées, pied de page | `#142611` |
| Texte | `#142611` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#1B650D` | Vert palmier | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#1DBDDC` | Lagon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#142611` |
| Surface | `#EEF6ED` | Albâtre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#586D54` | Vert olive | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert prairie en haut ou au milieu de page (et en pied de page). Bouton vert palmier, accent lagon sur les badges. Alternez des sections vert prairie et blanc pour rythmer la page ; le lagon fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 16.0:1, bouton 7.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF6ED;
  --texte: #142611;
  --texte-doux: #586D54;
  --section: #469C38;
  --sur-section: #142611;
  --bouton: #1B650D;
  --sur-bouton: #FFFFFF;
  --accent: #1DBDDC;
  --sur-accent: #142611;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ONGA-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #142611, texte secondaire #586D54. Sections alternées #469C38 (texte #142611). Cartes #EEF6ED. Boutons #1B650D (texte #FFFFFF). Accent #1DBDDC en petites touches (4 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## ONGA-04 · Vert sapin & Mandarine

*Fond blanc · Chaleureuse* — Le blanc laisse toute la place au mandarine : affirmé sans être bruyant, avec un bouton vert sapin qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#ED8B51` | Mandarine | 28 % | bandeaux, sections alternées, pied de page | `#1D1009` |
| Texte | `#1D1009` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#003D0F` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#00C0DF` | Lagon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1D1009` |
| Surface | `#FBF4F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#68584F` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau mandarine en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent lagon sur les badges. Placez le mandarine derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 18.6:1, bouton 12.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF4F0;
  --texte: #1D1009;
  --texte-doux: #68584F;
  --section: #ED8B51;
  --sur-section: #1D1009;
  --bouton: #003D0F;
  --sur-bouton: #FFFFFF;
  --accent: #00C0DF;
  --sur-accent: #1D1009;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ONGA-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1D1009, texte secondaire #68584F. Sections alternées #ED8B51 (texte #1D1009). Cartes #FBF4F0. Boutons #003D0F (texte #FFFFFF). Accent #00C0DF en petites touches (4 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## ONGA-05 · Vert prairie & Pêche pâle

*Fond coloré · Nature* — Un grand aplat vert prairie : la marque est reconnaissable de loin. Le pêche pâle calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#3BA155` | Vert prairie | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FAE9D4` | Pêche pâle | 20 % | bandeaux, sections alternées, pied de page | `#030C05` |
| Texte | `#030C05` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#004851` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#FFF2E2` |
| Accent | `#0099AB` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#030C05` |
| Surface | `#EFFBF0` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1C281F` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo CIVIQUE) : titres **Public Sans** 800, texte **Public Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;800&display=swap

**Comment faire** : Le vert prairie en fond du haut de page, puis alternez avec des sections pêche pâle. Bouton vert bouteille, et le vert jade une seule fois par écran. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 6.1:1, bouton 9.3:1.

```css
:root {
  --fond: #3BA155;
  --surface: #EFFBF0;
  --texte: #030C05;
  --texte-doux: #1C281F;
  --section: #FAE9D4;
  --sur-section: #030C05;
  --bouton: #004851;
  --sur-bouton: #FFF2E2;
  --accent: #0099AB;
  --sur-accent: #030C05;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ONGA-05, sans autre couleur ni dégradé. Fond #3BA155, texte #030C05, texte secondaire #1C281F. Sections alternées #FAE9D4 (texte #030C05). Cartes #EFFBF0. Boutons #004851 (texte #FFF2E2). Accent #0099AB en petites touches (5 % de l’écran). Police Google Fonts : Public Sans (titres 800, texte 400).

## ONGA-06 · Vert sapin & Mandarine II

*Fond profond · Solaire* — Un fond vert sapin qui reste coloré, jamais noir : élégant, avec un mandarine qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#083D09` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#EB843C` | Mandarine | 20 % | bandeaux, sections alternées, pied de page | `#083D09` |
| Texte | `#EAF9E8` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#78E0F2` | Aqua | 8 % | boutons d’action, une seule couleur pour tous | `#083D09` |
| Accent | `#009DB0` | Turquoise | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#285326` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A1AF9F` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Fond vert sapin partout, sections mandarine pour les témoignages ou les prix. Le bouton aqua est la seule zone claire et vive. Alternez des sections mandarine et vert sapin pour rythmer la page ; le turquoise fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 11.4:1, bouton 8.2:1.

```css
:root {
  --fond: #083D09;
  --surface: #285326;
  --texte: #EAF9E8;
  --texte-doux: #A1AF9F;
  --section: #EB843C;
  --sur-section: #083D09;
  --bouton: #78E0F2;
  --sur-bouton: #083D09;
  --accent: #009DB0;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ONGA-06, sans autre couleur ni dégradé. Fond #083D09, texte #EAF9E8, texte secondaire #A1AF9F. Sections alternées #EB843C (texte #083D09). Cartes #285326. Boutons #78E0F2 (texte #083D09). Accent #009DB0 en petites touches (5 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## ONGA-07 · Vert sapin & Sable III

*Fond profond · Chaleureuse* — Le vert sapin profond crée une ambiance feutrée ; l’aqua du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#123B1E` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F1D4C2` | Sable | 20 % | bandeaux, sections alternées, pied de page | `#123B1E` |
| Texte | `#F7F3E7` | Albâtre | 12 % | titres et paragraphes |  |
| Bouton | `#7AE4F2` | Aqua | 8 % | boutons d’action, une seule couleur pour tous | `#123B1E` |
| Accent | `#009FAE` | Turquoise | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#2A4E32` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#ADAA9E` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Fond vert sapin partout, sections sable pour les témoignages ou les prix. Le bouton aqua est la seule zone claire et vive. Placez le sable derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 11.3:1, bouton 8.5:1.

```css
:root {
  --fond: #123B1E;
  --surface: #2A4E32;
  --texte: #F7F3E7;
  --texte-doux: #ADAA9E;
  --section: #F1D4C2;
  --sur-section: #123B1E;
  --bouton: #7AE4F2;
  --sur-bouton: #123B1E;
  --accent: #009FAE;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ONGA-07, sans autre couleur ni dégradé. Fond #123B1E, texte #F7F3E7, texte secondaire #ADAA9E. Sections alternées #F1D4C2 (texte #123B1E). Cartes #2A4E32. Boutons #7AE4F2 (texte #123B1E). Accent #009FAE en petites touches (5 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## ONGA-08 · Ocre & Prune

*Fond blanc · Solaire · Hors des sentiers (audacieuse)* — Blanc pour lire, prune pour marquer, vert prairie pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#5E2241` | Prune | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#1B0B12` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#D7832F` | Ocre | 6 % | boutons d’action, une seule couleur pour tous | `#1B0B12` |
| Accent | `#2BB015` | Vert prairie | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1B0B12` |
| Surface | `#FDF3F7` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#67535B` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo CIVIQUE) : titres **Public Sans** 800, texte **Public Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau prune en haut ou au milieu de page (et en pied de page). Bouton ocre, accent vert prairie sur les badges. Alternez des sections prune et blanc pour rythmer la page ; le vert prairie fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 19.0:1, bouton 6.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FDF3F7;
  --texte: #1B0B12;
  --texte-doux: #67535B;
  --section: #5E2241;
  --sur-section: #FFFFFF;
  --bouton: #D7832F;
  --sur-bouton: #1B0B12;
  --accent: #2BB015;
  --sur-accent: #1B0B12;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ONGA-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1B0B12, texte secondaire #67535B. Sections alternées #5E2241 (texte #FFFFFF). Cartes #FDF3F7. Boutons #D7832F (texte #1B0B12). Accent #2BB015 en petites touches (4 % de l’écran). Police Google Fonts : Public Sans (titres 800, texte 400).

## ONGA-09 · Rose pâle & Mûre

*Fond teinté · Nature · Hors des sentiers (audacieuse)* — Le rose pâle donne à la page une douceur colorée : elle respire, et le mûre donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#EED2DF` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#933669` | Mûre | 25 % | bandeaux, sections alternées, pied de page | `#FEECF4` |
| Texte | `#2F1723` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#4D1A36` | Aubergine | 7 % | boutons d’action, une seule couleur pour tous | `#FEECF4` |
| Accent | `#69D98E` | Vert menthe vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2F1723` |
| Surface | `#F9F2F5` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6E515E` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en mûre. Le bouton aubergine doit être le seul élément de sa couleur. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 11.8:1, bouton 12.2:1.

```css
:root {
  --fond: #EED2DF;
  --surface: #F9F2F5;
  --texte: #2F1723;
  --texte-doux: #6E515E;
  --section: #933669;
  --sur-section: #FEECF4;
  --bouton: #4D1A36;
  --sur-bouton: #FEECF4;
  --accent: #69D98E;
  --sur-accent: #2F1723;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ONGA-09, sans autre couleur ni dégradé. Fond #EED2DF, texte #2F1723, texte secondaire #6E515E. Sections alternées #933669 (texte #FEECF4). Cartes #F9F2F5. Boutons #4D1A36 (texte #FEECF4). Accent #69D98E en petites touches (5 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## ONGA-10 · Ocre & Rose bonbon

*Fond blanc · Nature · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat rose bonbon qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D386BA` | Rose bonbon | 28 % | bandeaux, sections alternées, pied de page | `#2A0D21` |
| Texte | `#2A0D21` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#D8852F` | Ocre | 6 % | boutons d’action, une seule couleur pour tous | `#2A0D21` |
| Accent | `#A3DD8C` | Pistache | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2A0D21` |
| Surface | `#FEF2F9` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#77546A` | Mûre | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau rose bonbon en haut ou au milieu de page (et en pied de page). Bouton ocre, accent pistache sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 17.8:1, bouton 6.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF2F9;
  --texte: #2A0D21;
  --texte-doux: #77546A;
  --section: #D386BA;
  --sur-section: #2A0D21;
  --bouton: #D8852F;
  --sur-bouton: #2A0D21;
  --accent: #A3DD8C;
  --sur-accent: #2A0D21;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ONGA-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2A0D21, texte secondaire #77546A. Sections alternées #D386BA (texte #2A0D21). Cartes #FEF2F9. Boutons #D8852F (texte #2A0D21). Accent #A3DD8C en petites touches (4 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).
