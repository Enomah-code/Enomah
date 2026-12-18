# Église & communauté (RELI) · famille Commerce, services & société

Idéal pour : églises, mosquées, communautés, chorales.

Duos de polices conseillés : PARCHEMIN (Libre Caslon Display + Source Sans 3), VILLEGIATURE (Spectral + Karla), CIVIQUE (Public Sans + Public Sans).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| RELI-01 | Bordeaux & Lin | Fond profond | Premium | `#5E0015` / `#FAE2C3` / `#59B8FF` |
| RELI-02 | Vert sapin & Bleu marine | Fond blanc | Chaleureuse | `#FFFFFF` / `#103D67` / `#00431E` |
| RELI-03 | Bleu indigo & Brique | Fond blanc | Douce | `#FFFFFF` / `#B14D53` / `#004C7F` |
| RELI-04 | Rose pâle & Bleu ciel | Fond teinté | Premium | `#F8D3CF` / `#7BB8EC` / `#660F13` |
| RELI-05 | Bordeaux & Bleu glacier II | Fond profond | Chaleureuse | `#580018` / `#D0E5FF` / `#F4C841` |
| RELI-06 | Rose pâle & Cannelle | Fond teinté | Douce | `#FFDBDA` / `#8A4648` / `#260A0B` |
| RELI-07 | Pervenche & Pêche pâle | Fond coloré | Premium | `#4B8CC1` / `#FAE8E6` / `#FAE8E6` |
| RELI-08 | Vert moringa & Lin III | Fond coloré | Premium · audacieuse | `#729D4C` / `#E8E1CA` / `#E8E1CA` |
| RELI-09 | Olive nuit & Vert gazon | Fond blanc | Chaleureuse · audacieuse | `#FFFFFF` / `#7A9800` / `#181E09` |
| RELI-10 | Vert sapin & Vert pomme | Fond blanc | Chaleureuse · audacieuse | `#FFFFFF` / `#91B74A` / `#273700` |

## RELI-01 · Bordeaux & Lin

*Fond profond · Premium* — Le bordeaux pose une atmosphère de soirée ; le texte nacre reste confortable et le jaune soleil signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#5E0015` | Bordeaux | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FAE2C3` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#5E0015` |
| Texte | `#FFF3F3` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#59B8FF` | Bleu horizon | 8 % | boutons d’action, une seule couleur pour tous | `#5E0015` |
| Accent | `#F1C231` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#5E0015` |
| Surface | `#77282F` | Acajou | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B3A8A8` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo PARCHEMIN) : titres **Libre Caslon Display** 400, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Fond bordeaux partout, sections lin pour les témoignages ou les prix. Le bouton bleu horizon est la seule zone claire et vive. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 13.0:1, bouton 6.5:1.

```css
:root {
  --fond: #5E0015;
  --surface: #77282F;
  --texte: #FFF3F3;
  --texte-doux: #B3A8A8;
  --section: #FAE2C3;
  --sur-section: #5E0015;
  --bouton: #59B8FF;
  --sur-bouton: #5E0015;
  --accent: #F1C231;
  --sur-accent: #5E0015;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES RELI-01, sans autre couleur ni dégradé. Fond #5E0015, texte #FFF3F3, texte secondaire #B3A8A8. Sections alternées #FAE2C3 (texte #5E0015). Cartes #77282F. Boutons #59B8FF (texte #5E0015). Accent #F1C231 en petites touches (5 % de l’écran). Polices Google Fonts : titres Libre Caslon Display 400, texte Source Sans 3 400.

## RELI-02 · Vert sapin & Bleu marine

*Fond blanc · Chaleureuse* — Blanc pour lire, bleu marine pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#103D67` | Bleu marine | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#01172E` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#00431E` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC165` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#01172E` |
| Surface | `#EDF5FF` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#46607C` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu marine en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent jaune soleil sur les badges. Placez le bleu marine derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 18.1:1, bouton 11.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EDF5FF;
  --texte: #01172E;
  --texte-doux: #46607C;
  --section: #103D67;
  --sur-section: #FFFFFF;
  --bouton: #00431E;
  --sur-bouton: #FFFFFF;
  --accent: #FFC165;
  --sur-accent: #01172E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES RELI-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #01172E, texte secondaire #46607C. Sections alternées #103D67 (texte #FFFFFF). Cartes #EDF5FF. Boutons #00431E (texte #FFFFFF). Accent #FFC165 en petites touches (4 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## RELI-03 · Bleu indigo & Brique

*Fond blanc · Douce* — Blanc pour lire, brique pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#B14D53` | Brique | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#2D1516` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004C7F` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC560` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2D1516` |
| Surface | `#FCF1F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#785A5B` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo CIVIQUE) : titres **Public Sans** 800, texte **Public Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau brique en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent jaune soleil sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 17.1:1, bouton 9.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF1F1;
  --texte: #2D1516;
  --texte-doux: #785A5B;
  --section: #B14D53;
  --sur-section: #FFFFFF;
  --bouton: #004C7F;
  --sur-bouton: #FFFFFF;
  --accent: #FFC560;
  --sur-accent: #2D1516;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES RELI-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2D1516, texte secondaire #785A5B. Sections alternées #B14D53 (texte #FFFFFF). Cartes #FCF1F1. Boutons #004C7F (texte #FFFFFF). Accent #FFC560 en petites touches (4 % de l’écran). Police Google Fonts : Public Sans (titres 800, texte 400).

## RELI-04 · Rose pâle & Bleu ciel

*Fond teinté · Premium* — Un fond rose pâle, doux mais coloré, porte un texte bordeaux nuit très lisible ; le bleu ciel s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F8D3CF` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7BB8EC` | Bleu ciel | 25 % | bandeaux, sections alternées, pied de page | `#220D0B` |
| Texte | `#220D0B` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#660F13` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#F7F3E7` |
| Accent | `#FEBD11` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#220D0B` |
| Surface | `#FCF2F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#654B47` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo PARCHEMIN) : titres **Libre Caslon Display** 400, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en bleu ciel. Le bouton bordeaux doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 13.5:1, bouton 11.5:1.

```css
:root {
  --fond: #F8D3CF;
  --surface: #FCF2F1;
  --texte: #220D0B;
  --texte-doux: #654B47;
  --section: #7BB8EC;
  --sur-section: #220D0B;
  --bouton: #660F13;
  --sur-bouton: #F7F3E7;
  --accent: #FEBD11;
  --sur-accent: #220D0B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES RELI-04, sans autre couleur ni dégradé. Fond #F8D3CF, texte #220D0B, texte secondaire #654B47. Sections alternées #7BB8EC (texte #220D0B). Cartes #FCF2F1. Boutons #660F13 (texte #F7F3E7). Accent #FEBD11 en petites touches (5 % de l’écran). Polices Google Fonts : titres Libre Caslon Display 400, texte Source Sans 3 400.

## RELI-05 · Bordeaux & Bleu glacier II

*Fond profond · Chaleureuse* — Le bordeaux pose une atmosphère de soirée ; le texte nacre reste confortable et le jaune soleil signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#580018` | Bordeaux | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D0E5FF` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#580018` |
| Texte | `#FFEEEF` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#F4C841` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#580018` |
| Accent | `#EBBE31` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#580018` |
| Surface | `#6C212D` | Bordeaux | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B2A3A4` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond bordeaux partout, sections bleu glacier pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Placez le bleu glacier derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 13.1:1, bouton 9.2:1.

```css
:root {
  --fond: #580018;
  --surface: #6C212D;
  --texte: #FFEEEF;
  --texte-doux: #B2A3A4;
  --section: #D0E5FF;
  --sur-section: #580018;
  --bouton: #F4C841;
  --sur-bouton: #580018;
  --accent: #EBBE31;
  --sur-accent: #580018;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES RELI-05, sans autre couleur ni dégradé. Fond #580018, texte #FFEEEF, texte secondaire #B2A3A4. Sections alternées #D0E5FF (texte #580018). Cartes #6C212D. Boutons #F4C841 (texte #580018). Accent #EBBE31 en petites touches (5 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## RELI-06 · Rose pâle & Cannelle

*Fond teinté · Douce* — Un fond rose pâle, doux mais coloré, porte un texte bordeaux nuit très lisible ; le cannelle s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFDBDA` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#8A4648` | Cannelle | 25 % | bandeaux, sections alternées, pied de page | `#FFF3F3` |
| Texte | `#260A0B` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#260A0B` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FFF3F3` |
| Accent | `#FABE00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#260A0B` |
| Surface | `#FEF5F5` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6D4A49` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo PARCHEMIN) : titres **Libre Caslon Display** 400, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en cannelle. Le bouton bordeaux nuit doit être le seul élément de sa couleur. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 14.5:1, bouton 17.1:1.

```css
:root {
  --fond: #FFDBDA;
  --surface: #FEF5F5;
  --texte: #260A0B;
  --texte-doux: #6D4A49;
  --section: #8A4648;
  --sur-section: #FFF3F3;
  --bouton: #260A0B;
  --sur-bouton: #FFF3F3;
  --accent: #FABE00;
  --sur-accent: #260A0B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES RELI-06, sans autre couleur ni dégradé. Fond #FFDBDA, texte #260A0B, texte secondaire #6D4A49. Sections alternées #8A4648 (texte #FFF3F3). Cartes #FEF5F5. Boutons #260A0B (texte #FFF3F3). Accent #FABE00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Libre Caslon Display 400, texte Source Sans 3 400.

## RELI-07 · Pervenche & Pêche pâle

*Fond coloré · Premium* — Le pervenche en plein écran fait toute l’identité ; l’ébène donne la force du texte et le pêche pâle structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#4B8CC1` | Pervenche | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FAE8E6` | Pêche pâle | 20 % | bandeaux, sections alternées, pied de page | `#000001` |
| Texte | `#000001` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#FAE8E6` | Pêche pâle | 7 % | boutons d’action, une seule couleur pour tous | `#000001` |
| Accent | `#FFC752` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000001` |
| Surface | `#F1F8FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#191E29` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo CIVIQUE) : titres **Public Sans** 800, texte **Public Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;800&display=swap

**Comment faire** : Le pervenche en fond du haut de page, puis alternez avec des sections pêche pâle. Bouton pêche pâle, et le jaune soleil une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 5.8:1, bouton 17.7:1.

```css
:root {
  --fond: #4B8CC1;
  --surface: #F1F8FF;
  --texte: #000001;
  --texte-doux: #191E29;
  --section: #FAE8E6;
  --sur-section: #000001;
  --bouton: #FAE8E6;
  --sur-bouton: #000001;
  --accent: #FFC752;
  --sur-accent: #000001;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES RELI-07, sans autre couleur ni dégradé. Fond #4B8CC1, texte #000001, texte secondaire #191E29. Sections alternées #FAE8E6 (texte #000001). Cartes #F1F8FF. Boutons #FAE8E6 (texte #000001). Accent #FFC752 en petites touches (5 % de l’écran). Police Google Fonts : Public Sans (titres 800, texte 400).

## RELI-08 · Vert moringa & Lin III

*Fond coloré · Premium · Hors des sentiers (audacieuse)* — Un grand aplat vert moringa : la marque est reconnaissable de loin. Le lin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#729D4C` | Vert moringa | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E8E1CA` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#071202` |
| Texte | `#071202` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#E8E1CA` | Lin | 7 % | boutons d’action, une seule couleur pour tous | `#071202` |
| Accent | `#FFC459` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#071202` |
| Surface | `#F2FBED` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1F2C17` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo VILLEGIATURE) : titres **Spectral** 500, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Spectral:wght@500&family=Karla:wght@400;600&display=swap

**Comment faire** : Le vert moringa en fond du haut de page, puis alternez avec des sections lin. Bouton lin, et le jaune soleil une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 6.1:1, bouton 14.6:1.

```css
:root {
  --fond: #729D4C;
  --surface: #F2FBED;
  --texte: #071202;
  --texte-doux: #1F2C17;
  --section: #E8E1CA;
  --sur-section: #071202;
  --bouton: #E8E1CA;
  --sur-bouton: #071202;
  --accent: #FFC459;
  --sur-accent: #071202;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES RELI-08, sans autre couleur ni dégradé. Fond #729D4C, texte #071202, texte secondaire #1F2C17. Sections alternées #E8E1CA (texte #071202). Cartes #F2FBED. Boutons #E8E1CA (texte #071202). Accent #FFC459 en petites touches (5 % de l’écran). Polices Google Fonts : titres Spectral 500, texte Karla 400.

## RELI-09 · Olive nuit & Vert gazon

*Fond blanc · Chaleureuse · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat vert gazon qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7A9800` | Vert gazon | 28 % | bandeaux, sections alternées, pied de page | `#181E09` |
| Texte | `#181E09` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#181E09` | Olive nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FCBD00` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#181E09` |
| Surface | `#F5F7F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5E664E` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo PARCHEMIN) : titres **Libre Caslon Display** 400, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert gazon en haut ou au milieu de page (et en pied de page). Bouton olive nuit, accent jaune soleil sur les badges. Placez le vert gazon derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 17.1:1, bouton 17.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F5F7F1;
  --texte: #181E09;
  --texte-doux: #5E664E;
  --section: #7A9800;
  --sur-section: #181E09;
  --bouton: #181E09;
  --sur-bouton: #FFFFFF;
  --accent: #FCBD00;
  --sur-accent: #181E09;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES RELI-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #181E09, texte secondaire #5E664E. Sections alternées #7A9800 (texte #181E09). Cartes #F5F7F1. Boutons #181E09 (texte #FFFFFF). Accent #FCBD00 en petites touches (4 % de l’écran). Polices Google Fonts : titres Libre Caslon Display 400, texte Source Sans 3 400.

## RELI-10 · Vert sapin & Vert pomme

*Fond blanc · Chaleureuse · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au vert pomme : affirmé sans être bruyant, avec un bouton vert sapin qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#91B74A` | Vert pomme | 28 % | bandeaux, sections alternées, pied de page | `#0C1400` |
| Texte | `#0C1400` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#273700` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC247` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0C1400` |
| Surface | `#F4F8EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#535E43` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo CIVIQUE) : titres **Public Sans** 800, texte **Public Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert pomme en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent jaune soleil sur les badges. Placez le vert pomme derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 18.8:1, bouton 12.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F4F8EE;
  --texte: #0C1400;
  --texte-doux: #535E43;
  --section: #91B74A;
  --sur-section: #0C1400;
  --bouton: #273700;
  --sur-bouton: #FFFFFF;
  --accent: #FFC247;
  --sur-accent: #0C1400;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES RELI-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0C1400, texte secondaire #535E43. Sections alternées #91B74A (texte #0C1400). Cartes #F4F8EE. Boutons #273700 (texte #FFFFFF). Accent #FFC247 en petites touches (4 % de l’écran). Police Google Fonts : Public Sans (titres 800, texte 400).
