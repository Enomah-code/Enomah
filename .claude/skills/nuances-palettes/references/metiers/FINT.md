# Fintech & paiement mobile (FINT) · famille Tech & numérique

Idéal pour : mobile money, néobanques, portefeuilles.

Duos de polices conseillés : LEDGER (Space Grotesk + Space Grotesk), NEOBANQUE (Sora + Sora), RESEAU (Red Hat Display + Red Hat Text).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| FINT-01 | Vert nuit & Bleu ciel | Fond profond | Tech | `#00271C` / `#73B9FF` / `#FFB372` |
| FINT-02 | Mandarine & Bleu acier | Fond blanc | Sobre | `#FFFFFF` / `#3D83B7` / `#DF8140` |
| FINT-03 | Bleu roi & Vert sapin | Fond blanc | Audacieuse | `#FFFFFF` / `#003628` / `#005197` |
| FINT-04 | Bleu glacier & Bleu ciel | Fond teinté | Premium | `#CCE1EF` / `#69B8E8` / `#2A4E84` |
| FINT-05 | Mandarine & Bleu marine | Fond blanc | Tech | `#FFFFFF` / `#00385F` / `#E38940` |
| FINT-06 | Lin & Vert émeraude | Fond teinté | Sobre | `#CAEBD8` / `#438B68` / `#1D5088` |
| FINT-07 | Bleu marine & Bleu denim | Fond blanc | Audacieuse | `#FFFFFF` / `#00558E` / `#00375F` |
| FINT-08 | Vert nuit & Sable V | Fond profond | Tech · audacieuse | `#002817` / `#F0D1B6` / `#5ECAD7` |
| FINT-09 | Pistache & Vert nuit | Fond coloré | Sobre · audacieuse | `#7CCCA5` / `#072708` / `#072708` |
| FINT-10 | Vert jade & Lin | Fond coloré | Premium · audacieuse | `#3D9D81` / `#EFE7CA` / `#522E57` |

## FINT-01 · Vert nuit & Bleu ciel

*Fond profond · Tech* — Le vert nuit profond crée une ambiance feutrée ; l’abricot du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#00271C` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#73B9FF` | Bleu ciel | 20 % | bandeaux, sections alternées, pied de page | `#00271C` |
| Texte | `#F8F5EA` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#FFB372` | Abricot | 8 % | boutons d’action, une seule couleur pour tous | `#00271C` |
| Accent | `#FFBC84` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00271C` |
| Surface | `#1B3B31` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A6A399` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Fond vert nuit partout, sections bleu ciel pour les témoignages ou les prix. Le bouton abricot est la seule zone claire et vive. Utilisez l’abricot pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 14.7:1, bouton 9.1:1.

```css
:root {
  --fond: #00271C;
  --surface: #1B3B31;
  --texte: #F8F5EA;
  --texte-doux: #A6A399;
  --section: #73B9FF;
  --sur-section: #00271C;
  --bouton: #FFB372;
  --sur-bouton: #00271C;
  --accent: #FFBC84;
  --sur-accent: #00271C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FINT-01, sans autre couleur ni dégradé. Fond #00271C, texte #F8F5EA, texte secondaire #A6A399. Sections alternées #73B9FF (texte #00271C). Cartes #1B3B31. Boutons #FFB372 (texte #00271C). Accent #FFBC84 en petites touches (5 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## FINT-02 · Mandarine & Bleu acier

*Fond blanc · Sobre* — Blanc pour lire, bleu acier pour marquer, vert menthe vif pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#3D83B7` | Bleu acier | 28 % | bandeaux, sections alternées, pied de page | `#15120F` |
| Texte | `#091B28` | Encre | 12 % | titres et paragraphes |  |
| Bouton | `#DF8140` | Mandarine | 6 % | boutons d’action, une seule couleur pour tous | `#091B28` |
| Accent | `#70C88E` | Vert menthe vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#091B28` |
| Surface | `#EEF6FD` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4F6373` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo NEOBANQUE) : titres **Sora** 700, texte **Sora** 400. Lien : https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu acier en haut ou au milieu de page (et en pied de page). Bouton mandarine, accent vert menthe vif sur les badges. La sobriété vient de la retenue : un seul aplat bleu acier par page suffit.

**Lisibilité vérifiée** : texte/fond 17.5:1, bouton 6.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF6FD;
  --texte: #091B28;
  --texte-doux: #4F6373;
  --section: #3D83B7;
  --sur-section: #15120F;
  --bouton: #DF8140;
  --sur-bouton: #091B28;
  --accent: #70C88E;
  --sur-accent: #091B28;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FINT-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #091B28, texte secondaire #4F6373. Sections alternées #3D83B7 (texte #15120F). Cartes #EEF6FD. Boutons #DF8140 (texte #091B28). Accent #70C88E en petites touches (4 % de l’écran). Police Google Fonts : Sora (titres 700, texte 400).

## FINT-03 · Bleu roi & Vert sapin

*Fond blanc · Audacieuse* — Le blanc laisse toute la place au vert sapin : affirmé sans être bruyant, avec un bouton bleu roi qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003628` | Vert sapin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#001D14` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#005197` | Bleu roi | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFAF7D` | Abricot | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001D14` |
| Surface | `#EEF7F3` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#47665B` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sapin en haut ou au milieu de page (et en pied de page). Bouton bleu roi, accent abricot sur les badges. Osez le titre géant en haut de page et un seul bouton bleu roi par écran.

**Lisibilité vérifiée** : texte/fond 17.7:1, bouton 8.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF7F3;
  --texte: #001D14;
  --texte-doux: #47665B;
  --section: #003628;
  --sur-section: #FFFFFF;
  --bouton: #005197;
  --sur-bouton: #FFFFFF;
  --accent: #FFAF7D;
  --sur-accent: #001D14;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FINT-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001D14, texte secondaire #47665B. Sections alternées #003628 (texte #FFFFFF). Cartes #EEF7F3. Boutons #005197 (texte #FFFFFF). Accent #FFAF7D en petites touches (4 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## FINT-04 · Bleu glacier & Bleu ciel

*Fond teinté · Premium* — Le bleu glacier donne à la page une douceur colorée : elle respire, et le bleu ciel donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CCE1EF` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#69B8E8` | Bleu ciel | 25 % | bandeaux, sections alternées, pied de page | `#031C2B` |
| Texte | `#031C2B` | Encre | 13 % | titres et paragraphes |  |
| Bouton | `#2A4E84` | Bleu indigo | 7 % | boutons d’action, une seule couleur pour tous | `#E8F6FF` |
| Accent | `#E6D128` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#031C2B` |
| Surface | `#F3F8FC` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#405A6C` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en bleu ciel. Le bouton bleu indigo doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 12.9:1, bouton 7.6:1.

```css
:root {
  --fond: #CCE1EF;
  --surface: #F3F8FC;
  --texte: #031C2B;
  --texte-doux: #405A6C;
  --section: #69B8E8;
  --sur-section: #031C2B;
  --bouton: #2A4E84;
  --sur-bouton: #E8F6FF;
  --accent: #E6D128;
  --sur-accent: #031C2B;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FINT-04, sans autre couleur ni dégradé. Fond #CCE1EF, texte #031C2B, texte secondaire #405A6C. Sections alternées #69B8E8 (texte #031C2B). Cartes #F3F8FC. Boutons #2A4E84 (texte #E8F6FF). Accent #E6D128 en petites touches (5 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## FINT-05 · Mandarine & Bleu marine

*Fond blanc · Tech* — Le blanc laisse toute la place au bleu marine : affirmé sans être bruyant, avec un bouton mandarine qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00385F` | Bleu marine | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0C1924` | Encre | 12 % | titres et paragraphes |  |
| Bouton | `#E38940` | Mandarine | 6 % | boutons d’action, une seule couleur pour tous | `#0C1924` |
| Accent | `#33E788` | Vert menthe vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0C1924` |
| Surface | `#EDF6FF` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#52616E` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo NEOBANQUE) : titres **Sora** 700, texte **Sora** 400. Lien : https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu marine en haut ou au milieu de page (et en pied de page). Bouton mandarine, accent vert menthe vif sur les badges. Utilisez le vert menthe vif pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 17.8:1, bouton 6.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EDF6FF;
  --texte: #0C1924;
  --texte-doux: #52616E;
  --section: #00385F;
  --sur-section: #FFFFFF;
  --bouton: #E38940;
  --sur-bouton: #0C1924;
  --accent: #33E788;
  --sur-accent: #0C1924;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FINT-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0C1924, texte secondaire #52616E. Sections alternées #00385F (texte #FFFFFF). Cartes #EDF6FF. Boutons #E38940 (texte #0C1924). Accent #33E788 en petites touches (4 % de l’écran). Police Google Fonts : Sora (titres 700, texte 400).

## FINT-06 · Lin & Vert émeraude

*Fond teinté · Sobre* — Fond lin pour la lecture, aplats vert émeraude pour les moments forts, abricot pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CAEBD8` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#438B68` | Vert émeraude | 25 % | bandeaux, sections alternées, pied de page | `#15120F` |
| Texte | `#001B0E` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#1D5088` | Bleu indigo | 7 % | boutons d’action, une seule couleur pour tous | `#E2F7EB` |
| Accent | `#FFB683` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001B0E` |
| Surface | `#F1F9F4` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3E5C4C` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en vert émeraude. Le bouton bleu indigo doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat vert émeraude par page suffit.

**Lisibilité vérifiée** : texte/fond 14.1:1, bouton 7.3:1.

```css
:root {
  --fond: #CAEBD8;
  --surface: #F1F9F4;
  --texte: #001B0E;
  --texte-doux: #3E5C4C;
  --section: #438B68;
  --sur-section: #15120F;
  --bouton: #1D5088;
  --sur-bouton: #E2F7EB;
  --accent: #FFB683;
  --sur-accent: #001B0E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FINT-06, sans autre couleur ni dégradé. Fond #CAEBD8, texte #001B0E, texte secondaire #3E5C4C. Sections alternées #438B68 (texte #15120F). Cartes #F1F9F4. Boutons #1D5088 (texte #E2F7EB). Accent #FFB683 en petites touches (5 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## FINT-07 · Bleu marine & Bleu denim

*Fond blanc · Audacieuse* — Le blanc laisse toute la place au bleu denim : affirmé sans être bruyant, avec un bouton bleu marine qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00558E` | Bleu denim | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#01192E` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#00375F` | Bleu marine | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#23D27F` | Vert menthe vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#01192E` |
| Surface | `#EEF6FE` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#47627B` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu denim en haut ou au milieu de page (et en pied de page). Bouton bleu marine, accent vert menthe vif sur les badges. Osez le titre géant en haut de page et un seul bouton bleu marine par écran.

**Lisibilité vérifiée** : texte/fond 17.8:1, bouton 12.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF6FE;
  --texte: #01192E;
  --texte-doux: #47627B;
  --section: #00558E;
  --sur-section: #FFFFFF;
  --bouton: #00375F;
  --sur-bouton: #FFFFFF;
  --accent: #23D27F;
  --sur-accent: #01192E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FINT-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #01192E, texte secondaire #47627B. Sections alternées #00558E (texte #FFFFFF). Cartes #EEF6FE. Boutons #00375F (texte #FFFFFF). Accent #23D27F en petites touches (4 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.

## FINT-08 · Vert nuit & Sable V

*Fond profond · Tech · Hors des sentiers (audacieuse)* — Un fond vert nuit qui reste coloré, jamais noir : élégant, avec un sable qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002817` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F0D1B6` | Sable | 20 % | bandeaux, sections alternées, pied de page | `#002817` |
| Texte | `#E7FDF0` | Menthe pâle | 12 % | titres et paragraphes |  |
| Bouton | `#5ECAD7` | Lagon | 8 % | boutons d’action, une seule couleur pour tous | `#002817` |
| Accent | `#01929F` | Eucalyptus | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#183A29` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#96AA9E` | Vert sauge | — | légendes, dates, textes secondaires |  |

**Polices** (duo NEOBANQUE) : titres **Sora** 700, texte **Sora** 400. Lien : https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap

**Comment faire** : Fond vert nuit partout, sections sable pour les témoignages ou les prix. Le bouton lagon est la seule zone claire et vive. Utilisez l’eucalyptus pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 15.0:1, bouton 8.3:1.

```css
:root {
  --fond: #002817;
  --surface: #183A29;
  --texte: #E7FDF0;
  --texte-doux: #96AA9E;
  --section: #F0D1B6;
  --sur-section: #002817;
  --bouton: #5ECAD7;
  --sur-bouton: #002817;
  --accent: #01929F;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FINT-08, sans autre couleur ni dégradé. Fond #002817, texte #E7FDF0, texte secondaire #96AA9E. Sections alternées #F0D1B6 (texte #002817). Cartes #183A29. Boutons #5ECAD7 (texte #002817). Accent #01929F en petites touches (5 % de l’écran). Police Google Fonts : Sora (titres 700, texte 400).

## FINT-09 · Pistache & Vert nuit

*Fond coloré · Sobre · Hors des sentiers (audacieuse)* — Le pistache occupe l’espace comme une affiche ; l’orchidée n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#7CCCA5` | Pistache | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#072708` | Vert nuit | 20 % | bandeaux, sections alternées, pied de page | `#E5F9EE` |
| Texte | `#142414` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#072708` | Vert nuit | 7 % | boutons d’action, une seule couleur pour tous | `#E5F9EE` |
| Accent | `#C577CF` | Orchidée | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#142414` |
| Surface | `#EBFBF2` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3C4D3B` | Vert forêt | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Le pistache en fond du haut de page, puis alternez avec des sections vert nuit. Bouton vert nuit, et l’orchidée une seule fois par écran. La sobriété vient de la retenue : un seul aplat vert nuit par page suffit.

**Lisibilité vérifiée** : texte/fond 8.5:1, bouton 14.7:1.

```css
:root {
  --fond: #7CCCA5;
  --surface: #EBFBF2;
  --texte: #142414;
  --texte-doux: #3C4D3B;
  --section: #072708;
  --sur-section: #E5F9EE;
  --bouton: #072708;
  --sur-bouton: #E5F9EE;
  --accent: #C577CF;
  --sur-accent: #142414;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FINT-09, sans autre couleur ni dégradé. Fond #7CCCA5, texte #142414, texte secondaire #3C4D3B. Sections alternées #072708 (texte #E5F9EE). Cartes #EBFBF2. Boutons #072708 (texte #E5F9EE). Accent #C577CF en petites touches (5 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## FINT-10 · Vert jade & Lin

*Fond coloré · Premium · Hors des sentiers (audacieuse)* — Un grand aplat vert jade : la marque est reconnaissable de loin. Le lin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#3D9D81` | Vert jade | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#EFE7CA` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#000E08` |
| Texte | `#000E08` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#522E57` | Prune | 7 % | boutons d’action, une seule couleur pour tous | `#F7F2E2` |
| Accent | `#D591DD` | Rose orchidée | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000E08` |
| Surface | `#EAFBF4` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#142820` | Vert nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo RESEAU) : titres **Red Hat Display** 800, texte **Red Hat Text** 400. Lien : https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@800&family=Red+Hat+Text:wght@400;600&display=swap

**Comment faire** : Le vert jade en fond du haut de page, puis alternez avec des sections lin. Bouton prune, et le rose orchidée une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 5.9:1, bouton 9.9:1.

```css
:root {
  --fond: #3D9D81;
  --surface: #EAFBF4;
  --texte: #000E08;
  --texte-doux: #142820;
  --section: #EFE7CA;
  --sur-section: #000E08;
  --bouton: #522E57;
  --sur-bouton: #F7F2E2;
  --accent: #D591DD;
  --sur-accent: #000E08;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES FINT-10, sans autre couleur ni dégradé. Fond #3D9D81, texte #000E08, texte secondaire #142820. Sections alternées #EFE7CA (texte #000E08). Cartes #EAFBF4. Boutons #522E57 (texte #F7F2E2). Accent #D591DD en petites touches (5 % de l’écran). Polices Google Fonts : titres Red Hat Display 800, texte Red Hat Text 400.
