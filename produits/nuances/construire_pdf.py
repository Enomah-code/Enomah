"""NUANCES v2 — construit le guide PDF (HTML imprimé par rendu.js).

Pages : couverture, guide, typographie (règles + 32 duos), utilisation, sommaire,
puis 9 familles / 62 secteurs / 620 palettes (2 par page).
Usage : python3 construire_pdf.py && node rendu.js
"""
import json
import re
from collections import OrderedDict
from html import escape as e
from pathlib import Path

from colorlib import contrast
from contenus import C as COPY
from polices import DUOS, REGLES, SECTEURS as DUOS_SECT, lien_google

ROOT = Path(__file__).parent
OUT = ROOT / "livrables"
PALS = json.loads((OUT / "data" / "palettes.json").read_text(encoding="utf-8"))
N = len(PALS)
by_family = OrderedDict()
for _p in PALS:
    by_family.setdefault(_p["famille"], OrderedDict()).setdefault(_p["secteur"], []).append(_p)
N_SECT = sum(len(s) for s in by_family.values())

# ------------------------------------------------------------------ polices
faces = []
for f in sorted((ROOT / "polices-web").glob("*.woff2")):
    m = re.match(r"(.+)-latin-(\d+)-normal\.woff2", f.name)
    faces.append(f'@font-face{{font-family:"{m[1]}";src:url("../polices-web/{f.name}");font-weight:{m[2]}}}')
FACES = "\n".join(faces)


def fz(p):
    d = DUOS[p["typo"]["duo"]]
    (ts, _, tw, tr), (xs, _, xw) = d["titre"], d["texte"]
    return f"--ft:'{ts}';--fw:{tw};--tr:{tr}em;--fx:'{xs}';--xw:{xw}"


def pal_vars(p):
    c = p["couleurs"]
    return (f"--bg:{c['fond']};--sf:{c['surface']};--ink:{c['texte']};--mut:{c['texte_doux']};--btn:{c['primaire']};"
            f"--btnt:{p['sur_primaire']};--sec:{c['secondaire']};--sect:{p['sur_secondaire']};--acc:{c['accent']};"
            f"--acct:{p['sur_accent']};{fz(p)}")


# ------------------------------------------------------------------ illustrations
MOTIF = {"ARCH": "arche", "IMMO": "arche", "HOTL": "arche", "RELI": "arche", "UNIV": "arche", "DECO": "arche",
         "BTPC": "rayures", "LOGI": "rayures", "AUTO": "rayures", "ARTI": "rayures", "SPRT": "rayures",
         "ENER": "soleil", "AGRI": "soleil", "VOYG": "soleil", "BIOE": "feuille", "NUTR": "feuille",
         "MUSI": "onde", "BARL": "onde", "GAME": "onde", "MEDI": "lettre", "JURI": "lettre", "COMP": "courbe",
         "FORM": "lettre", "LANG": "lettre", "ECOL": "lettre", "ENFA": "pastilles", "EVNT": "pastilles"}
MOTIF_FAM = {"Tech & numérique": "courbe", "Finance, droit & conseil": "courbe", "Santé & bien-être": "feuille",
             "Éducation & formation": "lettre", "Restauration & alimentation": "assiette",
             "Mode, beauté & lifestyle": "pastilles", "Bâtiment, industrie & mobilité": "arche",
             "Tourisme, culture & événementiel": "soleil", "Commerce, services & société": "pastilles"}


def art(p, w=460, h=420):
    c = p["couleurs"]
    S, B, A, I, F = c["secondaire"], c["primaire"], c["accent"], c["texte"], c["fond"]
    k = MOTIF.get(p["code_secteur"], MOTIF_FAM[p["famille"]])
    n = int(p["id"][-2:])
    if k == "arche":
        x = (f'<circle cx="{w - 90}" cy="90" r="44" fill="{A}"/>'
             + "".join(f'<path d="M{60 + i * 120},{h - 40} v-150 a50,50 0 0 1 100,0 v150z" fill="{[F, I, B][i % 3]}"/>' for i in range(3))
             + f'<rect x="40" y="{h - 44}" width="{w - 80}" height="8" fill="{I}"/>')
    elif k == "rayures":
        st = "".join(f'<path d="M{i * 46},{h} l40,-60 h24 l-40,60z" fill="{I}"/>' for i in range(-1, 14))
        x = (f'<rect x="70" y="60" width="16" height="{h - 120}" fill="{I}"/><rect x="70" y="60" width="300" height="14" fill="{I}"/>'
             f'<line x1="330" y1="74" x2="330" y2="170" stroke="{I}" stroke-width="3"/><rect x="290" y="170" width="90" height="70" fill="{B}"/>'
             f'<rect x="200" y="230" width="190" height="{h - 290}" fill="{F}"/><rect x="150" y="270" width="70" height="{h - 330}" fill="{A}"/>' + st)
    elif k == "soleil":
        x = (f'<circle cx="{w / 2}" cy="{h * .55}" r="{min(w, h) * .3}" fill="{A}"/><rect x="0" y="{h * .55}" width="{w}" height="{h}" fill="{B}"/>'
             + "".join(f'<rect x="0" y="{h * .55 + 18 + i * 26}" width="{w}" height="{8 - i}" fill="{F}"/>' for i in range(6)))
    elif k == "feuille":
        x = (f'<ellipse cx="{w * .42}" cy="{h * .5}" rx="{w * .26}" ry="{h * .4}" fill="{F}" transform="rotate(-24 {w * .42} {h * .5})"/>'
             f'<path d="M{w * .3},{h * .85} Q{w * .45},{h * .5} {w * .55},{h * .16}" stroke="{I}" stroke-width="5" fill="none"/>'
             f'<circle cx="{w * .76}" cy="{h * .3}" r="46" fill="{A}"/><circle cx="{w * .72}" cy="{h * .75}" r="26" fill="{B}"/>')
    elif k == "onde":
        x = "".join(f'<rect x="{w / 2 - 200 + i * 25}" y="{h / 2 - hh / 2}" width="14" height="{hh}" rx="7" fill="{[I, B, A][i % 3]}"/>'
                    for i, hh in enumerate([40, 90, 150, 220, 160, 280, 200, 120, 240, 170, 90, 60, 130, 70, 30, 50]))
    elif k == "lettre":
        d = DUOS[p["typo"]["duo"]]
        ch = {"JURI": "§", "MEDI": "«", "COMP": "%"}.get(p["code_secteur"], "Aa")
        x = (f'<rect x="{w * .55}" y="40" width="{w * .38}" height="{w * .38}" fill="{A}"/>'
             f'<text x="30" y="{h - 70}" font-family="{d["titre"][0]}" font-weight="{d["titre"][2]}" font-size="{min(w, h) * .7}" '
             f'fill="{I}">{ch}</text><circle cx="{w * .8}" cy="{h - 70}" r="34" fill="{B}"/>')
    elif k == "courbe":
        base = [20, 60, 45, 110, 90, 170, 150, 230, 215, 260]
        pts = [h - 90 - v * (h / 420) for v in base[n % 3:n % 3 + 8]]
        sx = (w - 80) / 7
        pl = " ".join(f"{40 + i * sx:.0f},{y:.0f}" for i, y in enumerate(pts))
        cols = "".join(f'<rect x="{40 + i * sx - 12:.0f}" y="{y + 18:.0f}" width="24" height="{h - 60 - y - 18:.0f}" fill="{F}"/>' for i, y in enumerate(pts))
        x = (cols + f'<polyline points="{pl}" fill="none" stroke="{I}" stroke-width="6" stroke-linejoin="round"/>'
             f'<circle cx="{40 + 7 * sx:.0f}" cy="{pts[-1]:.0f}" r="14" fill="{A}"/><rect x="40" y="{h - 60}" width="{w - 70}" height="4" fill="{I}"/>')
    elif k == "assiette":
        R = min(w, h) * .4
        x = (f'<circle cx="{w / 2}" cy="{h / 2}" r="{R}" fill="{F}"/><circle cx="{w / 2}" cy="{h / 2}" r="{R * .74}" fill="{I}"/>'
             f'<ellipse cx="{w / 2 - 30}" cy="{h / 2 - 20}" rx="{R * .36}" ry="{R * .2}" fill="{A}" transform="rotate(-20 {w / 2} {h / 2})"/>'
             f'<ellipse cx="{w / 2 + 40}" cy="{h / 2 + 30}" rx="{R * .3}" ry="{R * .17}" fill="{B}" transform="rotate(25 {w / 2} {h / 2})"/>'
             f'<circle cx="{w / 2 + 50}" cy="{h / 2 - 50}" r="10" fill="{F}"/>')
    else:  # pastilles
        cells, cw = [], (w - 40) / 4
        ch_ = (h - 40) / 4
        for i in range(4):
            for j in range(4):
                col = [F, A, B, I][(i + j + n) % 4]
                cx, cy = 20 + j * cw, 20 + i * ch_
                cells.append(f'<rect x="{cx:.0f}" y="{cy:.0f}" width="{cw - 4:.0f}" height="{ch_ - 4:.0f}" fill="{col}"/>')
                inner = [A, I, F, B][(i * 2 + j + n) % 4]
                if inner != col:
                    cells.append(f'<circle cx="{cx + cw / 2:.0f}" cy="{cy + ch_ / 2:.0f}" r="{min(cw, ch_) * .26:.0f}" fill="{inner}"/>' if (i + j) % 2
                                 else f'<path d="M{cx + cw / 2:.0f},{cy + ch_ * .16:.0f} l{cw * .3:.0f},{ch_ * .66:.0f} h-{cw * .6:.0f}z" fill="{inner}"/>')
        x = "".join(cells)
    return f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" style="background:{S}">{x}</svg>'


# ------------------------------------------------------------------ maquettes (dessinées en 1200×760)
def copy(p):
    m, t, s, c1, c2 = COPY[p["code_secteur"]]
    return m[int(p["id"][-2:]) % 3], t.replace("'", "’"), s.replace("'", "’"), c1.replace("'", "’"), c2.replace("'", "’")


AR = '<svg class="ar" viewBox="0 0 16 10"><path d="M0 5h14M10 1l4 4-4 4" stroke="currentColor" fill="none" stroke-width="1.7"/></svg>'


def nav(m, c1):
    return (f'<nav><b class="logo">{e(m)}</b><span class="lk"><span>Accueil</span><span>Services</span><span>À propos</span>'
            f'<span>Contact</span></span><span class="nb">{e(c1)}</span></nav>')


def mock(p, tpl=None):
    m, t, s, c1, c2 = copy(p)
    tpl = int(p["id"][-2:]) % 4 if tpl is None else tpl
    btns = f'<div class="bt"><span class="b1">{e(c1)}{AR}</span><span class="b2">{e(c2)}</span></div>'
    if tpl == 0:
        body = (f'<section class="hero"><div><h1>{t}</h1><p>{e(s)}</p>{btns}</div><div class="art">{art(p)}</div></section>'
                f'<div class="word">{e(m)}</div><section class="band"><span class="k">01 — {e(c2)}</span>'
                f'<span class="n"><b>12</b><i>ans d’expérience</i></span><span class="n"><b>480+</b><i>clients</i></span>'
                f'<span class="n"><b>4,9/5</b><i>note moyenne</i></span></section>')
    elif tpl == 1:
        body = (f'<section class="split"><div class="l"><span class="kk">{e(p["secteur"])}</span><h1>{t}</h1><p>{e(s)}</p>{btns}</div>'
                f'<div class="r">{art(p, 520, 660)}<div class="float"><b>4,9</b><span>sur 5 · 312 avis</span></div></div></section>')
    elif tpl == 2:
        cards = "".join(f'<div class="cd"><i class="sh{j}"></i><b>{lab}</b><span>{txt}</span></div>' for j, (lab, txt) in enumerate(
            [("Sur mesure", "Une réponse pensée pour vous."), ("Rapide", "Un premier retour en 48 h."), ("Proche", "Une équipe qui répond.")]))
        body = (f'<section class="edito"><span class="kk">{e(m)} · {e(p["secteur"])}</span><h1>{t.replace("<br>", " ")}</h1>'
                f'<p>{e(s)}</p>{btns}</section><section class="cards">{cards}</section>')
    else:
        words = '<i class="sep"></i>'.join(e(w) for w in [c2, p["secteur"], c1, m] * 3)
        body = (f'<section class="hero"><div><h1>{t}</h1><p>{e(s)}</p>{btns}</div><div class="obj"><div class="dev">'
                f'<span>{e(m)}</span><b>{e(c1)}</b><div class="row"><i></i><i></i><i></i></div><span class="pill">{e(c2)}{AR}</span></div>'
                f'<i class="dot1"></i><i class="dot2"></i></div></section><section class="marq">{words}</section>')
    return f'<div class="site t{tpl}" style="{pal_vars(p)}">{nav(m, c1)}{body}</div>'


# ------------------------------------------------------------------ fiche palette
ROLES5 = [("fond", "Fond", None), ("secondaire", "Section", "sur_secondaire"), ("texte", "Texte", None),
          ("primaire", "Bouton", "sur_primaire"), ("accent", "Accent", "sur_accent")]


def chip_ink(h):
    return "#FFFDF8" if contrast("#FFFDF8", h) > contrast("#15120F", h) else "#15120F"


def card(p):
    c, pr, t = p["couleurs"], p["proportions"], p["typo"]
    d = DUOS[t["duo"]]
    sw = ""
    for key, lab, on in ROLES5:
        h = c[key]
        sub = f'<small>texte dessus {p[on]}</small>' if on else ""
        sw += (f'<div class="sw"><div class="chip" style="background:{h};color:{chip_ink(h)}">{pr[key]} %</div>'
               f'<b>{lab}</b><i>{e(p["noms"][key])}</i><code>{h}</code>{sub}</div>')
    k = p["contrastes"]
    hors = ' · <span class="hs">Hors des sentiers</span>' if p["audacieuse"] else ""
    same = d["texte"][1] == d["titre"][1]
    return f'''<article class="pal">
  <div class="top"><div class="mw">{mock(p)}</div>
    <div class="side"><div class="pid">{p["id"]} · {p["sol_nom"]} · {p["ambiance"]}{hors}</div>
      <h3>{e(p["nom"])}</h3><p class="eff">{e(p["effet"])}</p>
      <div class="duo"><span>Polices</span><b style="font-family:'{d["titre"][0]}';font-weight:{d["titre"][2]}">{t["titre"]}</b>
        <em style="font-family:'{d["texte"][0]}'">{"même famille pour le texte" if same else "+ " + t["texte"] + " pour le texte"}</em></div>
      <p class="rec">{e(p["recette"])}</p></div></div>
  <div class="sws">{sw}<div class="sw extra"><b>Surface</b><code>{c["surface"]}</code><b>Texte doux</b><code>{c["texte_doux"]}</code></div></div>
  <div class="meta"><span>Contrastes : texte {k["texte_fond"]}:1 · section {k["section"]}:1 · bouton {k["bouton"]}:1 · texte doux {k["texte_doux"]}:1</span>
    <span>{p["harmonie_nom"]}</span></div>
</article>'''


# ------------------------------------------------------------------ pages
def page(cls, inner, head_l="", head_r=""):
    hd = f'<header class="ph"><span>{head_l}</span><span>{head_r}</span></header>' if head_l or head_r else ""
    return f'<section class="page {cls}">{hd}{inner}</section>'


COVER_IDS = (("REST-03", 1), ("BTPC-02", 0), ("FINT-01", 3))


def cover():
    global COVER
    COVER = [(next(p for p in PALS if p["id"] == i), t) for i, t in COVER_IDS]
    tiles = "".join(f'<i style="background:{p["couleurs"]["fond"]}"></i>' for p in PALS)
    return page("cover", f'''<div class="mosaic">{tiles}</div>
  <div class="cv"><div class="kick">Couleurs + polices pour le web, les applis et les marques</div>
  <h1>NUANCES</h1>
  <p>{N} palettes sur de vrais fonds de couleur, chacune livrée avec son duo de polices. Pour que votre site
  ne ressemble plus à tous les sites générés par l’IA.</p>
  <div class="nums"><span><b>{N}</b>palettes</span><span><b>{N_SECT}</b>secteurs</span><span><b>{len(DUOS)}</b>duos de polices</span><span><b>4</b>types de fond</span></div>
  <div class="cvm">{"".join(f'<div class="mw">{mock(q, t)}</div>' for q, t in COVER)}</div>
  <div class="foot">HEX · RGB · HSL · CMJN · CSS · Tailwind · liens Google Fonts — contrastes vérifiés (WCAG) — usage commercial inclus</div></div>''')


def ex(code, sol):
    ps = [p for p in PALS if p["code_secteur"] == code and p["sol"] == sol]
    return ps[0] if ps else next(p for p in PALS if p["sol"] == sol)


def guide():
    a = ex("REST", "champ")
    byid = {p["id"]: p for p in PALS}
    sols = [byid[i] for i in ("BTPC-02", "SPAA-07", "FINT-01", "SAAS-04")]
    sol_blocks = "".join(f'''<div class="solx"><div class="mw">{mock(q, [0, 1, 3, 2][i])}</div>
      <div><b>{q["sol_nom"]}</b><p>{e(q["sol_desc"])}</p><small>{sum(1 for x in PALS if x["sol"] == q["sol"])} palettes · exemple {q["id"]}</small></div></div>'''
                         for i, q in enumerate(sols))
    ca = a["couleurs"]
    roles = "".join(f'<tr><td><i style="background:{ca[k]}"></i></td><td><b>{lab}</b></td><td>{txt}</td></tr>' for k, lab, txt in [
        ("fond", "Fond", "La couleur dominante (45 à 55 % de l’écran). Dans NUANCES, c’est elle qui porte l’identité : elle est vraiment colorée."),
        ("secondaire", "Section", "Le deuxième grand aplat : bandeaux, sections alternées, pied de page. Il se distingue du fond par sa clarté."),
        ("texte", "Texte", "Titres et paragraphes. Jamais un noir ni un blanc purs : une teinte accordée au fond."),
        ("primaire", "Bouton", "L’action principale. Une seule couleur pour tous les boutons d’appel à l’action."),
        ("accent", "Accent", "La touche (5 %) : badge, prix, notification. Une ou deux fois par écran, pas plus."),
        ("surface", "Surface", "Cartes et champs de formulaire : un léger décalage du fond, pour séparer sans trait ni ombre."),
        ("texte_doux", "Texte doux", "Légendes, dates, textes secondaires. Toujours lisible (4,5:1 minimum)."),
    ])
    props = "".join(f'<i style="flex:{a["proportions"][k]};background:{ca[k]};color:{chip_ink(ca[k])}">{a["proportions"][k]} %</i>'
                    for k in ("fond", "secondaire", "texte", "primaire", "accent"))
    cl = "".join(f'<span style="background:{h}">{h}</span>' for h in ["#6366F1", "#8B5CF6", "#3B82F6", "#EC4899", "#64748B", "#0F172A"])
    return "".join([
        page("text", f'''<div class="kick">Bienvenue</div><h2>Pourquoi NUANCES ?</h2>
  <p class="lead">Demandez un site à une intelligence artificielle : vous obtiendrez en quelques secondes une page sur fond
  presque blanc (ou presque noir), avec un bouton violet, un dégradé bleu-rose et la police Inter. <b>Tous ces sites se
  ressemblent</b>, et vos clients le voient.</p>
  <p>NUANCES fait l’inverse. Ici, le fond lui-même est une couleur : orange chantier, vert pistache, rouge piment, vert nuit.
  Chaque palette est montrée sur un faux site réaliste et livrée avec <b>son duo de polices</b>, choisi pour le métier et
  vérifié pour le français. Vous choisissez, vous copiez, et votre marque a enfin sa propre allure.</p>
  <div class="cols3"><div class="box"><b>{N}</b>palettes, toutes différentes : {N} fonds uniques, aucune couleur « par défaut ».</div>
  <div class="box"><b>{len(DUOS)}</b>duos de polices gratuites (Google Fonts), un par palette, avec le lien prêt à copier.</div>
  <div class="box"><b>100 %</b>des palettes vérifiées : texte, sections et boutons conformes à la norme d’accessibilité WCAG.</div></div>
  <h3>Ce que contient votre pack</h3><ul class="check">
  <li><b>Ce guide PDF</b> : les {N} palettes sur maquettes, le chapitre typographie et le mode d’emploi.</li>
  <li><b>palettes.csv</b> : le tableau complet à filtrer dans Excel ou Google Sheets (secteur, type de fond, police…).</li>
  <li><b>codes-detailles.csv</b> : chaque couleur en HEX, RGB, HSL et CMJN, pour Canva, Photoshop ou l’imprimeur.</li>
  <li><b>palettes.css</b> et <b>tailwind-palettes.js</b> : couleurs et polices à coller dans votre code.</li>
  <li><b>palettes.json</b> : pour les développeurs et les outils no-code.</li></ul>''', "NUANCES · Guide", "01"),
        page("text", f'''<div class="kick">Mode d’emploi</div><h2>Comment lire une palette</h2>
  <p>Chaque palette donne <b>7 couleurs avec un rôle précis</b> et, pour chaque aplat, la couleur à utiliser pour écrire dessus
  (« texte dessus »). C’est ce qui sépare « 5 jolies couleurs » d’une palette qu’on peut vraiment appliquer à un site.</p>
  <table class="roles">{roles}</table>
  <div class="kick">Exemple de fiche · {a["id"]} — telle que vous la trouverez dans la bibliothèque</div>
  {card(a)}
  <p class="muted small">Les pourcentages sur les pastilles indiquent la part d’écran conseillée. « Texte dessus » : la couleur à utiliser pour écrire sur cet aplat.</p>''', "NUANCES · Guide", "02"),
        page("text", f'''<div class="kick">La grande différence</div><h2>Les 4 types de fond</h2>
  <p>Un site généré a presque toujours un fond blanc ou noir. NUANCES en propose quatre, choisis selon l’ambiance du secteur :
  {sum(1 for x in PALS if x["sol"] != "papier")} palettes sur {N} ont un fond franchement coloré.</p><div class="sols">{sol_blocks}</div>''', "NUANCES · Guide", "03"),
        page("text", f'''<div class="kick">Les règles d’or</div><h2>Les proportions</h2>
  <div class="bar6">{props}</div>
  <p>Fond environ 50 %, section 20 à 30 %, puis texte et bouton, et seulement 5 % d’accent. Respectez ces parts et n’importe quelle
  palette paraîtra professionnelle. Un accent qui apparaît partout ne signale plus rien.</p>
  <h2>Le contraste, simplement</h2>
  <p>Le contraste mesure la différence de luminosité entre un texte et son fond (de 1:1, illisible, à 21:1). La norme
  d’accessibilité WCAG demande <b>4,5:1</b> pour le texte courant. Dans NUANCES : texte sur fond coloré <b>5,5:1 minimum</b>,
  sur fond teinté, profond ou papier <b>9:1 minimum</b>, texte sur section, bouton et accent <b>4,5:1 minimum</b>.</p>
  <h2>Pourquoi les sites IA se ressemblent</h2>
  <div class="cliche">{cl}</div>
  <p>Ces teintes sont les couleurs par défaut des bibliothèques de code qu’utilisent les générateurs. Ajoutez la police Inter,
  un fond quasi blanc et un titre en dégradé : vous avez le « site IA ». NUANCES écarte ces couleurs et leurs voisines, les fonds
  lavande, le duo bleu marine + doré, le bouton terracotta sur fond crème, et les polices réflexes (Inter, Poppins,
  Montserrat, Playfair).</p>
  <h2>Choisir en 4 questions</h2><ol class="steps">
  <li><b>Mon secteur ?</b> Le sommaire vous mène aux 10 palettes de votre métier.</li>
  <li><b>Quelle émotion ?</b> Énergie : fond coloré. Douceur : fond teinté. Prestige : fond profond. Sobriété : papier + aplat.</li>
  <li><b>Quelle voix ?</b> Regardez le duo de polices : il donne le ton autant que les couleurs.</li>
  <li><b>Et mes concurrents ?</b> S’ils sont tous bleus, prenez une palette « Hors des sentiers ».</li></ol>''', "NUANCES · Guide", "04"),
    ])


def typo_rules():
    items = "".join(f'<div class="rg"><span>{i + 1:02d}</span><b>{a}</b><p>{b}</p></div>' for i, (a, b) in enumerate(REGLES))
    duos = "".join(f'<div class="dmini"><div style="font-family:\'{d["titre"][0]}\';font-weight:{d["titre"][2]}">{d["titre"][1]}</div>'
                   f'<small style="font-family:\'{d["texte"][0]}\'">{"même famille" if d["texte"][1] == d["titre"][1] else "+ " + d["texte"][1]}</small>'
                   f'<em>{k.title()}</em></div>' for k, d in DUOS.items())
    return page("text rules", f'''<div class="kick">Chapitre typographie</div>
  <h2 class="big">Une couleur sans la bonne police,<br>c’est un costume avec des tongs.</h2>
  <p class="lead">Chaque palette NUANCES est livrée avec un duo de polices choisi pour son métier, gratuit sur Google Fonts et
  vérifié caractère par caractère pour le français. Voici les six règles qui évitent l’effet « site fait par une IA ».</p>
  <div class="rgs">{items}</div><div class="kick">Les {len(DUOS)} duos</div><div class="dms">{duos}</div>''', "NUANCES · Typographie", "05")


def duo_page(k, d, i):
    users = [p for p in PALS if p["typo"]["duo"] == k]
    p = users[0]
    trio, vus = [], set()
    for q in users[1:]:  # trois autres palettes, de préférence sur des fonds et des secteurs différents
        if (q["sol"], q["code_secteur"]) not in vus and q["sol"] not in {x["sol"] for x in trio}:
            trio.append(q); vus.add((q["sol"], q["code_secteur"]))
    for q in users[1:]:
        if len(trio) < 3 and q not in trio:
            trio.append(q)
    trio = trio[:3]
    minis = "".join(f'<div class="mini"><div class="mw">{mock(q, j % 4 if j != 1 else 2)}</div><small>{q["id"]} · {q["sol_nom"]}</small></div>'
                    for j, q in enumerate(trio))
    c = p["couleurs"]
    (ts, tn, tw, tr), (xs, xn, xw) = d["titre"], d["texte"]
    T, X = f"font-family:'{ts}';font-weight:{tw}", f"font-family:'{xs}';font-weight:{xw}"
    secteurs = sorted({q["secteur"] for q in users})
    m, t, s, c1, c2 = copy(p)
    t1 = t.replace("<br>", " ")
    num = (f'<p class="num">Montants en {d["chiffres"][1]} : <b style="font-family:\'{d["chiffres"][0]}\';font-weight:{d["chiffres"][2]}">'
           f'248 500 F · 12 750,00 €</b></p>') if "chiffres" in d else ""
    duo_txt = f"{tn}, une seule famille" if tn == xn else f"{tn} + {xn}"
    return page("text tp", f'''
  <div class="spec" style="background:{c["fond"]};color:{c["texte"]}"><div class="aa" style="{T};letter-spacing:{tr}em">Aa</div>
    <div class="smeta"><small>Duo {i:02d} · {k.title()} · titres</small><div class="fn" style="{T}">{tn}</div><p>{d["caractere"]}</p>
    <div class="gl" style="{T}">ABCDÉÈÀÇŒ<br>abcdeéèàçœ 0123456789</div></div></div>
  <div class="spec2"><div><small>{"Texte · même famille" if tn == xn else "Texte"}</small><div class="fn2" style="{X}">{xn}</div>
    <p class="sample" style="{X}">{e(s)} « Des lettres bien choisies se lisent avant même d’être lues. » 0123456789 € FCFA</p>{num}</div>
    <div class="action" style="background:{c["secondaire"]};color:{p["sur_secondaire"]}"><small style="{X}">Le duo en action · {p["id"]}</small>
      <div class="h" style="{T};letter-spacing:{tr}em">{t1}</div><p style="{X}">{e(s)}</p>
      <span class="pill" style="{X};background:{c["primaire"]};color:{p["sur_primaire"]}">{e(c1)}{AR}</span></div></div>
  <div class="why"><div><div class="kick">Pourquoi ce duo · {duo_txt}</div><p>{d["pourquoi"]}</p>
      <p class="reg"><b>Réglages conseillés ·</b> {d["reglages"]}</p><div class="avoid"><b>À éviter ·</b> {d["eviter"]}</div></div>
    <div><div class="kick">Utilisé dans {len(users)} palettes</div><p class="users">{" · ".join(e(x) for x in secteurs)}</p>
      <pre>&lt;link href="{e(lien_google(d))}" rel="stylesheet"&gt;
h1, h2 {{ font-family: "{tn}"; font-weight: {tw}; letter-spacing: {tr}em; }}
body {{ font-family: "{xn}"; line-height: 1.5; }}</pre></div></div>
  <div class="trio"><div class="kick">Le même duo sur trois autres palettes</div><div class="minis">{minis}</div></div>
  <div class="scale"><div class="kick">L’échelle : peu de tailles, bien espacées</div>
    <div class="sc"><em>Affiche · 96 px</em><span style="{T};font-size:28pt;letter-spacing:{tr}em">{e(m)}</span></div>
    <div class="sc"><em>Titre · 48 px</em><span style="{T};font-size:16pt;letter-spacing:{tr}em">{t1}</span></div>
    <div class="sc"><em>Texte · 17 px</em><span style="{X};font-size:9.5pt">{e(s)}</span></div>
    <div class="sc"><em>Légende · 13 px</em><span style="{X};font-size:7.5pt;letter-spacing:.12em;text-transform:uppercase">{e(c2)} · {e(p["secteur"])}</span></div></div>
''', "NUANCES · Typographie", f"Duo {i:02d} / {len(DUOS)}")


def usage():
    b = ex("CAFE", "teinte")
    cb, t, i = b["couleurs"], b["typo"], b["id"].lower()
    return "".join([
        page("text", f'''<div class="kick">Utiliser les codes</div><h2>Du guide à votre site</h2>
  <div class="code-t">Site web (HTML + CSS)</div>
  <pre>&lt;link href="{e(t["google"])}" rel="stylesheet"&gt;
&lt;link rel="stylesheet" href="palettes.css"&gt;
&lt;body class="palette-{i}"&gt;
h1, h2 {{ font-family: var(--police-titres); }}
body {{ font-family: var(--police-texte); background: var(--fond); color: var(--texte); }}
.section {{ background: var(--secondaire); color: var(--sur-secondaire); }}
.bouton {{ background: var(--primaire); color: var(--sur-primaire); }}</pre>
  <div class="code-t">Tailwind CSS</div>
  <pre>const {{ palettes, polices }} = require('./tailwind-palettes.js');
theme: {{ extend: {{ colors: {{ marque: palettes['{i}'] }},
  fontFamily: {{ titres: polices['{i}'].titres, texte: polices['{i}'].texte }} }} }}
&lt;section class="bg-marque-fond text-marque-texte font-texte"&gt;&lt;h1 class="font-titres"&gt;…</pre>
  <div class="code-t">Avec une IA (ChatGPT, Claude, Lovable, Bolt…) : copiez ce message</div>
  <pre class="wrap">Crée mon site avec UNIQUEMENT ces couleurs et ces polices, sans dégradé, sans violet, sans la police Inter :
fond de page {cb["fond"]} (texte {cb["texte"]}, texte secondaire {cb["texte_doux"]}), sections alternées {cb["secondaire"]} (texte {b["sur_secondaire"]}),
boutons {cb["primaire"]} (texte {b["sur_primaire"]}), cartes {cb["surface"]}, accent {cb["accent"]} sur 5 % de la page maximum.
Titres en {t["titre"]} (graisse {t["titre_graisse"]}, lettres légèrement resserrées), texte en {t["texte"]}.
Aucun mot en italique, en couleur ou souligné au milieu d’un titre.</pre>
  <div class="code-t">Canva, Figma, Photoshop</div>
  <p>Ouvrez <b>codes-detailles.csv</b> et ajoutez les codes HEX de votre palette à votre kit de marque. Les {len(DUOS)} duos sont des
  polices Google : la plupart sont déjà proposées dans Canva et Figma. Sinon, téléchargez-les gratuitement sur fonts.google.com et
  importez-les (Canva Pro), ou prenez un autre duo conseillé pour votre secteur.</p>''', "NUANCES · Utilisation", "06"),
        page("text", '''<div class="kick">Aller plus loin</div><h2>Rendre votre palette 100 % unique</h2>
  <p>Peur qu’un autre acheteur choisisse la même ? Trois retouches de trois minutes qui gardent l’harmonie :</p><ol class="steps">
  <li><b>Décalez la teinte.</b> En mode HSL, décalez la teinte (H) de 5 à 10° sur le fond, la section et l’accent.</li>
  <li><b>Changez de duo.</b> Chaque secteur a trois duos conseillés : gardez les couleurs, prenez un autre duo. L’allure change complètement.</li>
  <li><b>Inversez fond et section.</b> La section devient le fond et inversement : reprenez simplement la couleur « texte dessus ».</li></ol>
  <h2>Et avec vos photos ?</h2>
  <p>Les maquettes de ce guide utilisent des illustrations simples pour montrer la palette sans distraction. Sur votre vrai site,
  vos photos prendront leur place. Deux règles : <b>ne teintez pas vos photos avec la couleur de la marque</b> (gardez-les
  naturelles, ou appliquez le même traitement à toutes, par exemple un duotone fond + texte), et posez-les sur l’aplat
  « section » plutôt que directement sur le fond coloré : la page reste calme.</p>
  <h2>À vous de jouer</h2><ul class="check">
  <li>Hésitez entre deux palettes ? Testez-les sur la seule page d’accueil et demandez l’avis de trois clients.</li>
  <li>Gardez la même palette et les mêmes polices partout : site, réseaux sociaux, flyers, cartes de visite.</li>
  <li>Pour l’impression, utilisez les valeurs CMJN et demandez un bon à tirer : les couleurs varient d’une machine à l’autre.</li></ul>
  <p class="muted small">Licence : utilisation illimitée pour vos projets et ceux de vos clients (sites, applications, logos, supports).
  Les polices sont sous licence libre (SIL Open Font License) : gratuites, y compris pour un usage commercial.
  La revente ou le partage du guide et des fichiers, en tout ou en partie, est interdit.</p>''', "NUANCES · Utilisation", "07"),
    ])


def sommaire():
    toc = "".join(f"<div class='toc-f'><h4>{e(f)}</h4>" + "".join(
        f"<div class='toc-s'><span>{e(s)}</span><span class='dots'></span><span>{ps[0]['id'][:4]}</span></div>"
        for s, ps in secs.items()) + "</div>" for f, secs in by_family.items())
    return page("text", f'''<div class="kick">Sommaire</div><h2>{N_SECT} secteurs, {len(by_family)} familles</h2>
  <p class="muted">Chaque secteur propose 10 palettes : 7 dans les ambiances typiques du métier, 3 « hors des sentiers ».
  Retrouvez une palette par son code (ex. REST-03) dans ce guide ou dans palettes.csv.</p><div class="toc">{toc}</div>''', "NUANCES", "Sommaire")


def body():
    out = []
    for fi, (fam, secs) in enumerate(by_family.items(), 1):
        tiles = "".join(f'<i style="background:{p["couleurs"]["fond"]}"></i>' for s in secs.values() for p in s)
        names = "".join(f"<li>{e(s)}</li>" for s in secs)
        out.append(f'<section class="page divider"><div class="dn">{fi:02d}</div><h2>{e(fam)}</h2><ul>{names}</ul><div class="dt">{tiles}</div></section>')
        for sect, ps in secs.items():
            code = ps[0]["code_secteur"]
            duos = " · ".join(f'<b style="font-family:\'{DUOS[k]["titre"][0]}\';font-weight:{DUOS[k]["titre"][2]}">{DUOS[k]["titre"][1]}</b>'
                              for k in DUOS_SECT[code])
            for k in range(0, len(ps), 2):
                head = (f'<header class="sh"><h2>{e(sect)}</h2><p>Idéal pour : {e(ps[0]["ideal"])}<br>'
                        f'Polices conseillées : {duos}</p></header>' if k == 0 else "")
                hd = f'<header class="ph"><span>{e(fam)} · {e(sect)}</span><span>{ps[k]["id"]} – {ps[min(k + 1, len(ps) - 1)]["id"]}</span></header>'
                out.append(f'<section class="page pals">{hd}{head}{"".join(card(p) for p in ps[k:k + 2])}</section>')
    return "\n".join(out)


CSS = FACES + "\n" + (ROOT / "style.css").read_text(encoding="utf-8")

if __name__ == "__main__":
    duos = "".join(duo_page(k, d, i + 1) for i, (k, d) in enumerate(DUOS.items()))
    doc = (f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>NUANCES — {N} palettes et {len(DUOS)} duos de polices</title>'
           f'<style>{CSS}</style></head><body>{cover()}{guide()}{typo_rules()}{duos}{usage()}{sommaire()}{body()}</body></html>')
    (OUT / "nuances.html").write_text(doc, encoding="utf-8")
    print("HTML écrit :", OUT / "nuances.html", "—", doc.count('<section class="page'), "pages")
