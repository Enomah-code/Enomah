"""Construit le HTML du guide NUANCES à partir de livrables/data/palettes.json.
Le rendu PDF est fait ensuite par rendu.js (Chromium)."""
from __future__ import annotations

import html
import json
from collections import OrderedDict
from pathlib import Path

from colorlib import hex_to_rgb
from secteurs import AMBIANCES

ROOT = Path(__file__).parent
OUT = ROOT / "livrables"
PALS = json.loads((OUT / "data" / "palettes.json").read_text(encoding="utf-8"))
N = len(PALS)
ROLES = [("fond", "Fond", "60 %"), ("surface", "Surface", "cartes"), ("texte", "Texte", "titres"),
         ("texte_doux", "Texte doux", "corps"), ("primaire", "Primaire", "marque"),
         ("secondaire", "Secondaire", "soutien"), ("accent", "Accent", "10 %")]
e = html.escape

by_family: OrderedDict = OrderedDict()
for p in PALS:
    by_family.setdefault(p["famille"], OrderedDict()).setdefault(p["secteur"], []).append(p)
N_SECT = sum(len(s) for s in by_family.values())


def mock(p, big=False):
    c = p["couleurs"]
    words = p["secteur"].split(" ")[0].rstrip(",")
    return f"""
<div class="mock{' big' if big else ''}" style="--f:{c['fond']};--s:{c['surface']};--t:{c['texte']};--td:{c['texte_doux']};
 --p:{c['primaire']};--s2:{c['secondaire']};--a:{c['accent']};--op:{p['sur_primaire']};--oa:{p['sur_accent']}">
  <div class="m-nav"><span class="m-logo"><i></i>Marque</span><span class="m-links"><b></b><b></b><b></b></span><span class="m-cta">Contact</span></div>
  <div class="m-hero">
    <span class="m-badge">Nouveau</span>
    <div class="m-h1">{e(words)} qui <em>se démarque</em></div>
    <div class="m-p">Une identité visuelle claire, lisible et unique pour vos clients.</div>
    <div class="m-btns"><span class="m-b1">Commencer</span><span class="m-b2">En savoir plus</span></div>
  </div>
  <div class="m-cards"><div><i></i><b></b><b></b></div><div><i class="s"></i><b></b><b></b></div><div><i class="a"></i><b></b><b></b></div></div>
</div>"""


def card(p):
    c = p["couleurs"]
    sw = "".join(f"""<div class="sw"><div class="chip" style="background:{c[k]}"></div>
      <div class="role">{lab} <span>· {use}</span></div><div class="cname">{e(p['noms'][k])}</div>
      <div class="hex">{c[k]}</div><div class="rgb">{'%d, %d, %d' % hex_to_rgb(c[k])}</div></div>""" for k, lab, use in ROLES)
    ct = p["contrastes"]
    strip = (f"<div class='strip'><i style='flex:60;background:{c['fond']}'></i><i style='flex:18;background:{c['primaire']}'></i>"
             f"<i style='flex:12;background:{c['secondaire']}'></i><i style='flex:10;background:{c['accent']}'></i></div>")
    tags = f"<span class='tag'>{p['ambiance']}</span><span class='tag'>{p['harmonie_nom']}</span><span class='tag'>Thème {p['theme']}</span>"
    if p["audacieuse"]:
        tags += "<span class='tag hot'>Hors des sentiers</span>"
    return f"""
<article class="card">
  <div class="c-top">
    {mock(p)}
    <div class="c-info">
      <div class="c-id">{p['id']}</div>
      <h3>{e(p['nom'])}</h3>
      <div class="tags">{tags}</div>
      {strip}
      <p class="effet">{e(p['effet'])}</p>
      <p class="conseil"><b>Conseil ·</b> {e(p['conseil'])}</p>
      <div class="checks">
        <span>Texte/fond <b>{ct['texte_fond']}:1</b></span>
        <span>Bouton <b>{ct['bouton']}:1</b></span>
        <span>Texte sur bouton <i style="background:{p['sur_primaire']}"></i>{p['sur_primaire']}</span>
      </div>
    </div>
  </div>
  <div class="sws">{sw}</div>
</article>"""


def sample(ids):
    return [next(p for p in PALS if p["id"] == i) for i in ids]


def cover():
    stripes = "".join(f"<i style='background:{p['couleurs']['primaire']}'></i>" for p in PALS[::4][:150])
    accents = "".join(f"<i style='background:{p['couleurs']['accent']}'></i>" for p in PALS[2::4][:150])
    return f"""
<section class="page cover">
  <div class="cv-grid">{stripes}</div><div class="cv-grid g2">{accents}</div>
  <div class="cv-body">
    <div class="cv-kicker">Bibliothèque de couleurs pour le numérique</div>
    <h1>NUANCES</h1>
    <p class="cv-sub">{N} palettes prêtes à l'emploi pour vos sites web, applications et identités de marque —
    pensées pour sortir du « look IA » que tout le monde reconnaît.</p>
    <div class="cv-meta"><span><b>{N}</b> palettes</span><span><b>{N_SECT}</b> secteurs d'activité</span>
    <span><b>{len(AMBIANCES)}</b> ambiances</span><span><b>{N * 7}</b> codes couleur</span></div>
    <div class="cv-foot">Codes HEX · RGB · HSL · CMJN · CSS · Tailwind — contrastes vérifiés (WCAG) — usage commercial inclus</div>
  </div>
</section>"""


def guide():
    a, b, d = sample(["REST-01", "FINT-04", "WAXA-01"])
    ca = a["couleurs"]
    roles_rows = "".join(f"<tr><td><i style='background:{ca[k]}'></i></td><td><b>{lab}</b></td><td>{txt}</td></tr>" for k, lab, txt in [
        ("fond", "Fond", "La couleur dominante de la page (≈ 60 %). Presque neutre, légèrement teintée pour avoir du caractère sans fatiguer."),
        ("surface", "Surface", "Cartes, encadrés, barre de navigation, sections alternées. Crée de la profondeur sans bordures."),
        ("texte", "Texte", "Titres et texte principal. Jamais un noir pur : un « noir teinté » qui s'accorde avec la marque."),
        ("texte_doux", "Texte doux", "Paragraphes secondaires, légendes, dates, champs de formulaire."),
        ("primaire", "Primaire", "La couleur de la marque : logo, boutons principaux, liens, en-têtes."),
        ("secondaire", "Secondaire", "Soutient la primaire : icônes, illustrations, fonds de sections, graphiques."),
        ("accent", "Accent", "L'étincelle (≈ 10 %) : badges, promotions, notifications, le bouton qu'on ne doit pas rater."),
    ])
    amb = "".join(f"<li><b>{k}</b> — {v['desc']}</li>" for k, v in AMBIANCES.items())
    toc = "".join(f"<div class='toc-f'><h4>{e(f)}</h4>" + "".join(
        f"<div class='toc-s'><span>{e(s)}</span><span class='dots'></span><span>{ps[0]['id'][:4]}-01 → {ps[-1]['id']}</span></div>"
        for s, ps in secs.items()) + "</div>" for f, secs in by_family.items())
    cb = b["couleurs"]
    return f"""
<section class="page text">
  <div class="kicker">Bienvenue</div>
  <h2>Pourquoi NUANCES ?</h2>
  <p class="lead">Aujourd'hui, il suffit de demander « crée-moi un site » à une intelligence artificielle pour obtenir
  une page en quelques secondes. Le problème : <b>tous ces sites se ressemblent</b>. Même dégradé violet-bleu, même gris
  ardoise, mêmes boutons indigo. On reconnaît de loin un site « fait par l'IA ».</p>
  <p>NUANCES vous donne l'inverse : <b>{N} palettes complètes</b>, classées par <b>secteur d'activité</b> et par
  <b>ambiance</b>, avec pour chacune le rôle de chaque couleur, l'effet obtenu, un conseil d'utilisation et une
  vérification de lisibilité. Vous choisissez, vous copiez les codes, votre marque a enfin <b>sa</b> personnalité.</p>
  <div class="cols3">
    <div class="box"><div class="big">{N}</div>palettes uniques, toutes différentes les unes des autres (aucun doublon de couleur principale).</div>
    <div class="box"><div class="big">100 %</div>des palettes vérifiées : texte lisible (contraste ≥ 7:1) et boutons accessibles (≥ 4,5:1).</div>
    <div class="box"><div class="big">5</div>formats de codes fournis : HEX, RGB, HSL, CMJN, variables CSS et Tailwind.</div>
  </div>
  <h3>Ce que contient votre pack</h3>
  <ul class="check">
    <li><b>Ce guide PDF</b> : toutes les palettes, illustrées sur une maquette de site.</li>
    <li><b>palettes.csv</b> : le tableau complet à ouvrir dans Excel ou Google Sheets (filtrer par secteur, ambiance, thème).</li>
    <li><b>codes-detailles.csv</b> : chaque couleur en HEX, RGB, HSL et CMJN (pour Canva, Photoshop ou l'imprimeur).</li>
    <li><b>palettes.css</b> et <b>tailwind-palettes.js</b> : à coller directement dans votre code.</li>
    <li><b>palettes.json</b> : pour les développeurs et les outils no-code.</li>
  </ul>
  <h3>Les {len(AMBIANCES)} ambiances</h3>
  <ul class="amb">{amb}</ul>
</section>

<section class="page text">
  <div class="kicker">Mode d'emploi</div>
  <h2>Comment lire une palette</h2>
  <p>Chaque palette contient <b>7 couleurs</b>, chacune avec un rôle précis. C'est ce qui fait la différence entre
  « 5 jolies couleurs » et une palette réellement utilisable sur un site.</p>
  <table class="roles">{roles_rows}</table>
  <div class="demo">{mock(a, big=True)}<div class="demo-t"><div class="c-id">Exemple · {a['id']}</div><h3>{e(a['nom'])}</h3>
  <p>{e(a['effet'])}</p><p class="muted">Chaque fiche montre la palette appliquée à une maquette de site : vous voyez le
  résultat avant même de l'utiliser.</p></div></div>
</section>

<section class="page text">
  <div class="kicker">Les règles d'or</div>
  <h2>La règle 60 – 30 – 10</h2>
  <div class="r6031"><i style="flex:60;background:{cb['fond']};color:{cb['texte']}">60 % fond</i><i style="flex:30;background:{cb['primaire']};color:{b['sur_primaire']}">30 % primaire + secondaire</i><i style="flex:10;background:{cb['accent']};color:{b['sur_accent']}">10 %</i></div>
  <p>Les décorateurs l'utilisent depuis toujours : <b>60 %</b> de couleur dominante (le fond), <b>30 %</b> de couleurs
  de soutien (primaire et secondaire), <b>10 %</b> d'accent. Respectez ces proportions et n'importe quelle palette
  de ce guide paraîtra professionnelle. La barre de couleurs sur chaque fiche vous rappelle ces proportions.</p>
  <h2>Le contraste, expliqué simplement</h2>
  <p>Le contraste mesure la différence de luminosité entre un texte et son fond (de 1:1, illisible, à 21:1, noir sur
  blanc). La norme internationale d'accessibilité (WCAG) demande au moins <b>4,5:1</b> pour le texte courant et
  <b>3:1</b> pour les gros titres et les boutons. Toutes les palettes NUANCES ont un texte principal à <b>7:1 minimum</b>
  (niveau AAA, le plus exigeant) et un texte de bouton à <b>4,5:1 minimum</b>. La fiche indique aussi la couleur à
  utiliser pour écrire sur le bouton (« Texte sur bouton »).</p>
  <h2>Pourquoi les sites IA se ressemblent</h2>
  <div class="cliche"><span style="background:#6366F1">#6366F1</span><span style="background:#8B5CF6">#8B5CF6</span><span style="background:#3B82F6">#3B82F6</span><span style="background:#EC4899">#EC4899</span><span style="background:#64748B">#64748B</span></div>
  <p>Ces cinq couleurs font partie des teintes par défaut des bibliothèques de code que les générateurs de sites
  utilisent le plus. Résultat : des milliers de sites avec le même violet indigo, le même gris ardoise et le même dégradé
  bleu-rose. <b>NUANCES les écarte volontairement</b> : aucune palette du guide n'utilise ces teintes (ni leurs proches
  voisines) comme couleur principale ou accent.</p>
  <h2>Choisir sa palette en 4 questions</h2>
  <ol class="steps">
    <li><b>Quel est mon secteur ?</b> Ouvrez le sommaire et allez directement aux 10 palettes de votre métier.</li>
    <li><b>Que doit ressentir mon client ?</b> Confiance (Sobre, Premium), proximité (Chaleureuse, Douce), énergie
    (Audacieuse, Solaire), modernité (Tech, Minimaliste), authenticité (Nature).</li>
    <li><b>Clair ou sombre ?</b> Le thème clair rassure et convient à la plupart des sites ; le thème sombre fait
    premium, tech ou nocturne (bars, musique, jeux).</li>
    <li><b>Mes concurrents utilisent quoi ?</b> Si tous sont bleus, prenez une palette « Hors des sentiers » :
    vous serez celui qu'on remarque.</li>
  </ol>
</section>

<section class="page text">
  <div class="kicker">Aller plus loin</div>
  <h2>Rendre votre palette 100 % unique</h2>
  <p>Vous avez peur qu'un autre acheteur choisisse la même palette ? Voici trois retouches de 3 minutes qui la rendent
  unique sans casser l'harmonie :</p>
  <ol class="steps">
    <li><b>Décalez la teinte.</b> Dans n'importe quel sélecteur de couleur (Canva, Figma, Photoshop), passez en mode HSL
    et décalez la teinte (H) de <b>5 à 10°</b> sur la primaire, la secondaire et l'accent. L'harmonie est conservée,
    les codes sont différents.</li>
    <li><b>Échangez l'accent.</b> Prenez l'accent d'une autre palette de la même ambiance. Les ambiances sont conçues
    pour être compatibles entre elles.</li>
    <li><b>Changez de thème.</b> Une palette en thème clair peut devenir sombre : utilisez la couleur « Texte » comme
    fond et la couleur « Fond » comme texte, puis éclaircissez légèrement la primaire.</li>
  </ol>
  <h2>Utiliser les codes</h2>
  <div class="code-t">Site web (CSS)</div>
  <pre>&lt;link rel="stylesheet" href="palettes.css"&gt;
&lt;body class="palette-{b['id'].lower()}"&gt;
.bouton {{ background: var(--primaire); color: var(--sur-primaire); }}</pre>
  <div class="code-t">Tailwind CSS</div>
  <pre>const palettes = require('./tailwind-palettes.js');
theme: {{ extend: {{ colors: {{ marque: palettes['{b['id'].lower()}'] }} }} }}
&lt;button class="bg-marque-primaire text-marque-sur-primaire"&gt;</pre>
  <div class="code-t">Avec une IA (ChatGPT, Claude, Lovable, Bolt…) — copiez ce message</div>
  <pre class="wrap">Crée mon site en utilisant UNIQUEMENT ces couleurs, sans dégradé violet ni bleu :
fond {cb['fond']}, surfaces/cartes {cb['surface']}, titres {cb['texte']}, paragraphes {cb['texte_doux']},
couleur de marque et boutons {cb['primaire']} (texte du bouton {b['sur_primaire']}), couleur secondaire {cb['secondaire']},
accent pour badges et promotions {cb['accent']} (à utiliser sur 10 % de la page maximum).</pre>
  <div class="code-t">Canva / Figma</div>
  <p>Ouvrez <b>codes-detailles.csv</b>, copiez les codes HEX de votre palette et ajoutez-les à votre kit de marque
  (Canva : « Kit de marque » → « Palette de couleurs » ; Figma : créez un style de couleur par rôle).</p>
</section>

<section class="page text">
  <div class="kicker">Sommaire</div>
  <h2>{N_SECT} secteurs, {len(by_family)} familles</h2>
  <p class="muted">Chaque secteur propose 10 palettes : 7 dans les ambiances typiques du métier, 3 « hors des sentiers »
  pour se démarquer franchement de la concurrence. Retrouvez une palette par son code (ex. {a['id']}).</p>
  <div class="toc">{toc}</div>
</section>"""


def body():
    out = []
    for fi, (fam, secs) in enumerate(by_family.items(), 1):
        chips = "".join(f"<i style='background:{p['couleurs']['primaire']}'></i>" for s in secs.values() for p in s)
        names = "".join(f"<li>{e(s)}</li>" for s in secs)
        out.append(f"""<section class="page divider"><div class="d-num">{fi:02d}</div><h2>{e(fam)}</h2>
        <ul>{names}</ul><div class="d-chips">{chips}</div></section>""")
        for sect, ps in secs.items():
            for k in range(0, len(ps), 3):
                head = (f"<header class='s-head'><span>{e(fam)}</span><h2>{e(sect)}</h2><p>Idéal pour : {e(ps[0]['ideal'])}</p></header>"
                        if k == 0 else f"<header class='s-head small'><span>{e(fam)} · {e(sect)}</span></header>")
                out.append(f"<section class='page pals'>{head}{''.join(card(p) for p in ps[k:k + 3])}</section>")
    return "\n".join(out)


def outro():
    return f"""<section class="page text outro">
  <div class="kicker">Et maintenant ?</div>
  <h2>À vous de jouer</h2>
  <p class="lead">Choisissez une palette, appliquez la règle 60-30-10, et votre marque ne ressemblera plus à personne
  d'autre.</p>
  <ul class="check">
    <li>Hésitez entre deux palettes ? Testez-les sur une seule page (l'accueil) et demandez l'avis de 3 clients.</li>
    <li>Gardez la même palette partout : site, réseaux sociaux, flyers, cartes de visite. C'est la répétition qui crée la reconnaissance.</li>
    <li>Pour l'impression, utilisez les valeurs CMJN de <b>codes-detailles.csv</b> et demandez un BAT à votre imprimeur : les couleurs varient d'une machine à l'autre.</li>
  </ul>
  <p class="muted small">Licence : vous pouvez utiliser ces palettes sans limite pour vos projets et ceux de vos clients
  (sites, applications, logos, supports). La revente ou le partage du guide et des fichiers, en tout ou en partie, est interdit.</p>
</section>"""


CSS = (ROOT / "style.css").read_text(encoding="utf-8")
doc = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>NUANCES — {N} palettes</title>
<style>{CSS}</style></head><body>{cover()}{guide()}{body()}{outro()}</body></html>"""
(OUT / "nuances.html").write_text(doc, encoding="utf-8")
print("HTML écrit :", OUT / "nuances.html", "—", doc.count('class="page') + doc.count("class='page"), "pages")
