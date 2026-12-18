# Mode & prêt-à-porter (MODE) · famille Mode, beauté & lifestyle

Idéal pour : marques de vêtements, boutiques, créateurs.

Duos de polices conseillés : BIJOU (Bodoni Moda + Jost), DEFILE (Syne + Epilogue), FACADE (Darker Grotesque + Hanken Grotesk).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| MODE-01 | Châtaigne & Mûre | Fond blanc | Minimaliste | `#FFFFFF` / `#8A366E` / `#6F4300` |
| MODE-02 | Bordeaux nuit & Abricot | Fond profond | Premium | `#340E0F` / `#FDB86F` / `#F68AB3` |
| MODE-03 | Vieux rose & Cacao | Fond coloré | Audacieuse | `#D26E9A` / `#3A2200` / `#130700` |
| MODE-04 | Rose bonbon & Brun nuit | Fond coloré | Minimaliste | `#E68894` / `#331A00` / `#602149` |
| MODE-05 | Bordeaux & Rouge carmin II | Fond blanc | Premium | `#FFFFFF` / `#A2313D` / `#70282D` |
| MODE-06 | Grenat & Cannelle | Fond blanc | Audacieuse | `#FFFFFF` / `#8A5700` / `#92002E` |
| MODE-07 | Bordeaux nuit & Bissap | Fond blanc | Minimaliste | `#FFFFFF` / `#802457` / `#240516` |
| MODE-08 | Rose pâle & Caramel | Fond teinté | Audacieuse · audacieuse | `#FFDCD6` / `#BA6D00` / `#210F00` |
| MODE-09 | Bordeaux nuit & Lin II | Fond profond | Audacieuse · audacieuse | `#380B11` / `#F8DCC5` / `#FFB877` |
| MODE-10 | Bleu glacier & Corail | Fond teinté | Audacieuse · audacieuse | `#AEF6FE` / `#FF695C` / `#004F56` |

## MODE-01 · Châtaigne & Mûre

*Fond blanc · Minimaliste* — Un fond blanc net pour lire, et un grand aplat mûre qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#8A366E` | Mûre | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#28111F` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#6F4300` | Châtaigne | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#0086C9` | Bleu azur | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#FAF3F7` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#735767` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau mûre en haut ou au milieu de page (et en pied de page). Bouton châtaigne, accent bleu azur sur les badges. Une seule couleur vive suffit : le bleu azur devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 17.6:1, bouton 8.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FAF3F7;
  --texte: #28111F;
  --texte-doux: #735767;
  --section: #8A366E;
  --sur-section: #FFFFFF;
  --bouton: #6F4300;
  --sur-bouton: #FFFFFF;
  --accent: #0086C9;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MODE-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #28111F, texte secondaire #735767. Sections alternées #8A366E (texte #FFFFFF). Cartes #FAF3F7. Boutons #6F4300 (texte #FFFFFF). Accent #0086C9 en petites touches (4 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## MODE-02 · Bordeaux nuit & Abricot

*Fond profond · Premium* — Un fond bordeaux nuit qui reste coloré, jamais noir : élégant, avec un abricot qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#340E0F` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FDB86F` | Abricot | 20 % | bandeaux, sections alternées, pied de page | `#340E0F` |
| Texte | `#FFEFEE` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#F68AB3` | Rose bonbon | 8 % | boutons d’action, une seule couleur pour tous | `#340E0F` |
| Accent | `#C4437B` | Framboise | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#482323` | Chocolat | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AB9D9C` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections abricot pour les témoignages ou les prix. Le bouton rose bonbon est la seule zone claire et vive. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 15.5:1, bouton 7.6:1.

```css
:root {
  --fond: #340E0F;
  --surface: #482323;
  --texte: #FFEFEE;
  --texte-doux: #AB9D9C;
  --section: #FDB86F;
  --sur-section: #340E0F;
  --bouton: #F68AB3;
  --sur-bouton: #340E0F;
  --accent: #C4437B;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MODE-02, sans autre couleur ni dégradé. Fond #340E0F, texte #FFEFEE, texte secondaire #AB9D9C. Sections alternées #FDB86F (texte #340E0F). Cartes #482323. Boutons #F68AB3 (texte #340E0F). Accent #C4437B en petites touches (5 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.

## MODE-03 · Vieux rose & Cacao

*Fond coloré · Audacieuse* — Un grand aplat vieux rose : la marque est reconnaissable de loin. Le cacao calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#D26E9A` | Vieux rose | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#3A2200` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#FFF2F7` |
| Texte | `#130700` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#130700` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#FFF2F7` |
| Accent | `#0084C8` | Bleu azur | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#130700` |
| Surface | `#FFF2F6` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#312214` | Cacao | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Le vieux rose en fond du haut de page, puis alternez avec des sections cacao. Bouton ébène, et le bleu azur une seule fois par écran. Osez le titre géant en haut de page et un seul bouton ébène par écran.

**Lisibilité vérifiée** : texte/fond 6.1:1, bouton 18.2:1.

```css
:root {
  --fond: #D26E9A;
  --surface: #FFF2F6;
  --texte: #130700;
  --texte-doux: #312214;
  --section: #3A2200;
  --sur-section: #FFF2F7;
  --bouton: #130700;
  --sur-bouton: #FFF2F7;
  --accent: #0084C8;
  --sur-accent: #130700;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MODE-03, sans autre couleur ni dégradé. Fond #D26E9A, texte #130700, texte secondaire #312214. Sections alternées #3A2200 (texte #FFF2F7). Cartes #FFF2F6. Boutons #130700 (texte #FFF2F7). Accent #0084C8 en petites touches (5 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## MODE-04 · Rose bonbon & Brun nuit

*Fond coloré · Minimaliste* — Le rose bonbon occupe l’espace comme une affiche ; le rose poudré n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E68894` | Rose bonbon | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#331A00` | Brun nuit | 20 % | bandeaux, sections alternées, pied de page | `#FCF2E0` |
| Texte | `#1B1106` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#602149` | Prune | 7 % | boutons d’action, une seule couleur pour tous | `#FCF2E0` |
| Accent | `#FFB3DE` | Rose poudré | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1B1106` |
| Surface | `#FFF6F6` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#403528` | Chocolat | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Le rose bonbon en fond du haut de page, puis alternez avec des sections brun nuit. Bouton prune, et le rose poudré une seule fois par écran. Une seule couleur vive suffit : le rose poudré devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 7.4:1, bouton 10.4:1.

```css
:root {
  --fond: #E68894;
  --surface: #FFF6F6;
  --texte: #1B1106;
  --texte-doux: #403528;
  --section: #331A00;
  --sur-section: #FCF2E0;
  --bouton: #602149;
  --sur-bouton: #FCF2E0;
  --accent: #FFB3DE;
  --sur-accent: #1B1106;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MODE-04, sans autre couleur ni dégradé. Fond #E68894, texte #1B1106, texte secondaire #403528. Sections alternées #331A00 (texte #FCF2E0). Cartes #FFF6F6. Boutons #602149 (texte #FCF2E0). Accent #FFB3DE en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## MODE-05 · Bordeaux & Rouge carmin II

*Fond blanc · Premium* — Un fond blanc net pour lire, et un grand aplat rouge carmin qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#A2313D` | Rouge carmin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#291011` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#70282D` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#C13A8D` | Fuchsia | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#FCF2F2` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#765656` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau rouge carmin en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent fuchsia sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 17.8:1, bouton 10.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF2F2;
  --texte: #291011;
  --texte-doux: #765656;
  --section: #A2313D;
  --sur-section: #FFFFFF;
  --bouton: #70282D;
  --sur-bouton: #FFFFFF;
  --accent: #C13A8D;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MODE-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #291011, texte secondaire #765656. Sections alternées #A2313D (texte #FFFFFF). Cartes #FCF2F2. Boutons #70282D (texte #FFFFFF). Accent #C13A8D en petites touches (4 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.

## MODE-06 · Grenat & Cannelle

*Fond blanc · Audacieuse* — Blanc pour lire, cannelle pour marquer, bleu canard pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#8A5700` | Cannelle | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#23180B` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#92002E` | Grenat | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#007BC7` | Bleu canard | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#FBF4ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6C5F50` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau cannelle en haut ou au milieu de page (et en pied de page). Bouton grenat, accent bleu canard sur les badges. Osez le titre géant en haut de page et un seul bouton grenat par écran.

**Lisibilité vérifiée** : texte/fond 17.4:1, bouton 9.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF4ED;
  --texte: #23180B;
  --texte-doux: #6C5F50;
  --section: #8A5700;
  --sur-section: #FFFFFF;
  --bouton: #92002E;
  --sur-bouton: #FFFFFF;
  --accent: #007BC7;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MODE-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #23180B, texte secondaire #6C5F50. Sections alternées #8A5700 (texte #FFFFFF). Cartes #FBF4ED. Boutons #92002E (texte #FFFFFF). Accent #007BC7 en petites touches (4 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## MODE-07 · Bordeaux nuit & Bissap

*Fond blanc · Minimaliste* — Blanc pour lire, bissap pour marquer, bleu canard pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#802457` | Bissap | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#240516` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#240516` | Bordeaux nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#0071AC` | Bleu canard | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#FAF3F6` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#744D5F` | Mûre | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bissap en haut ou au milieu de page (et en pied de page). Bouton bordeaux nuit, accent bleu canard sur les badges. Une seule couleur vive suffit : le bleu canard devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 18.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FAF3F6;
  --texte: #240516;
  --texte-doux: #744D5F;
  --section: #802457;
  --sur-section: #FFFFFF;
  --bouton: #240516;
  --sur-bouton: #FFFFFF;
  --accent: #0071AC;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MODE-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #240516, texte secondaire #744D5F. Sections alternées #802457 (texte #FFFFFF). Cartes #FAF3F6. Boutons #240516 (texte #FFFFFF). Accent #0071AC en petites touches (4 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.

## MODE-08 · Rose pâle & Caramel

*Fond teinté · Audacieuse · Hors des sentiers (audacieuse)* — Fond rose pâle pour la lecture, aplats caramel pour les moments forts, orchidée pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFDCD6` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#BA6D00` | Caramel | 25 % | bandeaux, sections alternées, pied de page | `#210F00` |
| Texte | `#210F00` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#210F00` | Brun nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FDF4E4` |
| Accent | `#E75CD5` | Orchidée | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#210F00` |
| Surface | `#FEF4F3` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#664F3B` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo DEFILE) : titres **Syne** 800, texte **Epilogue** 400. Lien : https://fonts.googleapis.com/css2?family=Syne:wght@800&family=Epilogue:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en caramel. Le bouton brun nuit doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton brun nuit par écran.

**Lisibilité vérifiée** : texte/fond 14.5:1, bouton 17.0:1.

```css
:root {
  --fond: #FFDCD6;
  --surface: #FEF4F3;
  --texte: #210F00;
  --texte-doux: #664F3B;
  --section: #BA6D00;
  --sur-section: #210F00;
  --bouton: #210F00;
  --sur-bouton: #FDF4E4;
  --accent: #E75CD5;
  --sur-accent: #210F00;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MODE-08, sans autre couleur ni dégradé. Fond #FFDCD6, texte #210F00, texte secondaire #664F3B. Sections alternées #BA6D00 (texte #210F00). Cartes #FEF4F3. Boutons #210F00 (texte #FDF4E4). Accent #E75CD5 en petites touches (5 % de l’écran). Polices Google Fonts : titres Syne 800, texte Epilogue 400.

## MODE-09 · Bordeaux nuit & Lin II

*Fond profond · Audacieuse · Hors des sentiers (audacieuse)* — Le bordeaux nuit profond crée une ambiance feutrée ; l’abricot du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#380B11` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F8DCC5` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#380B11` |
| Texte | `#FFEFEF` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#FFB877` | Abricot | 8 % | boutons d’action, une seule couleur pour tous | `#380B11` |
| Accent | `#009DA7` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#380B11` |
| Surface | `#4B2124` | Chocolat | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AC9D9D` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo BIJOU) : titres **Bodoni Moda** 500, texte **Jost** 400. Lien : https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400;600&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections lin pour les témoignages ou les prix. Le bouton abricot est la seule zone claire et vive. Osez le titre géant en haut de page et un seul bouton abricot par écran.

**Lisibilité vérifiée** : texte/fond 15.4:1, bouton 10.1:1.

```css
:root {
  --fond: #380B11;
  --surface: #4B2124;
  --texte: #FFEFEF;
  --texte-doux: #AC9D9D;
  --section: #F8DCC5;
  --sur-section: #380B11;
  --bouton: #FFB877;
  --sur-bouton: #380B11;
  --accent: #009DA7;
  --sur-accent: #380B11;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MODE-09, sans autre couleur ni dégradé. Fond #380B11, texte #FFEFEF, texte secondaire #AC9D9D. Sections alternées #F8DCC5 (texte #380B11). Cartes #4B2124. Boutons #FFB877 (texte #380B11). Accent #009DA7 en petites touches (5 % de l’écran). Polices Google Fonts : titres Bodoni Moda 500, texte Jost 400.

## MODE-10 · Bleu glacier & Corail

*Fond teinté · Audacieuse · Hors des sentiers (audacieuse)* — Un fond bleu glacier, doux mais coloré, porte un texte bordeaux nuit très lisible ; le corail s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#AEF6FE` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FF695C` | Corail | 25 % | bandeaux, sections alternées, pied de page | `#230705` |
| Texte | `#230705` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#004F56` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#F7F3E7` |
| Accent | `#FFBA89` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#230705` |
| Surface | `#EBFCFE` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6C4943` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo FACADE) : titres **Darker Grotesque** 900, texte **Hanken Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Darker+Grotesque:wght@900&family=Hanken+Grotesk:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en corail. Le bouton vert bouteille doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton vert bouteille par écran.

**Lisibilité vérifiée** : texte/fond 15.8:1, bouton 8.4:1.

```css
:root {
  --fond: #AEF6FE;
  --surface: #EBFCFE;
  --texte: #230705;
  --texte-doux: #6C4943;
  --section: #FF695C;
  --sur-section: #230705;
  --bouton: #004F56;
  --sur-bouton: #F7F3E7;
  --accent: #FFBA89;
  --sur-accent: #230705;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES MODE-10, sans autre couleur ni dégradé. Fond #AEF6FE, texte #230705, texte secondaire #6C4943. Sections alternées #FF695C (texte #230705). Cartes #EBFCFE. Boutons #004F56 (texte #F7F3E7). Accent #FFBA89 en petites touches (5 % de l’écran). Polices Google Fonts : titres Darker Grotesque 900, texte Hanken Grotesk 400.
