# Petite enfance & crèche (ENFA) · famille Éducation & formation

Idéal pour : crèches, jardins d'enfants, jouets.

Duos de polices conseillés : COMPTINE (Fredoka + Atkinson Hyperlegible), GOURMAND (Baloo 2 + Nunito), RECREE (Bricolage Grotesque + Bricolage Grotesque).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| ENFA-01 | Rose pâle & Sarcelle | Fond teinté | Douce | `#F1D3E3` / `#24797C` / `#4F243E` |
| ENFA-02 | Bleu ciel & Rose pâle II | Fond coloré | Solaire | `#76D1F4` / `#FFDAD2` / `#1C5518` |
| ENFA-03 | Lin & Eucalyptus | Fond teinté | Douce | `#F0DFC1` / `#479BA4` / `#341327` |
| ENFA-04 | Pêche & Terracotta | Fond teinté | Solaire | `#FFCBC2` / `#D76D5D` / `#882217` |
| ENFA-05 | Vert sapin & Sarcelle | Fond blanc | Douce | `#FFFFFF` / `#007872` / `#0C3A00` |
| ENFA-06 | Bleu marine & Vert prairie | Fond blanc | Solaire | `#FFFFFF` / `#44A400` / `#002E6B` |
| ENFA-07 | Vert forêt & Sarcelle | Fond blanc | Douce | `#FFFFFF` / `#008D92` / `#004E24` |
| ENFA-08 | Menthe & Cacao | Fond coloré | Douce · audacieuse | `#94F1BC` / `#47201E` / `#052616` |
| ENFA-09 | Rose bonbon & Brume | Fond coloré | Solaire · audacieuse | `#F891C4` / `#D7EFF2` / `#210414` |
| ENFA-10 | Bleu pétrole & Fuchsia | Fond blanc | Solaire · audacieuse | `#FFFFFF` / `#CD31A3` / `#006169` |

## ENFA-01 · Rose pâle & Sarcelle

*Fond teinté · Douce* — Fond rose pâle pour la lecture, aplats sarcelle pour les moments forts, jaune soleil pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F1D3E3` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#24797C` | Sarcelle | 25 % | bandeaux, sections alternées, pied de page | `#E9FBFB` |
| Texte | `#2D1824` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#4F243E` | Aubergine | 7 % | boutons d’action, une seule couleur pour tous | `#E9FBFB` |
| Accent | `#E3C200` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2D1824` |
| Surface | `#F9F1F5` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6C5360` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo COMPTINE) : titres **Fredoka** 600, texte **Atkinson Hyperlegible** 400. Lien : https://fonts.googleapis.com/css2?family=Fredoka:wght@600&family=Atkinson+Hyperlegible:wght@400;700&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en sarcelle. Le bouton aubergine doit être le seul élément de sa couleur. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 12.0:1, bouton 11.9:1.

```css
:root {
  --fond: #F1D3E3;
  --surface: #F9F1F5;
  --texte: #2D1824;
  --texte-doux: #6C5360;
  --section: #24797C;
  --sur-section: #E9FBFB;
  --bouton: #4F243E;
  --sur-bouton: #E9FBFB;
  --accent: #E3C200;
  --sur-accent: #2D1824;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENFA-01, sans autre couleur ni dégradé. Fond #F1D3E3, texte #2D1824, texte secondaire #6C5360. Sections alternées #24797C (texte #E9FBFB). Cartes #F9F1F5. Boutons #4F243E (texte #E9FBFB). Accent #E3C200 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fredoka 600, texte Atkinson Hyperlegible 400.

## ENFA-02 · Bleu ciel & Rose pâle II

*Fond coloré · Solaire* — Le bleu ciel en plein écran fait toute l’identité ; le bordeaux nuit donne la force du texte et le rose pâle structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#76D1F4` | Bleu ciel | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FFDAD2` | Rose pâle | 20 % | bandeaux, sections alternées, pied de page | `#260F0A` |
| Texte | `#260F0A` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#1C5518` | Vert forêt | 7 % | boutons d’action, une seule couleur pour tous | `#FFF2E4` |
| Accent | `#7FDF76` | Vert pomme | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#260F0A` |
| Surface | `#ECF9FF` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#60453E` | Café | — | légendes, dates, textes secondaires |  |

**Polices** (duo GOURMAND) : titres **Baloo 2** 800, texte **Nunito** 400. Lien : https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&family=Nunito:wght@400;600&display=swap

**Comment faire** : Le bleu ciel en fond du haut de page, puis alternez avec des sections rose pâle. Bouton vert forêt, et le vert pomme une seule fois par écran. Alternez des sections rose pâle et bleu ciel pour rythmer la page ; le vert pomme fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 10.6:1, bouton 8.1:1.

```css
:root {
  --fond: #76D1F4;
  --surface: #ECF9FF;
  --texte: #260F0A;
  --texte-doux: #60453E;
  --section: #FFDAD2;
  --sur-section: #260F0A;
  --bouton: #1C5518;
  --sur-bouton: #FFF2E4;
  --accent: #7FDF76;
  --sur-accent: #260F0A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENFA-02, sans autre couleur ni dégradé. Fond #76D1F4, texte #260F0A, texte secondaire #60453E. Sections alternées #FFDAD2 (texte #260F0A). Cartes #ECF9FF. Boutons #1C5518 (texte #FFF2E4). Accent #7FDF76 en petites touches (5 % de l’écran). Polices Google Fonts : titres Baloo 2 800, texte Nunito 400.

## ENFA-03 · Lin & Eucalyptus

*Fond teinté · Douce* — Un fond lin, doux mais coloré, porte un texte bordeaux nuit très lisible ; l’eucalyptus s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F0DFC1` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#479BA4` | Eucalyptus | 25 % | bandeaux, sections alternées, pied de page | `#341327` |
| Texte | `#341327` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#341327` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#E5FBFE` |
| Accent | `#D4BE00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#341327` |
| Surface | `#FAF5EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#764F65` | Mûre | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en eucalyptus. Le bouton bordeaux nuit doit être le seul élément de sa couleur. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 12.6:1, bouton 15.4:1.

```css
:root {
  --fond: #F0DFC1;
  --surface: #FAF5EE;
  --texte: #341327;
  --texte-doux: #764F65;
  --section: #479BA4;
  --sur-section: #341327;
  --bouton: #341327;
  --sur-bouton: #E5FBFE;
  --accent: #D4BE00;
  --sur-accent: #341327;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENFA-03, sans autre couleur ni dégradé. Fond #F0DFC1, texte #341327, texte secondaire #764F65. Sections alternées #479BA4 (texte #341327). Cartes #FAF5EE. Boutons #341327 (texte #E5FBFE). Accent #D4BE00 en petites touches (5 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## ENFA-04 · Pêche & Terracotta

*Fond teinté · Solaire* — Le pêche donne à la page une douceur colorée : elle respire, et le terracotta donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFCBC2` | Pêche | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D76D5D` | Terracotta | 25 % | bandeaux, sections alternées, pied de page | `#2B130F` |
| Texte | `#2B130F` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#882217` | Acajou | 7 % | boutons d’action, une seule couleur pour tous | `#FFECE9` |
| Accent | `#23AB00` | Vert prairie | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2B130F` |
| Surface | `#FFF2F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6B4E49` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo COMPTINE) : titres **Fredoka** 600, texte **Atkinson Hyperlegible** 400. Lien : https://fonts.googleapis.com/css2?family=Fredoka:wght@600&family=Atkinson+Hyperlegible:wght@400;700&display=swap

**Comment faire** : Gardez le pêche comme fond général, une section sur deux en terracotta. Le bouton acajou doit être le seul élément de sa couleur. Alternez des sections terracotta et pêche pour rythmer la page ; le vert prairie fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 12.1:1, bouton 8.1:1.

```css
:root {
  --fond: #FFCBC2;
  --surface: #FFF2F0;
  --texte: #2B130F;
  --texte-doux: #6B4E49;
  --section: #D76D5D;
  --sur-section: #2B130F;
  --bouton: #882217;
  --sur-bouton: #FFECE9;
  --accent: #23AB00;
  --sur-accent: #2B130F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENFA-04, sans autre couleur ni dégradé. Fond #FFCBC2, texte #2B130F, texte secondaire #6B4E49. Sections alternées #D76D5D (texte #2B130F). Cartes #FFF2F0. Boutons #882217 (texte #FFECE9). Accent #23AB00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fredoka 600, texte Atkinson Hyperlegible 400.

## ENFA-05 · Vert sapin & Sarcelle

*Fond blanc · Douce* — Un fond blanc net pour lire, et un grand aplat sarcelle qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#007872` | Sarcelle | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#00201E` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#0C3A00` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#CA77B1` | Mauve | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00201E` |
| Surface | `#ECFAF8` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#486865` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo GOURMAND) : titres **Baloo 2** 800, texte **Nunito** 400. Lien : https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&family=Nunito:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau sarcelle en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent mauve sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 17.1:1, bouton 13.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #ECFAF8;
  --texte: #00201E;
  --texte-doux: #486865;
  --section: #007872;
  --sur-section: #FFFFFF;
  --bouton: #0C3A00;
  --sur-bouton: #FFFFFF;
  --accent: #CA77B1;
  --sur-accent: #00201E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENFA-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #00201E, texte secondaire #486865. Sections alternées #007872 (texte #FFFFFF). Cartes #ECFAF8. Boutons #0C3A00 (texte #FFFFFF). Accent #CA77B1 en petites touches (4 % de l’écran). Polices Google Fonts : titres Baloo 2 800, texte Nunito 400.

## ENFA-06 · Bleu marine & Vert prairie

*Fond blanc · Solaire* — Un fond blanc net pour lire, et un grand aplat vert prairie qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#44A400` | Vert prairie | 28 % | bandeaux, sections alternées, pied de page | `#172014` |
| Texte | `#172014` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#002E6B` | Bleu marine | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFBF9B` | Pêche | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#172014` |
| Surface | `#F0F6EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5C6759` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo COMPTINE) : titres **Fredoka** 600, texte **Atkinson Hyperlegible** 400. Lien : https://fonts.googleapis.com/css2?family=Fredoka:wght@600&family=Atkinson+Hyperlegible:wght@400;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert prairie en haut ou au milieu de page (et en pied de page). Bouton bleu marine, accent pêche sur les badges. Alternez des sections vert prairie et blanc pour rythmer la page ; le pêche fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 16.8:1, bouton 13.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F6EE;
  --texte: #172014;
  --texte-doux: #5C6759;
  --section: #44A400;
  --sur-section: #172014;
  --bouton: #002E6B;
  --sur-bouton: #FFFFFF;
  --accent: #FFBF9B;
  --sur-accent: #172014;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENFA-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #172014, texte secondaire #5C6759. Sections alternées #44A400 (texte #172014). Cartes #F0F6EE. Boutons #002E6B (texte #FFFFFF). Accent #FFBF9B en petites touches (4 % de l’écran). Polices Google Fonts : titres Fredoka 600, texte Atkinson Hyperlegible 400.

## ENFA-07 · Vert forêt & Sarcelle

*Fond blanc · Douce* — Un fond blanc net pour lire, et un grand aplat sarcelle qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#008D92` | Sarcelle | 28 % | bandeaux, sections alternées, pied de page | `#001516` |
| Texte | `#001516` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#004E24` | Vert forêt | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F99ADF` | Rose orchidée | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001516` |
| Surface | `#EAF7F8` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#465F60` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau sarcelle en haut ou au milieu de page (et en pied de page). Bouton vert forêt, accent rose orchidée sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 18.8:1, bouton 9.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EAF7F8;
  --texte: #001516;
  --texte-doux: #465F60;
  --section: #008D92;
  --sur-section: #001516;
  --bouton: #004E24;
  --sur-bouton: #FFFFFF;
  --accent: #F99ADF;
  --sur-accent: #001516;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENFA-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001516, texte secondaire #465F60. Sections alternées #008D92 (texte #001516). Cartes #EAF7F8. Boutons #004E24 (texte #FFFFFF). Accent #F99ADF en petites touches (4 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).

## ENFA-08 · Menthe & Cacao

*Fond coloré · Douce · Hors des sentiers (audacieuse)* — Le menthe en plein écran fait toute l’identité ; le vert nuit donne la force du texte et le cacao structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#94F1BC` | Menthe | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#47201E` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#E7F5EC` |
| Texte | `#052616` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#052616` | Vert nuit | 7 % | boutons d’action, une seule couleur pour tous | `#E7F5EC` |
| Accent | `#006CB9` | Bleu canard | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#E9F8EF` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#42624F` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo GOURMAND) : titres **Baloo 2** 800, texte **Nunito** 400. Lien : https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&family=Nunito:wght@400;600&display=swap

**Comment faire** : Le menthe en fond du haut de page, puis alternez avec des sections cacao. Bouton vert nuit, et le bleu canard une seule fois par écran. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 12.0:1, bouton 14.4:1.

```css
:root {
  --fond: #94F1BC;
  --surface: #E9F8EF;
  --texte: #052616;
  --texte-doux: #42624F;
  --section: #47201E;
  --sur-section: #E7F5EC;
  --bouton: #052616;
  --sur-bouton: #E7F5EC;
  --accent: #006CB9;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENFA-08, sans autre couleur ni dégradé. Fond #94F1BC, texte #052616, texte secondaire #42624F. Sections alternées #47201E (texte #E7F5EC). Cartes #E9F8EF. Boutons #052616 (texte #E7F5EC). Accent #006CB9 en petites touches (5 % de l’écran). Polices Google Fonts : titres Baloo 2 800, texte Nunito 400.

## ENFA-09 · Rose bonbon & Brume

*Fond coloré · Solaire · Hors des sentiers (audacieuse)* — Le rose bonbon en plein écran fait toute l’identité ; le bordeaux nuit donne la force du texte et le brume structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F891C4` | Rose bonbon | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D7EFF2` | Brume | 20 % | bandeaux, sections alternées, pied de page | `#210414` |
| Texte | `#210414` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#210414` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FCF1E7` |
| Accent | `#F0C82F` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#210414` |
| Surface | `#FFF1F7` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5B3749` | Prune | — | légendes, dates, textes secondaires |  |

**Polices** (duo COMPTINE) : titres **Fredoka** 600, texte **Atkinson Hyperlegible** 400. Lien : https://fonts.googleapis.com/css2?family=Fredoka:wght@600&family=Atkinson+Hyperlegible:wght@400;700&display=swap

**Comment faire** : Le rose bonbon en fond du haut de page, puis alternez avec des sections brume. Bouton bordeaux nuit, et le jaune soleil une seule fois par écran. Alternez des sections brume et rose bonbon pour rythmer la page ; le jaune soleil fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 9.0:1, bouton 17.3:1.

```css
:root {
  --fond: #F891C4;
  --surface: #FFF1F7;
  --texte: #210414;
  --texte-doux: #5B3749;
  --section: #D7EFF2;
  --sur-section: #210414;
  --bouton: #210414;
  --sur-bouton: #FCF1E7;
  --accent: #F0C82F;
  --sur-accent: #210414;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENFA-09, sans autre couleur ni dégradé. Fond #F891C4, texte #210414, texte secondaire #5B3749. Sections alternées #D7EFF2 (texte #210414). Cartes #FFF1F7. Boutons #210414 (texte #FCF1E7). Accent #F0C82F en petites touches (5 % de l’écran). Polices Google Fonts : titres Fredoka 600, texte Atkinson Hyperlegible 400.

## ENFA-10 · Bleu pétrole & Fuchsia

*Fond blanc · Solaire · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat fuchsia qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#CD31A3` | Fuchsia | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#26081D` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#006169` | Bleu pétrole | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D2BD21` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#26081D` |
| Surface | `#FBF2F7` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#745067` | Mûre | — | légendes, dates, textes secondaires |  |

**Polices** (duo RECREE) : titres **Bricolage Grotesque** 800, texte **Bricolage Grotesque** 500. Lien : https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;800&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau fuchsia en haut ou au milieu de page (et en pied de page). Bouton bleu pétrole, accent jaune soleil sur les badges. Alternez des sections fuchsia et blanc pour rythmer la page ; le jaune soleil fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 18.5:1, bouton 7.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF2F7;
  --texte: #26081D;
  --texte-doux: #745067;
  --section: #CD31A3;
  --sur-section: #FFFFFF;
  --bouton: #006169;
  --sur-bouton: #FFFFFF;
  --accent: #D2BD21;
  --sur-accent: #26081D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENFA-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #26081D, texte secondaire #745067. Sections alternées #CD31A3 (texte #FFFFFF). Cartes #FBF2F7. Boutons #006169 (texte #FFFFFF). Accent #D2BD21 en petites touches (4 % de l’écran). Police Google Fonts : Bricolage Grotesque (titres 800, texte 500).
