# Énergie solaire & environnement (ENER) · famille Bâtiment, industrie & mobilité

Idéal pour : solaire, recyclage, eau, énergies propres.

Duos de polices conseillés : RESEAU (Red Hat Display + Red Hat Text), ATELIER (Big Shoulders Display + IBM Plex Sans), SEVE (Fraunces + Figtree).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| ENER-01 | Vert nuit & Jaune soleil | Fond profond | Solaire | `#002E0E` / `#F3C643` / `#66D3D2` |
| ENER-02 | Vert sapin & Jaune soleil II | Fond blanc | Nature | `#FFFFFF` / `#F1C954` / `#003C00` |
| ENER-03 | Vert sapin & Sarcelle II | Fond blanc | Tech | `#FFFFFF` / `#007B79` / `#004342` |
| ENER-04 | Olive nuit & Vert prairie | Fond blanc | Solaire | `#FFFFFF` / `#389F00` / `#0F1E0B` |
| ENER-05 | Jaune soleil & Vert sapin | Fond coloré | Nature | `#E4C643` / `#17341C` / `#17341C` |
| ENER-06 | Vanille & Sarcelle | Fond teinté | Tech | `#EFE7BC` / `#007D7B` / `#005D5B` |
| ENER-07 | Vert nuit & Lagon | Fond profond | Solaire | `#0C2C00` / `#5AC7CE` / `#80EBF3` |
| ENER-08 | Vert bouteille & Mandarine | Fond blanc | Solaire · audacieuse | `#FFFFFF` / `#FF7A21` / `#004F56` |
| ENER-09 | Abricot & Bleu glacier | Fond coloré | Nature · audacieuse | `#FFA873` / `#C6ECEC` / `#15440A` |
| ENER-10 | Bleu glacier & Mandarine II | Fond teinté | Nature · audacieuse | `#C6EAED` / `#E07C3A` / `#005E64` |

## ENER-01 · Vert nuit & Jaune soleil

*Fond profond · Solaire* — Un fond vert nuit qui reste coloré, jamais noir : élégant, avec un jaune soleil qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002E0E` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F3C643` | Jaune soleil | 20 % | bandeaux, sections alternées, pied de page | `#002E0E` |
| Texte | `#E9F9EB` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#66D3D2` | Aqua | 8 % | boutons d’action, une seule couleur pour tous | `#002E0E` |
| Accent | `#269F9F` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002E0E` |
| Surface | `#1E4426` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#9AA99C` | Vert sauge | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections jaune soleil pour les témoignages ou les prix. Le bouton aqua est la seule zone claire et vive. Alternez des sections jaune soleil et vert nuit pour rythmer la page ; le vert jade fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 13.8:1, bouton 8.5:1.

```css
:root {
  --fond: #002E0E;
  --surface: #1E4426;
  --texte: #E9F9EB;
  --texte-doux: #9AA99C;
  --section: #F3C643;
  --sur-section: #002E0E;
  --bouton: #66D3D2;
  --sur-bouton: #002E0E;
  --accent: #269F9F;
  --sur-accent: #002E0E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENER-01, sans autre couleur ni dégradé. Fond #002E0E, texte #E9F9EB, texte secondaire #9AA99C. Sections alternées #F3C643 (texte #002E0E). Cartes #1E4426. Boutons #66D3D2 (texte #002E0E). Accent #269F9F en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## ENER-02 · Vert sapin & Jaune soleil II

*Fond blanc · Nature* — Un fond blanc net pour lire, et un grand aplat jaune soleil qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F1C954` | Jaune soleil | 28 % | bandeaux, sections alternées, pied de page | `#171204` |
| Texte | `#171204` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#003C00` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#00989B` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#171204` |
| Surface | `#F7F5EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#605A49` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau jaune soleil en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent vert jade sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 18.7:1, bouton 12.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F7F5EF;
  --texte: #171204;
  --texte-doux: #605A49;
  --section: #F1C954;
  --sur-section: #171204;
  --bouton: #003C00;
  --sur-bouton: #FFFFFF;
  --accent: #00989B;
  --sur-accent: #171204;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENER-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #171204, texte secondaire #605A49. Sections alternées #F1C954 (texte #171204). Cartes #F7F5EF. Boutons #003C00 (texte #FFFFFF). Accent #00989B en petites touches (4 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.

## ENER-03 · Vert sapin & Sarcelle II

*Fond blanc · Tech* — Un fond blanc net pour lire, et un grand aplat sarcelle qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#007B79` | Sarcelle | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#001716` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#004342` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#5CEA79` | Vert néon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001716` |
| Surface | `#EEF7F6` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#46615F` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau sarcelle en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent vert néon sur les badges. Utilisez le vert néon pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 18.5:1, bouton 11.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF7F6;
  --texte: #001716;
  --texte-doux: #46615F;
  --section: #007B79;
  --sur-section: #FFFFFF;
  --bouton: #004342;
  --sur-bouton: #FFFFFF;
  --accent: #5CEA79;
  --sur-accent: #001716;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENER-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001716, texte secondaire #46615F. Sections alternées #007B79 (texte #FFFFFF). Cartes #EEF7F6. Boutons #004342 (texte #FFFFFF). Accent #5CEA79 en petites touches (4 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## ENER-04 · Olive nuit & Vert prairie

*Fond blanc · Solaire* — Le blanc laisse toute la place au vert prairie : affirmé sans être bruyant, avec un bouton olive nuit qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#389F00` | Vert prairie | 28 % | bandeaux, sections alternées, pied de page | `#0F1E0B` |
| Texte | `#0F1E0B` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#0F1E0B` | Olive nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#00969D` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0F1E0B` |
| Surface | `#F0F7EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#556650` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert prairie en haut ou au milieu de page (et en pied de page). Bouton olive nuit, accent vert jade sur les badges. Alternez des sections vert prairie et blanc pour rythmer la page ; le vert jade fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 17.3:1, bouton 17.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F7EE;
  --texte: #0F1E0B;
  --texte-doux: #556650;
  --section: #389F00;
  --sur-section: #0F1E0B;
  --bouton: #0F1E0B;
  --sur-bouton: #FFFFFF;
  --accent: #00969D;
  --sur-accent: #0F1E0B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENER-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0F1E0B, texte secondaire #556650. Sections alternées #389F00 (texte #0F1E0B). Cartes #F0F7EE. Boutons #0F1E0B (texte #FFFFFF). Accent #00969D en petites touches (4 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## ENER-05 · Jaune soleil & Vert sapin

*Fond coloré · Nature* — Un grand aplat jaune soleil : la marque est reconnaissable de loin. Le vert sapin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E4C643` | Jaune soleil | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#17341C` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#F4F1E2` |
| Texte | `#282100` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#17341C` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#F4F1E2` |
| Accent | `#009C9B` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#282100` |
| Surface | `#F8F5E6` | Crème | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#58512F` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Le jaune soleil en fond du haut de page, puis alternez avec des sections vert sapin. Bouton vert sapin, et le vert jade une seule fois par écran. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 9.5:1, bouton 12.0:1.

```css
:root {
  --fond: #E4C643;
  --surface: #F8F5E6;
  --texte: #282100;
  --texte-doux: #58512F;
  --section: #17341C;
  --sur-section: #F4F1E2;
  --bouton: #17341C;
  --sur-bouton: #F4F1E2;
  --accent: #009C9B;
  --sur-accent: #282100;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENER-05, sans autre couleur ni dégradé. Fond #E4C643, texte #282100, texte secondaire #58512F. Sections alternées #17341C (texte #F4F1E2). Cartes #F8F5E6. Boutons #17341C (texte #F4F1E2). Accent #009C9B en petites touches (5 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.

## ENER-06 · Vanille & Sarcelle

*Fond teinté · Tech* — Le vanille donne à la page une douceur colorée : elle respire, et le sarcelle donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#EFE7BC` | Vanille | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#007D7B` | Sarcelle | 25 % | bandeaux, sections alternées, pied de page | `#FFFDF8` |
| Texte | `#002525` | Pétrole nuit | 13 % | titres et paragraphes |  |
| Bouton | `#005D5B` | Bleu pétrole | 7 % | boutons d’action, une seule couleur pour tous | `#FDF0E1` |
| Accent | `#3FB738` | Vert prairie | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002525` |
| Surface | `#F7F5EB` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#416564` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Gardez le vanille comme fond général, une section sur deux en sarcelle. Le bouton bleu pétrole doit être le seul élément de sa couleur. Utilisez le vert prairie pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 13.0:1, bouton 6.9:1.

```css
:root {
  --fond: #EFE7BC;
  --surface: #F7F5EB;
  --texte: #002525;
  --texte-doux: #416564;
  --section: #007D7B;
  --sur-section: #FFFDF8;
  --bouton: #005D5B;
  --sur-bouton: #FDF0E1;
  --accent: #3FB738;
  --sur-accent: #002525;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENER-06, sans autre couleur ni dégradé. Fond #EFE7BC, texte #002525, texte secondaire #416564. Sections alternées #007D7B (texte #FFFDF8). Cartes #F7F5EB. Boutons #005D5B (texte #FDF0E1). Accent #3FB738 en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## ENER-07 · Vert nuit & Lagon

*Fond profond · Solaire* — Le vert nuit profond crée une ambiance feutrée ; l’aqua du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#0C2C00` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#5AC7CE` | Lagon | 20 % | bandeaux, sections alternées, pied de page | `#0C2C00` |
| Texte | `#EDF9E9` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#80EBF3` | Aqua | 8 % | boutons d’action, une seule couleur pour tous | `#0C2C00` |
| Accent | `#00959D` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#223F18` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#9DA99A` | Vert sauge | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections lagon pour les témoignages ou les prix. Le bouton aqua est la seule zone claire et vive. Alternez des sections lagon et vert nuit pour rythmer la page ; le vert jade fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 14.0:1, bouton 11.0:1.

```css
:root {
  --fond: #0C2C00;
  --surface: #223F18;
  --texte: #EDF9E9;
  --texte-doux: #9DA99A;
  --section: #5AC7CE;
  --sur-section: #0C2C00;
  --bouton: #80EBF3;
  --sur-bouton: #0C2C00;
  --accent: #00959D;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENER-07, sans autre couleur ni dégradé. Fond #0C2C00, texte #EDF9E9, texte secondaire #9DA99A. Sections alternées #5AC7CE (texte #0C2C00). Cartes #223F18. Boutons #80EBF3 (texte #0C2C00). Accent #00959D en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## ENER-08 · Vert bouteille & Mandarine

*Fond blanc · Solaire · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat mandarine qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FF7A21` | Mandarine | 28 % | bandeaux, sections alternées, pied de page | `#230B01` |
| Texte | `#230B01` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004F56` | Vert bouteille | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#45D469` | Vert pomme | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#230B01` |
| Surface | `#FEF2ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#715344` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau mandarine en haut ou au milieu de page (et en pied de page). Bouton vert bouteille, accent vert pomme sur les badges. Alternez des sections mandarine et blanc pour rythmer la page ; le vert pomme fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 18.8:1, bouton 9.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF2ED;
  --texte: #230B01;
  --texte-doux: #715344;
  --section: #FF7A21;
  --sur-section: #230B01;
  --bouton: #004F56;
  --sur-bouton: #FFFFFF;
  --accent: #45D469;
  --sur-accent: #230B01;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENER-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #230B01, texte secondaire #715344. Sections alternées #FF7A21 (texte #230B01). Cartes #FEF2ED. Boutons #004F56 (texte #FFFFFF). Accent #45D469 en petites touches (4 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.

## ENER-09 · Abricot & Bleu glacier

*Fond coloré · Nature · Hors des sentiers (audacieuse)* — L’abricot en plein écran fait toute l’identité ; le brun nuit donne la force du texte et le bleu glacier structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFA873` | Abricot | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C6ECEC` | Bleu glacier | 20 % | bandeaux, sections alternées, pied de page | `#29170C` |
| Texte | `#29170C` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#15440A` | Vert forêt | 7 % | boutons d’action, une seule couleur pour tous | `#FCF1EB` |
| Accent | `#88CC7B` | Pistache | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#29170C` |
| Surface | `#FFF7F2` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5A4539` | Café | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : L’abricot en fond du haut de page, puis alternez avec des sections bleu glacier. Bouton vert forêt, et le pistache une seule fois par écran. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 9.1:1, bouton 10.2:1.

```css
:root {
  --fond: #FFA873;
  --surface: #FFF7F2;
  --texte: #29170C;
  --texte-doux: #5A4539;
  --section: #C6ECEC;
  --sur-section: #29170C;
  --bouton: #15440A;
  --sur-bouton: #FCF1EB;
  --accent: #88CC7B;
  --sur-accent: #29170C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENER-09, sans autre couleur ni dégradé. Fond #FFA873, texte #29170C, texte secondaire #5A4539. Sections alternées #C6ECEC (texte #29170C). Cartes #FFF7F2. Boutons #15440A (texte #FCF1EB). Accent #88CC7B en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## ENER-10 · Bleu glacier & Mandarine II

*Fond teinté · Nature · Hors des sentiers (audacieuse)* — Le bleu glacier donne à la page une douceur colorée : elle respire, et le mandarine donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C6EAED` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E07C3A` | Mandarine | 25 % | bandeaux, sections alternées, pied de page | `#1A0D06` |
| Texte | `#1A0D06` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#005E64` | Bleu pétrole | 7 % | boutons d’action, une seule couleur pour tous | `#FFF2EB` |
| Accent | `#7BC987` | Pistache | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1A0D06` |
| Surface | `#EEF7F8` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5D4D44` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en mandarine. Le bouton bleu pétrole doit être le seul élément de sa couleur. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 14.8:1, bouton 6.9:1.

```css
:root {
  --fond: #C6EAED;
  --surface: #EEF7F8;
  --texte: #1A0D06;
  --texte-doux: #5D4D44;
  --section: #E07C3A;
  --sur-section: #1A0D06;
  --bouton: #005E64;
  --sur-bouton: #FFF2EB;
  --accent: #7BC987;
  --sur-accent: #1A0D06;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ENER-10, sans autre couleur ni dégradé. Fond #C6EAED, texte #1A0D06, texte secondaire #5D4D44. Sections alternées #E07C3A (texte #1A0D06). Cartes #EEF7F8. Boutons #005E64 (texte #FFF2EB). Accent #7BC987 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.
