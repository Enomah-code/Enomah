# Épicerie & produits bio (BIOE) · famille Restauration & alimentation

Idéal pour : épiceries fines, bio, produits locaux.

Duos de polices conseillés : SEVE (Fraunces + Figtree), ETABLI (Zilla Slab + Source Sans 3), TORREFACTION (Caprasimo + Rethink Sans).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| BIOE-01 | Café & Vert olive | Fond blanc | Nature | `#FFFFFF` / `#776600` / `#574A00` |
| BIOE-02 | Vert amande & Laiton | Fond teinté | Chaleureuse | `#CCE7BB` / `#AB8D00` / `#524200` |
| BIOE-03 | Olive nuit & Tabac | Fond blanc | Nature | `#FFFFFF` / `#624F00` / `#201903` |
| BIOE-04 | Cacao & Vert gazon | Fond profond | Chaleureuse | `#372E00` / `#74B733` / `#A8DC7F` |
| BIOE-05 | Lin & Moutarde | Fond teinté | Nature | `#E7E3CE` / `#C4AE39` / `#0D1705` |
| BIOE-06 | Vert gazon & Cacao | Fond coloré | Chaleureuse | `#76AF00` / `#312B00` / `#312B00` |
| BIOE-07 | Vert forêt & Cannelle | Fond blanc | Nature | `#FFFFFF` / `#7C4800` / `#234E1E` |
| BIOE-08 | Corail & Vert nuit | Fond coloré | Chaleureuse · audacieuse | `#F46349` / `#002D0D` / `#423600` |
| BIOE-09 | Chocolat & Pistache | Fond profond | Chaleureuse · audacieuse | `#4F1500` / `#89D77B` / `#C8B100` |
| BIOE-10 | Vert palmier & Rouge carmin | Fond blanc | Nature · audacieuse | `#FFFFFF` / `#A42C20` / `#065903` |

## BIOE-01 · Café & Vert olive

*Fond blanc · Nature* — Blanc pour lire, vert olive pour marquer, pêche pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#776600` | Vert olive | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#191503` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#574A00` | Café | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFBCAA` | Pêche | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#191503` |
| Surface | `#F8F6EB` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#625D47` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert olive en haut ou au milieu de page (et en pied de page). Bouton café, accent pêche sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 18.3:1, bouton 8.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F8F6EB;
  --texte: #191503;
  --texte-doux: #625D47;
  --section: #776600;
  --sur-section: #FFFFFF;
  --bouton: #574A00;
  --sur-bouton: #FFFFFF;
  --accent: #FFBCAA;
  --sur-accent: #191503;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BIOE-01, sans autre couleur ni dégradé. Fond #FFFFFF, texte #191503, texte secondaire #625D47. Sections alternées #776600 (texte #FFFFFF). Cartes #F8F6EB. Boutons #574A00 (texte #FFFFFF). Accent #FFBCAA en petites touches (4 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## BIOE-02 · Vert amande & Laiton

*Fond teinté · Chaleureuse* — Fond vert amande pour la lecture, aplats laiton pour les moments forts, rouge vif pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CCE7BB` | Vert amande | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#AB8D00` | Laiton | 25 % | bandeaux, sections alternées, pied de page | `#271E00` |
| Texte | `#271E00` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#524200` | Café | 7 % | boutons d’action, une seule couleur pour tous | `#FBF5DF` |
| Accent | `#D32F39` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#F3FAEF` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#645A3A` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo ETABLI) : titres **Zilla Slab** 700, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@700&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Gardez le vert amande comme fond général, une section sur deux en laiton. Le bouton café doit être le seul élément de sa couleur. Placez le laiton derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 12.4:1, bouton 9.0:1.

```css
:root {
  --fond: #CCE7BB;
  --surface: #F3FAEF;
  --texte: #271E00;
  --texte-doux: #645A3A;
  --section: #AB8D00;
  --sur-section: #271E00;
  --bouton: #524200;
  --sur-bouton: #FBF5DF;
  --accent: #D32F39;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BIOE-02, sans autre couleur ni dégradé. Fond #CCE7BB, texte #271E00, texte secondaire #645A3A. Sections alternées #AB8D00 (texte #271E00). Cartes #F3FAEF. Boutons #524200 (texte #FBF5DF). Accent #D32F39 en petites touches (5 % de l’écran). Polices Google Fonts : titres Zilla Slab 700, texte Source Sans 3 400.

## BIOE-03 · Olive nuit & Tabac

*Fond blanc · Nature* — Un fond blanc net pour lire, et un grand aplat tabac qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#624F00` | Tabac | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#201903` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#201903` | Olive nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FF9A7D` | Saumon | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#201903` |
| Surface | `#F6F4EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#686047` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo TORREFACTION) : titres **Caprasimo** 400, texte **Rethink Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Caprasimo&family=Rethink+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau tabac en haut ou au milieu de page (et en pied de page). Bouton olive nuit, accent saumon sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 17.5:1, bouton 17.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F6F4EE;
  --texte: #201903;
  --texte-doux: #686047;
  --section: #624F00;
  --sur-section: #FFFFFF;
  --bouton: #201903;
  --sur-bouton: #FFFFFF;
  --accent: #FF9A7D;
  --sur-accent: #201903;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BIOE-03, sans autre couleur ni dégradé. Fond #FFFFFF, texte #201903, texte secondaire #686047. Sections alternées #624F00 (texte #FFFFFF). Cartes #F6F4EE. Boutons #201903 (texte #FFFFFF). Accent #FF9A7D en petites touches (4 % de l’écran). Polices Google Fonts : titres Caprasimo 400, texte Rethink Sans 400.

## BIOE-04 · Cacao & Vert gazon

*Fond profond · Chaleureuse* — Le cacao profond crée une ambiance feutrée ; le vert lime du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#372E00` | Cacao | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#74B733` | Vert gazon | 20 % | bandeaux, sections alternées, pied de page | `#372E00` |
| Texte | `#FFEFE0` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#A8DC7F` | Vert lime | 8 % | boutons d’action, une seule couleur pour tous | `#372E00` |
| Accent | `#FF9779` | Saumon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#372E00` |
| Surface | `#4B431D` | Café | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B4A597` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond cacao partout, sections vert gazon pour les témoignages ou les prix. Le bouton vert lime est la seule zone claire et vive. Placez le vert gazon derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 12.0:1, bouton 8.5:1.

```css
:root {
  --fond: #372E00;
  --surface: #4B431D;
  --texte: #FFEFE0;
  --texte-doux: #B4A597;
  --section: #74B733;
  --sur-section: #372E00;
  --bouton: #A8DC7F;
  --sur-bouton: #372E00;
  --accent: #FF9779;
  --sur-accent: #372E00;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BIOE-04, sans autre couleur ni dégradé. Fond #372E00, texte #FFEFE0, texte secondaire #B4A597. Sections alternées #74B733 (texte #372E00). Cartes #4B431D. Boutons #A8DC7F (texte #372E00). Accent #FF9779 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## BIOE-05 · Lin & Moutarde

*Fond teinté · Nature* — Fond lin pour la lecture, aplats moutarde pour les moments forts, rouge vif pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#E7E3CE` | Lin | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#C4AE39` | Moutarde | 25 % | bandeaux, sections alternées, pied de page | `#0D1705` |
| Texte | `#0D1705` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#0D1705` | Olive nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FDF0DF` |
| Accent | `#D03508` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#F7F6F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4B5842` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo ETABLI) : titres **Zilla Slab** 700, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@700&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Gardez le lin comme fond général, une section sur deux en moutarde. Le bouton olive nuit doit être le seul élément de sa couleur. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 14.3:1, bouton 16.4:1.

```css
:root {
  --fond: #E7E3CE;
  --surface: #F7F6F0;
  --texte: #0D1705;
  --texte-doux: #4B5842;
  --section: #C4AE39;
  --sur-section: #0D1705;
  --bouton: #0D1705;
  --sur-bouton: #FDF0DF;
  --accent: #D03508;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BIOE-05, sans autre couleur ni dégradé. Fond #E7E3CE, texte #0D1705, texte secondaire #4B5842. Sections alternées #C4AE39 (texte #0D1705). Cartes #F7F6F0. Boutons #0D1705 (texte #FDF0DF). Accent #D03508 en petites touches (5 % de l’écran). Polices Google Fonts : titres Zilla Slab 700, texte Source Sans 3 400.

## BIOE-06 · Vert gazon & Cacao

*Fond coloré · Chaleureuse* — Un grand aplat vert gazon : la marque est reconnaissable de loin. Le cacao calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#76AF00` | Vert gazon | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#312B00` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#F0FBE6` |
| Texte | `#0B1203` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#312B00` | Cacao | 7 % | boutons d’action, une seule couleur pour tous | `#F0FBE6` |
| Accent | `#FFB76C` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0B1203` |
| Surface | `#F3FAEC` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#2E3724` | Vert sapin | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Le vert gazon en fond du haut de page, puis alternez avec des sections cacao. Bouton cacao, et l’abricot une seule fois par écran. Placez le cacao derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 7.2:1, bouton 13.3:1.

```css
:root {
  --fond: #76AF00;
  --surface: #F3FAEC;
  --texte: #0B1203;
  --texte-doux: #2E3724;
  --section: #312B00;
  --sur-section: #F0FBE6;
  --bouton: #312B00;
  --sur-bouton: #F0FBE6;
  --accent: #FFB76C;
  --sur-accent: #0B1203;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BIOE-06, sans autre couleur ni dégradé. Fond #76AF00, texte #0B1203, texte secondaire #2E3724. Sections alternées #312B00 (texte #F0FBE6). Cartes #F3FAEC. Boutons #312B00 (texte #F0FBE6). Accent #FFB76C en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## BIOE-07 · Vert forêt & Cannelle

*Fond blanc · Nature* — Le blanc laisse toute la place au cannelle : affirmé sans être bruyant, avec un bouton vert forêt qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7C4800` | Cannelle | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#311B03` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#234E1E` | Vert forêt | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#F9C907` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#311B03` |
| Surface | `#FBF4ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#7B6047` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo TORREFACTION) : titres **Caprasimo** 400, texte **Rethink Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Caprasimo&family=Rethink+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau cannelle en haut ou au milieu de page (et en pied de page). Bouton vert forêt, accent jaune soleil sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 16.3:1, bouton 9.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FBF4ED;
  --texte: #311B03;
  --texte-doux: #7B6047;
  --section: #7C4800;
  --sur-section: #FFFFFF;
  --bouton: #234E1E;
  --sur-bouton: #FFFFFF;
  --accent: #F9C907;
  --sur-accent: #311B03;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BIOE-07, sans autre couleur ni dégradé. Fond #FFFFFF, texte #311B03, texte secondaire #7B6047. Sections alternées #7C4800 (texte #FFFFFF). Cartes #FBF4ED. Boutons #234E1E (texte #FFFFFF). Accent #F9C907 en petites touches (4 % de l’écran). Polices Google Fonts : titres Caprasimo 400, texte Rethink Sans 400.

## BIOE-08 · Corail & Vert nuit

*Fond coloré · Chaleureuse · Hors des sentiers (audacieuse)* — Un grand aplat corail : la marque est reconnaissable de loin. Le vert nuit calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#F46349` | Corail | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#002D0D` | Vert nuit | 20 % | bandeaux, sections alternées, pied de page | `#FFF0EC` |
| Texte | `#240804` | Bordeaux nuit | 13 % | titres et paragraphes |  |
| Bouton | `#423600` | Chocolat | 7 % | boutons d’action, une seule couleur pour tous | `#FFF0EC` |
| Accent | `#D5B500` | Safran | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#240804` |
| Surface | `#FFF0ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#40211A` | Cacao | — | légendes, dates, textes secondaires |  |

**Polices** (duo ETABLI) : titres **Zilla Slab** 700, texte **Source Sans 3** 400. Lien : https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@700&family=Source+Sans+3:wght@400;600&display=swap

**Comment faire** : Le corail en fond du haut de page, puis alternez avec des sections vert nuit. Bouton chocolat, et le safran une seule fois par écran. Placez le vert nuit derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 6.1:1, bouton 10.8:1.

```css
:root {
  --fond: #F46349;
  --surface: #FFF0ED;
  --texte: #240804;
  --texte-doux: #40211A;
  --section: #002D0D;
  --sur-section: #FFF0EC;
  --bouton: #423600;
  --sur-bouton: #FFF0EC;
  --accent: #D5B500;
  --sur-accent: #240804;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BIOE-08, sans autre couleur ni dégradé. Fond #F46349, texte #240804, texte secondaire #40211A. Sections alternées #002D0D (texte #FFF0EC). Cartes #FFF0ED. Boutons #423600 (texte #FFF0EC). Accent #D5B500 en petites touches (5 % de l’écran). Polices Google Fonts : titres Zilla Slab 700, texte Source Sans 3 400.

## BIOE-09 · Chocolat & Pistache

*Fond profond · Chaleureuse · Hors des sentiers (audacieuse)* — Le chocolat pose une atmosphère de soirée ; le texte pêche pâle reste confortable et le moutarde signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#4F1500` | Chocolat | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#89D77B` | Pistache | 20 % | bandeaux, sections alternées, pied de page | `#4F1500` |
| Texte | `#FFEDE7` | Pêche pâle | 12 % | titres et paragraphes |  |
| Bouton | `#C8B100` | Moutarde | 8 % | boutons d’action, une seule couleur pour tous | `#4F1500` |
| Accent | `#C4AD00` | Moutarde | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#4F1500` |
| Surface | `#632D1B` | Café | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B3A29C` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond chocolat partout, sections pistache pour les témoignages ou les prix. Le bouton moutarde est la seule zone claire et vive. Placez le pistache derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 12.9:1, bouton 6.8:1.

```css
:root {
  --fond: #4F1500;
  --surface: #632D1B;
  --texte: #FFEDE7;
  --texte-doux: #B3A29C;
  --section: #89D77B;
  --sur-section: #4F1500;
  --bouton: #C8B100;
  --sur-bouton: #4F1500;
  --accent: #C4AD00;
  --sur-accent: #4F1500;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BIOE-09, sans autre couleur ni dégradé. Fond #4F1500, texte #FFEDE7, texte secondaire #B3A29C. Sections alternées #89D77B (texte #4F1500). Cartes #632D1B. Boutons #C8B100 (texte #4F1500). Accent #C4AD00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## BIOE-10 · Vert palmier & Rouge carmin

*Fond blanc · Nature · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au rouge carmin : affirmé sans être bruyant, avec un bouton vert palmier qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#A42C20` | Rouge carmin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#31120D` | Bordeaux nuit | 12 % | titres et paragraphes |  |
| Bouton | `#065903` | Vert palmier | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#CDAD00` | Moutarde | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#31120D` |
| Surface | `#FEF0EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#7E5851` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo TORREFACTION) : titres **Caprasimo** 400, texte **Rethink Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Caprasimo&family=Rethink+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau rouge carmin en haut ou au milieu de page (et en pied de page). Bouton vert palmier, accent moutarde sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 17.2:1, bouton 8.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FEF0EE;
  --texte: #31120D;
  --texte-doux: #7E5851;
  --section: #A42C20;
  --sur-section: #FFFFFF;
  --bouton: #065903;
  --sur-bouton: #FFFFFF;
  --accent: #CDAD00;
  --sur-accent: #31120D;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES BIOE-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #31120D, texte secondaire #7E5851. Sections alternées #A42C20 (texte #FFFFFF). Cartes #FEF0EE. Boutons #065903 (texte #FFFFFF). Accent #CDAD00 en petites touches (4 % de l’écran). Polices Google Fonts : titres Caprasimo 400, texte Rethink Sans 400.
