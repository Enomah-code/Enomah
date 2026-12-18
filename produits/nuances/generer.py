"""NUANCES v2 — génère la bibliothèque de palettes (JSON, CSV, CSS, Tailwind, codes détaillés).

Principes v3 : la répartition réelle du web, sans le look « site IA ».
  * 4 types de fond, dans chaque métier : blanc ×4 (#FFFFFF, la couleur vit dans de grands aplats),
    teinté ×2 (clair mais franchement coloré), champ ×2 (grand aplat de couleur), profond ×2 (sombre ET coloré).
  * Ce qui fait le « site IA », ce n’est pas le blanc : c’est le même modèle partout (violet, dégradé, Inter).
  * 5 rôles lisibles : fond, section (aplat secondaire), texte, bouton, accent (+ surface, texte doux).
  * Chaque palette reçoit un duo de polices choisi pour son secteur (polices.py).
  * Filtres anti-clichés : violet saturé, bleu marine + doré, crème + terracotta, couleurs Tailwind par défaut.

Usage : python3 generer.py   -> écrit livrables/data/*
"""
from __future__ import annotations

import csv
import json
import re
import math
import random
from pathlib import Path

from colorlib import (color_name, contrast, delta_e, hex_to_cmyk, hex_to_hsl, hex_to_oklch, hex_to_rgb, oklch_to_hex,
                      srgb_to_oklab)
from polices import DUOS, SECTEURS as DUOS_SECTEUR, lien_google
from secteurs import AMBIANCES, FAMILLES, PALETTES_PAR_SECTEUR, REELS

OUT = Path(__file__).parent / "livrables"
SEED = 20270101

HARMONIES = {
    "mono": ("Monochrome + accent", "une seule teinte déclinée en plusieurs clartés, réveillée par un accent contrasté"),
    "analogue": ("Analogue", "des teintes voisines sur le cercle chromatique, pour une harmonie naturelle et fluide"),
    "complementaire": ("Complémentaire", "deux teintes opposées sur le cercle : le contraste attire l'œil là où il faut"),
    "split": ("Complémentaire adjacente", "la teinte principale associée aux deux voisines de son opposée : vif mais équilibré"),
    "triadique": ("Triadique", "trois teintes réparties à égale distance : riche, joyeux, plein d'énergie"),
    "terre": ("Tons de terre", "des teintes minérales et végétales, pour un rendu chaleureux et authentique"),
}

SOLS = {
    "champ": ("Fond coloré", "La couleur occupe tout l'écran : la marque se reconnaît en une seconde, avant même de lire."),
    "teinte": ("Fond teinté", "Un fond clair mais franchement coloré : doux à lire, une alternative chaleureuse au blanc."),
    "profond": ("Fond profond", "Un fond sombre qui garde sa couleur (jamais du noir) : élégant, feutré, il fait briller le bouton."),
    "blanc": ("Fond blanc", "Le fond le plus lisible et le plus utilisé du web. Il n'est jamais fade ici : la couleur prend toute sa place dans de grands aplats de section, le bouton et les détails."),
}
# Probabilités des types de fond selon l'ambiance
SOL_PAR_AMBIANCE = {
    "Audacieuse": {"champ": .55, "teinte": .2, "profond": .2, "papier": .05},
    "Solaire": {"champ": .55, "teinte": .3, "profond": .1, "papier": .05},
    "Chaleureuse": {"champ": .35, "teinte": .35, "profond": .2, "papier": .1},
    "Nature": {"champ": .3, "teinte": .4, "profond": .2, "papier": .1},
    "Douce": {"champ": .25, "teinte": .6, "profond": .05, "papier": .1},
    "Sobre": {"champ": .15, "teinte": .3, "profond": .3, "papier": .25},
    "Minimaliste": {"champ": .2, "teinte": .2, "profond": .3, "papier": .3},
    "Premium": {"champ": .15, "teinte": .25, "profond": .5, "papier": .1},
    "Tech": {"champ": .3, "teinte": .2, "profond": .45, "papier": .05},
}
# Intensité de couleur selon l'ambiance
CHROMA = {"Douce": .62, "Sobre": .72, "Minimaliste": .8, "Premium": .82, "Nature": .82, "Chaleureuse": 1.0,
          "Audacieuse": 1.12, "Solaire": 1.1, "Tech": 1.0}
PARTS = {"champ": (55, 20, 13, 7, 5), "teinte": (50, 25, 13, 7, 5), "profond": (55, 20, 12, 8, 5), "blanc": (50, 28, 12, 6, 4)}
# Répartition des fonds dans chaque métier (10 palettes) : 40 % blanc, 40 % coloré (teinté + plein), 20 % sombre
PLAN_FONDS = ["blanc"] * 4 + ["teinte"] * 2 + ["champ"] * 2 + ["profond"] * 2
PLAN_FONDS_SECT = {"BARL": ["blanc"] * 2 + ["teinte"] * 2 + ["champ"] * 2 + ["profond"] * 4}  # un bar vit le soir
BLANC = "#FFFFFF"

CLICHES = ["#6366F1", "#8B5CF6", "#7C3AED", "#4F46E5", "#A855F7", "#3B82F6", "#EC4899", "#10B981", "#F59E0B", "#0EA5E9",
           "#14B8A6", "#F43F5E", "#64748B", "#1E293B", "#0F172A"]
DUO_ORDRE = [0, 1, 2, 0, 1, 0, 2, 1, 0, 2]  # 4 × duo principal, 3 × chacun des deux autres


def U(r, a, b):
    return r.uniform(a, b)


def wrap(h):
    return h % 360


def lch(L, C, H):
    return oklch_to_hex(max(0, min(1, L)), max(0, C), wrap(H))


def push(L, C, H, against, target, d):
    """Éclaircit (d=+1) ou assombrit (d=-1) jusqu'au contraste visé contre `against`."""
    for _ in range(100):
        hx = lch(L, C, H)
        if contrast(hx, against) >= target:
            return hx
        L += 0.01 * d
        if not 0 <= L <= 1:
            break
    return lch(L, C, H)


def best_on(color, options, target=4.5):
    """Couleur de texte la plus lisible sur `color` : d'abord parmi les couleurs de la palette, sinon blanc cassé / quasi-noir."""
    good = [o for o in options if contrast(o, color) >= target]
    if good:
        return max(good, key=lambda o: contrast(o, color))
    return max(["#FFFDF8", "#15120F"], key=lambda o: contrast(o, color))


def hues(r, hue, harm):
    j = lambda: r.uniform(-12, 12)
    if harm == "mono":
        h2, h3 = hue + j() * 0.4, hue + r.choice([1, -1]) * r.uniform(120, 200)
    elif harm == "analogue":
        s = r.choice([1, -1])
        h2, h3 = hue + s * (32 + j()), hue - s * (50 + j())
    elif harm == "complementaire":
        h2, h3 = hue + 180 + j(), hue + r.uniform(-30, 30) + 60
    elif harm == "split":
        h2, h3 = hue + 150 + j(), hue + 210 + j()
    elif harm == "triadique":
        h2, h3 = hue + 120 + j(), hue + 240 + j()
    else:  # terre
        h2, h3 = r.uniform(45, 85), r.choice([r.uniform(20, 45), r.uniform(120, 160)])
    return wrap(h2), wrap(h3)


def harmonie(h1, h2, h3):
    """Nom de l'harmonie d'après l'écart réel des teintes."""
    d = lambda a, b: abs((a - b + 180) % 360 - 180)
    d12, d13 = d(h1, h2), d(h1, h3)
    if d12 < 22:
        return "mono"
    if all(20 <= h <= 100 for h in (h1, h2)) and d13 < 80:
        return "terre"
    if d12 < 70:
        return "analogue"
    if 150 <= d12 <= 210:
        return "complementaire"
    if 95 <= d12 <= 145 and 95 <= d13:
        return "triadique"
    return "split"


# Métiers de confiance : couleurs plus retenues, grands aplats profonds plutôt que vifs.
SERIEUX = {"BANK", "ASSU", "COMP", "JURI", "CONS", "INVS", "UNIV", "PUBL", "CYBR", "CLIN", "DENT", "PHAR"}
# Métiers où le rose est un code du secteur ; ailleurs, un rouge éclairci (rose) n'a pas sa place en grand aplat.
TECH = {"SAAS", "FINT", "CYBR", "DATA", "TELC"}
# Métiers où le brun (café, bois, terre, cuir) est crédible ; ailleurs, un orange ou un jaune foncé vire au chocolat.
BRUN_OK = {"CAFE", "ARTI", "DECO", "ARCH", "BIOE", "AGRI", "HOTL", "SPAA", "COSM", "PATI", "WAXA", "BIJX", "MODE"}
ROSE_OK = {"PATI", "ONGL", "ENFA", "COSM", "EVNT", "MODE", "SPAA", "BARL", "MUSI", "ARTS", "WAXA", "ECOM", "FITN", "AGWB"}


def cap(hx, code, grand=True):
    """Garde-fous des grands aplats : pas de rose hors des métiers concernés, pas de cyan fluo, retenue des métiers sérieux."""
    L, C, H = hex_to_oklch(hx)
    if code not in ROSE_OK and (H >= 340 or H <= 32) and L > .56 and C > .06:
        L = .48
    if 165 <= H <= 230 and L > .6:
        C = min(C, .1)
    if code in SERIEUX and (H >= 340 or H <= 45) and L > .82:  # fond rose ou pêche pâle : ivoire, plus posé
        H, C = 80, min(C, .03)
    if code in SERIEUX and (H >= 340 or H <= 45) and .3 < L <= .82:  # rouge sérieux : bordeaux, pas saumon ni bois de rose
        L, C = min(L, .42), min(max(C, .09), .13)
    elif code in SERIEUX and grand:
        C = min(C, .12 if L < .5 else .08)
    lmin = .68 if H < 70 else .8  # sous ces clartés, un orange vire au caramel et un jaune au kaki
    if code not in BRUN_OK and 35 <= H <= 105 and L < lmin and C > .03:  # orange ou jaune assombri = chocolat, olive, laiton
        L, C = lmin + (H % 10) / 200, max(C, .14)
    return lch(L, C, H)


def build(r, mood, trip, sol, code=""):
    k = CHROMA[mood]
    hue, h2, h3 = (wrap(h + r.uniform(-8, 8)) for h in trip)
    brun = lambda h: code not in BRUN_OK and 35 <= h <= 105
    if sol == "profond" and brun(hue):  # fond profond orange/jaune = chocolat : on prend la teinte suivante
        nb = h2 if not brun(h2) else h3 if not brun(h3) else None
        if nb is not None:  # l'orange passe en accent (pas le jaune : marine + jaune = le cliché « marine et doré »)
            hue, h2, h3 = nb, (h3 if nb == h2 else h2), (hue if hue < 65 else h3 if not 65 <= h3 <= 100 else wrap(hue - 35))
    harm = harmonie(hue, h2, h3)
    warm = r.uniform(65, 95)
    cream = lch(U(r, .955, .975), U(r, .015, .03), r.choice([warm, hue]))
    dark_ink = lambda h: lch(U(r, .17, .25), U(r, .025, .06), h)

    if sol == "champ":
        bgL = U(r, .62, .86) if mood != "Douce" else U(r, .80, .90)
        bg = lch(bgL, U(r, .11, .19) * k, hue)
        ink = dark_ink(r.choice([hue, h2, hue]))
        light = contrast(cream, bg) > contrast(ink, bg)
        if light:
            ink = cream
        ink = push(*hex_to_oklch(ink), bg, 6, +1 if light else -1)
        if r.random() < .5:
            sec = lch(U(r, .24, .34), U(r, .06, .11) * k, h2)
        else:
            sec = lch(U(r, .90, .95), U(r, .02, .05), r.choice([h2, warm]))
        btn = r.choice([ink, ink, sec]) if r.random() < .7 else lch(U(r, .28, .4), U(r, .1, .16) * k, h3)
    elif sol == "teinte":
        tiede = [] if code in SERIEUX | TECH else [warm]  # pas de fond pêche ou karité pour une banque ou un SaaS
        bg = lch(U(r, .885, .95), U(r, .035, .075) * min(k, 1), r.choice([hue, hue, h2] + tiede))
        ink = push(*hex_to_oklch(dark_ink(r.choice([hue, h2]))), bg, 10, -1)
        sec = lch(U(r, .5, .76), U(r, .12, .19) * k, hue)
        btn = lch(U(r, .3, .44), U(r, .1, .16) * k, r.choice([hue, h2])) if r.random() < .6 else ink
    elif sol == "profond":
        bgL = U(r, .22, .32) if not 35 <= wrap(hue) <= 100 else U(r, .28, .35)  # un brun trop sombre ressemble à du noir
        bg = lch(bgL, U(r, .06, .1) * max(k, .85), hue)
        if (hue <= 35 or hue >= 345) and code not in BRUN_OK:  # rouge profond peu saturé = chocolat : on le veut bordeaux
            bg = lch(bgL, U(r, .1, .13), hue)
        ink = push(*hex_to_oklch(cream), bg, 10, +1)
        if r.random() < .5:
            sec = lch(U(r, .87, .93), U(r, .03, .06), r.choice([h2, warm]))
        else:
            sec = lch(U(r, .7, .84), U(r, .12, .18) * k, h2)
        btn = lch(U(r, .74, .88), U(r, .12, .18) * k, r.choice([h3, h2]))
    else:  # blanc : fond #FFFFFF, la couleur vit dans les aplats de section, le bouton et l'accent
        bg = BLANC
        ink = push(*hex_to_oklch(dark_ink(hue)), bg, 12, -1)
        if r.random() < .7:
            sec = lch(U(r, .42, .74), U(r, .13, .2) * max(k, .8), hue)
        else:  # aplat profond, très chic sur du blanc
            sec = lch(U(r, .26, .36), U(r, .07, .12) * max(k, .85), hue)
        btn = r.choice([ink, lch(U(r, .3, .45), U(r, .11, .17) * max(k, .8), r.choice([hue, h2])),
                        lch(U(r, .3, .45), U(r, .11, .17) * max(k, .8), r.choice([hue, h2]))])

    bg = cap(bg, code) if bg != BLANC else bg
    sec = cap(sec, code)
    btn = cap(btn, code, grand=False)
    acc = lch(U(r, .62, .86), U(r, .14, .2) * max(k, .8), h3)
    if 165 <= h3 <= 230:  # accent cyan : moins fluo
        acc = lch(U(r, .6, .75), U(r, .1, .14), h3)
    elif h3 >= 345 or h3 <= 35:  # rouge ou corail franc, pas rose poudré
        acc = lch(U(r, .56, .66), U(r, .16, .2), h3)
    elif 225 <= h3 <= 270:  # vrai bleu, pas bleu ciel pastel
        acc = lch(U(r, .52, .62), U(r, .14, .18), h3)
    elif 35 < h3 <= 105:  # orange et jaune bien lumineux
        acc = lch(U(r, .74, .86), U(r, .15, .19), h3)
    Lb, Cb, Hb = hex_to_oklch(bg)
    dark = Lb < .5
    if bg == BLANC:
        surface = lch(U(r, .965, .975), U(r, .008, .016), hue)
    elif dark:
        surface = lch(Lb + U(r, .07, .1), Cb * .9, Hb)
    elif hex_to_oklch(ink)[0] < .5:  # texte foncé : cartes presque blanches, teintées du fond
        surface = lch(U(r, .965, .98), min(Cb * .25, .02), Hb)
    else:
        surface = lch(Lb - U(r, .07, .1), Cb, Hb)
    on_sec = best_on(sec, [ink, bg, cream])
    on_btn = best_on(btn, [bg, cream, ink])
    on_acc = best_on(acc, [ink, bg])
    L1, C1, H1 = hex_to_oklch(ink)
    muted = push(L1 + (Lb - L1) * .35, C1, H1, bg, 4.6, -1 if Lb > L1 else +1)

    colors = {"fond": bg, "surface": surface, "texte": ink, "texte_doux": muted, "primaire": btn, "secondaire": sec, "accent": acc}
    checks = {
        "texte_fond": round(contrast(ink, bg), 1),
        "texte_doux": round(contrast(muted, bg), 1),
        "section": round(contrast(on_sec, sec), 1),
        "bouton": round(contrast(on_btn, btn), 1),
        "bouton_fond": round(contrast(btn, bg), 1),
        "accent": round(contrast(on_acc, acc), 1),
        "texte_surface": round(contrast(ink, surface), 1),
    }
    return dict(sol=sol, theme="sombre" if dark else "clair", couleurs=colors, sur_primaire=on_btn, sur_secondaire=on_sec,
                sur_accent=on_acc, contrastes=checks, harmonie=harm, ambiance=mood)


def valid(p):
    c, k = p["couleurs"], p["contrastes"]
    if k["texte_fond"] < (5.5 if p["sol"] == "champ" else 9) or k["texte_doux"] < 4.5 or k["section"] < 4.5 \
            or k["bouton"] < 4.5 or k["accent"] < 4.5 or k["bouton_fond"] < 2.2 or k.get("texte_surface", 9) < 7:
        return False
    if c["fond"] != BLANC and delta_e(c["surface"], c["fond"]) < .06:  # les cartes doivent se détacher du fond
        return False
    if delta_e(c["secondaire"], c["fond"]) < .14 or abs(hex_to_oklch(c["secondaire"])[0] - hex_to_oklch(c["fond"])[0]) < .1:
        return False  # deux aplats voisins doivent se distinguer en clarté
    if delta_e(c["accent"], c["fond"]) < .12 or delta_e(c["accent"], c["secondaire"]) < .08:
        return False
    d = delta_e(c["primaire"], c["secondaire"])
    if .001 < d < .1:  # bouton = section, c’est voulu ; bouton « presque » section, c’est une erreur
        return False
    return True


VIOLET_OK = {"MUSI", "BARL", "ONGL", "ARTS", "EVNT", "GAME", "RELI"}


def is_cliche(p, code=""):
    c = p["couleurs"]
    for key in ("fond", "secondaire"):  # lavande / lilas en grand aplat : le fond « SaaS IA »
        L, C, H = hex_to_oklch(c[key])
        if 255 <= H <= 322 and C > .05 and not (code in VIOLET_OK and C <= .12 and L < .45):
            return True
    for key in ("fond", "secondaire", "primaire", "accent"):
        L, C, H = hex_to_oklch(c[key])
        if 262 <= H <= 315 and C > .11:  # violet / indigo saturé
            return True
        if min(delta_e(c[key], x) for x in CLICHES) < .07:
            return True
    Lf, Cf, Hf = hex_to_oklch(c["fond"])
    for key in ("accent", "primaire", "secondaire"):  # bleu marine + doré
        L, C, H = hex_to_oklch(c[key])
        if Lf < .35 and 225 <= Hf <= 275 and 65 <= H <= 100 and C > .08:
            return True
    Lb, Cb, Hb = hex_to_oklch(c["primaire"])
    if Lf > .9 and Cf < .05 and 25 <= Hb <= 52 and .09 < Cb < .18 and .48 < Lb < .7:  # crème + bouton terracotta
        return True
    return False


def signature(p):
    if "_sig" not in p:
        c = p["couleurs"]
        p["_sig"] = [srgb_to_oklab(hex_to_rgb(c[k])) for k in ("fond", "secondaire", "primaire", "accent")]
    return p["_sig"]


def distance(p, q):
    a, b = signature(p), signature(q)
    d = math.dist
    if d(a[0], b[0]) > .45:
        return 1.0
    return .38 * d(a[0], b[0]) + .27 * d(a[1], b[1]) + .2 * d(a[2], b[2]) + .15 * d(a[3], b[3])


EFFETS = {
    "champ": ["Le {f} en plein écran fait toute l'identité ; le {t} donne la force du texte et le {s} structure les sections.",
              "Un grand aplat {f} : la marque est reconnaissable de loin. Le {s} calme le jeu sur les sections de lecture.",
              "Le {f} occupe l'espace comme une affiche ; le {a} n'apparaît qu'en petites touches pour attirer l'œil."],
    "teinte": ["Un fond {f}, doux mais coloré, porte un texte {t} très lisible ; le {s} s'invite en grands aplats de section.",
               "Le {f} donne à la page une douceur colorée : elle respire, et le {s} donne du rythme.",
               "Fond {f} pour la lecture, aplats {s} pour les moments forts, {a} pour le détail qui fait sourire."],
    "profond": ["Le {f} profond crée une ambiance feutrée ; le {p} du bouton ressort comme une lumière.",
                "Un fond {f} qui reste coloré, jamais noir : élégant, avec un {s} qui éclaire les sections.",
                "Le {f} pose une atmosphère de soirée ; le texte {t} reste confortable et le {a} signe les détails."],
    "blanc": ["Un fond blanc net pour lire, et un grand aplat {s} qui fait toute la personnalité de la page.",
              "Le blanc laisse toute la place au {s} : affirmé sans être bruyant, avec un bouton {p} qu'on ne rate pas.",
              "Blanc pour lire, {s} pour marquer, {a} pour le détail : un équilibre classique, jamais fade."],
}
RECETTES = {
    "champ": "Le {f} en fond du haut de page, puis alternez avec des sections {s}. Bouton {p}, et le {a} une seule fois par écran.",
    "teinte": "Gardez le {f} comme fond général, une section sur deux en {s}. Le bouton {p} doit être le seul élément de sa couleur.",
    "profond": "Fond {f} partout, sections {s} pour les témoignages ou les prix. Le bouton {p} est la seule zone claire et vive.",
    "blanc": "Fond blanc pour le texte, un grand bandeau {s} en haut ou au milieu de page (et en pied de page). Bouton {p}, accent {a} sur les badges.",
}
CONSEILS = {
    "Sobre": "La sobriété vient de la retenue : un seul aplat {s} par page suffit.",
    "Premium": "Laissez beaucoup d'espace et de grands titres en graisse normale : le luxe, c'est la place.",
    "Chaleureuse": "Placez le {s} derrière les témoignages et les photos de personnes : la page devient plus humaine.",
    "Audacieuse": "Osez le titre géant en haut de page et un seul bouton {p} par écran.",
    "Douce": "Arrondissez les angles des cartes et des boutons, aérez : la douceur est aussi une question d'espace.",
    "Nature": "Mariez ces couleurs à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.",
    "Tech": "Utilisez le {a} pour les graphiques, liens et états actifs, jamais en grand aplat.",
    "Solaire": "Alternez des sections {s} et {f} pour rythmer la page ; le {a} fait chanter les promotions.",
    "Minimaliste": "Une seule couleur vive suffit : le {a} devient la signature de la marque.",
}


V = "aeiouyàâéèêëîïôöûüœæAEIOUYÀÂÉÈÊÎÔÛŒ"


def fr(t):
    """Élisions françaises (le orange -> l’orange, du ocre -> de l’ocre) et apostrophes typographiques."""
    t = re.sub(rf"\b([Ll])e ([{V}])", r"\1’\2", t)
    t = re.sub(rf"\b([Dd])u ([{V}])", r"\1e l’\2", t)
    t = re.sub(rf"\b([Ll])a ([{V}])", r"\1’\2", t)
    return t.replace("'", "’")


def describe(p, ideal):
    c = p["couleurs"]
    n = {k: color_name(v) for k, v in c.items()}
    ctx = dict(f=n["fond"].lower(), s=n["secondaire"].lower(), p=n["primaire"].lower(), a=n["accent"].lower(),
               t=n["texte"].lower())
    rr = random.Random(c["fond"] + c["accent"])
    p["noms"] = n
    eff = rr.choice(EFFETS[p["sol"]]).format(**ctx)
    p["effet"] = fr(eff[0].upper() + eff[1:])
    p["recette"] = fr(RECETTES[p["sol"]].format(**ctx))
    p["conseil"] = fr(CONSEILS[p["ambiance"]].format(**ctx))
    p["sol_nom"], p["sol_desc"] = SOLS[p["sol"]][0], fr(SOLS[p["sol"]][1])
    p["harmonie_nom"], p["harmonie_desc"] = HARMONIES[p["harmonie"]]
    p["proportions"] = dict(zip(("fond", "secondaire", "texte", "primaire", "accent"), PARTS[p["sol"]]))
    p["ideal"] = ideal


def pick_sol(r, mood):
    pr = SOL_PAR_AMBIANCE[mood]
    x, acc = r.random(), 0
    for s, v in pr.items():
        acc += v
        if x <= acc:
            return s
    return "teinte"


# Retouches après relecture : palettes qui ne collaient pas au métier (rose pour un garage, rouge sang pour la
# cybersécurité, olive boueux, vert pomme criard, fond sombre pour un site d'enfants…). Chacune est refaite à part,
# avec son propre tirage, sans changer les autres palettes du guide : (ambiance, fond, (teinte, teinte 2, teinte 3)).
RETOUCHES = {
    "AUTO-07": ("Audacieuse", "teinte", (245, 28, 55)),
    "CYBR-08": ("Tech", "champ", (222, 248, 160)),
    "CYBR-09": ("Tech", "blanc", (246, 195, 150)),
    "DATA-10": ("Sobre", "blanc", (250, 200, 30)),
    "CONS-10": ("Sobre", "profond", (165, 215, 30)),
    "SPAA-07": ("Douce", "blanc", (155, 70, 30)),
    "PSYC-06": ("Douce", "blanc", (45, 150, 240), 3),
    "FORM-10": ("Tech", "champ", (245, 210, 40), 1),
    "ENFA-02": ("Solaire", "champ", (230, 30, 145), 3),
    "ENFA-04": ("Solaire", "teinte", (25, 235, 145)),
    "ENFA-08": ("Douce", "champ", (165, 30, 245)),
    "WAXA-03": ("Chaleureuse", "champ", (50, 165, 22)),
    # 2e relecture : olive boueux, laiton sale, vert prairie criard, vert menthe sur cacao, orchidée sur vert
    "SAAS-10": ("Audacieuse", "profond", (155, 25, 60)),
    "FINT-08": ("Tech", "profond", (165, 60, 210)),
    "NUTR-05": ("Solaire", "teinte", (60, 145, 25)),
    "ECOL-02": ("Solaire", "blanc", (250, 145, 40)),
    "UNIV-09": ("Premium", "champ", (240, 20, 60)),
    "MODE-08": ("Audacieuse", "teinte", (60, 25, 340)),
    "MODE-09": ("Audacieuse", "profond", (25, 60, 200), 0),
    "MODE-10": ("Audacieuse", "teinte", (30, 200, 60)),
    "BIJX-07": ("Premium", "blanc", (20, 250, 160)),
    "DECO-08": ("Minimaliste", "blanc", (45, 160, 25)),
    "ARTI-09": ("Chaleureuse", "profond", (45, 75, 25)),
    "ARTI-10": ("Chaleureuse", "profond", (50, 25, 80)),
}


def retouche(pid, code, autres, used_fonds):
    mood, sol, trip, *graine = RETOUCHES[pid]
    if graine:  # tirage choisi à l'œil parmi plusieurs candidats : on garde le premier valide de cette graine
        r2 = random.Random(f"{pid}{graine[0]}")
        for _ in range(3000):
            cand = build(r2, mood, trip, sol, code)
            if valid(cand) and not is_cliche(cand, code):
                return cand, min((distance(cand, q) for q in autres), default=1)
    r2 = random.Random(pid)
    best, best_d = None, -1
    for attempt in range(4000):
        cand = build(r2, mood, trip, sol, code)
        if cand["sol"] != sol or not valid(cand) or is_cliche(cand, code) or (cand["couleurs"]["fond"] in used_fonds and sol != "blanc"):
            continue
        d = min((distance(cand, q) for q in autres), default=1)
        if d > best_d:
            best, best_d = cand, d
        if d > .12:
            break
    assert best is not None, pid
    return best, best_d


def generate():
    r = random.Random(SEED)
    allp, used_names, used_fonds, sortie = [], set(), set(), {}
    for fam, sectors in FAMILLES:
        for code, nom, anchors, moods, ideal in sectors:
            made, sols_sect = [], []
            plan = PLAN_FONDS_SECT.get(code, PLAN_FONDS)[:]
            r.shuffle(plan)
            for i in range(PALETTES_PAR_SECTEUR):
                mood = moods[i % len(moods)] if i < 7 else r.choice(moods)
                liste = REELS[code][0] if i < 7 else REELS[code][1]
                base = i if i < 7 else i - 7
                best, best_d = None, -1
                essais = [plan[i]] + [x for x in ("teinte", "champ", "blanc", "profond") if x != plan[i]]
                for attempt in range(1600):
                    if attempt % 400 == 0 and attempt and best is not None:
                        break
                    trip = liste[(base + attempt // 60) % len(liste)]
                    sol = essais[attempt // 400]
                    cand = build(r, mood, trip, sol, code)
                    if not valid(cand) or is_cliche(cand, code) or (cand["couleurs"]["fond"] in used_fonds and sol != "blanc"):
                        continue
                    d = min((distance(cand, q) for q in allp + made), default=1)
                    if d > best_d:
                        best, best_d = cand, d
                    if d > .1:
                        break
                p = best
                assert p is not None, (code, i)
                sols_sect.append(p["sol"])
                used_fonds.add(p["couleurs"]["fond"])
                finir(p, code, i, fam, nom, ideal, best_d, used_names)
                made.append(p)
                pid = p["id"]
                if pid in RETOUCHES:  # refaite à part : le tirage et les palettes suivantes restent inchangés
                    q, qd = retouche(pid, code, allp + made, used_fonds)
                    sortie[pid] = (q, (code, i, fam, nom, ideal, qd))
            allp.extend(made)
    for pid, (q, args) in sortie.items():  # nommées en dernier : les noms des autres palettes ne bougent pas
        finir(q, *args, used_names)
    return [sortie[p["id"]][0] if p["id"] in sortie else p for p in allp]


def finir(p, code, i, fam, nom, ideal, best_d, used_names):
    p["id"] = f"{code}-{i + 1:02d}"
    p["famille"], p["secteur"], p["code_secteur"] = fam, nom, code
    p["audacieuse"] = i >= 7
    describe(p, ideal)
    duo_id = DUOS_SECTEUR[code][DUO_ORDRE[i]]
    d = DUOS[duo_id]
    p["typo"] = dict(duo=duo_id, titre=d["titre"][1], titre_graisse=d["titre"][2], texte=d["texte"][1],
                     texte_graisse=d["texte"][2], chiffres=d.get("chiffres", (None, None))[1], google=lien_google(d))
    nm = p["noms"]
    # le nom suit les deux couleurs qui se voient le plus : sur fond blanc, le bouton (primaire) et les sections
    a, b = (nm["primaire"], nm["secondaire"]) if p["sol"] == "blanc" else (nm["fond"], nm["secondaire"])
    if a == b:  # « Vert jade & Vert jade » : on prend la couleur suivante qui porte un autre nom
        b = next((nm[r] for r in ("accent", "secondaire", "primaire", "fond", "texte") if nm[r] != a), b)
    base = f"{a} & {b}"
    name, k = base, 2
    while name in used_names:
        name = f"{base} {['II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'][min(k - 2, 6)]}"
        k += 1
    used_names.add(name)
    p["nom"] = name
    p["distance_min"] = round(best_d, 3)


ROLES = ["fond", "surface", "texte", "texte_doux", "primaire", "secondaire", "accent"]
ROLE_NOM = {"fond": "fond", "surface": "surface", "texte": "texte", "texte_doux": "texte doux", "primaire": "bouton",
            "secondaire": "section", "accent": "accent"}


def export(palettes):
    data = OUT / "data"
    data.mkdir(parents=True, exist_ok=True)
    for p in palettes:
        p.pop("_sig", None)
    (data / "palettes.json").write_text(json.dumps(palettes, ensure_ascii=False, indent=1), encoding="utf-8")

    with open(data / "palettes.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["ID", "Nom", "Famille", "Secteur", "Ambiance", "Type de fond", "Fond", "Section", "Texte", "Bouton",
                    "Accent", "Surface", "Texte doux", "Texte sur bouton", "Texte sur section", "Police titres",
                    "Police texte", "Lien Google Fonts", "Contraste texte/fond", "Contraste bouton"])
        for p in palettes:
            c, t = p["couleurs"], p["typo"]
            w.writerow([p["id"], p["nom"], p["famille"], p["secteur"], p["ambiance"], p["sol_nom"], c["fond"], c["secondaire"],
                        c["texte"], c["primaire"], c["accent"], c["surface"], c["texte_doux"], p["sur_primaire"],
                        p["sur_secondaire"], t["titre"], t["texte"], t["google"], p["contrastes"]["texte_fond"],
                        p["contrastes"]["bouton"]])

    css = ["/* NUANCES — variables CSS. Ajoutez la classe .palette-xxxx-00 sur <body> (ou copiez le bloc dans :root).",
           "   Chaque bloc indique aussi son duo de polices et le lien Google Fonts à mettre dans <head>. */\n"]
    for p in palettes:
        c, t = p["couleurs"], p["typo"]
        css.append(f"/* {p['id']} · {p['nom']} · {p['secteur']} · {p['sol_nom']}\n   Polices : {t['titre']} (titres) + {t['texte']} (texte)"
                   f"\n   <link href=\"{t['google']}\" rel=\"stylesheet\"> */")
        css.append(f".palette-{p['id'].lower()} {{")
        for r_ in ROLES:
            css.append(f"  --{r_.replace('_', '-')}: {c[r_]};")
        css.append(f"  --sur-primaire: {p['sur_primaire']};\n  --sur-secondaire: {p['sur_secondaire']};\n  --sur-accent: {p['sur_accent']};")
        css.append(f"  --police-titres: \"{t['titre']}\";\n  --police-texte: \"{t['texte']}\";\n}}\n")
    (data / "palettes.css").write_text("\n".join(css), encoding="utf-8")

    tw = {p["id"].lower(): {**{k.replace("_", "-"): v for k, v in p["couleurs"].items()}, "sur-primaire": p["sur_primaire"],
                            "sur-secondaire": p["sur_secondaire"]} for p in palettes}
    fonts = {p["id"].lower(): {"titres": [p["typo"]["titre"]], "texte": [p["typo"]["texte"]]} for p in palettes}
    (data / "tailwind-palettes.js").write_text(
        "// NUANCES — à fusionner dans tailwind.config.js\n"
        "// colors: { marque: palettes['saas-03'] }  ->  bg-marque-fond, bg-marque-primaire, text-marque-texte\n"
        "// fontFamily: { titres: polices['saas-03'].titres, texte: polices['saas-03'].texte }\n"
        "const palettes = " + json.dumps(tw, indent=1) + ";\nconst polices = " + json.dumps(fonts, ensure_ascii=False)
        + ";\nmodule.exports = { palettes, polices };\n", encoding="utf-8")

    with open(data / "codes-detailles.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["ID", "Nom palette", "Rôle", "Nom couleur", "HEX", "RGB", "HSL", "CMJN"])
        for p in palettes:
            for r_ in ROLES:
                h = p["couleurs"][r_]
                w.writerow([p["id"], p["nom"], ROLE_NOM[r_], p["noms"][r_], h, "rgb(%d, %d, %d)" % hex_to_rgb(h),
                            "hsl(%d, %d%%, %d%%)" % hex_to_hsl(h), "%d/%d/%d/%d" % hex_to_cmyk(h)])


def stats(palettes):
    from collections import Counter
    print("palettes :", len(palettes))
    print("fonds :", Counter(p["sol"] for p in palettes))
    print("thèmes :", Counter(p["theme"] for p in palettes))
    print("duos :", len(Counter(p["typo"]["duo"] for p in palettes)), Counter(p["typo"]["duo"] for p in palettes).most_common(4))
    ds = sorted(p["distance_min"] for p in palettes)
    print("distance min (pire 5) :", ds[:5], " médiane :", ds[len(ds) // 2])
    bad = [p["id"] for p in palettes if not valid(p)]
    print("palettes sous les seuils :", len(bad), bad[:10])
    print("clichés :", sum(is_cliche(p, p["code_secteur"]) for p in palettes))
    print("fonds uniques :", len({p["couleurs"]["fond"] for p in palettes}),
          " fonds quasi blancs/noirs :", sum(1 for p in palettes if hex_to_oklch(p["couleurs"]["fond"])[1] < .02))


if __name__ == "__main__":
    pals = generate()
    export(pals)
    stats(pals)
