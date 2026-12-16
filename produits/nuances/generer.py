"""Génère la bibliothèque de palettes (JSON, CSV, CSS, Tailwind, ASE-like) .

Usage : python3 generer.py   -> écrit livrables/data/*
"""
from __future__ import annotations

import csv
import json
import math
import random
from pathlib import Path

from colorlib import (srgb_to_oklab, color_name, contrast, delta_e, hex_to_cmyk, hex_to_hsl, hex_to_oklch,
                      hex_to_rgb, oklch_to_hex, wcag_label)
from secteurs import AMBIANCES, FAMILLES, PALETTES_PAR_SECTEUR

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

# Le « look IA » : indigo/violet saturé + dégradé bleu-rose, gris ardoise Tailwind.
CLICHES = ["#6366F1", "#8B5CF6", "#7C3AED", "#4F46E5", "#A855F7", "#3B82F6", "#EC4899"]


def rnd(r: random.Random, lo_hi):
    return r.uniform(*lo_hi)


def wrap(h):
    return h % 360


def ensure_contrast(fg_lch, bg_hex, target, direction):
    """Assombrit (direction=-1) ou éclaircit (+1) jusqu'au contraste cible."""
    L, C, H = fg_lch
    for _ in range(80):
        hx = oklch_to_hex(L, C, H)
        if contrast(hx, bg_hex) >= target:
            return hx, (L, C, H)
        L = max(0.0, min(1.0, L + 0.01 * direction))
    return oklch_to_hex(L, C, H), (L, C, H)


def build(r: random.Random, mood_key: str, hue: float, harm: str, force_dark: bool | None = None):
    m = AMBIANCES[mood_key]
    dark = (r.random() < m["dark"]) if force_dark is None else force_dark

    # Teintes selon l'harmonie
    j = lambda: r.uniform(-12, 12)
    if harm == "mono":
        h2, h3 = hue + j() * 0.3, hue + r.choice([1, -1]) * r.uniform(120, 200)
    elif harm == "analogue":
        s = r.choice([1, -1])
        h2, h3 = hue + s * (30 + j()), hue - s * (45 + j())
    elif harm == "complementaire":
        h2, h3 = hue + r.uniform(-20, 20), hue + 180 + j()
    elif harm == "split":
        h2, h3 = hue + 150 + j(), hue + 210 + j()
    elif harm == "triadique":
        h2, h3 = hue + 120 + j(), hue + 240 + j()
    else:  # terre
        h2, h3 = r.uniform(45, 85), r.choice([r.uniform(20, 45), r.uniform(120, 160)])
    h2, h3 = wrap(h2), wrap(h3)

    pL, pC = rnd(r, m["pL"]), rnd(r, m["pC"])
    if harm == "terre":
        pC = min(pC, 0.12)

    # Fond, surface, texte
    tint_h = r.choice([hue, hue, h3, r.choice([70, 85])])  # fonds légèrement teintés, souvent chauds
    bgC = rnd(r, m["bgC"])
    if dark:
        bgL = r.uniform(0.15, 0.22)
        bg = oklch_to_hex(bgL, bgC + 0.01, tint_h)
        surface = oklch_to_hex(bgL + r.uniform(0.05, 0.08), bgC + 0.012, tint_h)
        ink, _ = ensure_contrast((0.95, min(0.02, bgC), tint_h), bg, 12, +1)
        muted, _ = ensure_contrast((0.75, 0.02, tint_h), bg, 4.6, +1)
        pL = max(pL, r.uniform(0.62, 0.78))
        primary, pl = ensure_contrast((pL, pC, hue), bg, 4.5, +1)
    else:
        bgL = r.uniform(0.965, 0.99)
        bg = oklch_to_hex(bgL, bgC, tint_h)
        surface = oklch_to_hex(bgL - r.uniform(0.03, 0.06), bgC + r.uniform(0.004, 0.015), r.choice([tint_h, h2]))
        ink, _ = ensure_contrast((r.uniform(0.2, 0.28), min(0.04, pC * 0.4 + 0.01), hue), bg, 12, -1)
        muted, _ = ensure_contrast((0.52, 0.02, hue), bg, 4.6, -1)
        primary, pl = ensure_contrast((pL, pC, hue), bg, 4.5, -1)

    # Secondaire : teinte h2, clarté différente du primaire pour bien se distinguer
    sC = pC * r.uniform(0.6, 1.0) if harm != "mono" else pC * r.uniform(0.4, 0.8)
    if dark:
        sL = r.uniform(0.55, 0.75)
        secondary, _ = ensure_contrast((sL, sC, h2), bg, 3, +1)
    else:
        sL = pl[0] + r.choice([-1, 1]) * r.uniform(0.12, 0.22)
        sL = min(max(sL, 0.28), 0.72)
        secondary, _ = ensure_contrast((sL, sC, h2), bg, 3, -1)
    if delta_e(secondary, primary) < 0.08:
        alt_L = min(0.9, pl[0] + 0.25) if pl[0] < 0.55 else pl[0] - 0.25
        secondary, _ = ensure_contrast((alt_L, sC, h2), bg, 3, +1 if dark else -1)

    # Accent : la touche qui attire l'œil (10 %)
    aL, aC = rnd(r, m["aL"]), rnd(r, m["aC"])
    accent = oklch_to_hex(aL, aC, h3)

    def on(color):
        opts = [("#FFFFFF", contrast("#FFFFFF", color)), (ink if not dark else bg, contrast(ink if not dark else bg, color)),
                (bg, contrast(bg, color))]
        return max(opts, key=lambda o: o[1])

    on_primary, c_btn = on(primary)
    on_accent, c_acc = on(accent)

    colors = {"fond": bg, "surface": surface, "texte": ink, "texte_doux": muted,
              "primaire": primary, "secondaire": secondary, "accent": accent}
    checks = {
        "texte_fond": round(contrast(ink, bg), 1),
        "texte_surface": round(contrast(ink, surface), 1),
        "primaire_fond": round(contrast(primary, bg), 1),
        "bouton": round(c_btn, 1),
        "accent": round(c_acc, 1),
    }
    return dict(theme="sombre" if dark else "clair", couleurs=colors, sur_primaire=on_primary,
                sur_accent=on_accent, contrastes=checks, harmonie=harm, ambiance=mood_key)


def signature(p):
    if "_sig" not in p:
        c = p["couleurs"]
        p["_sig"] = [srgb_to_oklab(hex_to_rgb(c[k])) for k in ("primaire", "secondaire", "accent", "fond")]
    return p["_sig"]


def distance(p, q):
    a, b = signature(p), signature(q)
    d = math.dist
    d_main = d(a[0], b[0])
    if d_main > 0.5:  # déjà très différent : inutile d'aller plus loin
        return 1.0
    d_pair = min(d(a[1], b[1]) + d(a[2], b[2]), d(a[1], b[2]) + d(a[2], b[1])) / 2
    return 0.5 * d_main + 0.4 * d_pair + 0.1 * d(a[3], b[3])


def is_cliche(p):
    c = p["couleurs"]
    for k in ("primaire", "accent"):
        L, C, H = hex_to_oklch(c[k])
        if 262 <= H <= 312 and C > 0.12:
            return True
        if min(delta_e(c[k], x) for x in CLICHES) < 0.08:
            return True
    if delta_e(c["primaire"], "#64748B") < 0.05:  # gris ardoise par défaut
        return True
    return False


EFFETS = [
    "{p} pose l'identité, {s} structure les sections et {a} attire l'œil sur l'action principale.",
    "Sur un fond {f}, {p} inspire confiance ; une touche de {a} suffit à rendre les boutons irrésistibles.",
    "Associez {p} et {s} pour les titres et les blocs ; réservez {a} aux prix, badges et appels à l'action.",
    "{p} sur {f} donne une lecture confortable ; {a} crée le point focal sans casser l'harmonie.",
    "Le duo {p} + {a} fonctionne en contraste maîtrisé, adouci par {s} sur les éléments secondaires.",
    "{f} ouvre l'espace, {p} ancre la marque et {a} apporte la petite étincelle qui fait la différence.",
]
EFFETS_SOMBRE = [
    "Sur un fond {f} profond, {p} ressort avec élégance et {a} capte immédiatement le regard.",
    "Ce thème sombre met {p} en lumière ; {s} structure les blocs et {a} signale les actions clés.",
    "{f} crée une ambiance feutrée : {p} pour la marque, {a} en petites touches lumineuses.",
    "Idéal pour un mode nuit : {p} et {s} restent lisibles, {a} brille sur les boutons et badges.",
]
CONSEILS = {
    "Sobre": "Restez sur 60 % de fond, 30 % de {p}/{s}, 10 % de {a} : la sobriété vient de la retenue.",
    "Premium": "Laissez respirer : beaucoup d'espace, une typographie fine, et {a} seulement sur les détails (filets, icônes, prix).",
    "Chaleureuse": "Utilisez {s} en aplats derrière les témoignages et photos : l'ensemble paraît plus humain.",
    "Audacieuse": "Osez un grand aplat de {p} en haut de page ; gardez {a} pour un seul bouton par écran.",
    "Douce": "Arrondissez les angles (cartes et boutons) et préférez {s} en fond de sections pour un effet rassurant.",
    "Nature": "Mariez ces teintes à des photos de matières (bois, tissu, feuillage) : la palette prend toute sa force.",
    "Tech": "Utilisez {a} pour les graphiques, les liens et les états actifs, jamais en grand aplat.",
    "Solaire": "Alternez des sections {s} et {f} pour rythmer la page ; {a} fait chanter les promotions.",
    "Minimaliste": "Tout en {p} et {f}, une seule couleur vive ({a}) : elle devient la signature de la marque.",
}


def describe(p, sector_ideal):
    c = p["couleurs"]
    n = {k: color_name(v) for k, v in c.items()}
    ctx = dict(p=n["primaire"].lower(), s=n["secondaire"].lower(), a=n["accent"].lower(), f=n["fond"].lower())
    pool = EFFETS_SOMBRE if p["theme"] == "sombre" else EFFETS
    eff = random.Random(c["primaire"]).choice(pool).format(**ctx)
    p["noms"] = n
    p["effet"] = eff[0].upper() + eff[1:]
    p["conseil"] = CONSEILS[p["ambiance"]].format(**ctx)
    p["harmonie_nom"], p["harmonie_desc"] = HARMONIES[p["harmonie"]]
    p["ideal"] = sector_ideal


def generate():
    r = random.Random(SEED)
    all_palettes = []
    used_names = set()
    used_primaries = set()
    for fam_idx, (fam, sectors) in enumerate(FAMILLES, 1):
        for code, nom, anchors, moods, ideal in sectors:
            made = []
            for i in range(PALETTES_PAR_SECTEUR):
                mood = moods[i % len(moods)] if i < 7 else r.choice(list(AMBIANCES))  # 3 palettes « hors des sentiers »
                best, best_d = None, -1
                for attempt in range(60):
                    if i < 7 or attempt % 3 == 0:
                        hue = r.choice(anchors) + r.uniform(-18, 18)
                    else:
                        hue = r.uniform(0, 360)
                    harm = r.choice(AMBIANCES[mood]["harm"] + (["terre"] if mood in ("Nature", "Chaleureuse") else []))
                    force = (i % 4 == 3) if AMBIANCES[mood]["dark"] > 0.2 else None
                    cand = build(r, mood, hue, harm, force)
                    if is_cliche(cand) or cand["couleurs"]["primaire"] in used_primaries:
                        continue
                    d = min((distance(cand, q) for q in all_palettes + made), default=1)
                    if d > best_d:
                        best, best_d = cand, d
                    if d > 0.11:
                        break
                p = best
                used_primaries.add(p["couleurs"]["primaire"])
                p["id"] = f"{code}-{i + 1:02d}"
                p["famille"], p["secteur"] = fam, nom
                p["audacieuse"] = i >= 7
                describe(p, ideal)
                base = f"{p['noms']['primaire']} & {p['noms']['accent']}"
                name, k = base, 2
                while name in used_names:
                    name = f"{base} {['II', 'III', 'IV', 'V', 'VI', 'VII'][min(k - 2, 5)]}"
                    k += 1
                used_names.add(name)
                p["nom"] = name
                p["distance_min"] = round(best_d, 3)
                made.append(p)
            all_palettes.extend(made)
    return all_palettes


def export(palettes):
    data = OUT / "data"
    data.mkdir(parents=True, exist_ok=True)
    for p in palettes:
        p.pop("_sig", None)
    (data / "palettes.json").write_text(json.dumps(palettes, ensure_ascii=False, indent=1), encoding="utf-8")

    roles = ["fond", "surface", "texte", "texte_doux", "primaire", "secondaire", "accent"]
    with open(data / "palettes.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["ID", "Nom", "Famille", "Secteur", "Ambiance", "Thème", "Harmonie"] + [r.capitalize() for r in roles]
                   + ["Texte sur bouton", "Contraste texte/fond", "Contraste bouton"])
        for p in palettes:
            c = p["couleurs"]
            w.writerow([p["id"], p["nom"], p["famille"], p["secteur"], p["ambiance"], p["theme"], p["harmonie_nom"]]
                       + [c[r] for r in roles] + [p["sur_primaire"], p["contrastes"]["texte_fond"], p["contrastes"]["bouton"]])

    css = ["/* NUANCES — variables CSS. Ajoutez la classe .palette-XXXX-00 sur <body> (ou copiez le bloc dans :root). */\n"]
    for p in palettes:
        c = p["couleurs"]
        css.append(f"/* {p['id']} · {p['nom']} · {p['secteur']} · {p['ambiance']} */")
        css.append(f".palette-{p['id'].lower()} {{")
        for r_ in roles:
            css.append(f"  --{r_.replace('_', '-')}: {c[r_]};")
        css.append(f"  --sur-primaire: {p['sur_primaire']};\n  --sur-accent: {p['sur_accent']};\n}}\n")
    (data / "palettes.css").write_text("\n".join(css), encoding="utf-8")

    tw = {p["id"].lower(): {**{k.replace("_", "-"): v for k, v in p["couleurs"].items()},
                            "sur-primaire": p["sur_primaire"]} for p in palettes}
    (data / "tailwind-palettes.js").write_text(
        "// NUANCES — à fusionner dans theme.extend.colors de tailwind.config.js\n"
        "// Exemple : colors: { marque: palettes['saas-03'] }  ->  bg-marque-primaire, text-marque-texte\n"
        "module.exports = " + json.dumps(tw, indent=1) + ";\n", encoding="utf-8")

    # Fichier détaillé par couleur (HEX, RGB, HSL, CMJN) pour Canva / Photoshop / imprimeur
    with open(data / "codes-detailles.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["ID", "Nom palette", "Rôle", "Nom couleur", "HEX", "RGB", "HSL", "CMJN"])
        for p in palettes:
            for r_ in roles:
                h = p["couleurs"][r_]
                w.writerow([p["id"], p["nom"], r_, p["noms"][r_], h, "rgb(%d, %d, %d)" % hex_to_rgb(h),
                            "hsl(%d, %d%%, %d%%)" % hex_to_hsl(h), "%d/%d/%d/%d" % hex_to_cmyk(h)])


def stats(palettes):
    from collections import Counter
    print("palettes :", len(palettes))
    print("thèmes :", Counter(p["theme"] for p in palettes))
    print("ambiances :", Counter(p["ambiance"] for p in palettes))
    ds = sorted(p["distance_min"] for p in palettes)
    print("distance min (pire 5) :", ds[:5], " médiane :", ds[len(ds) // 2])
    bad = [p["id"] for p in palettes if p["contrastes"]["texte_fond"] < 7 or p["contrastes"]["bouton"] < 4.5
           or p["contrastes"]["primaire_fond"] < 3]
    print("palettes sous les seuils :", len(bad), bad[:10])
    hexes = [p["couleurs"]["primaire"] for p in palettes]
    print("primaires uniques :", len(set(hexes)))


if __name__ == "__main__":
    pals = generate()
    export(pals)
    stats(pals)
