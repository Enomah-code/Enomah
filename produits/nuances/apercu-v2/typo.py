# -*- coding: utf-8 -*-
"""Typographie NUANCES : un duo de polices pensé pour chaque palette.

Règles (anti « site IA ») appliquées partout :
  1. Deux familles au maximum, chacune avec un rôle fixe (titres / texte).
  2. Pas de mot « mis en valeur » dans un titre (italique, couleur, surlignage, soulignement décoratif).
  3. Le contraste vient de la taille, pas d'un empilement de graisses.
  4. Jamais le duo réflexe Playfair Display + Inter, ni Poppins / Montserrat partout.
  5. Toutes les polices proposées sont gratuites (Google Fonts) et lisibles en français (accents, œ, « »).
"""

# titre = (nom css local, nom Google Fonts, graisse)  texte = (nom css local, nom Google Fonts, graisse)
TYPO = {
 "BTPC": dict(titre=("archivo-black", "Archivo Black", 400), texte=("archivo", "Archivo", 400),
   caractere="Massive, carrée, sans fioriture",
   pourquoi="Archivo est née pour les gros titres de presse : des lettres larges et lourdes qui « tiennent debout » comme un mur porteur. "
            "La version Black pour les titres, la version normale pour le texte : c'est une seule famille, donc tout s'emboîte sans effort.",
   reglages="Titres 64–96 px · interlignage 0,95 · approche −2 % · texte 17 px / 1,5",
   alts=[("Anton", "Barlow", "Barlow s'inspire des panneaux routiers : parfait pour la voirie et les travaux publics."),
         ("Big Shoulders Display", "IBM Plex Sans", "Plus industriel, idéal pour le génie civil et la métallerie.")],
   eviter="Montserrat en gras partout : c'est la police de la majorité des sites BTP générés automatiquement. On ne vous distingue plus."),
 "REST": dict(titre=("young-serif", "Young Serif", 400), texte=("work-sans", "Work Sans", 400),
   caractere="Gourmande, ronde, un peu rétro",
   pourquoi="Young Serif a des empattements dodus, comme une enseigne peinte à la main au-dessus d'un maquis : ça donne faim et ça met en confiance. "
            "Work Sans, simple et chaleureuse, se lit bien sur un menu, même sur un petit téléphone.",
   reglages="Titres 60–88 px · interlignage 1,0 · approche −1 % · prix en chiffres tabulaires",
   alts=[("Fraunces", "Karla", "Plus « bistrot chic » : pour un restaurant gastronomique."),
         ("Shrikhand", "DM Sans", "Très festif, pour un fast-food, un glacier ou un food truck.")],
   eviter="Playfair Display + Inter : le duo « restaurant chic » que proposent toutes les IA. Froid, vu partout."),
 "COMP": dict(titre=("instrument-serif", "Instrument Serif", 400), texte=("instrument-sans", "Instrument Sans", 400),
   caractere="Précise, posée, éditoriale",
   pourquoi="Un cabinet comptable doit inspirer la rigueur sans être austère. Instrument Serif, fine et élégante, donne un ton de revue financière ; "
            "Instrument Sans, sa jumelle, garde les chiffres nets. Une famille dessinée pour aller ensemble : zéro faute de goût possible.",
   reglages="Titres 72–110 px en graisse normale · interlignage 0,95 · chiffres tabulaires dans les tableaux",
   alts=[("Newsreader", "Public Sans", "Public Sans a été créée pour les services publics : idéale pour l'administratif."),
         ("IBM Plex Serif", "IBM Plex Sans", "Une seule superfamille, très rassurante pour l'audit et la banque.")],
   eviter="Poppins en gras : ses chiffres ronds font « appli grand public », pas « expert à qui je confie mes comptes »."),
 "SPAA": dict(titre=("fraunces", "Fraunces", 400), texte=("figtree", "Figtree", 400),
   caractere="Douce, organique, soignée",
   pourquoi="Fraunces a des courbes souples, presque végétales : elle évoque le soin et le naturel sans tomber dans le « luxe » glacé. "
            "Figtree est claire et aérée, elle laisse respirer la page, comme on respire dans un spa.",
   reglages="Titres 64–96 px en graisse 400 · interlignage 1,0 · beaucoup d'espace entre les blocs",
   alts=[("Newsreader", "Karla", "Plus littéraire, pour un institut haut de gamme."),
         ("Gilda Display", "Mulish", "Plus délicat, pour l'onglerie et la cosmétique.")],
   eviter="Les polices manuscrites (Great Vibes…) et Playfair en italique : c'est le « salon de beauté IA » qu'on voit partout."),
 "WAXA": dict(titre=("syne", "Syne", 800), texte=("epilogue", "Epilogue", 400),
   caractere="Affirmée, graphique, mode",
   pourquoi="Syne en graisse 800 a des lettres larges et un peu insolentes : elle a l'allure d'une affiche de défilé. "
            "Epilogue, sobre et géométrique, laisse la place aux tissus et aux photos.",
   reglages="Titres 70–120 px · interlignage 0,9 · approche −3 % · noms de produits en capitales espacées",
   alts=[("Dela Gothic One", "Manrope", "Plus brut, pour du streetwear."),
         ("Bricolage Grotesque", "Bricolage Grotesque", "Une seule famille, plus artisanale, pour l'atelier de couture.")],
   eviter="Les polices « style africain » avec faux motifs tribaux : caricatural. La fierté passe par les couleurs et les photos, pas par une police pastiche."),
 "FINT": dict(titre=("space-grotesk", "Space Grotesk", 700), texte=("ibm-plex-mono", "IBM Plex Mono", 400), role_texte="Chiffres & montants", site_texte="space-grotesk",
   caractere="Technique, nette, chiffrée",
   pourquoi="Space Grotesk a des détails d'ingénieur (le « a », le « G ») sans être froide : elle porte les titres et l'interface. "
            "IBM Plex Mono affiche les montants et les numéros de transaction : chaque chiffre a la même largeur, les colonnes s'alignent, on a confiance.",
   reglages="Titres 56–84 px · montants en Plex Mono 500 · jamais plus de 2 tailles par écran d'appli",
   alts=[("Sora", "JetBrains Mono", "Plus arrondi, pour une néobanque grand public."),
         ("Schibsted Grotesk", "Spline Sans Mono", "Plus « média », pour une appli d'épargne ou d'investissement.")],
   eviter="Inter + titre en dégradé violet : la signature exacte des sites « startup générée par IA »."),
 "ECOL": dict(titre=("bricolage-grotesque", "Bricolage Grotesque", 800), texte=("bricolage-grotesque", "Bricolage Grotesque", 500),
   caractere="Joyeuse, ronde, lisible",
   pourquoi="Une seule famille, deux graisses : c'est le choix le plus sûr pour rester cohérent. Bricolage Grotesque a un côté fait main "
            "(on dirait des lettres découpées) qui parle aux enfants, tout en restant sérieuse pour les parents qui paient la scolarité.",
   reglages="Titres 64–96 px en 800 · texte 18 px en 500 · interlignage 1,55 pour les parents qui lisent sur téléphone",
   alts=[("Fredoka", "Atkinson Hyperlegible", "Atkinson a été conçue pour les malvoyants : idéale pour l'école primaire."),
         ("Baloo 2", "Nunito", "Plus tendre, pour la crèche et la maternelle.")],
   eviter="Comic Sans et les polices « craie / tableau noir » : elles font amateur aux yeux des parents."),
 "JURI": dict(titre=("dm-serif-display", "DM Serif Display", 400), texte=("libre-franklin", "Libre Franklin", 400),
   caractere="Autoritaire, classique, sobre",
   pourquoi="DM Serif Display a le contraste des grands titres de journaux : autorité immédiate. "
            "Libre Franklin reprend la Franklin Gothic des institutions américaines : neutre, sérieuse, très lisible sur les longs textes juridiques.",
   reglages="Titres 60–90 px · interlignage 1,0 · texte 17 px / 1,6 · largeur de ligne 65 caractères maximum",
   alts=[("Libre Caslon Display", "Source Sans 3", "Plus traditionnel, pour un office notarial."),
         ("Newsreader", "Newsreader", "Une seule famille, très éditoriale, pour un cabinet qui publie des articles.")],
   eviter="Cinzel en capitales dorées : le look « cabinet d'avocat IA », pompeux et daté."),
 "ARCH": dict(titre=("darker-grotesque", "Darker Grotesque", 900), texte=("hanken-grotesk", "Hanken Grotesk", 400),
   caractere="Élancée, structurée, moderne",
   pourquoi="Darker Grotesque en graisse 900 est haute et serrée, comme une façade : elle donne de la verticalité aux titres. "
            "Hanken Grotesk, calme et géométrique, accompagne les descriptifs de projets sans voler la vedette aux images.",
   reglages="Titres 72–120 px · interlignage 0,9 · légendes de plans en capitales espacées +8 %",
   alts=[("Archivo Narrow", "IBM Plex Mono", "Plex Mono pour les annotations, comme sur un plan."),
         ("Syne", "Hanken Grotesk", "Plus expérimental, pour un studio de design d'intérieur.")],
   eviter="Helvetica ultra-fine en blanc sur photo grise : c'est ce que font tous les modèles de sites d'architecture."),
 "MUSI": dict(titre=("unbounded", "Unbounded", 800), texte=("space-mono", "Space Mono", 400),
   caractere="Explosive, large, affiche",
   pourquoi="Unbounded est extra-large : un seul mot remplit l'écran, comme sur une affiche de concert. "
            "Space Mono donne les dates, les heures et les noms d'artistes façon billet ou programme imprimé.",
   reglages="Titres 80–160 px · interlignage 0,9 · line-up en Space Mono capitales · pas plus d'un mot par ligne de titre",
   alts=[("Dela Gothic One", "Space Grotesk", "Plus brutal, pour un label ou un festival urbain."),
         ("Bebas Neue", "Archivo", "Plus classique, pour une salle de concert ou un DJ.")],
   eviter="Orbitron avec effet néon lumineux : le flyer « soirée IA » par excellence."),
}

REGLES = [
 ("Deux familles, pas plus", "Une police pour les titres, une pour le texte, et chacune garde son rôle. Une troisième police donne toujours un résultat bricolé."),
 ("Pas de mot « mis en valeur » dans le titre", "Un mot en italique, en couleur ou surligné au milieu d'un titre, c'est le tic n°1 des sites générés. Les mots portent le sens, pas les effets."),
 ("Le contraste vient de la taille", "Un titre au moins 4 fois plus grand que le texte. Pas besoin de tout mettre en gras : la moitié des beaux sites ont des titres en graisse normale."),
 ("Resserrer les grands titres", "Plus c'est grand, plus on rapproche les lettres (−2 à −4 %) et les lignes (0,9 à 1,0). C'est ce qui fait « dessiné » plutôt que « tapé »."),
 ("Fuir les duos réflexes", "Playfair + Inter, Poppins partout, Montserrat partout : ce sont les polices par défaut des outils IA et des modèles gratuits."),
 ("Penser au français", "Guillemets « », apostrophe ’, accents sur les capitales (É, À) : toutes les polices proposées ici les ont."),
]
