"""Visuels de vente v2 (couverture carrée, aperçu du contenu) -> livrables/visuels/*.html, rendus par visuels.js."""
from pathlib import Path

from construire_pdf import CSS, DUOS, PALS, N, N_SECT, mock

OUT = Path(__file__).parent / "livrables" / "visuels"
OUT.mkdir(parents=True, exist_ok=True)
CSSV = CSS.replace('url("../polices-web/', 'url("../../polices-web/')
byid = {p["id"]: p for p in PALS}
tiles = "".join(f"<i style='background:{p['couleurs']['fond']}'></i>" for p in PALS[:200])

cover = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSSV}
body {{ margin:0; }}
.sq {{ width:1200px; height:1200px; background:#1F1A15; color:#F4EFE6; position:relative; overflow:hidden; }}
.grid {{ display:grid; grid-template-columns:repeat(25,1fr); grid-auto-rows:48px; }} .grid i {{ display:block; }}
.t {{ padding:56px 70px 0; }}
.k {{ letter-spacing:.24em; text-transform:uppercase; font-size:20px; color:#E3B58F; font-weight:600; }}
h1 {{ font-family:"fraunces"; font-weight:400; font-size:190px; letter-spacing:-.035em; line-height:.9; margin:18px 0 20px; }}
.s {{ font-size:32px; line-height:1.3; color:#E6DED1; max-width:1000px; }}
.mocks {{ position:absolute; left:70px; right:70px; bottom:64px; display:flex; gap:24px; }}
.mocks .site {{ zoom:.3; border-radius:30px; }}
</style></head><body><div class="sq" id="v">
<div class="grid">{tiles}</div>
<div class="t"><div class="k">{N} palettes · {len(DUOS)} duos de polices</div><h1>NUANCES</h1>
<div class="s">De vrais fonds de couleur et des polices choisies pour votre métier. Fini le look « site fait par l’IA ».</div></div>
<div class="mocks">{mock(byid["REST-03"], 1)}{mock(byid["BTPC-02"], 0)}{mock(byid["FINT-01"], 3)}</div>
</div></body></html>"""
(OUT / "couverture.html").write_text(cover, encoding="utf-8")

ids = ["WAXA-01", "SAAS-03", "AGWB-02", "NUTR-02", "FAST-01", "IMMO-01"]
cards = "".join(f"<div class='mini'>{mock(byid[i])}<div class='mrow'>" + "".join(
    f"<i style='background:{byid[i]['couleurs'][k]}'></i>" for k in ("fond", "secondaire", "texte", "primaire", "accent"))
    + f"</div><div class='mid'>{i} · {byid[i]['nom']} <span>· {byid[i]['typo']['titre']}</span></div></div>" for i in ids if i in byid)
apercu = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSSV}
body {{ margin:0; }}
.sq {{ width:1200px; height:1200px; background:#F6F3EC; padding:64px 60px; color:#1D1B18; }}
h2 {{ font-size:60px; margin:0 0 10px; }}
.sub {{ font-size:24px; color:#6E665A; margin-bottom:36px; }}
.g {{ display:grid; grid-template-columns:repeat(3,1fr); gap:26px 24px; }}
.mini .site {{ zoom:.2833; border-radius:34px; }}
.mrow {{ display:flex; height:26px; margin-top:8px; }} .mrow i {{ flex:1; display:block; }}
.mid {{ font-size:17px; margin-top:6px; font-weight:600; }} .mid span {{ font-weight:400; color:#6E665A; }}
.foot {{ display:flex; justify-content:space-between; margin-top:44px; padding-top:28px; border-top:2px solid #1D1B18; font-size:20px; color:#6E665A; }}
.foot b {{ display:block; font-family:'fraunces'; font-weight:400; font-size:54px; color:#1D1B18; }}
</style></head><body><div class="sq" id="v"><h2>Chaque palette, sur un vrai site, avec ses polices</h2>
<div class="sub">Fonds colorés · 7 couleurs avec leur rôle · contrastes vérifiés · lien Google Fonts prêt à copier</div>
<div class="g">{cards}</div>
<div class="foot"><span><b>{N}</b>palettes</span><span><b>{N_SECT}</b>secteurs</span><span><b>{len(DUOS)}</b>duos de polices</span><span><b>4</b>types de fond</span></div></div></body></html>"""
(OUT / "apercu.html").write_text(apercu, encoding="utf-8")
print("ok")
