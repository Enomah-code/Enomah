# -*- coding: utf-8 -*-
"""Bibliothèque typographique NUANCES : 32 duos de polices choisis à la main.

Chaque duo : une police de titres + une police de texte (parfois la même famille),
toutes gratuites (Google Fonts / Fontsource), vérifiées pour le français
(é è ê à â ç œ É À Ç Œ « » ’ €) par verifier_polices.py.

Règles appliquées (anti « site IA ») :
  1. Deux familles au maximum, rôles fixes : titres / texte.
  2. Aucun mot « mis en valeur » au milieu d'un titre (italique, couleur, surlignage).
  3. Le contraste vient de la taille, pas d'une accumulation de graisses.
  4. Exclues volontairement : Playfair Display, Inter, Poppins, Montserrat, Roboto, Open Sans,
     Lato, Cinzel, Orbitron, Great Vibes, Cormorant (polices réflexes des outils et modèles gratuits).
"""

# (slug fontsource, nom Google Fonts, graisse utilisée, approche en em pour les grands titres)
DUOS = {
 "CHANTIER": dict(
   titre=("archivo-black", "Archivo Black", 400, -0.02), texte=("archivo", "Archivo", 400),
   caractere="Massive, carrée, sans fioriture",
   pourquoi="Archivo est née pour les gros titres de presse : des lettres larges et lourdes qui tiennent debout comme un mur porteur. "
            "La version Black pour les titres, la normale pour le texte : une seule famille, donc tout s'emboîte.",
   reglages="Titres 64–96 px · interlignage 0,95 · approche −2 % · texte 17 px / 1,5",
   eviter="Montserrat en gras partout : la police de la majorité des sites générés automatiquement."),
 "SIGNAL": dict(
   titre=("anton", "Anton", 400, 0.0), texte=("barlow", "Barlow", 400),
   caractere="Condensée, verticale, signalétique",
   pourquoi="Anton est haute et serrée comme un panneau de chantier ou une plaque de camion. Barlow s'inspire directement "
            "des panneaux routiers : lisible de loin, rassurante, parfaite pour des horaires, des trajets, des tarifs.",
   reglages="Titres en capitales 72–120 px · interlignage 0,9 · approche 0 à +1 % · texte 17 px",
   eviter="Les titres condensés en bas de casse serrés à −5 % : illisible. En capitales, on aère légèrement."),
 "ATELIER": dict(
   titre=("big-shoulders-display", "Big Shoulders Display", 800, -0.01), texte=("ibm-plex-sans", "IBM Plex Sans", 400),
   caractere="Industrielle, mécanique, robuste",
   pourquoi="Big Shoulders vient de la signalétique de Chicago, ville d'usines et de chantiers navals. IBM Plex Sans, "
            "dessinée par un industriel, a des détails techniques qui inspirent la précision.",
   reglages="Titres 72–110 px · interlignage 0,92 · chiffres et références en Plex Sans 500",
   eviter="Les polices « pochoir militaire » : cliché et difficile à lire."),
 "BRAISE": dict(
   titre=("young-serif", "Young Serif", 400, -0.01), texte=("work-sans", "Work Sans", 400),
   caractere="Gourmande, ronde, un peu rétro",
   pourquoi="Young Serif a des empattements dodus, comme une enseigne peinte à la main au-dessus d'un maquis : ça donne faim "
            "et ça met en confiance. Work Sans se lit bien sur un menu, même sur un petit téléphone.",
   reglages="Titres 60–88 px · interlignage 1,0 · prix en chiffres tabulaires",
   eviter="Playfair Display + Inter : le duo « restaurant chic » que proposent toutes les IA."),
 "SEVE": dict(
   titre=("fraunces", "Fraunces", 400, -0.02), texte=("figtree", "Figtree", 400),
   caractere="Douce, organique, soignée",
   pourquoi="Fraunces a des courbes souples, presque végétales : elle évoque le soin et le naturel sans le « luxe » glacé. "
            "Figtree, claire et aérée, laisse respirer la page.",
   reglages="Titres 64–96 px en graisse 400 · interlignage 1,0 · beaucoup d'espace entre les blocs",
   eviter="Les polices manuscrites (Great Vibes…) et Playfair en italique : le « salon de beauté IA »."),
 "REVUE": dict(
   titre=("instrument-serif", "Instrument Serif", 400, -0.02), texte=("instrument-sans", "Instrument Sans", 400),
   caractere="Précise, posée, éditoriale",
   pourquoi="Instrument Serif, fine et élégante, donne un ton de revue ; Instrument Sans, sa jumelle, garde les chiffres nets. "
            "Une famille dessinée pour aller ensemble : zéro faute de goût possible.",
   reglages="Titres 72–110 px en graisse normale · interlignage 0,95 · chiffres tabulaires dans les tableaux",
   eviter="Poppins en gras : ses chiffres ronds font « appli grand public », pas « expert de confiance »."),
 "DEFILE": dict(
   titre=("syne", "Syne", 800, -0.03), texte=("epilogue", "Epilogue", 400),
   caractere="Affirmée, graphique, mode",
   pourquoi="Syne en 800 a des lettres larges et un peu insolentes : l'allure d'une affiche de défilé. "
            "Epilogue, sobre et géométrique, laisse la place aux tissus et aux photos.",
   reglages="Titres 70–120 px · interlignage 0,9 · approche −3 % · noms de produits en capitales espacées",
   eviter="Les polices « style africain » à faux motifs tribaux : caricatural. La fierté passe par la couleur et les photos."),
 "LEDGER": dict(
   titre=("space-grotesk", "Space Grotesk", 700, -0.02), texte=("space-grotesk", "Space Grotesk", 400),
   chiffres=("ibm-plex-mono", "IBM Plex Mono", 500),
   caractere="Technique, nette, chiffrée",
   pourquoi="Space Grotesk a des détails d'ingénieur (le « a », le « G ») sans être froide : elle porte titres et interface. "
            "IBM Plex Mono n'affiche que les montants et numéros : chaque chiffre a la même largeur, les colonnes s'alignent.",
   reglages="Titres 56–84 px · montants en Plex Mono 500 · jamais plus de 2 tailles par écran d'appli",
   eviter="Inter + titre en dégradé violet : la signature exacte des sites « startup générée par IA »."),
 "RECREE": dict(
   titre=("bricolage-grotesque", "Bricolage Grotesque", 800, -0.02), texte=("bricolage-grotesque", "Bricolage Grotesque", 500),
   caractere="Joyeuse, faite main, lisible",
   pourquoi="Une seule famille, deux graisses : le choix le plus sûr pour rester cohérent. Bricolage Grotesque a un côté "
            "découpé à la main qui parle aux enfants et aux bénévoles, tout en restant sérieuse pour les adultes.",
   reglages="Titres 64–96 px en 800 · texte 18 px en 500 · interlignage 1,55",
   eviter="Comic Sans et les polices « craie / tableau noir » : elles font amateur."),
 "TOGE": dict(
   titre=("dm-serif-display", "DM Serif Display", 400, -0.01), texte=("libre-franklin", "Libre Franklin", 400),
   caractere="Autoritaire, classique, sobre",
   pourquoi="DM Serif Display a le contraste des grands titres de journaux : autorité immédiate. Libre Franklin reprend la "
            "Franklin Gothic des institutions : neutre, sérieuse, très lisible sur les longs textes.",
   reglages="Titres 60–90 px · interlignage 1,0 · texte 17 px / 1,6 · 65 caractères par ligne maximum",
   eviter="Cinzel en capitales dorées : le look « cabinet IA », pompeux et daté."),
 "FACADE": dict(
   titre=("darker-grotesque", "Darker Grotesque", 900, -0.01), texte=("hanken-grotesk", "Hanken Grotesk", 400),
   caractere="Élancée, structurée, moderne",
   pourquoi="Darker Grotesque en 900 est haute et serrée comme une façade : elle donne de la verticalité aux titres. "
            "Hanken Grotesk, calme et géométrique, accompagne les descriptifs sans voler la vedette aux images.",
   reglages="Titres 72–120 px · interlignage 0,9 · légendes en capitales espacées +8 %",
   eviter="Helvetica ultra-fine en blanc sur photo grise : ce que font tous les modèles d'agence."),
 "AFFICHE": dict(
   titre=("unbounded", "Unbounded", 800, -0.03), texte=("space-mono", "Space Mono", 400),
   caractere="Explosive, extra-large, affiche",
   pourquoi="Unbounded est extra-large : un seul mot remplit l'écran, comme une affiche de concert. Space Mono donne les dates, "
            "les heures et les noms façon billet ou programme imprimé.",
   reglages="Titres 80–160 px · interlignage 0,9 · un mot par ligne de titre · line-up en Space Mono capitales",
   eviter="Orbitron avec effet néon : le flyer « soirée IA » par excellence."),
 "GAZETTE": dict(
   titre=("newsreader", "Newsreader", 500, -0.02), texte=("newsreader", "Newsreader", 400),
   caractere="Littéraire, journalistique, crédible",
   pourquoi="Newsreader a été dessinée pour la lecture longue à l'écran : une seule famille pour les titres et le texte, "
            "comme un vrai journal. Idéale quand on publie beaucoup d'articles.",
   reglages="Titres 56–80 px en 500 · texte 19 px / 1,6 · largeur de colonne 62 caractères",
   eviter="Georgia ou Times par défaut : ça fait « blog de 2008 », pas « média »."),
 "PARCHEMIN": dict(
   titre=("libre-caslon-display", "Libre Caslon Display", 400, -0.01), texte=("source-sans-3", "Source Sans 3", 400),
   caractere="Solennelle, traditionnelle, digne",
   pourquoi="Caslon est la police historique des actes officiels et des bibles imprimées : elle porte la tradition. "
            "Source Sans 3, très lisible, garde la page moderne et accessible.",
   reglages="Titres 60–96 px · interlignage 1,0 · petites capitales espacées pour les sous-titres",
   eviter="Les polices gothiques ou « parchemin » : déguisées, elles nuisent au sérieux."),
 "FOURNIL": dict(
   titre=("gloock", "Gloock", 400, -0.02), texte=("karla", "Karla", 400),
   caractere="Contrastée, gourmande, artisanale",
   pourquoi="Gloock a de forts pleins et déliés, comme une étiquette de pâtisserie fine ; Karla, un peu excentrique, "
            "apporte la chaleur d'une boutique de quartier.",
   reglages="Titres 60–90 px · interlignage 1,0 · prix en Karla 600",
   eviter="Les scripts « fait maison » partout : un seul mot écrit main, dans le logo, suffit."),
 "SNACK": dict(
   titre=("shrikhand", "Shrikhand", 400, -0.01), texte=("dm-sans", "DM Sans", 400),
   caractere="Festive, ronde, appétissante",
   pourquoi="Shrikhand est grasse, penchée et joyeuse : on dirait une enseigne de glacier ou de snack. DM Sans, simple, "
            "garde le menu et les prix parfaitement lisibles.",
   reglages="Titres 56–84 px · interlignage 1,05 · ne jamais l'utiliser pour plus de 6 mots",
   eviter="Les titres en Shrikhand sur plusieurs lignes : réservez-la aux accroches courtes."),
 "TERRAIN": dict(
   titre=("dela-gothic-one", "Dela Gothic One", 400, -0.01), texte=("space-grotesk", "Space Grotesk", 400),
   caractere="Brute, compacte, streetwear",
   pourquoi="Dela Gothic One est noire et compacte, inspirée des affiches japonaises : idéale pour le streetwear, les clubs, "
            "les tournois. Space Grotesk tient l'interface avec un léger côté technique.",
   reglages="Titres 64–110 px · interlignage 0,95 · approche −1 %",
   eviter="Les polices « graffiti » : elles vieillissent en un an."),
 "TRIBUNE": dict(
   titre=("bebas-neue", "Bebas Neue", 400, 0.01), texte=("archivo", "Archivo", 400),
   caractere="Sportive, directe, d'affiche",
   pourquoi="Bebas Neue est la police des maillots et des affiches de match : capitales hautes, lecture instantanée. "
            "Archivo, robuste, porte les scores, horaires et inscriptions.",
   reglages="Titres en capitales 80–140 px · interlignage 0,9 · approche +1 % (capitales)",
   eviter="Bebas Neue pour du texte courant : elle n'existe qu'en capitales, réservez-la aux titres."),
 "NEOBANQUE": dict(
   titre=("sora", "Sora", 700, -0.02), texte=("sora", "Sora", 400), chiffres=("jetbrains-mono", "JetBrains Mono", 500),
   caractere="Ronde, moderne, grand public",
   pourquoi="Sora a été créée pour une crypto-monnaie : géométrique mais chaleureuse. Une seule famille pour l'interface, "
            "JetBrains Mono uniquement pour les montants et codes.",
   reglages="Titres 56–80 px · interface en Sora 400/600 · montants en JetBrains Mono",
   eviter="Les mascottes 3D brillantes et les titres en dégradé : le style « appli IA »."),
 "QUOTIDIEN": dict(
   titre=("schibsted-grotesk", "Schibsted Grotesk", 700, -0.02), texte=("schibsted-grotesk", "Schibsted Grotesk", 400),
   caractere="Journalistique, nette, directe",
   pourquoi="Schibsted Grotesk a été dessinée pour un groupe de presse scandinave : faite pour informer vite et clairement. "
            "Une seule famille, du titre à la légende.",
   reglages="Titres 56–84 px en 700 · texte 18 px · chapeaux en 500",
   eviter="Les titres en italique gras au milieu d'un paragraphe : on souligne avec les mots."),
 "ECRIN": dict(
   titre=("gilda-display", "Gilda Display", 400, -0.01), texte=("mulish", "Mulish", 400),
   caractere="Délicate, élégante, féminine sans cliché",
   pourquoi="Gilda Display a des empattements fins et une grande lisibilité : élégante sans être maniérée. Mulish, légère et "
            "ronde, accompagne les prix et les prestations.",
   reglages="Titres 56–84 px · interlignage 1,05 · texte 16–17 px en Mulish 400",
   eviter="Les titres en script doré sur fond noir : la vitrine « beauté » générée par IA."),
 "BIJOU": dict(
   titre=("bodoni-moda", "Bodoni Moda", 500, -0.02), texte=("jost", "Jost", 400),
   caractere="Luxe, contrastée, magazine",
   pourquoi="Bodoni Moda, c'est le contraste des couvertures de magazines de mode : pleins épais, déliés très fins. Jost "
            "(inspirée de la Futura) apporte une modernité géométrique.",
   reglages="Titres 64–110 px en 500 · interlignage 0,95 · ne pas descendre sous 40 px (déliés trop fins)",
   eviter="Bodoni en petit texte : les déliés disparaissent. Elle n'est faite que pour les grands titres."),
 "COMPTINE": dict(
   titre=("fredoka", "Fredoka", 600, -0.01), texte=("atkinson-hyperlegible", "Atkinson Hyperlegible", 400),
   caractere="Tendre, ronde, très lisible",
   pourquoi="Fredoka a des terminaisons arrondies, rassurantes pour les tout-petits. Atkinson Hyperlegible a été conçue "
            "pour les personnes malvoyantes : chaque lettre se distingue, idéal pour les parents pressés.",
   reglages="Titres 56–84 px en 600 · texte 18 px / 1,6 · boutons larges",
   eviter="Les polices « bulles » multicolores : elles fatiguent les yeux et font bon marché."),
 "GOURMAND": dict(
   titre=("baloo-2", "Baloo 2", 800, -0.02), texte=("nunito", "Nunito", 400),
   caractere="Joufflue, gaie, familiale",
   pourquoi="Baloo 2 est épaisse et souriante, comme un paquet de bonbons ou une affiche d'anniversaire. Nunito, aux "
            "terminaisons rondes, prolonge cette douceur dans le texte.",
   reglages="Titres 56–84 px en 800 · interlignage 1,0 · texte 17 px",
   eviter="Des emojis à la place des icônes : un vrai pictogramme dessiné fait plus professionnel."),
 "SERVICE": dict(
   titre=("familjen-grotesk", "Familjen Grotesk", 700, -0.02), texte=("familjen-grotesk", "Familjen Grotesk", 400),
   caractere="Pratique, franche, de proximité",
   pourquoi="Familjen Grotesk est simple sans être banale (regardez le « g » et le « y ») : elle inspire la proximité et le "
            "travail bien fait. Une seule famille, efficace sur les tarifs et les numéros de téléphone.",
   reglages="Titres 56–80 px en 700 · texte 17 px · numéro de téléphone en 700, bien visible",
   eviter="Arial ou la police par défaut du constructeur de site : on sent le modèle gratuit."),
 "CIVIQUE": dict(
   titre=("public-sans", "Public Sans", 800, -0.02), texte=("public-sans", "Public Sans", 400),
   caractere="Neutre, accessible, institutionnelle",
   pourquoi="Public Sans a été créée pour les sites des services publics américains : pensée pour être lue par tous, sur tous "
            "les écrans. Une famille, des graisses franches.",
   reglages="Titres 48–72 px en 800 · texte 18 px / 1,6 · liens soulignés, jamais seulement en couleur",
   eviter="Les titres en capitales grises : peu lisibles, ils donnent une image d'administration lointaine."),
 "ETABLI": dict(
   titre=("zilla-slab", "Zilla Slab", 700, -0.01), texte=("source-sans-3", "Source Sans 3", 400),
   caractere="Robuste, artisanale, honnête",
   pourquoi="Zilla Slab a des empattements carrés, comme du bois équarri ou une plaque gravée : la solidité de l'artisan. "
            "Source Sans 3 garde les devis et descriptifs clairs.",
   reglages="Titres 56–88 px en 700 · interlignage 1,0 · texte 17 px",
   eviter="Les polices « western » ou « bois brûlé » : déguisement, pas identité."),
 "VILLEGIATURE": dict(
   titre=("spectral", "Spectral", 500, -0.02), texte=("karla", "Karla", 400),
   caractere="Raffinée, lumineuse, hospitalière",
   pourquoi="Spectral, fine et lumineuse, évoque l'accueil d'un bel hôtel ou d'une maison d'hôtes. Karla apporte une note "
            "décontractée pour les infos pratiques (chambres, tarifs, accès).",
   reglages="Titres 56–90 px en 500 · interlignage 1,0 · texte 17 px / 1,6",
   eviter="Le combo photo de piscine + police script dorée : vu sur des milliers de sites d'hôtel."),
 "STUDIO": dict(
   titre=("chivo", "Chivo", 900, -0.03), texte=("chivo-mono", "Chivo Mono", 400),
   caractere="Créative, technique, de studio",
   pourquoi="Chivo en 900 est dense et contemporaine ; sa version Mono, de la même famille, donne un air de cahier des "
            "charges ou de générique de film. Parfait pour les studios et agences.",
   reglages="Titres 64–120 px en 900 · interlignage 0,92 · légendes et crédits en Chivo Mono",
   eviter="Les curseurs personnalisés et textes animés lettre par lettre : la panoplie de l'agence IA."),
 "RESEAU": dict(
   titre=("red-hat-display", "Red Hat Display", 800, -0.02), texte=("red-hat-text", "Red Hat Text", 400),
   caractere="Solide, ouverte, corporate sans froideur",
   pourquoi="Une superfamille : Red Hat Display pour les titres, Red Hat Text optimisée pour les petites tailles. "
            "Elle inspire la fiabilité d'un grand réseau sans la raideur d'une banque.",
   reglages="Titres 56–84 px en 800 · texte 16–17 px · tableaux d'offres en Red Hat Text 500",
   eviter="Le bleu + Roboto par défaut : la moitié des opérateurs se ressemblent à cause de ça."),
 "SOIN": dict(
   titre=("lexend", "Lexend", 600, -0.02), texte=("lexend", "Lexend", 400),
   caractere="Claire, calme, rassurante",
   pourquoi="Lexend a été conçue pour améliorer la vitesse de lecture : idéale pour des informations de santé qu'on doit "
            "comprendre du premier coup. Une seule famille, des graisses douces.",
   reglages="Titres 48–72 px en 600 · texte 18 px / 1,6 · jamais de texte gris clair",
   eviter="Le bleu hôpital + police fine : froid et anxiogène. La santé se dit avec douceur."),
 "TORREFACTION": dict(
   titre=("caprasimo", "Caprasimo", 400, -0.02), texte=("rethink-sans", "Rethink Sans", 400),
   caractere="Rétro, chaleureuse, conviviale",
   pourquoi="Caprasimo a les rondeurs généreuses des enseignes des années 70 : parfaite pour un café, un salon de thé, une "
            "marque de jus. Rethink Sans, moderne et sobre, équilibre ce caractère.",
   reglages="Titres 56–90 px · interlignage 1,0 · réservée aux titres courts",
   eviter="Les tasses fumantes en 3D et les polices « tableau noir » : le café générique."),
}

# Duos par secteur (le premier est le plus naturel, les deux autres élargissent le choix).
SECTEURS = {
 "SAAS": ["LEDGER", "STUDIO", "QUOTIDIEN"], "FINT": ["LEDGER", "NEOBANQUE", "RESEAU"], "CYBR": ["NEOBANQUE", "LEDGER", "ATELIER"],
 "AGWB": ["STUDIO", "DEFILE", "AFFICHE"], "DATA": ["LEDGER", "STUDIO", "REVUE"], "GAME": ["AFFICHE", "TERRAIN", "TRIBUNE"],
 "TELC": ["RESEAU", "SERVICE", "NEOBANQUE"],
 "BANK": ["TOGE", "RESEAU", "REVUE"], "ASSU": ["RESEAU", "SOIN", "TOGE"], "COMP": ["REVUE", "TOGE", "QUOTIDIEN"],
 "JURI": ["TOGE", "PARCHEMIN", "GAZETTE"], "CONS": ["REVUE", "QUOTIDIEN", "TOGE"], "IMMO": ["FACADE", "VILLEGIATURE", "REVUE"],
 "INVS": ["REVUE", "LEDGER", "BIJOU"],
 "CLIN": ["SOIN", "RESEAU", "SEVE"], "PHAR": ["SOIN", "SERVICE", "SEVE"], "DENT": ["SOIN", "COMPTINE", "RESEAU"],
 "PSYC": ["SEVE", "SOIN", "GAZETTE"], "SPAA": ["SEVE", "ECRIN", "VILLEGIATURE"], "FITN": ["TRIBUNE", "TERRAIN", "CHANTIER"],
 "NUTR": ["SEVE", "TORREFACTION", "SOIN"],
 "ECOL": ["RECREE", "COMPTINE", "SERVICE"], "FORM": ["RECREE", "QUOTIDIEN", "STUDIO"], "ENFA": ["COMPTINE", "GOURMAND", "RECREE"],
 "UNIV": ["PARCHEMIN", "GAZETTE", "TOGE"], "COAC": ["REVUE", "SEVE", "DEFILE"], "LANG": ["RECREE", "GAZETTE", "SERVICE"],
 "REST": ["BRAISE", "VILLEGIATURE", "FOURNIL"], "FAST": ["SNACK", "BRAISE", "TRIBUNE"], "CAFE": ["TORREFACTION", "FOURNIL", "BRAISE"],
 "PATI": ["FOURNIL", "GOURMAND", "ECRIN"], "TRAI": ["BRAISE", "TORREFACTION", "SERVICE"], "BARL": ["AFFICHE", "BIJOU", "TERRAIN"],
 "BIOE": ["SEVE", "ETABLI", "TORREFACTION"],
 "MODE": ["BIJOU", "DEFILE", "FACADE"], "WAXA": ["DEFILE", "RECREE", "BIJOU"], "COSM": ["SEVE", "ECRIN", "BIJOU"],
 "COIF": ["TERRAIN", "ECRIN", "DEFILE"], "BIJX": ["BIJOU", "ECRIN", "REVUE"], "ONGL": ["ECRIN", "SNACK", "BIJOU"],
 "DECO": ["FACADE", "REVUE", "SEVE"],
 "ARCH": ["FACADE", "REVUE", "STUDIO"], "BTPC": ["CHANTIER", "SIGNAL", "ATELIER"], "ARTI": ["ETABLI", "ATELIER", "FOURNIL"],
 "LOGI": ["SIGNAL", "CHANTIER", "SERVICE"], "AUTO": ["ATELIER", "SIGNAL", "TERRAIN"], "ENER": ["RESEAU", "ATELIER", "SEVE"],
 "AGRI": ["ETABLI", "SEVE", "SIGNAL"],
 "HOTL": ["VILLEGIATURE", "BIJOU", "FACADE"], "VOYG": ["VILLEGIATURE", "DEFILE", "SNACK"], "EVNT": ["ECRIN", "BIJOU", "AFFICHE"],
 "MUSI": ["AFFICHE", "TERRAIN", "TRIBUNE"], "PHOT": ["STUDIO", "FACADE", "BIJOU"], "SPRT": ["TRIBUNE", "TERRAIN", "CHANTIER"],
 "ARTS": ["STUDIO", "BIJOU", "GAZETTE"],
 "ECOM": ["DEFILE", "SERVICE", "SNACK"], "SUPR": ["SERVICE", "SNACK", "SIGNAL"], "SERV": ["SERVICE", "SOIN", "CIVIQUE"],
 "ONGA": ["RECREE", "CIVIQUE", "GAZETTE"], "RELI": ["PARCHEMIN", "VILLEGIATURE", "CIVIQUE"],
 "MEDI": ["QUOTIDIEN", "GAZETTE", "AFFICHE"], "PUBL": ["CIVIQUE", "RESEAU", "PARCHEMIN"],
}


# Polices dont le gras n'existe qu'en 700 (pas de 600)
GRAS = {"atkinson-hyperlegible": 700, "space-mono": 700}


def gras(slug):
    return GRAS.get(slug, 600)


def polices_a_telecharger():
    """(slug, graisse) nécessaires : graisse des titres, du texte, 600 pour le texte (gras), et chiffres."""
    need = set()
    for d in DUOS.values():
        need.add((d["titre"][0], d["titre"][2]))
        need.add((d["texte"][0], d["texte"][2]))
        if "chiffres" in d:
            need.add((d["chiffres"][0], d["chiffres"][2]))
    return sorted(need)


def lien_google(d):
    """Balise <link> Google Fonts exacte pour un duo."""
    single = {"Archivo Black", "Anton", "Young Serif", "Instrument Serif", "DM Serif Display", "Libre Caslon Display",
              "Gloock", "Shrikhand", "Dela Gothic One", "Bebas Neue", "Gilda Display", "Caprasimo"}
    fams = {}
    for k in ("titre", "texte", "chiffres"):
        if k in d:
            _, name, w = d[k][:3]
            fams.setdefault(name, set()).add(w)
    for name in fams:
        if name not in single and name == d["texte"][1]:
            fams[name].add(gras(d["texte"][0]))  # le gras du texte courant
    parts = []
    for name, ws in fams.items():
        fam = "family=" + name.replace(" ", "+")
        if name not in single:
            fam += ":wght@" + ";".join(str(w) for w in sorted(ws))
        parts.append(fam)
    return "https://fonts.googleapis.com/css2?" + "&".join(parts) + "&display=swap"

REGLES = [
 ("Deux familles, pas plus", "Une police pour les titres, une pour le texte, et chacune garde son rôle. Une troisième police donne presque toujours un résultat bricolé."),
 ("Pas de mot « mis en valeur » dans un titre", "Un mot en italique, en couleur ou surligné au milieu d'un titre, c'est le tic n°1 des sites générés. Les mots portent le sens, pas les effets."),
 ("Le contraste vient de la taille", "Un titre au moins 4 fois plus grand que le texte. Pas besoin de tout mettre en gras : la moitié des beaux sites ont des titres en graisse normale."),
 ("Resserrer les grands titres", "Plus c'est grand, plus on rapproche les lettres (−2 à −4 %) et les lignes (0,9 à 1,0). C'est ce qui fait « dessiné » plutôt que « tapé »."),
 ("Fuir les polices réflexes", "Playfair + Inter, Poppins partout, Montserrat partout : ce sont les choix par défaut des outils IA et des modèles gratuits. Aucune n'est dans NUANCES."),
 ("Penser au français", "Guillemets « », apostrophe ’, accents sur les capitales (É, À, Ç), œ : les 32 duos ont été vérifiés caractère par caractère."),
]
