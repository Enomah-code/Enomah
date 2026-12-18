"""Visuels de la boutique Chariow (v3, fond clair, bleu de la marque, sans doré).
-> livrables/visuels/*.html, rendus en PNG par visuels.js.

  vignette.png   1200×1200  image principale du produit
  banniere.png   1404×520   bannière (702×260 affichée, en double résolution)
  fiche.png      1200×1200  une vraie fiche du guide, annotée
  prompt.png     1200×1200  le prompt prêt à copier
  metiers.png    1200×1200  62 métiers, 10 palettes chacun
"""
from pathlib import Path
import re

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


def portee(css):
    """Les règles de page ne doivent pas toucher l'intérieur des maquettes (.site) :
    on les enferme dans @scope (#v) to (.site), sauf celles qui visent .site lui-même."""
    dedans, dehors = [], []
    for r in css.split("}"):
        if "{" not in r:
            continue
        sel = r.split("{")[0]
        (dehors if any(k in sel for k in (".site", "body", "html", "#v")) else dedans).append(r.strip() + " }")
    return "\n".join(dehors) + "\n@scope (#v) to (.site) {\n" + "\n".join(dedans) + "\n}"


def page(name, w, h, css, body):
    (OUT / f"{name}.html").write_text(
        f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>{CSSV}{portee(BASE + css)}</style></head>'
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
<div class="float c">{mock(byid["FINT-02"], 4)}</div></div>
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
.tags { position:absolute; left:64px; right:64px; bottom:44px; display:flex; flex-wrap:wrap; justify-content:center; gap:10px 12px; }
.tags span { font-size:18px; padding:8px 16px; border:1.5px solid #DDE2EA; border-radius:999px; color:#2B3240; background:#fff; }
.tags b { color:#0064D2; font-weight:700; }
""", f"""<div class="in"><div class="kick">Dans le guide · une fiche par palette</div>
<div class="h">Tout ce qu’il faut pour l’appliquer,<br>sur une seule fiche</div></div>
<div class="fc"><div>{re.sub(r'<span class="zs pfr">[^<]*</span>', "", card(FP, compact=True))}</div></div>
<div class="tags"><span><b>1</b> le site</span><span><b>2</b> les couleurs et leurs codes</span><span><b>3</b> les polices</span>
<span><b>4</b> comment faire</span><span><b>5</b> le prompt pour l’IA</span></div>""")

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
IDS = ["REST-02", "BTPC-01", "WAXA-07", "FINT-02", "IMMO-04", "COAC-01", "SAAS-02", "FAST-03", "NUTR-02"]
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
# Quatre styles « IA » banals, tous différents (a, b, c, d), avec les mêmes mots que la palette.
from construire_pdf import copy as textes, e as esc
SPARK = '<svg viewBox="0 0 16 16" width="14" height="14"><path d="M8 0l1.8 6.2L16 8l-6.2 1.8L8 16l-1.8-6.2L0 8l6.2-1.8z" fill="currentColor"/></svg>'
LIENS = '<span class="lk"><span>Accueil</span><span>Services</span><span>À propos</span><span>Contact</span></span>'
CARTES = [("Rapide", "Des résultats en quelques clics, à tout moment."),
          ("Simple", "Une prise en main facile pour tous vos besoins."),
          ("Fiable", "Une qualité constante et un accompagnement de confiance.")]

GEN_CSS = """
.gen { width:1200px; height:760px; position:relative; overflow:hidden; border-radius:14px; }
.gen nav { position:relative; display:flex; align-items:center; gap:28px; padding:28px 48px; font-size:15px; z-index:2; }
.gen .lk { flex:1; display:flex; gap:26px; justify-content:center; }
.gen .nb { white-space:nowrap; }
.gen .bt { display:flex; gap:14px; margin-top:32px; font-weight:600; font-size:16px; }
.gen .bt span { padding:14px 26px; white-space:nowrap; }
.gen h1 { margin:0; letter-spacing:-.01em; }
.gen .cards { position:relative; display:flex; gap:22px; padding:56px 120px 0; }
.gen .cd { flex:1; padding:22px; font-size:14px; line-height:1.5; }
.gen .cd i { display:block; width:38px; height:38px; border-radius:10px; margin-bottom:14px; }
.gen .cd b { display:block; font-size:18px; margin-bottom:6px; font-weight:600; }

/* a : violet sur blanc */
.ta { background:#fff; color:#1f2937; font-family:'dm-sans',sans-serif; }
.ta .lg { font-weight:600; font-size:22px; color:#4f46e5; }
.ta .lk { color:#6b7280; }
.ta .nb { background:#4f46e5; color:#fff; padding:10px 18px; border-radius:8px; font-weight:600; }
.ta .hero { text-align:center; padding:70px 120px 0; }
.ta h1 { font-size:56px; line-height:1.1; font-weight:600; }
.ta h1 span { background:linear-gradient(90deg,#6366f1,#a855f7); -webkit-background-clip:text; color:transparent; }
.ta p { font-size:18px; color:#6b7280; margin:20px auto 0; max-width:680px; line-height:1.6; }
.ta .bt { justify-content:center; }
.ta .p1 { background:linear-gradient(90deg,#6366f1,#8b5cf6); color:#fff; border-radius:10px; }
.ta .p2 { border:1px solid #d1d5db; border-radius:10px; }
.ta .cd { border:1px solid #e5e7eb; border-radius:14px; color:#6b7280; } .ta .cd b { color:#1f2937; }
.ta .cd i { background:linear-gradient(135deg,#818cf8,#c084fc); }

/* b : fond sombre, lueurs néon */
.tb { background:#0a0a12; color:#fff; font-family:'sora',sans-serif; }
.tb .glow { position:absolute; border-radius:50%; filter:blur(110px); opacity:.55; }
.tb .g1 { width:520px; height:420px; left:150px; top:-160px; background:#7c3aed; }
.tb .g2 { width:480px; height:380px; right:120px; top:120px; background:#2563eb; }
.tb .lg { font-weight:600; font-size:21px; }
.tb .lk { color:#a1a1aa; }
.tb .nb { border:1px solid rgba(255,255,255,.18); background:rgba(255,255,255,.06); padding:10px 20px; border-radius:40px; font-weight:600; }
.tb .hero { position:relative; text-align:center; padding:52px 140px 0; }
.tb .pill { display:inline-flex; align-items:center; gap:8px; font-size:14px; color:#c4b5fd; padding:7px 16px; border-radius:40px;
  border:1px solid rgba(167,139,250,.35); background:rgba(124,58,237,.15); }
.tb h1 { font-size:58px; line-height:1.08; font-weight:600; margin-top:24px; }
.tb h1 span { background:linear-gradient(90deg,#a78bfa,#60a5fa); -webkit-background-clip:text; color:transparent; }
.tb p { font-size:18px; color:#a1a1aa; margin:20px auto 0; max-width:680px; line-height:1.6; }
.tb .bt { justify-content:center; }
.tb .p1 { background:linear-gradient(90deg,#7c3aed,#2563eb); border-radius:40px; box-shadow:0 0 34px rgba(124,58,237,.55); }
.tb .p2 { border:1px solid rgba(255,255,255,.2); border-radius:40px; }
.tb .cd { background:rgba(255,255,255,.04); border:1px solid rgba(255,255,255,.1); border-radius:16px; color:#a1a1aa; } .tb .cd b { color:#fff; }
.tb .cd i { background:linear-gradient(135deg,#7c3aed,#2563eb); }

/* c : grille « bento » pastel */
.tc { background:#f8fafc; color:#0f172a; font-family:'figtree',sans-serif; }
.tc .lg { font-weight:600; font-size:22px; display:flex; align-items:center; gap:10px; }
.tc .lg i { width:28px; height:28px; border-radius:8px; background:#3b82f6; }
.tc .lk { color:#64748b; }
.tc .nb { background:#0f172a; color:#fff; padding:10px 20px; border-radius:12px; font-weight:600; }
.tc .wrap { display:grid; grid-template-columns:1.05fr 1fr; gap:40px; padding:44px 48px 0; align-items:start; }
.tc .pill { display:inline-block; font-size:14px; font-weight:600; color:#3b82f6; background:#dbeafe; padding:6px 14px; border-radius:30px; }
.tc h1 { font-size:58px; line-height:1.06; font-weight:600; margin-top:22px; }
.tc h1 span { color:#3b82f6; }
.tc p { font-size:18px; color:#64748b; margin-top:20px; line-height:1.6; }
.tc .p1 { background:#3b82f6; color:#fff; border-radius:12px; }
.tc .p2 { background:#fff; border:1px solid #e2e8f0; border-radius:12px; }
.tc .bento { display:grid; grid-template-columns:1fr 1fr; grid-auto-rows:150px; gap:16px; margin-top:8px; }
.tc .bx { border-radius:24px; padding:22px; display:flex; flex-direction:column; justify-content:flex-end; font-size:15px; color:#475569; }
.tc .bx b { font-size:40px; color:#0f172a; line-height:1; margin-bottom:6px; font-weight:600; }
.tc .x1 { background:#ede9fe; } .tc .x2 { background:#e0f2fe; } .tc .x3 { background:#dcfce7; }
.tc .x4 { background:linear-gradient(135deg,#6366f1,#ec4899); color:#fff; } .tc .x4 b { color:#fff; font-size:28px; line-height:1.15; }
.tc .x5 { grid-column:span 2; background:#fff; border:1px solid #e2e8f0; flex-direction:row; align-items:center; gap:14px; justify-content:flex-start; height:90px; }
.tc .x5 i { width:44px; height:44px; border-radius:50%; background:#cbd5e1; margin-left:-26px; border:3px solid #fff; }
.tc .x5 i:first-child { margin-left:0; }

/* d : bandeau dégradé bleu « entreprise » */
.td { background:#fff; color:#0f172a; font-family:'nunito',sans-serif; }
.td .band { position:absolute; left:0; right:0; top:0; height:520px; background:linear-gradient(135deg,#2563eb,#06b6d4); }
.td .wave { position:absolute; left:0; top:468px; width:1200px; height:90px; }
.td nav { color:#fff; }
.td .lg { font-weight:600; font-size:23px; } .td .lk { color:rgba(255,255,255,.85); }
.td .nb { background:#fff; color:#2563eb; padding:10px 22px; border-radius:40px; font-weight:600; }
.td .hero { position:relative; text-align:center; padding:60px 150px 0; color:#fff; }
.td h1 { font-size:58px; line-height:1.1; font-weight:600; }
.td p { font-size:19px; color:rgba(255,255,255,.88); margin:20px auto 0; max-width:700px; line-height:1.6; }
.td .bt { justify-content:center; }
.td .p1 { background:#fff; color:#2563eb; border-radius:40px; } .td .p2 { border:2px solid rgba(255,255,255,.8); border-radius:40px; }
.td .trust { position:absolute; left:0; right:0; top:592px; text-align:center; }
.td .trust small { font-size:14px; letter-spacing:.14em; text-transform:uppercase; color:#94a3b8; font-weight:600; }
.td .logos { display:flex; justify-content:center; gap:70px; margin-top:22px; font-size:28px; font-weight:600; color:#cbd5e1; }
"""


def site_ia(p, th="a"):
    m, t, s, c1, c2 = textes(p)
    l1, _, l2 = t.partition("<br>")
    h1 = f"{l1} <span>{l2}</span>"
    bt = f'<div class="bt"><span class="p1">{esc(c1)}</span><span class="p2">{esc(c2)}</span></div>'
    cards = "".join(f'<div class="cd"><i></i><b>{a}</b>{b}</div>' for a, b in CARTES)

    def nav(logo):
        return f'<nav><span class="lg">{logo}</span>{LIENS}<span class="nb">{esc(c1)}</span></nav>'

    if th == "b":
        return (f'<div class="gen tb"><i class="glow g1"></i><i class="glow g2"></i>{nav(esc(m))}'
                f'<section class="hero"><span class="pill">{SPARK}Propulsé par l’IA</span><h1>{h1}</h1><p>{esc(s)}</p>{bt}</section>'
                f'<section class="cards">{cards}</section></div>')
    if th == "c":
        return (f'<div class="gen tc">{nav("<i></i>" + esc(m))}<div class="wrap"><div>'
                f'<span class="pill">Nouveau · {esc(p["secteur"])}</span><h1>{h1}</h1><p>{esc(s)}</p>{bt}</div>'
                f'<div class="bento"><div class="bx x1"><b>4,9/5</b>Note moyenne</div><div class="bx x2"><b>+2 000</b>clients satisfaits</div>'
                f'<div class="bx x3"><b>24/7</b>Support réactif</div><div class="bx x4"><b>Simple.<br>Rapide.</b></div>'
                f'<div class="bx x5"><i></i><i></i><i></i><i></i><span>Rejoignez des milliers d’utilisateurs</span></div></div></div></div>')
    if th == "d":
        wave = ('<svg class="wave" viewBox="0 0 1200 90" preserveAspectRatio="none">'
                '<path d="M0 40 C300 100 600 0 900 50 C1050 75 1150 60 1200 40 V90 H0z" fill="#fff"/></svg>')
        logos = "".join(f"<span>{x}</span>" for x in ("Acme", "Globex", "Initech", "Umbrella", "Vertex"))
        return (f'<div class="gen td"><i class="band"></i>{wave}{nav(esc(m))}'
                f'<section class="hero"><h1>{t.replace("<br>", " ")}</h1><p>{esc(s)}</p>{bt}</section>'
                f'<div class="trust"><small>Ils nous font confiance</small><div class="logos">{logos}</div></div></div>')
    return (f'<div class="gen ta">{nav(esc(m))}<section class="hero"><h1>{h1}</h1><p>{esc(s)}</p>{bt}</section>'
            f'<section class="cards">{cards}</section></div>')


AA_CSS = GEN_CSS + """
.lab { display:flex; align-items:baseline; gap:14px; font-family:'oswald'; font-weight:600; font-size:24px; letter-spacing:.14em; text-transform:uppercase; }
.lab span { font-family:'open-sans'; font-weight:400; font-size:19px; letter-spacing:0; text-transform:none; color:#5A6372; }
.lab.av { color:#8A93A3; } .lab.ap { color:#0064D2; }
"""
AVANT_TXT = "le site « fait par l’IA » : propre, mais le même que tout le monde"

# Les après : 2 maquettes photo plein fond (tpl 4), 2 maquettes duo de couleurs (tpl 1).
DUOS_AA = [("fintech", "FINT-02", 4, "c"), ("coaching", "COAC-01", 1, "a"),
           ("mode", "WAXA-05", 1, "b"), ("restaurant", "REST-06", 4, "d")]


def avant_apres(nom, pid, tpl, th):
    p = byid[pid]
    page(nom, 1080, 1620, AA_CSS + """
.in { padding:46px 90px 0; }
.blk { width:900px; margin:30px auto 0; } .blk .lab { margin-bottom:12px; }
.blk .site, .blk .gen { zoom:.75; border-radius:19px; }
.blk .gen { box-shadow:0 1px 3px rgba(24,38,70,.12), 0 16px 40px -12px rgba(24,38,70,.25); }
.ft { position:absolute; left:90px; right:90px; bottom:40px; display:flex; justify-content:space-between; font-size:19px; color:#5A6372;
  border-top:2px solid #151A23; padding-top:14px; } .ft b { color:#151A23; font-family:'ibm-plex-mono'; font-weight:500; }
""", f"""{strip(40, 7)}<div class="in"><div class="kick">{esc(p["secteur"])}</div><div class="h" style="font-size:54px">Même page, mêmes mots.<br>Seules les couleurs changent.</div></div>
<div class="blk"><div class="lab av">Avant<span>{AVANT_TXT}</span></div>{site_ia(p, th)}</div>
<div class="blk"><div class="lab ap">Après<span>la palette NUANCES {p["id"]} et ses polices</span></div><div class="float">{mock(p, tpl)}</div></div>
<div class="ft"><span>NUANCES · palette <b>{p["id"]}</b></span><span>{N} palettes · {N_SECT} métiers</span></div>""")


for nom, pid, tpl, th in DUOS_AA:
    avant_apres(f"avant-apres-{nom}", pid, tpl, th)

# 7. Bannière du produit (702×260 affichée) : avant / après ---------------------
PB = byid["FINT-02"]
page("banniere-produit", 1404, 520, AA_CSS + """
.in { position:absolute; left:60px; top:92px; width:560px; }
h1 { font-family:'oswald'; font-weight:700; font-size:96px; line-height:.92; margin:14px 0 0; }
.sub { font-family:'oswald'; font-weight:500; font-size:30px; line-height:1.18; margin:16px 0 0; color:#151A23; }
.sub em { font-style:normal; color:#0064D2; }
.ln { font-size:19px; color:#5A6372; margin-top:16px; }
.col { position:absolute; top:112px; } .col .lab { font-size:19px; margin-bottom:10px; }
.col .site, .col .gen { zoom:.3; border-radius:24px; }
.col .gen { box-shadow:0 1px 3px rgba(24,38,70,.12), 0 14px 34px -10px rgba(24,38,70,.28); }
.c1 { left:612px; } .c2 { left:1010px; z-index:2; }
""", f"""{strip(56, 3)}<div class="in"><div class="brand">{LOGO}Emk Blue Diamond</div><h1>NUANCES</h1>
<div class="sub">Votre site n’a plus l’air<br><em>« fait par l’IA ».</em></div>
<div class="ln">{N} palettes · {N_SECT} métiers · prompts IA prêts à copier</div></div>
<div class="col c1"><div class="lab av">Avant</div>{site_ia(PB, "a")}</div>
<div class="col c2"><div class="lab ap">Après</div><div class="float">{mock(PB, 4)}</div></div>""")

# 8. Les sites « avant » seuls, un par style --------------------------------------
for nom, pid, tpl, th in DUOS_AA:
    page(f"site-avant-{nom}", 1200, 760, GEN_CSS, site_ia(byid[pid], th))
print("ok")
