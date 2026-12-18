# Cybersécurité (CYBR) · famille Tech & numérique

Idéal pour : sécurité informatique, réseaux, cloud.

Duos de polices conseillés : NEOBANQUE (Sora + Sora), LEDGER (Space Grotesk + Space Grotesk), ATELIER (Big Shoulders Display + IBM Plex Sans).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| CYBR-01 | Vert palmier & Vert sapin | Fond blanc | Tech | `#FFFFFF` / `#014124` / `#216119` |
| CYBR-02 | Bleu glacier & Sarcelle | Fond teinté | Minimaliste | `#CBE8DB` / `#35775D` / `#021502` |
| CYBR-03 | Vert sapin & Bleu horizon | Fond blanc | Premium | `#FFFFFF` / `#87ADDC` / `#003D3C` |
| CYBR-04 | Bleu lavande & Lin | Fond coloré | Tech | `#92B8E8` / `#EADEC7` / `#004815` |
| CYBR-05 | Vert forêt & Vert jade | Fond blanc | Minimaliste | `#FFFFFF` / `#6BA07A` / `#005227` |
| CYBR-06 | Bleu glacier & Bleu horizon | Fond teinté | Premium | `#CDE4FF` / `#6C92BF` / `#00544E` |
| CYBR-07 | Vert nuit & Sable | Fond profond | Tech | `#00291A` / `#E5D8BC` / `#7DD57B` |
| CYBR-08 | Bleu horizon & Bleu marine | Fond coloré | Tech · audacieuse | `#59A3B9` / `#003062` / `#003062` |
| CYBR-09 | Bleu roi & Pervenche | Fond blanc | Tech · audacieuse | `#FFFFFF` / `#658BB8` / `#035097` |
| CYBR-10 | Olive nuit & Menthe pâle | Fond profond | Minimaliste · audacieuse | `#092402` / `#CFF1DD` / `#83E1AF` |

## CYBR-01 · Vert palmier & Vert sapin

*Fond blanc · Tech* — Blanc pour lire, vert sapin pour marquer, vert jade pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#014124` | Vert sapin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#0A2416` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#216119` | Vert palmier | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#009695` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0A2416` |
| Surface | `#F1F7F3` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#506C5B` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo NEOBANQUE) : titres **Sora** 700, texte **Sora** 400. Lien : https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sapin en haut ou au milieu de page (et en pied de page). Bouton vert palmier, accent vert jade sur les badges. Utilisez le vert jade pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 16.4:1, bouton 7.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F1F7F3;
  --texte: #0A2416;
  --texte-doux: #506C5B;
  --section: #014124;
  --sur-section: #FFFFFF;
  --bouton: #216119;
  --sur-bouton: #FFFFFF;
  --accent: #009695;
  --sur-accent: #0A2416;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CYBR-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0A2416, texte secondaire #506C5B. Sections alternées #014124 (texte #FFFFFF). Cartes #F1F7F3. Boutons #216119 (texte #FFFFFF). Accent #009695 en petites touches (4 % de l’écran). Police Google Fonts : Sora (titres 700, texte 400).

## CYBR-02 · Bleu glacier & Sarcelle

*Fond teinté · Minimaliste* — Le bleu glacier donne à la page une douceur colorée : elle respire, et le sarcelle donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CBE8DB` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#35775D` | Sarcelle | 25 % | bandeaux, sections alternées, pied de page | `#E7F4EE` |
| Texte | `#021502` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#021502` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#E7F4EE` |
| Accent | `#009792` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#021502` |
| Surface | `#F3FAF7` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3F573D` | Vert forêt | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en sarcelle. Le bouton ébène doit être le seul élément de sa couleur. Une seule couleur vive suffit : le vert jade devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 14.5:1, bouton 16.7:1.

```css
:root {
  --fond: #CBE8DB;
  --surface: #F3FAF7;
  --texte: #021502;
  --texte-doux: #3F573D;
  --section: #35775D;
  --sur-section: #E7F4EE;
  --bouton: #021502;
  --sur-bouton: #E7F4EE;
  --accent: #009792;
  --sur-accent: #021502;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CYBR-02, sans autre couleur ni dégradé. Fond #CBE8DB, texte #021502, texte secondaire #3F573D. Sections alternées #35775D (texte #E7F4EE). Cartes #F3FAF7. Boutons #021502 (texte #E7F4EE). Accent #009792 en petites touches (5 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## CYBR-03 · Vert sapin & Bleu horizon

*Fond blanc · Premium* — Le blanc laisse toute la place au bleu horizon : affirmé sans être bruyant, avec un bouton vert sapin qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#87ADDC` | Bleu horizon | 28 % | bandeaux, sections alternées, pied de page | `#0E2036` |
| Texte | `#0E2036` | Bleu nuit | 12 % | titres et paragraphes |  |
| Bouton | `#003D3C` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#60994B` | Vert moringa | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0E2036` |
| Surface | `#EEF5FE` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#526781` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bleu horizon en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent vert moringa sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 16.4:1, bouton 12.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF5FE;
  --texte: #0E2036;
  --texte-doux: #526781;
  --section: #87ADDC;
  --sur-section: #0E2036;
  --bouton: #003D3C;
  --sur-bouton: #FFFFFF;
  --accent: #60994B;
  --sur-accent: #0E2036;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CYBR-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0E2036, texte secondaire #526781. Sections alternées #87ADDC (texte #0E2036). Cartes #EEF5FE. Boutons #003D3C (texte #FFFFFF). Accent #60994B en petites touches (4 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.

## CYBR-04 · Bleu lavande & Lin

*Fond coloré · Tech* — Le bleu lavande occupe l’espace comme une affiche ; le vert prairie n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#92B8E8` | Bleu lavande | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#EADEC7` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#122236` |
| Texte | `#122236` | Bleu nuit | 13 % | titres et paragraphes |  |
| Bouton | `#004815` | Vert forêt | 7 % | boutons d’action, une seule couleur pour tous | `#EBF3FD` |
| Accent | `#00A73B` | Vert prairie | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#122236` |
| Surface | `#F4F9FF` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#35475D` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo NEOBANQUE) : titres **Sora** 700, texte **Sora** 400. Lien : https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap

**Comment faire** : Le bleu lavande en fond du haut de page, puis alternez avec des sections lin. Bouton vert forêt, et le vert prairie une seule fois par écran. Utilisez le vert prairie pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 7.8:1, bouton 9.7:1.

```css
:root {
  --fond: #92B8E8;
  --surface: #F4F9FF;
  --texte: #122236;
  --texte-doux: #35475D;
  --section: #EADEC7;
  --sur-section: #122236;
  --bouton: #004815;
  --sur-bouton: #EBF3FD;
  --accent: #00A73B;
  --sur-accent: #122236;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CYBR-04, sans autre couleur ni dégradé. Fond #92B8E8, texte #122236, texte secondaire #35475D. Sections alternées #EADEC7 (texte #122236). Cartes #F4F9FF. Boutons #004815 (texte #EBF3FD). Accent #00A73B en petites touches (5 % de l’écran). Police Google Fonts : Sora (titres 700, texte 400).

## CYBR-05 · Vert forêt & Vert jade

*Fond blanc · Minimaliste* — Blanc pour lire, vert jade pour marquer, vert jade pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#6BA07A` | Vert jade | 28 % | bandeaux, sections alternées, pied de page | `#0A1F11` |
| Texte | `#0A1F11` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#005227` | Vert forêt | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#009999` | Vert jade | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0A1F11` |
| Surface | `#F0F5F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#506756` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert jade en haut ou au milieu de page (et en pied de page). Bouton vert forêt, accent vert jade sur les badges. Une seule couleur vive suffit : le vert jade devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 17.3:1, bouton 9.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F5F1;
  --texte: #0A1F11;
  --texte-doux: #506756;
  --section: #6BA07A;
  --sur-section: #0A1F11;
  --bouton: #005227;
  --sur-bouton: #FFFFFF;
  --accent: #009999;
  --sur-accent: #0A1F11;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CYBR-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0A1F11, texte secondaire #506756. Sections alternées #6BA07A (texte #0A1F11). Cartes #F0F5F1. Boutons #005227 (texte #FFFFFF). Accent #009999 en petites touches (4 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## CYBR-06 · Bleu glacier & Bleu horizon

*Fond teinté · Premium* — Fond bleu glacier pour la lecture, aplats bleu horizon pour les moments forts, vert jade pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CDE4FF` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#6C92BF` | Bleu horizon | 25 % | bandeaux, sections alternées, pied de page | `#051223` |
| Texte | `#051223` | Bleu abysse | 13 % | titres et paragraphes |  |
| Bouton | `#00544E` | Vert bouteille | 7 % | boutons d’action, une seule couleur pour tous | `#EEF6FF` |
| Accent | `#359F5C` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#051223` |
| Surface | `#EFF5FC` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#425368` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo NEOBANQUE) : titres **Sora** 700, texte **Sora** 400. Lien : https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en bleu horizon. Le bouton vert bouteille doit être le seul élément de sa couleur. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 14.4:1, bouton 8.1:1.

```css
:root {
  --fond: #CDE4FF;
  --surface: #EFF5FC;
  --texte: #051223;
  --texte-doux: #425368;
  --section: #6C92BF;
  --sur-section: #051223;
  --bouton: #00544E;
  --sur-bouton: #EEF6FF;
  --accent: #359F5C;
  --sur-accent: #051223;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CYBR-06, sans autre couleur ni dégradé. Fond #CDE4FF, texte #051223, texte secondaire #425368. Sections alternées #6C92BF (texte #051223). Cartes #EFF5FC. Boutons #00544E (texte #EEF6FF). Accent #359F5C en petites touches (5 % de l’écran). Police Google Fonts : Sora (titres 700, texte 400).

## CYBR-07 · Vert nuit & Sable

*Fond profond · Tech* — Un fond vert nuit qui reste coloré, jamais noir : élégant, avec un sable qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#00291A` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E5D8BC` | Sable | 20 % | bandeaux, sections alternées, pied de page | `#00291A` |
| Texte | `#F8F2E5` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#7DD57B` | Vert pomme | 8 % | boutons d’action, une seule couleur pour tous | `#00291A` |
| Accent | `#009892` | Vert jade | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#1F4132` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A7A296` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Fond vert nuit partout, sections sable pour les témoignages ou les prix. Le bouton vert pomme est la seule zone claire et vive. Utilisez le vert jade pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 14.1:1, bouton 8.8:1.

```css
:root {
  --fond: #00291A;
  --surface: #1F4132;
  --texte: #F8F2E5;
  --texte-doux: #A7A296;
  --section: #E5D8BC;
  --sur-section: #00291A;
  --bouton: #7DD57B;
  --sur-bouton: #00291A;
  --accent: #009892;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CYBR-07, sans autre couleur ni dégradé. Fond #00291A, texte #F8F2E5, texte secondaire #A7A296. Sections alternées #E5D8BC (texte #00291A). Cartes #1F4132. Boutons #7DD57B (texte #00291A). Accent #009892 en petites touches (5 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.

## CYBR-08 · Bleu horizon & Bleu marine

*Fond coloré · Tech · Hors des sentiers (audacieuse)* — Le bleu horizon en plein écran fait toute l’identité ; le bleu abysse donne la force du texte et le bleu marine structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#59A3B9` | Bleu horizon | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#003062` | Bleu marine | 20 % | bandeaux, sections alternées, pied de page | `#E9F7FC` |
| Texte | `#041931` | Bleu abysse | 13 % | titres et paragraphes |  |
| Bouton | `#003062` | Bleu marine | 7 % | boutons d’action, une seule couleur pour tous | `#E9F7FC` |
| Accent | `#43D492` | Vert menthe vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#041931` |
| Surface | `#E6F8FD` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1A304A` | Bleu marine | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Le bleu horizon en fond du haut de page, puis alternez avec des sections bleu marine. Bouton bleu marine, et le vert menthe vif une seule fois par écran. Utilisez le vert menthe vif pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 6.2:1, bouton 12.0:1.

```css
:root {
  --fond: #59A3B9;
  --surface: #E6F8FD;
  --texte: #041931;
  --texte-doux: #1A304A;
  --section: #003062;
  --sur-section: #E9F7FC;
  --bouton: #003062;
  --sur-bouton: #E9F7FC;
  --accent: #43D492;
  --sur-accent: #041931;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CYBR-08, sans autre couleur ni dégradé. Fond #59A3B9, texte #041931, texte secondaire #1A304A. Sections alternées #003062 (texte #E9F7FC). Cartes #E6F8FD. Boutons #003062 (texte #E9F7FC). Accent #43D492 en petites touches (5 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## CYBR-09 · Bleu roi & Pervenche

*Fond blanc · Tech · Hors des sentiers (audacieuse)* — Blanc pour lire, pervenche pour marquer, vert pomme pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#658BB8` | Pervenche | 28 % | bandeaux, sections alternées, pied de page | `#06172A` |
| Texte | `#06172A` | Bleu abysse | 12 % | titres et paragraphes |  |
| Bouton | `#035097` | Bleu roi | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#59D774` | Vert pomme | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#06172A` |
| Surface | `#F1F6FB` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4C6077` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo NEOBANQUE) : titres **Sora** 700, texte **Sora** 400. Lien : https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau pervenche en haut ou au milieu de page (et en pied de page). Bouton bleu roi, accent vert pomme sur les badges. Utilisez le vert pomme pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 18.0:1, bouton 8.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F1F6FB;
  --texte: #06172A;
  --texte-doux: #4C6077;
  --section: #658BB8;
  --sur-section: #06172A;
  --bouton: #035097;
  --sur-bouton: #FFFFFF;
  --accent: #59D774;
  --sur-accent: #06172A;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CYBR-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #06172A, texte secondaire #4C6077. Sections alternées #658BB8 (texte #06172A). Cartes #F1F6FB. Boutons #035097 (texte #FFFFFF). Accent #59D774 en petites touches (4 % de l’écran). Police Google Fonts : Sora (titres 700, texte 400).

## CYBR-10 · Olive nuit & Menthe pâle

*Fond profond · Minimaliste · Hors des sentiers (audacieuse)* — L’olive nuit profond crée une ambiance feutrée ; le menthe du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#092402` | Olive nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#CFF1DD` | Menthe pâle | 20 % | bandeaux, sections alternées, pied de page | `#092402` |
| Texte | `#FFF4E3` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#83E1AF` | Menthe | 8 % | boutons d’action, une seule couleur pour tous | `#092402` |
| Accent | `#FCCA2B` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#092402` |
| Surface | `#1F3818` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#ABA191` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Fond olive nuit partout, sections menthe pâle pour les témoignages ou les prix. Le bouton menthe est la seule zone claire et vive. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 15.3:1, bouton 10.6:1.

```css
:root {
  --fond: #092402;
  --surface: #1F3818;
  --texte: #FFF4E3;
  --texte-doux: #ABA191;
  --section: #CFF1DD;
  --sur-section: #092402;
  --bouton: #83E1AF;
  --sur-bouton: #092402;
  --accent: #FCCA2B;
  --sur-accent: #092402;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CYBR-10, sans autre couleur ni dégradé. Fond #092402, texte #FFF4E3, texte secondaire #ABA191. Sections alternées #CFF1DD (texte #092402). Cartes #1F3818. Boutons #83E1AF (texte #092402). Accent #FCCA2B en petites touches (5 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.
