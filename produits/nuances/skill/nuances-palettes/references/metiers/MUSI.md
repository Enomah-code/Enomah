# Musique, label & artistes (MUSI) · famille Tourisme, culture & événementiel

Idéal pour : artistes, labels, studios, DJ.

Duos de polices conseillés : AFFICHE (Unbounded + Space Mono), TERRAIN (Dela Gothic One + Space Grotesk), TRIBUNE (Bebas Neue + Archivo).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| MUSI-01 | Bleu indigo & Jaune soleil | Fond blanc | Audacieuse | `#FFFFFF` / `#F1C955` / `#004889` |
| MUSI-02 | Rose pâle & Brique | Fond teinté | Tech | `#FFD5CE` / `#BC4F44` / `#21427F` |
| MUSI-03 | Bleu marine & Brique | Fond blanc | Premium | `#FFFFFF` / `#B24944` / `#1D2F67` |
| MUSI-04 | Violine & Sarcelle | Fond blanc | Audacieuse | `#FFFFFF` / `#008182` / `#881D80` |
| MUSI-05 | Jaune soleil & Bleu marine | Fond coloré | Tech | `#E1BF47` / `#1A2C69` / `#00010C` |
| MUSI-06 | Terracotta & Lin | Fond coloré | Premium | `#D0675B` / `#ECDEC2` / `#000002` |
| MUSI-07 | Bleu glacier & Turquoise | Fond teinté | Audacieuse | `#ADF3FD` / `#289CAB` / `#6C186A` |
| MUSI-08 | Olive nuit & Bleu glacier | Fond profond | Tech · audacieuse | `#0C2B00` / `#C9E2FF` / `#FFADF2` |
| MUSI-09 | Vert sapin & Bleu horizon V | Fond profond | Tech · audacieuse | `#093310` / `#6DB2FF` / `#6CB2FF` |
| MUSI-10 | Vert forêt & Vert prairie II | Fond blanc | Audacieuse · audacieuse | `#FFFFFF` / `#00A32F` / `#004D11` |

## MUSI-01 · Bleu indigo & Jaune soleil

*Fond blanc · Audacieuse* — Blanc pour lire, jaune soleil pour marquer, rouge vif pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F1C955` | Jaune soleil | 28 % | bandeaux, sections alternées, pied de page | `#191200` |
| Texte | `#191200` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#004889` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#CE3C24` | Rouge vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#F7F4EC` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#635B43` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau jaune soleil en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent rouge vif sur les badges. Osez le titre géant en haut de page et un seul bouton bleu indigo par écran.

**Lisibilité vérifiée** : texte/fond 18.6:1, bouton 9.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F7F4EC;
  --texte: #191200;
  --texte-doux: #635B43;
  --section: #F1C955;
  --sur-section: #191200;
  --bouton: #004889;
  --sur-bouton: #FFFFFF;
  --accent: #CE3C24;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MUSI-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #191200, texte secondaire #635B43. Sections alternées #F1C955 (texte #191200). Cartes #F7F4EC. Boutons #004889 (texte #FFFFFF). Accent #CE3C24 en petites touches (4 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## MUSI-02 · Rose pâle & Brique

*Fond teinté · Tech* — Un fond rose pâle, doux mais coloré, porte un texte encre très lisible ; le brique s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFD5CE` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#BC4F44` | Brique | 25 % | bandeaux, sections alternées, pied de page | `#FFFDF8` |
| Texte | `#111926` | Encre | 13 % | titres et paragraphes |  |
| Bouton | `#21427F` | Bleu indigo | 7 % | boutons d’action, une seule couleur pour tous | `#FCF3E4` |
| Accent | `#F2CA00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#111926` |
| Surface | `#FDF2F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4E5767` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en brique. Le bouton bleu indigo doit être le seul élément de sa couleur. Utilisez le jaune soleil pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 13.2:1, bouton 8.9:1.

```css
:root {
  --fond: #FFD5CE;
  --surface: #FDF2F0;
  --texte: #111926;
  --texte-doux: #4E5767;
  --section: #BC4F44;
  --sur-section: #FFFDF8;
  --bouton: #21427F;
  --sur-bouton: #FCF3E4;
  --accent: #F2CA00;
  --sur-accent: #111926;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MUSI-02, sans autre couleur ni dégradé. Fond #FFD5CE, texte #111926, texte secondaire #4E5767. Sections alternées #BC4F44 (texte #FFFDF8). Cartes #FDF2F0. Boutons #21427F (texte #FCF3E4). Accent #F2CA00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## MUSI-03 · Bleu marine & Brique

*Fond blanc · Premium* — Un fond blanc net pour lire, et un grand aplat brique qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#B24944` | Brique | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#1F0706` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#1D2F67` | Bleu marine | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#C8AB00` | Moutarde | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1F0706` |
| Surface | `#FFF2F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6F4F4C` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo TRIBUNE) : titres **Bebas Neue** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Archivo:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau brique en haut ou au milieu de page (et en pied de page). Bouton bleu marine, accent moutarde sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 19.2:1, bouton 12.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF2F1;
  --texte: #1F0706;
  --texte-doux: #6F4F4C;
  --section: #B24944;
  --sur-section: #FFFFFF;
  --bouton: #1D2F67;
  --sur-bouton: #FFFFFF;
  --accent: #C8AB00;
  --sur-accent: #1F0706;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MUSI-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1F0706, texte secondaire #6F4F4C. Sections alternées #B24944 (texte #FFFFFF). Cartes #FFF2F1. Boutons #1D2F67 (texte #FFFFFF). Accent #C8AB00 en petites touches (4 % de l’écran). Polices Google Fonts : titres Bebas Neue 400, texte Archivo 400.

## MUSI-04 · Violine & Sarcelle

*Fond blanc · Audacieuse* — Blanc pour lire, sarcelle pour marquer, moutarde pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#008182` | Sarcelle | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#002727` | Pétrole nuit | 12 % | titres et paragraphes |  |
| Bouton | `#881D80` | Violine | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#C2AE00` | Moutarde | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002727` |
| Surface | `#F0F8F7` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#496E6E` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau sarcelle en haut ou au milieu de page (et en pied de page). Bouton violine, accent moutarde sur les badges. Osez le titre géant en haut de page et un seul bouton violine par écran.

**Lisibilité vérifiée** : texte/fond 15.9:1, bouton 8.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F8F7;
  --texte: #002727;
  --texte-doux: #496E6E;
  --section: #008182;
  --sur-section: #FFFFFF;
  --bouton: #881D80;
  --sur-bouton: #FFFFFF;
  --accent: #C2AE00;
  --sur-accent: #002727;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MUSI-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #002727, texte secondaire #496E6E. Sections alternées #008182 (texte #FFFFFF). Cartes #F0F8F7. Boutons #881D80 (texte #FFFFFF). Accent #C2AE00 en petites touches (4 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## MUSI-05 · Jaune soleil & Bleu marine

*Fond coloré · Tech* — Un grand aplat jaune soleil : la marque est reconnaissable de loin. Le bleu marine calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E1BF47` | Jaune soleil | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#1A2C69` | Bleu marine | 20 % | bandeaux, sections alternées, pied de page | `#F6F1E5` |
| Texte | `#00010C` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#00010C` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#F6F1E5` |
| Accent | `#CE464E` | Hibiscus | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00010C` |
| Surface | `#FDF8E9` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#2C374D` | Anthracite | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Le jaune soleil en fond du haut de page, puis alternez avec des sections bleu marine. Bouton ébène, et le hibiscus une seule fois par écran. Utilisez le hibiscus pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 11.6:1, bouton 18.5:1.

```css
:root {
  --fond: #E1BF47;
  --surface: #FDF8E9;
  --texte: #00010C;
  --texte-doux: #2C374D;
  --section: #1A2C69;
  --sur-section: #F6F1E5;
  --bouton: #00010C;
  --sur-bouton: #F6F1E5;
  --accent: #CE464E;
  --sur-accent: #00010C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MUSI-05, sans autre couleur ni dégradé. Fond #E1BF47, texte #00010C, texte secondaire #2C374D. Sections alternées #1A2C69 (texte #F6F1E5). Cartes #FDF8E9. Boutons #00010C (texte #F6F1E5). Accent #CE464E en petites touches (5 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## MUSI-06 · Terracotta & Lin

*Fond coloré · Premium* — Un grand aplat terracotta : la marque est reconnaissable de loin. Le lin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#D0675B` | Terracotta | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#ECDEC2` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#000002` |
| Texte | `#000002` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000002` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#FFF2F0` |
| Accent | `#CAB00F` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000002` |
| Surface | `#FFF0ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#161C29` | Encre | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Le terracotta en fond du haut de page, puis alternez avec des sections lin. Bouton ébène, et le moutarde une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 5.8:1, bouton 19.2:1.

```css
:root {
  --fond: #D0675B;
  --surface: #FFF0ED;
  --texte: #000002;
  --texte-doux: #161C29;
  --section: #ECDEC2;
  --sur-section: #000002;
  --bouton: #000002;
  --sur-bouton: #FFF2F0;
  --accent: #CAB00F;
  --sur-accent: #000002;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MUSI-06, sans autre couleur ni dégradé. Fond #D0675B, texte #000002, texte secondaire #161C29. Sections alternées #ECDEC2 (texte #000002). Cartes #FFF0ED. Boutons #000002 (texte #FFF2F0). Accent #CAB00F en petites touches (5 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## MUSI-07 · Bleu glacier & Turquoise

*Fond teinté · Audacieuse* — Fond bleu glacier pour la lecture, aplats turquoise pour les moments forts, moutarde pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#ADF3FD` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#289CAB` | Turquoise | 25 % | bandeaux, sections alternées, pied de page | `#251024` |
| Texte | `#251024` | Prune nuit | 13 % | titres et paragraphes |  |
| Bouton | `#6C186A` | Prune | 7 % | boutons d’action, une seule couleur pour tous | `#E3F9FC` |
| Accent | `#C4B100` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#251024` |
| Surface | `#EAFBFD` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#684F66` | Mûre | — | légendes, dates, textes secondaires |  |

**Polices** (duo TRIBUNE) : titres **Bebas Neue** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Archivo:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en turquoise. Le bouton prune doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton prune par écran.

**Lisibilité vérifiée** : texte/fond 14.4:1, bouton 9.7:1.

```css
:root {
  --fond: #ADF3FD;
  --surface: #EAFBFD;
  --texte: #251024;
  --texte-doux: #684F66;
  --section: #289CAB;
  --sur-section: #251024;
  --bouton: #6C186A;
  --sur-bouton: #E3F9FC;
  --accent: #C4B100;
  --sur-accent: #251024;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MUSI-07, sans autre couleur ni dégradé. Fond #ADF3FD, texte #251024, texte secondaire #684F66. Sections alternées #289CAB (texte #251024). Cartes #EAFBFD. Boutons #6C186A (texte #E3F9FC). Accent #C4B100 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bebas Neue 400, texte Archivo 400.

## MUSI-08 · Olive nuit & Bleu glacier

*Fond profond · Tech · Hors des sentiers (audacieuse)* — Un fond olive nuit qui reste coloré, jamais noir : élégant, avec un bleu glacier qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#0C2B00` | Olive nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C9E2FF` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#0C2B00` |
| Texte | `#EEF6EB` | Vert pâle | 12 % | titres et paragraphes |  |
| Bouton | `#FFADF2` | Rose orchidée | 8 % | boutons d’action, une seule couleur pour tous | `#0C2B00` |
| Accent | `#D668C8` | Orchidée | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0C2B00` |
| Surface | `#25411B` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#9FA69C` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo TERRAIN) : titres **Dela Gothic One** 400, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Space+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond olive nuit partout, sections bleu glacier pour les témoignages ou les prix. Le bouton rose orchidée est la seule zone claire et vive. Utilisez l’orchidée pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 14.0:1, bouton 9.2:1.

```css
:root {
  --fond: #0C2B00;
  --surface: #25411B;
  --texte: #EEF6EB;
  --texte-doux: #9FA69C;
  --section: #C9E2FF;
  --sur-section: #0C2B00;
  --bouton: #FFADF2;
  --sur-bouton: #0C2B00;
  --accent: #D668C8;
  --sur-accent: #0C2B00;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MUSI-08, sans autre couleur ni dégradé. Fond #0C2B00, texte #EEF6EB, texte secondaire #9FA69C. Sections alternées #C9E2FF (texte #0C2B00). Cartes #25411B. Boutons #FFADF2 (texte #0C2B00). Accent #D668C8 en petites touches (5 % de l’écran). Polices Google Fonts : titres Dela Gothic One 400, texte Space Grotesk 400.

## MUSI-09 · Vert sapin & Bleu horizon V

*Fond profond · Tech · Hors des sentiers (audacieuse)* — Le vert sapin pose une atmosphère de soirée ; le texte crème reste confortable et le rose orchidée signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#093310` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#6DB2FF` | Bleu horizon | 20 % | bandeaux, sections alternées, pied de page | `#093310` |
| Texte | `#FAF0DD` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#6CB2FF` | Bleu horizon | 8 % | boutons d’action, une seule couleur pour tous | `#093310` |
| Accent | `#FD72CF` | Rose orchidée | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#093310` |
| Surface | `#284B2B` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#ADA492` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo AFFICHE) : titres **Unbounded** 800, texte **Space Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Unbounded:wght@800&family=Space+Mono:wght@400;700&display=swap

**Comment faire** : Fond vert sapin partout, sections bleu horizon pour les témoignages ou les prix. Le bouton bleu horizon est la seule zone claire et vive. Utilisez le rose orchidée pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 12.4:1, bouton 6.3:1.

```css
:root {
  --fond: #093310;
  --surface: #284B2B;
  --texte: #FAF0DD;
  --texte-doux: #ADA492;
  --section: #6DB2FF;
  --sur-section: #093310;
  --bouton: #6CB2FF;
  --sur-bouton: #093310;
  --accent: #FD72CF;
  --sur-accent: #093310;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MUSI-09, sans autre couleur ni dégradé. Fond #093310, texte #FAF0DD, texte secondaire #ADA492. Sections alternées #6DB2FF (texte #093310). Cartes #284B2B. Boutons #6CB2FF (texte #093310). Accent #FD72CF en petites touches (5 % de l’écran). Polices Google Fonts : titres Unbounded 800, texte Space Mono 400.

## MUSI-10 · Vert forêt & Vert prairie II

*Fond blanc · Audacieuse · Hors des sentiers (audacieuse)* — Blanc pour lire, vert prairie pour marquer, orchidée pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00A32F` | Vert prairie | 28 % | bandeaux, sections alternées, pied de page | `#041505` |
| Texte | `#041505` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#004D11` | Vert forêt | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#C762B5` | Orchidée | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#041505` |
| Surface | `#EEF7EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4B5F4B` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo TRIBUNE) : titres **Bebas Neue** 400, texte **Archivo** 400. Lien : https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Archivo:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert prairie en haut ou au milieu de page (et en pied de page). Bouton vert forêt, accent orchidée sur les badges. Osez le titre géant en haut de page et un seul bouton vert forêt par écran.

**Lisibilité vérifiée** : texte/fond 18.8:1, bouton 10.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF7EE;
  --texte: #041505;
  --texte-doux: #4B5F4B;
  --section: #00A32F;
  --sur-section: #041505;
  --bouton: #004D11;
  --sur-bouton: #FFFFFF;
  --accent: #C762B5;
  --sur-accent: #041505;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MUSI-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #041505, texte secondaire #4B5F4B. Sections alternées #00A32F (texte #041505). Cartes #EEF7EE. Boutons #004D11 (texte #FFFFFF). Accent #C762B5 en petites touches (4 % de l’écran). Polices Google Fonts : titres Bebas Neue 400, texte Archivo 400.
