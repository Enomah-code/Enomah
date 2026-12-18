# Supermarché & distribution (SUPR) · famille Commerce, services & société

Idéal pour : supérettes, grossistes, boutiques de quartier.

Duos de polices conseillés : SERVICE (Familjen Grotesk + Familjen Grotesk), SNACK (Shrikhand + DM Sans), SIGNAL (Anton + Barlow).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| SUPR-01 | Vert nuit & Vert palmier | Fond blanc | Audacieuse | `#FFFFFF` / `#007518` / `#0A260B` |
| SUPR-02 | Bleu indigo & Grenat | Fond blanc | Solaire | `#FFFFFF` / `#98232B` / `#004F7D` |
| SUPR-03 | Bordeaux & Bleu horizon II | Fond profond | Sobre | `#560205` / `#7CADEB` / `#A4D19B` |
| SUPR-04 | Vanille & Vert émeraude | Fond teinté | Audacieuse | `#F4E5BE` / `#018500` / `#6C000A` |
| SUPR-05 | Vert pomme & Cacao II | Fond coloré | Solaire | `#59D06B` / `#4E0D15` / `#011504` |
| SUPR-06 | Cacao & Bleu glacier II | Fond profond | Sobre | `#53000F` / `#C7DDF2` / `#80BFFB` |
| SUPR-07 | Bordeaux & Vert pomme | Fond blanc | Audacieuse | `#FFFFFF` / `#45C22B` / `#650019` |
| SUPR-08 | Vert forêt & Mandarine | Fond blanc | Audacieuse · audacieuse | `#FFFFFF` / `#DC8421` / `#004C07` |
| SUPR-09 | Mandarine & Vert sapin II | Fond coloré | Solaire · audacieuse | `#FA7D2F` / `#003B15` / `#003B15` |
| SUPR-10 | Sable & Ambre | Fond teinté | Sobre · audacieuse | `#F2D4C0` / `#D89665` / `#021605` |

## SUPR-01 · Vert nuit & Vert palmier

*Fond blanc · Audacieuse* — Un fond blanc net pour lire, et un grand aplat vert palmier qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#007518` | Vert palmier | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0A260B` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#0A260B` | Vert nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#CAB500` | Moutarde | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0A260B` |
| Surface | `#F0F6F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#506E4F` | Vert olive | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert palmier en haut ou au milieu de page (et en pied de page). Bouton vert nuit, accent moutarde sur les badges. Osez le titre géant en haut de page et un seul bouton vert nuit par écran.

**Lisibilité vérifiée** : texte/fond 16.2:1, bouton 16.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F6F0;
  --texte: #0A260B;
  --texte-doux: #506E4F;
  --section: #007518;
  --sur-section: #FFFFFF;
  --bouton: #0A260B;
  --sur-bouton: #FFFFFF;
  --accent: #CAB500;
  --sur-accent: #0A260B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SUPR-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0A260B, texte secondaire #506E4F. Sections alternées #007518 (texte #FFFFFF). Cartes #F0F6F0. Boutons #0A260B (texte #FFFFFF). Accent #CAB500 en petites touches (4 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## SUPR-02 · Bleu indigo & Grenat

*Fond blanc · Solaire* — Un fond blanc net pour lire, et un grand aplat grenat qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#98232B` | Grenat | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#270506` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004F7D` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#00A23E` | Vert prairie | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#270506` |
| Surface | `#FDF4F3` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#784E4B` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo SNACK) : titres **Shrikhand** 400, texte **DM Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Shrikhand&family=DM+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau grenat en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent vert prairie sur les badges. Alternez des sections grenat et blanc pour rythmer la page ; le vert prairie fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 8.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FDF4F3;
  --texte: #270506;
  --texte-doux: #784E4B;
  --section: #98232B;
  --sur-section: #FFFFFF;
  --bouton: #004F7D;
  --sur-bouton: #FFFFFF;
  --accent: #00A23E;
  --sur-accent: #270506;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SUPR-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #270506, texte secondaire #784E4B. Sections alternées #98232B (texte #FFFFFF). Cartes #FDF4F3. Boutons #004F7D (texte #FFFFFF). Accent #00A23E en petites touches (4 % de l’écran). Polices Google Fonts : titres Shrikhand 400, texte DM Sans 400.

## SUPR-03 · Bordeaux & Bleu horizon II

*Fond profond · Sobre* — Le bordeaux pose une atmosphère de soirée ; le texte crème reste confortable et le vert gazon signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#560205` | Bordeaux | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7CADEB` | Bleu horizon | 20 % | bandeaux, sections alternées, pied de page | `#560205` |
| Texte | `#FAEFDB` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#A4D19B` | Pistache | 8 % | boutons d’action, une seule couleur pour tous | `#560205` |
| Accent | `#65A259` | Vert gazon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#560205` |
| Surface | `#6F2722` | Acajou | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AEA491` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Fond bordeaux partout, sections bleu horizon pour les témoignages ou les prix. Le bouton pistache est la seule zone claire et vive. La sobriété vient de la retenue : un seul aplat bleu horizon par page suffit.

**Lisibilité vérifiée** : texte/fond 13.1:1, bouton 8.7:1.

```css
:root {
  --fond: #560205;
  --surface: #6F2722;
  --texte: #FAEFDB;
  --texte-doux: #AEA491;
  --section: #7CADEB;
  --sur-section: #560205;
  --bouton: #A4D19B;
  --sur-bouton: #560205;
  --accent: #65A259;
  --sur-accent: #560205;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SUPR-03, sans autre couleur ni dégradé. Fond #560205, texte #FAEFDB, texte secondaire #AEA491. Sections alternées #7CADEB (texte #560205). Cartes #6F2722. Boutons #A4D19B (texte #560205). Accent #65A259 en petites touches (5 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.

## SUPR-04 · Vanille & Vert émeraude

*Fond teinté · Audacieuse* — Un fond vanille, doux mais coloré, porte un texte bordeaux nuit très lisible ; le vert émeraude s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F4E5BE` | Vanille | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#018500` | Vert émeraude | 25 % | bandeaux, sections alternées, pied de page | `#FFFDF8` |
| Texte | `#2D0F0D` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#6C000A` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#F8F3E6` |
| Accent | `#CFB30C` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2D0F0D` |
| Surface | `#FAF6ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#734E4A` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Gardez le vanille comme fond général, une section sur deux en vert émeraude. Le bouton bordeaux doit être le seul élément de sa couleur. Osez le titre géant en haut de page et un seul bouton bordeaux par écran.

**Lisibilité vérifiée** : texte/fond 14.2:1, bouton 11.5:1.

```css
:root {
  --fond: #F4E5BE;
  --surface: #FAF6ED;
  --texte: #2D0F0D;
  --texte-doux: #734E4A;
  --section: #018500;
  --sur-section: #FFFDF8;
  --bouton: #6C000A;
  --sur-bouton: #F8F3E6;
  --accent: #CFB30C;
  --sur-accent: #2D0F0D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SUPR-04, sans autre couleur ni dégradé. Fond #F4E5BE, texte #2D0F0D, texte secondaire #734E4A. Sections alternées #018500 (texte #FFFDF8). Cartes #FAF6ED. Boutons #6C000A (texte #F8F3E6). Accent #CFB30C en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## SUPR-05 · Vert pomme & Cacao II

*Fond coloré · Solaire* — Le vert pomme occupe l’espace comme une affiche ; le jaune soleil n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#59D06B` | Vert pomme | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#4E0D15` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#FCF4E4` |
| Texte | `#011504` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#011504` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#FCF4E4` |
| Accent | `#E7CD00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#011504` |
| Surface | `#F0FCF0` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#314934` | Vert forêt | — | légendes, dates, textes secondaires |  |

**Polices** (duo SNACK) : titres **Shrikhand** 400, texte **DM Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Shrikhand&family=DM+Sans:wght@400;600&display=swap

**Comment faire** : Le vert pomme en fond du haut de page, puis alternez avec des sections cacao. Bouton ébène, et le jaune soleil une seule fois par écran. Alternez des sections cacao et vert pomme pour rythmer la page ; le jaune soleil fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 9.6:1, bouton 17.3:1.

```css
:root {
  --fond: #59D06B;
  --surface: #F0FCF0;
  --texte: #011504;
  --texte-doux: #314934;
  --section: #4E0D15;
  --sur-section: #FCF4E4;
  --bouton: #011504;
  --sur-bouton: #FCF4E4;
  --accent: #E7CD00;
  --sur-accent: #011504;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SUPR-05, sans autre couleur ni dégradé. Fond #59D06B, texte #011504, texte secondaire #314934. Sections alternées #4E0D15 (texte #FCF4E4). Cartes #F0FCF0. Boutons #011504 (texte #FCF4E4). Accent #E7CD00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Shrikhand 400, texte DM Sans 400.

## SUPR-06 · Cacao & Bleu glacier II

*Fond profond · Sobre* — Un fond cacao qui reste coloré, jamais noir : élégant, avec un bleu glacier qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#53000F` | Cacao | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C7DDF2` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#53000F` |
| Texte | `#FFF3F2` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#80BFFB` | Bleu ciel | 8 % | boutons d’action, une seule couleur pour tous | `#53000F` |
| Accent | `#4A9C4D` | Vert moringa | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#6E272B` | Bordeaux | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B0A5A4` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond cacao partout, sections bleu glacier pour les témoignages ou les prix. Le bouton bleu ciel est la seule zone claire et vive. La sobriété vient de la retenue : un seul aplat bleu glacier par page suffit.

**Lisibilité vérifiée** : texte/fond 14.1:1, bouton 7.8:1.

```css
:root {
  --fond: #53000F;
  --surface: #6E272B;
  --texte: #FFF3F2;
  --texte-doux: #B0A5A4;
  --section: #C7DDF2;
  --sur-section: #53000F;
  --bouton: #80BFFB;
  --sur-bouton: #53000F;
  --accent: #4A9C4D;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SUPR-06, sans autre couleur ni dégradé. Fond #53000F, texte #FFF3F2, texte secondaire #B0A5A4. Sections alternées #C7DDF2 (texte #53000F). Cartes #6E272B. Boutons #80BFFB (texte #53000F). Accent #4A9C4D en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## SUPR-07 · Bordeaux & Vert pomme

*Fond blanc · Audacieuse* — Le blanc laisse toute la place au vert pomme : affirmé sans être bruyant, avec un bouton bordeaux qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#45C22B` | Vert pomme | 28 % | bandeaux, sections alternées, pied de page | `#021500` |
| Texte | `#021500` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#650019` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#E5C321` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#021500` |
| Surface | `#EEF6ED` | Albâtre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#486043` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert pomme en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton bordeaux par écran.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 13.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF6ED;
  --texte: #021500;
  --texte-doux: #486043;
  --section: #45C22B;
  --sur-section: #021500;
  --bouton: #650019;
  --sur-bouton: #FFFFFF;
  --accent: #E5C321;
  --sur-accent: #021500;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SUPR-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #021500, texte secondaire #486043. Sections alternées #45C22B (texte #021500). Cartes #EEF6ED. Boutons #650019 (texte #FFFFFF). Accent #E5C321 en petites touches (4 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.

## SUPR-08 · Vert forêt & Mandarine

*Fond blanc · Audacieuse · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au mandarine : affirmé sans être bruyant, avec un bouton vert forêt qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#DC8421` | Mandarine | 28 % | bandeaux, sections alternées, pied de page | `#1E0C00` |
| Texte | `#1E0C00` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#004C07` | Vert forêt | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#036ED1` | Bleu cobalt | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#F9F2ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6B5542` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SNACK) : titres **Shrikhand** 400, texte **DM Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Shrikhand&family=DM+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau mandarine en haut ou au milieu de page (et en pied de page). Bouton vert forêt, accent bleu cobalt sur les badges. Osez le titre géant en haut de page et un seul bouton vert forêt par écran.

**Lisibilité vérifiée** : texte/fond 19.0:1, bouton 10.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F9F2ED;
  --texte: #1E0C00;
  --texte-doux: #6B5542;
  --section: #DC8421;
  --sur-section: #1E0C00;
  --bouton: #004C07;
  --sur-bouton: #FFFFFF;
  --accent: #036ED1;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SUPR-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1E0C00, texte secondaire #6B5542. Sections alternées #DC8421 (texte #1E0C00). Cartes #F9F2ED. Boutons #004C07 (texte #FFFFFF). Accent #036ED1 en petites touches (4 % de l’écran). Polices Google Fonts : titres Shrikhand 400, texte DM Sans 400.

## SUPR-09 · Mandarine & Vert sapin II

*Fond coloré · Solaire · Hors des sentiers (audacieuse)* — Un grand aplat mandarine : la marque est reconnaissable de loin. Le vert sapin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FA7D2F` | Mandarine | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003B15` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#F8F1DF` |
| Texte | `#000000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#003B15` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#F8F1DF` |
| Accent | `#006FBD` | Bleu canard | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#FFF2EB` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#222222` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Le mandarine en fond du haut de page, puis alternez avec des sections vert sapin. Bouton vert sapin, et le bleu canard une seule fois par écran. Alternez des sections vert sapin et mandarine pour rythmer la page ; le bleu canard fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 8.0:1, bouton 11.4:1.

```css
:root {
  --fond: #FA7D2F;
  --surface: #FFF2EB;
  --texte: #000000;
  --texte-doux: #222222;
  --section: #003B15;
  --sur-section: #F8F1DF;
  --bouton: #003B15;
  --sur-bouton: #F8F1DF;
  --accent: #006FBD;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SUPR-09, sans autre couleur ni dégradé. Fond #FA7D2F, texte #000000, texte secondaire #222222. Sections alternées #003B15 (texte #F8F1DF). Cartes #FFF2EB. Boutons #003B15 (texte #F8F1DF). Accent #006FBD en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## SUPR-10 · Sable & Ambre

*Fond teinté · Sobre · Hors des sentiers (audacieuse)* — Fond sable pour la lecture, aplats ambre pour les moments forts, bleu cobalt pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F2D4C0` | Sable | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D89665` | Ambre | 25 % | bandeaux, sections alternées, pied de page | `#021605` |
| Texte | `#021605` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#021605` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#FFF2E5` |
| Accent | `#3270C8` | Bleu cobalt | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#FDF5F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3E5640` | Vert forêt | — | légendes, dates, textes secondaires |  |

**Polices** (duo SIGNAL) : titres **Anton** 400, texte **Barlow** 400. Lien : https://fonts.googleapis.com/css2?family=Anton&family=Barlow:wght@400;600&display=swap

**Comment faire** : Gardez le sable comme fond général, une section sur deux en ambre. Le bouton ébène doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat ambre par page suffit.

**Lisibilité vérifiée** : texte/fond 13.4:1, bouton 17.0:1.

```css
:root {
  --fond: #F2D4C0;
  --surface: #FDF5F0;
  --texte: #021605;
  --texte-doux: #3E5640;
  --section: #D89665;
  --sur-section: #021605;
  --bouton: #021605;
  --sur-bouton: #FFF2E5;
  --accent: #3270C8;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SUPR-10, sans autre couleur ni dégradé. Fond #F2D4C0, texte #021605, texte secondaire #3E5640. Sections alternées #D89665 (texte #021605). Cartes #FDF5F0. Boutons #021605 (texte #FFF2E5). Accent #3270C8 en petites touches (5 % de l’écran). Polices Google Fonts : titres Anton 400, texte Barlow 400.
