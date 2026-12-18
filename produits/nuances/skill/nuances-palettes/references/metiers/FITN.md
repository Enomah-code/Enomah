# Fitness & salle de sport (FITN) · famille Santé & bien-être

Idéal pour : salles de sport, coachs sportifs, crossfit.

Duos de polices conseillés : TRIBUNE (Bebas Neue + Archivo), TERRAIN (Dela Gothic One + Space Grotesk), CHANTIER (Archivo Black + Archivo).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| FITN-01 | Bleu roi & Hibiscus | Fond blanc | Audacieuse | `#FFFFFF` / `#CF3E51` / `#004E9A` |
| FITN-02 | Bordeaux & Bleu glacier | Fond profond | Tech | `#620B0A` / `#D4E4FF` / `#CDDF58` |
| FITN-03 | Rose pâle & Bleu cobalt | Fond teinté | Solaire | `#FFD5D5` / `#006DC6` / `#8F0027` |
| FITN-04 | Grenat & Corail | Fond blanc | Audacieuse | `#FFFFFF` / `#FF756D` / `#8B0814` |
| FITN-05 | Bordeaux & Bleu roi | Fond blanc | Tech | `#FFFFFF` / `#01559F` / `#840016` |
| FITN-06 | Bleu ciel & Mandarine | Fond coloré | Solaire | `#91C2FF` / `#DC7D40` / `#2E4700` |
| FITN-07 | Terracotta & Bleu pâle | Fond coloré | Audacieuse | `#CB636E` / `#DDECFD` / `#DDECFD` |
| FITN-08 | Vert d'eau & Sarcelle | Fond teinté | Audacieuse · audacieuse | `#ABE8DF` / `#008075` / `#7D001B` |
| FITN-09 | Aubergine & Bleu glacier | Fond profond | Tech · audacieuse | `#421534` / `#C9DCF6` / `#F2D614` |
| FITN-10 | Prune nuit & Rose néon | Fond blanc | Audacieuse · audacieuse | `#FFFFFF` / `#F468C7` / `#200317` |

## FITN-01 · Bleu roi & Hibiscus

*Fond blanc · Audacieuse* — Blanc pour lire, hibiscus pour marquer, vert gazon pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#CF3E51` | Hibiscus | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#371316` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004E9A` | Bleu roi | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#7EA700` | Vert gazon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#371316` |
| Surface | `#FFF1F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#84585A` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo TRIBUNE) : titres **Bebas Neue** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Archivo:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau hibiscus en haut ou au milieu de page (et en pied de page). Bouton bleu roi, accent vert gazon sur les badges. Osez le titre géant en haut de page et un seul bouton bleu roi par écran.

**Lisibilité vérifiée** : texte/fond 16.6:1, bouton 8.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF1F1;
  --texte: #371316;
  --texte-doux: #84585A;
  --section: #CF3E51;
  --sur-section: #FFFFFF;
  --bouton: #004E9A;
  --sur-bouton: #FFFFFF;
  --accent: #7EA700;
  --sur-accent: #371316;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FITN-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #371316, texte secondaire #84585A. Sections alternées #CF3E51 (texte #FFFFFF). Cartes #FFF1F1. Boutons #004E9A (texte #FFFFFF). Accent #7EA700 en petites touches (4 % de l’écran). Polices Google Fonts : titres Bebas Neue 400, texte Archivo 400.

## FITN-02 · Bordeaux & Bleu glacier

*Fond profond · Tech* — Un fond bordeaux qui reste coloré, jamais noir : élégant, avec un bleu glacier qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#620B0A` | Bordeaux | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D4E4FF` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#620B0A` |
| Texte | `#FEF4E3` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#CDDF58` | Vert lime | 8 % | boutons d’action, une seule couleur pour tous | `#620B0A` |
| Accent | `#869400` | Vert moringa | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#752A24` | Acajou | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B4AA9A` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond bordeaux partout, sections bleu glacier pour les témoignages ou les prix. Le bouton vert lime est la seule zone claire et vive. Utilisez le vert moringa pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 12.3:1, bouton 9.1:1.

```css
:root {
  --fond: #620B0A;
  --surface: #752A24;
  --texte: #FEF4E3;
  --texte-doux: #B4AA9A;
  --section: #D4E4FF;
  --sur-section: #620B0A;
  --bouton: #CDDF58;
  --sur-bouton: #620B0A;
  --accent: #869400;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FITN-02, sans autre couleur ni dégradé. Fond #620B0A, texte #FEF4E3, texte secondaire #B4AA9A. Sections alternées #D4E4FF (texte #620B0A). Cartes #752A24. Boutons #CDDF58 (texte #620B0A). Accent #869400 en petites touches (5 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## FITN-03 · Rose pâle & Bleu cobalt

*Fond teinté · Solaire* — Le rose pâle donne à la page une douceur colorée : elle respire, et le bleu cobalt donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFD5D5` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#006DC6` | Bleu cobalt | 25 % | bandeaux, sections alternées, pied de page | `#FBF0E3` |
| Texte | `#281818` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#8F0027` | Grenat | 7 % | boutons d’action, une seule couleur pour tous | `#FBF0E3` |
| Accent | `#C4D83F` | Vert lime | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#281818` |
| Surface | `#FDF3F2` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#685554` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo CHANTIER) : titres **Archivo Black** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en bleu cobalt. Le bouton grenat doit être le seul élément de sa couleur. Alternez des sections bleu cobalt et rose pâle pour rythmer la page ; le vert lime fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 12.7:1, bouton 8.5:1.

```css
:root {
  --fond: #FFD5D5;
  --surface: #FDF3F2;
  --texte: #281818;
  --texte-doux: #685554;
  --section: #006DC6;
  --sur-section: #FBF0E3;
  --bouton: #8F0027;
  --sur-bouton: #FBF0E3;
  --accent: #C4D83F;
  --sur-accent: #281818;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FITN-03, sans autre couleur ni dégradé. Fond #FFD5D5, texte #281818, texte secondaire #685554. Sections alternées #006DC6 (texte #FBF0E3). Cartes #FDF3F2. Boutons #8F0027 (texte #FBF0E3). Accent #C4D83F en petites touches (5 % de l’écran). Polices Google Fonts : titres Archivo Black 400, texte Archivo 400.

## FITN-04 · Grenat & Corail

*Fond blanc · Audacieuse* — Blanc pour lire, corail pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FF756D` | Corail | 28 % | bandeaux, sections alternées, pied de page | `#2E1816` |
| Texte | `#2E1816` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#8B0814` | Grenat | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#E5CA34` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2E1816` |
| Surface | `#FEF1F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#785D5A` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo TRIBUNE) : titres **Bebas Neue** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Archivo:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau corail en haut ou au milieu de page (et en pied de page). Bouton grenat, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton grenat par écran.

**Lisibilité vérifiée** : texte/fond 16.7:1, bouton 9.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF1F0;
  --texte: #2E1816;
  --texte-doux: #785D5A;
  --section: #FF756D;
  --sur-section: #2E1816;
  --bouton: #8B0814;
  --sur-bouton: #FFFFFF;
  --accent: #E5CA34;
  --sur-accent: #2E1816;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FITN-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2E1816, texte secondaire #785D5A. Sections alternées #FF756D (texte #2E1816). Cartes #FEF1F0. Boutons #8B0814 (texte #FFFFFF). Accent #E5CA34 en petites touches (4 % de l’écran). Polices Google Fonts : titres Bebas Neue 400, texte Archivo 400.

## FITN-05 · Bordeaux & Bleu roi

*Fond blanc · Tech* — Un fond blanc net pour lire, et un grand aplat bleu roi qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#01559F` | Bleu roi | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0D1928` | Encre | 12 % | titres et paragraphes |  |
| Bouton | `#840016` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#BDD62D` | Vert lime | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0D1928` |
| Surface | `#F0F7FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#526173` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu roi en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent vert lime sur les badges. Utilisez le vert lime pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 17.7:1, bouton 10.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F7FF;
  --texte: #0D1928;
  --texte-doux: #526173;
  --section: #01559F;
  --sur-section: #FFFFFF;
  --bouton: #840016;
  --sur-bouton: #FFFFFF;
  --accent: #BDD62D;
  --sur-accent: #0D1928;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FITN-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0D1928, texte secondaire #526173. Sections alternées #01559F (texte #FFFFFF). Cartes #F0F7FF. Boutons #840016 (texte #FFFFFF). Accent #BDD62D en petites touches (4 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## FITN-06 · Bleu ciel & Mandarine

*Fond coloré · Solaire* — Le bleu ciel en plein écran fait toute l’identité ; l’encre donne la force du texte et le mandarine structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#91C2FF` | Bleu ciel | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#DC7D40` | Mandarine | 20 % | bandeaux, sections alternées, pied de page | `#0A192B` |
| Texte | `#0A192B` | Encre | 13 % | titres et paragraphes |  |
| Bouton | `#2E4700` | Vert forêt | 7 % | boutons d’action, une seule couleur pour tous | `#EDF5FF` |
| Accent | `#89C700` | Vert pomme | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0A192B` |
| Surface | `#F4F9FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3D4E63` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo TRIBUNE) : titres **Bebas Neue** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Archivo:wght@400;600&display=swap

**Comment faire** : Le bleu ciel en fond du haut de page, puis alternez avec des sections mandarine. Bouton vert forêt, et le vert pomme une seule fois par écran. Alternez des sections mandarine et bleu ciel pour rythmer la page ; le vert pomme fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 9.6:1, bouton 9.5:1.

```css
:root {
  --fond: #91C2FF;
  --surface: #F4F9FF;
  --texte: #0A192B;
  --texte-doux: #3D4E63;
  --section: #DC7D40;
  --sur-section: #0A192B;
  --bouton: #2E4700;
  --sur-bouton: #EDF5FF;
  --accent: #89C700;
  --sur-accent: #0A192B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FITN-06, sans autre couleur ni dégradé. Fond #91C2FF, texte #0A192B, texte secondaire #3D4E63. Sections alternées #DC7D40 (texte #0A192B). Cartes #F4F9FF. Boutons #2E4700 (texte #EDF5FF). Accent #89C700 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bebas Neue 400, texte Archivo 400.

## FITN-07 · Terracotta & Bleu pâle

*Fond coloré · Audacieuse* — Le terracotta occupe l’espace comme une affiche ; le jaune soleil n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CB636E` | Terracotta | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#DDECFD` | Bleu pâle | 20 % | bandeaux, sections alternées, pied de page | `#000000` |
| Texte | `#000000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#DDECFD` | Bleu pâle | 7 % | boutons d’action, une seule couleur pour tous | `#000000` |
| Accent | `#D1BE00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000000` |
| Surface | `#FFF2F2` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#181818` | Brun nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo CHANTIER) : titres **Archivo Black** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;600&display=swap

**Comment faire** : Le terracotta en fond du haut de page, puis alternez avec des sections bleu pâle. Bouton bleu pâle, et le jaune soleil une seule fois par écran. Osez le titre géant en haut de page et un seul bouton bleu pâle par écran.

**Lisibilité vérifiée** : texte/fond 5.5:1, bouton 17.5:1.

```css
:root {
  --fond: #CB636E;
  --surface: #FFF2F2;
  --texte: #000000;
  --texte-doux: #181818;
  --section: #DDECFD;
  --sur-section: #000000;
  --bouton: #DDECFD;
  --sur-bouton: #000000;
  --accent: #D1BE00;
  --sur-accent: #000000;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FITN-07, sans autre couleur ni dégradé. Fond #CB636E, texte #000000, texte secondaire #181818. Sections alternées #DDECFD (texte #000000). Cartes #FFF2F2. Boutons #DDECFD (texte #000000). Accent #D1BE00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Archivo Black 400, texte Archivo 400.

## FITN-08 · Vert d'eau & Sarcelle

*Fond teinté · Audacieuse · Hors des sentiers (audacieuse)* — Fond vert d’eau pour la lecture, aplats sarcelle pour les moments forts, vert gazon pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#ABE8DF` | Vert d'eau | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#008075` | Sarcelle | 25 % | bandeaux, sections alternées, pied de page | `#FFFDF8` |
| Texte | `#001D1A` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#7D001B` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#E4F9F5` |
| Accent | `#929E00` | Vert gazon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001D1A` |
| Surface | `#E9F7F5` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3C5B57` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Gardez le vert d’eau comme fond général, une section sur deux en sarcelle. Le bouton bordeaux doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton bordeaux par écran.

**Lisibilité vérifiée** : texte/fond 12.9:1, bouton 10.2:1.

```css
:root {
  --fond: #ABE8DF;
  --surface: #E9F7F5;
  --texte: #001D1A;
  --texte-doux: #3C5B57;
  --section: #008075;
  --sur-section: #FFFDF8;
  --bouton: #7D001B;
  --sur-bouton: #E4F9F5;
  --accent: #929E00;
  --sur-accent: #001D1A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FITN-08, sans autre couleur ni dégradé. Fond #ABE8DF, texte #001D1A, texte secondaire #3C5B57. Sections alternées #008075 (texte #FFFDF8). Cartes #E9F7F5. Boutons #7D001B (texte #E4F9F5). Accent #929E00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## FITN-09 · Aubergine & Bleu glacier

*Fond profond · Tech · Hors des sentiers (audacieuse)* — L’aubergine profond crée une ambiance feutrée ; le citron du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#421534` | Aubergine | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C9DCF6` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#421534` |
| Texte | `#FFEFF8` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#F2D614` | Citron | 8 % | boutons d’action, une seule couleur pour tous | `#421534` |
| Accent | `#C6AE00` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#421534` |
| Surface | `#572D48` | Prune | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B1A2AA` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo TRIBUNE) : titres **Bebas Neue** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Archivo:wght@400;600&display=swap

**Comment faire** : Fond aubergine partout, sections bleu glacier pour les témoignages ou les prix. Le bouton citron est la seule zone claire et vive. Utilisez le moutarde pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 13.7:1, bouton 10.4:1.

```css
:root {
  --fond: #421534;
  --surface: #572D48;
  --texte: #FFEFF8;
  --texte-doux: #B1A2AA;
  --section: #C9DCF6;
  --sur-section: #421534;
  --bouton: #F2D614;
  --sur-bouton: #421534;
  --accent: #C6AE00;
  --sur-accent: #421534;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FITN-09, sans autre couleur ni dégradé. Fond #421534, texte #FFEFF8, texte secondaire #B1A2AA. Sections alternées #C9DCF6 (texte #421534). Cartes #572D48. Boutons #F2D614 (texte #421534). Accent #C6AE00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bebas Neue 400, texte Archivo 400.

## FITN-10 · Prune nuit & Rose néon

*Fond blanc · Audacieuse · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au rose néon : affirmé sans être bruyant, avec un bouton prune nuit qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F468C7` | Rose néon | 28 % | bandeaux, sections alternées, pied de page | `#200317` |
| Texte | `#200317` | Prune nuit | 12 % | titres et paragraphes |  |
| Bouton | `#200317` | Prune nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FCC520` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#200317` |
| Surface | `#FDF3F9` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#704B62` | Mûre | — | légendes, dates, textes secondaires |  |

**Polices** (duo CHANTIER) : titres **Archivo Black** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau rose néon en haut ou au milieu de page (et en pied de page). Bouton prune nuit, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton prune nuit par écran.

**Lisibilité vérifiée** : texte/fond 19.3:1, bouton 19.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FDF3F9;
  --texte: #200317;
  --texte-doux: #704B62;
  --section: #F468C7;
  --sur-section: #200317;
  --bouton: #200317;
  --sur-bouton: #FFFFFF;
  --accent: #FCC520;
  --sur-accent: #200317;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FITN-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #200317, texte secondaire #704B62. Sections alternées #F468C7 (texte #200317). Cartes #FDF3F9. Boutons #200317 (texte #FFFFFF). Accent #FCC520 en petites touches (4 % de l’écran). Polices Google Fonts : titres Archivo Black 400, texte Archivo 400.
