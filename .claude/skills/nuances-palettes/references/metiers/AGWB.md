# Agence web & digitale (AGWB) · famille Tech & numérique

Idéal pour : agences, studios, freelances du web.

Duos de polices conseillés : STUDIO (Chivo + Chivo Mono), DEFILE (Syne + Epilogue), AFFICHE (Unbounded + Space Mono).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| AGWB-01 | Bleu indigo & Corail | Fond blanc | Audacieuse | `#FFFFFF` / `#EE8361` / `#00318B` |
| AGWB-02 | Mandarine & Lin | Fond coloré | Minimaliste | `#E08440` / `#F9E0C8` / `#F9E0C8` |
| AGWB-03 | Corail & Jaune soleil | Fond blanc | Solaire | `#FFFFFF` / `#EA7D62` / `#EA7D62` |
| AGWB-04 | Vanille & Terracotta | Fond teinté | Tech | `#F8E9BD` / `#C05540` / `#2B1511` |
| AGWB-05 | Cacao & Sable | Fond profond | Audacieuse | `#530003` / `#E6DBC3` / `#B4D6FF` |
| AGWB-06 | Bordeaux nuit & Bleu ciel | Fond profond | Minimaliste | `#370500` / `#97C8FF` / `#E3C851` |
| AGWB-07 | Acajou & Cacao | Fond blanc | Solaire | `#FFFFFF` / `#530400` / `#960E00` |
| AGWB-08 | Prune & Magenta | Fond blanc | Audacieuse · audacieuse | `#FFFFFF` / `#AA008B` / `#580B48` |
| AGWB-09 | Vert jade & Cacao | Fond coloré | Audacieuse · audacieuse | `#2D9E92` / `#470C13` / `#000E0B` |
| AGWB-10 | Rose pâle & Orchidée | Fond teinté | Tech · audacieuse | `#FFD6F2` / `#D96EBD` / `#651B55` |

## AGWB-01 · Bleu indigo & Corail

*Fond blanc · Audacieuse* — Un fond blanc net pour lire, et un grand aplat corail qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#EE8361` | Corail | 28 % | bandeaux, sections alternées, pied de page | `#331106` |
| Texte | `#331106` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#00318B` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F1CA10` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#331106` |
| Surface | `#FEF4F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#81584A` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau corail en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton bleu indigo par écran.

**Lisibilité vérifiée** : texte/fond 17.2:1, bouton 11.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF4F0;
  --texte: #331106;
  --texte-doux: #81584A;
  --section: #EE8361;
  --sur-section: #331106;
  --bouton: #00318B;
  --sur-bouton: #FFFFFF;
  --accent: #F1CA10;
  --sur-accent: #331106;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGWB-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #331106, texte secondaire #81584A. Sections alternées #EE8361 (texte #331106). Cartes #FEF4F0. Boutons #00318B (texte #FFFFFF). Accent #F1CA10 en petites touches (4 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## AGWB-02 · Mandarine & Lin

*Fond coloré · Minimaliste* — Le mandarine occupe l’espace comme une affiche ; le turquoise vive n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E08440` | Mandarine | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F9E0C8` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#170902` |
| Texte | `#170902` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#F9E0C8` | Lin | 7 % | boutons d’action, une seule couleur pour tous | `#170902` |
| Accent | `#75E5B6` | Turquoise vive | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#170902` |
| Surface | `#FFF5EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3F2E23` | Chocolat | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : Le mandarine en fond du haut de page, puis alternez avec des sections lin. Bouton lin, et le turquoise vive une seule fois par écran. Une seule couleur vive suffit : le turquoise vive devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 7.0:1, bouton 15.4:1.

```css
:root {
  --fond: #E08440;
  --surface: #FFF5EF;
  --texte: #170902;
  --texte-doux: #3F2E23;
  --section: #F9E0C8;
  --sur-section: #170902;
  --bouton: #F9E0C8;
  --sur-bouton: #170902;
  --accent: #75E5B6;
  --sur-accent: #170902;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGWB-02, sans autre couleur ni dégradé. Fond #E08440, texte #170902, texte secondaire #3F2E23. Sections alternées #F9E0C8 (texte #170902). Cartes #FFF5EF. Boutons #F9E0C8 (texte #170902). Accent #75E5B6 en petites touches (5 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.

## AGWB-03 · Corail & Jaune soleil

*Fond blanc · Solaire* — Un fond blanc net pour lire, et un grand aplat corail qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#EA7D62` | Corail | 28 % | bandeaux, sections alternées, pied de page | `#301109` |
| Texte | `#301109` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#EA7D62` | Corail | 6 % | boutons d’action, une seule couleur pour tous | `#301109` |
| Accent | `#D6C100` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#301109` |
| Surface | `#FBF3F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#7D574D` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau corail en haut ou au milieu de page (et en pied de page). Bouton corail, accent jaune soleil sur les badges. Alternez des sections corail et blanc pour rythmer la page ; le jaune soleil fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 17.4:1, bouton 6.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF3F0;
  --texte: #301109;
  --texte-doux: #7D574D;
  --section: #EA7D62;
  --sur-section: #301109;
  --bouton: #EA7D62;
  --sur-bouton: #301109;
  --accent: #D6C100;
  --sur-accent: #301109;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGWB-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #301109, texte secondaire #7D574D. Sections alternées #EA7D62 (texte #301109). Cartes #FBF3F0. Boutons #EA7D62 (texte #301109). Accent #D6C100 en petites touches (4 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## AGWB-04 · Vanille & Terracotta

*Fond teinté · Tech* — Un fond vanille, doux mais coloré, porte un texte bordeaux nuit très lisible ; le terracotta s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F8E9BD` | Vanille | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C05540` | Terracotta | 25 % | bandeaux, sections alternées, pied de page | `#FFFDF8` |
| Texte | `#2B1511` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#2B1511` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FFEEEA` |
| Accent | `#EAC600` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2B1511` |
| Surface | `#FCF8ED` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6F544F` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Gardez le vanille comme fond général, une section sur deux en terracotta. Le bouton bordeaux nuit doit être le seul élément de sa couleur. Utilisez le jaune soleil pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 14.3:1, bouton 15.3:1.

```css
:root {
  --fond: #F8E9BD;
  --surface: #FCF8ED;
  --texte: #2B1511;
  --texte-doux: #6F544F;
  --section: #C05540;
  --sur-section: #FFFDF8;
  --bouton: #2B1511;
  --sur-bouton: #FFEEEA;
  --accent: #EAC600;
  --sur-accent: #2B1511;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGWB-04, sans autre couleur ni dégradé. Fond #F8E9BD, texte #2B1511, texte secondaire #6F544F. Sections alternées #C05540 (texte #FFFDF8). Cartes #FCF8ED. Boutons #2B1511 (texte #FFEEEA). Accent #EAC600 en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## AGWB-05 · Cacao & Sable

*Fond profond · Audacieuse* — Le cacao profond crée une ambiance feutrée ; le bleu glacier du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#530003` | Cacao | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E6DBC3` | Sable | 20 % | bandeaux, sections alternées, pied de page | `#530003` |
| Texte | `#FFF3F1` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#B4D6FF` | Bleu glacier | 8 % | boutons d’action, une seule couleur pour tous | `#530003` |
| Accent | `#D1B100` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#530003` |
| Surface | `#67211C` | Bordeaux | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B0A5A3` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : Fond cacao partout, sections sable pour les témoignages ou les prix. Le bouton bleu glacier est la seule zone claire et vive. Osez le titre géant en haut de page et un seul bouton bleu glacier par écran.

**Lisibilité vérifiée** : texte/fond 14.1:1, bouton 10.2:1.

```css
:root {
  --fond: #530003;
  --surface: #67211C;
  --texte: #FFF3F1;
  --texte-doux: #B0A5A3;
  --section: #E6DBC3;
  --sur-section: #530003;
  --bouton: #B4D6FF;
  --sur-bouton: #530003;
  --accent: #D1B100;
  --sur-accent: #530003;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGWB-05, sans autre couleur ni dégradé. Fond #530003, texte #FFF3F1, texte secondaire #B0A5A3. Sections alternées #E6DBC3 (texte #530003). Cartes #67211C. Boutons #B4D6FF (texte #530003). Accent #D1B100 en petites touches (5 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.

## AGWB-06 · Bordeaux nuit & Bleu ciel

*Fond profond · Minimaliste* — Un fond bordeaux nuit qui reste coloré, jamais noir : élégant, avec un bleu ciel qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#370500` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#97C8FF` | Bleu ciel | 20 % | bandeaux, sections alternées, pied de page | `#370500` |
| Texte | `#FFF4F1` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#E3C851` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#370500` |
| Accent | `#CEB21C` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#370500` |
| Surface | `#4B1D14` | Cacao | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A99F9C` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections bleu ciel pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Une seule couleur vive suffit : le moutarde devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 16.4:1, bouton 10.7:1.

```css
:root {
  --fond: #370500;
  --surface: #4B1D14;
  --texte: #FFF4F1;
  --texte-doux: #A99F9C;
  --section: #97C8FF;
  --sur-section: #370500;
  --bouton: #E3C851;
  --sur-bouton: #370500;
  --accent: #CEB21C;
  --sur-accent: #370500;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGWB-06, sans autre couleur ni dégradé. Fond #370500, texte #FFF4F1, texte secondaire #A99F9C. Sections alternées #97C8FF (texte #370500). Cartes #4B1D14. Boutons #E3C851 (texte #370500). Accent #CEB21C en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## AGWB-07 · Acajou & Cacao

*Fond blanc · Solaire* — Blanc pour lire, cacao pour marquer, moutarde pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#530400` | Cacao | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#231310` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#960E00` | Acajou | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D2B700` | Moutarde | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#231310` |
| Surface | `#FFF3F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6E5A56` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau cacao en haut ou au milieu de page (et en pied de page). Bouton acajou, accent moutarde sur les badges. Alternez des sections cacao et blanc pour rythmer la page ; le moutarde fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 17.9:1, bouton 8.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF3F0;
  --texte: #231310;
  --texte-doux: #6E5A56;
  --section: #530400;
  --sur-section: #FFFFFF;
  --bouton: #960E00;
  --sur-bouton: #FFFFFF;
  --accent: #D2B700;
  --sur-accent: #231310;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGWB-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #231310, texte secondaire #6E5A56. Sections alternées #530400 (texte #FFFFFF). Cartes #FFF3F0. Boutons #960E00 (texte #FFFFFF). Accent #D2B700 en petites touches (4 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## AGWB-08 · Prune & Magenta

*Fond blanc · Audacieuse · Hors des sentiers (audacieuse)* — Blanc pour lire, magenta pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#AA008B` | Magenta | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#210419` | Prune nuit | 12 % | titres et paragraphes |  |
| Bouton | `#580B48` | Prune | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FBC800` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#210419` |
| Surface | `#FCF3F9` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#714C64` | Mûre | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau magenta en haut ou au milieu de page (et en pied de page). Bouton prune, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton prune par écran.

**Lisibilité vérifiée** : texte/fond 19.2:1, bouton 13.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF3F9;
  --texte: #210419;
  --texte-doux: #714C64;
  --section: #AA008B;
  --sur-section: #FFFFFF;
  --bouton: #580B48;
  --sur-bouton: #FFFFFF;
  --accent: #FBC800;
  --sur-accent: #210419;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGWB-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #210419, texte secondaire #714C64. Sections alternées #AA008B (texte #FFFFFF). Cartes #FCF3F9. Boutons #580B48 (texte #FFFFFF). Accent #FBC800 en petites touches (4 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.

## AGWB-09 · Vert jade & Cacao

*Fond coloré · Audacieuse · Hors des sentiers (audacieuse)* — Le vert jade occupe l’espace comme une affiche ; le jaune soleil n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#2D9E92` | Vert jade | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#470C13` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#FBF4E2` |
| Texte | `#000E0B` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000E0B` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#FBF4E2` |
| Accent | `#E3BD1F` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000E0B` |
| Surface | `#E8FBF8` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#142824` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Le vert jade en fond du haut de page, puis alternez avec des sections cacao. Bouton ébène, et le jaune soleil une seule fois par écran. Osez le titre géant en haut de page et un seul bouton ébène par écran.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 17.9:1.

```css
:root {
  --fond: #2D9E92;
  --surface: #E8FBF8;
  --texte: #000E0B;
  --texte-doux: #142824;
  --section: #470C13;
  --sur-section: #FBF4E2;
  --bouton: #000E0B;
  --sur-bouton: #FBF4E2;
  --accent: #E3BD1F;
  --sur-accent: #000E0B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGWB-09, sans autre couleur ni dégradé. Fond #2D9E92, texte #000E0B, texte secondaire #142824. Sections alternées #470C13 (texte #FBF4E2). Cartes #E8FBF8. Boutons #000E0B (texte #FBF4E2). Accent #E3BD1F en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## AGWB-10 · Rose pâle & Orchidée

*Fond teinté · Tech · Hors des sentiers (audacieuse)* — Fond rose pâle pour la lecture, aplats orchidée pour les moments forts, jaune soleil pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFD6F2` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D96EBD` | Orchidée | 25 % | bandeaux, sections alternées, pied de page | `#04142D` |
| Texte | `#04142D` | Bleu abysse | 13 % | titres et paragraphes |  |
| Bouton | `#651B55` | Prune | 7 % | boutons d’action, une seule couleur pour tous | `#FCF7E3` |
| Accent | `#D6BD1F` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#04142D` |
| Surface | `#FEF4FB` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#415673` | Bleu denim | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en orchidée. Le bouton prune doit être le seul élément de sa couleur. Utilisez le jaune soleil pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 14.1:1, bouton 10.6:1.

```css
:root {
  --fond: #FFD6F2;
  --surface: #FEF4FB;
  --texte: #04142D;
  --texte-doux: #415673;
  --section: #D96EBD;
  --sur-section: #04142D;
  --bouton: #651B55;
  --sur-bouton: #FCF7E3;
  --accent: #D6BD1F;
  --sur-accent: #04142D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES AGWB-10, sans autre couleur ni dégradé. Fond #FFD6F2, texte #04142D, texte secondaire #415673. Sections alternées #D96EBD (texte #04142D). Cartes #FEF4FB. Boutons #651B55 (texte #FCF7E3). Accent #D6BD1F en petites touches (5 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.
