# Pharmacie & parapharmacie (PHAR) · famille Santé & bien-être

Idéal pour : pharmacies, grossistes, parapharmacie.

Duos de polices conseillés : SOIN (Lexend + Lexend), SERVICE (Familjen Grotesk + Familjen Grotesk), SEVE (Fraunces + Figtree).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| PHAR-01 | Vert amande & Vert sauge II | Fond teinté | Sobre | `#CDE4CA` / `#93BD8E` / `#003E2D` |
| PHAR-02 | Olive nuit & Vert sauge | Fond blanc | Douce | `#FFFFFF` / `#7EA87B` / `#011701` |
| PHAR-03 | Vert jade & Vert sapin | Fond coloré | Nature | `#6A9970` / `#0F3F31` / `#041206` |
| PHAR-04 | Ébène & Vert mousse | Fond blanc | Sobre | `#FFFFFF` / `#47754D` / `#001603` |
| PHAR-05 | Vert sapin & Vert sauge II | Fond profond | Douce | `#003C33` / `#7DAC81` / `#ED8261` |
| PHAR-06 | Pervenche & Vert nuit | Fond coloré | Nature | `#5D8EB5` / `#0D2B13` / `#F1C753` |
| PHAR-07 | Vert d'eau & Eucalyptus II | Fond teinté | Sobre | `#B5E7DA` / `#6D9669` / `#0A1F08` |
| PHAR-08 | Vert sapin & Vert sauge III | Fond blanc | Douce · audacieuse | `#FFFFFF` / `#85AD7F` / `#00423B` |
| PHAR-09 | Vert bouteille & Eucalyptus | Fond blanc | Sobre · audacieuse | `#FFFFFF` / `#489A9D` / `#004749` |
| PHAR-10 | Vert sapin & Vert sauge IV | Fond profond | Douce · audacieuse | `#003C38` / `#8AC19B` / `#D7CBB7` |

## PHAR-01 · Vert amande & Vert sauge II

*Fond teinté · Sobre* — Fond vert amande pour la lecture, aplats vert sauge pour les moments forts, bleu azur pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CDE4CA` | Vert amande | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#93BD8E` | Vert sauge | 25 % | bandeaux, sections alternées, pied de page | `#00160E` |
| Texte | `#00160E` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#003E2D` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#F8EFDF` |
| Accent | `#0082CB` | Bleu azur | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#00160E` |
| Surface | `#F4F9F3` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#3C564C` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Gardez le vert amande comme fond général, une section sur deux en vert sauge. Le bouton vert sapin doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat vert sauge par page suffit.

**Lisibilité vérifiée** : texte/fond 13.9:1, bouton 10.7:1.

```css
:root {
  --fond: #CDE4CA;
  --surface: #F4F9F3;
  --texte: #00160E;
  --texte-doux: #3C564C;
  --section: #93BD8E;
  --sur-section: #00160E;
  --bouton: #003E2D;
  --sur-bouton: #F8EFDF;
  --accent: #0082CB;
  --sur-accent: #00160E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHAR-01, sans autre couleur ni dégradé. Fond #CDE4CA, texte #00160E, texte secondaire #3C564C. Sections alternées #93BD8E (texte #00160E). Cartes #F4F9F3. Boutons #003E2D (texte #F8EFDF). Accent #0082CB en petites touches (5 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## PHAR-02 · Olive nuit & Vert sauge

*Fond blanc · Douce* — Un fond blanc net pour lire, et un grand aplat vert sauge qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7EA87B` | Vert sauge | 28 % | bandeaux, sections alternées, pied de page | `#011701` |
| Texte | `#011701` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#011701` | Olive nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#0077A5` | Bleu canard | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#EEF7ED` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#476245` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sauge en haut ou au milieu de page (et en pied de page). Bouton olive nuit, accent bleu canard sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 18.7:1, bouton 18.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EEF7ED;
  --texte: #011701;
  --texte-doux: #476245;
  --section: #7EA87B;
  --sur-section: #011701;
  --bouton: #011701;
  --sur-bouton: #FFFFFF;
  --accent: #0077A5;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHAR-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #011701, texte secondaire #476245. Sections alternées #7EA87B (texte #011701). Cartes #EEF7ED. Boutons #011701 (texte #FFFFFF). Accent #0077A5 en petites touches (4 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## PHAR-03 · Vert jade & Vert sapin

*Fond coloré · Nature* — Le vert jade en plein écran fait toute l’identité ; l’ébène donne la force du texte et le vert sapin structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#6A9970` | Vert jade | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#0F3F31` | Vert sapin | 20 % | bandeaux, sections alternées, pied de page | `#E8F4E9` |
| Texte | `#041206` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#041206` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#E8F4E9` |
| Accent | `#008FC6` | Bleu azur | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#041206` |
| Surface | `#F0FCF1` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#18291B` | Vert nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Le vert jade en fond du haut de page, puis alternez avec des sections vert sapin. Bouton ébène, et le bleu azur une seule fois par écran. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 5.9:1, bouton 16.9:1.

```css
:root {
  --fond: #6A9970;
  --surface: #F0FCF1;
  --texte: #041206;
  --texte-doux: #18291B;
  --section: #0F3F31;
  --sur-section: #E8F4E9;
  --bouton: #041206;
  --sur-bouton: #E8F4E9;
  --accent: #008FC6;
  --sur-accent: #041206;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHAR-03, sans autre couleur ni dégradé. Fond #6A9970, texte #041206, texte secondaire #18291B. Sections alternées #0F3F31 (texte #E8F4E9). Cartes #F0FCF1. Boutons #041206 (texte #E8F4E9). Accent #008FC6 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## PHAR-04 · Ébène & Vert mousse

*Fond blanc · Sobre* — Un fond blanc net pour lire, et un grand aplat vert mousse qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#47754D` | Vert mousse | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#001603` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#001603` | Ébène | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#008BC4` | Bleu azur | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001603` |
| Surface | `#F0F6F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#466148` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert mousse en haut ou au milieu de page (et en pied de page). Bouton ébène, accent bleu azur sur les badges. La sobriété vient de la retenue : un seul aplat vert mousse par page suffit.

**Lisibilité vérifiée** : texte/fond 18.8:1, bouton 18.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F0F6F0;
  --texte: #001603;
  --texte-doux: #466148;
  --section: #47754D;
  --sur-section: #FFFFFF;
  --bouton: #001603;
  --sur-bouton: #FFFFFF;
  --accent: #008BC4;
  --sur-accent: #001603;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHAR-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001603, texte secondaire #466148. Sections alternées #47754D (texte #FFFFFF). Cartes #F0F6F0. Boutons #001603 (texte #FFFFFF). Accent #008BC4 en petites touches (4 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## PHAR-05 · Vert sapin & Vert sauge II

*Fond profond · Douce* — Un fond vert sapin qui reste coloré, jamais noir : élégant, avec un vert sauge qui éclaire les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#003C33` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#7DAC81` | Vert sauge | 20 % | bandeaux, sections alternées, pied de page | `#003C33` |
| Texte | `#FFF4E7` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#ED8261` | Corail | 8 % | boutons d’action, une seule couleur pour tous | `#003C33` |
| Accent | `#FFAB92` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#003C33` |
| Surface | `#235047` | Vert bouteille | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B4AA9E` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond vert sapin partout, sections vert sauge pour les témoignages ou les prix. Le bouton corail est la seule zone claire et vive. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 11.4:1, bouton 4.7:1.

```css
:root {
  --fond: #003C33;
  --surface: #235047;
  --texte: #FFF4E7;
  --texte-doux: #B4AA9E;
  --section: #7DAC81;
  --sur-section: #003C33;
  --bouton: #ED8261;
  --sur-bouton: #003C33;
  --accent: #FFAB92;
  --sur-accent: #003C33;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHAR-05, sans autre couleur ni dégradé. Fond #003C33, texte #FFF4E7, texte secondaire #B4AA9E. Sections alternées #7DAC81 (texte #003C33). Cartes #235047. Boutons #ED8261 (texte #003C33). Accent #FFAB92 en petites touches (5 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## PHAR-06 · Pervenche & Vert nuit

*Fond coloré · Nature* — Le pervenche occupe l’espace comme une affiche ; le jaune soleil n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#5D8EB5` | Pervenche | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#0D2B13` | Vert nuit | 20 % | bandeaux, sections alternées, pied de page | `#FBF7E6` |
| Texte | `#000002` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#F1C753` | Jaune soleil | 7 % | boutons d’action, une seule couleur pour tous | `#000002` |
| Accent | `#F8C40D` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000002` |
| Surface | `#EBF6FF` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1A202D` | Charbon | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Le pervenche en fond du haut de page, puis alternez avec des sections vert nuit. Bouton jaune soleil, et le jaune soleil une seule fois par écran. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 13.0:1.

```css
:root {
  --fond: #5D8EB5;
  --surface: #EBF6FF;
  --texte: #000002;
  --texte-doux: #1A202D;
  --section: #0D2B13;
  --sur-section: #FBF7E6;
  --bouton: #F1C753;
  --sur-bouton: #000002;
  --accent: #F8C40D;
  --sur-accent: #000002;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHAR-06, sans autre couleur ni dégradé. Fond #5D8EB5, texte #000002, texte secondaire #1A202D. Sections alternées #0D2B13 (texte #FBF7E6). Cartes #EBF6FF. Boutons #F1C753 (texte #000002). Accent #F8C40D en petites touches (5 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## PHAR-07 · Vert d'eau & Eucalyptus II

*Fond teinté · Sobre* — Un fond vert d’eau, doux mais coloré, porte un texte olive nuit très lisible ; l’eucalyptus s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#B5E7DA` | Vert d'eau | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#6D9669` | Eucalyptus | 25 % | bandeaux, sections alternées, pied de page | `#0A1F08` |
| Texte | `#0A1F08` | Olive nuit | 13 % | titres et paragraphes |  |
| Bouton | `#0A1F08` | Olive nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FEF1E1` |
| Accent | `#008BCE` | Bleu azur | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0A1F08` |
| Surface | `#EFFBF7` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#465D43` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Gardez le vert d’eau comme fond général, une section sur deux en eucalyptus. Le bouton olive nuit doit être le seul élément de sa couleur. La sobriété vient de la retenue : un seul aplat eucalyptus par page suffit.

**Lisibilité vérifiée** : texte/fond 12.7:1, bouton 15.6:1.

```css
:root {
  --fond: #B5E7DA;
  --surface: #EFFBF7;
  --texte: #0A1F08;
  --texte-doux: #465D43;
  --section: #6D9669;
  --sur-section: #0A1F08;
  --bouton: #0A1F08;
  --sur-bouton: #FEF1E1;
  --accent: #008BCE;
  --sur-accent: #0A1F08;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHAR-07, sans autre couleur ni dégradé. Fond #B5E7DA, texte #0A1F08, texte secondaire #465D43. Sections alternées #6D9669 (texte #0A1F08). Cartes #EFFBF7. Boutons #0A1F08 (texte #FEF1E1). Accent #008BCE en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.

## PHAR-08 · Vert sapin & Vert sauge III

*Fond blanc · Douce · Hors des sentiers (audacieuse)* — Blanc pour lire, vert sauge pour marquer, abricot pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#85AD7F` | Vert sauge | 28 % | bandeaux, sections alternées, pied de page | `#0A1709` |
| Texte | `#0A1709` | Ébène | 12 % | titres et paragraphes |  |
| Bouton | `#00423B` | Vert sapin | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#FFB088` | Abricot | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#0A1709` |
| Surface | `#EFF6EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#51604F` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SERVICE) : titres **Familjen Grotesk** 700, texte **Familjen Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sauge en haut ou au milieu de page (et en pied de page). Bouton vert sapin, accent abricot sur les badges. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 18.4:1, bouton 11.4:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF6EE;
  --texte: #0A1709;
  --texte-doux: #51604F;
  --section: #85AD7F;
  --sur-section: #0A1709;
  --bouton: #00423B;
  --sur-bouton: #FFFFFF;
  --accent: #FFB088;
  --sur-accent: #0A1709;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHAR-08, sans autre couleur ni dégradé. Fond #FFFFFF, texte #0A1709, texte secondaire #51604F. Sections alternées #85AD7F (texte #0A1709). Cartes #EFF6EE. Boutons #00423B (texte #FFFFFF). Accent #FFB088 en petites touches (4 % de l’écran). Police Google Fonts : Familjen Grotesk (titres 700, texte 400).

## PHAR-09 · Vert bouteille & Eucalyptus

*Fond blanc · Sobre · Hors des sentiers (audacieuse)* — Le blanc laisse toute la place au eucalyptus : affirmé sans être bruyant, avec un bouton vert bouteille qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#489A9D` | Eucalyptus | 28 % | bandeaux, sections alternées, pied de page | `#051F20` |
| Texte | `#051F20` | Pétrole nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004749` | Vert bouteille | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#D33A31` | Rouge vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#EFF7F7` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4C6768` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo SOIN) : titres **Lexend** 600, texte **Lexend** 400. Lien : https://fonts.googleapis.com/css2?family=Lexend:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau eucalyptus en haut ou au milieu de page (et en pied de page). Bouton vert bouteille, accent rouge vif sur les badges. La sobriété vient de la retenue : un seul aplat eucalyptus par page suffit.

**Lisibilité vérifiée** : texte/fond 17.2:1, bouton 10.5:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EFF7F7;
  --texte: #051F20;
  --texte-doux: #4C6768;
  --section: #489A9D;
  --sur-section: #051F20;
  --bouton: #004749;
  --sur-bouton: #FFFFFF;
  --accent: #D33A31;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHAR-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #051F20, texte secondaire #4C6768. Sections alternées #489A9D (texte #051F20). Cartes #EFF7F7. Boutons #004749 (texte #FFFFFF). Accent #D33A31 en petites touches (4 % de l’écran). Police Google Fonts : Lexend (titres 600, texte 400).

## PHAR-10 · Vert sapin & Vert sauge IV

*Fond profond · Douce · Hors des sentiers (audacieuse)* — Le vert sapin profond crée une ambiance feutrée ; le sable du bouton ressort comme une lumière.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#003C38` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#8AC19B` | Vert sauge | 20 % | bandeaux, sections alternées, pied de page | `#003C38` |
| Texte | `#E8F7F5` | Ciel pâle | 12 % | titres et paragraphes |  |
| Bouton | `#D7CBB7` | Sable | 8 % | boutons d’action, une seule couleur pour tous | `#003C38` |
| Accent | `#D13813` | Rouge vif | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFDF8` |
| Surface | `#224F4B` | Vert bouteille | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A0AEAC` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo SEVE) : titres **Fraunces** 400, texte **Figtree** 400. Lien : https://fonts.googleapis.com/css2?family=Fraunces:wght@400&family=Figtree:wght@400;600&display=swap

**Comment faire** : Fond vert sapin partout, sections vert sauge pour les témoignages ou les prix. Le bouton sable est la seule zone claire et vive. Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d’espace.

**Lisibilité vérifiée** : texte/fond 11.2:1, bouton 7.7:1.

```css
:root {
  --fond: #003C38;
  --surface: #224F4B;
  --texte: #E8F7F5;
  --texte-doux: #A0AEAC;
  --section: #8AC19B;
  --sur-section: #003C38;
  --bouton: #D7CBB7;
  --sur-bouton: #003C38;
  --accent: #D13813;
  --sur-accent: #FFFDF8;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES PHAR-10, sans autre couleur ni dégradé. Fond #003C38, texte #E8F7F5, texte secondaire #A0AEAC. Sections alternées #8AC19B (texte #003C38). Cartes #224F4B. Boutons #D7CBB7 (texte #003C38). Accent #D13813 en petites touches (5 % de l’écran). Polices Google Fonts : titres Fraunces 400, texte Figtree 400.
