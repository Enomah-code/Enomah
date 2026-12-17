"""Visuels de la boutique Chariow (v3, fond clair, bleu de la marque, sans doré).
-> livrables/visuels/*.html, rendus en PNG par visuels.js.

  vignette.png   1200×1200  image principale du produit
  banniere.png   1404×520   bannière (702×260 affichée, en double résolution)
  fiche.png      1200×1200  une vraie fiche du guide, annotée
  prompt.png     1200×1200  le prompt prêt à copier
  metiers.png    1200×1200  62 métiers, 10 palettes chacun
"""
from pathlib import Path

import construire_pdf
from construire_pdf import CSS, DUOS, PALS, N, N_SECT, mock, card, prompt_ia
construire_pdf.PHOTO_URL = "../../photos/"

OUT = Path(__file__).parent / "livrables" / "visuels"
OUT.mkdir(parents=True, exist_ok=True)
CSSV = (CSS.replace('url("../polices-web/', 'url("../../polices-web/')
        .replace('url("../polices-guide/', 'url("../../polices-guide/')
        .replace('url("../marque/', 'url("../../marque/'))
byid = {p["id"]: p for p in PALS}
INK, MUT, BLUE, BOX, RULE = "#151A23", "#5A6372", "#0064D2", "#F2F4F7", "#DDE2EA"

BASE = f"""
body {{ margin:0; }}
#v {{ position:relative; overflow:hidden; background:#FFFFFF; color:{INK}; font-family:'open-sans'; box-sizing:border-box; }}
.strip {{ display:flex; height:14px; }} .strip i {{ flex:1; display:block; }}
.brand {{ display:flex; align-items:center; gap:14px; font-family:'oswald'; font-weight:500; font-size:20px; letter-spacing:.2em;
  text-transform:uppercase; color:{MUT}; }}
.brand img {{ width:44px; height:auto; }}
.kick {{ font-family:'oswald'; font-weight:500; font-size:22px; letter-spacing:.2em; text-transform:uppercase; color:{BLUE}; }}
.h {{ font-family:'oswald'; font-weight:600; font-size:64px; line-height:1.04; letter-spacing:-.005em; margin:10px 0 0; }}
.lead {{ font-size:27px; line-height:1.42; color:#2B3240; margin:18px 0 0; max-width:1000px; }}
.float .site {{ box-shadow: 0 2px 4px rgba(24,38,70,.10), 0 22px 54px -10px rgba(24,38,70,.34); }}
.nums {{ display:flex; gap:0; border-top:2px solid {INK}; }}
.nums span {{ flex:1; padding:18px 0 0; font-size:17px; letter-spacing:.12em; text-transform:uppercase; color:{MUT}; }}
.nums b {{ display:block; font-family:'oswald'; font-weight:600; font-size:52px; line-height:1.05; color:{INK}; letter-spacing:0; }}
"""


def strip(n=48, start=0, step=13):
    return '<div class="strip">' + "".join(
        f"<i style='background:{PALS[(start + k * step) % len(PALS)]['couleurs'][('fond', 'secondaire', 'primaire')[k % 3]]}'></i>"
        for k in range(n)) + "</div>"


def page(name, w, h, css, body):
    (OUT / f"{name}.html").write_text(
        f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>{CSSV}{BASE}{css}</style></head>'
        f'<body><div id="v" style="width:{w}px;height:{h}px">{body}</div></body></html>', encoding="utf-8")


LOGO = '<img src="../../marque/logo-600.png" alt="">'
NUMS = (f'<div class="nums"><span><b>{N}</b>palettes</span><span><b>{N_SECT}</b>métiers</span>'
        f'<span><b>{len(DUOS)}</b>duos de polices</span><span><b>{N}</b>prompts IA</span></div>')

# 1. Vignette ---------------------------------------------------------------
page("vignette", 1200, 1200, """
.in { padding:52px 72px 0; }
h1 { font-family:'oswald'; font-weight:700; font-size:188px; line-height:.9; letter-spacing:.01em; margin:34px 0 0; }
.sub { font-family:'oswald'; font-weight:500; font-size:44px; line-height:1.12; margin:18px 0 0; color:#0064D2; }
.st { position:absolute; left:72px; right:72px; top:600px; height:380px; }
.st .float { position:absolute; }
.st .site { zoom:.36; border-radius:22px; }
.a { left:0; top:52px; } .b { left:270px; top:0; z-index:2; } .c { right:0; top:74px; z-index:3; }
.ft { position:absolute; left:72px; right:72px; bottom:52px; }
""", f"""{strip()}<div class="in"><div class="brand">{LOGO}Emk Blue Diamond</div>
<h1>NUANCES</h1><div class="sub">Bibliothèque de palettes de couleurs<br>pour sites web</div>
<p class="lead" style="font-size:28px;max-width:960px">Choisissez votre métier, copiez la palette : votre site a des couleurs et des polices de vraie marque.</p></div>
<div class="st"><div class="float a">{mock(byid["BTPC-03"], 0)}</div><div class="float b">{mock(byid["REST-01"], 1)}</div>
<div class="float c">{mock(byid["FINT-03"], 3)}</div></div>
<div class="ft">{NUMS}</div>""")

# 2. Bannière -----------------------------------------------------------------
page("banniere", 1404, 520, """
.in { position:absolute; left:64px; top:66px; width:640px; }
h1 { font-family:'oswald'; font-weight:700; font-size:128px; line-height:.9; margin:22px 0 0; }
.sub { font-family:'oswald'; font-weight:500; font-size:31px; line-height:1.15; margin:16px 0 0; color:#0064D2; white-space:nowrap; }
.ln { font-size:20px; max-width:620px; color:#5A6372; margin-top:16px; letter-spacing:.04em; }
.st .float { position:absolute; } .st .site { zoom:.33; border-radius:22px; }
.a { left:742px; top:118px; } .b { left:980px; top:62px; z-index:2; }
""", f"""{strip(56)}<div class="in"><div class="brand">{LOGO}Emk Blue Diamond</div><h1>NUANCES</h1>
<div class="sub">Bibliothèque de palettes de couleurs pour sites web</div>
<div class="ln">{N} palettes · {N_SECT} métiers · {len(DUOS)} duos de polices · prompts IA prêts à copier</div></div>
<div class="st"><div class="float a">{mock(byid["SPAB-02"] if "SPAB-02" in byid else byid["REST-02"], 1)}</div>
<div class="float b">{mock(byid["WAXA-07"], 0)}</div></div>""")

# 3. Une fiche annotée --------------------------------------------------------
FP = byid["SAAS-01"]
page("fiche", 1200, 1200, """
.in { padding:56px 64px 0; }
.fc { position:absolute; left:64px; top:292px; } .fc > div { width:688px; zoom:1.55; }
.fc .pal { gap:2mm; }
.tags { position:absolute; left:64px; right:64px; bottom:44px; display:grid; grid-template-columns:1fr 1fr; gap:12px; }
.tags span { font-size:19px; padding:9px 16px; border:1.5px solid #DDE2EA; border-radius:999px; color:#2B3240; background:#fff; }
.tags b { color:#0064D2; font-weight:700; }
""", f"""<div class="in"><div class="kick">Dans le guide · une fiche par palette</div>
<div class="h">Tout ce qu’il faut pour l’appliquer,<br>sur une seule fiche</div></div>
<div class="fc"><div>{card(FP)}</div></div>
<div class="tags"><span><b>1</b> la palette sur un vrai site</span><span><b>2</b> ses 2 polices Google Fonts</span>
<span><b>3</b> les codes HEX et la part de l’écran</span><span><b>4</b> le prompt prêt à copier</span></div>""")

# 4. Le prompt ---------------------------------------------------------------
PP = byid["REST-04"]
page("prompt", 1200, 1200, """
.in { padding:56px 64px 0; }
.box { margin:34px 64px 0; background:#F2F4F7; border-left:5px solid #0064D2; padding:26px 30px; }
.box small { display:block; font-family:'oswald'; font-weight:600; font-size:20px; letter-spacing:.12em; text-transform:uppercase; color:#0064D2; margin-bottom:10px; }
.box p { margin:0; font-size:22px; line-height:1.55; }
.box .hx { font-family:'ibm-plex-mono'; font-weight:500; font-size:21px; }
.tools { display:flex; gap:10px; margin:26px 64px 0; align-items:center; font-size:19px; color:#5A6372; }
.tools span { border:1.5px solid #DDE2EA; border-radius:999px; padding:7px 15px; color:#151A23; font-weight:600; }
.tools .lbl { border:0; padding:0; white-space:nowrap; flex-shrink:0; font-family:'oswald'; font-size:22px; letter-spacing:.12em; text-transform:uppercase; color:#5A6372; margin:0 6px; }
.res { position:absolute; left:64px; top:660px; display:flex; gap:28px; align-items:flex-end; }
.res .site { zoom:.58; border-radius:16px; }
.res p { width:300px; margin:0 0 6px; font-size:20px; line-height:1.45; color:#2B3240; }
.res p b { font-family:'oswald'; font-weight:600; font-size:28px; color:#151A23; display:block; margin-bottom:8px; }
""", f"""<div class="in"><div class="kick">Pour Claude Code, Codex, Lovable, ChatGPT…</div>
<div class="h">Copiez le prompt de la palette.<br>Votre IA applique les bonnes couleurs.</div></div>
<div class="box"><small>Prompt à copier · {PP["id"]}</small><p>{prompt_ia(PP)}</p></div>
<div class="tools"><span class="lbl">Collez-le dans</span><span>Claude Code</span><span>Codex</span><span>Lovable</span><span>Bolt</span><span>ChatGPT</span></div>
<div class="res"><div class="float">{mock(PP, 1)}</div>
<p><b>Le résultat visé</b>La palette {PP["id"]} telle qu’elle est montrée dans le guide. Une palette, un prompt, pour chacune des {N} palettes.</p></div>""")

# 5. Les métiers -------------------------------------------------------------
IDS = ["REST-02", "BTPC-01", "WAXA-07", "FINT-03", "IMMO-04", "COAC-01", "SAAS-02", "FAST-03", "NUTR-02"]
cells = "".join(f"<div class='m'><div class='float'>{mock(byid[i])}</div><div class='n'>{byid[i]['secteur']}</div></div>"
                for i in IDS if i in byid)
page("metiers", 1200, 1200, """
.in { padding:56px 64px 0; }
.g { display:grid; grid-template-columns:repeat(3, 1fr); gap:30px 28px; margin:36px 64px 0; }
.m .site { zoom:.2833; border-radius:30px; }
.n { font-family:'oswald'; font-weight:500; font-size:21px; margin-top:10px; }
.more { position:absolute; left:64px; right:64px; bottom:50px; font-size:20px; line-height:1.5; color:#5A6372; border-top:2px solid #151A23; padding-top:16px; }
.more b { color:#151A23; }
""", f"""<div class="in"><div class="kick">{N_SECT} métiers · 10 palettes chacun</div>
<div class="h">Des palettes pensées pour votre métier</div></div>
<div class="g">{cells}</div>
<div class="more"><b>Et aussi :</b> avocat, comptable, clinique, pharmacie, école, église, ONG, hôtel, mariage, coiffure, pâtisserie,
agriculture, énergie solaire, transport, e-commerce… <b>4 fonds blancs, 4 colorés et 2 profonds</b> par métier.</div>""")

# 6. Avant / après : le site « généré par IA » face à la même page en NUANCES ----
from construire_pdf import copy as textes, e as esc
SPARK = '<svg viewBox="0 0 16 16" width="15" height="15"><path d="M8 0l1.8 6.2L16 8l-6.2 1.8L8 16l-1.8-6.2L0 8l6.2-1.8z" fill="currentColor"/></svg>'
GEN_CSS = """
.gen { width:1200px; height:760px; position:relative; overflow:hidden; background:#FFFFFF; color:#0F172A; font-family:'dm-sans';
  border-radius:14px; text-align:center; }
.gen .blob { position:absolute; border-radius:50%; filter:blur(70px); opacity:.55; }
.gen .b1 { width:520px; height:420px; left:-80px; top:-120px; background:#C4B5FD; }
.gen .b2 { width:560px; height:440px; right:-120px; top:40px; background:#93C5FD; }
.gen nav { position:relative; display:flex; align-items:center; gap:30px; padding:30px 52px 0; height:86px; font-size:15px; text-align:left; }
.gen .lg { display:flex; align-items:center; gap:10px; font-weight:600; font-size:22px; }
.gen .lg i { width:30px; height:30px; border-radius:9px; background:linear-gradient(135deg,#6366F1,#A855F7); }
.gen .lk { flex:1; display:flex; gap:28px; justify-content:center; color:#64748B; }
.gen .nb { background:#6366F1; color:#fff; padding:10px 18px; border-radius:10px; font-weight:600; }
.gen .hero { position:relative; padding:58px 150px 0; }
.gen .pill { display:inline-flex; align-items:center; gap:8px; background:#EEF2FF; color:#4F46E5; font-size:15px; font-weight:600;
  padding:8px 16px; border-radius:30px; border:1px solid #E0E7FF; }
.gen h1 { font-weight:600; font-size:60px; line-height:1.08; letter-spacing:-.02em; margin:26px 0 0; }
.gen h1 span { background:linear-gradient(90deg,#6366F1,#A855F7 55%,#3B82F6); -webkit-background-clip:text; color:transparent; }
.gen p { font-size:19px; color:#64748B; margin:22px auto 0; max-width:700px; line-height:1.5; }
.gen .bt { display:flex; gap:16px; justify-content:center; margin-top:34px; font-size:17px; font-weight:600; }
.gen .p1 { background:linear-gradient(90deg,#6366F1,#8B5CF6); color:#fff; padding:16px 28px; border-radius:12px; box-shadow:0 10px 24px -8px rgba(99,102,241,.6); }
.gen .p2 { background:#fff; border:1px solid #E2E8F0; padding:16px 28px; border-radius:12px; }
.gen .cards { position:relative; display:flex; gap:22px; padding:48px 120px 0; }
.gen .cd { flex:1; background:rgba(255,255,255,.8); border:1px solid #E2E8F0; border-radius:16px; padding:20px; text-align:left; font-size:15px; color:#64748B; }
.gen .cd i { display:block; width:36px; height:36px; border-radius:10px; background:linear-gradient(135deg,#818CF8,#C084FC); margin-bottom:12px; }
.gen .cd b { display:block; color:#0F172A; font-size:17px; margin-bottom:4px; }
"""


def site_ia(p):
    m, t, s, c1, c2 = textes(p)
    l1, _, l2 = t.partition("<br>")
    cards = "".join(f'<div class="cd"><i></i><b>{a}</b>{b}</div>' for a, b in
                    [("Rapide", "Des résultats en un clic."), ("Fiable", "Une solution de confiance."), ("Moderne", "Pensé pour vous.")])
    return (f'<div class="gen"><i class="blob b1"></i><i class="blob b2"></i>'
            f'<nav><span class="lg"><i></i>{esc(m)}</span><span class="lk"><span>Accueil</span><span>Services</span><span>À propos</span>'
            f'<span>Contact</span></span><span class="nb">{esc(c1)}</span></nav>'
            f'<section class="hero"><span class="pill">{SPARK}Nouveau · {esc(p["secteur"])}</span>'
            f'<h1>{l1} <span>{l2}</span></h1><p>{esc(s)}</p>'
            f'<div class="bt"><span class="p1">{esc(c1)} →</span><span class="p2">{esc(c2)}</span></div></section>'
            f'<section class="cards">{cards}</section></div>')


AA_CSS = GEN_CSS + """
.lab { display:flex; align-items:baseline; gap:14px; font-family:'oswald'; font-weight:600; font-size:24px; letter-spacing:.14em; text-transform:uppercase; }
.lab span { font-family:'open-sans'; font-weight:400; font-size:19px; letter-spacing:0; text-transform:none; color:#5A6372; }
.lab.av { color:#8A93A3; } .lab.ap { color:#0064D2; }
.av-m { filter:saturate(.9); }
"""
AVANT_TXT = "le site « fait par l’IA » : dégradé violet, boutons indigo, le même que tout le monde"


def avant_apres(nom, pid, tpl=None):
    p = byid[pid]
    page(nom, 1080, 1620, AA_CSS + """
.in { padding:46px 90px 0; }
.blk { width:900px; margin:30px auto 0; } .blk .lab { margin-bottom:12px; }
.blk .site, .blk .gen { zoom:.75; border-radius:19px; }
.blk .gen .hero { padding-top:84px; }
.blk .gen { box-shadow:0 1px 3px rgba(24,38,70,.12), 0 16px 40px -12px rgba(24,38,70,.25); }
.ft { position:absolute; left:90px; right:90px; bottom:40px; display:flex; justify-content:space-between; font-size:19px; color:#5A6372;
  border-top:2px solid #151A23; padding-top:14px; } .ft b { color:#151A23; font-family:'ibm-plex-mono'; font-weight:500; }
""", f"""{strip(40, 7)}<div class="in"><div class="kick">{esc(p["secteur"])}</div><div class="h" style="font-size:54px">Même page, mêmes mots.<br>Seules les couleurs changent.</div></div>
<div class="blk"><div class="lab av">Avant<span>{AVANT_TXT}</span></div><div class="av-m">{site_ia(p)}</div></div>
<div class="blk"><div class="lab ap">Après<span>la palette NUANCES {p["id"]} et ses polices</span></div><div class="float">{mock(p, tpl)}</div></div>
<div class="ft"><span>NUANCES · palette <b>{p["id"]}</b></span><span>{N} palettes · {N_SECT} métiers</span></div>""")


avant_apres("avant-apres-restaurant", "REST-02", 1)
avant_apres("avant-apres-btp", "BTPC-01", 0)
avant_apres("avant-apres-fintech", "FINT-03", 3)

# 7. Bannière du produit (702×260 affichée) : avant / après ---------------------
PB = byid["WAXA-07"]
page("banniere-produit", 1404, 520, AA_CSS + """
.in { position:absolute; left:60px; top:92px; width:560px; }
h1 { font-family:'oswald'; font-weight:700; font-size:96px; line-height:.92; margin:14px 0 0; }
.sub { font-family:'oswald'; font-weight:500; font-size:30px; line-height:1.18; margin:16px 0 0; color:#151A23; }
.sub em { font-style:normal; color:#0064D2; }
.ln { font-size:19px; color:#5A6372; margin-top:16px; }
.col { position:absolute; top:112px; } .col .lab { font-size:19px; margin-bottom:10px; } .col .lab span { font-size:15px; }
.col .site, .col .gen { zoom:.34; border-radius:27px; }
.col .gen { box-shadow:0 1px 3px rgba(24,38,70,.12), 0 14px 34px -10px rgba(24,38,70,.28); }
.c1 { left:628px; } .c2 { left:978px; z-index:2; } .c2 .lab { padding-left:14px; }
.arw { position:absolute; left:1000px; top:228px; width:0; }
""", f"""{strip(56, 3)}<div class="in"><div class="brand">{LOGO}Emk Blue Diamond</div><h1>NUANCES</h1>
<div class="sub">Votre site n’a plus l’air<br><em>« fait par l’IA ».</em></div>
<div class="ln">{N} palettes · {N_SECT} métiers · prompts IA prêts à copier</div></div>
<div class="col c1"><div class="lab av">Avant</div>{site_ia(PB)}</div>
<div class="col c2"><div class="lab ap">Après</div><div class="float">{mock(PB, 0)}</div></div>""")

print("ok")
