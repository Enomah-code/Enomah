# Atelier & artisanat (ARTI) · famille Bâtiment, industrie & mobilité

Idéal pour : menuisiers, soudeurs, couturiers, artisans d'art.

Duos de polices conseillés : ETABLI (Zilla Slab + Source Sans 3), ATELIER (Big Shoulders Display + IBM Plex Sans), FOURNIL (Gloock + Karla).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| ARTI-01 | Vert prairie & Cacao | Fond coloré | Nature | `#499F55` / `#391E06` / `#140600` |
| ARTI-02 | Terracotta & Chocolat | Fond coloré | Chaleureuse | `#D66E00` / `#501900` / `#080100` |
| ARTI-03 | Acajou & Vert moringa | Fond blanc | Nature | `#FFFFFF` / `#499B4F` / `#6A2C00` |
| ARTI-04 | Vert amande & Vert moringa | Fond teinté | Chaleureuse | `#C3E4BB` / `#4D9339` / `#5F3100` |
| ARTI-05 | Sable & Bronze | Fond teinté | Nature | `#FBD7BD` / `#995C25` / `#5C1002` |
| ARTI-06 | Cannelle & Vert palmier | Fond blanc | Chaleureuse | `#FFFFFF` / `#226600` / `#7C4000` |
| ARTI-07 | Ébène & Saumon | Fond blanc | Nature | `#FFFFFF` / `#E38E73` / `#1C0A06` |
| ARTI-08 | Brun nuit & Chocolat | Fond blanc | Chaleureuse · audacieuse | `#FFFFFF` / `#432B00` / `#211300` |
| ARTI-09 | Cacao & Ocre | Fond profond | Chaleureuse · audacieuse | `#461A00` / `#D38F37` / `#933F41` |
| ARTI-10 | Chocolat & Rouille | Fond profond | Chaleureuse · audacieuse | `#592B00` / `#9F3423` / `#FF9B87` |

## ARTI-01 · Vert prairie & Cacao

*Fond coloré · Nature* — Le vert prairie occupe l’espace comme une affiche ; le brique n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#499F55` | Vert prairie | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#391E06` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#EDF8EE` |
| Texte | `#140600` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#140600` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#EDF8EE` |
| Accent | `#C93E35` | Brique | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#F0FCF1` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#322114` | Cacao | — | légendes, dates, textes secondaires |  |

**Polices** (duo ETABLI) : titres **Zilla Slab** 700, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@700&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Le vert prairie en fond du haut de page, puis alternez avec des sections cacao. Bouton ébène, et le brique une seule fois par écran. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 18.2:1.

```css
:root {
  --fond: #499F55;
  --surface: #F0FCF1;
  --texte: #140600;
  --texte-doux: #322114;
  --section: #391E06;
  --sur-section: #EDF8EE;
  --bouton: #140600;
  --sur-bouton: #EDF8EE;
  --accent: #C93E35;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARTI-01, sans autre couleur ni dégradé. Fond #499F55, texte #140600, texte secondaire #322114. Sections alternées #391E06 (texte #EDF8EE). Cartes #F0FCF1. Boutons #140600 (texte #EDF8EE). Accent #C93E35 en petites touches (5 % de l’écran). Polices Google Fonts : titres Zilla Slab 700, texte Source Sans 3 400.

## ARTI-02 · Terracotta & Chocolat

*Fond coloré · Chaleureuse* — Un grand aplat terracotta : la marque est reconnaissable de loin. Le chocolat calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#D66E00` | Terracotta | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#501900` | Chocolat | 20 % | bandeaux, sections alternées, pied de page | `#FEF3E9` |
| Texte | `#080100` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#080100` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#FEF3E9` |
| Accent | `#76BE38` | Vert pomme | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#080100` |
| Surface | `#FFF0E7` | Crème | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#2C1D16` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Le terracotta en fond du haut de page, puis alternez avec des sections chocolat. Bouton ébène, et le vert pomme une seule fois par écran. Placez le chocolat derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 18.9:1.

```css
:root {
  --fond: #D66E00;
  --surface: #FFF0E7;
  --texte: #080100;
  --texte-doux: #2C1D16;
  --section: #501900;
  --sur-section: #FEF3E9;
  --bouton: #080100;
  --sur-bouton: #FEF3E9;
  --accent: #76BE38;
  --sur-accent: #080100;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARTI-02, sans autre couleur ni dégradé. Fond #D66E00, texte #080100, texte secondaire #2C1D16. Sections alternées #501900 (texte #FEF3E9). Cartes #FFF0E7. Boutons #080100 (texte #FEF3E9). Accent #76BE38 en petites touches (5 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.

## ARTI-03 · Acajou & Vert moringa

*Fond blanc · Nature* — Un fond blanc net pour lire, et un grand aplat vert moringa qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#499B4F` | Vert moringa | 28 % | bandeaux, sections alternées, pied de page | `#011502` |
| Texte | `#011502` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#6A2C00` | Acajou | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#CB4325` | Orange brûlé | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#F2F8F1` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#476046` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo FOURNIL) : titres **Gloock** 400, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Gloock&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert moringa en haut ou au milieu de page (et en pied de page). Bouton acajou, accent orange brûlé sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 10.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F2F8F1;
  --texte: #011502;
  --texte-doux: #476046;
  --section: #499B4F;
  --sur-section: #011502;
  --bouton: #6A2C00;
  --sur-bouton: #FFFFFF;
  --accent: #CB4325;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARTI-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #011502, texte secondaire #476046. Sections alternées #499B4F (texte #011502). Cartes #F2F8F1. Boutons #6A2C00 (texte #FFFFFF). Accent #CB4325 en petites touches (4 % de l’écran). Polices Google Fonts : titres Gloock 400, texte Karla 400.

## ARTI-04 · Vert amande & Vert moringa

*Fond teinté · Chaleureuse* — Fond vert amande pour la lecture, aplats vert moringa pour les moments forts, mandarine pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#C3E4BB` | Vert amande | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#4D9339` | Vert moringa | 25 % | bandeaux, sections alternées, pied de page | `#031700` |
| Texte | `#031700` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#5F3100` | Café | 7 % | boutons d’action, une seule couleur pour tous | `#EDF5EB` |
| Accent | `#FF8958` | Mandarine | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#031700` |
| Surface | `#F2FAF0` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3E5638` | Vert forêt | — | légendes, dates, textes secondaires |  |

**Polices** (duo ETABLI) : titres **Zilla Slab** 700, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@700&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Gardez le vert amande comme fond général, une section sur deux en vert moringa. Le bouton café doit être le seul élément de sa couleur. Placez le vert moringa derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 13.4:1, bouton 9.8:1.

```css
:root {
  --fond: #C3E4BB;
  --surface: #F2FAF0;
  --texte: #031700;
  --texte-doux: #3E5638;
  --section: #4D9339;
  --sur-section: #031700;
  --bouton: #5F3100;
  --sur-bouton: #EDF5EB;
  --accent: #FF8958;
  --sur-accent: #031700;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARTI-04, sans autre couleur ni dégradé. Fond #C3E4BB, texte #031700, texte secondaire #3E5638. Sections alternées #4D9339 (texte #031700). Cartes #F2FAF0. Boutons #5F3100 (texte #EDF5EB). Accent #FF8958 en petites touches (5 % de l’écran). Polices Google Fonts : titres Zilla Slab 700, texte Source Sans 3 400.

## ARTI-05 · Sable & Bronze

*Fond teinté · Nature* — Le sable donne à la page une douceur colorée : elle respire, et le bronze donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FBD7BD` | Sable | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#995C25` | Bronze | 25 % | bandeaux, sections alternées, pied de page | `#FFF1E7` |
| Texte | `#2A0803` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#5C1002` | Bordeaux | 7 % | boutons d’action, une seule couleur pour tous | `#FFF1E7` |
| Accent | `#88C77C` | Pistache | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2A0803` |
| Surface | `#FFF6F0` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#70473E` | Châtaigne | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Gardez le sable comme fond général, une section sur deux en bronze. Le bouton bordeaux doit être le seul élément de sa couleur. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 13.7:1, bouton 12.4:1.

```css
:root {
  --fond: #FBD7BD;
  --surface: #FFF6F0;
  --texte: #2A0803;
  --texte-doux: #70473E;
  --section: #995C25;
  --sur-section: #FFF1E7;
  --bouton: #5C1002;
  --sur-bouton: #FFF1E7;
  --accent: #88C77C;
  --sur-accent: #2A0803;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARTI-05, sans autre couleur ni dégradé. Fond #FBD7BD, texte #2A0803, texte secondaire #70473E. Sections alternées #995C25 (texte #FFF1E7). Cartes #FFF6F0. Boutons #5C1002 (texte #FFF1E7). Accent #88C77C en petites touches (5 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.

## ARTI-06 · Cannelle & Vert palmier

*Fond blanc · Chaleureuse* — Un fond blanc net pour lire, et un grand aplat vert palmier qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#226600` | Vert palmier | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#071404` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#7C4000` | Cannelle | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FD845B` | Mandarine | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#071404` |
| Surface | `#EFF7ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4E5E49` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo ETABLI) : titres **Zilla Slab** 700, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@700&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert palmier en haut ou au milieu de page (et en pied de page). Bouton cannelle, accent mandarine sur les badges. Placez le vert palmier derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 18.9:1, bouton 8.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF7ED;
  --texte: #071404;
  --texte-doux: #4E5E49;
  --section: #226600;
  --sur-section: #FFFFFF;
  --bouton: #7C4000;
  --sur-bouton: #FFFFFF;
  --accent: #FD845B;
  --sur-accent: #071404;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARTI-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #071404, texte secondaire #4E5E49. Sections alternées #226600 (texte #FFFFFF). Cartes #EFF7ED. Boutons #7C4000 (texte #FFFFFF). Accent #FD845B en petites touches (4 % de l’écran). Polices Google Fonts : titres Zilla Slab 700, texte Source Sans 3 400.

## ARTI-07 · Ébène & Saumon

*Fond blanc · Nature* — Blanc pour lire, saumon pour marquer, vert gazon pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E38E73` | Saumon | 28 % | bandeaux, sections alternées, pied de page | `#1C0A06` |
| Texte | `#1C0A06` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#1C0A06` | Ébène | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#5E9A21` | Vert gazon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1C0A06` |
| Surface | `#FFF2EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6A524C` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo FOURNIL) : titres **Gloock** 400, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Gloock&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau saumon en haut ou au milieu de page (et en pied de page). Bouton ébène, accent vert gazon sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 19.2:1, bouton 19.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FFF2EE;
  --texte: #1C0A06;
  --texte-doux: #6A524C;
  --section: #E38E73;
  --sur-section: #1C0A06;
  --bouton: #1C0A06;
  --sur-bouton: #FFFFFF;
  --accent: #5E9A21;
  --sur-accent: #1C0A06;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARTI-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1C0A06, texte secondaire #6A524C. Sections alternées #E38E73 (texte #1C0A06). Cartes #FFF2EE. Boutons #1C0A06 (texte #FFFFFF). Accent #5E9A21 en petites touches (4 % de l’écran). Polices Google Fonts : titres Gloock 400, texte Karla 400.

## ARTI-08 · Brun nuit & Chocolat

*Fond blanc · Chaleureuse · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat chocolat qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#432B00` | Chocolat | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#211300` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#211300` | Brun nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#47E7A3` | Turquoise vive | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#211300` |
| Surface | `#FAF3EA` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6C5B43` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo ATELIER) : titres **Big Shoulders Display** 800, texte **IBM Plex Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800&family=IBM+Plex+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau chocolat en haut ou au milieu de page (et en pied de page). Bouton brun nuit, accent turquoise vive sur les badges. Placez le chocolat derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 18.1:1, bouton 18.1:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FAF3EA;
  --texte: #211300;
  --texte-doux: #6C5B43;
  --section: #432B00;
  --sur-section: #FFFFFF;
  --bouton: #211300;
  --sur-bouton: #FFFFFF;
  --accent: #47E7A3;
  --sur-accent: #211300;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARTI-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #211300, texte secondaire #6C5B43. Sections alternées #432B00 (texte #FFFFFF). Cartes #FAF3EA. Boutons #211300 (texte #FFFFFF). Accent #47E7A3 en petites touches (4 % de l’écran). Polices Google Fonts : titres Big Shoulders Display 800, texte IBM Plex Sans 400.

## ARTI-09 · Cacao & Ocre

*Fond profond · Chaleureuse · Hors des sentiers (audacieuse)* — Le cacao profond crée une ambiance feutrée ; le cannelle du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#461A00` | Cacao | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D38F37` | Ocre | 20 % | bandeaux, sections alternées, pied de page | `#461A00` |
| Texte | `#FEF2EC` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#933F41` | Cannelle | 8 % | boutons d’action, une seule couleur pour tous | `#FEF2EC` |
| Accent | `#C74A4F` | Hibiscus | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#582F19` | Chocolat | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B0A49F` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo ETABLI) : titres **Zilla Slab** 700, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@700&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Fond cacao partout, sections ocre pour les témoignages ou les prix. Le bouton cannelle est la seule zone claire et vive. Placez l’ocre derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 13.6:1, bouton 6.3:1.

```css
:root {
  --fond: #461A00;
  --surface: #582F19;
  --texte: #FEF2EC;
  --texte-doux: #B0A49F;
  --section: #D38F37;
  --sur-section: #461A00;
  --bouton: #933F41;
  --sur-bouton: #FEF2EC;
  --accent: #C74A4F;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARTI-09, sans autre couleur ni dégradé. Fond #461A00, texte #FEF2EC, texte secondaire #B0A49F. Sections alternées #D38F37 (texte #461A00). Cartes #582F19. Boutons #933F41 (texte #FEF2EC). Accent #C74A4F en petites touches (5 % de l’écran). Polices Google Fonts : titres Zilla Slab 700, texte Source Sans 3 400.

## ARTI-10 · Chocolat & Rouille

*Fond profond · Chaleureuse · Hors des sentiers (audacieuse)* — Le chocolat pose une atmosphère de soirée ; le texte nacre reste confortable et le jaune soleil signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#592B00` | Chocolat | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#9F3423` | Rouille | 20 % | bandeaux, sections alternées, pied de page | `#FFF4ED` |
| Texte | `#FFF4ED` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#FF9B87` | Saumon | 8 % | boutons d’action, une seule couleur pour tous | `#592B00` |
| Accent | `#FFC470` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#592B00` |
| Surface | `#714625` | Châtaigne | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B7ADA6` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo FOURNIL) : titres **Gloock** 400, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Gloock&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond chocolat partout, sections rouille pour les témoignages ou les prix. Le bouton saumon est la seule zone claire et vive. Placez le rouille derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 11.0:1, bouton 5.8:1.

```css
:root {
  --fond: #592B00;
  --surface: #714625;
  --texte: #FFF4ED;
  --texte-doux: #B7ADA6;
  --section: #9F3423;
  --sur-section: #FFF4ED;
  --bouton: #FF9B87;
  --sur-bouton: #592B00;
  --accent: #FFC470;
  --sur-accent: #592B00;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES ARTI-10, sans autre couleur ni dégradé. Fond #592B00, texte #FFF4ED, texte secondaire #B7ADA6. Sections alternées #9F3423 (texte #FFF4ED). Cartes #714625. Boutons #FF9B87 (texte #592B00). Accent #FFC470 en petites touches (5 % de l’écran). Polices Google Fonts : titres Gloock 400, texte Karla 400.
