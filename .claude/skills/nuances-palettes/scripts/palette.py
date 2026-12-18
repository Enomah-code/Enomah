#!/usr/bin/env python3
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
    print("// tailwind.config.js > theme.extend.colors\n" + json.dumps(v, indent=2))
    print(f"// fontFamily: titres '{t['titre']}' ({t['titre_graisse']}), texte '{t['texte']}' ({t['texte_graisse']})")
elif mode == "prompt":
    print(f"Applique à mon site la palette NUANCES {p['id']}, sans autre couleur ni dégradé. Fond {c['fond']}, texte {c['texte']}, "
          f"texte secondaire {c['texte_doux']}. Sections alternées {c['secondaire']} (texte {p['sur_secondaire']}). Cartes {c['surface']}. "
          f"Boutons {c['primaire']} (texte {p['sur_primaire']}). Accent {c['accent']} en petites touches. "
          f"Polices : titres {t['titre']} {t['titre_graisse']}, texte {t['texte']} {t['texte_graisse']}.")
else:
    print(":root {\n" + "\n".join(f"  --{k}: {x};" for k, x in v.items()) + "\n}")
    print(f"/* titres : '{t['titre']}' {t['titre_graisse']} · texte : '{t['texte']}' {t['texte_graisse']} */")
