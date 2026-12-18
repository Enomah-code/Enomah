# Université & recherche (UNIV) · famille Éducation & formation

Idéal pour : universités, grandes écoles, instituts.

Duos de polices conseillés : PARCHEMIN (Libre Caslon Display + Source Sans 3), GAZETTE (Newsreader + Newsreader), TOGE (DM Serif Display + Libre Franklin).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| UNIV-01 | Eucalyptus & Pêche pâle | Fond coloré | Premium | `#559579` / `#FCE8D4` / `#FCE8D4` |
| UNIV-02 | Lin & Acajou II | Fond teinté | Sobre | `#E9DCC8` / `#773636` / `#0C366D` |
| UNIV-03 | Bleu marine & Aubergine | Fond blanc | Premium | `#FFFFFF` / `#45111F` / `#003662` |
| UNIV-04 | Vert nuit & Ocre II | Fond profond | Sobre | `#002519` / `#C09568` / `#8FB8F5` |
| UNIV-05 | Sable & Vert émeraude | Fond teinté | Premium | `#EAD6C1` / `#418063` / `#271B0E` |
| UNIV-06 | Bleu indigo & Bordeaux | Fond blanc | Sobre | `#FFFFFF` / `#5F2125` / `#154E92` |
| UNIV-07 | Bordeaux nuit & Chocolat | Fond blanc | Premium | `#FFFFFF` / `#531718` / `#200707` |
| UNIV-08 | Vert sapin & Bleu horizon IV | Fond profond | Premium · audacieuse | `#1F340C` / `#83A8D7` / `#A0CAFF` |
| UNIV-09 | Bleu horizon & Bordeaux nuit | Fond coloré | Premium · audacieuse | `#72A2CB` / `#391214` / `#391214` |
| UNIV-10 | Bleu indigo & Vert palmier | Fond blanc | Premium · audacieuse | `#FFFFFF` / `#2B5D11` / `#0D3E80` |

## UNIV-01 · Eucalyptus & Pêche pâle

*Fond coloré · Premium* — L’eucalyptus en plein écran fait toute l’identité ; l’ébène donne la force du texte et le pêche pâle structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#559579` | Eucalyptus | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FCE8D4` | Pêche pâle | 20 % | bandeaux, sections alternées, pied de page | `#000000` |
| Texte | `#000000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#FCE8D4` | Pêche pâle | 7 % | boutons d’action, une seule couleur pour tous | `#000000` |
| Accent | `#0667C8` | Bleu cobalt | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#EDFDF4` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1A1A1A` | Brun nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo PARCHEMIN) : titres **Libre Caslon Display** 400, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : L’eucalyptus en fond du haut de page, puis alternez avec des sections pêche pâle. Bouton pêche pâle, et le bleu cobalt une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 17.6:1.

```css
:root {
  --fond: #559579;
  --surface: #EDFDF4;
  --texte: #000000;
  --texte-doux: #1A1A1A;
  --section: #FCE8D4;
  --sur-section: #000000;
  --bouton: #FCE8D4;
  --sur-bouton: #000000;
  --accent: #0667C8;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES UNIV-01, sans autre couleur ni dégradé. Fond #559579, texte #000000, texte secondaire #1A1A1A. Sections alternées #FCE8D4 (texte #000000). Cartes #EDFDF4. Boutons #FCE8D4 (texte #000000). Accent #0667C8 en petites touches (5 % de l’écran). Polices Google Fonts : titres Libre Caslon Display 400, texte Source Sans 3 400.

## UNIV-02 · Lin & Acajou II

*Fond teinté · Sobre* — Un fond lin, doux mais coloré, porte un texte bleu abysse très lisible ; l’acajou s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E9DCC8` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#773636` | Acajou | 25 % | bandeaux, sections alternées, pied de page | `#FFF2F1` |
| Texte | `#081528` | Bleu abysse | 13 % | titres et paragraphes |  |
| Bouton | `#0C366D` | Bleu marine | 7 % | boutons d’action, une seule couleur pour tous | `#FFF2F1` |
| Accent | `#FFBC5D` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#081528` |
| Surface | `#F7F3EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#44546B` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en acajou. Le bouton bleu marine doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat acajou par page suffit.

**Lisibilité vérifiée** : texte/fond 13.5:1, bouton 10.9:1.

```css
:root {
  --fond: #E9DCC8;
  --surface: #F7F3EE;
  --texte: #081528;
  --texte-doux: #44546B;
  --section: #773636;
  --sur-section: #FFF2F1;
  --bouton: #0C366D;
  --sur-bouton: #FFF2F1;
  --accent: #FFBC5D;
  --sur-accent: #081528;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES UNIV-02, sans autre couleur ni dégradé. Fond #E9DCC8, texte #081528, texte secondaire #44546B. Sections alternées #773636 (texte #FFF2F1). Cartes #F7F3EE. Boutons #0C366D (texte #FFF2F1). Accent #FFBC5D en petites touches (5 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## UNIV-03 · Bleu marine & Aubergine

*Fond blanc · Premium* — Le blanc laisse toute la place au aubergine : affirmé sans être bruyant, avec un bouton bleu marine qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#45111F` | Aubergine | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#291116` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#003662` | Bleu marine | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC46C` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#291116` |
| Surface | `#FDF1F3` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#75575C` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau aubergine en haut ou au milieu de page (et en pied de page). Bouton bleu marine, accent jaune soleil sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 17.7:1, bouton 12.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FDF1F3;
  --texte: #291116;
  --texte-doux: #75575C;
  --section: #45111F;
  --sur-section: #FFFFFF;
  --bouton: #003662;
  --sur-bouton: #FFFFFF;
  --accent: #FFC46C;
  --sur-accent: #291116;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES UNIV-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #291116, texte secondaire #75575C. Sections alternées #45111F (texte #FFFFFF). Cartes #FDF1F3. Boutons #003662 (texte #FFFFFF). Accent #FFC46C en petites touches (4 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## UNIV-04 · Vert nuit & Ocre II

*Fond profond · Sobre* — Le vert nuit profond crée une ambiance feutrée ; le bleu lavande du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002519` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C09568` | Ocre | 20 % | bandeaux, sections alternées, pied de page | `#002519` |
| Texte | `#E9F7F1` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#8FB8F5` | Bleu lavande | 8 % | boutons d’action, une seule couleur pour tous | `#002519` |
| Accent | `#2A6BC7` | Bleu cobalt | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#E9F7F1` |
| Surface | `#1A392D` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#98A59F` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo PARCHEMIN) : titres **Libre Caslon Display** 400, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections ocre pour les témoignages ou les prix. Le bouton bleu lavande est la seule zone claire et vive. La sobriété vient de la retenue : un seul aplat ocre par page suffit.

**Lisibilité vérifiée** : texte/fond 14.9:1, bouton 8.1:1.

```css
:root {
  --fond: #002519;
  --surface: #1A392D;
  --texte: #E9F7F1;
  --texte-doux: #98A59F;
  --section: #C09568;
  --sur-section: #002519;
  --bouton: #8FB8F5;
  --sur-bouton: #002519;
  --accent: #2A6BC7;
  --sur-accent: #E9F7F1;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES UNIV-04, sans autre couleur ni dégradé. Fond #002519, texte #E9F7F1, texte secondaire #98A59F. Sections alternées #C09568 (texte #002519). Cartes #1A392D. Boutons #8FB8F5 (texte #002519). Accent #2A6BC7 en petites touches (5 % de l’écran). Polices Google Fonts : titres Libre Caslon Display 400, texte Source Sans 3 400.

## UNIV-05 · Sable & Vert émeraude

*Fond teinté · Premium* — Un fond sable, doux mais coloré, porte un texte brun nuit très lisible ; le vert émeraude s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#EAD6C1` | Sable | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#418063` | Vert émeraude | 25 % | bandeaux, sections alternées, pied de page | `#FFFDF8` |
| Texte | `#271B0E` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#271B0E` | Brun nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FBF0E2` |
| Accent | `#0085CC` | Bleu azur | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#FAF5EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#645647` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Gardez le sable comme fond général, une section sur deux en vert émeraude. Le bouton brun nuit doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 11.9:1, bouton 14.9:1.

```css
:root {
  --fond: #EAD6C1;
  --surface: #FAF5EF;
  --texte: #271B0E;
  --texte-doux: #645647;
  --section: #418063;
  --sur-section: #FFFDF8;
  --bouton: #271B0E;
  --sur-bouton: #FBF0E2;
  --accent: #0085CC;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES UNIV-05, sans autre couleur ni dégradé. Fond #EAD6C1, texte #271B0E, texte secondaire #645647. Sections alternées #418063 (texte #FFFDF8). Cartes #FAF5EF. Boutons #271B0E (texte #FBF0E2). Accent #0085CC en petites touches (5 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## UNIV-06 · Bleu indigo & Bordeaux

*Fond blanc · Sobre* — Le blanc laisse toute la place au bordeaux : affirmé sans être bruyant, avec un bouton bleu indigo qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#5F2125` | Bordeaux | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#310E10` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#154E92` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC571` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#310E10` |
| Surface | `#FEF4F4` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#7F5554` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo PARCHEMIN) : titres **Libre Caslon Display** 400, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bordeaux en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent jaune soleil sur les badges. La sobriété vient de la retenue : un seul aplat bordeaux par page suffit.

**Lisibilité vérifiée** : texte/fond 17.5:1, bouton 8.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF4F4;
  --texte: #310E10;
  --texte-doux: #7F5554;
  --section: #5F2125;
  --sur-section: #FFFFFF;
  --bouton: #154E92;
  --sur-bouton: #FFFFFF;
  --accent: #FFC571;
  --sur-accent: #310E10;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES UNIV-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #310E10, texte secondaire #7F5554. Sections alternées #5F2125 (texte #FFFFFF). Cartes #FEF4F4. Boutons #154E92 (texte #FFFFFF). Accent #FFC571 en petites touches (4 % de l’écran). Polices Google Fonts : titres Libre Caslon Display 400, texte Source Sans 3 400.

## UNIV-07 · Bordeaux nuit & Chocolat

*Fond blanc · Premium* — Le blanc laisse toute la place au chocolat : affirmé sans être bruyant, avec un bouton bordeaux nuit qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#531718` | Chocolat | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#200707` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#200707` | Bordeaux nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC280` | Pêche | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#200707` |
| Surface | `#FCF3F3` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#704F4D` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau chocolat en haut ou au milieu de page (et en pied de page). Bouton bordeaux nuit, accent pêche sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 19.2:1, bouton 19.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF3F3;
  --texte: #200707;
  --texte-doux: #704F4D;
  --section: #531718;
  --sur-section: #FFFFFF;
  --bouton: #200707;
  --sur-bouton: #FFFFFF;
  --accent: #FFC280;
  --sur-accent: #200707;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES UNIV-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #200707, texte secondaire #704F4D. Sections alternées #531718 (texte #FFFFFF). Cartes #FCF3F3. Boutons #200707 (texte #FFFFFF). Accent #FFC280 en petites touches (4 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.

## UNIV-08 · Vert sapin & Bleu horizon IV

*Fond profond · Premium · Hors des sentiers (audacieuse)* — Le vert sapin pose une atmosphère de soirée ; le texte vert pâle reste confortable et le jaune soleil signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#1F340C` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#83A8D7` | Bleu horizon | 20 % | bandeaux, sections alternées, pied de page | `#1F340C` |
| Texte | `#EEF6E9` | Vert pâle | 12 % | titres et paragraphes |  |
| Bouton | `#A0CAFF` | Bleu ciel | 8 % | boutons d’action, une seule couleur pour tous | `#1F340C` |
| Accent | `#FFBC50` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1F340C` |
| Surface | `#344825` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A3AB9E` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo GAZETTE) : titres **Newsreader** 500, texte **Newsreader** 400. Lien : https://fonts.googleapis.com/css2?family=Newsreader:wght@400;500;600&display=swap

**Comment faire** : Fond vert sapin partout, sections bleu horizon pour les témoignages ou les prix. Le bouton bleu ciel est la seule zone claire et vive. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 12.2:1, bouton 8.0:1.

```css
:root {
  --fond: #1F340C;
  --surface: #344825;
  --texte: #EEF6E9;
  --texte-doux: #A3AB9E;
  --section: #83A8D7;
  --sur-section: #1F340C;
  --bouton: #A0CAFF;
  --sur-bouton: #1F340C;
  --accent: #FFBC50;
  --sur-accent: #1F340C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES UNIV-08, sans autre couleur ni dégradé. Fond #1F340C, texte #EEF6E9, texte secondaire #A3AB9E. Sections alternées #83A8D7 (texte #1F340C). Cartes #344825. Boutons #A0CAFF (texte #1F340C). Accent #FFBC50 en petites touches (5 % de l’écran). Police Google Fonts : Newsreader (titres 500, texte 400).

## UNIV-09 · Bleu horizon & Bordeaux nuit

*Fond coloré · Premium · Hors des sentiers (audacieuse)* — Un grand aplat bleu horizon : la marque est reconnaissable de loin. Le bordeaux nuit calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#72A2CB` | Bleu horizon | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#391214` | Bordeaux nuit | 20 % | bandeaux, sections alternées, pied de page | `#FAF1DD` |
| Texte | `#082133` | Bleu nuit | 13 % | titres et paragraphes |  |
| Bouton | `#391214` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FAF1DD` |
| Accent | `#FFAE78` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#082133` |
| Surface | `#EFF7FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1C3548` | Bleu marine | — | légendes, dates, textes secondaires |  |

**Polices** (duo PARCHEMIN) : titres **Libre Caslon Display** 400, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Le bleu horizon en fond du haut de page, puis alternez avec des sections bordeaux nuit. Bouton bordeaux nuit, et l’abricot une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 6.1:1, bouton 14.7:1.

```css
:root {
  --fond: #72A2CB;
  --surface: #EFF7FF;
  --texte: #082133;
  --texte-doux: #1C3548;
  --section: #391214;
  --sur-section: #FAF1DD;
  --bouton: #391214;
  --sur-bouton: #FAF1DD;
  --accent: #FFAE78;
  --sur-accent: #082133;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES UNIV-09, sans autre couleur ni dégradé. Fond #72A2CB, texte #082133, texte secondaire #1C3548. Sections alternées #391214 (texte #FAF1DD). Cartes #EFF7FF. Boutons #391214 (texte #FAF1DD). Accent #FFAE78 en petites touches (5 % de l’écran). Polices Google Fonts : titres Libre Caslon Display 400, texte Source Sans 3 400.

## UNIV-10 · Bleu indigo & Vert palmier

*Fond blanc · Premium · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat vert palmier qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#2B5D11` | Vert palmier | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#161E12` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#0D3E80` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFBE21` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#161E12` |
| Surface | `#F3F9F1` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5C6557` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo TOGE) : titres **DM Serif Display** 400, texte **Libre Franklin** 400. Lien : https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Libre+Franklin:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert palmier en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent jaune soleil sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 17.1:1, bouton 10.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F3F9F1;
  --texte: #161E12;
  --texte-doux: #5C6557;
  --section: #2B5D11;
  --sur-section: #FFFFFF;
  --bouton: #0D3E80;
  --sur-bouton: #FFFFFF;
  --accent: #FFBE21;
  --sur-accent: #161E12;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES UNIV-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #161E12, texte secondaire #5C6557. Sections alternées #2B5D11 (texte #FFFFFF). Cartes #F3F9F1. Boutons #0D3E80 (texte #FFFFFF). Accent #FFBE21 en petites touches (4 % de l’écran). Polices Google Fonts : titres DM Serif Display 400, texte Libre Franklin 400.
