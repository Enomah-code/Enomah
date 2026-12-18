# Logistique & transport (LOGI) · famille Bâtiment, industrie & mobilité

Idéal pour : transitaires, livraison, coursiers, fret.

Duos de polices conseillés : SIGNAL (Anton + Barlow), CHANTIER (Archivo Black + Archivo), SERVICE (Familjen Grotesk + Familjen Grotesk).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| LOGI-01 | Bleu indigo & Mandarine | Fond blanc | Sobre | `#FFFFFF` / `#DF7B3B` / `#004C83` |
| LOGI-02 | Mandarine & Vert jade II | Fond blanc | Audacieuse | `#FFFFFF` / `#E28740` / `#E28740` |
| LOGI-03 | Karité & Bleu canard | Fond teinté | Tech | `#EEDCB3` / `#0071AE` / `#DD7E40` |
| LOGI-04 | Pervenche & Lin | Fond coloré | Sobre | `#408FC5` / `#F4E6CF` / `#004514` |
| LOGI-05 | Ocre & Bleu denim | Fond blanc | Audacieuse | `#FFFFFF` / `#00569A` / `#D6812E` |
| LOGI-06 | Cacao & Bleu ciel | Fond profond | Tech | `#510010` / `#64C2FF` / `#63C2FF` |
| LOGI-07 | Bleu indigo & Bleu canard | Fond blanc | Sobre | `#FFFFFF` / `#006998` / `#004869` |
| LOGI-08 | Vert sapin & Bleu glacier IV | Fond profond | Tech · audacieuse | `#073D09` / `#B5DFFB` / `#62C3FE` |
| LOGI-09 | Vert d'eau & Sarcelle II | Fond teinté | Sobre · audacieuse | `#C0E2DC` / `#00766B` / `#240806` |
| LOGI-10 | Vert prairie & Bleu marine | Fond coloré | Tech · audacieuse | `#33A631` / `#003A63` / `#031302` |

## LOGI-01 · Bleu indigo & Mandarine

*Fond blanc · Sobre* — Le blanc laisse toute la place au mandarine : affirmé sans être bruyant, avec un bouton bleu indigo qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#DF7B3B` | Mandarine | 28 % | bandeaux, sections alternées, pied de page | `#23140B` |
| Texte | `#23140B` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004C83` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#009889` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#23140B` |
| Surface | `#FFF4EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6E5B50` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau mandarine en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent vert jade sur les badges. La sobriété vient de la retenue : un seul aplat mandarine par page suffit.

**Lisibilité vérifiée** : texte/fond 17.9:1, bouton 8.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF4EE;
  --texte: #23140B;
  --texte-doux: #6E5B50;
  --section: #DF7B3B;
  --sur-section: #23140B;
  --bouton: #004C83;
  --sur-bouton: #FFFFFF;
  --accent: #009889;
  --sur-accent: #23140B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LOGI-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #23140B, texte secondaire #6E5B50. Sections alternées #DF7B3B (texte #23140B). Cartes #FFF4EE. Boutons #004C83 (texte #FFFFFF). Accent #009889 en petites touches (4 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.

## LOGI-02 · Mandarine & Vert jade II

*Fond blanc · Audacieuse* — Le blanc laisse toute la place au mandarine : affirmé sans être bruyant, avec un bouton mandarine qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E28740` | Mandarine | 28 % | bandeaux, sections alternées, pied de page | `#261001` |
| Texte | `#261001` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#E28740` | Mandarine | 6 % | boutons d’action, une seule couleur pour tous | `#261001` |
| Accent | `#009C9E` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#261001` |
| Surface | `#FCF2EC` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#735844` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo CHANTIER) : titres **Archivo Black** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau mandarine en haut ou au milieu de page (et en pied de page). Bouton mandarine, accent vert jade sur les badges. Osez le titre géant en haut de page et un seul bouton mandarine par écran.

**Lisibilité vérifiée** : texte/fond 18.2:1, bouton 6.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF2EC;
  --texte: #261001;
  --texte-doux: #735844;
  --section: #E28740;
  --sur-section: #261001;
  --bouton: #E28740;
  --sur-bouton: #261001;
  --accent: #009C9E;
  --sur-accent: #261001;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LOGI-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #261001, texte secondaire #735844. Sections alternées #E28740 (texte #261001). Cartes #FCF2EC. Boutons #E28740 (texte #261001). Accent #009C9E en petites touches (4 % de l’écran). Polices Google Fonts : titres Archivo Black 400, texte Archivo 400.

## LOGI-03 · Karité & Bleu canard

*Fond teinté · Tech* — Fond karité pour la lecture, aplats bleu canard pour les moments forts, vert menthe vif pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#EEDCB3` | Karité | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#0071AE` | Bleu canard | 25 % | bandeaux, sections alternées, pied de page | `#E8F5FF` |
| Texte | `#210A00` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#DD7E40` | Mandarine | 7 % | boutons d’action, une seule couleur pour tous | `#210A00` |
| Accent | `#00D879` | Vert menthe vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#210A00` |
| Surface | `#F9F4EA` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#654939` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Gardez le karité comme fond général, une section sur deux en bleu canard. Le bouton mandarine doit être le seul élément de sa couleur. Utilisez le vert menthe vif pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 14.0:1, bouton 6.4:1.

```css
:root {
  --fond: #EEDCB3;
  --surface: #F9F4EA;
  --texte: #210A00;
  --texte-doux: #654939;
  --section: #0071AE;
  --sur-section: #E8F5FF;
  --bouton: #DD7E40;
  --sur-bouton: #210A00;
  --accent: #00D879;
  --sur-accent: #210A00;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LOGI-03, sans autre couleur ni dégradé. Fond #EEDCB3, texte #210A00, texte secondaire #654939. Sections alternées #0071AE (texte #E8F5FF). Cartes #F9F4EA. Boutons #DD7E40 (texte #210A00). Accent #00D879 en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## LOGI-04 · Pervenche & Lin

*Fond coloré · Sobre* — Le pervenche en plein écran fait toute l’identité ; l’ébène donne la force du texte et le lin structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#408FC5` | Pervenche | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F4E6CF` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#000001` |
| Texte | `#000001` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#004514` | Vert forêt | 7 % | boutons d’action, une seule couleur pour tous | `#F8F1E6` |
| Accent | `#70D57F` | Vert menthe vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000001` |
| Surface | `#EFF8FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1A1F29` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Le pervenche en fond du haut de page, puis alternez avec des sections lin. Bouton vert forêt, et le vert menthe vif une seule fois par écran. La sobriété vient de la retenue : un seul aplat lin par page suffit.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 10.1:1.

```css
:root {
  --fond: #408FC5;
  --surface: #EFF8FF;
  --texte: #000001;
  --texte-doux: #1A1F29;
  --section: #F4E6CF;
  --sur-section: #000001;
  --bouton: #004514;
  --sur-bouton: #F8F1E6;
  --accent: #70D57F;
  --sur-accent: #000001;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LOGI-04, sans autre couleur ni dégradé. Fond #408FC5, texte #000001, texte secondaire #1A1F29. Sections alternées #F4E6CF (texte #000001). Cartes #EFF8FF. Boutons #004514 (texte #F8F1E6). Accent #70D57F en petites touches (5 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.

## LOGI-05 · Ocre & Bleu denim

*Fond blanc · Audacieuse* — Le blanc laisse toute la place au bleu denim : affirmé sans être bruyant, avec un bouton ocre qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00569A` | Bleu denim | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0C1E31` | Encre | 12 % | titres et paragraphes |  |
| Bouton | `#D6812E` | Ocre | 6 % | boutons d’action, une seule couleur pour tous | `#0C1E31` |
| Accent | `#00A63A` | Vert prairie | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0C1E31` |
| Surface | `#EDF4FD` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#51657C` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo CHANTIER) : titres **Archivo Black** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu denim en haut ou au milieu de page (et en pied de page). Bouton ocre, accent vert prairie sur les badges. Osez le titre géant en haut de page et un seul bouton ocre par écran.

**Lisibilité vérifiée** : texte/fond 16.9:1, bouton 5.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EDF4FD;
  --texte: #0C1E31;
  --texte-doux: #51657C;
  --section: #00569A;
  --sur-section: #FFFFFF;
  --bouton: #D6812E;
  --sur-bouton: #0C1E31;
  --accent: #00A63A;
  --sur-accent: #0C1E31;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LOGI-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0C1E31, texte secondaire #51657C. Sections alternées #00569A (texte #FFFFFF). Cartes #EDF4FD. Boutons #D6812E (texte #0C1E31). Accent #00A63A en petites touches (4 % de l’écran). Polices Google Fonts : titres Archivo Black 400, texte Archivo 400.

## LOGI-06 · Cacao & Bleu ciel

*Fond profond · Tech* — Le cacao profond crée une ambiance feutrée ; le bleu ciel du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#510010` | Cacao | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#64C2FF` | Bleu ciel | 20 % | bandeaux, sections alternées, pied de page | `#510010` |
| Texte | `#FCF3E0` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#63C2FF` | Bleu ciel | 8 % | boutons d’action, une seule couleur pour tous | `#510010` |
| Accent | `#CAB400` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#510010` |
| Surface | `#6A2429` | Bordeaux | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#ADA593` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Fond cacao partout, sections bleu ciel pour les témoignages ou les prix. Le bouton bleu ciel est la seule zone claire et vive. Utilisez le moutarde pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 14.0:1, bouton 7.9:1.

```css
:root {
  --fond: #510010;
  --surface: #6A2429;
  --texte: #FCF3E0;
  --texte-doux: #ADA593;
  --section: #64C2FF;
  --sur-section: #510010;
  --bouton: #63C2FF;
  --sur-bouton: #510010;
  --accent: #CAB400;
  --sur-accent: #510010;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LOGI-06, sans autre couleur ni dégradé. Fond #510010, texte #FCF3E0, texte secondaire #ADA593. Sections alternées #64C2FF (texte #510010). Cartes #6A2429. Boutons #63C2FF (texte #510010). Accent #CAB400 en petites touches (5 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.

## LOGI-07 · Bleu indigo & Bleu canard

*Fond blanc · Sobre* — Le blanc laisse toute la place au bleu canard : affirmé sans être bruyant, avec un bouton bleu indigo qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#006998` | Bleu canard | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0A1820` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#004869` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#339F55` | Vert prairie | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0A1820` |
| Surface | `#EEF8FE` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#50606A` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu canard en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent vert prairie sur les badges. La sobriété vient de la retenue : un seul aplat bleu canard par page suffit.

**Lisibilité vérifiée** : texte/fond 18.0:1, bouton 9.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF8FE;
  --texte: #0A1820;
  --texte-doux: #50606A;
  --section: #006998;
  --sur-section: #FFFFFF;
  --bouton: #004869;
  --sur-bouton: #FFFFFF;
  --accent: #339F55;
  --sur-accent: #0A1820;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LOGI-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0A1820, texte secondaire #50606A. Sections alternées #006998 (texte #FFFFFF). Cartes #EEF8FE. Boutons #004869 (texte #FFFFFF). Accent #339F55 en petites touches (4 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## LOGI-08 · Vert sapin & Bleu glacier IV

*Fond profond · Tech · Hors des sentiers (audacieuse)* — Le vert sapin pose une atmosphère de soirée ; le texte menthe pâle reste confortable et l’abricot signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#073D09` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#B5DFFB` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#073D09` |
| Texte | `#E9F7E8` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#62C3FE` | Bleu ciel | 8 % | boutons d’action, une seule couleur pour tous | `#073D09` |
| Accent | `#FFBC8D` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#073D09` |
| Surface | `#265225` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A0AEA0` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo CHANTIER) : titres **Archivo Black** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections bleu glacier pour les témoignages ou les prix. Le bouton bleu ciel est la seule zone claire et vive. Utilisez l’abricot pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 11.3:1, bouton 6.4:1.

```css
:root {
  --fond: #073D09;
  --surface: #265225;
  --texte: #E9F7E8;
  --texte-doux: #A0AEA0;
  --section: #B5DFFB;
  --sur-section: #073D09;
  --bouton: #62C3FE;
  --sur-bouton: #073D09;
  --accent: #FFBC8D;
  --sur-accent: #073D09;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LOGI-08, sans autre couleur ni dégradé. Fond #073D09, texte #E9F7E8, texte secondaire #A0AEA0. Sections alternées #B5DFFB (texte #073D09). Cartes #265225. Boutons #62C3FE (texte #073D09). Accent #FFBC8D en petites touches (5 % de l’écran). Polices Google Fonts : titres Archivo Black 400, texte Archivo 400.

## LOGI-09 · Vert d'eau & Sarcelle II

*Fond teinté · Sobre · Hors des sentiers (audacieuse)* — Un fond vert d’eau, doux mais coloré, porte un texte bordeaux nuit très lisible ; le sarcelle s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C0E2DC` | Vert d'eau | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00766B` | Sarcelle | 25 % | bandeaux, sections alternées, pied de page | `#FFF3E3` |
| Texte | `#240806` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#240806` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FFF3E3` |
| Accent | `#EBCA36` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#240806` |
| Surface | `#F2FAF8` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#684541` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Gardez le vert d’eau comme fond général, une section sur deux en sarcelle. Le bouton bordeaux nuit doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat sarcelle par page suffit.

**Lisibilité vérifiée** : texte/fond 13.6:1, bouton 17.2:1.

```css
:root {
  --fond: #C0E2DC;
  --surface: #F2FAF8;
  --texte: #240806;
  --texte-doux: #684541;
  --section: #00766B;
  --sur-section: #FFF3E3;
  --bouton: #240806;
  --sur-bouton: #FFF3E3;
  --accent: #EBCA36;
  --sur-accent: #240806;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LOGI-09, sans autre couleur ni dégradé. Fond #C0E2DC, texte #240806, texte secondaire #684541. Sections alternées #00766B (texte #FFF3E3). Cartes #F2FAF8. Boutons #240806 (texte #FFF3E3). Accent #EBCA36 en petites touches (5 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.

## LOGI-10 · Vert prairie & Bleu marine

*Fond coloré · Tech · Hors des sentiers (audacieuse)* — Le vert prairie occupe l’espace comme une affiche ; le pêche n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#33A631` | Vert prairie | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003A63` | Bleu marine | 20 % | bandeaux, sections alternées, pied de page | `#FCF5E5` |
| Texte | `#031302` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#031302` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#FCF5E5` |
| Accent | `#FFC092` | Pêche | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#031302` |
| Surface | `#EDF8EC` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#192C17` | Vert nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Le vert prairie en fond du haut de page, puis alternez avec des sections bleu marine. Bouton ébène, et le pêche une seule fois par écran. Utilisez le pêche pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 17.6:1.

```css
:root {
  --fond: #33A631;
  --surface: #EDF8EC;
  --texte: #031302;
  --texte-doux: #192C17;
  --section: #003A63;
  --sur-section: #FCF5E5;
  --bouton: #031302;
  --sur-bouton: #FCF5E5;
  --accent: #FFC092;
  --sur-accent: #031302;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES LOGI-10, sans autre couleur ni dégradé. Fond #33A631, texte #031302, texte secondaire #192C17. Sections alternées #003A63 (texte #FCF5E5). Cartes #EDF8EC. Boutons #031302 (texte #FCF5E5). Accent #FFC092 en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).
