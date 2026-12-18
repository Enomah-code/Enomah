# Café & salon de thé (CAFE) · famille Restauration & alimentation

Idéal pour : cafés, coffee shops, salons de thé.

Duos de polices conseillés : TORREFACTION (Caprasimo + Rethink Sans), FOURNIL (Gloock + Karla), BRAISE (Young Serif + Work Sans).

## Les 10 palettes en bref

| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |
|---|---|---|---|---|
| CAFE-01 | Chocolat & Lin | Fond profond | Chaleureuse | `#572901` / `#FBE2C7` / `#66C55D` |
| CAFE-02 | Café & Cuivre | Fond blanc | Nature | `#FFFFFF` / `#AE6200` / `#623A00` |
| CAFE-03 | Ocre & Lin | Fond coloré | Premium | `#D38A49` / `#EBE1C5` / `#1D0B00` |
| CAFE-04 | Acajou & Chocolat | Fond blanc | Chaleureuse | `#FFFFFF` / `#4A2700` / `#7C3700` |
| CAFE-05 | Chocolat & Ocre | Fond profond | Nature | `#4A2600` / `#D68D3F` / `#FFC690` |
| CAFE-06 | Acajou & Caramel | Fond blanc | Premium | `#FFFFFF` / `#AF6D00` / `#7E3C00` |
| CAFE-07 | Abricot & Cacao | Fond coloré | Chaleureuse | `#FFB783` / `#422400` / `#00521C` |
| CAFE-08 | Menthe pâle & Sarcelle | Fond teinté | Chaleureuse · audacieuse | `#B8FCF4` / `#00766E` / `#783F00` |
| CAFE-09 | Bleu glacier & Vert jade III | Fond teinté | Chaleureuse · audacieuse | `#A7F1EE` / `#199694` / `#341801` |
| CAFE-10 | Cannelle & Bois de rose | Fond blanc | Premium · audacieuse | `#FFFFFF` / `#AA5456` / `#7B4500` |

## CAFE-01 · Chocolat & Lin

*Fond profond · Chaleureuse* — Le chocolat pose une atmosphère de soirée ; le texte crème reste confortable et le vert pomme signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#572901` | Chocolat | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#FBE2C7` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#572901` |
| Texte | `#F9EFE5` | Crème | 12 % | titres et paragraphes |  |
| Bouton | `#66C55D` | Vert pomme | 8 % | boutons d’action, une seule couleur pour tous | `#572901` |
| Accent | `#6DCF64` | Vert pomme | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#572901` |
| Surface | `#6C4122` | Châtaigne | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B2A9A0` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo TORREFACTION) : titres **Caprasimo** 400, texte **Rethink Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Caprasimo&family=Rethink+Sans:wght@400;600&display=swap

**Comment faire** : Fond chocolat partout, sections lin pour les témoignages ou les prix. Le bouton vert pomme est la seule zone claire et vive. Placez le lin derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 10.7:1, bouton 5.6:1.

```css
:root {
  --fond: #572901;
  --surface: #6C4122;
  --texte: #F9EFE5;
  --texte-doux: #B2A9A0;
  --section: #FBE2C7;
  --sur-section: #572901;
  --bouton: #66C55D;
  --sur-bouton: #572901;
  --accent: #6DCF64;
  --sur-accent: #572901;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CAFE-01, sans autre couleur ni dégradé. Fond #572901, texte #F9EFE5, texte secondaire #B2A9A0. Sections alternées #FBE2C7 (texte #572901). Cartes #6C4122. Boutons #66C55D (texte #572901). Accent #6DCF64 en petites touches (5 % de l’écran). Polices Google Fonts : titres Caprasimo 400, texte Rethink Sans 400.

## CAFE-02 · Café & Cuivre

*Fond blanc · Nature* — Un fond blanc net pour lire, et un grand aplat cuivre qui fait toute la personnalité de la page.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#AE6200` | Cuivre | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#2E1A07` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#623A00` | Café | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#6DD77A` | Vert pomme | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2E1A07` |
| Surface | `#FDF5EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#78604B` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo FOURNIL) : titres **Gloock** 400, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Gloock&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau cuivre en haut ou au milieu de page (et en pied de page). Bouton café, accent vert pomme sur les badges. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 16.6:1, bouton 9.9:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FDF5EE;
  --texte: #2E1A07;
  --texte-doux: #78604B;
  --section: #AE6200;
  --sur-section: #FFFFFF;
  --bouton: #623A00;
  --sur-bouton: #FFFFFF;
  --accent: #6DD77A;
  --sur-accent: #2E1A07;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CAFE-02, sans autre couleur ni dégradé. Fond #FFFFFF, texte #2E1A07, texte secondaire #78604B. Sections alternées #AE6200 (texte #FFFFFF). Cartes #FDF5EE. Boutons #623A00 (texte #FFFFFF). Accent #6DD77A en petites touches (4 % de l’écran). Polices Google Fonts : titres Gloock 400, texte Karla 400.

## CAFE-03 · Ocre & Lin

*Fond coloré · Premium* — Un grand aplat ocre : la marque est reconnaissable de loin. Le lin calme le jeu sur les sections de lecture.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#D38A49` | Ocre | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#EBE1C5` | Lin | 20 % | bandeaux, sections alternées, pied de page | `#1D0B00` |
| Texte | `#1D0B00` | Ébène | 13 % | titres et paragraphes |  |
| Bouton | `#1D0B00` | Ébène | 7 % | boutons d’action, une seule couleur pour tous | `#F9F4E7` |
| Accent | `#68A22F` | Vert gazon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#1D0B00` |
| Surface | `#FFF7F0` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#422D1C` | Chocolat | — | légendes, dates, textes secondaires |  |

**Polices** (duo BRAISE) : titres **Young Serif** 400, texte **Work Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@400;600&display=swap

**Comment faire** : L’ocre en fond du haut de page, puis alternez avec des sections lin. Bouton ébène, et le vert gazon une seule fois par écran. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 6.8:1, bouton 17.4:1.

```css
:root {
  --fond: #D38A49;
  --surface: #FFF7F0;
  --texte: #1D0B00;
  --texte-doux: #422D1C;
  --section: #EBE1C5;
  --sur-section: #1D0B00;
  --bouton: #1D0B00;
  --sur-bouton: #F9F4E7;
  --accent: #68A22F;
  --sur-accent: #1D0B00;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CAFE-03, sans autre couleur ni dégradé. Fond #D38A49, texte #1D0B00, texte secondaire #422D1C. Sections alternées #EBE1C5 (texte #1D0B00). Cartes #FFF7F0. Boutons #1D0B00 (texte #F9F4E7). Accent #68A22F en petites touches (5 % de l’écran). Polices Google Fonts : titres Young Serif 400, texte Work Sans 400.

## CAFE-04 · Acajou & Chocolat

*Fond blanc · Chaleureuse* — Blanc pour lire, chocolat pour marquer, rouge vif pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#4A2700` | Chocolat | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#1F1104` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#7C3700` | Acajou | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#CC3C27` | Rouge vif | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#FCF5EF` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6A5949` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo TORREFACTION) : titres **Caprasimo** 400, texte **Rethink Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Caprasimo&family=Rethink+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau chocolat en haut ou au milieu de page (et en pied de page). Bouton acajou, accent rouge vif sur les badges. Placez le chocolat derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 18.4:1, bouton 8.7:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FCF5EF;
  --texte: #1F1104;
  --texte-doux: #6A5949;
  --section: #4A2700;
  --sur-section: #FFFFFF;
  --bouton: #7C3700;
  --sur-bouton: #FFFFFF;
  --accent: #CC3C27;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CAFE-04, sans autre couleur ni dégradé. Fond #FFFFFF, texte #1F1104, texte secondaire #6A5949. Sections alternées #4A2700 (texte #FFFFFF). Cartes #FCF5EF. Boutons #7C3700 (texte #FFFFFF). Accent #CC3C27 en petites touches (4 % de l’écran). Polices Google Fonts : titres Caprasimo 400, texte Rethink Sans 400.

## CAFE-05 · Chocolat & Ocre

*Fond profond · Nature* — Le chocolat pose une atmosphère de soirée ; le texte nacre reste confortable et le vert gazon signe les détails.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#4A2600` | Chocolat | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#D68D3F` | Ocre | 20 % | bandeaux, sections alternées, pied de page | `#4A2600` |
| Texte | `#FDF3EA` | Nacre | 12 % | titres et paragraphes |  |
| Bouton | `#FFC690` | Pêche | 8 % | boutons d’action, une seule couleur pour tous | `#4A2600` |
| Accent | `#609C3A` | Vert gazon | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#15120F` |
| Surface | `#613F21` | Café | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#B2A9A0` | Grège | — | légendes, dates, textes secondaires |  |

**Polices** (duo FOURNIL) : titres **Gloock** 400, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Gloock&family=Karla:wght@400;600&display=swap

**Comment faire** : Fond chocolat partout, sections ocre pour les témoignages ou les prix. Le bouton pêche est la seule zone claire et vive. Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.

**Lisibilité vérifiée** : texte/fond 12.2:1, bouton 8.8:1.

```css
:root {
  --fond: #4A2600;
  --surface: #613F21;
  --texte: #FDF3EA;
  --texte-doux: #B2A9A0;
  --section: #D68D3F;
  --sur-section: #4A2600;
  --bouton: #FFC690;
  --sur-bouton: #4A2600;
  --accent: #609C3A;
  --sur-accent: #15120F;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CAFE-05, sans autre couleur ni dégradé. Fond #4A2600, texte #FDF3EA, texte secondaire #B2A9A0. Sections alternées #D68D3F (texte #4A2600). Cartes #613F21. Boutons #FFC690 (texte #4A2600). Accent #609C3A en petites touches (5 % de l’écran). Polices Google Fonts : titres Gloock 400, texte Karla 400.

## CAFE-06 · Acajou & Caramel

*Fond blanc · Premium* — Le blanc laisse toute la place au caramel : affirmé sans être bruyant, avec un bouton acajou qu’on ne rate pas.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#AF6D00` | Caramel | 28 % | bandeaux, sections alternées, pied de page | `#15120F` |
| Texte | `#211202` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#7E3C00` | Acajou | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#C7483E` | Brique | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#FFFFFF` |
| Surface | `#FAF4EE` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#6C5A46` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo TORREFACTION) : titres **Caprasimo** 400, texte **Rethink Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Caprasimo&family=Rethink+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau caramel en haut ou au milieu de page (et en pied de page). Bouton acajou, accent brique sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 18.2:1, bouton 8.3:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FAF4EE;
  --texte: #211202;
  --texte-doux: #6C5A46;
  --section: #AF6D00;
  --sur-section: #15120F;
  --bouton: #7E3C00;
  --sur-bouton: #FFFFFF;
  --accent: #C7483E;
  --sur-accent: #FFFFFF;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CAFE-06, sans autre couleur ni dégradé. Fond #FFFFFF, texte #211202, texte secondaire #6C5A46. Sections alternées #AF6D00 (texte #15120F). Cartes #FAF4EE. Boutons #7E3C00 (texte #FFFFFF). Accent #C7483E en petites touches (4 % de l’écran). Polices Google Fonts : titres Caprasimo 400, texte Rethink Sans 400.

## CAFE-07 · Abricot & Cacao

*Fond coloré · Chaleureuse* — L’abricot en plein écran fait toute l’identité ; le brun nuit donne la force du texte et le cacao structure les sections.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFB783` | Abricot | 55 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#422400` | Cacao | 20 % | bandeaux, sections alternées, pied de page | `#FFF3EC` |
| Texte | `#211305` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#00521C` | Vert forêt | 7 % | boutons d’action, une seule couleur pour tous | `#FFF3EC` |
| Accent | `#43A056` | Vert prairie | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#211305` |
| Surface | `#FFF6F0` | Ivoire | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#5B4B3A` | Café | — | légendes, dates, textes secondaires |  |

**Polices** (duo BRAISE) : titres **Young Serif** 400, texte **Work Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@400;600&display=swap

**Comment faire** : L’abricot en fond du haut de page, puis alternez avec des sections cacao. Bouton vert forêt, et le vert prairie une seule fois par écran. Placez le cacao derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 10.6:1, bouton 8.7:1.

```css
:root {
  --fond: #FFB783;
  --surface: #FFF6F0;
  --texte: #211305;
  --texte-doux: #5B4B3A;
  --section: #422400;
  --sur-section: #FFF3EC;
  --bouton: #00521C;
  --sur-bouton: #FFF3EC;
  --accent: #43A056;
  --sur-accent: #211305;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CAFE-07, sans autre couleur ni dégradé. Fond #FFB783, texte #211305, texte secondaire #5B4B3A. Sections alternées #422400 (texte #FFF3EC). Cartes #FFF6F0. Boutons #00521C (texte #FFF3EC). Accent #43A056 en petites touches (5 % de l’écran). Polices Google Fonts : titres Young Serif 400, texte Work Sans 400.

## CAFE-08 · Menthe pâle & Sarcelle

*Fond teinté · Chaleureuse · Hors des sentiers (audacieuse)* — Un fond menthe pâle, doux mais coloré, porte un texte brun nuit très lisible ; le sarcelle s’invite en grands aplats de section.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#B8FCF4` | Menthe pâle | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#00766E` | Sarcelle | 25 % | bandeaux, sections alternées, pied de page | `#F5F0E3` |
| Texte | `#2E1806` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#783F00` | Châtaigne | 7 % | boutons d’action, une seule couleur pour tous | `#F5F0E3` |
| Accent | `#FFBE7B` | Abricot | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#2E1806` |
| Surface | `#EBFCF9` | Porcelaine | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#735845` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo FOURNIL) : titres **Gloock** 400, texte **Karla** 400. Lien : https://fonts.googleapis.com/css2?family=Gloock&family=Karla:wght@400;600&display=swap

**Comment faire** : Gardez le menthe pâle comme fond général, une section sur deux en sarcelle. Le bouton châtaigne doit être le seul élément de sa couleur. Placez le sarcelle derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 14.6:1, bouton 7.4:1.

```css
:root {
  --fond: #B8FCF4;
  --surface: #EBFCF9;
  --texte: #2E1806;
  --texte-doux: #735845;
  --section: #00766E;
  --sur-section: #F5F0E3;
  --bouton: #783F00;
  --sur-bouton: #F5F0E3;
  --accent: #FFBE7B;
  --sur-accent: #2E1806;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CAFE-08, sans autre couleur ni dégradé. Fond #B8FCF4, texte #2E1806, texte secondaire #735845. Sections alternées #00766E (texte #F5F0E3). Cartes #EBFCF9. Boutons #783F00 (texte #F5F0E3). Accent #FFBE7B en petites touches (5 % de l’écran). Polices Google Fonts : titres Gloock 400, texte Karla 400.

## CAFE-09 · Bleu glacier & Vert jade III

*Fond teinté · Chaleureuse · Hors des sentiers (audacieuse)* — Fond bleu glacier pour la lecture, aplats vert jade pour les moments forts, jaune soleil pour le détail qui fait sourire.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#A7F1EE` | Bleu glacier | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#199694` | Vert jade | 25 % | bandeaux, sections alternées, pied de page | `#341801` |
| Texte | `#341801` | Brun nuit | 13 % | titres et paragraphes |  |
| Bouton | `#341801` | Brun nuit | 7 % | boutons d’action, une seule couleur pour tous | `#FBEFE3` |
| Accent | `#FFC26D` | Jaune soleil | 5 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#341801` |
| Surface | `#E8F9F8` | Ciel pâle | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#76553C` | Tabac | — | légendes, dates, textes secondaires |  |

**Polices** (duo TORREFACTION) : titres **Caprasimo** 400, texte **Rethink Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Caprasimo&family=Rethink+Sans:wght@400;600&display=swap

**Comment faire** : Gardez le bleu glacier comme fond général, une section sur deux en vert jade. Le bouton brun nuit doit être le seul élément de sa couleur. Placez le vert jade derrière les témoignages et les photos de personnes : la page devient plus humaine.

**Lisibilité vérifiée** : texte/fond 12.9:1, bouton 14.5:1.

```css
:root {
  --fond: #A7F1EE;
  --surface: #E8F9F8;
  --texte: #341801;
  --texte-doux: #76553C;
  --section: #199694;
  --sur-section: #341801;
  --bouton: #341801;
  --sur-bouton: #FBEFE3;
  --accent: #FFC26D;
  --sur-accent: #341801;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CAFE-09, sans autre couleur ni dégradé. Fond #A7F1EE, texte #341801, texte secondaire #76553C. Sections alternées #199694 (texte #341801). Cartes #E8F9F8. Boutons #341801 (texte #FBEFE3). Accent #FFC26D en petites touches (5 % de l’écran). Polices Google Fonts : titres Caprasimo 400, texte Rethink Sans 400.

## CAFE-10 · Cannelle & Bois de rose

*Fond blanc · Premium · Hors des sentiers (audacieuse)* — Blanc pour lire, bois de rose pour marquer, jaune soleil pour le détail : un équilibre classique, jamais fade.

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
| Fond | `#FFFFFF` | Blanc | 50 % | arrière-plan de la page (environ la moitié de l’écran) |  |
| Section | `#AA5456` | Bois de rose | 28 % | bandeaux, sections alternées, pied de page | `#FFFFFF` |
| Texte | `#271717` | Brun nuit | 12 % | titres et paragraphes |  |
| Bouton | `#7B4500` | Cannelle | 6 % | boutons d’action, une seule couleur pour tous | `#FFFFFF` |
| Accent | `#E4BC2A` | Jaune soleil | 4 % | petite touche : badge, prix, état actif (1 ou 2 fois par écran) | `#271717` |
| Surface | `#FDF4F3` | Nacre | — | fond des cartes et des champs de formulaire |  |
| Texte doux | `#715D5C` | Moka | — | légendes, dates, textes secondaires |  |

**Polices** (duo BRAISE) : titres **Young Serif** 400, texte **Work Sans** 400. Lien : https://fonts.googleapis.com/css2?family=Young+Serif&family=Work+Sans:wght@400;600&display=swap

**Comment faire** : Fond blanc pour le texte, un grand bandeau bois de rose en haut ou au milieu de page (et en pied de page). Bouton cannelle, accent jaune soleil sur les badges. Laissez beaucoup d’espace et de grands titres en graisse normale : le luxe, c’est la place.

**Lisibilité vérifiée** : texte/fond 17.2:1, bouton 7.8:1.

```css
:root {
  --fond: #FFFFFF;
  --surface: #FDF4F3;
  --texte: #271717;
  --texte-doux: #715D5C;
  --section: #AA5456;
  --sur-section: #FFFFFF;
  --bouton: #7B4500;
  --sur-bouton: #FFFFFF;
  --accent: #E4BC2A;
  --sur-accent: #271717;
}
```

**Prompt prêt à coller** : Applique à mon site la palette NUANCES CAFE-10, sans autre couleur ni dégradé. Fond #FFFFFF, texte #271717, texte secondaire #715D5C. Sections alternées #AA5456 (texte #FFFFFF). Cartes #FDF4F3. Boutons #7B4500 (texte #FFFFFF). Accent #E4BC2A en petites touches (4 % de l’écran). Polices Google Fonts : titres Young Serif 400, texte Work Sans 400.
