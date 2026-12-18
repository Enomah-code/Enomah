# Start-up & SaaS (SAAS) · famille Tech & numérique

Idéal pour : logiciels, applications, plateformes en ligne.

Duos de polices conseillés : LEDGER (Space Grotesk + Space Grotesk), STUDIO (Chivo + Chivo Mono), QUOTIDIEN (Schibsted Grotesk + Schibsted Grotesk).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| SAAS-01 | Bleu glacier & Bleu azur | Fond teinté | Tech | `#D1EAFF` / `#0084CA` / `#004A74` |
| SAAS-02 | Vert jade & Bleu pâle | Fond coloré | Audacieuse | `#3F9B7B` / `#DDEDFF` / `#000804` |
| SAAS-03 | Vert sapin & Sable | Fond profond | Minimaliste | `#063D23` / `#E6D2BE` / `#EEC95D` |
| SAAS-04 | Vert palmier & Pervenche | Fond blanc | Sobre | `#FFFFFF` / `#5788C4` / `#1A5D19` |
| SAAS-05 | Bleu indigo & Vert émeraude | Fond blanc | Tech | `#FFFFFF` / `#00815D` / `#004278` |
| SAAS-06 | Vert nuit & Vert sapin | Fond blanc | Audacieuse | `#FFFFFF` / `#004121` / `#001E0C` |
| SAAS-07 | Bleu glacier & Vert jade | Fond teinté | Minimaliste | `#CEE0FA` / `#439664` / `#00391C` |
| SAAS-08 | Eucalyptus & Rose pâle | Fond coloré | Sobre · audacieuse | `#439599` / `#F8D6D0` / `#F8D6D0` |
| SAAS-09 | Olive nuit & Vert palmier | Fond blanc | Sobre · audacieuse | `#FFFFFF` / `#327425` / `#071D04` |
| SAAS-10 | Vert nuit & Rouille | Fond profond | Audacieuse · audacieuse | `#002A13` / `#983A3A` / `#FFCAA7` |

## SAAS-01 · Bleu glacier & Bleu azur

*Fond teinté · Tech* — Un fond bleu glacier, doux mais coloré, porte un texte bleu abysse très lisible ; le bleu azur s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#D1EAFF` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#0084CA` | Bleu azur | 25 % | bandeaux, sections alternées, pied de page | `#07141E` |
| Texte | `#07141E` | Bleu abysse | 13 % | titres et paragraphes |  |
| Bouton | `#004A74` | Bleu indigo | 7 % | boutons d’action, une seule couleur pour tous | `#F8F0E0` |
| Accent | `#FF8D6B` | Saumon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#07141E` |
| Surface | `#F3F9FE` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#465662` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en bleu azur. Le bouton bleu indigo doit être le seul élément de sa couleur. Utilisez le saumon pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 15.0:1, bouton 8.3:1.

```css
:root {
  --fond: #D1EAFF;
  --surface: #F3F9FE;
  --texte: #07141E;
  --texte-doux: #465662;
  --section: #0084CA;
  --sur-section: #07141E;
  --bouton: #004A74;
  --sur-bouton: #F8F0E0;
  --accent: #FF8D6B;
  --sur-accent: #07141E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SAAS-01, sans autre couleur ni dégradé. Fond #D1EAFF, texte #07141E, texte secondaire #465662. Sections alternées #0084CA (texte #07141E). Cartes #F3F9FE. Boutons #004A74 (texte #F8F0E0). Accent #FF8D6B en petites touches (5 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## SAAS-02 · Vert jade & Bleu pâle

*Fond coloré · Audacieuse* — Le vert jade occupe l’espace comme une affiche ; le jaune soleil n’apparaît qu’en petites touches pour attirer l’œil.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#3F9B7B` | Vert jade | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#DDEDFF` | Bleu pâle | 20 % | bandeaux, sections alternées, pied de page | `#000804` |
| Texte | `#000804` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#000804` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#FCF0E4` |
| Accent | `#EABD00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000804` |
| Surface | `#E9F9F2` | Menthe pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#15251E` | Vert nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Le vert jade en fond du haut de page, puis alternez avec des sections bleu pâle. Bouton ébène, et le jaune soleil une seule fois par écran. Osez le titre géant en haut de page et un seul bouton ébène par écran.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 18.1:1.

```css
:root {
  --fond: #3F9B7B;
  --surface: #E9F9F2;
  --texte: #000804;
  --texte-doux: #15251E;
  --section: #DDEDFF;
  --sur-section: #000804;
  --bouton: #000804;
  --sur-bouton: #FCF0E4;
  --accent: #EABD00;
  --sur-accent: #000804;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SAAS-02, sans autre couleur ni dégradé. Fond #3F9B7B, texte #000804, texte secondaire #15251E. Sections alternées #DDEDFF (texte #000804). Cartes #E9F9F2. Boutons #000804 (texte #FCF0E4). Accent #EABD00 en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## SAAS-03 · Vert sapin & Sable

*Fond profond · Minimaliste* — Le vert sapin pose une atmosphère de soirée ; le texte porcelaine reste confortable et le jaune soleil signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#063D23` | Vert sapin | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#E6D2BE` | Sable | 20 % | bandeaux, sections alternées, pied de page | `#063D23` |
| Texte | `#EDF9F1` | Porcelaine | 12 % | titres et paragraphes |  |
| Bouton | `#EEC95D` | Jaune soleil | 8 % | boutons d’action, une seule couleur pour tous | `#063D23` |
| Accent | `#EDBD00` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#063D23` |
| Surface | `#265138` | Vert forêt | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#A4AFA7` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond vert sapin partout, sections sable pour les témoignages ou les prix. Le bouton jaune soleil est la seule zone claire et vive. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 11.4:1, bouton 7.7:1.

```css
:root {
  --fond: #063D23;
  --surface: #265138;
  --texte: #EDF9F1;
  --texte-doux: #A4AFA7;
  --section: #E6D2BE;
  --sur-section: #063D23;
  --bouton: #EEC95D;
  --sur-bouton: #063D23;
  --accent: #EDBD00;
  --sur-accent: #063D23;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SAAS-03, sans autre couleur ni dégradé. Fond #063D23, texte #EDF9F1, texte secondaire #A4AFA7. Sections alternées #E6D2BE (texte #063D23). Cartes #265138. Boutons #EEC95D (texte #063D23). Accent #EDBD00 en petites touches (5 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).

## SAAS-04 · Vert palmier & Pervenche

*Fond blanc · Sobre* — Blanc pour lire, pervenche pour marquer, rouge vif pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#5788C4` | Pervenche | 28 % | bandeaux, sections alternées, pied de page | `#071D36` |
| Texte | `#071D36` | Bleu nuit | 12 % | titres et paragraphes |  |
| Bouton | `#1A5D19` | Vert palmier | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#CD4535` | Rouge vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#F1F5FB` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4C6583` | Bleu ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau pervenche en haut ou au milieu de page (et en pied de page). Bouton vert palmier, accent rouge vif sur les badges. La sobriété vient de la retenue : un seul aplat pervenche par page suffit.

**Lisibilité vérifiée** : texte/fond 17.0:1, bouton 8.0:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F1F5FB;
  --texte: #071D36;
  --texte-doux: #4C6583;
  --section: #5788C4;
  --sur-section: #071D36;
  --bouton: #1A5D19;
  --sur-bouton: #FFFFFF;
  --accent: #CD4535;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SAAS-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #071D36, texte secondaire #4C6583. Sections alternées #5788C4 (texte #071D36). Cartes #F1F5FB. Boutons #1A5D19 (texte #FFFFFF). Accent #CD4535 en petites touches (4 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## SAAS-05 · Bleu indigo & Vert émeraude

*Fond blanc · Tech* — Le blanc laisse toute la place au vert émeraude : affirmé sans être bruyant, avec un bouton bleu indigo qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00815D` | Vert émeraude | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#051A12` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#004278` | Bleu indigo | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#CBA800` | Moutarde | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#051A12` |
| Surface | `#EDF6F2` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4C6359` | Gris ardoise | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert émeraude en haut ou au milieu de page (et en pied de page). Bouton bleu indigo, accent moutarde sur les badges. Utilisez le moutarde pour les graphiques, liens et états actifs, jamais en grand aplat.

**Lisibilité vérifiée** : texte/fond 18.1:1, bouton 10.2:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EDF6F2;
  --texte: #051A12;
  --texte-doux: #4C6359;
  --section: #00815D;
  --sur-section: #FFFFFF;
  --bouton: #004278;
  --sur-bouton: #FFFFFF;
  --accent: #CBA800;
  --sur-accent: #051A12;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SAAS-05, sans autre couleur ni dégradé. Fond #FFFFFF, texte #051A12, texte secondaire #4C6359. Sections alternées #00815D (texte #FFFFFF). Cartes #EDF6F2. Boutons #004278 (texte #FFFFFF). Accent #CBA800 en petites touches (4 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## SAAS-06 · Vert nuit & Vert sapin

*Fond blanc · Audacieuse* — Un fond blanc net pour lire, et un grand aplat vert sapin qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#004121` | Vert sapin | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#001E0C` | Vert nuit | 12 % | titres et paragraphes |  |
| Bouton | `#001E0C` | Vert nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#EAC314` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#001E0C` |
| Surface | `#EDF7F0` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#476852` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert sapin en haut ou au milieu de page (et en pied de page). Bouton vert nuit, accent jaune soleil sur les badges. Osez le titre géant en haut de page et un seul bouton vert nuit par écran.

**Lisibilité vérifiée** : texte/fond 17.6:1, bouton 17.6:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #EDF7F0;
  --texte: #001E0C;
  --texte-doux: #476852;
  --section: #004121;
  --sur-section: #FFFFFF;
  --bouton: #001E0C;
  --sur-bouton: #FFFFFF;
  --accent: #EAC314;
  --sur-accent: #001E0C;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SAAS-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #001E0C, texte secondaire #476852. Sections alternées #004121 (texte #FFFFFF). Cartes #EDF7F0. Boutons #001E0C (texte #FFFFFF). Accent #EAC314 en petites touches (4 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## SAAS-07 · Bleu glacier & Vert jade

*Fond teinté · Minimaliste* — Le bleu glacier donne à la page une douceur colorée : elle respire, et le vert jade donne du rythme.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#CEE0FA` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#439664` | Vert jade | 25 % | bandeaux, sections alternées, pied de page | `#061C0E` |
| Texte | `#061C0E` | Vert nuit | 13 % | titres et paragraphes |  |
| Bouton | `#00391C` | Vert sapin | 7 % | boutons d’action, une seule couleur pour tous | `#EBF6EE` |
| Accent | `#F7C000` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#061C0E` |
| Surface | `#F1F5FC` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#445B4A` | Bleu pétrole | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en vert jade. Le bouton vert sapin doit être le seul élément de sa couleur. Une seule couleur vive suffit : le jaune soleil devient la signature de la marque.

**Lisibilité vérifiée** : texte/fond 13.3:1, bouton 11.8:1.

```css
:root {
  --fond: #CEE0FA;
  --surface: #F1F5FC;
  --texte: #061C0E;
  --texte-doux: #445B4A;
  --section: #439664;
  --sur-section: #061C0E;
  --bouton: #00391C;
  --sur-bouton: #EBF6EE;
  --accent: #F7C000;
  --sur-accent: #061C0E;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SAAS-07, sans autre couleur ni dégradé. Fond #CEE0FA, texte #061C0E, texte secondaire #445B4A. Sections alternées #439664 (texte #061C0E). Cartes #F1F5FC. Boutons #00391C (texte #EBF6EE). Accent #F7C000 en petites touches (5 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).

## SAAS-08 · Eucalyptus & Rose pâle

*Fond coloré · Sobre · Hors des sentiers (audacieuse)* — Un grand aplat eucalyptus : la marque est reconnaissable de loin. Le rose pâle calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#439599` | Eucalyptus | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#F8D6D0` | Rose pâle | 20 % | bandeaux, sections alternées, pied de page | `#000000` |
| Texte | `#000000` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#F8D6D0` | Rose pâle | 7 % | boutons d’action, une seule couleur pour tous | `#000000` |
| Accent | `#E0C400` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#000000` |
| Surface | `#E9FCFD` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#1A1A1A` | Brun nuit | — | légendes, dates, textes secondaires |  |

**Polices** (duo STUDIO) : titres **Chivo** 900, texte **Chivo Mono** 400. Lien : https://fonts.googleapis.com/css2?family=Chivo:wght@900&family=Chivo+Mono:wght@400;600&display=swap

**Comment faire** : L’eucalyptus en fond du haut de page, puis alternez avec des sections rose pâle. Bouton rose pâle, et le jaune soleil une seule fois par écran. La sobriété vient de la retenue : un seul aplat rose pâle par page suffit.

**Lisibilité vérifiée** : texte/fond 6.0:1, bouton 15.5:1.

```css
:root {
  --fond: #439599;
  --surface: #E9FCFD;
  --texte: #000000;
  --texte-doux: #1A1A1A;
  --section: #F8D6D0;
  --sur-section: #000000;
  --bouton: #F8D6D0;
  --sur-bouton: #000000;
  --accent: #E0C400;
  --sur-accent: #000000;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SAAS-08, sans autre couleur ni dégradé. Fond #439599, texte #000000, texte secondaire #1A1A1A. Sections alternées #F8D6D0 (texte #000000). Cartes #E9FCFD. Boutons #F8D6D0 (texte #000000). Accent #E0C400 en petites touches (5 % de l’écran). Polices Google Fonts : titres Chivo 900, texte Chivo Mono 400.

## SAAS-09 · Olive nuit & Vert palmier

*Fond blanc · Sobre · Hors des sentiers (audacieuse)* — Un fond blanc net pour lire, et un grand aplat vert palmier qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#327425` | Vert palmier | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#071D04` | Olive nuit | 12 % | titres et paragraphes |  |
| Bouton | `#071D04` | Olive nuit | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#C55392` | Fuchsia | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#F2F9F0` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#4E6749` | Vert palmier | — | légendes, dates, textes secondaires |  |

**Polices** (duo LEDGER) : titres **Space Grotesk** 700, texte **Space Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=IBM+Plex+Mono:wght@500&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau vert palmier en haut ou au milieu de page (et en pied de page). Bouton olive nuit, accent fuchsia sur les badges. La sobriété vient de la retenue : un seul aplat vert palmier par page suffit.

**Lisibilité vérifiée** : texte/fond 17.7:1, bouton 17.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #F2F9F0;
  --texte: #071D04;
  --texte-doux: #4E6749;
  --section: #327425;
  --sur-section: #FFFFFF;
  --bouton: #071D04;
  --sur-bouton: #FFFFFF;
  --accent: #C55392;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SAAS-09, sans autre couleur ni dégradé. Fond #FFFFFF, texte #071D04, texte secondaire #4E6749. Sections alternées #327425 (texte #FFFFFF). Cartes #F2F9F0. Boutons #071D04 (texte #FFFFFF). Accent #C55392 en petites touches (4 % de l’écran). Police Google Fonts : Space Grotesk (titres 700, texte 400).

## SAAS-10 · Vert nuit & Rouille

*Fond profond · Audacieuse · Hors des sentiers (audacieuse)* — Le vert nuit pose une atmosphère de soirée ; le texte crème reste confortable et l’abricot signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#002A13` | Vert nuit | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#983A3A` | Rouille | 20 % | bandeaux, sections alternées, pied de page | `#FAEEE3` |
| Texte | `#FAEEE3` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#FFCAA7` | Pêche | 8 % | boutons d’action, une seule couleur pour tous | `#002A13` |
| Accent | `#FFBC8E` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#002A13` |
| Surface | `#1B3D28` | Vert sapin | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#AA9F95` | Gris galet | — | légendes, dates, textes secondaires |  |

**Polices** (duo QUOTIDIEN) : titres **Schibsted Grotesk** 700, texte **Schibsted Grotesk** 400. Lien : https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap

**Comment faire** : Fond vert nuit partout, sections rouille pour les témoignages ou les prix. Le bouton pêche est la seule zone claire et vive. Osez le titre géant en haut de page et un seul bouton pêche par écran.

**Lisibilité vérifiée** : texte/fond 13.7:1, bouton 10.6:1.

```css
:root {
  --fond: #002A13;
  --surface: #1B3D28;
  --texte: #FAEEE3;
  --texte-doux: #AA9F95;
  --section: #983A3A;
  --sur-section: #FAEEE3;
  --bouton: #FFCAA7;
  --sur-bouton: #002A13;
  --accent: #FFBC8E;
  --sur-accent: #002A13;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES SAAS-10, sans autre couleur ni dégradé. Fond #002A13, texte #FAEEE3, texte secondaire #AA9F95. Sections alternées #983A3A (texte #FAEEE3). Cartes #1B3D28. Boutons #FFCAA7 (texte #002A13). Accent #FFBC8E en petites touches (5 % de l’écran). Police Google Fonts : Schibsted Grotesk (titres 700, texte 400).
