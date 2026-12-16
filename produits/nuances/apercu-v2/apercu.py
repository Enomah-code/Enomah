"""Aperçu v2 : 10 palettes dessinées à la main, présentées sur de vrais faux sites.
Fonds colorés, aplats par section, texture, typographies de caractère.
python3 apercu.py && node rendu.js"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from colorlib import contrast  # noqa: E402
from typo import TYPO, REGLES  # noqa: E402

ROOT = Path(__file__).parent
FONTS = {
    "fraunces": [("400-normal", 400, "normal"), ("700-normal", 700, "normal"), ("400-italic", 400, "italic")],
    "instrument-serif": [("400-normal", 400, "normal"), ("400-italic", 400, "italic")],
    "bricolage-grotesque": [("500-normal", 500, "normal"), ("800-normal", 800, "normal")],
    "syne": [("700-normal", 700, "normal"), ("800-normal", 800, "normal")],
    "dm-serif-display": [("400-normal", 400, "normal"), ("400-italic", 400, "italic")],
    "archivo-black": [("400-normal", 400, "normal")],
    "space-grotesk": [("500-normal", 500, "normal"), ("700-normal", 700, "normal")],
    "young-serif": [("400-normal", 400, "normal")],
    "darker-grotesque": [("600-normal", 600, "normal"), ("900-normal", 900, "normal")],
    "unbounded": [("500-normal", 500, "normal"), ("800-normal", 800, "normal")],
    "archivo": [("400-normal", 400, "normal"), ("600-normal", 600, "normal")],
    "work-sans": [("400-normal", 400, "normal"), ("600-normal", 600, "normal")],
    "instrument-sans": [("400-normal", 400, "normal"), ("600-normal", 600, "normal")],
    "figtree": [("400-normal", 400, "normal"), ("600-normal", 600, "normal")],
    "epilogue": [("400-normal", 400, "normal"), ("600-normal", 600, "normal")],
    "ibm-plex-mono": [("400-normal", 400, "normal"), ("500-normal", 500, "normal")],
    "libre-franklin": [("400-normal", 400, "normal"), ("600-normal", 600, "normal")],
    "hanken-grotesk": [("400-normal", 400, "normal"), ("600-normal", 600, "normal")],
    "space-mono": [("400-normal", 400, "normal"), ("700-normal", 700, "normal")],
}
faces = "".join(f'@font-face{{font-family:"{n}";src:url("polices/{n}-latin-{f}.woff2");font-weight:{w};font-style:{s}}}\n'
                for n, vs in FONTS.items() for f, w, s in vs)

GRAIN = '<div class="grain" style="background-image:url(data:image/png;base64,' + (ROOT / "grain.b64").read_text() + ')"></div>'

# ---------------------------------------------------------------- les palettes
# couleurs : (nom, hex, rôle, part)
P = [
dict(id="BTPC", secteur="BTP & construction", nom="Signal de chantier", marque="TERRAIN.", font="archivo-black", fw=400,
     titre="On bâtit<br>ce qui reste.", sous="Gros œuvre, rénovation et voirie depuis 1998. Devis en 48 h.",
     cta="Demander un devis", cta2="Nos chantiers",
     c=[("Orange signal", "#FF5B14", "Fond dominant", 55), ("Bitume", "#171513", "Texte & structure", 25),
        ("Béton clair", "#E3DED3", "Sections", 12), ("Bleu acier", "#3E5C76", "Soutien", 5), ("Blanc chaux", "#F7F4EC", "Détails", 3)],
     bg=0, ink=1, btn=1, btn_t=2, alt=2, alt_ink=1, acc=3,
     effet="L'orange signal en fond (pas en simple bouton !) rend la marque impossible à confondre : c'est la couleur des gilets et des panneaux de chantier, donc immédiatement « BTP ». Le bitume apporte la solidité, le béton clair laisse respirer les sections de texte.",
     recette="Orange signal + bitume = force et sécurité. Ajoutez le bleu acier seulement sur les chiffres clés (années, m², chantiers).",
     art="btp"),
dict(id="REST", secteur="Restaurant & maquis", nom="Piment & bissap", marque="Braise", font="young-serif", fw=400,
     titre="Le goût d'ici,<br>servi chaud.", sous="Grillades au feu de bois, alloco et jus de bissap maison. Ouvert jusqu'à minuit.",
     cta="Réserver une table", cta2="Voir la carte",
     c=[("Rouge piment", "#C42019", "Fond dominant", 50), ("Crème de coco", "#FFF0D6", "Texte & surfaces", 25),
        ("Bissap", "#5A0F2E", "Sections sombres", 15), ("Mangue", "#FFB238", "Accent", 6), ("Feuille", "#2E6B3F", "Détails", 4)],
     bg=0, ink=1, btn=3, btn_t=2, alt=2, alt_ink=1, acc=3,
     effet="Le rouge ouvre l'appétit et la crème adoucit l'ensemble : on a chaud, on a faim. Le bissap prend le relais pour le menu, la mangue fait briller les prix et les plats du jour.",
     recette="Rouge + crème = chaleur et générosité. Mangue sur le bouton « Réserver » : c'est la seule couleur claire et vive, l'œil va directement dessus.",
     art="resto"),
dict(id="COMP", secteur="Expertise comptable", nom="Beurre & encre", marque="Bilan.", font="instrument-serif", fw=400,
     titre="Vos chiffres,<br><i>enfin lisibles.</i>", sous="Comptabilité, fiscalité et paie pour les PME et indépendants. Sans jargon.",
     cta="Prendre rendez-vous", cta2="Nos tarifs",
     c=[("Beurre", "#F3E4A6", "Fond dominant", 55), ("Encre verte", "#12332B", "Texte & boutons", 25),
        ("Papier", "#FBF7EA", "Cartes", 10), ("Tomate", "#E0533D", "Accent", 6), ("Sauge", "#9DB59A", "Graphiques", 4)],
     bg=0, ink=1, btn=1, btn_t=2, alt=1, alt_ink=0, acc=3,
     effet="Un cabinet comptable jaune beurre ? Exactement : tous les concurrents sont bleu marine. Le fond chaud rend les chiffres accueillants, l'encre verte garde le sérieux, la tomate signale ce qui compte (échéances, économies).",
     recette="Beurre + encre verte = sérieux mais humain. Gardez la tomate pour un seul élément par écran : une échéance, un montant économisé.",
     art="compta"),
dict(id="SPAA", secteur="Spa & cosmétique naturelle", nom="Pistache & prune", marque="Sève", font="fraunces", fw=400,
     titre="Prenez le temps<br><i>de rien.</i>", sous="Soins au karité, hammam et massages aux huiles locales. Sur rendez-vous.",
     cta="Réserver un soin", cta2="Nos rituels",
     c=[("Pistache", "#C8D49C", "Fond dominant", 50), ("Prune", "#3A1631", "Texte & boutons", 25),
        ("Argile", "#E9DCC6", "Sections", 15), ("Abricot", "#F2A06E", "Accent", 7), ("Mousse", "#6F7F45", "Détails", 3)],
     bg=0, ink=1, btn=1, btn_t=0, alt=2, alt_ink=1, acc=3,
     effet="Le vert pistache évoque le végétal sans tomber dans le « vert bio » banal ; la prune remplace le noir et rend le texte doux et luxueux. L'abricot réchauffe la peau sur les photos.",
     recette="Pistache + prune = naturel et haut de gamme. Arrondissez tout, laissez beaucoup d'espace : le calme fait partie du message.",
     art="spa"),
dict(id="WAXA", secteur="Mode africaine & wax", nom="Pagne en fête", marque="AWA STUDIO", font="syne", fw=800,
     titre="Porter<br>son histoire.", sous="Créations en wax et bogolan, cousues à Cotonou. Pièces uniques, livraison partout.",
     cta="Voir la collection", cta2="Sur mesure",
     c=[("Émeraude profond", "#0D5C46", "Fond dominant", 45), ("Ocre", "#E9A23B", "Aplat secondaire", 25),
        ("Fuchsia", "#C41A63", "Accent", 12), ("Coton", "#FFF4E2", "Texte", 12), ("Ébène", "#1B1210", "Détails", 6)],
     bg=0, ink=3, btn=2, btn_t=3, alt=1, alt_ink=4, acc=2,
     effet="Trois couleurs franches qui se répondent comme sur un pagne : l'émeraude pose le fond, l'ocre crée de grands blocs, le fuchsia fait vibrer. C'est du « color blocking » : chaque section a sa couleur, la page devient un motif.",
     recette="Émeraude + ocre + fuchsia = fierté et énergie. Une section = une couleur de fond. Ne mélangez jamais les trois dans un même bloc.",
     art="wax"),
dict(id="FINT", secteur="Fintech & mobile money", nom="Nuit menthe", marque="kori", font="space-grotesk", fw=700,
     titre="Votre argent,<br>sans détour.", sous="Envoyez, recevez, épargnez depuis votre téléphone. Frais affichés avant chaque envoi.",
     cta="Ouvrir un compte", cta2="Comment ça marche",
     c=[("Forêt nuit", "#0F3D33", "Fond dominant", 55), ("Menthe", "#A6F4C5", "Accent & boutons", 15),
        ("Sable", "#F2E8D5", "Texte & cartes", 20), ("Corail", "#FF7A59", "Alertes", 5), ("Sapin", "#1B5446", "Surfaces", 5)],
     bg=0, ink=2, btn=1, btn_t=0, alt=2, alt_ink=0, acc=3,
     effet="Une fintech qui n'est ni bleue ni violette : le vert nuit évoque l'argent et la confiance, la menthe donne l'impression de fraîcheur et de rapidité. Le sable remplace le blanc froid des banques.",
     recette="Forêt nuit + menthe = sécurité et modernité. Le corail sert uniquement aux alertes et frais : l'utilisateur apprend vite sa signification.",
     art="fintech"),
dict(id="ECOL", secteur="École & soutien scolaire", nom="Cour de récré", marque="Petit Génie", font="bricolage-grotesque", fw=800,
     titre="Apprendre,<br>c'est un jeu.", sous="Soutien scolaire du CP à la 3e, en petits groupes. Premier cours offert.",
     cta="Inscrire mon enfant", cta2="Les matières",
     c=[("Tournesol", "#FFCE3A", "Fond dominant", 50), ("Encre nuit", "#1D1A3A", "Texte", 22),
        ("Coquelicot", "#FF6A4D", "Boutons", 12), ("Herbe", "#3BB273", "Soutien", 8), ("Cahier", "#FFF8E7", "Cartes", 8)],
     bg=0, ink=1, btn=1, btn_t=4, alt=4, alt_ink=1, acc=2,
     effet="Le jaune tournesol capte l'attention des parents comme des enfants, sans faire « bébé ». L'encre nuit garde la crédibilité ; coquelicot et herbe servent de repères (matières, niveaux).",
     recette="Tournesol + encre nuit = joie et sérieux. Associez une couleur par matière (coquelicot = maths, herbe = sciences) : les enfants s'y retrouvent.",
     art="ecole"),
dict(id="JURI", secteur="Cabinet d'avocats", nom="Sang-de-bœuf", marque="Maison Lissa", font="dm-serif-display", fw=400,
     titre="Le droit,<br><i>à vos côtés.</i>", sous="Droit des affaires, du travail et de la famille. Première consultation sous 72 h.",
     cta="Être rappelé", cta2="Nos expertises",
     c=[("Sang-de-bœuf", "#5C1A1B", "Fond dominant", 50), ("Vélin", "#EFE6D6", "Texte & sections", 30),
        ("Bleu poudre", "#B9CBDD", "Soutien", 10), ("Encre", "#1C1414", "Texte sur clair", 7), ("Rose argile", "#D9A79A", "Détails", 3)],
     bg=0, ink=1, btn=1, btn_t=0, alt=1, alt_ink=3, acc=2,
     effet="Le rouge sang-de-bœuf, c'est le cuir des vieux codes de loi et les robes d'avocat : autorité immédiate, sans le bleu marine que tout le monde utilise. Le bleu poudre apporte une respiration inattendue.",
     recette="Sang-de-bœuf + vélin = autorité et tradition. Pas d'or : la sobriété du vélin fait déjà « premium ».",
     art="droit"),
dict(id="ARCH", secteur="Architecture", nom="Terre crue", marque="ATELIER BANCO", font="darker-grotesque", fw=900,
     titre="Habiter<br>la lumière.", sous="Architecture bioclimatique, terre crue et matériaux locaux. Bénin, Togo, Sénégal.",
     cta="Parler de votre projet", cta2="Réalisations",
     c=[("Terre cuite", "#D27C55", "Fond dominant", 50), ("Ciel d'harmattan", "#A9C8D8", "Aplat secondaire", 20),
        ("Charbon de bois", "#23201C", "Texte", 18), ("Chaux", "#EFE7DA", "Sections", 9), ("Latérite", "#8E3B23", "Détails", 3)],
     bg=0, ink=2, btn=2, btn_t=3, alt=1, alt_ink=2, acc=1,
     effet="La terre et le ciel, tout simplement : la terre cuite parle de matière et de savoir-faire, le bleu pâle apporte l'air et la lumière. Rien à voir avec le gris béton des agences d'architecture habituelles.",
     recette="Terre cuite + ciel = matière et lumière. Utilisez le ciel en grands aplats derrière les plans et les photos de bâtiments.",
     art="archi"),
dict(id="MUSI", secteur="Musique & événement", nom="Acide", marque="SONO", font="unbounded", fw=800,
     titre="Ça va<br>faire du bruit.", sous="Label indépendant, concerts et sessions live. Prochaine date : 14 février.",
     cta="Prendre ma place", cta2="Écouter",
     c=[("Citron acide", "#D8F23A", "Fond dominant", 50), ("Aubergine nuit", "#1A0F2E", "Texte", 25),
        ("Magenta", "#E6157C", "Accent", 12), ("Lait", "#F6F3EA", "Sections", 8), ("Orange fluo", "#FF6A2B", "Détails", 5)],
     bg=0, ink=1, btn=1, btn_t=0, alt=1, alt_ink=0, acc=2,
     effet="Un fond citron acide, c'est un affichage de concert : on le voit de loin, on ne l'oublie pas. L'aubergine nuit remplace le noir (moins brutal) et le magenta crée un choc électrique.",
     recette="Citron + aubergine + magenta = énergie et culture urbaine. À réserver aux marques qui veulent se faire remarquer, pas rassurer.",
     art="musique"),
]

# ---------------------------------------------------------------- illustrations SVG (dans les couleurs de la palette)


for _p in P:  # vraie apostrophe typographique
    for _k in ("titre", "sous", "cta", "cta2", "effet", "recette"):
        _p[_k] = _p[_k].replace("'", "’")

def art(kind, c):
    h = [x[1] for x in c]
    if kind == "btp":
        stripes = "".join(f'<rect x="{i*44-200}" y="0" width="22" height="600" fill="{h[1]}" transform="skewX(-35)"/>' for i in range(20))
        return f'''<svg viewBox="0 0 500 420"><rect width="500" height="420" fill="{h[2]}"/>
        <g opacity=".9">{''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="420" stroke="{h[3]}" stroke-width="1" opacity=".35"/>' for x in range(0,500,25))}
        {''.join(f'<line x1="0" y1="{y}" x2="500" y2="{y}" stroke="{h[3]}" stroke-width="1" opacity=".35"/>' for y in range(0,420,25))}</g>
        <rect x="70" y="40" width="14" height="330" fill="{h[1]}"/><rect x="40" y="40" width="380" height="12" fill="{h[1]}"/>
        <line x1="84" y1="52" x2="200" y2="40" stroke="{h[1]}" stroke-width="3"/><line x1="350" y1="52" x2="350" y2="170" stroke="{h[1]}" stroke-width="2"/>
        <rect x="325" y="170" width="50" height="34" fill="{h[0]}"/>
        <rect x="170" y="230" width="90" height="140" fill="{h[3]}"/><rect x="260" y="180" width="120" height="190" fill="{h[1]}"/>
        {''.join(f'<rect x="{275+i*28}" y="{200+j*36}" width="14" height="20" fill="{h[4]}" opacity=".85"/>' for i in range(4) for j in range(4))}
        <g clip-path="url(#cb)"><clipPath id="cb"><rect x="0" y="380" width="500" height="40"/></clipPath><rect x="0" y="380" width="500" height="40" fill="{h[0]}"/>{stripes}</g></svg>'''
    if kind == "resto":
        return f'''<svg viewBox="0 0 500 420"><circle cx="260" cy="210" r="175" fill="{h[1]}"/><circle cx="260" cy="210" r="135" fill="{h[2]}"/>
        <circle cx="260" cy="210" r="128" fill="none" stroke="{h[1]}" stroke-width="2" stroke-dasharray="4 7"/>
        <ellipse cx="225" cy="185" rx="62" ry="34" fill="{h[3]}" transform="rotate(-20 225 185)"/>
        <ellipse cx="300" cy="245" rx="55" ry="26" fill="{h[0]}" transform="rotate(25 300 245)"/>
        <path d="M195 260 q20 -40 55 -20 q-10 30 -55 20z" fill="{h[4]}"/><path d="M300 150 q35 -25 60 5 q-35 20 -60 -5z" fill="{h[4]}"/>
        <circle cx="330" cy="190" r="9" fill="{h[1]}"/><circle cx="210" cy="235" r="7" fill="{h[1]}"/><circle cx="270" cy="290" r="6" fill="{h[3]}"/>
        <path d="M60 350 q40 -30 80 0 t80 0" stroke="{h[3]}" stroke-width="6" fill="none" stroke-linecap="round"/>
        <path d="M400 70 q25 40 0 80 q-25 -40 0 -80z" fill="{h[3]}"/></svg>'''
    if kind == "compta":
        bars = "".join(f'<rect x="{90+i*58}" y="{330-v}" width="38" height="{v}" fill="{h[1] if i!=4 else h[3]}"/>' for i, v in enumerate([90, 130, 110, 170, 230, 150]))
        return f'''<svg viewBox="0 0 500 420"><rect x="40" y="30" width="420" height="360" fill="{h[2]}"/>
        {''.join(f'<line x1="60" y1="{y}" x2="440" y2="{y}" stroke="{h[4]}" stroke-width="1.5"/>' for y in range(90,340,40))}
        {bars}<line x1="60" y1="330" x2="440" y2="330" stroke="{h[1]}" stroke-width="3"/>
        <text x="60" y="72" font-family="instrument-serif" font-size="34" fill="{h[1]}">+ 2 340 000 F</text>
        <text x="345" y="72" font-family="instrument-serif" font-style="italic" font-size="22" fill="{h[3]}">économisés</text>
        <circle cx="352" cy="88" r="30" fill="none" stroke="{h[3]}" stroke-width="2.5" transform="rotate(-8 352 88)"/></svg>'''
    if kind == "spa":
        return f'''<svg viewBox="0 0 500 420"><path d="M120 60 C260 0 430 60 430 200 C430 340 300 400 190 370 C70 340 20 250 50 160 C70 100 90 75 120 60Z" fill="{h[2]}"/>
        <circle cx="330" cy="140" r="70" fill="{h[3]}"/><path d="M180 330 C160 230 220 150 300 120 C270 200 260 270 180 330Z" fill="{h[4]}"/>
        <path d="M200 320 C230 240 260 190 300 125" stroke="{h[1]}" stroke-width="2.5" fill="none"/>
        <ellipse cx="250" cy="355" rx="120" ry="16" fill="{h[1]}" opacity=".15"/>
        <circle cx="120" cy="260" r="26" fill="{h[1]}"/><circle cx="160" cy="285" r="16" fill="{h[3]}"/></svg>'''
    if kind == "wax":
        cells = []
        for i in range(5):
            for j in range(4):
                x, y = i * 100, j * 105
                k = (i + j) % 4
                fill = [h[1], h[2], h[3], h[0]][k]
                inner = [h[0], h[3], h[1], h[2]][k]
                cells.append(f'<rect x="{x}" y="{y}" width="100" height="105" fill="{fill}"/>')
                if k % 2 == 0:
                    cells.append(f'<circle cx="{x+50}" cy="{y+52}" r="34" fill="{inner}"/><circle cx="{x+50}" cy="{y+52}" r="16" fill="{fill}"/>')
                else:
                    cells.append(f'<path d="M{x} {y+105} L{x+50} {y+10} L{x+100} {y+105}Z" fill="{inner}"/><path d="M{x+30} {y+105} L{x+50} {y+65} L{x+70} {y+105}Z" fill="{h[4]}"/>')
        return f'<svg viewBox="0 0 500 420">{"".join(cells)}</svg>'
    if kind == "fintech":
        return f'''<svg viewBox="0 0 500 420"><rect x="150" y="20" width="200" height="390" rx="34" fill="{h[4]}"/><rect x="162" y="32" width="176" height="366" rx="24" fill="{h[2]}"/>
        <text x="180" y="80" font-family="space-grotesk" font-size="13" fill="{h[0]}">Solde disponible</text>
        <text x="180" y="118" font-family="space-grotesk" font-weight="700" font-size="30" fill="{h[0]}">248 500 F</text>
        <rect x="180" y="140" width="140" height="40" rx="20" fill="{h[1]}"/><text x="214" y="165" font-family="space-grotesk" font-weight="700" font-size="14" fill="{h[0]}">Envoyer</text>
        {''.join(f'<rect x="180" y="{205+i*48}" width="140" height="38" rx="10" fill="#fff" opacity=".7"/><circle cx="198" cy="{224+i*48}" r="9" fill="{[h[1],h[3],h[0]][i]}"/><rect x="215" y="{216+i*48}" width="{[70,50,85][i]}" height="7" rx="3" fill="{h[0]}" opacity=".7"/>' for i in range(3))}
        <circle cx="400" cy="100" r="50" fill="{h[1]}"/><circle cx="90" cy="320" r="34" fill="{h[3]}"/></svg>'''
    if kind == "ecole":
        return f'''<svg viewBox="0 0 500 420"><rect x="70" y="60" width="300" height="300" rx="20" fill="{h[4]}" transform="rotate(-6 220 210)"/>
        {''.join(f'<line x1="95" y1="{y}" x2="350" y2="{y-28}" stroke="{h[1]}" stroke-width="1.2" opacity=".25"/>' for y in range(140,360,30))}
        <path d="M330 80 l15 32 35 4 -26 24 7 35 -31 -18 -31 18 7 -35 -26 -24 35 -4z" fill="{h[2]}"/>
        <circle cx="140" cy="140" r="38" fill="{h[3]}"/><rect x="190" y="220" width="110" height="110" fill="{h[2]}" transform="rotate(12 245 275)"/>
        <path d="M110 300 l60 -100 60 100z" fill="{h[1]}"/>
        <rect x="380" y="200" width="24" height="170" fill="{h[1]}" transform="rotate(20 392 285)"/><path d="M362 362 l24 0 -12 30z" fill="{h[2]}" transform="rotate(20 392 285)"/>
        <text x="150" y="250" font-family="bricolage-grotesque" font-weight="800" font-size="46" fill="{h[4]}">A+</text></svg>'''
    if kind == "droit":
        cols = "".join(f'<rect x="{110+i*60}" y="130" width="34" height="200" fill="{h[1]}"/>' + "".join(f'<line x1="{116+i*60+k*7}" y1="135" x2="{116+i*60+k*7}" y2="325" stroke="{h[0]}" stroke-width="1.2" opacity=".35"/>' for k in range(4)) for i in range(5))
        return f'''<svg viewBox="0 0 500 420"><rect x="40" y="40" width="420" height="340" fill="{h[2]}"/>
        <path d="M90 125 L250 60 L410 125Z" fill="{h[1]}"/>{cols}<rect x="85" y="330" width="330" height="18" fill="{h[1]}"/><rect x="70" y="348" width="360" height="14" fill="{h[1]}"/>
        <text x="380" y="110" font-family="dm-serif-display" font-size="70" fill="{h[0]}">§</text></svg>'''
    if kind == "archi":
        arches = "".join(f'<path d="M{70+i*125} 380 V200 a50 50 0 0 1 100 0 V380Z" fill="{[h[3],h[2],h[4]][i]}"/>' for i in range(3))
        return f'''<svg viewBox="0 0 500 420"><rect width="500" height="420" fill="{h[1]}"/><circle cx="380" cy="90" r="45" fill="{h[3]}"/>
        <rect x="40" y="150" width="420" height="230" fill="{h[0]}"/>{arches}
        {''.join(f'<line x1="40" y1="{y}" x2="460" y2="{y}" stroke="{h[4]}" stroke-width="1" opacity=".4"/>' for y in range(165,380,14))}</svg>'''
    if kind == "musique":
        bars = "".join(f'<rect x="{30+i*22}" y="{210-v/2}" width="12" height="{v}" rx="6" fill="{h[1] if i%5 else h[2]}"/>' for i, v in enumerate([40,90,150,60,200,120,260,80,180,300,140,220,90,170,60,240,110,190,70,130,50]))
        return f'''<svg viewBox="0 0 500 420"><circle cx="250" cy="210" r="190" fill="{h[1]}"/><circle cx="250" cy="210" r="175" fill="none" stroke="{h[3]}" stroke-width="1" opacity=".3"/>
        <circle cx="250" cy="210" r="150" fill="none" stroke="{h[3]}" stroke-width="1" opacity=".2"/><circle cx="250" cy="210" r="120" fill="none" stroke="{h[3]}" stroke-width="1" opacity=".2"/>
        <circle cx="250" cy="210" r="62" fill="{h[2]}"/><circle cx="250" cy="210" r="8" fill="{h[0]}"/>
        <g transform="translate(0,0)" opacity=".95">{bars}</g><circle cx="420" cy="70" r="30" fill="{h[4]}"/></svg>'''
    return ""


# ---------------------------------------------------------------- page

def site(p):
    c = [x[1] for x in p["c"]]
    bg, ink, btn, btnt, alt, altink, acc = (c[p[k]] for k in ("bg", "ink", "btn", "btn_t", "alt", "alt_ink", "acc"))
    italic_fix = "font-style:italic" if "<i>" in p["titre"] else ""
    return f'''<div class="site" style="--bg:{bg};--ink:{ink};--btn:{btn};--btnt:{btnt};--alt:{alt};--altink:{altink};--acc:{acc};--f:'{p["font"]}';--fw:{p["fw"]};--t:'{TYPO[p["id"]].get("site_texte", TYPO[p["id"]]["texte"][0])}'">
  {GRAIN}
  <nav><span class="logo">{p["marque"]}</span><span class="links"><span>Accueil</span><span>Services</span><span>À propos</span><span>Contact</span></span><span class="navbtn">{p["cta"]}</span></nav>
  <section class="hero"><div class="txt"><h1>{p["titre"]}</h1><p>{p["sous"]}</p>
    <div class="btns"><span class="b1">{p["cta"]} →</span><span class="b2">{p["cta2"]}</span></div></div>
    <div class="art">{art(p["art"], p["c"])}</div></section>
  <section class="next"><div class="k">01 — {p["cta2"]}</div><div class="n3"><div><b>12</b><span>ans d'expérience</span></div><div><b>480+</b><span>clients satisfaits</span></div><div><b>4,9/5</b><span>note moyenne</span></div></div></section>
  <div class="word">{p["marque"]}</div>
</div>'''


def contexts(p):
    c = [x[1] for x in p["c"]]
    bg, ink, btn, btnt, alt, altink, acc = (c[p[k]] for k in ("bg", "ink", "btn", "btn_t", "alt", "alt_ink", "acc"))
    f = f"font-family:'{p['font']}';font-weight:{p['fw']}"
    mot = p["titre"].split("<br>")[0]
    return f'''<div class="ctx">
  <figure><div class="phone" style="background:{alt};color:{altink}"><div class="pl" style="{f}">{p["marque"]}</div>
    <div class="pt" style="{f}">{p["titre"]}</div><div class="pb" style="background:{btn};color:{btnt}">{p["cta"]}</div></div>
    <figcaption><b>Sur mobile</b> · on ouvre sur la couleur de section : l’appli a sa propre ambiance, sans perdre la marque.</figcaption></figure>
  <figure><div class="post" style="background:{acc};color:{bg if contrast(bg, acc) > contrast(ink, acc) else ink}"><div style="{f}">{mot}</div><small>{p["marque"]}</small></div>
    <figcaption><b>Publication réseaux</b> · l’accent devient le fond : arrête le défilement, tout en restant reconnaissable.</figcaption></figure>
  <figure><div class="card" style="background:{ink};color:{bg}"><div style="{f}">{p["marque"]}</div><small style="color:{bg}">contact@{p["marque"].lower().replace(" ", "").replace(".", "")}.com</small><i style="background:{bg}"></i></div>
    <figcaption><b>Carte de visite</b> · on inverse : la couleur du texte devient le fond, l’effet est aussitôt plus « premium ».</figcaption></figure>
</div>'''


def page(p, i):
    sw = "".join(f'''<div class="sw"><div class="chip" style="background:{h}"><span style="color:{'#fff' if contrast('#ffffff', h) > contrast('#161412', h) else '#161412'}">{pct} %</span></div>
      <b>{n}</b><code>{h}</code><small>{r}</small></div>''' for n, h, r, pct in p["c"])
    c = [x[1] for x in p["c"]]
    ct1 = contrast(c[p["ink"]], c[p["bg"]])
    ct2 = contrast(c[p["btn_t"]], c[p["btn"]])
    bar = "".join(f"<i style='flex:{pct};background:{h}'></i>" for _, h, _, pct in p["c"])
    return f'''<section class="page"><header><span>{p["id"]}-NEW · {p["secteur"]}</span><span>Aperçu NUANCES v2 · {i}/10</span></header>
  {site(p)}
  <div class="bar">{bar}</div>
  <div class="info"><div class="l"><div class="kick">{p["secteur"]}</div><h2>{p["nom"]}</h2>
    <p>{p["effet"]}</p><p class="rec"><b>La recette ·</b> {p["recette"]}</p>
    <p class="ct">Texte sur fond <b>{ct1:.1f}:1</b> · Texte du bouton <b>{ct2:.1f}:1</b></p></div>
    <div class="sws">{sw}</div></div>
  {contexts(p)}
</section>'''


SINGLE = {"Archivo Black", "Young Serif", "Instrument Serif", "DM Serif Display", "Anton"}
WEIGHTS = {"Space Mono": "400;700", "IBM Plex Mono": "400;500"}


def gf(name, w):
    return "family=" + name.replace(" ", "+") + ("" if name in SINGLE else f":wght@{w}")


def typo_page(p, i):
    t = TYPO[p["id"]]
    c = [x[1] for x in p["c"]]
    bg, ink, alt, altink, acc = (c[p[k]] for k in ("bg", "ink", "alt", "alt_ink", "acc"))
    (tf, tn, tw), (xf, xn, xw) = t["titre"], t["texte"]
    if tn == xn:
        url = gf(tn, f"{xw};{tw}")
    else:
        url = gf(tn, tw) + "&amp;" + gf(xn, WEIGHTS.get(xn, "400;600"))
    T = f"font-family:'{tf}';font-weight:{tw}"
    X = f"font-family:'{xf}';font-weight:{xw}"
    duo = "Une seule famille, deux graisses" if tn == xn else f"{tn} + {xn}"
    alts = "".join(f'<div class="alt"><b>{a if a == b else a + ' <span>+</span> ' + b}{' <span>· seule</span>' if a == b else ''}</b><p>{n}</p></div>' for a, b, n in t["alts"])
    titre = p["titre"].replace("<br>", " ")
    return f'''<section class="page tp"><header><span>{p["id"]}-NEW · {p["secteur"]} · Typographie</span><span>Aperçu NUANCES v2 · {i}/10</span></header>
  <div class="spec" style="background:{bg};color:{ink}">{GRAIN}
    <div class="aa" style="{T}">Aa</div>
    <div class="meta"><small>Titres</small><div class="fn" style="{T}">{tn}</div><p>{t["caractere"]}</p>
      <div class="gl" style="{T}">ABCDÉÈÀÇŒ<br>abcdeéèàçœ 0123456789</div></div></div>
  <div class="spec2">
    <div><small>{t.get("role_texte", "Texte")}</small><div class="fn2" style="{X}">{xn}</div>
      <p class="sample" style="{X}">{p["sous"]} « Des lettres bien choisies se lisent avant même d’être lues. » 0123456789 €·FCFA</p></div>
    <div class="action" style="background:{alt};color:{altink}">
      <small style="{X}">Le duo en action</small>
      <div class="h" style="{T}">{titre}</div>
      <p style="{X if "site_texte" not in t else "font-family:" + repr(t["site_texte"])}">{p["effet"]}</p></div></div>
  <div class="why">
    <div><div class="kick">Pourquoi ce duo · {duo}</div><p>{t["pourquoi"]}</p>
      <p class="reg"><b>Réglages conseillés ·</b> {t["reglages"]}</p>
      <div class="avoid"><b>À éviter ·</b> {t["eviter"]}</div></div>
    <div><div class="kick">Deux autres duos qui marchent</div>{alts}
      <pre>&lt;link href="https://fonts.googleapis.com/css2?{url}&amp;display=swap" rel="stylesheet"&gt;
:root {{ --titre: "{tn}"; --texte: "{xn}"; }}
h1, h2 {{ font-family: var(--titre); letter-spacing: -0.02em; }}
body {{ font-family: var(--texte); line-height: 1.5; }}</pre></div></div>
  <div class="scale"><div class="kick">L’échelle : peu de tailles, bien espacées</div>
    <div class="sc"><em>Affiche · 96 px</em><span style="{T};font-size:30pt;letter-spacing:-.03em">{p["marque"]}</span></div>
    <div class="sc"><em>Titre · 48 px</em><span style="{T};font-size:17pt;letter-spacing:-.02em">{titre}</span></div>
    <div class="sc"><em>Texte · 17 px</em><span style="{X};font-size:9.5pt">{p["sous"]}</span></div>
    <div class="sc"><em>Légende · 13 px</em><span style="{X};font-size:7.5pt;letter-spacing:.12em;text-transform:uppercase">{p["cta2"]} · {p["secteur"]}</span></div></div>
</section>'''


def regles_page():
    items = "".join(f'<div class="rg"><span>{k + 1:02d}</span><b>{a}</b><p>{b}</p></div>' for k, (a, b) in enumerate(REGLES))
    duos = "".join(f'''<div class="dmini"><div style="font-family:'{TYPO[q["id"]]["titre"][0]}';font-weight:{TYPO[q["id"]]["titre"][2]}">{q["marque"]}</div>
      <small>{TYPO[q["id"]]["titre"][1]} · {TYPO[q["id"]]["texte"][1]}</small><em>{q["secteur"]}</em></div>''' for q in P)
    return f'''<section class="page rules"><header><span>NUANCES · Typographie</span><span>Aperçu v2</span></header>
  <h1>Une couleur sans la bonne police,<br>c’est un costume avec des tongs.</h1>
  <p class="lead">Chaque palette NUANCES est livrée avec son duo de polices : choisi pour le métier, testé en français, gratuit sur Google Fonts. Voici les six règles qui évitent l’effet « site fait par une IA ».</p>
  <div class="rgs">{items}</div>
  <div class="kick">Les 10 duos de cet aperçu</div><div class="dms">{duos}</div>
</section>'''


CSS = faces + (ROOT / "style.css").read_text(encoding="utf-8")
html = f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>NUANCES v2 — aperçu</title><style>{CSS}</style></head><body>' + \
       regles_page() + "".join(page(p, i + 1) + typo_page(p, i + 1) for i, p in enumerate(P)) + "</body></html>"
(ROOT / "apercu.html").write_text(html, encoding="utf-8")
for p in P:
    c = [x[1] for x in p["c"]]
    print(p["id"], "texte/fond %.1f" % contrast(c[p["ink"]], c[p["bg"]]), "bouton %.1f" % contrast(c[p["btn_t"]], c[p["btn"]]),
          "section %.1f" % contrast(c[p["alt_ink"]], c[p["alt"]]))
