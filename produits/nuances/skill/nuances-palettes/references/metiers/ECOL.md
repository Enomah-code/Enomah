# École & collège (ECOL) · famille Éducation & formation

Idéal pour : établissements scolaires, cours de soutien.

Duos de polices conseillés : RECREE (Bricolage Grotesque + Bricolage Grotesque), COMPTINE (Fredoka + Atkinson Hyperlegible), SERVICE (Familjen Grotesk + Familjen Grotesk).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| ECOL-01 | Bleu ciel & Vert sapin II | Fond coloré | Chaleureuse | `#74B9FF` / `#0F3C00` / `#0E1C0A` |
| ECOL-02 | Bleu marine & Bleu cobalt | Fond blanc | Solaire | `#FFFFFF` / `#0071D2` / `#003264` |
| ECOL-03 | Bleu ciel & Lin | Fond coloré | Sobre | `#7BC2FF` / `#E7E0C9` / `#0D240A` |
| ECOL-04 | Bordeaux nuit & Bleu ciel II | Fond profond | Chaleureuse | `#3A0007` / `#78BBFF` / `#B3D8FF` |
| ECOL-05 | Bleu denim & Rouge carmin | Fond blanc | Solaire | `#FFFFFF` / `#B00D08` / `#005492` |
| ECOL-06 | Bleu glacier & Cannelle | Fond teinté | Sobre | `#CADEED` / `#894843` / `#5F1414` |
| ECOL-07 | Bleu indigo & Bleu cobalt | Fond blanc | Chaleureuse | `#FFFFFF` / `#0272D4` / `#004789` |
| ECOL-08 | Bordeaux & Rouille | Fond blanc | Sobre · audacieuse | `#FFFFFF` / `#983A3D` / `#602425` |
| ECOL-09 | Bordeaux & Vert d'eau | Fond profond | Solaire · audacieuse | `#5E100D` / `#B1E8E4` / `#5CC9C4` |
| ECOL-10 | Bleu glacier & Vert jade II | Fond teinté | Chaleureuse · audacieuse | `#B2F5F5` / `#289FA1` / `#E38840` |

## ECOL-01 · Bleu ciel & Vert sapin II

*Fond coloré · Chaleureuse* — Le bleu ciel en plein écran fait toute l’identité ; l’olive nuit donne la force du texte et le vert sapin structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#74B9FF` | Bleu ciel | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#0F3C00` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#EFF7FF` |
| Texte | `#0E1C0A` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#0E1C0A` | Olive nuit | 7 % | boutons d’action, une seule couleur pour tous | `#EFF7FF` |
| Accent | `#C24733` | Brique | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#F3F9FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#394934` | Vert forêt | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Le bleu ciel en fond du haut de page, puis alternez avec des sections vert sapin. Bouton olive nuit, et le brique une seule fois par écran. Placez le vert sapin derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 8.5:1, bouton 16.3:1.

```css
:root {
  --fond: #74B9FF;
  --surface: #F3F9FF;
  --texte: #0E1C0A;
  --texte-doux: #394934;
  --section: #0F3C00;
  --sur-section: #EFF7FF;
  --bouton: #0E1C0A;
  --sur-bouton: #EFF7FF;
  --accent: #C24733;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ECOL-01, sans autre couleur ni dégradé. Fond #74B9FF, texte #0E1C0A, texte secondaire #394934. Sections alternées #0F3C00 (texte #EFF7FF). Cartes #F3F9FF. Boutons #0E1C0A (texte #EFF7FF). Accent #C24733 en petites touches (5 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## ECOL-02 · Bleu marine & Bleu cobalt

*Fond blanc · Solaire* — Blanc pour lire, bleu cobalt pour marquer, rouge vif pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#0071D2` | Bleu cobalt | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#021730` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#003264` | Bleu marine | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#DF4928` | Rouge vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#F2F6FB` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#47607E` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo COMPTINE) : titres **Fredoka** 600, texte **Atkinson Hyperlegible** 400. Lien : https://fonts.googleapis.com/css2?family=Fredoka:wght@600&family=Atkinson+Hyperlegible:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu cobalt en haut ou au milieu de page (et en pied de page). Bouton bleu marine, accent rouge vif sur les badges. Alternez des sections bleu cobalt et blanc pour rythmer la page ; le rouge vif fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 18.0:1, bouton 12.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F2F6FB;
  --texte: #021730;
  --texte-doux: #47607E;
  --section: #0071D2;
  --sur-section: #FFFFFF;
  --bouton: #003264;
  --sur-bouton: #FFFFFF;
  --accent: #DF4928;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ECOL-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #021730, texte secondaire #47607E. Sections alternées #0071D2 (texte #FFFFFF). Cartes #F2F6FB. Boutons #003264 (texte #FFFFFF). Accent #DF4928 en petites touches (4 % de l’écran). Polices Google Fonts : titres Fredoka 600, texte Atkinson Hyperlegible 400.

## ECOL-03 · Bleu ciel & Lin

*Fond coloré · Sobre* — Le bleu ciel occupe l’espace comme une affiche ; le hibiscus n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#7BC2FF` | Bleu ciel | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E7E0C9` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#0D240A` |
| Texte | `#0D240A` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#0D240A` | Vert nuit | 7 % | boutons d’action, une seule couleur pour tous | `#F8F1DB` |
| Accent | `#CA3B4D` | Hibiscus | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#ECF6FF` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#364F33` | Vert forêt | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Le bleu ciel en fond du haut de page, puis alternez avec des sections lin. Bouton vert nuit, et le hibiscus une seule fois par écran. La sobriété vient de la retenue : un seul aplat lin par page suffit.

**Lisibilité vérifiée** : texte/fond 8.6:1, bouton 14.6:1.

```css
:root {
  --fond: #7BC2FF;
  --surface: #ECF6FF;
  --texte: #0D240A;
  --texte-doux: #364F33;
  --section: #E7E0C9;
  --sur-section: #0D240A;
  --bouton: #0D240A;
  --sur-bouton: #F8F1DB;
  --accent: #CA3B4D;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ECOL-03, sans autre couleur ni dégradé. Fond #7BC2FF, texte #0D240A, texte secondaire #364F33. Sections alternées #E7E0C9 (texte #0D240A). Cartes #ECF6FF. Boutons #0D240A (texte #F8F1DB). Accent #CA3B4D en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## ECOL-04 · Bordeaux nuit & Bleu ciel II

*Fond profond · Chaleureuse* — Un fond bordeaux nuit qui reste coloré, jamais noir : élégant, avec un bleu ciel qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#3A0007` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#78BBFF` | Bleu ciel | 20 % | bandeaux, sections alternées, pied de page | `#3A0007` |
| Texte | `#F7F1E5` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#B3D8FF` | Bleu glacier | 8 % | boutons d’action, une seule couleur pour tous | `#3A0007` |
| Accent | `#E2C600` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#3A0007` |
| Surface | `#511C1E` | Chocolat | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A49E93` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections bleu ciel pour les témoignages ou les prix. Le bouton bleu glacier est la seule zone claire et vive. Placez le bleu ciel derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 15.8:1, bouton 12.0:1.

```css
:root {
  --fond: #3A0007;
  --surface: #511C1E;
  --texte: #F7F1E5;
  --texte-doux: #A49E93;
  --section: #78BBFF;
  --sur-section: #3A0007;
  --bouton: #B3D8FF;
  --sur-bouton: #3A0007;
  --accent: #E2C600;
  --sur-accent: #3A0007;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ECOL-04, sans autre couleur ni dégradé. Fond #3A0007, texte #F7F1E5, texte secondaire #A49E93. Sections alternées #78BBFF (texte #3A0007). Cartes #511C1E. Boutons #B3D8FF (texte #3A0007). Accent #E2C600 en petites touches (5 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## ECOL-05 · Bleu denim & Rouge carmin

*Fond blanc · Solaire* — Le blanc laisse toute la place au rouge carmin : affirmé sans être bruyant, avec un bouton bleu denim qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#B00D08` | Rouge carmin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#2D1815` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#005492` | Bleu denim | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F0C600` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2D1815` |
| Surface | `#FFF1EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#775D59` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo COMPTINE) : titres **Fredoka** 600, texte **Atkinson Hyperlegible** 400. Lien : https://fonts.googleapis.com/css2?family=Fredoka:wght@600&family=Atkinson+Hyperlegible:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau rouge carmin en haut ou au milieu de page (et en pied de page). Bouton bleu denim, accent jaune soleil sur les badges. Alternez des sections rouge carmin et blanc pour rythmer la page ; le jaune soleil fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 16.8:1, bouton 7.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF1EE;
  --texte: #2D1815;
  --texte-doux: #775D59;
  --section: #B00D08;
  --sur-section: #FFFFFF;
  --bouton: #005492;
  --sur-bouton: #FFFFFF;
  --accent: #F0C600;
  --sur-accent: #2D1815;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ECOL-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2D1815, texte secondaire #775D59. Sections alternées #B00D08 (texte #FFFFFF). Cartes #FFF1EE. Boutons #005492 (texte #FFFFFF). Accent #F0C600 en petites touches (4 % de l’écran). Polices Google Fonts : titres Fredoka 600, texte Atkinson Hyperlegible 400.

## ECOL-06 · Bleu glacier & Cannelle

*Fond teinté · Sobre* — Le bleu glacier donne à la page une douceur colorée : elle respire, et le cannelle donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CADEED` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#894843` | Cannelle | 25 % | bandeaux, sections alternées, pied de page | `#FFEFED` |
| Texte | `#16222C` | Charbon | 13 % | titres et paragraphes |  |
| Bouton | `#5F1414` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#FFEFED` |
| Accent | `#EECF42` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#16222C` |
| Surface | `#F0F5F9` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4F5D69` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en cannelle. Le bouton bordeaux doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat cannelle par page suffit.

**Lisibilité vérifiée** : texte/fond 11.7:1, bouton 11.8:1.

```css
:root {
  --fond: #CADEED;
  --surface: #F0F5F9;
  --texte: #16222C;
  --texte-doux: #4F5D69;
  --section: #894843;
  --sur-section: #FFEFED;
  --bouton: #5F1414;
  --sur-bouton: #FFEFED;
  --accent: #EECF42;
  --sur-accent: #16222C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ECOL-06, sans autre couleur ni dégradé. Fond #CADEED, texte #16222C, texte secondaire #4F5D69. Sections alternées #894843 (texte #FFEFED). Cartes #F0F5F9. Boutons #5F1414 (texte #FFEFED). Accent #EECF42 en petites touches (5 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## ECOL-07 · Bleu indigo & Bleu cobalt

*Fond blanc · Chaleureuse* — Un fond blanc net pour lire, et un grand aplat bleu cobalt qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#0272D4` | Bleu cobalt | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0E1F33` | Bleu nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004789` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D63C22` | Rouge vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#EFF6FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#52667E` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu cobalt en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent rouge vif sur les badges. Placez le bleu cobalt derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 16.6:1, bouton 9.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF6FF;
  --texte: #0E1F33;
  --texte-doux: #52667E;
  --section: #0272D4;
  --sur-section: #FFFFFF;
  --bouton: #004789;
  --sur-bouton: #FFFFFF;
  --accent: #D63C22;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ECOL-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0E1F33, texte secondaire #52667E. Sections alternées #0272D4 (texte #FFFFFF). Cartes #EFF6FF. Boutons #004789 (texte #FFFFFF). Accent #D63C22 en petites touches (4 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## ECOL-08 · Bordeaux & Rouille

*Fond blanc · Sobre · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat rouille qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#983A3D` | Rouille | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#2A1A19` | Charbon | 12 % | titres et paragraphes |  |
| Bouton | `#602425` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F4CE31` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2A1A19` |
| Surface | `#FBF3F3` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#735F5E` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo COMPTINE) : titres **Fredoka** 600, texte **Atkinson Hyperlegible** 400. Lien : https://fonts.googleapis.com/css2?family=Fredoka:wght@600&family=Atkinson+Hyperlegible:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau rouille en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent jaune soleil sur les badges. La sobriété vient de la retenue : un seul aplat rouille par page suffit.

**Lisibilité vérifiée** : texte/fond 16.7:1, bouton 11.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF3F3;
  --texte: #2A1A19;
  --texte-doux: #735F5E;
  --section: #983A3D;
  --sur-section: #FFFFFF;
  --bouton: #602425;
  --sur-bouton: #FFFFFF;
  --accent: #F4CE31;
  --sur-accent: #2A1A19;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ECOL-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2A1A19, texte secondaire #735F5E. Sections alternées #983A3D (texte #FFFFFF). Cartes #FBF3F3. Boutons #602425 (texte #FFFFFF). Accent #F4CE31 en petites touches (4 % de l’écran). Polices Google Fonts : titres Fredoka 600, texte Atkinson Hyperlegible 400.

## ECOL-09 · Bordeaux & Vert d'eau

*Fond profond · Solaire · Hors des sentiers (audacieuse)* — Le bordeaux profond crée une ambiance feutrée ; le lagon du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#5E100D` | Bordeaux | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#B1E8E4` | Vert d'eau | 20 % | bandeaux, sections alternées, pied de page | `#5E100D` |
| Texte | `#FFF0EE` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#5CC9C4` | Lagon | 8 % | boutons d’action, une seule couleur pour tous | `#5E100D` |
| Accent | `#F3BE00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#5E100D` |
| Surface | `#732E27` | Acajou | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B5A7A5` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Fond bordeaux partout, sections vert d’eau pour les témoignages ou les prix. Le bouton lagon est la seule zone claire et vive. Alternez des sections vert d’eau et bordeaux pour rythmer la page ; le jaune soleil fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 12.2:1, bouton 6.8:1.

```css
:root {
  --fond: #5E100D;
  --surface: #732E27;
  --texte: #FFF0EE;
  --texte-doux: #B5A7A5;
  --section: #B1E8E4;
  --sur-section: #5E100D;
  --bouton: #5CC9C4;
  --sur-bouton: #5E100D;
  --accent: #F3BE00;
  --sur-accent: #5E100D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ECOL-09, sans autre couleur ni dégradé. Fond #5E100D, texte #FFF0EE, texte secondaire #B5A7A5. Sections alternées #B1E8E4 (texte #5E100D). Cartes #732E27. Boutons #5CC9C4 (texte #5E100D). Accent #F3BE00 en petites touches (5 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## ECOL-10 · Bleu glacier & Vert jade II

*Fond teinté · Chaleureuse · Hors des sentiers (audacieuse)* — Un fond bleu glacier, doux mais coloré, porte un texte brun nuit très lisible ; le vert jade s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#B2F5F5` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#289FA1` | Vert jade | 25 % | bandeaux, sections alternées, pied de page | `#240D00` |
| Texte | `#240D00` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#E38840` | Mandarine | 7 % | boutons d’action, une seule couleur pour tous | `#240D00` |
| Accent | `#DE482C` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#ECFBFB` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6A4E3B` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en vert jade. Le bouton mandarine doit être le seul élément de sa couleur. Placez le vert jade derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 15.3:1, bouton 6.9:1.

```css
:root {
  --fond: #B2F5F5;
  --surface: #ECFBFB;
  --texte: #240D00;
  --texte-doux: #6A4E3B;
  --section: #289FA1;
  --sur-section: #240D00;
  --bouton: #E38840;
  --sur-bouton: #240D00;
  --accent: #DE482C;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ECOL-10, sans autre couleur ni dégradé. Fond #B2F5F5, texte #240D00, texte secondaire #6A4E3B. Sections alternées #289FA1 (texte #240D00). Cartes #ECFBFB. Boutons #E38840 (texte #240D00). Accent #DE482C en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).
