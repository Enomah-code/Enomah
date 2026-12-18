"""NUANCES v2 — construit le guide PDF (HTML imprimé par rendu.js).

Pages : couverture, guide, typographie (règles + 32 duos), utilisation, sommaire,
puis 9 familles / 62 secteurs / 620 palettes (2 par page).
Usage : python3 construire_pdf.py && node rendu.js
"""
import colorsys
import json
import re
import unicodedata
from collections import OrderedDict
from html import escape as e
from pathlib import Path

from colorlib import contrast, hex_to_oklch, oklch_to_hex
import sys
import maquettes as MQ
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
    # police des petits titres (prix, noms d'articles) : les polices d'affiche très larges ou très fines y deviennent illisibles
    aff = ts in AFFICHE_SEULE
    fs, fsw, fst = (xs, 700, 0) if aff else (ts, tw, tr)
    return f"--ft:'{ts}';--fw:{tw};--tr:{tr}em;--fx:'{xs}';--xw:{xw};--fs:'{fs}';--fsw:{fsw};--fst:{fst}em"


AFFICHE_SEULE = {"unbounded", "dela-gothic-one", "shrikhand", "caprasimo", "archivo-black", "syne", "anton", "bebas-neue",
                 "big-shoulders-display", "instrument-serif", "libre-caslon-display", "darker-grotesque"}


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


# ------------------------------------------------------------------ photos (Wikimedia Commons, licences libres)
PHOTO_DIR = Path(__file__).parent / "photos"
PHOTO_URL = "../photos-pdf/"  # copies allégées pour le PDF (voir alleger_photos), chemin vu depuis livrables/ ; visuels.py le remplace


def alleger_photos(larg=720, q=70):
    """Copies des photos à 720 px de large : une maquette n’en affiche que 50 à 100 mm, le PDF reste léger."""
    from PIL import Image
    dst = ROOT / "photos-pdf"
    dst.mkdir(exist_ok=True)
    for f in (ROOT / "photos").glob("*.jpg"):
        g = dst / f.name
        if g.exists() and g.stat().st_mtime >= f.stat().st_mtime:
            continue
        im = Image.open(f).convert("RGB")
        if im.width > larg:
            im = im.resize((larg, round(im.height * larg / im.width)), Image.LANCZOS)
        im.save(g, "JPEG", quality=q, optimize=True, progressive=False)
CREDITS = json.loads((PHOTO_DIR / "credits.json").read_text(encoding="utf-8")) if (PHOTO_DIR / "credits.json").exists() else {}


def variantes(code):
    """Photos disponibles pour un métier : CODE, CODE-2, CODE-3…"""
    return sorted(k for k in CREDITS if (k == code or k.startswith(code + "-")) and k not in EXCLUES)


# Photos écartées après relecture : prélèvement d'urine pour la pharmacie, safari pour une agence qui vend Ouidah et Ganvié,
# prix en rands, bénévole flou à la tête coupée, équipe d'enfants européens, médecin sans tête, serveurs flous.
# Elles restent dans photos/ mais ne servent plus (voir photos/PHOTOS-A-REMPLACER.html).
EXCLUES = {"PHAR", "VOYG", "VOYG-2", "VOYG-3", "SUPR-3", "ONGA-4", "SPRT", "CLIN", "DATA"}


def desaccord_couleur(hexc, k):
    """0 = la couleur s'accorde avec la photo, 1 = elle jure : teinte vive placée à 55–150° des teintes vives
    dominantes de la photo (ni camaïeu, ni complémentaire franche)."""
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    vif = s * (1 - abs(l - .5) * 1.6)
    if vif < .25:
        return 0
    tot = sc = 0
    for part, ph, pl, ps in FOYERS[k]["couleurs"]:
        pv = ps * (1 - abs(pl - .5) * 1.6)
        if pv < .2:
            continue
        d = abs((h * 360 - ph + 180) % 360 - 180)
        sc += part * pv * (1 if 55 < d < 150 else .5 if (40 < d <= 55 or 150 <= d < 165) else 0)
        tot += part * pv
    return vif * sc / tot if tot else 0


# Couleurs de la palette posées contre la photo, et leur poids, selon la maquette.
VOISINES = {0: (("fond", .9), ("secondaire", .7)), 1: (("secondaire", 1), ("fond", .6)), 4: (("secondaire", .7),)}
ACCORD_MAX = .45  # au-delà, la photo jure avec la palette : on montre l'illustration aux couleurs de la palette


def desaccord(p, k, tpl):
    return max(w * desaccord_couleur(p["couleurs"][r], k) for r, w in VOISINES[tpl])


# Revue à l'œil de toutes les maquettes photo : là où la couleur posée contre la photo jure malgré le calcul
# (rose orchidée contre des tons chauds, cyan ou vert acide contre une photo terreuse…), on impose une autre
# photo du métier. (Plus aucune illustration abstraite quand le métier a une vraie photo.)
CHOIX_PHOTO = {
    "ONGA-09": "ONGA-4", "EVNT-09": "EVNT-3", "BTPC-09": "BTPC-2",
}


def photo_key(p):
    """La photo du métier qui s'accorde le mieux avec les couleurs de la palette (à égalité, on alterne)."""
    if p["id"] in CHOIX_PHOTO:
        return CHOIX_PHOTO[p["id"]]
    v = variantes(p["code_secteur"])
    if not v:
        return None
    n = int(p["id"][-2:])
    tpl = 4 if n in (2, 6) else n % 4
    if tpl not in VOISINES or not FOYERS:
        return v[n % len(v)]
    sc = {k: desaccord(p, k, tpl) for k in v}
    best = min(sc.values())  # même si les couleurs s'accordent mal, une vraie photo vaut mieux qu'une illustration abstraite
    proches = [k for k in v if sc[k] <= best + .08]
    return proches[n % len(proches)]


FOYERS = json.loads((PHOTO_DIR / "foyers.json").read_text(encoding="utf-8")) if (PHOTO_DIR / "foyers.json").exists() else {}


def tetes(f):
    """Zones à garder entières : chaque visage, élargi au crâne et aux cheveux (au-dessus) et au cou (en dessous)."""
    out = []
    for x0, y0, x1, y1 in f.get("visages", []):
        w, h = x1 - x0, y1 - y0
        out.append((max(0, x0 - .35 * w), max(0, y0 - .7 * h), min(1, x1 + .35 * w), min(1, y1 + .45 * h)))
    return sorted(out, key=lambda b: -(b[2] - b[0]) * (b[3] - b[1]))


def cadre(k, bw, bh, ax=.5, ay=.5, zmax=1.8, z=None):
    """Taille et position de la photo pour que sa zone nette remplisse le cadre bw×bh, centrée en (ax, ay),
    sans jamais couper une tête : les visages (du plus grand au plus petit) entrent entiers tant qu'ils tiennent."""
    f = FOYERS[k]
    W, H = f["W"], f["H"]
    x0, y0, x1, y1 = f["zone"]
    cx, cy = f["c"]
    s0 = max(bw / W, bh / H)
    if z is None:
        z = min(max(1.0, min(.94 * bw / ((x1 - x0) * W * s0), .94 * bh / ((y1 - y0) * H * s0))), zmax)
    tt = tetes(f)
    while True:
        iw, ih = W * s0 * z, H * s0 * z
        u = None  # union des têtes qui tiennent dans le cadre
        for b in tt:
            v = b if u is None else (min(u[0], b[0]), min(u[1], b[1]), max(u[2], b[2]), max(u[3], b[3]))
            if (v[2] - v[0]) * iw <= bw and (v[3] - v[1]) * ih <= bh:
                u = v
        if tt and u is None and z > 1.0:  # même la plus grande tête ne tient pas : on dézoome
            z = max(1.0, z - .1)
            continue
        break
    ox = min(max(cx * iw - ax * bw, 0), iw - bw)
    oy = min(max(cy * ih - ay * bh, 0), ih - bh)
    if u:
        ox = min(max(ox, u[2] * iw - bw), u[0] * iw)
        oy = min(max(oy, u[3] * ih - bh), u[1] * ih)
        ox, oy = min(max(ox, 0), iw - bw), min(max(oy, 0), ih - bh)
    return iw, ih, ox, oy


def fond(k, *a, **kw):
    iw, ih, ox, oy = cadre(k, *a, **kw)
    return f"background-image:url({PHOTO_URL}{k}.jpg);background-size:{iw:.0f}px {ih:.0f}px;background-position:{-ox:.0f}px {-oy:.0f}px"


CADRES = {0: (491, 400), 1: (480, 660)}  # taille du bloc photo dans les maquettes t0 et t1 (en px de maquette)


def photo(p, tpl):
    """La photo du métier si elle existe, cadrée sur sa zone nette, posée dans le bloc de couleur de la palette."""
    k = photo_key(p)
    if not k:
        return None
    bw, bh = CADRES[tpl]
    return f'<div class="photo" style="{fond(k, bw, bh, ay=.45)}"></div>'


PLEIN_MIN = .45  # en dessous, la moitié visible de la photo serait floue : pas de plein cadre


def plein_cadre(k):
    """Pour la maquette « photo plein cadre » : côté du texte et cadrage qui laissent le sujet net bien visible
    dans la moitié libre. Renvoie (score, côté, style) ; score bas = la moitié visible serait floue."""
    f = FOYERS[k]
    if f.get("plein") is False:
        return 0, None, None
    g = f["grille"]
    GY, GX = len(g), len(g[0])
    best = (0, None, None)
    x0, y0, x1, y1 = f["zone"]
    s0 = max(1200 / f["W"], 760 / f["H"])
    zmax = max(1.0, .98 * 760 / ((y1 - y0) * f["H"] * s0))  # ne jamais zoomer au point de couper le sujet
    for cote in ("g", "d"):  # g : texte à gauche, photo libre à droite
        for z in (z for z in (1, 1.15, 1.3, 1.45, 1.6) if z <= zmax):
            iw, ih, ox, oy = cadre(k, 1200, 760, ax=.75 if cote == "g" else .25, ay=.5, z=z)
            xs = range(620, 1200, 40) if cote == "g" else range(20, 580, 40)
            vals = [g[min(GY - 1, int((oy + y) / ih * GY))][min(GX - 1, int((ox + x) / iw * GX))]
                    for x in xs for y in range(110, 660, 40)]
            sc = sum(vals) / len(vals)
            if sc > best[0] + .02:
                best = (sc, cote, f"background-image:url({PHOTO_URL}{k}.jpg);background-size:{iw:.0f}px {ih:.0f}px;"
                                  f"background-position:{-ox:.0f}px {-oy:.0f}px")
    return best


def voile(p):
    """Couleurs de la maquette « photo plein cadre » : voile sombre, texte clair, bouton bien visible."""
    c = p["couleurs"]
    lum = lambda h: contrast("#000000", h)
    dk = min((c["texte"], c["fond"], c["secondaire"]), key=lum)
    lt = max((c["fond"], c["texte"], c["surface"]), key=lum)
    hb, hbt = (c["primaire"], p["sur_primaire"]) if contrast(c["primaire"], dk) >= 2.4 else (c["accent"], p["sur_accent"])
    # Le voile reprend la teinte foncée de la palette, mais ramenée vers un anthracite presque neutre :
    # un brun ou un vert saturé posé sur une photo la salit comme un filtre.
    r, g, b = (int(dk[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, l, sat = colorsys.rgb_to_hls(r, g, b)
    vl = "#" + "".join(f"{round(v * 255):02X}" for v in colorsys.hls_to_rgb(h, min(max(l, .07), .09), min(sat, .3)))
    return f"--dk:{vl};--dka:{vl}E0;--dkb:{vl}70;--dkc:{vl}10;--lt:{lt};--hb:{hb};--hbt:{hbt};"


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
def mock(p, tpl=None):
    """La maquette de la palette : tpl entier = ancienne mise en page (0 bande, 1 split, 2 édito, 4 plein cadre),
    tpl texte = mise en page nommée de maquettes.py, None = celle prévue pour ce métier et ce numéro."""
    if isinstance(tpl, int):
        return mock_ancien(p, tpl)
    nom = tpl or MQ.plan(p)
    if nom in MQ.ANCIENS:
        return mock_ancien(p, MQ.ANCIENS[nom])
    return MQ.dessiner(p, nom)


def copy(p):
    m, t, s, c1, c2 = COPY[p["code_secteur"]]
    return m[int(p["id"][-2:]) % 3], t.replace("'", "’"), s.replace("'", "’"), c1.replace("'", "’"), c2.replace("'", "’")


AR = '<svg class="ar" viewBox="0 0 16 10"><path d="M0 5h14M10 1l4 4-4 4" stroke="currentColor" fill="none" stroke-width="1.7"/></svg>'


def nav(m, c1):
    return (f'<nav><b class="logo">{e(m)}</b><span class="lk"><span>Accueil</span><span>Services</span><span>À propos</span>'
            f'<span>Contact</span></span><span class="nb">{e(c1)}</span></nav>')


def carte_claire(p):
    """Carte posée sur la photo : toujours claire, texte foncé de la palette (lisible sur toutes les palettes)."""
    c = p["couleurs"]
    L, C, H = hex_to_oklch(c["fond"])
    bg = oklch_to_hex(.975, min(C * .25, .015), H)
    ink = min((c["texte"], c["fond"], c["primaire"]), key=lambda x: hex_to_oklch(x)[0])
    if contrast(ink, bg) < 7:
        ink = oklch_to_hex(.22, min(C, .05), H)
    return f"background:{bg};color:{ink};--mut:{ink}"


def mock_ancien(p, tpl=None):
    m, t, s, c1, c2 = copy(p)
    n = int(p["id"][-2:])
    code = p["code_secteur"]
    (pr1, pr2, pr3), (nv, nl) = MQ.PREUVES[code]
    px = next(x for x in (pr2, pr1, pr3) if x[0] != nv)  # pas deux fois le même chiffre dans le bandeau
    pc = plein_cadre(photo_key(p)) if photo_key(p) else (0, None, None)
    if tpl is None:
        tpl = 4 if (n in (2, 6) and pc[0] >= PLEIN_MIN) else n % 4
    btns = f'<div class="bt"><span class="b1">{e(c1)}{AR}</span><span class="b2">{e(c2)}</span></div>'
    if tpl == 4:
        _, cote, st = pc
        body = (f'<div class="bgph" style="{st}"></div><div class="veil"></div>'
                f'<section class="over"><span class="kk"><i></i>{e(p["secteur"])}</span><h1>{t}</h1><p>{e(s)}</p>{btns}</section>'
                f'<section class="strip"><span><b>{e(nv)}</b> {e(nl)}</span><span><b>{e(px[0])}</b> {e(px[1])}</span><span>{e(c2)}{AR}</span></section>')
        return f'<div class="site t4 {cote}" style="{pal_vars(p)}{voile(p)}">{nav(m, c1)}{body}</div>'
    if tpl == 0:
        body = (f'<section class="hero"><div><h1>{t}</h1><p>{e(s)}</p>{btns}</div><div class="art">{photo(p, 0) or art(p)}</div></section>'
                f'<section class="band"><span class="k">{e(m)} en chiffres</span>'
                + "".join(f'<span class="n"><b{" class=lg" if len(a) > 5 else ""}>{e(a)}</b><i>{e(b)}</i></span>' for a, b in (pr1, pr2, pr3)) + '</section>')
    elif tpl == 1:
        body = (f'<section class="split"><div class="l"><span class="kk">{e(p["secteur"])}</span><h1>{t}</h1><p>{e(s)}</p>{btns}</div>'
                f'<div class="r">{photo(p, 1) or art(p, 520, 660)}<div class="float" style="{carte_claire(p)}"><b>{e(nv)}</b><span>{e(nl)}</span></div></div></section>')
    elif tpl == 2:
        cards = "".join(f'<div class="cd"><i class="shi">{MQ.ic(k)}</i><b>{e(lab)}</b><span>{e(txt.replace(chr(39), "’"))}</span></div>'
                        for k, lab, txt in MQ.ARGS[code])
        k = photo_key(p)
        ph = f'<div class="edph" style="{fond(k, 420, 300, ay=.4)}"></div>' if k else ""
        body = (f'<section class="edito{" avph" if k else ""}"><span class="kk">{e(m)} · {e(p["secteur"])}</span><h1>{t.replace("<br>", " ")}</h1>'
                f'<p>{e(s)}</p>{btns}</section>{ph}<section class="cards">{cards}</section>')
    else:
        words = '<i class="sep"></i>'.join(f"<span>{e(w)}</span>" for w in (c2, p["secteur"], c1))
        body = (f'<section class="hero"><div><h1>{t}</h1><p>{e(s)}</p>{btns}</div><div class="obj"><div class="dev">'
                f'<span>{e(m)}</span><b>{e(c1)}</b><div class="row"><i></i><i></i><i></i></div><span class="pill">{e(c2)}{AR}</span></div>'
                f'<i class="dot1"></i><i class="dot2"></i></div></section><section class="marq">{words}</section>')
    return f'<div class="site t{tpl}" style="{pal_vars(p)}">{nav(m, c1)}{body}</div>'


# ------------------------------------------------------------------ fiche palette
LOS = '<svg class="los" viewBox="0 0 10 10"><path d="M5 0 10 5 5 10 0 5z" fill="currentColor"/></svg>'
ROLES5 = [("fond", "Fond", None), ("secondaire", "Section", "sur_secondaire"), ("texte", "Texte", None),
          ("primaire", "Bouton", "sur_primaire"), ("accent", "Accent", "sur_accent")]


def chip_ink(h):
    return "#FFFFFF" if contrast("#FFFFFF", h) > contrast("#151A23", h) else "#151A23"


def virg(x):
    return f"{x}".replace(".", ",")


def mk(n):
    return f'<i class="mk">{n}</i>'


def prompt_ia(p):
    """Message prêt à coller dans un outil d’IA (Claude Code, Codex, Lovable…) : la palette exacte, rôle par rôle."""
    c, t, pr = p["couleurs"], p["typo"], p["proportions"]
    h = lambda x: f'<span class="hx">{x}</span>'
    if t["titre"] == t["texte"]:
        po = f'Police Google Fonts : {t["titre"]} (titres {t["titre_graisse"]}, texte {t["texte_graisse"]}).'
    else:
        po = f'Polices Google Fonts : titres {t["titre"]} {t["titre_graisse"]}, texte {t["texte"]} {t["texte_graisse"]}.'
    return (f'Applique à mon site la palette NUANCES {p["id"]}, sans autre couleur ni dégradé. '
            f'Fond {h(c["fond"])}, texte {h(c["texte"])}, texte secondaire {h(c["texte_doux"])}. '
            f'Sections alternées {h(c["secondaire"])} (texte {h(p["sur_secondaire"])}). '
            f'Cartes {h(c["surface"])}. Boutons {h(c["primaire"])} (texte {h(p["sur_primaire"])}). '
            f'Accent {h(c["accent"])} en petites touches ({pr["accent"]} % de l’écran). {po}')


USAGES = {"fond": "arrière-plan de la page", "secondaire": "bandeaux, sections, pied de page", "texte": "titres et paragraphes",
          "primaire": "boutons d’action", "accent": "petite touche : badge, prix", "surface": "cartes et champs",
          "texte_doux": "légendes, dates"}
ZONES = {1: "Le site", 2: "Les couleurs", 3: "Les polices", 4: "Comment faire", 5: "Le prompt à copier"}


def zt(n, extra=""):
    """Titre de zone numéroté, identique sur toutes les fiches et sur la page « Comment lire une fiche »."""
    return f'<div class="zt"><i>{n}</i><b>{ZONES[n]}</b>{extra}</div>'


def etapes(p):
    """« Comment faire » en 2 à 3 étapes courtes : la recette du type de fond, puis le conseil de l’ambiance."""
    phr = [x.strip() for x in re.split(r"(?<=\.)\s+", p["recette"]) if x.strip()]
    phr.append(p["conseil"])
    return "".join(f"<li><i>{i}</i><span>{e(x)}</span></li>" for i, x in enumerate(phr[:3], 1))


def card(p, marks=False):
    """Fiche d’une palette, en 5 zones numérotées : 1 le site, 2 les couleurs, 3 les polices, 4 comment faire, 5 le prompt."""
    c, pr, t = p["couleurs"], p["proportions"], p["typo"]
    d = DUOS[t["duo"]]
    rows = ""
    for key, lab, on in ROLES5 + [("surface", "Surface", None), ("texte_doux", "Texte doux", None)]:
        h = c[key]
        petit = key in ("surface", "texte_doux")
        ink = p[on] if on else chip_ink(h)
        pct = "" if petit else f"<span>{pr[key]} %</span>"
        aa = f'<em style="color:{ink}">Texte</em>' if on else ""
        sur = f'<small>texte posé dessus : <b>{p[on]}</b></small>' if on else ""
        if key == "primaire" and h.upper() == c["texte"].upper():
            sur = f'<small>texte posé dessus : <b>{p[on]}</b> · identique au texte, voulu</small>'""
        rows += (f'<div class="cr{" pt" if petit else ""}"><div class="cs" style="background:{h};color:{ink}">{pct}{aa}</div>'
                 f'<div class="ct"><div><b>{lab}</b><code>{h}</code></div><p>{e(p["noms"][key])} · {USAGES[key]}</p>{sur}</div></div>')
    bar = "".join(f'<i style="flex:{pr[k]};background:{c[k]}"></i>' for k, _, _ in ROLES5)
    k = p["contrastes"]
    hors = f'<span class="hs">{LOS} Hors des sentiers</span>' if p["audacieuse"] else ""
    same = d["texte"][1] == d["titre"][1]
    tf = f"font-family:'{d['titre'][0]}';font-weight:{d['titre'][2]}"
    xf = f"font-family:'{d['texte'][0]}'"
    pol = (f'<div class="pf"><span>Titres et texte</span><b style="{tf}">{t["titre"]}</b></div>' if same else
           f'<div class="pf"><span>Titres</span><b style="{tf}">{t["titre"]}</b></div>'
           f'<div class="pf"><span>Texte</span><b class="tx" style="{xf}">{t["texte"]}</b></div>')
    return f'''<article class="pal v7">
  <div class="pt0"><div class="pc">{p["id"]}</div><h3>{e(p["nom"])}</h3>
    <div class="ptg"><span>{p["sol_nom"]}</span><span>{p["ambiance"]}</span>{hors}<span class="lis">✓ Lisibilité vérifiée</span></div></div>
  <p class="eff">{e(p["effet"])}</p>
  <div class="top"><div class="z z1">{zt(1)}<div class="mw">{mock(p)}</div></div>
    <div class="z z2">{zt(2, '<span class="zs">% et barre = part de l’écran</span>')}<div class="bar">{bar}</div><div class="crs">{rows}</div></div></div>
  <div class="bot"><div class="z z3">{zt(3, '<span class="zs pfr">→ ' + pgl("duo:" + t["duo"]) + '</span>')}{pol}</div>
    <div class="z z4">{zt(4)}<ol class="hw">{etapes(p)}</ol></div></div>
  <div class="z z5"><div>{zt(5)}<span class="zs5">à coller dans Claude Code, Codex, Lovable, ChatGPT…</span></div><p class="iap">{prompt_ia(p)}</p></div>
</article>'''


# ------------------------------------------------------------------ registre des pages
PAGES, REF = [], {}
DIA = ('<svg class="dia" viewBox="0 0 20 16"><path d="M4 1h12l4 5-10 9L0 6z" fill="#0064D2"/>'
       '<path d="M0 6h20M7 1 5.5 6 10 15M13 1l1.5 5L10 15" stroke="#9FD0FF" stroke-width=".9" fill="none"/></svg>')


VOL = [1]  # livret en cours de construction


def add(cls, inner, part="", key=None, header=True):
    n = sum(1 for v, _ in PAGES if v == VOL[0]) + 1
    if key:
        REF[key] = (VOL[0], n)
    hd = (f'<header class="ph"><span class="br">{DIA}NUANCES</span><span class="pt">{part}</span><span class="pn">{n}</span></header>'
          if header else "")
    PAGES.append((VOL[0], f'<section class="page {cls}">{hd}{inner}</section>'))


def pg(key):
    """Numéro de page ; si la page est dans un autre livret : « 20 (livret 1) »."""
    return f"@@{key}@@"


def pgl(key):
    """Renvoi toujours complet : « livret 2, p. 14 »."""
    return f"@@{key}|L@@"


def resoudre(v, html):
    def r(m):
        k, _, mode = m[1].partition("|")
        lv, n = REF[k]
        if mode == "L":
            return f"livret {lv}, p. {n}"
        if mode == "N":
            return str(n)
        return str(n) if lv == v else f"{n} (livret {lv})"
    return re.sub(r"@@(.+?)@@", r, html)


byid = {p["id"]: p for p in PALS}
LOGO = '<img class="logo" src="../marque/logo-300.png" alt="Emk Blue Diamond">'
PARTS = [
    ("1", "Comprendre une palette", "part1"),
    ("2", "Choisir ses polices", "part2"),
    ("3", "Utiliser vos couleurs et vos polices", "part3"),
    ("4", "La bibliothèque : 620 palettes", "part4"),
]


def cover():
    tiles = "".join(f'<i style="background:{p["couleurs"]["fond"]}"></i>' for p in PALS[::2][:279])
    mocks = "".join(f'<div class="mw">{mock(byid[i], t)}</div>' for i, t in (("REST-01", "carte"), ("BTPC-03", 0), ("FINT-01", "appli")))
    add("cover", f'''<div class="cvtop">{LOGO}<div><b>Emk Blue Diamond</b><span>présente</span></div></div>
  <div class="cv"><h1>NUANCES</h1>
  <p class="cvt">Bibliothèque de palettes de couleurs pour sites web</p>
  <p class="cvs">{N} palettes de couleurs et {len(DUOS)} duos de polices pour créer un site, une application ou une marque qui ne ressemble à aucune autre.</p>
  <div class="nums"><span><b>{N}</b>palettes</span><span><b>{N_SECT}</b>métiers</span><span><b>{len(DUOS)}</b>duos de polices</span><span><b>100 %</b>lisibilité vérifiée</span></div>
  <div class="cvm">{mocks}</div></div>
  <div class="mosaic">{tiles}</div>''', header=False)


def bienvenue():
    etapes = [
        ("Trouvez votre métier", f"L’index (page {pg('index')}) donne le livret et la page de chacun des 62 métiers."),
        ("Choisissez une palette", "Chaque métier a 10 palettes, chacune montrée sur un vrai site. Gardez celle qui vous ressemble."),
        ("Suivez la fiche", f"Chaque fiche a 5 zones numérotées : le site, les couleurs, les polices, comment faire, le prompt (page {pg('anatomie')})."),
    ]
    st = "".join(f'<div class="step"><b>{i}</b><h4>{a}</h4><p>{b}</p></div>' for i, (a, b) in enumerate(etapes, 1))
    livs = (f'<tr><td><b>Livret 1 · celui-ci</b></td><td>Le mode d’emploi (lire une fiche, choisir, utiliser dans Canva, Figma, une IA ou le code) '
            f'et la banque des {len(DUOS)} duos de polices.</td></tr>')
    for v, fs in LIVRETS.items():
        nm = sum(len(FAMS[i - 1][1]) for i in fs)
        livs += (f'<tr><td><b>Livret {v}</b></td><td>Les palettes de {nm} métiers : {", ".join(e(FAMS[i - 1][0]) for i in fs)}. '
                 f'10 palettes par métier, chacune sur un site, avec ses codes et son prompt pour l’IA.</td></tr>')
    add("text", f'''<div class="kick">Bienvenue</div><h2>Ce guide en une minute</h2>
  <p class="lead">NUANCES vous aide à choisir les <b>couleurs</b> et les <b>polices</b> de votre site, de votre application ou de votre
  marque, en quelques minutes, sans être graphiste.</p>
  <div class="why2"><div><h4>Le problème</h4><p>Les sites créés avec l’intelligence artificielle se ressemblent tous : même mise en page,
  bouton violet, dégradé bleu-rose, police Inter. Ce n’est pas le blanc le problème, c’est l’absence de vrais choix.</p></div>
  <div><h4>La solution</h4><p>Pour chaque métier, les 4 types de fond : 4 palettes sur fond blanc avec de vrais aplats de couleur,
  2 sur fond teinté, 2 sur fond coloré et 2 sur fond profond (sombre), chacune avec ses polices. Résultat : une marque qui a sa propre allure.</p></div></div>
  <h3 class="h3b">Comment l’utiliser, en 3 étapes</h3><div class="steps3">{st}</div>
  <h3 class="h3b">Les 4 livrets du guide</h3>
  <table class="pack">{livs}</table>''', "Bienvenue", "bienvenue")


def plan():
    desc = {
        "part1": ("Ce que veulent dire les couleurs d’une fiche, leur rôle sur un site, les 4 types de fond et comment bien choisir.",
                  [("Comment lire une fiche", "anatomie"), ("Les 7 couleurs et leur rôle", "roles"), ("Les 4 types de fond", "fonds"),
                   ("Bien choisir", "choisir")]),
        "part2": ("Les 6 règles d’une typographie professionnelle et les 32 duos de polices, présentés un par un.",
                  [("Les 6 règles d’une bonne typographie", "duos"), ("Les 32 duos en un coup d’œil", "duos-liste"), ("Les fiches des 32 duos", "duo:" + next(iter(DUOS)))]),
        "part3": ("Comment utiliser une palette dans Canva, avec une IA, ou dans le code de votre site.",
                  [("Canva, Figma et l’IA", "outils"), ("Dans le code de votre site", "code"), ("Aller plus loin et licence", "plus")]),
    }
    rows = ""
    for num, title, key in PARTS[:3]:
        txt, items = desc[key]
        li = "".join(f'<li><span>{a}</span><i></i><b>{pg(k) if k else ""}</b></li>' for a, k in items)
        rows += (f'<div class="prt"><div class="pnum">{num}</div><div><div class="prh"><h3>{title}</h3><b>page {pg(key)}</b></div>'
                 f'<p>{txt}</p><ul class="toc2">{li}</ul></div></div>')
    li = "".join(f'<li><span>{" · ".join(e(FAMS[i - 1][0]) for i in fs)}</span><i></i><b>livret {v}</b></li>' for v, fs in LIVRETS.items())
    rows += (f'<div class="prt"><div class="pnum">4</div><div><div class="prh"><h3>La bibliothèque : {N} palettes</h3><b>livrets 2, 3 et 4</b></div>'
             f'<p>Les {N} palettes, rangées en {len(by_family)} familles et {N_SECT} métiers, sont dans 3 livrets à part, plus légers à ouvrir. '
             f'Pour trouver votre métier : l’index page {pg("index")}.</p><ul class="toc2">{li}</ul></div></div>')
    add("text", f'''<div class="kick">Sommaire</div><h2>Le plan du guide</h2>
  <p class="lead">NUANCES tient en <b>4 livrets</b>. Celui-ci, le <b>livret 1</b>, est le mode d’emploi et la banque de polices ;
  les <b>livrets 2, 3 et 4</b> contiennent les palettes. Vous êtes pressé ? Allez à <b>l’index des métiers, page {pg("index")}</b> :
  il vous dit dans quel livret et à quelle page se trouve votre métier.</p><div class="parts">{rows}</div>''', "Sommaire", "plan")


COURTS = {"Coaching & développement personnel": "Coaching & dév. personnel"}


def court(nom):
    """Nom de métier tenant sur une ligne dans les sommaires."""
    return COURTS.get(nom, nom)


def index_secteurs():
    """Index des 62 métiers, une colonne par livret de palettes : on lit le livret en tête de colonne, puis la page."""
    cols = ""
    for v, fs in LIVRETS.items():
        fam = "".join(f"<div class='toc-f'><h4>{e(FAMS[i - 1][0])}</h4>" + "".join(
            f"<div class='toc-s'><span>{e(court(s_))}</span><span class='dots'></span><span>@@sect:{ps[0]['code_secteur']}|N@@</span></div>"
            for s_, ps in FAMS[i - 1][1].items()) + "</div>" for i in fs)
        cols += f"<div class='ixc'><div class='ixl'><b>Livret {v}</b><span>page</span></div>{fam}</div>"
    add("text", f'''<div class="kick">Trouver votre métier</div><h2>Index des {N_SECT} métiers</h2>
  <p class="lead">Repérez votre activité : <b>le livret</b> est en tête de colonne, <b>la page</b> à droite du métier.
  Si votre métier n’y est pas, prenez le plus proche (même clientèle, même ambiance).</p><div class="toc ix">{cols}</div>''', "Index des métiers", "index")


def part_page(num, title, key, intro, items):
    off = int(num) * 37
    tiles = "".join(f'<i style="background:{p["couleurs"]["fond"]}"></i>' for p in PALS[off::7][:60])
    li = "".join(f'<li><span>{a}</span><i></i><b>{pg(k)}</b></li>' for a, k in items)
    add("part", f'''<div class="pbig">Partie {num}</div><h2>{title}</h2><p class="pin">{intro}</p>
  <div class="pdis">Dans cette partie, vous allez découvrir :</div><ul class="toc2 dark">{li}</ul>
  <div class="dt">{tiles}</div><div class="pfoot">{DIA}NUANCES · Emk Blue Diamond</div>''', f"Partie {num}", key, header=False)


ROLES_TXT = [
    ("fond", "Fond", "La couleur qui couvre presque tout l’écran (environ la moitié). Dans NUANCES, c’est une vraie couleur : c’est elle qui donne l’identité."),
    ("secondaire", "Section", "Le deuxième grand bloc de couleur : bandeaux, sections, pied de page. Elle alterne avec le fond."),
    ("texte", "Texte", "Les titres et les paragraphes. Jamais un noir ni un blanc purs : une teinte accordée au fond."),
    ("primaire", "Bouton", "Les boutons d’action (« Commander », « Réserver »). Une seule couleur pour tous les boutons."),
    ("accent", "Accent", "Une petite touche : badge, prix, notification. Une ou deux fois par écran, pas plus."),
    ("surface", "Surface", "Le fond des cartes et des champs de formulaire : un léger décalage du fond, pour séparer sans trait."),
    ("texte_doux", "Texte doux", "Les légendes, dates et textes secondaires. Toujours lisible."),
]


def anatomie(key, part="Partie 1 · Comprendre une palette"):
    """Page « Comment lire une fiche » (livret 1, et rappelée au début de chaque livret de palettes)."""
    a = byid["REST-02"]
    leg = [(1, "Le site", "La palette appliquée sur un vrai site du métier : vous voyez le résultat avant de choisir."),
           (2, "Les couleurs", "Les 7 couleurs, avec leur nom, leur code HEX et l’endroit où les mettre. Le pourcentage et la barre du haut : la place de chaque couleur sur l’écran. Le mot « Texte » dans la pastille et la ligne « texte posé dessus » : la couleur à utiliser pour écrire sur cette couleur."),
           (3, "Les polices", "La police des titres et celle du texte, gratuites sur Google Fonts, avec la page de leur fiche dans le livret 1."),
           (4, "Comment faire", "Les 3 gestes pour appliquer la palette sur votre site, dans l’ordre."),
           (5, "Le prompt à copier", "Le message à coller dans Claude Code, Codex, Lovable ou ChatGPT : l’IA applique la palette exacte.")]
    lg = "".join(f'<div class="lg"><i class="zn">{i}</i><div><b>{x}</b><p>{y}</p></div></div>' for i, x, y in leg)
    besoin = [("Voir à quoi ressemble la palette", 1), ("Copier un code couleur dans Canva ou Figma", 2),
              ("Savoir où mettre chaque couleur", 2), ("Trouver les polices", 3), ("Appliquer la palette pas à pas", 4),
              ("Faire faire le site par une IA", 5)]
    bs = "".join(f'<tr><td>{x}</td><td><i class="zn">{n}</i>{ZONES[n]}</td></tr>' for x, n in besoin)
    add("text anat", f'''<div class="kick">{part}</div><h2>Comment lire une fiche</h2>
  <p class="lead">Les {N} fiches sont toutes construites de la même façon : <b>un en-tête</b> (le code, le nom, le type de fond)
  puis <b>5 zones numérotées</b>, toujours à la même place.</p>
  {card(a)}<div class="anx"><div class="lgs">{lg}</div>
  <div class="bes"><h4>Vous voulez…</h4><table>{bs}</table>
  <p>Le code <b>{a["id"]}</b> se lit « Restaurant, palette n° 2 ». Les étiquettes de l’en-tête donnent <b>le type de fond</b>
  (blanc, teinté, coloré ou profond) et <b>l’ambiance</b> (ex. Chaleureuse, Premium). Une étiquette bleue
  « {LOS} Hors des sentiers » signale une palette plus audacieuse.</p></div></div>''',
        part, key)


def partie1():
    anatomie("anatomie")
    a = byid["REST-02"]
    ca = a["couleurs"]
    roles = "".join(f'<tr><td><i style="background:{ca[k]}"></i></td><td><b>{lab}</b><code>{ca[k]}</code></td><td>{txt}</td></tr>' for k, lab, txt in ROLES_TXT)
    props = "".join(f'<i style="flex:{a["proportions"][k]};background:{ca[k]};color:{chip_ink(ca[k])}"><b>{lab}</b>{a["proportions"][k]} %</i>'
                    for k, lab in (("fond", "Fond"), ("secondaire", "Section"), ("texte", "Texte"), ("primaire", "Bouton"), ("accent", "Accent")))
    add("text", f'''<div class="kick">Partie 1 · Comprendre une palette</div><h2>Les 7 couleurs et leur rôle</h2>
  <p class="lead">Une palette n’est pas « 5 jolies couleurs » : chaque couleur a <b>un rôle précis</b> sur votre site. Exemple avec la palette {a["id"]}.</p>
  <table class="roles">{roles}</table>
  <h3 class="h3b">Combien de place pour chaque couleur ?</h3>
  <div class="bar6">{props}</div>
  <p>La règle est simple : <b>beaucoup de fond, un peu de section, très peu d’accent</b>. Respectez ces parts et votre site paraîtra
  professionnel. Un accent qui apparaît partout ne se remarque plus.</p>
  <div class="note"><b>« Écrire dessus en… »</b> Sur chaque fiche, sous la section, le bouton et l’accent, vous trouvez la couleur à
  utiliser pour le texte posé sur cette couleur. C’est déjà vérifié : il reste lisible.</div>''', "Partie 1 · Comprendre une palette", "roles")

    pref = {"champ": ("BTPC", "FAST", "ECOM"), "teinte": ("SPAA", "CLIN", "ECOL"), "profond": ("FINT", "BARL", "BANK"), "blanc": ("JURI", "CONS", "COMP")}
    sols = [next(p for c in pref[t] for p in PALS if p["code_secteur"] == c and p["sol"] == t and not p["audacieuse"])
            for t in ("champ", "teinte", "profond", "blanc")]
    quand = {"champ": "Pour : énergie, commerce, jeunesse, alimentation.", "teinte": "Pour : bien-être, santé, éducation, services.",
             "profond": "Pour : finance, luxe, soirée, technologie.", "blanc": "Pour : tous les métiers, en particulier droit, santé, conseil, boutique en ligne."}
    sol_blocks = "".join(f'''<div class="solx"><div class="mw">{mock(q, ["bande", "split", "landing", "edito"][i])}</div>
      <div><b>{q["sol_nom"]}</b><p>{e(q["sol_desc"])}</p><p class="quand">{quand[q["sol"]]}</p>
      <small>{sum(1 for x in PALS if x["sol"] == q["sol"])} palettes · exemple {q["id"]}</small></div></div>''' for i, q in enumerate(sols))
    add("text", f'''<div class="kick">Partie 1 · Comprendre une palette</div><h2>Les 4 types de fond</h2>
  <p class="lead">Le blanc reste le fond le plus utilisé du web, et c’est très bien, à condition d’y mettre des couleurs franches.
  Chaque métier a les 4 types de fond : {sum(1 for x in PALS if x["sol"] == "blanc")} palettes sur fond blanc,
  {sum(1 for x in PALS if x["sol"] == "teinte")} sur fond teinté, {sum(1 for x in PALS if x["sol"] == "champ")} sur fond coloré
  et {sum(1 for x in PALS if x["sol"] == "profond")} sur fond profond (sombre).</p>
  <div class="sols">{sol_blocks}</div>''', "Partie 1 · Comprendre une palette", "fonds")

    cl = "".join(f'<span style="background:{h}">{h}</span>' for h in ["#6366F1", "#8B5CF6", "#3B82F6", "#EC4899", "#64748B", "#0F172A"])
    q4 = [("Quel est mon métier ?", f"L’index (page {pg('index')}) vous mène directement à vos 10 palettes."),
          ("Quelle émotion je veux donner ?", "Énergie : fond coloré. Douceur : fond teinté. Prestige : fond profond. Clarté et sérieux : fond blanc."),
          ("Quelle voix pour ma marque ?", "Regardez les polices : elles donnent le ton autant que les couleurs."),
          ("Que font mes concurrents ?", f"S’ils sont tous bleus, démarquez-vous avec une palette {LOS} Hors des sentiers.")]
    cxs = [("#B9BEC7", "#FFFFFF", "Illisible"), ("#757575", "#FFFFFF", "Le minimum demandé (WCAG)"),
           (a["couleurs"]["texte"], a["couleurs"]["fond"], f"Confortable · {a['id']}")]
    cx = "".join(f'<div style="background:{bg};color:{fg}"><b>Aa</b><span>{virg(round(contrast(fg, bg), 1))}:1</span><small>{lab}</small></div>'
                 for fg, bg, lab in cxs)
    qq = "".join(f'<div class="q"><b>{i}</b><div><h4>{a}</h4><p>{b}</p></div></div>' for i, (a, b) in enumerate(q4, 1))
    add("text", f'''<div class="kick">Partie 1 · Comprendre une palette</div><h2>Bien choisir sa palette</h2>
  <h3 class="h3b">4 questions à se poser</h3><div class="q4">{qq}</div>
  <h3 class="h3b">Le contraste, en clair</h3>
  <p>Le contraste mesure la différence de clarté entre un texte et son fond : de 1:1 (illisible) à 21:1 (noir sur blanc). La norme
  internationale d’accessibilité (WCAG) demande au moins <b>4,5:1</b> pour un texte normal. Toutes les palettes NUANCES la respectent,
  et le texte principal va bien au-delà : <b>5,5:1 minimum</b> sur fond coloré, <b>9:1 minimum</b> sur les autres fonds.</p>
  <div class="cx">{cx}</div>
  <h3 class="h3b">Les couleurs « site IA » que nous avons écartées</h3>
  <div class="cliche">{cl}</div>
  <p>Ce sont les couleurs par défaut des outils qu’utilisent les générateurs de sites. Ajoutez la police Inter, la même mise en page
  que tout le monde et un titre en dégradé : vous obtenez le fameux « site IA ». NUANCES écarte ces couleurs et leurs voisines, ainsi que les fonds
  lavande, le duo bleu marine + doré, le bouton terracotta sur fond crème et les polices réflexes (Inter, Poppins, Montserrat, Playfair).</p>''',
        "Partie 1 · Comprendre une palette", "choisir")


def duo_page(k, d, i):
    users = [p for p in PALS if p["typo"]["duo"] == k]
    p = users[0]
    trio, vus = [], set()
    for q in users[1:]:
        if (q["sol"], q["code_secteur"]) not in vus and q["sol"] not in {x["sol"] for x in trio}:
            trio.append(q); vus.add((q["sol"], q["code_secteur"]))
    for q in users[1:]:
        if len(trio) < 3 and q not in trio:
            trio.append(q)
    minis = "".join(f'<div class="mini"><div class="mw">{mock(q)}</div><small>{q["id"]} · {q["sol_nom"]}</small></div>'
                    for j, q in enumerate(trio[:3]))
    c = p["couleurs"]
    (ts, tn, tw, tr), (xs, xn, xw) = d["titre"], d["texte"]
    T, X = f"font-family:'{ts}';font-weight:{tw}", f"font-family:'{xs}';font-weight:{xw}"
    secteurs = sorted({q["secteur"] for q in users})
    m, t, s, c1, c2 = copy(p)
    t1 = t.replace("<br>", " ")
    num = (f'<p class="num">Pour les montants : <b style="font-family:\'{d["chiffres"][0]}\';font-weight:{d["chiffres"][2]}">'
           f'248 500 F · 12 750,00 €</b> ({d["chiffres"][1]})</p>') if "chiffres" in d else ""
    duo_txt = f"{tn}, une seule police" if tn == xn else f"{tn} + {xn}"
    add("text tp", f'''<div class="duoh"><span class="dn2">Duo {i:02d}</span><h2>{duo_txt}</h2></div>
  <div class="spec" style="background:{c["fond"]};color:{c["texte"]}"><div class="aa" style="{T};letter-spacing:{tr}em">Aa</div>
    <div class="smeta"><small>Police des titres</small><div class="fn" style="{T}">{tn}</div><p>{d["caractere"]}</p>
    <div class="gl" style="{T}">ABCDÉÈÀÇŒ<br>abcdeéèàçœ 0123456789</div></div></div>
  <div class="spec2"><div><small>{"Police du texte · la même" if tn == xn else "Police du texte"}</small><div class="fn2" style="{X}">{xn}</div>
    <p class="sample" style="{X}">{e(s)} « Des lettres bien choisies se lisent avant même d’être lues. » 0123456789 € FCFA</p>{num}</div>
    <div class="action" style="background:{c["secondaire"]};color:{p["sur_secondaire"]}"><small style="{X}">Les deux ensemble · {p["id"]}</small>
      <div class="h" style="{T};letter-spacing:{tr}em">{t1}</div><p style="{X}">{e(s)}</p>
      <span class="pill" style="{X};background:{c["primaire"]};color:{p["sur_primaire"]}">{e(c1)}{AR}</span></div></div>
  <div class="why"><div><h4>Pourquoi ce duo ?</h4><p>{d["pourquoi"]}</p>
      <p class="reg"><b>Réglages conseillés :</b> {d["reglages"]}</p><div class="avoid"><b>À éviter :</b> {d["eviter"]}</div></div>
    <div><h4>Pour quels métiers ?</h4><p class="users">{" · ".join(e(x) for x in secteurs)} ({len(users)} palettes)</p>
      <h4>Où le trouver ?</h4><p class="users">Gratuit sur <b>fonts.google.com</b> : cherchez « {tn} »{"" if tn == xn else f" puis « {xn} »"}.</p></div></div>
  <div class="trio"><h4>Le même duo sur trois autres palettes</h4><div class="minis">{minis}</div></div>
  <div class="scale"><h4>Les tailles à utiliser</h4>
    <div class="sc"><em>Très grand titre</em><span style="{T};font-size:26pt;letter-spacing:{tr}em">{e(m)}</span></div>
    <div class="sc"><em>Titre</em><span style="{T};font-size:15pt;letter-spacing:{tr}em">{t1}</span></div>
    <div class="sc"><em>Texte</em><span style="{X};font-size:9.5pt">{e(s)}</span></div></div>''',
        f"Partie 2 · Duo {i:02d} / {len(DUOS)}", f"duo:{k}")


def partie2():
    items = "".join(f'<div class="rg"><span>{i + 1}</span><div><b>{a}</b><p>{b}</p></div></div>' for i, (a, b) in enumerate(REGLES))
    duos = "".join(f'<div class="dmini"><div style="font-family:\'{d["titre"][0]}\';font-weight:{d["titre"][2]}">{d["titre"][1]}</div>'
                   f'<small style="font-family:\'{d["texte"][0]}\'">{"même police pour le texte" if d["texte"][1] == d["titre"][1] else "+ " + d["texte"][1]}</small>'
                   f'<em>page {pg("duo:" + k)}</em></div>' for k, d in DUOS.items())
    add("text rules", f'''<div class="kick">Partie 2 · Choisir ses polices</div><h2>Les 6 règles d’une typographie réussie</h2>
  <p class="lead">Une couleur sans la bonne police, c’est un costume avec des tongs. Chaque palette NUANCES est livrée avec un duo de
  polices choisi pour son métier, gratuit et vérifié pour le français.</p>
  <div class="rgs">{items}</div>
  <h3 class="h3b">Comment lire une fiche de duo</h3>
  <ul class="check"><li><b>En haut</b> : la police des titres en très grand, sur les couleurs d’une palette qui l’utilise.</li>
  <li><b>Au milieu</b> : la police du texte, puis les deux ensemble dans un encadré, comme sur un vrai site.</li>
  <li><b>Pourquoi ce duo ?</b> Son caractère, les réglages conseillés et l’erreur à éviter.</li>
  <li><b>En bas</b> : le duo sur trois autres palettes, puis les tailles à utiliser.</li></ul>
  <div class="note"><b>Les polices sont gratuites</b>, même pour un usage commercial, et toutes disponibles sur fonts.google.com.
  Beaucoup sont déjà dans Canva et Figma.</div>''',
        "Partie 2 · Choisir ses polices", "duos")
    add("text", f'''<div class="kick">Partie 2 · Choisir ses polices</div><h2>Les {len(DUOS)} duos en un coup d’œil</h2>
  <p class="lead">Chaque case montre la police des titres et celle du texte. Allez à la page indiquée pour voir le duo en détail.</p>
  <div class="dms">{duos}</div>''', "Partie 2 · Choisir ses polices", "duos-liste")
    for i, (k, d) in enumerate(DUOS.items(), 1):
        duo_page(k, d, i)


def partie3():
    b = byid.get("CAFE-04") or PALS[0]
    cb, t, i = b["couleurs"], b["typo"], b["id"].lower()
    add("text", f'''<div class="kick">Partie 3 · Utiliser vos couleurs et vos polices</div><h2>Dans Canva, Figma ou avec une IA</h2>
  <h3 class="h3b">Dans Canva, Figma ou Photoshop</h3>
  <ol class="steps">
  <li>Notez le code de votre palette (par exemple <b>{b["id"]}</b>).</li>
  <li>Sur sa fiche (zone 2), copiez ses 7 codes HEX : {cb["fond"]}, {cb["secondaire"]}, {cb["texte"]}, {cb["primaire"]}, {cb["accent"]}, {cb["surface"]}, {cb["texte_doux"]}.</li>
  <li>Dans Canva Pro : <b>Kit de marque › Couleurs</b>, collez chaque code (version gratuite : ajoutez-les dans « Couleurs du document »). Dans Figma : créez un style de couleur par code.</li>
  <li>Ajoutez les deux polices ({t["titre"]} pour les titres, {t["texte"]} pour le texte). Elles sont souvent déjà dans Canva et Figma ;
  sinon, téléchargez-les gratuitement sur fonts.google.com.</li></ol>
  <h3 class="h3b">Avec une IA (Claude Code, Codex, Lovable, Bolt, ChatGPT…)</h3>
  <p>Chaque fiche a son <b>prompt prêt à copier</b> : la zone 5 de chaque fiche. Copiez son texte et collez-le dans votre outil.
  Par exemple, pour {b["id"]} :</p>
  <div class="prompt">{prompt_ia(b)}</div>
  <ol class="steps">
  <li><b>Sur ordinateur :</b> sélectionnez le texte du cadre à la souris, du premier au dernier mot, puis Ctrl + C (Cmd + C sur Mac).</li>
  <li><b>Sur téléphone :</b> appuyez longuement sur le premier mot, étirez la sélection jusqu’au dernier, puis touchez « Copier ».</li>
  <li>Collez dans votre outil, puis décrivez votre site à la suite : votre métier, vos pages, vos textes.</li></ol>
  <div class="note"><b>Pour un résultat encore moins « fait par une IA »,</b> ajoutez à la fin : « Pas de police Inter, aucun mot en italique,
  en couleur ou souligné au milieu d’un titre. » Vous pouvez aussi joindre une capture de la fiche : l’IA verra où placer chaque couleur.</div>''',
        "Partie 3 · Utiliser vos couleurs et vos polices", "outils")

    url = e(t["google"])
    add("text", f'''<div class="kick">Partie 3 · Utiliser vos couleurs et vos polices</div><h2>Dans le code de votre site</h2>
  <p class="lead">Cette page s’adresse à vous ou à votre développeur. Le plus simple reste le prompt de la fiche : votre outil d’IA
  écrit ce code pour vous. Pour le faire à la main, recopiez les codes de la fiche ; exemple avec {b["id"]} :</p>
  <h3 class="h3b">Site en HTML et CSS</h3>
  <p>1. Dans la balise &lt;head&gt;, ajoutez les polices depuis Google Fonts :</p>
  <pre>&lt;link rel="stylesheet" href="<span class="url">{url}</span>"&gt;</pre>
  <p>2. Déclarez les couleurs de la palette, puis utilisez-les :</p>
  <pre>:root {{ --fond: {cb["fond"]}; --surface: {cb["surface"]}; --texte: {cb["texte"]}; --texte-doux: {cb["texte_doux"]};
  --secondaire: {cb["secondaire"]}; --sur-secondaire: {b["sur_secondaire"]}; --primaire: {cb["primaire"]}; --sur-primaire: {b["sur_primaire"]};
  --accent: {cb["accent"]}; --police-titres: "{t["titre"]}"; --police-texte: "{t["texte"]}"; }}

body     {{ background: var(--fond); color: var(--texte); font-family: var(--police-texte); }}
h1, h2   {{ font-family: var(--police-titres); }}
.section {{ background: var(--secondaire); color: var(--sur-secondaire); }}
.bouton  {{ background: var(--primaire); color: var(--sur-primaire); }}</pre>
  <h3 class="h3b">Avec Tailwind CSS</h3>
  <pre>// tailwind.config.js
module.exports = {{ theme: {{ extend: {{
  colors: {{ marque: {{ fond: '{cb["fond"]}', surface: '{cb["surface"]}', texte: '{cb["texte"]}', secondaire: '{cb["secondaire"]}',
    primaire: '{cb["primaire"]}', accent: '{cb["accent"]}' }} }},
  fontFamily: {{ titres: ['{t["titre"]}'], texte: ['{t["texte"]}'] }},
}} }} }};

&lt;section class="bg-marque-fond text-marque-texte font-texte"&gt;</pre>
  <h3 class="h3b">WordPress, Wix, Shopify, Webflow…</h3>
  <p>Pas besoin de code : ouvrez les réglages du thème (souvent <b>Apparence › Personnaliser › Couleurs</b>) et collez les codes HEX
  dans le même ordre de rôles : fond, section, texte, bouton, accent. Pour les polices, choisissez-les dans la liste Google Fonts du thème.</p>''',
        "Partie 3 · Utiliser vos couleurs et vos polices", "code")

    add("text", '''<div class="kick">Partie 3 · Utiliser vos couleurs et vos polices</div><h2>Aller plus loin</h2>
  <h3 class="h3b">Rendre votre palette 100 % unique</h3>
  <p>Peur qu’un autre acheteur choisisse la même palette ? Trois retouches de trois minutes, qui gardent l’harmonie :</p><ol class="steps">
  <li><b>Décalez la teinte.</b> En mode HSL, décalez la teinte (H) de 5 à 10° sur le fond, la section et l’accent.</li>
  <li><b>Changez de polices.</b> Chaque métier a trois duos conseillés : gardez les couleurs, prenez un autre duo.</li>
  <li><b>Inversez fond et section.</b> La section devient le fond, et inversement : reprenez la couleur « texte posé dessus » indiquée dans la zone 2.</li></ol>
  <h3 class="h3b">Et vos photos ?</h3>
  <p>Les maquettes de ce guide utilisent des photos d’illustration du métier. Sur votre site, vos
  photos prendront leur place. Deux conseils : <b>gardez vos photos naturelles</b> (ou appliquez le même filtre à toutes), et posez-les
  plutôt sur la couleur de section que directement sur le fond : la page reste calme.</p>
  <h3 class="h3b">Les bons réflexes</h3><ul class="check">
  <li>Vous hésitez entre deux palettes ? Testez-les sur votre seule page d’accueil et demandez l’avis de trois clients.</li>
  <li>Gardez la même palette et les mêmes polices partout : site, réseaux sociaux, flyers, cartes de visite.</li>
  <li>Pour l’impression, donnez les codes HEX à votre imprimeur (il les convertit en CMJN) et demandez un bon à tirer : les couleurs varient d’une machine à l’autre.</li></ul>
  <h3 class="h3b">Licence</h3>
  <p>Utilisation illimitée pour vos projets et ceux de vos clients : sites, applications, logos, supports imprimés. Les polices sont
  sous licence libre (SIL Open Font License) : gratuites, même pour un usage commercial. La revente ou le partage du guide,
  en tout ou en partie, est interdit.</p>''', "Partie 3 · Utiliser vos couleurs et vos polices", "plus")


FAMS = list(by_family.items())
LIVRETS = {2: (1, 2, 3), 3: (4, 5, 6), 4: (7, 8, 9)}  # numéros de famille par livret de palettes
NOMS_LIVRETS = {1: "Mode d’emploi et polices", 2: "Palettes · Tech, finance, santé", 3: "Palettes · Éducation, restauration, mode",
                4: "Palettes · Bâtiment, tourisme, commerce"}


def livret_de(fi):
    return next(v for v, fs in LIVRETS.items() if fi in fs)


def couverture_livret(v):
    fams = [FAMS[i - 1] for i in LIVRETS[v]]
    ps = [p for _, secs in fams for l in secs.values() for p in l]
    tiles = "".join(f'<i style="background:{p["couleurs"]["fond"]}"></i>' for p in ps[::1][:279])
    choix = [next(q for q in l if q["sol"] in ("champ", "profond")) for _, secs in fams for l in list(secs.values())[:1]]
    mocks = "".join(f'<div class="mw">{mock(q)}</div>' for q in choix[:3])
    nsec = sum(len(secs) for _, secs in fams)
    add("cover", f'''<div class="cvtop">{LOGO}<div><b>Emk Blue Diamond</b><span>présente</span></div></div>
  <div class="cv"><h1>NUANCES</h1>
  <p class="cvt">Livret {v} sur 4 · Les palettes</p>
  <p class="cvs">{" · ".join(e(f) for f, _ in fams)}</p>
  <div class="nums"><span><b>{len(ps)}</b>palettes</span><span><b>{nsec}</b>métiers</span><span><b>{len(fams)}</b>familles</span><span><b>100 %</b>lisibilité vérifiée</span></div>
  <div class="cvm">{mocks}</div></div>
  <div class="mosaic">{tiles}</div>''', header=False)


RAPPEL = [(1, "Le rendu sur un vrai site du métier."), (2, "Les 7 couleurs, leur code HEX et où les mettre."),
          (3, "La police des titres et celle du texte."), (4, "Les 3 gestes pour appliquer la palette."),
          (5, "Le texte à coller dans votre outil d’IA.")]


def sommaire_livret(v):
    fams = [(i, FAMS[i - 1]) for i in LIVRETS[v]]
    toc = "".join(f"<div class='toc-f'><h4>{e(f)}</h4>" + "".join(
        f"<div class='toc-s'><span>{e(court(s_))}</span><span class='dots'></span><span>{pg('sect:' + ps[0]['code_secteur'])}</span></div>"
        for s_, ps in secs.items()) + "</div>" for i, (f, secs) in fams)
    autres = "".join(f"<li><b>Livret {k}</b> · " + (NOMS_LIVRETS[k] if k == 1 else " · ".join(
        f"{e(FAMS[i - 1][0])} p. {pg('fam:' + str(i))[:-2]}|N@@" for i in LIVRETS[k])) + "</li>" for k in NOMS_LIVRETS if k != v)
    add("text", f'''<div class="kick">Livret {v} sur 4</div><h2>Dans ce livret</h2>
  <div class="steps3 mini3"><div class="step"><b>1</b><h4>Trouvez votre métier</h4><p>Dans la liste ci-dessous, allez à la page indiquée.</p></div>
  <div class="step"><b>2</b><h4>Choisissez une palette</h4><p>10 palettes par métier, chacune montrée sur un vrai site.</p></div>
  <div class="step"><b>3</b><h4>Suivez les 5 zones</h4><p>Chaque fiche se lit de la même façon : voir page {pg("anatomie:" + str(v))}.</p></div></div>
  <div class="toc">{toc}</div>
  <h3 class="h3b">Rappel : les 5 zones de chaque fiche</h3>
  <div class="z5r">{"".join(f'<div><i class="zn">{n}</i><b>{ZONES[n]}</b><p>{t}</p></div>' for n, t in RAPPEL)}</div>
  <div class="note"><b>Votre métier n’est pas ici ?</b> Il est dans un autre livret :<ul class="autres">{autres}</ul>
  L’index complet des 62 métiers, avec livret et page, est page @@index|N@@ du livret 1.</div>''', f"Livret {v} · Sommaire", f"som:{v}")


def partie4(v):
    for fi in LIVRETS[v]:
        fam, secs = FAMS[fi - 1]
        tiles = "".join(f'<i style="background:{p["couleurs"]["fond"]}"></i>' for s in secs.values() for p in s)
        names = "".join(f'<li><span>{e(s)}</span><i></i><b>{pg("sect:" + ps[0]["code_secteur"])}</b></li>' for s, ps in secs.items())
        add("divider", f'''<div class="dk">Livret {v} · Famille {fi} sur {len(by_family)}</div><h2>{e(fam)}</h2>
  <div class="pdis">Les métiers de cette famille :</div><ul class="toc2 dark">{names}</ul><div class="dt">{tiles}</div>''',
            "", f"fam:{fi}", header=False)
        for sect, ps in secs.items():
            code = ps[0]["code_secteur"]
            duos = " · ".join(f'<b style="font-family:\'{DUOS[k]["titre"][0]}\';font-weight:{DUOS[k]["titre"][2]}">{DUOS[k]["titre"][1]}</b>'
                              + ("" if DUOS[k]["texte"][1] == DUOS[k]["titre"][1] else f' + {DUOS[k]["texte"][1]}')
                              + f' <span>({pgl("duo:" + k)})</span>' for k in DUOS_SECT[code])
            for j in range(0, len(ps), 2):
                head = (f'<div class="sh"><div><div class="kick">{e(fam)}</div><h2>{e(sect)}</h2></div>'
                        f'<div class="shr"><p><b>Idéal pour :</b> {e(ps[0]["ideal"])}</p><p><b>Polices conseillées :</b> {duos}</p></div></div>'
                        if j == 0 else "")
                add("pals", head + "".join(card(p) for p in ps[j:j + 2]),
                    f"Livret {v} · {e(sect)} · {ps[j]['id']} à {ps[min(j + 1, len(ps) - 1)]['id']}",
                    f"sect:{code}" if j == 0 else None)


def credits_photos():
    if not CREDITS:
        return
    noms = {q["code_secteur"]: q["secteur"] for q in PALS}
    def metier(k):
        code, _, num = k.partition("-")
        return noms.get(code, code) + (f" ({num})" if num else "")
    def sans_accent(t):
        return unicodedata.normalize("NFD", t).encode("ascii", "ignore").decode().lower()
    rows = sorted(CREDITS.items(), key=lambda kv: (sans_accent(metier(kv[0])), kv[0]))
    MAX = 30  # lignes au plus par page, réparties à parts égales
    nb = -(-len(rows) // MAX)
    PAR = -(-len(rows) // nb)
    tranches = [rows[i:i + PAR] for i in range(0, len(rows), PAR)]
    for i, tr in enumerate(tranches):
        lignes = "".join(f'<tr><td><b>{e(metier(k))}</b></td><td>{e(v["titre"])}</td><td>{e(v["auteur"] or "Auteur inconnu")}</td><td>{e(v["lic"])}</td></tr>'
                         for k, v in tr)
        tete = (f'''<div class="kick">Crédits</div><h2>Crédits photos</h2>
  <p class="lead">Les photos des maquettes viennent de {" et ".join(sorted({v.get("source", "Pexels") for v in CREDITS.values()}))},
  sous licence libre. Elles illustrent les maquettes : pour votre site, utilisez vos propres photos.</p>''' if i == 0
                else '<div class="kick">Crédits</div><h2>Crédits photos (suite)</h2>')
        pied = ('<p class="credn">Photos recadrées. Licence Pexels : pexels.com/fr-fr/licence.</p>'
                if i == len(tranches) - 1 else "")
        add("text", f'''{tete}
  <table class="cred"><tr><th>Métier</th><th>Photo</th><th>Auteur</th><th>Licence</th></tr>{lignes}</table>
  {pied}''', "Crédits photos", "credits" if i == 0 else None)


def quatrieme():
    add("back", f'''{LOGO.replace('class="logo"', 'class="logo big"')}
  <h2>Merci d’avoir choisi NUANCES</h2>
  <p>Une collection Emk Blue Diamond. Retrouvez nos autres guides et outils sur <b>emkbluediamond.mychariow.shop</b></p>''',
        header=False)


def build():
    """Le guide en 4 livrets : 1 = mode d’emploi et polices, 2 à 4 = les palettes (3 familles chacun)."""
    VOL[0] = 1
    cover()
    bienvenue()
    plan()
    index_secteurs()
    part_page("1", "Comprendre une palette", "part1",
              "Avant de choisir, quelques pages pour savoir lire une fiche et comprendre ce que fait chaque couleur sur un site.",
              [("Comment lire une fiche", "anatomie"), ("Les 7 couleurs et leur rôle", "roles"), ("Les 4 types de fond", "fonds"),
               ("Bien choisir sa palette", "choisir")])
    partie1()
    part_page("2", "Choisir ses polices", "part2",
              "Les polices donnent la voix de votre marque. Ici : les règles à suivre et les 32 duos, un par page, avec le métier qui leur va.",
              [("Les 6 règles d’une bonne typographie", "duos"), ("Les 32 duos en un coup d’œil", "duos-liste"), ("Les 32 fiches de duos, une par page", "duo:" + next(iter(DUOS)))])
    partie2()
    part_page("3", "Utiliser vos couleurs et vos polices", "part3",
              "Votre palette est choisie : voici comment l’appliquer, que vous travailliez dans Canva, avec une IA ou dans le code.",
              [("Dans Canva, Figma ou avec une IA", "outils"), ("Dans le code de votre site", "code"), ("Aller plus loin et licence", "plus")])
    partie3()
    credits_photos()
    quatrieme()
    for v in LIVRETS:
        VOL[0] = v
        couverture_livret(v)
        sommaire_livret(v)
        anatomie(f"anatomie:{v}", f"Livret {v} · Comment lire une fiche")
        partie4(v)
        quatrieme()
    return {v: fr_typo(resoudre(v, "\n".join(h for w, h in PAGES if w == v))) for v in sorted({w for w, _ in PAGES})}


def fr_typo(html):
    """Espaces insécables du français (avant : ; ? ! % », après «), hors balises et hors blocs de code."""
    parts = re.split(r"(<pre.*?</pre>|<style.*?</style>|<[^>]+>)", html, flags=re.S)
    for i, t in enumerate(parts):
        if i % 2 == 0 and t:
            t = t.replace("'", "’")
            t = re.sub(r" ([:;?!%»])", "\u00a0\\1", t)
            t = re.sub(r"« ", "«\u00a0", t)
            t = re.sub(r"(\d) (\d{3})\b", "\\1\u00a0\\2", t)
            parts[i] = t
    return "".join(parts)


guide_faces = "\n".join(
    f'@font-face{{font-family:"{m[1]}";src:url("../polices-guide/{f.name}");font-weight:{m[2]};font-style:{m[3]}}}'
    for f in sorted((ROOT / "polices-guide").glob("*.woff2")) if (m := re.match(r"(.+)-latin-(\d+)-(normal|italic)\.woff2", f.name)))
CSS = FACES + "\n" + guide_faces + "\n" + (ROOT / "style.css").read_text(encoding="utf-8") + MQ.CSS
MQ.K = sys.modules[__name__]

if __name__ == "__main__":
    alleger_photos()
    for v, body in build().items():
        doc = (f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>NUANCES — Livret {v} · {NOMS_LIVRETS[v]}</title>'
               f'<style>{CSS}</style></head><body>{body}</body></html>')
        (OUT / f"nuances-{v}.html").write_text(doc, encoding="utf-8")
        print(f"Livret {v} :", OUT / f"nuances-{v}.html", "—", sum(1 for w, _ in PAGES if w == v), "pages")
