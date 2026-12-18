# Télécoms & internet (TELC) · famille Tech & numérique

Idéal pour : opérateurs, fournisseurs d'accès, cybercafés.

Duos de polices conseillés : RESEAU (Red Hat Display + Red Hat Text), SERVICE (Familjen Grotesk + Familjen Grotesk), NEOBANQUE (Sora + Sora).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| TELC-01 | Charbon & Mandarine | Fond blanc | Audacieuse | `#FFFFFF` / `#E9832D` / `#2B1D14` |
| TELC-02 | Bordeaux & Bleu ciel | Fond profond | Sobre | `#5F0800` / `#71B7F5` / `#D3C047` |
| TELC-03 | Grenat & Rouge carmin | Fond blanc | Tech | `#FFFFFF` / `#BF1D34` / `#8B3135` |
| TELC-04 | Ocre & Terracotta | Fond blanc | Audacieuse | `#FFFFFF` / `#D8852F` / `#D8852F` |
| TELC-05 | Bordeaux nuit & Bleu glacier | Fond profond | Sobre | `#400500` / `#CCE4FD` / `#78B4EF` |
| TELC-06 | Bleu glacier & Mandarine | Fond teinté | Tech | `#BBDDFF` / `#FA7F30` / `#004E83` |
| TELC-07 | Bleu glacier & Bleu ciel II | Fond teinté | Audacieuse | `#C9E6FF` / `#5FB9FF` / `#D8862F` |
| TELC-08 | Bleu marine & Grenat | Fond blanc | Sobre · audacieuse | `#FFFFFF` / `#913E52` / `#003B64` |
| TELC-09 | Vert jade & Lin II | Fond coloré | Sobre · audacieuse | `#3A9A8F` / `#F4E8D8` / `#000706` |
| TELC-10 | Aqua & Lin | Fond coloré | Audacieuse · audacieuse | `#65D0C9` / `#F4E8D6` / `#2B1D13` |

## TELC-01 · Charbon & Mandarine

*Fond blanc · Audacieuse* — Le blanc laisse toute la place au mandarine : affirmé sans être bruyant, avec un bouton charbon qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E9832D` | Mandarine | 28 % | bandeaux, sections alternées, pied de page | `#2B1D14` |
| Texte | `#2B1D14` | Charbon | 12 % | titres et paragraphes |  |
| Bouton | `#2B1D14` | Charbon | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#C94235` | Brique | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#FDF5EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#736257` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau mandarine en haut ou au milieu de page (et en pied de page). Bouton charbon, accent brique sur les badges. Osez le titre géant en haut de page et un seul bouton charbon par écran.

**Lisibilité vérifiée** : texte/fond 16.3:1, bouton 16.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FDF5EF;
  --texte: #2B1D14;
  --texte-doux: #736257;
  --section: #E9832D;
  --sur-section: #2B1D14;
  --bouton: #2B1D14;
  --sur-bouton: #FFFFFF;
  --accent: #C94235;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TELC-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2B1D14, texte secondaire #736257. Sections alternées #E9832D (texte #2B1D14). Cartes #FDF5EF. Boutons #2B1D14 (texte #FFFFFF). Accent #C94235 en petites touches (4 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## TELC-02 · Bordeaux & Bleu ciel

*Fond profond · Sobre* — Le bordeaux pose une atmosphère de soirée ; le texte nacre reste confortable et le jaune soleil signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#5F0800` | Bordeaux | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#71B7F5` | Bleu ciel | 20 % | bandeaux, sections alternées, pied de page | `#5F0800` |
| Texte | `#FEF4EB` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#D3C047` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#5F0800` |
| Accent | `#E7CF00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#5F0800` |
| Surface | `#792E22` | Acajou | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B3A9A1` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond bordeaux partout, sections bleu ciel pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. La sobriété vient de la retenue : un seul aplat bleu ciel par page suffit.

**Lisibilité vérifiée** : texte/fond 12.7:1, bouton 7.5:1.

```css
:root {
  --fond: #5F0800;
  --surface: #792E22;
  --texte: #FEF4EB;
  --texte-doux: #B3A9A1;
  --section: #71B7F5;
  --sur-section: #5F0800;
  --bouton: #D3C047;
  --sur-bouton: #5F0800;
  --accent: #E7CF00;
  --sur-accent: #5F0800;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TELC-02, sans autre couleur ni dégradé. Fond #5F0800, texte #FEF4EB, texte secondaire #B3A9A1. Sections alternées #71B7F5 (texte #5F0800). Cartes #792E22. Boutons #D3C047 (texte #5F0800). Accent #E7CF00 en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## TELC-03 · Grenat & Rouge carmin

*Fond blanc · Tech* — Un fond blanc net pour lire, et un grand aplat rouge carmin qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#BF1D34` | Rouge carmin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#231010` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#8B3135` | Grenat | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#CEB400` | Moutarde | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#231010` |
| Surface | `#FFF3F2` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6F5756` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo NEOBANQUE) : titres **Sora** 700, texte **Sora** 400. Lien : https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau rouge carmin en haut ou au milieu de page (et en pied de page). Bouton grenat, accent moutarde sur les badges. Utilisez le moutarde pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 18.2:1, bouton 8.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF3F2;
  --texte: #231010;
  --texte-doux: #6F5756;
  --section: #BF1D34;
  --sur-section: #FFFFFF;
  --bouton: #8B3135;
  --sur-bouton: #FFFFFF;
  --accent: #CEB400;
  --sur-accent: #231010;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TELC-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #231010, texte secondaire #6F5756. Sections alternées #BF1D34 (texte #FFFFFF). Cartes #FFF3F2. Boutons #8B3135 (texte #FFFFFF). Accent #CEB400 en petites touches (4 % de l’écran). Police Google Fonts : Sora (titres 700, texte 400).

## TELC-04 · Ocre & Terracotta

*Fond blanc · Audacieuse* — Le blanc laisse toute la place au ocre : affirmé sans être bruyant, avec un bouton ocre qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D8852F` | Ocre | 28 % | bandeaux, sections alternées, pied de page | `#241000` |
| Texte | `#241000` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#D8852F` | Ocre | 6 % | boutons d’action, une seule couleur pour tous | `#241000` |
| Accent | `#D35641` | Terracotta | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#241000` |
| Surface | `#F8F2EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#705843` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau ocre en haut ou au milieu de page (et en pied de page). Bouton ocre, accent terracotta sur les badges. Osez le titre géant en haut de page et un seul bouton ocre par écran.

**Lisibilité vérifiée** : texte/fond 18.3:1, bouton 6.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F8F2EE;
  --texte: #241000;
  --texte-doux: #705843;
  --section: #D8852F;
  --sur-section: #241000;
  --bouton: #D8852F;
  --sur-bouton: #241000;
  --accent: #D35641;
  --sur-accent: #241000;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TELC-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #241000, texte secondaire #705843. Sections alternées #D8852F (texte #241000). Cartes #F8F2EE. Boutons #D8852F (texte #241000). Accent #D35641 en petites touches (4 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## TELC-05 · Bordeaux nuit & Bleu glacier

*Fond profond · Sobre* — Le bordeaux nuit pose une atmosphère de soirée ; le texte nacre reste confortable et le jaune soleil signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#400500` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#CCE4FD` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#400500` |
| Texte | `#FFEFEC` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#78B4EF` | Bleu horizon | 8 % | boutons d’action, une seule couleur pour tous | `#400500` |
| Accent | `#F3C840` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#400500` |
| Surface | `#542016` | Chocolat | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AC9E9B` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections bleu glacier pour les témoignages ou les prix. Le bouton bleu horizon est la seule zone claire et vive. La sobriété vient de la retenue : un seul aplat bleu glacier par page suffit.

**Lisibilité vérifiée** : texte/fond 15.2:1, bouton 7.7:1.

```css
:root {
  --fond: #400500;
  --surface: #542016;
  --texte: #FFEFEC;
  --texte-doux: #AC9E9B;
  --section: #CCE4FD;
  --sur-section: #400500;
  --bouton: #78B4EF;
  --sur-bouton: #400500;
  --accent: #F3C840;
  --sur-accent: #400500;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TELC-05, sans autre couleur ni dégradé. Fond #400500, texte #FFEFEC, texte secondaire #AC9E9B. Sections alternées #CCE4FD (texte #400500). Cartes #542016. Boutons #78B4EF (texte #400500). Accent #F3C840 en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## TELC-06 · Bleu glacier & Mandarine

*Fond teinté · Tech* — Le bleu glacier donne à la page une douceur colorée : elle respire, et le mandarine donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#BBDDFF` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FA7F30` | Mandarine | 25 % | bandeaux, sections alternées, pied de page | `#06223A` |
| Texte | `#06223A` | Bleu nuit | 13 % | titres et paragraphes |  |
| Bouton | `#004E83` | Bleu indigo | 7 % | boutons d’action, une seule couleur pour tous | `#FFEEE5` |
| Accent | `#C63C46` | Hibiscus | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#EEF6FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#415D79` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en mandarine. Le bouton bleu indigo doit être le seul élément de sa couleur. Utilisez le hibiscus pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 11.5:1, bouton 7.7:1.

```css
:root {
  --fond: #BBDDFF;
  --surface: #EEF6FF;
  --texte: #06223A;
  --texte-doux: #415D79;
  --section: #FA7F30;
  --sur-section: #06223A;
  --bouton: #004E83;
  --sur-bouton: #FFEEE5;
  --accent: #C63C46;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TELC-06, sans autre couleur ni dégradé. Fond #BBDDFF, texte #06223A, texte secondaire #415D79. Sections alternées #FA7F30 (texte #06223A). Cartes #EEF6FF. Boutons #004E83 (texte #FFEEE5). Accent #C63C46 en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## TELC-07 · Bleu glacier & Bleu ciel II

*Fond teinté · Audacieuse* — Un fond bleu glacier, doux mais coloré, porte un texte ébène très lisible ; le bleu ciel s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C9E6FF` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#5FB9FF` | Bleu ciel | 25 % | bandeaux, sections alternées, pied de page | `#180D04` |
| Texte | `#180D04` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#D8862F` | Ocre | 7 % | boutons d’action, une seule couleur pour tous | `#180D04` |
| Accent | `#D5B900` | Safran | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#180D04` |
| Surface | `#F2F9FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5B4D41` | Café | — | légendes, dates, textes secondaires |  |

**Polices** (duo NEOBANQUE) : titres **Sora** 700, texte **Sora** 400. Lien : https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en bleu ciel. Le bouton ocre doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton ocre par écran.

**Lisibilité vérifiée** : texte/fond 14.8:1, bouton 6.7:1.

```css
:root {
  --fond: #C9E6FF;
  --surface: #F2F9FF;
  --texte: #180D04;
  --texte-doux: #5B4D41;
  --section: #5FB9FF;
  --sur-section: #180D04;
  --bouton: #D8862F;
  --sur-bouton: #180D04;
  --accent: #D5B900;
  --sur-accent: #180D04;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TELC-07, sans autre couleur ni dégradé. Fond #C9E6FF, texte #180D04, texte secondaire #5B4D41. Sections alternées #5FB9FF (texte #180D04). Cartes #F2F9FF. Boutons #D8862F (texte #180D04). Accent #D5B900 en petites touches (5 % de l’écran). Police Google Fonts : Sora (titres 700, texte 400).

## TELC-08 · Bleu marine & Grenat

*Fond blanc · Sobre · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat grenat qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#913E52` | Grenat | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#281519` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#003B64` | Bleu marine | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFC09A` | Pêche | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#281519` |
| Surface | `#FCF2F3` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#725B5F` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau grenat en haut ou au milieu de page (et en pied de page). Bouton bleu marine, accent pêche sur les badges. La sobriété vient de la retenue : un seul aplat grenat par page suffit.

**Lisibilité vérifiée** : texte/fond 17.3:1, bouton 11.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF2F3;
  --texte: #281519;
  --texte-doux: #725B5F;
  --section: #913E52;
  --sur-section: #FFFFFF;
  --bouton: #003B64;
  --sur-bouton: #FFFFFF;
  --accent: #FFC09A;
  --sur-accent: #281519;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TELC-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #281519, texte secondaire #725B5F. Sections alternées #913E52 (texte #FFFFFF). Cartes #FCF2F3. Boutons #003B64 (texte #FFFFFF). Accent #FFC09A en petites touches (4 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## TELC-09 · Vert jade & Lin II

*Fond coloré · Sobre · Hors des sentiers (audacieuse)* — Un grand aplat vert jade : la marque est reconnaissable de loin. Le lin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#3A9A8F` | Vert jade | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F4E8D8` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#000706` |
| Texte | `#000706` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000706` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#DDF7F2` |
| Accent | `#CAAE00` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000706` |
| Surface | `#E9FCF8` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#172624` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Le vert jade en fond du haut de page, puis alternez avec des sections lin. Bouton ébène, et le moutarde une seule fois par écran. La sobriété vient de la retenue : un seul aplat lin par page suffit.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 18.1:1.

```css
:root {
  --fond: #3A9A8F;
  --surface: #E9FCF8;
  --texte: #000706;
  --texte-doux: #172624;
  --section: #F4E8D8;
  --sur-section: #000706;
  --bouton: #000706;
  --sur-bouton: #DDF7F2;
  --accent: #CAAE00;
  --sur-accent: #000706;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TELC-09, sans autre couleur ni dégradé. Fond #3A9A8F, texte #000706, texte secondaire #172624. Sections alternées #F4E8D8 (texte #000706). Cartes #E9FCF8. Boutons #000706 (texte #DDF7F2). Accent #CAAE00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## TELC-10 · Aqua & Lin

*Fond coloré · Audacieuse · Hors des sentiers (audacieuse)* — L’aqua occupe l’espace comme une affiche ; le jaune soleil n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#65D0C9` | Aqua | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F4E8D6` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#2B1D13` |
| Texte | `#2B1D13` | Charbon | 13 % | titres et paragraphes |  |
| Bouton | `#2B1D13` | Charbon | 7 % | boutons d’action, une seule couleur pour tous | `#FCF0DD` |
| Accent | `#DECA16` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2B1D13` |
| Surface | `#E9FCFA` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#59483D` | Café | — | légendes, dates, textes secondaires |  |

**Polices** (duo NEOBANQUE) : titres **Sora** 700, texte **Sora** 400. Lien : https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap

**Comment faire** : L’aqua en fond du haut de page, puis alternez avec des sections lin. Bouton charbon, et le jaune soleil une seule fois par écran. Osez le titre géant en haut de page et un seul bouton charbon par écran.

**Lisibilité vérifiée** : texte/fond 8.9:1, bouton 14.5:1.

```css
:root {
  --fond: #65D0C9;
  --surface: #E9FCFA;
  --texte: #2B1D13;
  --texte-doux: #59483D;
  --section: #F4E8D6;
  --sur-section: #2B1D13;
  --bouton: #2B1D13;
  --sur-bouton: #FCF0DD;
  --accent: #DECA16;
  --sur-accent: #2B1D13;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TELC-10, sans autre couleur ni dégradé. Fond #65D0C9, texte #2B1D13, texte secondaire #59483D. Sections alternées #F4E8D6 (texte #2B1D13). Cartes #E9FCFA. Boutons #2B1D13 (texte #FCF0DD). Accent #DECA16 en petites touches (5 % de l’écran). Police Google Fonts : Sora (titres 700, texte 400).
