# Traiteur & cuisine maison (TRAI) · famille Restauration & alimentation

Idéal pour : traiteurs, cuisine à domicile, plats livrés.

Duos de polices conseillés : BRAISE (Young Serif + Work Sans), TORREFACTION (Caprasimo + Rethink Sans), SERVICE (Familjen Grotesk + Familjen Grotesk).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| TRAI-01 | Bordeaux nuit & Lin | Fond profond | Chaleureuse | `#3D0200` / `#F6DDC0` / `#A1E17C` |
| TRAI-02 | Rose pâle & Corail | Fond teinté | Solaire | `#F9D7CF` / `#FF765C` / `#210704` |
| TRAI-03 | Abricot & Lin | Fond coloré | Nature | `#FAB17F` / `#DBECD8` / `#60201F` |
| TRAI-04 | Rose pâle & Rouge carmin II | Fond teinté | Chaleureuse | `#FFD5CC` / `#AD1A00` / `#270C08` |
| TRAI-05 | Mandarine & Lin II | Fond coloré | Solaire | `#F97B2F` / `#D8E7D6` / `#000000` |
| TRAI-06 | Mandarine & Cannelle | Fond blanc | Nature | `#FFFFFF` / `#934036` / `#E18440` |
| TRAI-07 | Ocre & Vert pomme | Fond blanc | Chaleureuse | `#FFFFFF` / `#7CBC5F` / `#D7832F` |
| TRAI-08 | Bordeaux & Jaune soleil II | Fond blanc | Chaleureuse · audacieuse | `#FFFFFF` / `#E3CF58` / `#750C00` |
| TRAI-09 | Bordeaux nuit & Jaune soleil II | Fond profond | Chaleureuse · audacieuse | `#3A0013` / `#E5BB00` / `#9FD676` |
| TRAI-10 | Corail & Jaune soleil II | Fond blanc | Nature · audacieuse | `#FFFFFF` / `#D3C148` / `#ED8261` |

## TRAI-01 · Bordeaux nuit & Lin

*Fond profond · Chaleureuse* — Un fond bordeaux nuit qui reste coloré, jamais noir : élégant, avec un lin qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#3D0200` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F6DDC0` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#3D0200` |
| Texte | `#FFEFEC` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#A1E17C` | Vert lime | 8 % | boutons d’action, une seule couleur pour tous | `#3D0200` |
| Accent | `#519D04` | Vert prairie | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#3D0200` |
| Surface | `#551F18` | Chocolat | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AB9D9A` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo BRAISE) : titres **Young Serif** 400, texte **Work Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@400;600&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections lin pour les témoignages ou les prix. Le bouton vert lime est la seule zone claire et vive. Placez le lin derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 15.6:1, bouton 11.2:1.

```css
:root {
  --fond: #3D0200;
  --surface: #551F18;
  --texte: #FFEFEC;
  --texte-doux: #AB9D9A;
  --section: #F6DDC0;
  --sur-section: #3D0200;
  --bouton: #A1E17C;
  --sur-bouton: #3D0200;
  --accent: #519D04;
  --sur-accent: #3D0200;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TRAI-01, sans autre couleur ni dégradé. Fond #3D0200, texte #FFEFEC, texte secondaire #AB9D9A. Sections alternées #F6DDC0 (texte #3D0200). Cartes #551F18. Boutons #A1E17C (texte #3D0200). Accent #519D04 en petites touches (5 % de l’écran). Polices Google Fonts : titres Young Serif 400, texte Work Sans 400.

## TRAI-02 · Rose pâle & Corail

*Fond teinté · Solaire* — Le rose pâle donne à la page une douceur colorée : elle respire, et le corail donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F9D7CF` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FF765C` | Corail | 25 % | bandeaux, sections alternées, pied de page | `#210704` |
| Texte | `#210704` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#210704` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FDF2E7` |
| Accent | `#26A647` | Vert prairie | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#210704` |
| Surface | `#FCF3F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#674640` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo TORREFACTION) : titres **Caprasimo** 400, texte **Rethink Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Caprasimo&family=Rethink+Sans:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en corail. Le bouton bordeaux nuit doit être le seul élément de sa couleur. Alternez des sections corail et rose pâle pour rythmer la page ; le vert prairie fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 14.3:1, bouton 17.4:1.

```css
:root {
  --fond: #F9D7CF;
  --surface: #FCF3F1;
  --texte: #210704;
  --texte-doux: #674640;
  --section: #FF765C;
  --sur-section: #210704;
  --bouton: #210704;
  --sur-bouton: #FDF2E7;
  --accent: #26A647;
  --sur-accent: #210704;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TRAI-02, sans autre couleur ni dégradé. Fond #F9D7CF, texte #210704, texte secondaire #674640. Sections alternées #FF765C (texte #210704). Cartes #FCF3F1. Boutons #210704 (texte #FDF2E7). Accent #26A647 en petites touches (5 % de l’écran). Polices Google Fonts : titres Caprasimo 400, texte Rethink Sans 400.

## TRAI-03 · Abricot & Lin

*Fond coloré · Nature* — L’abricot occupe l’espace comme une affiche ; le rouge vif n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FAB17F` | Abricot | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#DBECD8` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#270F00` |
| Texte | `#270F00` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#60201F` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#FDF1EA` |
| Accent | `#D0383D` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#FFF7F1` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#624532` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : L’abricot en fond du haut de page, puis alternez avec des sections lin. Bouton bordeaux, et le rouge vif une seule fois par écran. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 10.1:1, bouton 11.0:1.

```css
:root {
  --fond: #FAB17F;
  --surface: #FFF7F1;
  --texte: #270F00;
  --texte-doux: #624532;
  --section: #DBECD8;
  --sur-section: #270F00;
  --bouton: #60201F;
  --sur-bouton: #FDF1EA;
  --accent: #D0383D;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TRAI-03, sans autre couleur ni dégradé. Fond #FAB17F, texte #270F00, texte secondaire #624532. Sections alternées #DBECD8 (texte #270F00). Cartes #FFF7F1. Boutons #60201F (texte #FDF1EA). Accent #D0383D en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## TRAI-04 · Rose pâle & Rouge carmin II

*Fond teinté · Chaleureuse* — Fond rose pâle pour la lecture, aplats rouge carmin pour les moments forts, vert lime pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFD5CC` | Rose pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#AD1A00` | Rouge carmin | 25 % | bandeaux, sections alternées, pied de page | `#FAF2E5` |
| Texte | `#270C08` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#270C08` | Bordeaux nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FAF2E5` |
| Accent | `#9CEB5C` | Vert lime | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#270C08` |
| Surface | `#FFF4F2` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6C4B44` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo BRAISE) : titres **Young Serif** 400, texte **Work Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@400;600&display=swap

**Comment faire** : Gardez le rose pâle comme fond général, une section sur deux en rouge carmin. Le bouton bordeaux nuit doit être le seul élément de sa couleur. Placez le rouge carmin derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 13.7:1, bouton 16.5:1.

```css
:root {
  --fond: #FFD5CC;
  --surface: #FFF4F2;
  --texte: #270C08;
  --texte-doux: #6C4B44;
  --section: #AD1A00;
  --sur-section: #FAF2E5;
  --bouton: #270C08;
  --sur-bouton: #FAF2E5;
  --accent: #9CEB5C;
  --sur-accent: #270C08;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TRAI-04, sans autre couleur ni dégradé. Fond #FFD5CC, texte #270C08, texte secondaire #6C4B44. Sections alternées #AD1A00 (texte #FAF2E5). Cartes #FFF4F2. Boutons #270C08 (texte #FAF2E5). Accent #9CEB5C en petites touches (5 % de l’écran). Polices Google Fonts : titres Young Serif 400, texte Work Sans 400.

## TRAI-05 · Mandarine & Lin II

*Fond coloré · Solaire* — Le mandarine en plein écran fait toute l’identité ; l’ébène donne la force du texte et le lin structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F97B2F` | Mandarine | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D8E7D6` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#000000` |
| Texte | `#000000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000000` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#FFF3ED` |
| Accent | `#FFBCA8` | Pêche | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000000` |
| Surface | `#FFF3ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#222222` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo TORREFACTION) : titres **Caprasimo** 400, texte **Rethink Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Caprasimo&family=Rethink+Sans:wght@400;600&display=swap

**Comment faire** : Le mandarine en fond du haut de page, puis alternez avec des sections lin. Bouton ébène, et le pêche une seule fois par écran. Alternez des sections lin et mandarine pour rythmer la page ; le pêche fait chanter les promotions.

**Lisibilité vérifiée** : texte/fond 7.9:1, bouton 19.3:1.

```css
:root {
  --fond: #F97B2F;
  --surface: #FFF3ED;
  --texte: #000000;
  --texte-doux: #222222;
  --section: #D8E7D6;
  --sur-section: #000000;
  --bouton: #000000;
  --sur-bouton: #FFF3ED;
  --accent: #FFBCA8;
  --sur-accent: #000000;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TRAI-05, sans autre couleur ni dégradé. Fond #F97B2F, texte #000000, texte secondaire #222222. Sections alternées #D8E7D6 (texte #000000). Cartes #FFF3ED. Boutons #000000 (texte #FFF3ED). Accent #FFBCA8 en petites touches (5 % de l’écran). Polices Google Fonts : titres Caprasimo 400, texte Rethink Sans 400.

## TRAI-06 · Mandarine & Cannelle

*Fond blanc · Nature* — Le blanc laisse toute la place au cannelle : affirmé sans être bruyant, avec un bouton mandarine qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#934036` | Cannelle | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#1E0B08` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#E18440` | Mandarine | 6 % | boutons d’action, une seule couleur pour tous | `#1E0B08` |
| Accent | `#74CB6C` | Vert pomme | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1E0B08` |
| Surface | `#FCF4F2` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6C534E` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo BRAISE) : titres **Young Serif** 400, texte **Work Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau cannelle en haut ou au milieu de page (et en pied de page). Bouton mandarine, accent vert pomme sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 19.0:1, bouton 6.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF4F2;
  --texte: #1E0B08;
  --texte-doux: #6C534E;
  --section: #934036;
  --sur-section: #FFFFFF;
  --bouton: #E18440;
  --sur-bouton: #1E0B08;
  --accent: #74CB6C;
  --sur-accent: #1E0B08;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TRAI-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1E0B08, texte secondaire #6C534E. Sections alternées #934036 (texte #FFFFFF). Cartes #FCF4F2. Boutons #E18440 (texte #1E0B08). Accent #74CB6C en petites touches (4 % de l’écran). Polices Google Fonts : titres Young Serif 400, texte Work Sans 400.

## TRAI-07 · Ocre & Vert pomme

*Fond blanc · Chaleureuse* — Blanc pour lire, vert pomme pour marquer, moutarde pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7CBC5F` | Vert pomme | 28 % | bandeaux, sections alternées, pied de page | `#151E11` |
| Texte | `#151E11` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#D7832F` | Ocre | 6 % | boutons d’action, une seule couleur pour tous | `#151E11` |
| Accent | `#CBA900` | Moutarde | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#151E11` |
| Surface | `#F1F6EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5B6556` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert pomme en haut ou au milieu de page (et en pied de page). Bouton ocre, accent moutarde sur les badges. Placez le vert pomme derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 17.1:1, bouton 5.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F1F6EF;
  --texte: #151E11;
  --texte-doux: #5B6556;
  --section: #7CBC5F;
  --sur-section: #151E11;
  --bouton: #D7832F;
  --sur-bouton: #151E11;
  --accent: #CBA900;
  --sur-accent: #151E11;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TRAI-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #151E11, texte secondaire #5B6556. Sections alternées #7CBC5F (texte #151E11). Cartes #F1F6EF. Boutons #D7832F (texte #151E11). Accent #CBA900 en petites touches (4 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## TRAI-08 · Bordeaux & Jaune soleil II

*Fond blanc · Chaleureuse · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au jaune soleil : affirmé sans être bruyant, avec un bouton bordeaux qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E3CF58` | Jaune soleil | 28 % | bandeaux, sections alternées, pied de page | `#141101` |
| Texte | `#141101` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#750C00` | Bordeaux | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#35F091` | Vert néon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#141101` |
| Surface | `#F7F6EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5D5A44` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo TORREFACTION) : titres **Caprasimo** 400, texte **Rethink Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Caprasimo&family=Rethink+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau jaune soleil en haut ou au milieu de page (et en pied de page). Bouton bordeaux, accent vert néon sur les badges. Placez le jaune soleil derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 11.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F7F6EE;
  --texte: #141101;
  --texte-doux: #5D5A44;
  --section: #E3CF58;
  --sur-section: #141101;
  --bouton: #750C00;
  --sur-bouton: #FFFFFF;
  --accent: #35F091;
  --sur-accent: #141101;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TRAI-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #141101, texte secondaire #5D5A44. Sections alternées #E3CF58 (texte #141101). Cartes #F7F6EE. Boutons #750C00 (texte #FFFFFF). Accent #35F091 en petites touches (4 % de l’écran). Polices Google Fonts : titres Caprasimo 400, texte Rethink Sans 400.

## TRAI-09 · Bordeaux nuit & Jaune soleil II

*Fond profond · Chaleureuse · Hors des sentiers (audacieuse)* — Le bordeaux nuit pose une atmosphère de soirée ; le texte nacre reste confortable et le vert lime signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#3A0013` | Bordeaux nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E5BB00` | Jaune soleil | 20 % | bandeaux, sections alternées, pied de page | `#3A0013` |
| Texte | `#FFEFF1` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#9FD676` | Pistache | 8 % | boutons d’action, une seule couleur pour tous | `#3A0013` |
| Accent | `#99E951` | Vert lime | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#3A0013` |
| Surface | `#521C29` | Chocolat | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AB9C9E` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo BRAISE) : titres **Young Serif** 400, texte **Work Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@400;600&display=swap

**Comment faire** : Fond bordeaux nuit partout, sections jaune soleil pour les témoignages ou les prix. Le bouton pistache est la seule zone claire et vive. Placez le jaune soleil derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 15.9:1, bouton 10.4:1.

```css
:root {
  --fond: #3A0013;
  --surface: #521C29;
  --texte: #FFEFF1;
  --texte-doux: #AB9C9E;
  --section: #E5BB00;
  --sur-section: #3A0013;
  --bouton: #9FD676;
  --sur-bouton: #3A0013;
  --accent: #99E951;
  --sur-accent: #3A0013;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TRAI-09, sans autre couleur ni dégradé. Fond #3A0013, texte #FFEFF1, texte secondaire #AB9C9E. Sections alternées #E5BB00 (texte #3A0013). Cartes #521C29. Boutons #9FD676 (texte #3A0013). Accent #99E951 en petites touches (5 % de l’écran). Polices Google Fonts : titres Young Serif 400, texte Work Sans 400.

## TRAI-10 · Corail & Jaune soleil II

*Fond blanc · Nature · Hors des sentiers (audacieuse)* — Blanc pour lire, jaune soleil pour marquer, turquoise vive pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D3C148` | Jaune soleil | 28 % | bandeaux, sections alternées, pied de page | `#1D1900` |
| Texte | `#1D1900` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#ED8261` | Corail | 6 % | boutons d’action, une seule couleur pour tous | `#1D1900` |
| Accent | `#73E7B5` | Turquoise vive | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1D1900` |
| Surface | `#F5F4EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#656143` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau jaune soleil en haut ou au milieu de page (et en pied de page). Bouton corail, accent turquoise vive sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 17.6:1, bouton 6.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F5F4EE;
  --texte: #1D1900;
  --texte-doux: #656143;
  --section: #D3C148;
  --sur-section: #1D1900;
  --bouton: #ED8261;
  --sur-bouton: #1D1900;
  --accent: #73E7B5;
  --sur-accent: #1D1900;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES TRAI-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1D1900, texte secondaire #656143. Sections alternées #D3C148 (texte #1D1900). Cartes #F5F4EE. Boutons #ED8261 (texte #1D1900). Accent #73E7B5 en petites touches (4 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).
