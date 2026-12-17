"""Visuels de vente v2 (couverture carrée, aperçu du contenu) -> livrables/visuels/*.html, rendus par visuels.js."""
from pathlib import Path

import construire_pdf
from construire_pdf import CSS, DUOS, PALS, N, N_SECT, mock
construire_pdf.PHOTO_URL = "../../photos/"

OUT = Path(__file__).parent / "livrables" / "visuels"
OUT.mkdir(parents=True, exist_ok=True)
CSSV = CSS.replace('url("../polices-web/', 'url("../../polices-web/').replace('url("../polices-guide/', 'url("../../polices-guide/')
byid = {p["id"]: p for p in PALS}
tiles = "".join(f"<i style='background:{p['couleurs']['fond']}'></i>" for p in PALS[:200])

cover = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSSV}
body {{ margin:0; }}
.sq {{ width:1200px; height:1200px; background:#0B1530; color:#FFFFFF; position:relative; overflow:hidden; }}
.grid {{ display:grid; grid-template-columns:repeat(25,1fr); grid-auto-rows:48px; }} .grid i {{ display:block; }}
.t {{ padding:56px 70px 0; }}
.k {{ font-family:'oswald'; letter-spacing:.22em; text-transform:uppercase; font-size:22px; color:#E9C46A; font-weight:500; display:flex; align-items:center; gap:16px; }}
.k img {{ width:62px; height:auto; }}
h1 {{ font-family:"oswald"; font-weight:700; font-size:170px; letter-spacing:.02em; line-height:.95; margin:18px 0 16px; }}
h1::after {{ content:""; display:block; width:110px; height:6px; background:#B78618; margin-top:18px; }}
.sub {{ font-family:'oswald'; font-weight:500; font-size:46px; line-height:1.1; color:#FFFFFF; margin:0 0 16px; }}
.s {{ font-family:'open-sans'; font-size:31px; line-height:1.35; color:#D8E2F2; max-width:1000px; }}
.mocks {{ position:absolute; left:70px; right:70px; bottom:64px; display:flex; gap:24px; }}
.mocks .site {{ zoom:.3; border-radius:30px; }}
</style></head><body><div class="sq" id="v">
<div class="grid">{tiles}</div>
<div class="t"><div class="k"><img src="../../marque/logo-600.png">Emk Blue Diamond · {N} palettes · {len(DUOS)} duos de polices</div><h1>NUANCES</h1>
<div class="sub">Bibliothèque de palettes de couleurs pour sites web</div>
<div class="s">De vrais fonds de couleur et des polices choisies pour votre métier. Fini le look « site fait par l’IA ».</div></div>
<div class="mocks">{mock(byid["REST-01"], 1)}{mock(byid["BTPC-03"], 0)}{mock(byid["FINT-03"], 3)}</div>
</div></body></html>"""
(OUT / "couverture.html").write_text(cover, encoding="utf-8")

ids = ["WAXA-07", "SAAS-02", "AGWB-02", "NUTR-02", "FAST-03", "IMMO-04"]
cards = "".join(f"<div class='mini'>{mock(byid[i])}<div class='mrow'>" + "".join(
    f"<i style='background:{byid[i]['couleurs'][k]}'></i>" for k in ("fond", "secondaire", "texte", "primaire", "accent"))
    + f"</div><div class='mid'>{i} · {byid[i]['nom']} <span>· {byid[i]['typo']['titre']}</span></div></div>" for i in ids if i in byid)
apercu = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSSV}
body {{ margin:0; }}
.sq {{ width:1200px; height:1200px; background:#FFFFFF; padding:64px 60px; color:#151A23; font-family:'open-sans'; }}
h2 {{ font-family:'oswald'; font-weight:600; font-size:50px; margin:0 0 10px; }}
.sub {{ font-size:24px; color:#0064D2; margin-bottom:36px; }}
.g {{ display:grid; grid-template-columns:repeat(3,1fr); gap:26px 24px; }}
.mini .site {{ zoom:.2833; border-radius:34px; }}
.mrow {{ display:flex; height:26px; margin-top:8px; }} .mrow i {{ flex:1; display:block; box-shadow: inset 0 0 0 1px rgba(21,26,35,.14); }}
.mid {{ font-size:17px; margin-top:6px; font-weight:600; }} .mid span {{ font-weight:400; color:#5A6372; }}
.foot {{ display:flex; justify-content:space-between; margin-top:44px; padding-top:28px; border-top:3px solid #0064D2; font-size:20px; color:#5A6372; text-transform:uppercase; letter-spacing:.1em; }}
.foot b {{ display:block; font-family:'oswald'; font-weight:600; font-size:56px; color:#151A23; letter-spacing:0; }}
</style></head><body><div class="sq" id="v"><h2>Chaque palette, sur un vrai site, avec ses polices</h2>
<div class="sub">Fonds blancs, colorés ou sombres · 7 couleurs avec leur rôle · contrastes vérifiés · lien Google Fonts prêt à copier</div>
<div class="g">{cards}</div>
<div class="foot"><span><b>{N}</b>palettes</span><span><b>{N_SECT}</b>métiers</span><span><b>{len(DUOS)}</b>duos de polices</span><span><b>4</b>types de fond</span></div></div></body></html>"""
(OUT / "apercu.html").write_text(apercu, encoding="utf-8")
print("ok")
