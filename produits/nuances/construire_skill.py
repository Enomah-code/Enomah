# -*- coding: utf-8 -*-
"""Construit le skill Claude « nuances-palettes » à partir des données du guide NUANCES.

Sortie : skill/nuances-palettes/  (SKILL.md + references/ + scripts/)
         skill/nuances-palettes.zip  (à téléverser dans claude.ai › Personnaliser › Skills)

Le skill donne à Claude les 620 palettes (62 métiers × 10) et les 32 duos de polices,
avec la méthode pour les appliquer sur un site, une application ou une marque.
"""
import json
import shutil
import zipfile
from pathlib import Path

from polices import DUOS, REGLES, SECTEURS, lien_google

ROOT = Path(__file__).parent
DATA = json.loads((ROOT / "livrables" / "data" / "palettes.json").read_text(encoding="utf-8"))
OUT = ROOT / "skill" / "nuances-palettes"
ROLES = [("fond", "Fond", "arrière-plan de la page (environ la moitié de l’écran)"),
         ("secondaire", "Section", "bandeaux, sections alternées, pied de page"),
         ("texte", "Texte", "titres et paragraphes"),
         ("primaire", "Bouton", "boutons d’action, une seule couleur pour tous"),
         ("accent", "Accent", "petite touche : badge, prix, état actif (1 ou 2 fois par écran)"),
         ("surface", "Surface", "fond des cartes et des champs de formulaire"),
         ("texte_doux", "Texte doux", "légendes, dates, textes secondaires")]
SUR = {"secondaire": "sur_secondaire", "primaire": "sur_primaire", "accent": "sur_accent"}


def prompt(p):
    c, t, pr = p["couleurs"], p["typo"], p["proportions"]
    po = (f'Police Google Fonts : {t["titre"]} (titres {t["titre_graisse"]}, texte {t["texte_graisse"]}).'
          if t["titre"] == t["texte"] else
          f'Polices Google Fonts : titres {t["titre"]} {t["titre_graisse"]}, texte {t["texte"]} {t["texte_graisse"]}.')
    return (f'Applique à mon site la palette NUANCES {p["id"]}, sans autre couleur ni dégradé. '
            f'Fond {c["fond"]}, texte {c["texte"]}, texte secondaire {c["texte_doux"]}. '
            f'Sections alternées {c["secondaire"]} (texte {p["sur_secondaire"]}). Cartes {c["surface"]}. '
            f'Boutons {c["primaire"]} (texte {p["sur_primaire"]}). Accent {c["accent"]} en petites touches '
            f'({pr["accent"]} % de l’écran). {po}')


def css(p):
    c = p["couleurs"]
    lignes = [f"  --fond: {c['fond']};", f"  --surface: {c['surface']};", f"  --texte: {c['texte']};",
              f"  --texte-doux: {c['texte_doux']};", f"  --section: {c['secondaire']};", f"  --sur-section: {p['sur_secondaire']};",
              f"  --bouton: {c['primaire']};", f"  --sur-bouton: {p['sur_primaire']};", f"  --accent: {c['accent']};",
              f"  --sur-accent: {p['sur_accent']};"]
    return ":root {\n" + "\n".join(lignes) + "\n}"


def fiche(p):
    c, t, pr = p["couleurs"], p["typo"], p["proportions"]
    tags = [p["sol_nom"], p["ambiance"]] + (["Hors des sentiers (audacieuse)"] if p["audacieuse"] else [])
    rows = []
    for k, lab, usage in ROLES:
        part = f"{pr[k]} %" if k in pr else "—"
        sur = p[SUR[k]] if k in SUR else ""
        rows.append(f"| {lab} | `{c[k]}` | {p['noms'][k]} | {part} | {usage} | {('`' + sur + '`') if sur else ''} |")
    d = DUOS[t["duo"]]
    return f"""## {p['id']} · {p['nom']}

*{' · '.join(tags)}* — {p['effet']}

| Rôle | HEX | Nom | Part de l’écran | Où la mettre | Texte posé dessus |
|---|---|---|---|---|---|
{chr(10).join(rows)}

**Polices** (duo {t['duo']}) : titres **{t['titre']}** {t['titre_graisse']}, texte **{t['texte']}** {t['texte_graisse']}. Lien : {lien_google(d)}

**Comment faire** : {p['recette']} {p['conseil']}

**Lisibilité vérifiée** : texte/fond {p['contrastes']['texte_fond']}:1, bouton {p['contrastes']['bouton']}:1.

```css
{css(p)}
```

**Prompt prêt à coller** : {prompt(p)}
"""


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "references" / "metiers").mkdir(parents=True)
    (OUT / "scripts").mkdir()
    metiers = {}
    for p in DATA:
        metiers.setdefault(p["code_secteur"], []).append(p)

    # 1 fichier par métier
    for code, ps in metiers.items():
        q = ps[0]
        duos = ", ".join(f"{k} ({DUOS[k]['titre'][1]} + {DUOS[k]['texte'][1]})" for k in SECTEURS.get(code, []))
        resume = "\n".join(f"| {p['id']} | {p['nom']} | {p['sol_nom']} | {p['ambiance']}{' · audacieuse' if p['audacieuse'] else ''} | "
                           f"`{p['couleurs']['fond']}` / `{p['couleurs']['secondaire']}` / `{p['couleurs']['primaire']}` |" for p in ps)
        (OUT / "references" / "metiers" / f"{code}.md").write_text(
            f"# {q['secteur']} ({code}) · famille {q['famille']}\n\nIdéal pour : {q['ideal']}.\n\n"
            f"Duos de polices conseillés : {duos}.\n\n## Les 10 palettes en bref\n\n"
            f"| Code | Nom | Fond | Ambiance | Fond / Section / Bouton |\n|---|---|---|---|---|\n{resume}\n\n"
            + "\n".join(fiche(p) for p in ps), encoding="utf-8")

    # index des métiers
    fams = {}
    for code, ps in metiers.items():
        fams.setdefault(ps[0]["famille"], []).append((ps[0]["secteur"], code))
    idx = "\n".join(f"\n### {f}\n\n" + "\n".join(f"- {s} → `{c}` → `references/metiers/{c}.md`" for s, c in sorted(l))
                    for f, l in fams.items())
    (OUT / "references" / "index-metiers.md").write_text(
        f"# Index des {len(metiers)} métiers\n\nTrouvez le métier (ou le plus proche : même clientèle, même ambiance), "
        f"puis ouvrez son fichier.\n{idx}\n", encoding="utf-8")

    # polices
    pol = []
    for k, d in DUOS.items():
        sect = ", ".join(c for c, l in SECTEURS.items() if k in l)
        pol.append(f"## {k} : {d['titre'][1]} + {d['texte'][1]}\n\n*{d['caractere']}*\n\n{d['pourquoi']}\n\n"
                   f"- Titres : {d['titre'][1]} {d['titre'][2]}, approche {d['titre'][3]:+} em · texte : {d['texte'][1]} {d['texte'][2]}\n"
                   f"- Réglages : {d['reglages']}\n- À éviter : {d['eviter']}\n- Métiers : {sect}\n"
                   f"- Google Fonts : {lien_google(d)}\n")
    regles = "\n".join(f"{i}. **{a}** : {b}" for i, (a, b) in enumerate(REGLES, 1))
    (OUT / "references" / "polices.md").write_text(
        f"# Les {len(DUOS)} duos de polices\n\nToutes gratuites (Google Fonts), vérifiées pour le français.\n\n"
        f"## Les 6 règles d’une bonne typographie\n\n{regles}\n\n" + "\n".join(pol), encoding="utf-8")

    # données brutes + script
    shutil.copy(ROOT / "livrables" / "data" / "palettes.json", OUT / "references" / "palettes.json")
    (OUT / "scripts" / "palette.py").write_text('''#!/usr/bin/env python3
"""Affiche une palette NUANCES en CSS, Tailwind ou JSON.
Usage : python3 palette.py REST-02 [css|tailwind|json|prompt]
        python3 palette.py --metier REST          (liste les 10 palettes du métier)"""
import json, sys
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "references" / "palettes.json").read_text(encoding="utf-8"))
if len(sys.argv) > 2 and sys.argv[1] == "--metier":
    for p in D:
        if p["code_secteur"] == sys.argv[2].upper():
            c = p["couleurs"]
            print(f'{p["id"]:8} {p["nom"]:32} {p["sol_nom"]:13} {p["ambiance"]:12} fond {c["fond"]} section {c["secondaire"]} bouton {c["primaire"]}')
    sys.exit()
p = next((x for x in D if x["id"] == sys.argv[1].upper()), None) if len(sys.argv) > 1 else None
if not p:
    sys.exit(__doc__)
c, t, mode = p["couleurs"], p["typo"], (sys.argv[2] if len(sys.argv) > 2 else "css")
v = {"fond": c["fond"], "surface": c["surface"], "texte": c["texte"], "texte-doux": c["texte_doux"], "section": c["secondaire"],
     "sur-section": p["sur_secondaire"], "bouton": c["primaire"], "sur-bouton": p["sur_primaire"], "accent": c["accent"], "sur-accent": p["sur_accent"]}
if mode == "json":
    print(json.dumps(p, ensure_ascii=False, indent=2))
elif mode == "tailwind":
    print("// tailwind.config.js > theme.extend.colors\\n" + json.dumps(v, indent=2))
    print(f"// fontFamily: titres '{t['titre']}' ({t['titre_graisse']}), texte '{t['texte']}' ({t['texte_graisse']})")
elif mode == "prompt":
    print(f"Applique à mon site la palette NUANCES {p['id']}, sans autre couleur ni dégradé. Fond {c['fond']}, texte {c['texte']}, "
          f"texte secondaire {c['texte_doux']}. Sections alternées {c['secondaire']} (texte {p['sur_secondaire']}). Cartes {c['surface']}. "
          f"Boutons {c['primaire']} (texte {p['sur_primaire']}). Accent {c['accent']} en petites touches. "
          f"Polices : titres {t['titre']} {t['titre_graisse']}, texte {t['texte']} {t['texte_graisse']}.")
else:
    print(":root {\\n" + "\\n".join(f"  --{k}: {x};" for k, x in v.items()) + "\\n}")
    print(f"/* titres : '{t['titre']}' {t['titre_graisse']} · texte : '{t['texte']}' {t['texte_graisse']} */")
''', encoding="utf-8")

    n = len(DATA)
    (OUT / "SKILL.md").write_text(f"""---
name: nuances-palettes
description: Bibliothèque NUANCES d’Emk Blue Diamond — {n} palettes de couleurs pour sites web ({len(metiers)} métiers × 10) et {len(DUOS)} duos de polices Google Fonts, avec rôles, proportions, couleurs de texte vérifiées et prompt prêt à l’emploi. À utiliser dès qu’il faut choisir ou appliquer des couleurs, une palette, une charte graphique ou des polices pour un site, une landing page, une application, une boutique ou une marque (restaurant, BTP, fintech, école, spa, mode wax, avocat, ONG…), ou pour éviter le look « site généré par IA ». Déclencheurs : palette, couleurs du site, charte, thème, design tokens, Tailwind colors, police, typographie, NUANCES, code palette comme REST-02.
---

# NUANCES : palettes et polices pour sites web

{n} palettes faites pour le web, rangées par métier ({len(metiers)} métiers, 10 palettes chacun), et {len(DUOS)} duos de polices.
Chaque palette a 7 couleurs avec un rôle précis, la part d’écran de chacune, la couleur du texte à poser dessus
(contraste déjà vérifié), un duo de polices, la recette d’application et un prompt prêt à coller.

## Méthode (à suivre dans l’ordre)

1. **Trouver le métier** dans `references/index-metiers.md` (ou le plus proche : même clientèle, même ambiance).
2. **Ouvrir `references/metiers/<CODE>.md`** : tableau des 10 palettes, puis leur fiche complète.
   Sans précision de l’utilisateur, proposer 2 ou 3 palettes de types de fond différents, avec une phrase sur l’effet de chacune.
   Si un code est donné (ex. `REST-02`), l’utiliser tel quel.
3. **Appliquer la palette exactement** : uniquement ses 7 couleurs, aucun dégradé, aucune couleur ajoutée.
   - Fond ≈ 50 % de l’écran, Section ≈ 20-28 % (sections alternées, bandeaux, pied de page), Texte, Bouton (un seul style de bouton), Accent 4-5 % (1 ou 2 touches par écran).
   - Sur Section, Bouton et Accent, écrire avec la couleur « Texte posé dessus » de la fiche (contraste vérifié).
   - Surface pour les cartes et champs, Texte doux pour les légendes et dates.
4. **Polices** : le duo de la fiche (ou un des 3 duos conseillés du métier), lien Google Fonts fourni. Détails et règles : `references/polices.md`.
5. **Livrer** les variables CSS (bloc `:root` de la fiche) ou la config Tailwind : `python3 scripts/palette.py <CODE> css|tailwind|json|prompt`.
   Lister les 10 palettes d’un métier : `python3 scripts/palette.py --metier REST`.

## Les 4 types de fond

- **Fond blanc** : le plus lisible ; la couleur vit dans de grands aplats de section, le bouton et les détails.
- **Fond teinté** : clair mais franchement coloré, doux à lire.
- **Fond coloré** : la couleur occupe tout l’écran, la marque se reconnaît en une seconde.
- **Fond profond** : sombre mais coloré (jamais noir), élégant ; fait briller le bouton.

Chaque métier a 4 palettes sur fond blanc, 2 teintées, 2 colorées, 2 profondes. « Hors des sentiers » = palette plus audacieuse, pour se démarquer de concurrents tous identiques.

## Règles anti « site généré par IA »

- Pas de dégradé violet/bleu-rose, pas de bouton violet par défaut, pas d’Inter/Poppins/Montserrat/Playfair partout.
- Deux familles de polices au maximum ; aucun mot mis en couleur ou en italique au milieu d’un titre.
- Le contraste vient de la taille (titres ≥ 4 × le texte) ; grands titres resserrés (−2 à −4 %, interlignage 0,9-1,0).
- Garder les photos naturelles et les poser plutôt sur la couleur de section.

## Rendre une palette unique

Décaler la teinte de 5 à 10° (HSL) sur fond, section et accent ; ou prendre un autre des 3 duos du métier ;
ou inverser fond et section (reprendre alors la couleur « texte posé dessus »).

## Fichiers

- `references/index-metiers.md` : les {len(metiers)} métiers par famille, avec leur code.
- `references/metiers/<CODE>.md` : les 10 palettes du métier (HEX, noms, parts, usages, polices, recette, CSS, prompt).
- `references/polices.md` : les {len(DUOS)} duos, leurs réglages et les 6 règles typographiques.
- `references/palettes.json` : toutes les données (pour un script).
- `scripts/palette.py` : export CSS / Tailwind / JSON / prompt d’une palette.

Source : guide NUANCES, Emk Blue Diamond. Licence : usage pour vos propres projets et ceux de vos clients.
""", encoding="utf-8")

    z = OUT.parent / "nuances-palettes.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
        for x in sorted(OUT.rglob("*")):
            if x.is_file():
                f.write(x, x.relative_to(OUT.parent))
    print(f"skill : {OUT} ({sum(1 for _ in OUT.rglob('*') if _.is_file())} fichiers) · zip : {z} ({z.stat().st_size // 1024} Ko)")


if __name__ == "__main__":
    main()
