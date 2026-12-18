# BTP & construction (BTPC) · famille Bâtiment, industrie & mobilité

Idéal pour : entreprises du BTP, quincailleries.

Duos de polices conseillés : CHANTIER (Archivo Black + Archivo), SIGNAL (Anton + Barlow), ATELIER (Big Shoulders Display + IBM Plex Sans).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| BTPC-01 | Olive nuit & Jaune soleil | Fond blanc | Audacieuse | `#FFFFFF` / `#F1C652` / `#231D0E` |
| BTPC-02 | Pervenche & Jaune soleil | Fond coloré | Sobre | `#5C8DBE` / `#E2BF47` / `#000003` |
| BTPC-03 | Vanille & Jaune soleil | Fond teinté | Solaire | `#EFE9C1` / `#D3C148` / `#232010` |
| BTPC-04 | Bleu denim & Jaune soleil | Fond blanc | Audacieuse | `#FFFFFF` / `#E1BB44` / `#00598C` |
| BTPC-05 | Bleu glacier & Bleu canard | Fond teinté | Sobre | `#CCE7FE` / `#146CA2` / `#E08340` |
| BTPC-06 | Vanille & Bleu canard | Fond teinté | Solaire | `#F8DFB8` / `#007DAC` / `#00587A` |
| BTPC-07 | Bleu denim & Bleu azur | Fond blanc | Audacieuse | `#FFFFFF` / `#1278C9` / `#005696` |
| BTPC-08 | Vert sapin & Lin | Fond profond | Solaire · audacieuse | `#003005` / `#F3E6CA` / `#4EC1FF` |
| BTPC-09 | Vert pomme & Jaune soleil | Fond coloré | Solaire · audacieuse | `#5BBF41` / `#E2C54D` / `#004462` |
| BTPC-10 | Vert palmier & Vert pomme | Fond blanc | Solaire · audacieuse | `#FFFFFF` / `#67C537` / `#276100` |

## BTPC-01 · Olive nuit & Jaune soleil

*Fond blanc · Audacieuse* — Le blanc laisse toute la place au jaune soleil : affirmé sans être bruyant, avec un bouton olive nuit qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F1C652` | Jaune soleil | 28 % | bandeaux, sections alternées, pied de page | `#231D0E` |
| Texte | `#231D0E` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#231D0E` | Olive nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC095` | Pêche | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#231D0E` |
| Surface | `#F8F5EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6A6352` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo CHANTIER) : titres **Archivo Black** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau jaune soleil en haut ou au milieu de page (et en pied de page). Bouton olive nuit, accent pêche sur les badges. Osez le titre géant en haut de page et un seul bouton olive nuit par écran.

**Lisibilité vérifiée** : texte/fond 16.8:1, bouton 16.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F8F5EF;
  --texte: #231D0E;
  --texte-doux: #6A6352;
  --section: #F1C652;
  --sur-section: #231D0E;
  --bouton: #231D0E;
  --sur-bouton: #FFFFFF;
  --accent: #FFC095;
  --sur-accent: #231D0E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BTPC-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #231D0E, texte secondaire #6A6352. Sections alternées #F1C652 (texte #231D0E). Cartes #F8F5EF. Boutons #231D0E (texte #FFFFFF). Accent #FFC095 en petites touches (4 % de l’écran). Polices Google Fonts : titres Archivo Black 400, texte Archivo 400.

## BTPC-02 · Pervenche & Jaune soleil

*Fond coloré · Sobre* — Le pervenche en plein écran fait toute l’identité ; l’ébène donne la force du texte et le jaune soleil structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#5C8DBE` | Pervenche | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E2BF47` | Jaune soleil | 20 % | bandeaux, sections alternées, pied de page | `#000003` |
| Texte | `#000003` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000003` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#EFF6FF` |
| Accent | `#FFBE9A` | Pêche | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000003` |
| Surface | `#F3F9FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1A2130` | Bleu nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Le pervenche en fond du haut de page, puis alternez avec des sections jaune soleil. Bouton ébène, et le pêche une seule fois par écran. La sobriété vient de la retenue : un seul aplat jaune soleil par page suffit.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 19.3:1.

```css
:root {
  --fond: #5C8DBE;
  --surface: #F3F9FF;
  --texte: #000003;
  --texte-doux: #1A2130;
  --section: #E2BF47;
  --sur-section: #000003;
  --bouton: #000003;
  --sur-bouton: #EFF6FF;
  --accent: #FFBE9A;
  --sur-accent: #000003;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BTPC-02, sans autre couleur ni dégradé. Fond #5C8DBE, texte #000003, texte secondaire #1A2130. Sections alternées #E2BF47 (texte #000003). Cartes #F3F9FF. Boutons #000003 (texte #EFF6FF). Accent #FFBE9A en petites touches (5 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.

## BTPC-03 · Vanille & Jaune soleil

*Fond teinté · Solaire* — Le vanille donne à la page une douceur colorée : elle respire, et le jaune soleil donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#EFE9C1` | Vanille | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D3C148` | Jaune soleil | 25 % | bandeaux, sections alternées, pied de page | `#232010` |
| Texte | `#232010` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#232010` | Olive nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FCF5E0` |
| Accent | `#FFA776` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#232010` |
| Surface | `#F9F8EE` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#625F4D` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Gardez le vanille comme fond général, une section sur deux en jaune soleil. Le bouton olive nuit doit être le seul élément de sa couleur. Alternez des sections jaune soleil et vanille pour rythmer la page ; l’abricot fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 13.3:1, bouton 15.0:1.

```css
:root {
  --fond: #EFE9C1;
  --surface: #F9F8EE;
  --texte: #232010;
  --texte-doux: #625F4D;
  --section: #D3C148;
  --sur-section: #232010;
  --bouton: #232010;
  --sur-bouton: #FCF5E0;
  --accent: #FFA776;
  --sur-accent: #232010;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BTPC-03, sans autre couleur ni dégradé. Fond #EFE9C1, texte #232010, texte secondaire #625F4D. Sections alternées #D3C148 (texte #232010). Cartes #F9F8EE. Boutons #232010 (texte #FCF5E0). Accent #FFA776 en petites touches (5 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.

## BTPC-04 · Bleu denim & Jaune soleil

*Fond blanc · Audacieuse* — Blanc pour lire, jaune soleil pour marquer, abricot pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E1BB44` | Jaune soleil | 28 % | bandeaux, sections alternées, pied de page | `#150F00` |
| Texte | `#150F00` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#00598C` | Bleu denim | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFB895` | Abricot | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#150F00` |
| Surface | `#F7F4EA` | Albâtre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5F5842` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo CHANTIER) : titres **Archivo Black** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau jaune soleil en haut ou au milieu de page (et en pied de page). Bouton bleu denim, accent abricot sur les badges. Osez le titre géant en haut de page et un seul bouton bleu denim par écran.

**Lisibilité vérifiée** : texte/fond 19.1:1, bouton 7.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F7F4EA;
  --texte: #150F00;
  --texte-doux: #5F5842;
  --section: #E1BB44;
  --sur-section: #150F00;
  --bouton: #00598C;
  --sur-bouton: #FFFFFF;
  --accent: #FFB895;
  --sur-accent: #150F00;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BTPC-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #150F00, texte secondaire #5F5842. Sections alternées #E1BB44 (texte #150F00). Cartes #F7F4EA. Boutons #00598C (texte #FFFFFF). Accent #FFB895 en petites touches (4 % de l’écran). Polices Google Fonts : titres Archivo Black 400, texte Archivo 400.

## BTPC-05 · Bleu glacier & Bleu canard

*Fond teinté · Sobre* — Un fond bleu glacier, doux mais coloré, porte un texte brun nuit très lisible ; le bleu canard s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CCE7FE` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#146CA2` | Bleu canard | 25 % | bandeaux, sections alternées, pied de page | `#FFF5E7` |
| Texte | `#2A190E` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#E08340` | Mandarine | 7 % | boutons d’action, une seule couleur pour tous | `#2A190E` |
| Accent | `#CAB500` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2A190E` |
| Surface | `#EFF6FC` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6B564A` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en bleu canard. Le bouton mandarine doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat bleu canard par page suffit.

**Lisibilité vérifiée** : texte/fond 13.2:1, bouton 6.0:1.

```css
:root {
  --fond: #CCE7FE;
  --surface: #EFF6FC;
  --texte: #2A190E;
  --texte-doux: #6B564A;
  --section: #146CA2;
  --sur-section: #FFF5E7;
  --bouton: #E08340;
  --sur-bouton: #2A190E;
  --accent: #CAB500;
  --sur-accent: #2A190E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BTPC-05, sans autre couleur ni dégradé. Fond #CCE7FE, texte #2A190E, texte secondaire #6B564A. Sections alternées #146CA2 (texte #FFF5E7). Cartes #EFF6FC. Boutons #E08340 (texte #2A190E). Accent #CAB500 en petites touches (5 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.

## BTPC-06 · Vanille & Bleu canard

*Fond teinté · Solaire* — Fond vanille pour la lecture, aplats bleu canard pour les moments forts, jaune soleil pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F8DFB8` | Vanille | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#007DAC` | Bleu canard | 25 % | bandeaux, sections alternées, pied de page | `#FFFDF8` |
| Texte | `#1F0B00` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#00587A` | Bleu pétrole | 7 % | boutons d’action, une seule couleur pour tous | `#E7F6FF` |
| Accent | `#E5CF32` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1F0B00` |
| Surface | `#FAF4EA` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#644B3A` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo CHANTIER) : titres **Archivo Black** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;600&display=swap

**Comment faire** : Gardez le vanille comme fond général, une section sur deux en bleu canard. Le bouton bleu pétrole doit être le seul élément de sa couleur. Alternez des sections bleu canard et vanille pour rythmer la page ; le jaune soleil fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 14.7:1, bouton 7.1:1.

```css
:root {
  --fond: #F8DFB8;
  --surface: #FAF4EA;
  --texte: #1F0B00;
  --texte-doux: #644B3A;
  --section: #007DAC;
  --sur-section: #FFFDF8;
  --bouton: #00587A;
  --sur-bouton: #E7F6FF;
  --accent: #E5CF32;
  --sur-accent: #1F0B00;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BTPC-06, sans autre couleur ni dégradé. Fond #F8DFB8, texte #1F0B00, texte secondaire #644B3A. Sections alternées #007DAC (texte #FFFDF8). Cartes #FAF4EA. Boutons #00587A (texte #E7F6FF). Accent #E5CF32 en petites touches (5 % de l’écran). Polices Google Fonts : titres Archivo Black 400, texte Archivo 400.

## BTPC-07 · Bleu denim & Bleu azur

*Fond blanc · Audacieuse* — Le blanc laisse toute la place au bleu azur : affirmé sans être bruyant, avec un bouton bleu denim qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#1278C9` | Bleu azur | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#08121C` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#005696` | Bleu denim | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC28F` | Pêche | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#08121C` |
| Surface | `#F2F7FC` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4F5B68` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu azur en haut ou au milieu de page (et en pied de page). Bouton bleu denim, accent pêche sur les badges. Osez le titre géant en haut de page et un seul bouton bleu denim par écran.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 7.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F2F7FC;
  --texte: #08121C;
  --texte-doux: #4F5B68;
  --section: #1278C9;
  --sur-section: #FFFFFF;
  --bouton: #005696;
  --sur-bouton: #FFFFFF;
  --accent: #FFC28F;
  --sur-accent: #08121C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BTPC-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #08121C, texte secondaire #4F5B68. Sections alternées #1278C9 (texte #FFFFFF). Cartes #F2F7FC. Boutons #005696 (texte #FFFFFF). Accent #FFC28F en petites touches (4 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.

## BTPC-08 · Vert sapin & Lin

*Fond profond · Solaire · Hors des sentiers (audacieuse)* — Le vert sapin profond crée une ambiance feutrée ; le bleu ciel du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#003005` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F3E6CA` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#003005` |
| Texte | `#F8F1E3` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#4EC1FF` | Bleu ciel | 8 % | boutons d’action, une seule couleur pour tous | `#003005` |
| Accent | `#008BC3` | Bleu azur | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#1C441E` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AAA396` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections lin pour les témoignages ou les prix. Le bouton bleu ciel est la seule zone claire et vive. Alternez des sections lin et vert sapin pour rythmer la page ; le bleu azur fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 13.1:1, bouton 7.3:1.

```css
:root {
  --fond: #003005;
  --surface: #1C441E;
  --texte: #F8F1E3;
  --texte-doux: #AAA396;
  --section: #F3E6CA;
  --sur-section: #003005;
  --bouton: #4EC1FF;
  --sur-bouton: #003005;
  --accent: #008BC3;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BTPC-08, sans autre couleur ni dégradé. Fond #003005, texte #F8F1E3, texte secondaire #AAA396. Sections alternées #F3E6CA (texte #003005). Cartes #1C441E. Boutons #4EC1FF (texte #003005). Accent #008BC3 en petites touches (5 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.

## BTPC-09 · Vert pomme & Jaune soleil

*Fond coloré · Solaire · Hors des sentiers (audacieuse)* — Le vert pomme occupe l’espace comme une affiche ; le bleu canard n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#5BBF41` | Vert pomme | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E2C54D` | Jaune soleil | 20 % | bandeaux, sections alternées, pied de page | `#141E11` |
| Texte | `#141E11` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#004462` | Bleu marine | 7 % | boutons d’action, une seule couleur pour tous | `#EEFAEB` |
| Accent | `#0079AA` | Bleu canard | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#EEF9EC` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#344031` | Vert sapin | — | légendes, dates, textes secondaires |  |

**Polices** (duo CHANTIER) : titres **Archivo Black** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;600&display=swap

**Comment faire** : Le vert pomme en fond du haut de page, puis alternez avec des sections jaune soleil. Bouton bleu marine, et le bleu canard une seule fois par écran. Alternez des sections jaune soleil et vert pomme pour rythmer la page ; le bleu canard fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 7.3:1, bouton 9.7:1.

```css
:root {
  --fond: #5BBF41;
  --surface: #EEF9EC;
  --texte: #141E11;
  --texte-doux: #344031;
  --section: #E2C54D;
  --sur-section: #141E11;
  --bouton: #004462;
  --sur-bouton: #EEFAEB;
  --accent: #0079AA;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BTPC-09, sans autre couleur ni dégradé. Fond #5BBF41, texte #141E11, texte secondaire #344031. Sections alternées #E2C54D (texte #141E11). Cartes #EEF9EC. Boutons #004462 (texte #EEFAEB). Accent #0079AA en petites touches (5 % de l’écran). Polices Google Fonts : titres Archivo Black 400, texte Archivo 400.

## BTPC-10 · Vert palmier & Vert pomme

*Fond blanc · Solaire · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au vert pomme : affirmé sans être bruyant, avec un bouton vert palmier qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#67C537` | Vert pomme | 28 % | bandeaux, sections alternées, pied de page | `#081A02` |
| Texte | `#081A02` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#276100` | Vert palmier | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#0075BD` | Bleu canard | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#F3F8F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4F6446` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert pomme en haut ou au milieu de page (et en pied de page). Bouton vert palmier, accent bleu canard sur les badges. Alternez des sections vert pomme et blanc pour rythmer la page ; le bleu canard fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 18.1:1, bouton 7.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F3F8F1;
  --texte: #081A02;
  --texte-doux: #4F6446;
  --section: #67C537;
  --sur-section: #081A02;
  --bouton: #276100;
  --sur-bouton: #FFFFFF;
  --accent: #0075BD;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BTPC-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #081A02, texte secondaire #4F6446. Sections alternées #67C537 (texte #081A02). Cartes #F3F8F1. Boutons #276100 (texte #FFFFFF). Accent #0075BD en petites touches (4 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.
