"""Visuels de vente (couverture carrée, aperçu du contenu) -> livrables/visuels/*.html, rendus par visuels.js."""
import json
from pathlib import Path

from construire_pdf import CSS, PALS, N, N_SECT, mock

OUT = Path(__file__).parent / "livrables" / "visuels"
OUT.mkdir(parents=True, exist_ok=True)

_ids = ("WAXA-06", "FAST-01", "CAFE-07")
pick = [next(p for p in PALS if p["id"] == i) for i in _ids]
strip_cols = "".join(f"<i style='background:{p['couleurs']['primaire']}'></i>" for p in PALS[::5][:120])

cover = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}
body {{ margin:0; background:#15130F; }}
.sq {{ width:1200px; height:1200px; background:#15130F; color:#F4EFE6; position:relative; overflow:hidden; font-family:"NuInter"; }}
.grid {{ display:grid; grid-template-columns:repeat(20,1fr); height:260px; }} .grid i {{ display:block; }}
.t {{ padding:70px 80px 0; }}
.k {{ letter-spacing:.3em; text-transform:uppercase; font-size:22px; color:#C9B99A; }}
h1 {{ font-family:"NuDisplay"; font-weight:800; font-size:170px; letter-spacing:-.04em; line-height:.9; margin:24px 0 18px; }}
.s {{ font-size:36px; line-height:1.3; color:#DCD3C4; max-width:960px; }}
.mocks {{ position:absolute; left:80px; right:80px; bottom:80px; display:flex; gap:28px; }}
.mocks .mock {{ zoom:1.86; }}
.badge {{ position:absolute; right:70px; top:175px; width:230px; height:230px; border-radius:50%; background:#C8643F; color:#fff;
  display:flex; flex-direction:column; align-items:center; justify-content:center; font-family:"NuDisplay"; transform:rotate(8deg); }}
.badge b {{ font-size:78px; line-height:1; }} .badge span {{ font-size:22px; letter-spacing:.1em; text-transform:uppercase; }}
</style></head><body><div class="sq" id="v">
<div class="grid">{strip_cols}</div>
<div class="badge"><b>{N}</b><span>palettes</span></div>
<div class="t"><div class="k">Bibliothèque de couleurs</div><h1>NUANCES</h1>
<div class="s">Des couleurs qui ne ressemblent pas à « un site fait par l'IA ». {N_SECT} secteurs, codes prêts à copier.</div></div>
<div class="mocks">{''.join(mock(p) for p in pick[:3])}</div>
</div></body></html>"""
(OUT / "couverture.html").write_text(cover, encoding="utf-8")

cards = "".join(f"<div class='mini'>{mock(p)}<div class='mrow'>" + "".join(
    f"<i style='background:{p['couleurs'][k]}'></i>" for k in ("fond", "surface", "texte", "primaire", "secondaire", "accent"))
    + f"</div><div class='mid'>{p['id']} · {p['nom']}</div></div>" for p in PALS[3::103][:6])
apercu = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}
body {{ margin:0; }}
.sq {{ width:1200px; height:1200px; background:#F4EFE6; padding:70px; font-family:"NuInter"; color:#1D1B18; }}
h2 {{ font-family:"NuDisplay"; font-size:64px; letter-spacing:-.03em; margin:0 0 10px; }}
.sub {{ font-size:26px; color:#6B655C; margin-bottom:40px; }}
.g {{ display:grid; grid-template-columns:repeat(3,1fr); gap:30px; }}
.mini .mock {{ zoom:1.28; width:70mm; }}
.mrow {{ display:flex; height:34px; margin-top:10px; }} .mrow i {{ flex:1; display:block; }}
.foot {{ display:flex; justify-content:space-between; margin-top:70px; padding-top:36px; border-top:2px solid #D9D0C1; font-size:24px; color:#6B655C; }}
.foot b {{ display:block; font-family:'NuDisplay'; font-size:56px; color:#1D1B18; }}
.mid {{ font-size:19px; margin-top:8px; font-weight:600; }}
</style></head><body><div class="sq" id="v"><h2>Chaque palette, appliquée sur un vrai site</h2>
<div class="sub">7 couleurs avec leur rôle · codes HEX, RGB, HSL, CMJN · contraste vérifié</div>
<div class="g">{cards}</div>
<div class="foot"><span><b>{N}</b> palettes</span><span><b>{N_SECT}</b> secteurs</span><span><b>9</b> ambiances</span><span><b>6</b> formats de fichiers</span></div></div></body></html>"""
(OUT / "apercu.html").write_text(apercu, encoding="utf-8")
print("ok", [p["id"] for p in pick])
