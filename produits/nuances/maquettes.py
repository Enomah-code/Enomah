# -*- coding: utf-8 -*-
"""Bibliothèque d'interfaces de sites pour les fiches NUANCES.

Chaque métier a sa liste de mises en page (boutique, carte de restaurant, prise de rendez-vous, tableau de bord,
annonces, magazine, tarifs, agenda, appli…), dessinées en 1200×760 avec les couleurs de la palette.
La couleur est posée par zones : le fond de la palette en tête, une zone claire nuancée pour le contenu,
des cartes, des aplats de section et des touches d'accent, comme sur un vrai site.

K est le module construire_pdf (branché par lui au chargement) : photos, cadrages, illustrations, textes.
"""
import re

from colorlib import contrast, hex_to_oklch, oklch_to_hex
from contenus_ui import ARGS, DASH, EVT, IC_ITEMS, ITEMS, PREUVES, TITRES

K = None  # module construire_pdf


def e(x):
    """Échappe le texte et pose les espaces insécables du français (« … », 80 %, 12 h, dernier mot court)."""
    s = K.e(x)
    for a, b in (("« ", "«\u00a0"), (" »", "\u00a0»"), (" %", "\u00a0%"), (" :", "\u00a0:"), (" ?", "\u00a0?"), (" !", "\u00a0!")):
        s = s.replace(a, b)
    mots = s.rsplit(" ", 1)
    if len(mots) == 2 and len(mots[1]) <= 3 and len(s) > 12:  # pas de « 225 » ou « F » seul en fin de ligne
        s = mots[0] + "\u00a0" + mots[1]
    return s


# ------------------------------------------------------------------ mises en page par métier
# Les palettes 01 à 10 parcourent la liste dans l'ordre (01 → 1re, 02 → 2e…, puis on reboucle).
PLANS = {
    "SAAS": ["tableau", "split", "tarifs", "appli", "edito", "bande", "services", "plein"],
    "FINT": ["appli", "plein", "tableau", "tarifs", "split", "bande", "edito", "services"],
    "CYBR": ["tableau", "split", "services", "edito", "tarifs", "bande", "institution", "plein"],
    "AGWB": ["portfolio", "plein", "tarifs", "magazine", "split", "services", "edito", "bande"],
    "DATA": ["tableau", "edito", "split", "magazine", "services", "bande", "landing", "plein"],
    "GAME": ["evenement", "plein", "tableau", "magazine", "split", "appli", "edito", "bande"],
    "TELC": ["tarifs", "plein", "appli", "tableau", "split", "institution", "bande", "edito"],
    "BANK": ["institution", "plein", "appli", "tableau", "split", "tarifs", "bande", "edito"],
    "ASSU": ["tarifs", "plein", "institution", "appli", "split", "services", "bande", "edito"],
    "COMP": ["services", "plein", "tableau", "split", "edito", "rdv", "bande", "institution"],
    "JURI": ["landing", "plein", "services", "magazine", "split", "rdv", "edito", "bande"],
    "CONS": ["services", "plein", "evenement", "landing", "split", "edito", "bande", "institution"],
    "IMMO": ["annonces", "plein", "split", "magazine", "portfolio", "bande", "services", "edito"],
    "INVS": ["tableau", "plein", "appli", "split", "tarifs", "edito", "bande", "services"],
    "CLIN": ["rdv", "plein", "institution", "services", "split", "bande", "edito", "landing"],
    "PHAR": ["boutique", "plein", "produit", "institution", "split", "services", "bande", "edito"],
    "DENT": ["rdv", "plein", "services", "landing", "split", "bande", "edito", "tarifs"],
    "PSYC": ["landing", "plein", "rdv", "magazine", "split", "edito", "bande", "services"],
    "SPAA": ["carte", "plein", "rdv", "landing", "split", "services", "bande", "edito"],
    "FITN": ["tarifs", "plein", "evenement", "appli", "split", "services", "bande", "edito"],
    "NUTR": ["landing", "plein", "rdv", "services", "split", "appli", "edito", "bande"],
    "ECOL": ["institution", "plein", "evenement", "magazine", "split", "services", "bande", "edito"],
    "FORM": ["tableau", "plein", "tarifs", "landing", "split", "evenement", "edito", "bande"],
    "ENFA": ["services", "plein", "evenement", "institution", "split", "landing", "bande", "edito"],
    "UNIV": ["institution", "plein", "magazine", "evenement", "split", "services", "bande", "edito"],
    "COAC": ["landing", "plein", "evenement", "rdv", "split", "tarifs", "edito", "bande"],
    "LANG": ["tarifs", "plein", "evenement", "rdv", "split", "landing", "edito", "bande"],
    "REST": ["carte", "plein", "evenement", "magazine", "split", "bande", "portfolio", "edito"],
    "FAST": ["carte", "plein", "appli", "boutique", "split", "bande", "edito", "services"],
    "CAFE": ["carte", "plein", "evenement", "boutique", "split", "bande", "edito", "portfolio"],
    "PATI": ["boutique", "plein", "carte", "portfolio", "split", "bande", "edito", "services"],
    "TRAI": ["carte", "plein", "evenement", "services", "split", "portfolio", "bande", "edito"],
    "BARL": ["evenement", "plein", "carte", "magazine", "split", "portfolio", "bande", "edito"],
    "BIOE": ["boutique", "plein", "produit", "services", "split", "bande", "edito", "appli"],
    "MODE": ["boutique", "plein", "produit", "magazine", "split", "portfolio", "bande", "edito"],
    "WAXA": ["boutique", "plein", "produit", "magazine", "split", "portfolio", "bande", "edito"],
    "COSM": ["produit", "plein", "boutique", "magazine", "split", "landing", "bande", "edito"],
    "COIF": ["carte", "plein", "rdv", "portfolio", "split", "landing", "bande", "edito"],
    "BIJX": ["produit", "plein", "boutique", "magazine", "split", "portfolio", "bande", "edito"],
    "ONGL": ["rdv", "plein", "carte", "portfolio", "split", "landing", "bande", "edito"],
    "DECO": ["boutique", "plein", "produit", "magazine", "split", "portfolio", "bande", "edito"],
    "ARCH": ["portfolio", "plein", "magazine", "services", "split", "landing", "bande", "edito"],
    "BTPC": ["services", "plein", "portfolio", "institution", "split", "bande", "edito"],
    "ARTI": ["produit", "plein", "portfolio", "boutique", "split", "services", "bande", "edito"],
    "LOGI": ["services", "plein", "tableau", "annonces", "split", "appli", "bande", "edito"],
    "AUTO": ["annonces", "plein", "rdv", "services", "split", "produit", "bande", "edito"],
    "ENER": ["services", "plein", "produit", "tableau", "split", "bande", "edito", "appli"],
    "AGRI": ["services", "plein", "magazine", "produit", "split", "bande", "edito", "boutique"],
    "HOTL": ["annonces", "plein", "carte", "split", "services", "bande", "edito", "portfolio"],
    "VOYG": ["annonces", "plein", "evenement", "magazine", "split", "portfolio", "bande", "edito"],
    "EVNT": ["evenement", "plein", "portfolio", "magazine", "split", "services", "bande", "edito"],
    "MUSI": ["evenement", "plein", "magazine", "landing", "split", "portfolio", "bande", "edito"],
    "PHOT": ["portfolio", "plein", "landing", "tarifs", "split", "magazine", "bande", "edito"],
    "SPRT": ["evenement", "plein", "tarifs", "magazine", "split", "institution", "bande", "edito"],
    "ARTS": ["magazine", "plein", "evenement", "portfolio", "split", "edito", "bande", "institution"],
    "ECOM": ["boutique", "plein", "produit", "appli", "split", "magazine", "bande", "edito"],
    "SUPR": ["boutique", "plein", "appli", "produit", "split", "services", "bande", "edito"],
    "SERV": ["services", "plein", "rdv", "appli", "split", "tarifs", "bande", "edito"],
    "ONGA": ["institution", "plein", "evenement", "magazine", "split", "services", "bande", "edito"],
    "RELI": ["evenement", "plein", "magazine", "institution", "split", "services", "bande", "edito"],
    "MEDI": ["magazine", "plein", "evenement", "appli", "split", "edito", "bande", "portfolio"],
    "PUBL": ["institution", "plein", "magazine", "rdv", "split", "services", "bande", "edito"],
}
ANCIENS = {"plein": 4, "bande": 0, "split": 1, "edito": 2}  # dessinées dans construire_pdf (t4, t0, t1, t2)
NOMS = {"plein": "photo plein cadre", "bande": "accueil et chiffres", "split": "accueil en deux colonnes", "edito": "accueil éditorial",
        "boutique": "boutique en ligne", "carte": "carte et réservation", "tableau": "tableau de bord", "rdv": "prise de rendez-vous",
        "annonces": "annonces et recherche", "magazine": "magazine", "portfolio": "portfolio", "tarifs": "page de tarifs",
        "evenement": "page d'événement", "appli": "page d'application", "institution": "portail et accès rapides",
        "landing": "page personnelle", "services": "page de services", "produit": "fiche produit"}


def plan(p):
    """Nom de la mise en page de cette palette."""
    L = PLANS[p["code_secteur"]]
    nom = L[(int(p["id"][-2:]) - 1) % len(L)]
    if nom == "plein":
        k = K.photo_key(p)
        if not k or K.plein_cadre(k)[0] < K.PLEIN_MIN:  # pas de photo assez nette : une autre mise en page
            nom = next((x for x in ("split", "bande", "edito") if x not in L), "split")
    return nom


# ------------------------------------------------------------------ couleurs par zones
def zones(p):
    """Variables CSS des zones : --al (zone de contenu claire, nuancée), --ali / --alm (texte dessus), --cd (cartes),
    --abtn (bouton lisible sur la zone claire), --aacc (accent posé sur la zone claire)."""
    c = p["couleurs"]
    fond, sf, ink, mut = c["fond"], c["surface"], c["texte"], c["texte_doux"]
    L, C, H = hex_to_oklch(fond)
    if contrast(ink, "#FFFFFF") >= 7:  # palette à texte foncé : la surface sert de zone claire
        al = sf if fond.upper() == "#FFFFFF" else sf
        if fond.upper() != "#FFFFFF" and contrast(sf, fond) < 1.08:
            al = oklch_to_hex(.975, min(C * .25, .016), H)
        ali, alm = ink, mut
        if contrast(alm, al) < 4.5:
            alm = oklch_to_hex(.45, min(C * .5, .04), H)
    else:  # palette à texte clair (fond sombre ou coloré) : zone claire construite, texte = teinte foncée de la palette
        al = oklch_to_hex(.965, min(C * .3, .016), H)
        ali = fond if contrast(fond, al) >= 8 else oklch_to_hex(.24, min(C, .05), H)
        alm = oklch_to_hex(.46, min(C * .6, .045), H)
    cd = "#FFFFFF" if contrast(al, "#FFFFFF") < 1.15 or hex_to_oklch(al)[0] < .985 else oklch_to_hex(.995, .004, H)
    cand = [(c["primaire"], p["sur_primaire"]), (c["secondaire"], p["sur_secondaire"]), (c["accent"], p["sur_accent"]), (ali, al)]
    abtn, abtnt = next((b, t) for b, t in cand if contrast(b, al) >= 2.6)
    aacc, aacct = next((b, t) for b, t in [(c["accent"], p["sur_accent"]), (c["primaire"], p["sur_primaire"]), (ali, al)]
                       if contrast(b, al) >= 1.9)
    # couleur de lien / prix sur zone claire : le bouton s'il se lit comme du texte, sinon l'encre
    alk = abtn if contrast(abtn, al) >= 4.5 else ali
    # étoiles : l'accent s'il se voit sur le fond de la palette, sinon une couleur qui s'y lit
    stc = next((x for x in (c["accent"], c["primaire"], c["secondaire"]) if contrast(x, fond) >= 2.4), ink)
    stl = next((x for x in (c["accent"], c["primaire"], c["secondaire"]) if contrast(x, cd) >= 2.4), ali)
    return (f"--al:{al};--ali:{ali};--alm:{alm};--cd:{cd};--abtn:{abtn};--abtnt:{abtnt};--aacc:{aacc};--aacct:{aacct};"
            f"--alk:{alk};--stc:{stc};--stl:{stl};")


# ------------------------------------------------------------------ icônes (traits simples)
IC = {
    "cart": '<path d="M3 4h2.6l2.3 10.6h10.4l2-7.6H6.8"/><circle cx="9.6" cy="19.2" r="1.3"/><circle cx="17" cy="19.2" r="1.3"/>',
    "search": '<circle cx="10.8" cy="10.8" r="6.3"/><path d="M15.6 15.6l4.9 4.9"/>',
    "user": '<circle cx="12" cy="8" r="3.8"/><path d="M4.5 20.5c1.3-3.9 4.2-5.8 7.5-5.8s6.2 1.9 7.5 5.8"/>',
    "cal": '<rect x="3.5" y="5" width="17" height="15.5" rx="2.4"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    "check": '<path d="M5 12.5l4.4 4.4L19 7.4"/>',
    "star": '<path d="M12 3.6l2.6 5.3 5.8.8-4.2 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.2-4.1 5.8-.8z" fill="currentColor" stroke="none"/>',
    "pin": '<path d="M12 21s-6.4-6.1-6.4-11a6.4 6.4 0 0 1 12.8 0c0 4.9-6.4 11-6.4 11z"/><circle cx="12" cy="10" r="2.3"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.6V12l3 2"/>',
    "home": '<path d="M4 11l8-6.5 8 6.5M6.2 9.5V20h11.6V9.5"/>',
    "grid": '<rect x="4" y="4" width="6.5" height="6.5" rx="1.4"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.4"/>'
            '<rect x="4" y="13.5" width="6.5" height="6.5" rx="1.4"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.4"/>',
    "chart": '<path d="M4 20h16M7 16v-5M12 16V7M17 16v-8"/>',
    "doc": '<path d="M7 3.5h7l4 4V20.5H7z"/><path d="M14 3.5v4h4M9.5 12.5h6M9.5 16h6"/>',
    "phone": '<path d="M6.5 3.5h3l1.5 4-2 1.3a10 10 0 0 0 6.2 6.2l1.3-2 4 1.5v3a2 2 0 0 1-2 2A15.5 15.5 0 0 1 4.5 5.5a2 2 0 0 1 2-2z"/>',
    "heart": '<path d="M12 19.5s-7.5-4.4-7.5-9.6A4.1 4.1 0 0 1 12 7.6a4.1 4.1 0 0 1 7.5 2.3c0 5.2-7.5 9.6-7.5 9.6z"/>',
    "bell": '<path d="M6.5 16.5V11a5.5 5.5 0 0 1 11 0v5.5l1.5 2H5zM10 20.5h4"/>',
    "card": '<rect x="3" y="6" width="18" height="13" rx="2.2"/><path d="M3 10.5h18M7 15.5h4"/>',
    "send": '<path d="M4 12l16-7-6.5 16-2.6-6.6z"/>',
    "shield": '<path d="M12 3.5l7 2.8v5.2c0 4.6-3 7.8-7 9-4-1.2-7-4.4-7-9V6.3z"/><path d="M9 12l2.2 2.2L15.4 10"/>',
    "truck": '<path d="M3 6.5h11v9.5H3zM14 10h3.8l2.7 3v3H14"/><circle cx="7" cy="17.5" r="1.7"/><circle cx="17" cy="17.5" r="1.7"/>',
    "leaf": '<path d="M5 19c0-8.5 5.5-14 15-14 0 9.5-5.5 15-14 15"/><path d="M5 19l7.5-7.5"/>',
    "tool": '<path d="M14.5 6.2a4 4 0 0 0 4.6 5.3l-8.6 8.6a2.2 2.2 0 0 1-3.1-3.1l8.6-8.6a4 4 0 0 0-1.5-2.2z"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2.8v2.4M12 18.8v2.4M2.8 12h2.4M18.8 12h2.4M5.5 5.5l1.7 1.7M16.8 16.8l1.7 1.7M5.5 18.5l1.7-1.7M16.8 7.2l1.7-1.7"/>',
    "play": '<path d="M8 5.5v13l10.5-6.5z" fill="currentColor" stroke="none"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "minus": '<path d="M5 12h14"/>',
    "chev": '<path d="M9 5.5l6.5 6.5L9 18.5"/>',
    "chevl": '<path d="M15 5.5L8.5 12l6.5 6.5"/>',
    "globe": '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.6 2.6 3.6 5.4 3.6 8.5s-1 5.9-3.6 8.5c-2.6-2.6-3.6-5.4-3.6-8.5s1-5.9 3.6-8.5z"/>',
    "hanger": '<path d="M12 8.2a2 2 0 1 1 2-2M12 8.2v1.6L3.5 16.2a1.2 1.2 0 0 0 .7 2.1h15.6a1.2 1.2 0 0 0 .7-2.1L12 9.8"/>',
    "jar": '<rect x="6" y="8.5" width="12" height="11.5" rx="2.5"/><rect x="7" y="4.5" width="10" height="4" rx="1.2"/><path d="M9 13.5h6"/>',
    "pill": '<rect x="3.5" y="8.5" width="17" height="7" rx="3.5" transform="rotate(-35 12 12)"/><path d="M9.7 8.7l4.6 6.6"/>',
    "ring": '<circle cx="12" cy="14.5" r="6"/><path d="M9.5 8.8L8 5.5l2-2h4l2 2-1.5 3.3"/>',
    "lamp": '<path d="M8 4h8l3 8H5zM12 12v7M8 20h8"/>',
    "bag": '<path d="M5 8h14l-1 12H6z"/><path d="M9 10V7a3 3 0 0 1 6 0v3"/>',
    "basket": '<path d="M3.5 10h17l-2 9.5h-13zM8 10l3-6M16 10l-3-6M9 13.5v3M12 13.5v3M15 13.5v3"/>',
    "cake": '<path d="M4.5 20h15v-7.5h-15zM4.5 16c2 1.2 3.5 1.2 5 0s3-1.2 5 0 3.5 1.2 5 0M12 12.5V9M12 6.5c.8-.8.8-1.7 0-2.6-.8.9-.8 1.8 0 2.6z"/>',
    "cup": '<path d="M5 9h11v6a4.5 4.5 0 0 1-4.5 4.5h-2A4.5 4.5 0 0 1 5 15zM16 10.5h1.5a2.5 2.5 0 0 1 0 5H16M8 3.5c-.8 1 .8 2 0 3M11.5 3.5c-.8 1 .8 2 0 3"/>',
    "chair": '<path d="M7 3.5h10v8H7zM5.5 11.5h13v3h-13zM7 14.5V21M17 14.5V21"/>',
    "shoe": '<path d="M3 16.5V9.5l4.5 1.5 3-3 2 3.5c2.5 1.5 6.5 2 8 3v2zM3 16.5h18v2.5H3z"/>',
    "watch": '<rect x="6.5" y="7" width="11" height="10" rx="3"/><path d="M9 7l.8-3.5h4.4L15 7M9 17l.8 3.5h4.4L15 17M12 9.8V12l1.6 1"/>',
    "bottle": '<path d="M10 3h4v3.5l1.5 2.5V20a1 1 0 0 1-1 1h-5a1 1 0 0 1-1-1V9l1.5-2.5z"/><path d="M8.5 12.5h7"/>',
    "box": '<path d="M3.5 8L12 4l8.5 4v8.5L12 20.5l-8.5-4z"/><path d="M3.5 8L12 12l8.5-4M12 12v8.5"/>',
    "bolt": '<path d="M13 2.5L5 13.5h6l-1 8 8-11h-6z"/>',
    "drop": '<path d="M12 3.5s6 6.6 6 10.6a6 6 0 0 1-12 0c0-4 6-10.6 6-10.6z"/>',
    "car": '<path d="M3.5 16v-3.5l2-5h13l2 5V16z"/><path d="M3.5 12.5h17"/><circle cx="7.5" cy="16.5" r="1.8"/><circle cx="16.5" cy="16.5" r="1.8"/>',
    "compass": '<circle cx="12" cy="12" r="8.5"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
    "bed": '<path d="M3 18.5V6M3 14h18v4.5M21 14v-2.5a3 3 0 0 0-3-3h-7.5V14"/><circle cx="6.8" cy="10.8" r="1.8"/>',
    "dish": '<path d="M3 17.5h18M5 17.5a7 7 0 0 1 14 0M12 8.5V7M10.5 7h3"/>',
    "glass": '<path d="M5 4.5h14l-7 8zM12 12.5v7M8 19.5h8"/>',
    "bread": '<path d="M5 19.5V10a3.5 3.5 0 0 1-1.2-6.5C5.5 2.6 9 3 12 3s6.5-.4 8.2.5A3.5 3.5 0 0 1 19 10v9.5z"/>',
    "fish": '<path d="M3 12c3-4.5 9-6 14-1.5l4-3v9l-4-3C12 18 6 16.5 3 12z"/><circle cx="8" cy="11" r=".9" fill="currentColor"/>',
    "skewer": '<path d="M4 20L20 4"/><rect x="6.3" y="11.2" width="4.5" height="4.5" rx="1" transform="rotate(-45 8.5 13.5)"/><rect x="11.3" y="6.2" width="4.5" height="4.5" rx="1" transform="rotate(-45 13.5 8.5)"/>',
    "burger": '<path d="M4 11a8 6 0 0 1 16 0zM3.5 14h17M4.5 17h15l-1.5 3h-12z"/>',
    "steth": '<path d="M6 3.5v5a4 4 0 0 0 8 0v-5M10 12.5v2a5 5 0 0 0 10 0v-2"/><circle cx="20" cy="10.5" r="2"/>',
    "tooth": '<path d="M7.5 3.5c-2.5 0-4 2-4 4.5 0 3 1.5 4.5 2 7.5s1 5 2.5 5 1.5-4 4-4 2.5 4 4 4 2-2 2.5-5 2-4.5 2-7.5c0-2.5-1.5-4.5-4-4.5-2 0-3 1-4.5 1s-2.5-1-4.5-1z"/>',
    "baby": '<circle cx="12" cy="12" r="8.5"/><circle cx="9.3" cy="11" r=".8" fill="currentColor"/><circle cx="14.7" cy="11" r=".8" fill="currentColor"/><path d="M9.5 15c1.5 1.2 3.5 1.2 5 0M12 3.5c-1 1.5 0 3 1.5 2.5"/>',
    "book": '<path d="M12 6.5c-2-1.5-5-2-8.5-1.5v13c3.5-.5 6.5 0 8.5 1.5 2-1.5 5-2 8.5-1.5V5c-3.5-.5-6.5 0-8.5 1.5zM12 6.5v13"/>',
    "cap": '<path d="M2.5 9.5L12 5l9.5 4.5L12 14z"/><path d="M6.5 11.5V16c3 2.5 8 2.5 11 0v-4.5M21.5 9.5v5"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21M8.5 21h7"/>',
    "music": '<path d="M9 18V5.5l11-2V16"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>',
    "camera": '<path d="M3.5 7.5h4l1.8-2.5h5.4l1.8 2.5h4V19h-17z"/><circle cx="12" cy="12.8" r="3.6"/>',
    "video": '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10.5l5-3v9l-5-3"/>',
    "ball": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5l4 2.9-1.5 4.6h-5L8 10.4z"/><path d="M12 3.5v4M16 10.4l4-1M14.5 15l2.5 3.5M9.5 15L7 18.5M8 10.4l-4-1"/>',
    "trophy": '<path d="M7.5 4h9v5a4.5 4.5 0 0 1-9 0zM7.5 6H4.5a3 3 0 0 0 3 4M16.5 6h3a3 3 0 0 1-3 4M12 13.5V17M8 20.5h8l-.8-3.5H8.8z"/>',
    "brush": '<path d="M12 3.5a8.5 8.5 0 0 0 0 17c1.3 0 2-.8 2-1.8 0-1.6-1.5-1.7-1.5-3.2 0-1 .8-1.5 1.8-1.5h2.2a4 4 0 0 0 4-4c0-3.6-3.8-6.5-8.5-6.5z"/><circle cx="7.8" cy="11" r="1" fill="currentColor"/><circle cx="10" cy="7.3" r="1" fill="currentColor"/><circle cx="14.5" cy="7.3" r="1" fill="currentColor"/>',
    "building": '<path d="M4 20.5V4h10v16.5M14 9h6v11.5M2.5 20.5h19M7 7.5h1.5M10 7.5h1.5M7 11h1.5M10 11h1.5M7 14.5h1.5M10 14.5h1.5M16.8 12.5h.8M16.8 15.8h.8"/>',
    "coin": '<ellipse cx="12" cy="7" rx="7" ry="3"/><path d="M5 7v5c0 1.7 3.1 3 7 3s7-1.3 7-3V7M5 12v5c0 1.7 3.1 3 7 3s7-1.3 7-3v-5"/>',
    "percent": '<path d="M18.5 5.5l-13 13"/><circle cx="7" cy="7" r="2.3"/><circle cx="17" cy="17" r="2.3"/>',
    "lock": '<rect x="4.5" y="10.5" width="15" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3M12 14.5v2.5"/>',
    "wifi": '<path d="M2.5 9a14 14 0 0 1 19 0M5.5 12.5a9.5 9.5 0 0 1 13 0M8.6 15.8a5 5 0 0 1 6.8 0"/><circle cx="12" cy="19" r="1" fill="currentColor"/>',
    "signal": '<path d="M5 19v-3M9.5 19v-6M14 19V9M18.5 19V5"/>',
    "code": '<path d="M8.5 7L3.5 12l5 5M15.5 7l5 5-5 5M13.5 4.5l-3 15"/>',
    "users": '<circle cx="9" cy="8.5" r="3.3"/><path d="M2.5 19.5c1-3.4 3.6-5 6.5-5s5.5 1.6 6.5 5M15.5 5.6a3.2 3.2 0 0 1 0 6M17.5 14.8c2 .6 3.4 2.2 4 4.7"/>',
    "gift": '<rect x="3.5" y="8.5" width="17" height="4" rx="1"/><path d="M5 12.5v8h14v-8M12 8.5v12M12 8.5c-1-3-4.5-4.5-5.5-2.5S9 8.5 12 8.5zM12 8.5c1-3 4.5-4.5 5.5-2.5S15 8.5 12 8.5z"/>',
    "scissors": '<circle cx="6" cy="6.5" r="2.5"/><circle cx="6" cy="17.5" r="2.5"/><path d="M8 8l12 10M8 16L20 6"/>',
    "eye": '<path d="M2.5 12s3.5-6.5 9.5-6.5 9.5 6.5 9.5 6.5-3.5 6.5-9.5 6.5S2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8"/>',
    "headphones": '<path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3.5" y="14" width="4" height="6.5" rx="1.5"/><rect x="16.5" y="14" width="4" height="6.5" rx="1.5"/>',
    "game": '<path d="M7 7.5h10a4.5 4.5 0 0 1 4.4 5.4l-.8 4a2.4 2.4 0 0 1-4.1 1.2L14 15.5h-4l-2.5 2.6a2.4 2.4 0 0 1-4.1-1.2l-.8-4A4.5 4.5 0 0 1 7 7.5z"/><path d="M8 10.5v3M6.5 12h3"/><circle cx="16" cy="11" r=".8" fill="currentColor"/><circle cx="17.5" cy="13" r=".8" fill="currentColor"/>',
    "flame": '<path d="M12 21c-3.9 0-6.5-2.6-6.5-6 0-3.6 3-5.5 3.8-9.5 2 1.4 3 3.3 3.2 5 1-.7 1.7-2 1.8-3.4 2.4 1.9 4.2 4.8 4.2 7.9 0 3.4-2.6 6-6.5 6z"/>',
    "boat": '<path d="M3 15.5h18l-2.5 4.5h-13zM6 15.5l1.5-6h9l1.5 6M12 9.5V3.5l4 3-4 1"/>',
    "map": '<path d="M3.5 6.5l5.5-2 6 2 5.5-2v13l-5.5 2-6-2-5.5 2zM9 4.5v13M15 6.5v13"/>',
    "sprout": '<path d="M12 20.5V11M12 11c0-3.5-2.5-6-7-6 0 4 2.5 6 7 6zM12 13c0-3.5 2.5-6 7-6 0 4-2.5 6-7 6z"/>',
    "church": '<path d="M12 2.5v4M10.3 4.2h3.4M5.5 20.5V12L12 7l6.5 5v8.5zM10 20.5v-4a2 2 0 0 1 4 0v4M3.5 20.5h17"/>',
    "key": '<circle cx="8" cy="12" r="4"/><path d="M12 12h9M18 12v3M21 12v2.5"/>',
    "shirt": '<path d="M8.5 3.5L3 6.5l2 4.5 2.5-1v10.5h9V10l2.5 1 2-4.5-5.5-3c-.6 1.6-1.9 2.5-3.5 2.5S9.1 5.1 8.5 3.5z"/>',
    "hammer": '<path d="M13.5 4.5l6 6-2.5 2.5-6-6zM12.2 8.8L4 17a1.4 1.4 0 0 0 2 2l8.2-8.2"/>',
    "paint": '<rect x="7.5" y="11" width="9" height="9.5" rx="2"/><path d="M10 11V7.5h4V11M11 7.5V3h2v4.5"/>',
    "flower": '<circle cx="12" cy="12" r="2.4"/><path d="M12 9.6c-1.5-2.5-1.5-4.5 0-6.1 1.5 1.6 1.5 3.6 0 6.1zM12 14.4c-1.5 2.5-1.5 4.5 0 6.1 1.5-1.6 1.5-3.6 0-6.1zM9.6 12c-2.5-1.5-4.5-1.5-6.1 0 1.6 1.5 3.6 1.5 6.1 0zM14.4 12c2.5-1.5 4.5-1.5 6.1 0-1.6 1.5-3.6 1.5-6.1 0z"/>',
    "dumbbell": '<path d="M6.5 7v10M17.5 7v10M3.5 9.5v5M20.5 9.5v5M6.5 12h11"/>',
    "apple": '<path d="M12 7.5c-1.6-1.2-5.5-1.3-6.5 2.5-.9 3.6 1.4 9.5 4 9.5 1 0 1.5-.6 2.5-.6s1.5.6 2.5.6c2.6 0 4.9-5.9 4-9.5-1-3.8-4.9-3.7-6.5-2.5zM12 7.5c0-2 1-3.5 3-4"/>',
    "chat": '<path d="M4 5.5h16v10.5h-9l-4.5 3.5V16H4z"/>',
    "mega": '<path d="M3.5 10v4h3l8 4.5v-13l-8 4.5zM18 9a4 4 0 0 1 0 6M6.5 14l1.2 5"/>',
    "trend": '<path d="M3.5 17l5.5-5.5 4 4 7.5-8M15 7.5h5.5V13"/>',
    "store": '<path d="M3.5 9.5l1.5-5h14l1.5 5M3.5 9.5a2.8 2.8 0 0 0 5.6 0 2.9 2.9 0 0 0 5.8 0 2.8 2.8 0 0 0 5.6 0M5 11.5v9h14v-9M10 20.5v-5h4v5"/>',
    "brief": '<rect x="3.5" y="7.5" width="17" height="12" rx="2"/><path d="M9 7.5V5.5h6v2M3.5 12.5h17"/>',
    "wave": '<path d="M2.5 12h4l2-5 3 10 3-8 2 3h5"/>',
    "net": '<path d="M12 3.5L4 20.5h16zM12 3.5v17M8 12h8M6 16.3h12"/>',
    "sparkle": '<path d="M12 3l1.8 6.2L20 11l-6.2 1.8L12 19l-1.8-6.2L4 11l6.2-1.8z"/>',
    "smile": '<circle cx="12" cy="12" r="8.5"/><path d="M8 13.5c2 2.5 6 2.5 8 0M7.5 13.5h9"/>',
    "soap": '<rect x="4" y="8" width="16" height="11" rx="4"/><circle cx="9" cy="5" r="1.6"/><circle cx="14" cy="4" r="1"/>',
    "braid": '<path d="M9 3.5c3 2 3 4 0 6s-3 4 0 6 3 4 0 5M15 3.5c-3 2-3 4 0 6s3 4 0 6-3 4 0 5"/>',
    "hoop": '<path d="M12 3v4"/><circle cx="12" cy="13" r="6"/>',
    "necklace": '<path d="M4.5 4.5c0 6 3.5 10 7.5 10s7.5-4 7.5-10"/><circle cx="12" cy="17.5" r="2.5"/>',
    "bracelet": '<ellipse cx="12" cy="12" rx="8.5" ry="5"/><ellipse cx="12" cy="12" rx="6" ry="3"/>',
    "cushion": '<path d="M5 6c4 1.5 10 1.5 14 0-1.5 4-1.5 8 0 12-4-1.5-10-1.5-14 0 1.5-4 1.5-8 0-12z"/>',
    "rug": '<rect x="4" y="5" width="16" height="14" rx="1"/><path d="M8 5v14M12 5v14M16 5v14M2.5 8h1.5M2.5 12h1.5M2.5 16h1.5M20 8h1.5M20 12h1.5M20 16h1.5"/>',
    "road": '<path d="M8 3.5L4.5 20.5M16 3.5l3.5 17M12 4v3M12 10v3.5M12 17v3"/>',
    "table": '<path d="M3 8.5h18M5 8.5V19M19 8.5V19M5 12.5h14"/>',
    "gate": '<path d="M4 20.5V9a8 8 0 0 1 16 0v11.5M8 20.5V6M12 20.5V4.5M16 20.5V6M3 20.5h18M4 13h16"/>',
    "shelf": '<rect x="4.5" y="3.5" width="15" height="17" rx="1"/><path d="M4.5 9h15M4.5 14.5h15M7.5 6.5v2.5M9.5 6v3M14 11.5v3M16 12v2.5"/>',
    "stool": '<path d="M6 5.5h12v3H6zM8 8.5L6.5 20M16 8.5l1.5 11.5M7.3 14h9.4"/>',
    "carton": '<path d="M7 8.5L9 4h6l2 4.5V20.5H7zM7 8.5h10M12 12v5"/>',
    "broom": '<path d="M14 3.5l-3.5 9M6 12.5h8.5l1 8H5zM8.5 16.5v4M11.5 16.5v4"/>',
    "disc": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="2.5"/>',
    "frame": '<rect x="3.5" y="4.5" width="17" height="15" rx="1"/><path d="M3.5 16l5-5 4 4 3-3 5 5"/><circle cx="15.5" cy="8.5" r="1.4"/>',
    "mask": '<path d="M5 4.5c4-1.5 10-1.5 14 0v6.5c0 5.5-3.5 9.5-7 9.5s-7-4-7-9.5z"/><path d="M8.5 10.5h2.2M13.3 10.5h2.2M10 15.5c1.3.8 2.7.8 4 0"/>',
    "statue": '<circle cx="12" cy="5.5" r="2.2"/><path d="M9.5 9h5l-1 6h-3zM10.5 15l-1 5.5h5l-1-5.5M8 20.5h8"/>',
    "sofa": '<path d="M5 11V8a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v3"/><path d="M3 11.5a2 2 0 0 1 4 0V14h10v-2.5a2 2 0 0 1 4 0V18H3zM5.5 18v2M18.5 18v2"/>',
}
# Silhouette des produits d'une boutique sans photo : une par article.
OBJETS = {"MODE": ("hanger", "hanger", "hanger", "hanger"), "WAXA": ("hanger", "hanger", "hanger", "bag"), "COSM": ("jar", "jar", "bottle", "box"),
          "PHAR": ("pill", "bottle", "box", "pill"), "BIJX": ("ring", "ring", "ring", "ring"), "DECO": ("chair", "box", "lamp", "box"),
          "ECOM": ("shoe", "watch", "bag", "phone"), "SUPR": ("basket", "bottle", "box", "bottle"), "BIOE": ("basket", "jar", "bag", "bottle"),
          "PATI": ("cake", "cake", "cake", "cake"), "FAST": ("cup", "cup", "box", "cup"), "CAFE": ("cup", "cup", "cake", "cup"),
          "ARTI": ("chair", "box", "chair", "chair"), "AGRI": ("bag", "bag", "leaf", "basket"), "ENER": ("sun", "sun", "sun", "tool"),
          "AUTO": ("truck", "tool", "search", "truck")}


def tuile(p, i, w, h, extra="", obj=None):
    """Visuel d'article sans photo : fond pâle teinté d'une couleur de la palette, silhouette de l'objet au centre."""
    code = p["code_secteur"]
    k = IC_ITEMS[code][(i if obj is None else obj) % 4]
    teinte = ("var(--sec)", "var(--acc)", "var(--btn)", "var(--sec)")[i % 4]
    return (f'<div class="vz tuile" style="width:{w}px;height:{h}px;background:color-mix(in oklab, {teinte} 22%, #FFFFFF)">'
            f'<span style="font-size:{min(w, h) * .42:.0f}px">{ic(k)}</span>{extra}</div>')


def ic(k):
    return (f'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round">{IC[k]}</svg>')


def etoiles(n=5):
    return f'<span class="etl">{ic("star") * n}</span>'


# ------------------------------------------------------------------ images
def sources(p):
    """Photos du métier qui s'accordent avec la palette, la plus juste d'abord."""
    v = K.variantes(p["code_secteur"])
    if not v:
        return []
    k0 = K.photo_key(p)
    if k0 not in v:
        k0 = min(v, key=lambda k: K.desaccord(p, k, 0))
    return [k0] + sorted((k for k in v if k != k0), key=lambda k: K.desaccord(p, k, 0))


def art_variante(p, i, w, h):
    """L'illustration aux couleurs de la palette, déclinée (couleurs permutées) pour que deux cases ne se ressemblent pas."""
    c = dict(p["couleurs"])
    roles = ["secondaire", "primaire", "accent", "fond"]
    vals = [c[r] for r in roles]
    for j, r in enumerate(roles):
        c[r] = vals[(j + i) % 4]
    n = (int(p["id"][-2:]) + i * 3) % 10
    q = dict(p, couleurs=c, id=f'{p["id"][:-2]}{n:02d}')
    return K.art(q, w, h)


def visuel(p, i, w, h, ay=.45, cls="vz", extra=""):
    """i-ème visuel distinct de la maquette : les photos du métier, puis un plan rapproché d'une photo sans visage,
    puis l'illustration aux couleurs de la palette. Toujours cadré pour ne couper aucune tête."""
    src = sources(p)
    st = f"width:{w}px;height:{h}px;"
    if i < len(src):
        return f'<div class="{cls}" style="{st}{K.fond(src[i], w, h, ay=ay)}">{extra}</div>'
    j = i - len(src)
    sans = [k for k in src if not K.FOYERS[k].get("visages")]
    if j < len(sans):
        k = sans[j]
        return f'<div class="{cls}" style="{st}{K.fond(k, w, h, ax=.3 if j % 2 else .7, ay=.38 if j % 2 else .55, z=1.7, zmax=2.2)}">{extra}</div>'
    if src:  # un autre plan d'une photo du métier (têtes protégées par le cadrage) plutôt qu'une illustration
        k = src[j % len(src)]
        return f'<div class="{cls}" style="{st}{K.fond(k, w, h, ax=(.25, .75, .5)[j % 3], ay=ay, z=1.35, zmax=1.6)}">{extra}</div>'
    return f'<div class="{cls} artz" style="{st}">{art_variante(p, i, w, h)}{extra}</div>'


def objet(p, i, w, h, cls="vz", extra=""):
    """Visuel d'un article de boutique : une vraie photo du métier s'il en reste une, sinon la silhouette de l'objet."""
    if i < len(sources(p)):
        return visuel(p, i, w, h, cls=cls, extra=extra)
    t = tuile(p, i, w, h, extra, obj=0)  # vues du même article
    return t.replace('class="vz tuile"', f'class="{cls} tuile"', 1)


# ------------------------------------------------------------------ petits textes par métier
ANNONCE = {"PHAR": "Livraison en 2 h à Cotonou · Conseil d'un pharmacien au 21 30 00 00",
           "SUPR": "Promos de la semaine · Livraison gratuite dès 20 000 F", "BIOE": "Récolté cette semaine · Livré le samedi",
           "PATI": "Commandes de gâteaux 48 h à l'avance · Retrait en boutique",
           "FAST": "Livraison en 30 min · Paiement Mobile Money"}
RAYONS = {"PHAR": ("Médicaments", "Bébé", "Beauté", "Conseils"), "SUPR": ("Épicerie", "Boissons", "Frais", "Promos"),
          "BIOE": ("Légumes", "Épicerie", "Paniers", "Producteurs"), "PATI": ("Viennoiseries", "Gâteaux", "Pains", "Commandes"),
          "MODE": ("Femme", "Homme", "Nouveautés", "Lookbook"), "WAXA": ("Femme", "Homme", "Accessoires", "Sur mesure"),
          "COSM": ("Visage", "Corps", "Cheveux", "Coffrets"), "BIJX": ("Bagues", "Colliers", "Boucles", "Atelier"),
          "DECO": ("Salon", "Chambre", "Luminaires", "Textiles"), "ECOM": ("Nouveautés", "Mode", "High-tech", "Promos"),
          "FAST": ("Burgers", "Menus", "Boissons", "Livraison"), "CAFE": ("Cafés", "Grains", "Machines", "Ateliers"),
          "ARTI": ("Mobilier", "Sur mesure", "Atelier", "Contact"), "AGRI": ("Semences", "Engrais", "Formations", "Contact")}
TABS = {"REST": ("Entrées", "Plats", "Boissons"), "FAST": ("Burgers", "Menus", "Boissons"), "CAFE": ("Cafés", "Pâtisseries", "Thés"),
        "PATI": ("Viennoiseries", "Gâteaux", "Pains"), "TRAI": ("Buffets", "Plateaux", "Cocktails"), "BARL": ("Cocktails", "À partager", "Soirées"),
        "SPAA": ("Massages", "Soins", "Rituels"), "COIF": ("Coupes", "Tresses", "Soins"), "ONGL": ("Mains", "Pieds", "Regard"),
        "HOTL": ("Chambres", "Suites", "Services")}
CARTE_KK = {"SPAA": "Nos soins", "COIF": "Nos prestations", "ONGL": "Nos prestations", "HOTL": "Nos chambres", "TRAI": "Nos formules",
            "BARL": "La carte du soir"}
RESA = {"food": (("cal", "Ven. 14 févr."), ("user", "2 personnes"), ("clock", "20:00")),
        "soin": (("cal", "Sam. 15 févr."), ("user", "Avec Aïcha"), ("clock", "10:30")),
        "HOTL": (("cal", "14 – 16 févr."), ("user", "2 adultes"), ("home", "Chambre Jardin"))}
SEARCH = {"IMMO": (("pin", "Ville", "Cotonou"), ("home", "Type de bien", "Villa"), ("card", "Budget", "Jusqu'à 90 M F")),
          "AUTO": (("search", "Marque", "Toyota"), ("grid", "Modèle", "Hilux"), ("card", "Budget", "Jusqu'à 15 M F")),
          "HOTL": (("cal", "Arrivée", "14 févr."), ("cal", "Départ", "16 févr."), ("user", "Voyageurs", "2 adultes")),
          "VOYG": (("pin", "Destination", "Pendjari"), ("cal", "Départ", "Avril 2026"), ("user", "Voyageurs", "2 adultes")),
          "LOGI": (("pin", "Départ", "Cotonou"), ("pin", "Arrivée", "Parakou"), ("truck", "Poids", "12 kg"))}
AN_TITRE = {"IMMO": "Nouvelles annonces", "AUTO": "Véhicules et services", "HOTL": "Nos hébergements", "VOYG": "Circuits du moment",
            "LOGI": "Nos offres d'envoi"}
MENU = {"FINT": ("Accueil", "Transferts", "Cartes", "Épargne", "Profil"), "BANK": ("Accueil", "Comptes", "Virements", "Crédits", "Profil"),
        "CYBR": ("Vue d'ensemble", "Alertes", "Postes", "Rapports", "Réglages"), "LOGI": ("Tableau de bord", "Colis", "Flotte", "Clients", "Factures"),
        "GAME": ("Accueil", "Tournois", "Classement", "Équipes", "Profil"), "FORM": ("Mes cours", "Catalogue", "Certificats", "Messages", "Profil"),
        "ENER": ("Production", "Batterie", "Historique", "Entretien", "Compte"), "TELC": ("Mon compte", "Consommation", "Factures", "Assistance", "Offres"),
        "INVS": ("Portefeuille", "Marchés", "Versements", "Documents", "Profil"), "COMP": ("Dossiers", "Factures", "Déclarations", "Paie", "Documents"),
        "DATA": ("Vue d'ensemble", "Ventes", "Prévisions", "Agences", "Réglages")}
OPTS = {"COSM": ("Format", ("100 g", "200 g", "500 g")), "BIJX": ("Métal", ("Argent", "Bronze", "Or")), "ENER": ("Puissance", ("1 kW", "2 kW", "3 kW")),
        "PHAR": ("Quantité", ("1 boîte", "2 boîtes", "3 boîtes")), "AUTO": ("Version", ("Essence", "Diesel", "Hybride")),
        "ECOM": ("Pointure", ("40", "42", "44")), "AGRI": ("Sac", ("10 kg", "25 kg", "50 kg")), "DECO": ("Tissu", ("Lin écru", "Coton", "Velours")),
        "ARTI": ("Essence", ("Iroko", "Ébène", "Teck")), "MODE": ("Taille", ("S", "M", "L", "XL")), "WAXA": ("Taille", ("S", "M", "L", "XL")),
        "BIOE": ("Poids", ("2 kg", "5 kg", "10 kg")), "SUPR": ("Quantité", ("1 sac", "2 sacs", "5 sacs"))}
SV_IC = {"BTPC": ("home", "tool", "truck", "grid"), "SERV": ("home", "tool", "sun", "check"), "LOGI": ("truck", "send", "globe", "grid"),
         "ENER": ("sun", "home", "leaf", "tool"), "AGRI": ("leaf", "sun", "user", "truck"), "CYBR": ("search", "shield", "grid", "user"),
         "COMP": ("doc", "chart", "user", "check"), "CONS": ("chart", "doc", "user", "check"), "ENFA": ("heart", "user", "sun", "clock"),
         "AUTO": ("truck", "tool", "search", "cal"), "CLIN": ("user", "heart", "search", "doc"), "PHAR": ("check", "heart", "shield", "user"),
         "DENT": ("search", "check", "sun", "user"), "SPAA": ("leaf", "heart", "sun", "user"), "UNIV": ("doc", "chart", "user", "globe"),
         "ECOL": ("doc", "user", "heart", "sun")}


# ---- dictionnaires de vocabulaire par famille de métiers
FAM = {}
for f, codes in {"tech": "SAAS FINT CYBR AGWB DATA GAME TELC", "fin": "BANK ASSU COMP JURI CONS IMMO INVS",
                 "sante": "CLIN PHAR DENT PSYC SPAA FITN NUTR", "edu": "ECOL FORM ENFA UNIV COAC LANG",
                 "food": "REST FAST CAFE PATI TRAI BARL BIOE", "style": "MODE WAXA COSM COIF BIJX ONGL DECO",
                 "batir": "ARCH BTPC ARTI LOGI AUTO ENER AGRI", "loisir": "HOTL VOYG EVNT MUSI PHOT SPRT ARTS",
                 "commerce": "ECOM SUPR SERV", "cite": "ONGA RELI MEDI PUBL"}.items():
    for c in codes.split():
        FAM[c] = f

PF = {  # portfolio : menu, surtitre du bloc mis en avant, lien
    "food": (("La carte", "Le lieu", "Événements", "Contact"), "Spécialité", "Voir la carte"),
    "style": (("Collections", "Créations", "Atelier", "Contact"), "Création", "Découvrir"),
    "HOTL": (("Chambres", "Restaurant", "Réserver", "Contact"), "Chambre", "Réserver"),
    "VOYG": (("Circuits", "Destinations", "Conseils", "Contact"), "Circuit", "Voir le circuit"),
    "EVNT": (("Réalisations", "Prestations", "Galerie", "Contact"), "Réalisation", "Voir la galerie"),
    "MUSI": (("Musique", "Concerts", "Vidéos", "Contact"), "En écoute", "Écouter"),
    "PHOT": (("Portfolio", "Prestations", "Tarifs", "Contact"), "Prestation", "Voir les tarifs"),
    "ARTS": (("Expositions", "Artistes", "Agenda", "Contact"), "Exposition", "Voir l’expo"),
    "MEDI": (("Émissions", "Podcasts", "Vidéos", "Contact"), "Émission", "Écouter"),
    "IMMO": (("Acheter", "Louer", "Estimer", "Contact"), "À la une", "Voir le bien"),
    "COIF": (("Prestations", "Galerie", "Tarifs", "Contact"), "Prestation", "Réserver"),
    "ONGL": (("Prestations", "Galerie", "Tarifs", "Contact"), "Prestation", "Réserver"),
    "AGWB": (("Réalisations", "Expertises", "Studio", "Contact"), "Projet", "Voir le projet"),
}
PF_DEF = (("Réalisations", "Atelier", "Démarche", "Contact"), "Projet", "Découvrir")

APP_NAV = {"food": ("Le menu", "Livraison", "Promos", "Aide"), "commerce": ("Catalogue", "Livraison", "Promos", "Aide"),
           "SERV": ("Services", "Tarifs", "Zones", "Aide"), "cite": ("À la une", "Rubriques", "Abonnement", "Aide"),
           "LOGI": ("Envoyer", "Suivre", "Tarifs", "Aide"), "ENER": ("Kits", "Suivi", "Entretien", "Aide"),
           "sante": ("Programmes", "Coachs", "Tarifs", "Aide"), "edu": ("Cours", "Planning", "Tarifs", "Aide"),
           "loisir": ("Agenda", "Billets", "Galerie", "Aide")}

# tarifs : 2 avantages de chaque offre (en plus de son détail)
PERKS = {
    "tech": (("Sans engagement", "Paiement Mobile Money"), ("Assistance 7 j/7", "Mises à jour incluses"), ("Conseiller dédié", "Formation de l’équipe")),
    "fin": (("Sans engagement", "Souscription en ligne"), ("Conseiller attitré", "Suivi dans l’appli"), ("Conseiller attitré", "Plafonds relevés")),
    "sante": (("Sans engagement", "Accès 7 j/7"), ("Bilan offert", "Suivi personnalisé"), ("Coach dédié", "Programme sur mesure")),
    "edu": (("Support de cours inclus", "Paiement en 3 fois"), ("Petits groupes", "Certificat à la fin"), ("Suivi individuel", "Accès aux ressources à vie")),
    "loisir": (("Réservation en ligne", "Paiement Mobile Money"), ("Accès prioritaire", "Encadrement professionnel"), ("Accompagnement dédié", "Formule sur mesure")),
    "commerce": (("Devis gratuit", "Paiement à la fin"), ("Intervention sous 24 h", "Matériel fourni"), ("Garantie 6 mois", "Suivi après intervention")),
}
PERKS_DEF = (("Sans engagement", "Paiement Mobile Money"), ("Conseil inclus", "Suivi personnalisé"), ("Interlocuteur dédié", "Formule sur mesure"))
GRATUIT = ("Sans engagement", "Sans carte bancaire")  # une offre gratuite n'a ni paiement en 3 fois ni support de cours

RESA2 = {"FAST": (("truck", "Livraison"), ("pin", "Haie Vive"), ("clock", "Dans 30 min")),
         "CAFE": (("cup", "Sur place"), ("user", "2 personnes"), ("clock", "08:30")),
         "PATI": (("bag", "Retrait en boutique"), ("cal", "Sam. 10 janv."), ("cake", "8 parts")),
         "TRAI": (("cal", "Sam. 17 janv."), ("users", "120 invités"), ("pin", "Cotonou")),
         "BARL": (("cal", "Sam. 10 janv."), ("users", "4 personnes"), ("clock", "21:00"))}

TEMOIN = {"ECOL": "maman d’élève", "ENFA": "maman de Léa", "UNIV": "étudiante", "FORM": "apprenante", "LANG": "élève",
          "CLIN": "patiente", "DENT": "patiente", "PSYC": "patiente", "NUTR": "patiente", "SPAA": "cliente", "COAC": "cliente",
          "JURI": "cliente", "PHOT": "mariée", "MUSI": "auditrice", "ARCH": "cliente", "COSM": "cliente", "COIF": "cliente", "ONGL": "cliente"}

ACHAT = {"AUTO": ("cal", "Réserver un essai"), "ENER": ("doc", "Demander un devis"), "ARTI": ("cart", "Commander"),
         "AGRI": ("cart", "Commander"), "PHAR": ("cart", "Ajouter au panier")}
PRODUIT_PHOTO = {"ARTI": "ARTI"}  # la photo qui montre l'article vendu (ARTI = les masques, pas l'atelier)
PHOTO_PRODUIT = {"MODE", "WAXA", "BIJX", "COSM", "DECO", "ARTI", "AUTO", "BIOE", "ENER"}  # la photo du métier montre bien l'article


def nav_std(m, c1, liens=("Accueil", "Services", "À propos", "Contact")):
    lk = "".join(f"<span>{e(x)}</span>" for x in liens)
    return f'<nav><b class="logo">{e(m)}</b><span class="lk">{lk}</span><span class="nb">{e(c1)}</span></nav>'


def nav_shop(m, rayons):
    lk = "".join(f"<span>{e(x)}</span>" for x in rayons)
    return (f'<nav class="nshop"><b class="logo">{e(m)}</b><span class="lk">{lk}</span>'
            f'<span class="ics">{ic("search")}{ic("user")}<span class="cart">{ic("cart")}<i>2</i></span></span></nav>')


def sans_br(t):
    return t.replace("<br>", " ")


def apos(x):
    return x.replace("'", "’")


def prix(v):
    """« 24 900 F / mois » -> (« 24 900 F », « / mois »)."""
    if " / " in v:
        a, b = v.split(" / ", 1)
        return a, "/ " + b
    return v, ""


# ------------------------------------------------------------------ les mises en page
def boutique(p, cp):
    m, t, s, c1, c2 = cp
    code = p["code_secteur"]
    it = ITEMS[code]
    ann = ANNONCE.get(code, "Livraison en 24 h · Paiement Mobile Money à la livraison")
    promo = (f'<section class="promo al"><div class="tx"><span class="kk">{e(c2)}</span><h1>{t}</h1>'
             f'<span class="ab1">{e(c1)}{K.AR}</span></div>{visuel(p, 0, 520, 250, cls="vz im")}</section>')
    cards = "".join(
        f'<div class="pc">{tuile(p, j, 258, 196, extra=(f"<span class=bdg>Nouveau</span>" if j == 0 else ""))}'
        f'<b>{e(apos(n))}</b><small>{e(d)}</small><div class="pr"><span>{e(v)}</span><i class="add">{ic("plus")}</i></div></div>'
        for j, (n, d, v) in enumerate(it))
    return ("q-boutique", f'<div class="ann">{e(ann)}</div>{nav_shop(m, RAYONS.get(code, ("Nouveautés", "Collections", "Promotions", "Contact")))}'
                          f'{promo}<div class="shd"><b>Les plus demandés</b><span>Tout voir{K.AR}</span></div><section class="g4">{cards}</section>')


def carte(p, cp):
    m, t, s, c1, c2 = cp
    code = p["code_secteur"]
    it = ITEMS[code]
    tabs = "".join(f'<span class="{"on" if j == 0 else ""}">{e(x)}</span>' for j, x in enumerate(("Tout",) + TABS.get(code, ("Populaire", "Nouveau"))))
    lignes = "".join(f'<div class="li"><div class="l1"><b>{e(apos(n))}</b><i></i><span>{e(v)}</span></div><small>{e(d)}</small></div>'
                     for n, d, v in it)
    rs = RESA2.get(code) or RESA.get(code) or RESA["food" if code in ("REST",) else "soin"]
    resa = "".join(f'<span class="f">{ic(i)}{e(x)}</span>' for i, x in rs)
    body = (f'<section class="ct al">{visuel(p, 0, 430, 598, cls="vz bigz")}<div class="cold"><span class="kk">{e(CARTE_KK.get(code, "La carte"))}</span>'
            f'<h1>{t}</h1><div class="tabs">{tabs}</div><div class="lis">{lignes}</div>'
            f'<div class="resa cdd">{resa}<span class="ab1">{e(c1)}</span></div></div></section>')
    return "q-carte", nav_std(m, c2, ("Accueil", "La carte", "Galerie", "Contact")) + body


def _barres(p, w, h, n=12):
    import random
    rnd = random.Random(p["id"])
    v, vals = .42, []
    for i in range(n):
        v = min(.86, max(.28, v + rnd.uniform(-.16, .2)))
        vals.append(v)
    vals[-3] = .96
    bw = w / n * .56
    out = []
    for i, v in enumerate(vals):
        x = i * w / n + (w / n - bw) / 2
        bh = v * (h - 20)
        col = "var(--aacc)" if i == n - 3 else "var(--abtn)"
        op = "1" if i >= n - 4 else ".45"
        out.append(f'<rect x="{x:.0f}" y="{h - bh:.0f}" width="{bw:.0f}" height="{bh:.0f}" rx="5" fill="{col}" opacity="{op}"/>')
    grid = "".join(f'<line x1="0" x2="{w}" y1="{h * k:.0f}" y2="{h * k:.0f}" stroke="currentColor" stroke-opacity=".1"/>' for k in (.25, .5, .75))
    return f'<svg viewBox="0 0 {w} {h}" style="width:{w}px;height:{h}px">{grid}{"".join(out)}</svg>'


def periode(titre):
    t = titre.lower()
    if "6 mois" in t:
        return "6 derniers mois"
    if "jour" in t:
        return "14 derniers jours"
    if "mois" in t:
        return "Ce mois-ci"
    if "année" in t or "an " in t:
        return "12 mois"
    return "12 semaines"


def tableau(p, cp):
    m, t, s, c1, c2 = cp
    code = p["code_secteur"]
    kpis, titre, rows = DASH[code]
    menu = MENU.get(code, ("Tableau de bord", "Ventes", "Clients", "Rapports", "Réglages"))
    icons = ("grid", "chart", "user", "doc", "bell")
    sb = "".join(f'<span class="{"on" if j == 0 else ""}">{ic(icons[j])}{e(x)}</span>' for j, x in enumerate(menu))
    kp = "".join(f'<div class="kp cdd"><small>{e(a)}</small><b>{e(b)}</b><i>{e(c)}</i></div>' for a, b, c in kpis)
    lignes = list(rows) + [(f"{ITEMS[code][3][0]}", "Hier · 17:40", "Nouveau")]
    rw = "".join(f'<div class="rw"><span class="dot">{ic(IC_ITEMS[code][j % 4])}</span><div><b>{e(apos(a))}</b><small>{e(b)}</small></div><em>{e(c)}</em></div>'
                 for j, (a, b, c) in enumerate(lignes))
    leg = (f'<span class="lg"><i style="background:var(--abtn)"></i>Réalisé</span>'
           f'<span class="lg"><i style="background:var(--aacc)"></i>Record</span>')
    body = (f'<aside class="sb"><b class="logo">{e(m)}</b><div class="mn">{sb}</div><div class="hp">{ic("phone")}<span>Assistance<br>7 j/7</span></div></aside>'
            f'<main class="al"><div class="tpz"><div><small>Jeudi 18 décembre</small><h1>Bonjour, Afi</h1></div>'
            f'<span class="srch">{ic("search")}Rechercher</span><span class="avz">AK</span></div>'
            f'<div class="kps">{kp}</div><div class="row2"><div class="ch cdd"><div class="hdr"><b>{e(titre)}</b><span>{e(periode(titre))}</span></div>'
            f'{_barres(p, 470, 300)}<div class="lgs">{leg}</div></div><div class="ls cdd"><div class="hdr"><b>Activité récente</b><span>Tout voir</span></div>{rw}</div></div></main>')
    return "q-tableau", body


def rdv(p, cp):
    m, t, s, c1, c2 = cp
    it = ITEMS[p["code_secteur"]]
    opts = "".join(f'<div class="op{" on" if j == 0 else ""}"><i></i><div><b>{e(apos(n))}</b><small>{e(d)}</small></div><span>{e(v)}</span></div>'
                   for j, (n, d, v) in enumerate(it[:3]))
    jours = "".join(f"<span>{x}</span>" for x in "LMMJVSD")
    cells = '<span class="x"></span>' * 4  # janvier 2027 commence un vendredi (L, M, M, J vides)
    for d in range(1, 32):
        wd = (d + 3) % 7  # 0 = lundi
        cl = "off" if d < 5 or wd == 6 else "on" if d == 9 else ""
        cells += f'<span class="{cl}">{d}</span>'
    slots = "".join(f'<span class="{"on" if x == "10:30" else ""}">{x}</span>' for x in ("09:00", "10:30", "11:15", "14:00", "15:30", "17:00"))
    body = (f'<section class="rv"><div class="colg"><span class="kk">{e(p["secteur"])}</span><h1>{t}</h1><p>{e(s)}</p><div class="ops">{opts}</div></div>'
            f'<div class="cold al"><div class="bk cdd"><div class="hdr"><b>Choisir une date</b><span>{ic("chevl")}Janvier 2027{ic("chev")}</span></div>'
            f'<div class="wk">{jours}</div><div class="days">{cells}</div><b class="sl">Samedi 9 janvier</b><div class="slots">{slots}</div>'
            f'<span class="ab1 full">{e(c1)}{K.AR}</span></div></div></section>')
    return "q-rdv", nav_std(m, c2) + body


def annonces(p, cp):
    m, t, s, c1, c2 = cp
    code = p["code_secteur"]
    it = ITEMS[code]
    champs = "".join(f'<div class="fd">{ic(i)}<div><small>{e(a)}</small><b>{e(apos(b))}</b></div></div>' for i, a, b in SEARCH[code])
    bdg = ["Nouveau", "Coup de cœur", ""]
    cards = "".join(
        f'<div class="lc cdd">{visuel(p, j, 333, 150, extra=(f"<span class=bdg>{bdg[j]}</span>" if bdg[j] else ""))}<div class="inz">'
        f'<b class="pz">{e(v)}</b><b>{e(apos(n))}</b><small>{ic("pin")}{e(d)}</small></div></div>' for j, (n, d, v) in enumerate(it[:3]))
    body = (f'<section class="anh"><h1>{t}</h1><p>{e(s)}</p>{visuel(p, 3, 400, 236, cls="vz anv")}</section>'
            f'<div class="sbar cdd">{champs}<span class="ab1">{ic("search")}Rechercher</span></div>'
            f'<section class="anl al"><div class="shd"><b>{e(AN_TITRE.get(code, "Nos offres"))}</b><span>Voir tout{K.AR}</span></div>'
            f'<div class="g3">{cards}</div></section>')
    return "q-annonces", nav_std(m, c1) + body


def magazine(p, cp):
    m, t, s, c1, c2 = cp
    code = p["code_secteur"]
    nom, arts = TITRES[code]
    rub = "".join(f"<span>{e(r)}</span>" for r in [a[0] for a in arts] + ["Vidéos", "Agenda"])
    (r0, t0), (r1, t1), (r2, t2) = [(a, apos(b)) for a, b in arts]
    side = "".join(f'<div class="st2">{visuel(p, j + 1, 150, 104)}<div><span class="kk">{e(r)}</span><h3>{e(tt)}</h3></div></div>'
                   for j, (r, tt) in enumerate([(r1, t1), (r2, t2)]))
    body = (f'<div class="mtop"><span>Jeudi 18 décembre 2026</span><span>{e(nom)}</span><span class="subz">S’abonner</span></div>'
            f'<div class="mast"><b class="logo">{e(m)}</b></div><div class="rub">{rub}</div>'
            f'<section class="mg al"><div class="leadz">{visuel(p, 0, 640, 290)}<span class="kk">{e(r0)}</span><h2>{e(t0)}</h2><p>{e(s)}</p></div>'
            f'<div class="sd">{side}<div class="nl"><b>La lettre du dimanche</b><small>Le meilleur de la semaine, en 5 minutes.</small>'
            f'<div class="inz"><span>Votre adresse e-mail</span><i>S’abonner</i></div></div></div></section>')
    return "q-magazine", body


def portfolio(p, cp):
    m, t, s, c1, c2 = cp
    code = p["code_secteur"]
    it = ITEMS[code]
    liens, kk, lien = PF.get(code) or PF.get(FAM[code]) or PF_DEF
    cap = lambda txt: f'<span class="cap"><b>{e(txt)}</b></span>'
    body = (f'<section class="pfh"><h1>{t}</h1><div><p>{e(s)}</p><span class="b2">{e(c2)}{K.AR}</span></div></section>'
            f'<section class="pfg">{visuel(p, 0, 420, 446, cls="vz pa", extra=cap(m))}'
            f'{visuel(p, 1, 322, 215, cls="vz")}'
            f'<div class="blkz s"><span class="kk">{e(kk)}</span><b>{e(apos(it[0][0]))}</b><small>{e(it[0][1])}</small><span class="lk2">{e(lien)}{K.AR}</span></div>'
            f'{visuel(p, 2, 322, 215, cls="vz")}{visuel(p, 3, 322, 215, cls="vz")}</section>')
    return "q-portfolio", nav_std(m, c1, liens) + body


def tarifs(p, cp):
    m, t, s, c1, c2 = cp
    code = p["code_secteur"]
    it = ITEMS[code][:3]
    perks = PERKS.get(FAM[code], PERKS_DEF)
    abo = sum("/ mois" in v for n, d, v in it) >= 2
    cards = ""
    for j, (n, d, v) in enumerate(it):
        a, b = prix(v)
        prev = apos(it[j - 1][0]) if j else ""
        pk = GRATUIT if any(w in v.lower() for w in ("offert", "gratuit")) else perks[j]
        feats = "".join(f"<span>{ic('check')}{e(x.format(prev=prev))}</span>" for x in (d,) + pk)
        top = '<em class="pop">Le plus choisi</em>' if j == 1 else ""
        btn = f'<span class="{"ab1" if j == 1 else "ab2"} full">{e(c1)}</span>'
        cards += (f'<div class="tc{" mid" if j == 1 else " cdd"}">{top}<b class="nm">{e(apos(n))}</b>'
                  f'<div class="pz"><b>{e(a)}</b><small>{e(b)}</small></div><div class="ftz">{feats}</div>{btn}</div>')
    tg = '<div class="tg"><span class="on">Mensuel</span><span>Annuel <i>−15 %</i></span></div>' if abo else \
        f'<p class="tgp">{e(s)}</p>'
    body = (f'<section class="tfh"><span class="kk">Nos offres</span><h1>{sans_br(t)}</h1>{tg}</section>'
            f'<div class="tfz al"></div><section class="tfc">{cards}</section>')
    return "q-tarifs", nav_std(m, c2, ("Accueil", "Offres", "Questions", "Contact")) + body


# événement : ce qu'on demande au visiteur dépend de l'événement (un mariage n'a pas de billets, une église est ouverte à tous)
EVT_TYPE = {"BARL": "billet", "GAME": "billet", "MUSI": "billet", "SPRT": "billet", "TRAI": "billet",
            "ARTS": "libre", "ECOL": "libre", "ENFA": "libre", "FITN": "libre", "RELI": "libre", "UNIV": "libre",
            "EVNT": "invitation", "REST": "resa", "VOYG": "resa", "MEDI": "direct", "FORM": "enligne"}
EVT_MODE = {  # menu (4e entrée), bouton, phrase, encadré (titre, sous-titre ; {d} = date limite)
    "billet": ("Billets", "Acheter un billet", "Billets en vente en ligne et à l’entrée.", ("Places limitées", "Prévente jusqu’au {d}")),
    "inscription": ("Inscription", "Je m’inscris", "Inscription gratuite, places limitées.", ("Places limitées", "Inscription conseillée avant le {d}")),
    "enligne": ("Inscription", "Je m’inscris", "En ligne : le lien vous est envoyé après l’inscription.", ("Places limitées", "Inscription conseillée avant le {d}")),
    "libre": ("Accès", "Je viens", "Entrée libre, ouvert à tous.", ("Entrée libre", "Ouvert à tous, sans inscription")),
    "invitation": ("Réponse", "Confirmer ma présence", "Merci de nous confirmer votre présence.", ("Réponse souhaitée", "Avant le {d}, par message ou ici")),
    "resa": ("Réserver", "Réserver", "Sur réservation uniquement.", ("Places limitées", "Réservation conseillée avant le {d}")),
    "direct": ("Replay", "Suivre le direct", "En direct sur notre site et nos réseaux.", ("Gratuit", "Posez vos questions pendant le direct")),
}
EVT_CTA = {"RELI": "Nous rejoindre", "ENFA": "Je participe", "ECOL": "Visiter l’école", "UNIV": "Voir le programme", "LANG": "Je m’inscris"}


def evenement(p, cp):
    m, t, s, c1, c2 = cp
    code = p["code_secteur"]
    titre, (jj, mm), lieu, prog = EVT[code]
    nav4, cta, phrase, (b1, b2) = EVT_MODE[EVT_TYPE.get(code, "inscription")]
    cta = EVT_CTA.get(code, cta)
    lim = f"{int(jj) - 3 if int(jj) > 3 else 1} {mm.lower()}"
    cd = "".join(f'<div><b>{a}</b><small>{b}</small></div>' for a, b in (("12", "jours"), ("08", "heures"), ("45", "minutes"), ("20", "secondes")))
    pr = "".join(f'<div class="pg"><b>{e(h)}</b><span>{e(apos(x))}</span></div>' for h, x in prog)
    desc = f"Rendez-vous le {int(jj)} {mm.lower()} — {lieu}. {phrase}"
    nav = ("Accueil", "Programme", "Intervenant" if EVT_TYPE.get(code) in ("enligne", "direct") else "Lieu", nav4)
    body = (f'<section class="ev"><div class="colg"><div class="hd"><div class="dte"><b>{jj}</b><small>{mm}</small></div>'
            f'<div><span class="kk">{e(m)} présente</span><span class="lieu">{ic("pin")}{e(lieu)}</span></div></div>'
            f'<h1>{e(apos(titre))}</h1><p>{e(desc)}</p><div class="cdn">{cd}</div>'
            f'<div class="bt"><span class="b1">{e(cta)}{K.AR}</span><span class="b2">Ajouter à mon agenda</span></div></div>'
            f'<div class="cold al"><b class="tt">Programme</b><div class="pgs">{pr}</div>'
            f'<div class="pl">{ic("user")}<span><b>{e(b1)}</b><small>{e(b2.format(d=lim))}</small></span></div></div></section>')
    return "q-evenement", nav_std(m, cta, nav) + body


def appli(p, cp):
    m, t, s, c1, c2 = cp
    code = p["code_secteur"]
    it = ITEMS[code]
    if code in DASH:
        k0, v0, d0 = DASH[code][0][0]
        rows = DASH[code][2]
    else:
        k0, v0, d0 = it[0][0], it[0][2], it[0][1]
        rows = [(n, d, v) for n, d, v in it[1:]]
    rw = "".join(f'<div class="rw"><i>{ic(IC_ITEMS[code][(j + 1) % 4])}</i><div><b>{e(apos(a))}</b><small>{e(b)}</small></div></div>' for j, (a, b, c) in enumerate(rows[:3]))
    tiles = "".join(f'<div class="tl">{visuel(p, j, 188, 64, cls="vz") if sources(p) else tuile(p, j, 188, 64)}'
                    f'<div><b>{e(apos(n))}</b><small>{e(v)}</small></div></div>' for j, (n, d, v) in enumerate(it[:3]))
    badges = (f'<span class="bdg2">{ic("play")}<span><small>Disponible sur</small><b>Google Play</b></span></span>'
              f'<span class="bdg2"><svg class="ic" viewBox="0 0 24 24"><path d="M16.4 12.6c0-2.3 1.9-3.4 2-3.5-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.1-2.8.9-3.5.9-.7 0-1.9-.9-3.1-.8-1.6 0-3 .9-3.8 2.3-1.6 2.8-.4 7 1.2 9.2.8 1.1 1.7 2.3 2.9 2.3 1.2-.1 1.6-.8 3-.8s1.8.8 3.1.7c1.3 0 2.1-1.1 2.8-2.2.9-1.3 1.3-2.5 1.3-2.6-.1 0-2.5-1-2.5-3.7zM14.2 5.8c.6-.8 1.1-1.8 1-2.9-.9 0-2.1.6-2.7 1.4-.6.7-1.1 1.8-1 2.8 1 .1 2.1-.5 2.7-1.3z" fill="currentColor"/></svg>'
              f'<span><small>Télécharger dans</small><b>l’App Store</b></span></span>')
    nav = APP_NAV.get(code) or APP_NAV.get(FAM[code]) or ("Fonctionnalités", "Tarifs", "Sécurité", "Aide")
    body = (f'<section class="apl"><span class="kk">L’application {e(m)}</span><h1>{t}</h1><p>{e(s)}</p><div class="bdgs">{badges}</div>'
            f'<div class="rt">{etoiles()}<span><b>4,8</b> · 12 000 avis</span></div></section>'
            f'<div class="apz"><div class="phn ph1"><div class="scr"><small class="hi">Bonjour, Afi</small><div class="heroz"><small>{e(k0)}</small>'
            f'<b{" class=lg" if len(v0) > 10 else ""}>{e(v0)}</b><span>{e(d0)}</span></div>{rw}<div class="tbz">{ic("home")}{ic("grid")}{ic("bell")}{ic("user")}</div></div></div>'
            f'<div class="phn ph2"><div class="scr"><b class="h2">Pour vous</b><div class="tls">{tiles}</div></div></div></div>')
    return "q-appli", nav_std(m, c1, nav) + body


def institution(p, cp):
    m, t, s, c1, c2 = cp
    code = p["code_secteur"]
    it = ITEMS[code]
    ics = IC_ITEMS[code]
    tiles = "".join(f'<div class="qa cdd"><i class="ci">{ic(ics[j])}</i><b>{e(apos(n))}</b><small>{e(d)}</small><span class="go">{ic("chev")}</span></div>'
                    for j, (n, d, v) in enumerate(it))
    body = (f'<div class="ut"><span>{ic("phone")}Numéro vert : 80 00 11 22</span><span>Lun.–ven. de 8 h à 17 h</span><span class="lgz">FR · EN</span></div>'
            f'{nav_std(m, c1, ("Accueil", "Démarches", "Actualités", "Contact"))}'
            f'<section class="ih"><div><h1>{t}</h1><p>{e(s)}</p><div class="srch2">{ic("search")}<span>Que cherchez-vous ?</span><i>Rechercher</i></div></div>'
            f'{visuel(p, 0, 470, 270)}</section>'
            f'<section class="iq al"><div class="shd"><b>Accès rapide</b><span>Toutes les démarches{K.AR}</span></div><div class="g4">{tiles}</div></section>')
    return "q-institution", body


def landing(p, cp):
    m, t, s, c1, c2 = cp
    code = p["code_secteur"]
    stats = "".join(f'<div><b>{e(a)}</b><small>{e(b)}</small></div>' for a, b in PREUVES[code][0])
    qui = TEMOIN.get(code, "cliente")
    body = (f'<section class="ld"><div class="colg"><span class="kk">{e(p["secteur"])}</span><h1>{t}</h1><p>{e(s)}</p>'
            f'<div class="bt"><span class="b1">{e(c1)}{K.AR}</span><span class="b2">{e(c2)}</span></div><div class="sts">{stats}</div></div>'
            f'<div class="cold"><i class="disc"></i>{visuel(p, 0, 430, 430, cls="vz rond", ay=.3)}'
            f'<div class="qt cdd">{etoiles()}<span>« Clair, humain et efficace. Je recommande les yeux fermés. »</span><small>Aïcha K. · {e(qui)}</small></div></div></section>')
    return "q-landing", nav_std(m, c1, ("Accueil", "Approche", "Témoignages", "Contact")) + body


def services(p, cp):
    m, t, s, c1, c2 = cp
    code = p["code_secteur"]
    it = ITEMS[code]
    ics = IC_ITEMS[code]
    cards = "".join(f'<div class="sv cdd"><i class="ci">{ic(ics[j])}</i><b>{e(apos(n))}</b><small>{e(d)}</small>'
                    f'<div class="ftz"><span>{e(v)}</span>{ic("chev")}</div></div>' for j, (n, d, v) in enumerate(it))
    body = (f'<section class="svh"><div><span class="kk">{e(p["secteur"])}</span><h1>{t}</h1><p>{e(s)}</p>'
            f'<div class="bt"><span class="b1">{e(c1)}{K.AR}</span><span class="b2">{e(c2)}</span></div></div>{visuel(p, 0, 470, 290)}</section>'
            f'<section class="svc al"><div class="g4">{cards}</div></section>')
    return "q-services", nav_std(m, c1) + body


def produit(p, cp):
    m, t, s, c1, c2 = cp
    code = p["code_secteur"]
    n, d, v = ITEMS[code][0]
    lab, opts = OPTS.get(code, ("Format", ("Standard", "Grand", "Coffret")))
    ch = "".join(f'<span class="{"on" if j == 0 else ""}">{e(x)}</span>' for j, x in enumerate(opts))
    src = sources(p)
    if code in PHOTO_PRODUIT and src:
        k = PRODUIT_PHOTO.get(code) if PRODUIT_PHOTO.get(code) in src else src[0]
        main = f'<div class="vz main" style="width:520px;height:470px;{K.fond(k, 520, 470, ay=.4)}"></div>'
        thumbs = "".join(f'<div class="vz th{" on" if j == 0 else ""}" style="width:92px;height:72px;{K.fond(k, 92, 72, ax=ax, ay=.45, z=z, zmax=z)}"></div>'
                         for j, (ax, z) in enumerate(((.5, 1), (.3, 1.6), (.7, 1.6))))
        ths = f'<div class="ths">{thumbs}</div>'
    else:
        def pk(fond, z=1):
            return (f'<div class="pk" style="width:520px;height:470px;background:color-mix(in oklab, {fond} 20%, #FFFFFF)">'
                    f'<div class="bx2"></div><div class="bx"><small>{e(m)}</small><b>{e(apos(n))}</b><i></i>'
                    f'<span>{ic(IC_ITEMS[code][0])}</span></div><div class="omb"></div></div>')
        main = f'<div class="vz main" style="width:520px;height:470px;overflow:hidden">{pk("var(--sec)")}</div>'
        ths = '<div class="ths">' + "".join(
            f'<div class="vz th{" on" if j == 0 else ""}" style="width:92px;height:72px;overflow:hidden"><div style="zoom:.177;margin-top:-30px">{pk(f)}</div></div>'
            for j, f in enumerate(("var(--sec)", "var(--acc)", "var(--btn)"))) + '</div>'

    ico, achat = ACHAT.get(code, ("cart", "Ajouter au panier"))
    qty = "" if code == "AUTO" else f'<span class="qty">{ic("minus")}<b>1</b>{ic("plus")}</span>'
    rs = ((("shield", "Garantie 12 mois"), ("doc", "Carte grise à jour")) if code == "AUTO"
          else (("truck", "Livraison en 24 h"), ("shield", "Paiement à la livraison")))
    body = (f'<section class="pd"><div class="colg al">{main}{ths}</div>'
            f'<div class="cold"><small class="crumb">Accueil / Boutique / {e(apos(n))}</small><h1>{e(apos(n))}</h1>'
            f'<div class="rt">{etoiles()}<span>128 avis</span></div><b class="pz">{e(v)}</b><p>{e(d)}. {e(s)}</p>'
            f'<small class="lb">{e(lab)}</small><div class="chs">{ch}</div>'
            f'<div class="buy">{qty}<span class="ab1">{ic(ico)}{e(achat)}</span></div>'
            f'<div class="rs">' + "".join(f'<span>{ic(i)}{e(x)}</span>' for i, x in rs) + '</div></div></section>')
    return "q-produit", nav_shop(m, RAYONS.get(code, ("Nouveautés", "Boutique", "À propos", "Contact"))) + body


FONCTIONS = {"boutique": boutique, "carte": carte, "tableau": tableau, "rdv": rdv, "annonces": annonces, "magazine": magazine,
             "portfolio": portfolio, "tarifs": tarifs, "evenement": evenement, "appli": appli, "institution": institution,
             "landing": landing, "services": services, "produit": produit}


def dessiner(p, nom):
    cls, body = FONCTIONS[nom](p, K.copy(p))
    return f'<div class="site mq {cls}" style="{K.pal_vars(p)};{zones(p)}">{body}</div>'


# ------------------------------------------------------------------ styles (maquettes dessinées en 1200×760)
CSS = r"""
.site svg.ic { width: 1em; height: 1em; display: inline-block; vertical-align: -.14em; flex: 0 0 auto; }
.mq .al { background: var(--al); color: var(--ali); }
.mq .al p, .mq .al .kk, .mq .al small { color: var(--alm); }
.mq .cdd { background: var(--cd); color: var(--ali); border-radius: 12px;
  box-shadow: 0 0 0 1px color-mix(in oklab, var(--ali) 9%, transparent), 0 16px 32px -24px rgba(20,24,30,.5); }
.mq .cdd small, .mq .cdd p { color: var(--alm); }
.mq .vz { background-repeat: no-repeat; border-radius: 10px; position: relative; overflow: hidden; flex: 0 0 auto; }
.mq .vz.artz svg { width: 100%; height: 100%; }
.mq .tuile { display: flex; align-items: center; justify-content: center; color: color-mix(in oklab, var(--ali) 70%, transparent); }
.mq .tuile .ic { stroke-width: 1.1; }
.mq .ab1 { background: var(--abtn); color: var(--abtnt); padding: 14px 24px; border-radius: 40px; font-weight: 600; font-size: 16px;
  white-space: nowrap; display: inline-flex; align-items: center; justify-content: center; gap: 9px; }
.mq .ab2 { box-shadow: inset 0 0 0 2px currentColor; padding: 12px 24px; border-radius: 40px; font-weight: 600; font-size: 16px;
  white-space: nowrap; display: inline-flex; justify-content: center; }
.mq .full { width: 100%; display: flex; }
.mq .bdg { position: absolute; left: 12px; top: 12px; background: var(--aacc); color: var(--aacct); font-size: 12px; font-weight: 700;
  padding: 5px 11px; border-radius: 20px; letter-spacing: .02em; }
.mq .etl { display: inline-flex; gap: 2px; color: var(--stc); font-size: 15px; }
.mq .cdd .etl, .mq .al .etl { color: var(--stl); }
.mq .shd { display: flex; justify-content: space-between; align-items: baseline; }
.mq .shd b { font-family: var(--fs); font-weight: var(--fsw); letter-spacing: var(--fst); font-size: 24px; }
.mq .shd span { font-size: 15px; font-weight: 600; color: var(--alk); }
.mq h1, .mq h2, .mq h3 { font-family: var(--ft), serif; font-weight: var(--fw); letter-spacing: var(--tr); line-height: 1.04; color: inherit; }
.mq .kk { display: block; }
.mq nav.nshop .lk { justify-content: flex-start; margin-left: 30px; color: var(--ink); opacity: .8; }
.mq .ics { display: flex; gap: 20px; font-size: 23px; align-items: center; }
.mq .cart { position: relative; display: inline-flex; }
.mq .cart i { position: absolute; right: -9px; top: -7px; background: var(--acc); color: var(--acct); font-size: 11px; font-weight: 700; font-style: normal;
  width: 18px; height: 18px; border-radius: 50%; display: flex; align-items: center; justify-content: center; }

/* boutique */
.q-boutique .ann { height: 38px; background: var(--sec); color: var(--sect); font-size: 13px; font-weight: 600; letter-spacing: .03em;
  display: flex; align-items: center; justify-content: center; }
.q-boutique nav { padding-top: 0; height: 76px; }
.q-boutique .promo { margin: 0 52px; height: 250px; border-radius: 14px; display: flex; overflow: hidden; }
.q-boutique .promo .tx { flex: 1; padding: 32px 38px; display: flex; flex-direction: column; align-items: flex-start; }
.q-boutique .promo h1 { font-size: 38px; margin: 10px 0 22px; }
.q-boutique .promo .im { border-radius: 0; }
.q-boutique .shd { margin: 24px 52px 14px; }
.q-boutique .g4 { display: grid; grid-template-columns: repeat(4, 258px); gap: 21px; padding: 0 52px; }
.q-boutique .pc { display: flex; flex-direction: column; }
.q-boutique .pc b { font-size: 16px; font-weight: 600; margin-top: 12px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.q-boutique .pc small { font-size: 13px; color: var(--mut); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.q-boutique .pr { display: flex; justify-content: space-between; align-items: center; margin-top: 6px; }
.q-boutique .pr span { font-family: var(--fs); font-weight: var(--fsw); letter-spacing: var(--fst); font-size: 19px; }
.q-boutique .add { width: 32px; height: 32px; border-radius: 50%; background: var(--btn); color: var(--btnt); display: flex; align-items: center;
  justify-content: center; font-size: 17px; }

/* carte */
.q-carte .ct { position: absolute; left: 0; right: 0; top: 86px; bottom: 0; display: grid; grid-template-columns: 430px 1fr; gap: 50px; padding: 26px 52px 50px; }
.q-carte .cold { display: flex; flex-direction: column; min-width: 0; }
.q-carte h1 { font-size: 40px; margin: 8px 0 16px; }
.q-carte .tabs { display: flex; gap: 26px; font-size: 15px; font-weight: 600; border-bottom: 1px solid color-mix(in oklab, var(--ali) 14%, transparent); }
.q-carte .tabs span { padding-bottom: 10px; color: var(--alm); }
.q-carte .tabs .on { color: var(--ali); box-shadow: inset 0 -3px 0 var(--aacc); }
.q-carte .lis { display: flex; flex-direction: column; gap: 15px; margin: 18px 0 20px; }
.q-carte .l1 { display: flex; align-items: baseline; gap: 10px; }
.q-carte .l1 b { font-size: 18px; font-weight: 600; white-space: nowrap; }
.q-carte .l1 i { flex: 1; border-bottom: 2px dotted color-mix(in oklab, var(--ali) 28%, transparent); transform: translateY(-4px); }
.q-carte .l1 span { font-family: var(--fs); font-weight: var(--fsw); font-size: 19px; white-space: nowrap; color: var(--alk); }
.q-carte .li small { font-size: 14px; }
.q-carte .resa { margin-top: auto; display: flex; align-items: center; gap: 16px; padding: 12px 12px 12px 18px; font-size: 14px; font-weight: 600; }
.q-carte .resa .f { display: flex; gap: 8px; align-items: center; white-space: nowrap; }
.q-carte .resa .f .ic { color: var(--alm); font-size: 18px; }
.q-carte .resa .ab1 { margin-left: auto; padding: 12px 16px; font-size: 14px; white-space: nowrap; }

/* tableau de bord */
.q-tableau .sb { position: absolute; left: 0; top: 0; bottom: 0; width: 230px; background: var(--sec); color: var(--sect); padding: 34px 20px;
  display: flex; flex-direction: column; gap: 34px; }
.q-tableau .sb .logo { font-size: 24px; padding-left: 10px; }
.q-tableau .mn { display: flex; flex-direction: column; gap: 6px; font-size: 15px; }
.q-tableau .mn span { display: flex; gap: 12px; align-items: center; padding: 11px 12px; border-radius: 9px; opacity: .82; white-space: nowrap; }
.q-tableau .mn .ic { font-size: 19px; }
.q-tableau .mn .on { background: color-mix(in oklab, var(--sect) 16%, transparent); opacity: 1; font-weight: 600; }
.q-tableau .hp { margin-top: auto; display: flex; gap: 12px; align-items: center; font-size: 14px; line-height: 1.3; padding: 14px;
  border-radius: 10px; box-shadow: inset 0 0 0 1px color-mix(in oklab, var(--sect) 30%, transparent); }
.q-tableau .hp .ic { font-size: 22px; }
.q-tableau main { position: absolute; left: 230px; right: 0; top: 0; bottom: 0; padding: 32px 38px; display: flex; flex-direction: column; gap: 22px; }
.q-tableau .tpz { display: flex; align-items: center; gap: 18px; }
.q-tableau .tpz > div { flex: 1; }
.q-tableau .tpz small { font-size: 14px; }
.q-tableau .tpz h1 { font-size: 34px; margin-top: 2px; }
.q-tableau .srch { display: flex; gap: 10px; align-items: center; background: var(--cd); color: var(--alm); padding: 12px 18px; border-radius: 30px; width: 250px;
  font-size: 15px; box-shadow: 0 0 0 1px color-mix(in oklab, var(--ali) 10%, transparent); }
.q-tableau .avz { width: 46px; height: 46px; border-radius: 50%; background: var(--aacc); color: var(--aacct); display: flex; align-items: center;
  justify-content: center; font-weight: 700; font-size: 15px; }
.q-tableau .kps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }
.q-tableau .kp { padding: 20px 22px; display: flex; flex-direction: column; gap: 4px; }
.q-tableau .kp small { font-size: 14px; }
.q-tableau .kp b { font-family: var(--ft); font-weight: var(--fw); letter-spacing: var(--tr); font-size: 32px; line-height: 1.1; white-space: nowrap; }
.q-tableau .kp i { font-style: normal; font-size: 13px; font-weight: 600; color: var(--alk); }
.q-tableau .row2 { display: grid; grid-template-columns: 1.55fr 1fr; gap: 20px; flex: 1; min-height: 0; }
.q-tableau .ch, .q-tableau .ls { padding: 22px 24px; display: flex; flex-direction: column; gap: 16px; overflow: hidden; }
.q-tableau .hdr { display: flex; justify-content: space-between; align-items: baseline; }
.q-tableau .hdr b { font-size: 17px; font-weight: 700; }
.q-tableau .hdr span { font-size: 13px; color: var(--alm); }
.q-tableau .ch svg { color: var(--ali); margin-top: auto; }
.q-tableau .rw { display: flex; gap: 12px; align-items: center; padding: 10px 0; border-top: 1px solid color-mix(in oklab, var(--ali) 10%, transparent); }
.q-tableau .rw .dot { width: 34px; height: 34px; border-radius: 10px; background: color-mix(in oklab, var(--abtn) 18%, var(--cd)); flex: 0 0 auto; }
.q-tableau .rw div { flex: 1; min-width: 0; display: flex; flex-direction: column; }
.q-tableau .rw b { font-size: 14px; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.q-tableau .rw small { font-size: 12.5px; }
.q-tableau .rw em { font-style: normal; font-weight: 700; font-size: 14px; white-space: nowrap; }

/* rendez-vous */
.q-rdv .rv { position: absolute; left: 0; right: 0; top: 86px; bottom: 0; display: grid; grid-template-columns: 1fr 520px; }
.q-rdv .colg { padding: 30px 40px 0 52px; display: flex; flex-direction: column; }
.q-rdv h1 { font-size: 44px; margin-top: 12px; }
.q-rdv .colg p { font-size: 17px; margin-top: 14px; }
.q-rdv .ops { display: flex; flex-direction: column; gap: 10px; margin-top: 24px; }
.q-rdv .op { display: flex; align-items: center; gap: 14px; padding: 13px 16px; border-radius: 12px;
  box-shadow: inset 0 0 0 1.5px color-mix(in oklab, var(--ink) 18%, transparent); }
.q-rdv .op.on { box-shadow: inset 0 0 0 2.5px var(--btn); background: color-mix(in oklab, var(--btn) 7%, transparent); }
.q-rdv .op i { width: 18px; height: 18px; border-radius: 50%; box-shadow: inset 0 0 0 2px var(--mut); flex: 0 0 auto; }
.q-rdv .op.on i { box-shadow: inset 0 0 0 5px var(--btn); }
.q-rdv .op div { flex: 1; display: flex; flex-direction: column; min-width: 0; }
.q-rdv .op b { font-size: 16px; font-weight: 600; }
.q-rdv .op small { font-size: 13px; color: var(--mut); }
.q-rdv .op span { font-weight: 700; font-size: 15px; white-space: nowrap; }
.q-rdv .cold { display: flex; align-items: center; justify-content: center; }
.q-rdv .bk { width: 420px; padding: 24px 26px; display: flex; flex-direction: column; }
.q-rdv .bk .hdr { display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; }
.q-rdv .bk .hdr b { font-size: 18px; }
.q-rdv .bk .hdr span { display: flex; gap: 8px; align-items: center; font-size: 14px; font-weight: 600; }
.q-rdv .wk, .q-rdv .days { display: grid; grid-template-columns: repeat(7, 1fr); text-align: center; }
.q-rdv .wk span { font-size: 12px; font-weight: 700; color: var(--alm); padding-bottom: 6px; }
.q-rdv .days span { font-size: 14px; height: 38px; display: flex; align-items: center; justify-content: center; border-radius: 50%; margin: 1px 3px; }
.q-rdv .days .off { color: var(--alm); opacity: .5; }
.q-rdv .days .on { background: var(--abtn); color: var(--abtnt); font-weight: 700; }
.q-rdv .sl { font-size: 15px; margin: 14px 0 10px; }
.q-rdv .slots { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-bottom: 16px; }
.q-rdv .slots span { font-size: 14px; font-weight: 600; text-align: center; padding: 9px 0; border-radius: 8px;
  box-shadow: inset 0 0 0 1.5px color-mix(in oklab, var(--ali) 18%, transparent); }
.q-rdv .slots .on { background: var(--aacc); color: var(--aacct); box-shadow: none; }

/* annonces */
.q-annonces .anh { padding: 18px 52px 0; height: 258px; }
.q-annonces .anh h1 { font-size: 50px; max-width: 640px; }
.q-annonces .anv { position: absolute; right: 52px; top: 96px; border-radius: 14px; }
.q-annonces .anh p { margin-top: 14px; font-size: 18px; max-width: 560px; }
.q-annonces .sbar { position: absolute; left: 52px; right: 52px; top: 330px; height: 80px; z-index: 2; display: flex; align-items: center;
  padding: 0 12px 0 10px; }
.q-annonces .fd { flex: 1; display: flex; gap: 12px; align-items: center; padding: 0 20px; height: 48px;
  border-right: 1px solid color-mix(in oklab, var(--ali) 12%, transparent); }
.q-annonces .fd .ic { font-size: 21px; color: var(--alk); }
.q-annonces .fd div { display: flex; flex-direction: column; }
.q-annonces .fd small { font-size: 12px; }
.q-annonces .fd b { font-size: 16px; white-space: nowrap; }
.q-annonces .sbar .ab1 { margin-left: 14px; }
.q-annonces .anl { position: absolute; left: 0; right: 0; top: 370px; bottom: 0; padding: 66px 52px 0; }
.q-annonces .g3 { display: grid; grid-template-columns: repeat(3, 333px); gap: 28px; margin-top: 14px; }
.q-annonces .lc { overflow: hidden; }
.q-annonces .lc .vz { border-radius: 12px 12px 0 0; }
.q-annonces .inz { padding: 12px 16px 14px; display: flex; flex-direction: column; gap: 2px; }
.q-annonces .inz b { font-size: 15px; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.q-annonces .inz .pz { font-family: var(--fs); font-weight: var(--fsw); font-size: 21px; color: var(--alk); }
.q-annonces .inz small { font-size: 13px; display: flex; gap: 5px; align-items: center; white-space: nowrap; }

/* magazine */
.q-magazine .mtop { height: 40px; display: flex; justify-content: space-between; align-items: center; padding: 0 52px; font-size: 13px; color: var(--mut);
  border-bottom: 1px solid color-mix(in oklab, var(--ink) 12%, transparent); }
.q-magazine .mtop .subz { background: var(--btn); color: var(--btnt); padding: 5px 14px; border-radius: 20px; font-weight: 600; }
.q-magazine .mast { text-align: center; padding: 16px 0 10px; }
.q-magazine .mast .logo { font-size: 56px; line-height: 1.1; }
.q-magazine .rub { display: flex; justify-content: center; gap: 34px; font-size: 14px; font-weight: 600; letter-spacing: .08em; text-transform: uppercase;
  padding: 12px 0; border-top: 2px solid var(--ink); }
.q-magazine .mg { position: absolute; left: 0; right: 0; top: 196px; bottom: 0; display: grid; grid-template-columns: 600px minmax(0, 1fr); gap: 36px; padding: 26px 52px; }
.q-magazine .leadz .kk { margin-top: 16px; color: var(--alk); }
.q-magazine .leadz h2 { font-size: 32px; margin-top: 6px; }
.q-magazine .leadz p { font-size: 16px; margin-top: 8px; max-width: 600px; }
.q-magazine .sd { display: flex; flex-direction: column; gap: 18px; min-width: 0; }
.q-magazine .st2 > div { min-width: 0; }
.q-magazine .st2 > :first-child { flex: 0 0 auto; }
.q-magazine .st2 { display: flex; gap: 16px; padding-bottom: 18px; border-bottom: 1px solid color-mix(in oklab, var(--ali) 12%, transparent); }
.q-magazine .st2 .kk { font-size: 12px; color: var(--alk); }
.q-magazine .st2 h3 { font-family: var(--fs); font-weight: var(--fsw); letter-spacing: var(--fst); font-size: 19px; line-height: 1.15; margin-top: 6px; }
.q-magazine .nl { margin-top: auto; background: var(--sec); color: var(--sect); border-radius: 12px; padding: 20px 22px; display: flex; flex-direction: column; gap: 4px; }
.q-magazine .nl b { font-family: var(--fs); font-weight: var(--fsw); letter-spacing: var(--fst); font-size: 21px; }
.q-magazine .nl small { color: inherit; opacity: .85; font-size: 14px; }
.q-magazine .nl .inz { margin-top: 10px; display: flex; align-items: center; background: var(--cd); color: var(--alm); border-radius: 30px; padding: 5px 5px 5px 16px; font-size: 13px; }
.q-magazine .nl .inz span { flex: 1; min-width: 0; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.q-magazine .nl .inz i { font-style: normal; background: var(--abtn); color: var(--abtnt); padding: 8px 14px; border-radius: 30px; font-weight: 600; white-space: nowrap; }

/* portfolio */
.q-portfolio .pfh { display: grid; grid-template-columns: 1fr 400px; gap: 50px; padding: 16px 52px 0; height: 196px; align-items: start; }
.q-portfolio .pfh h1 { font-size: 50px; }
.q-portfolio .pfh p { margin-top: 0; font-size: 17px; }
.q-portfolio .pfh .b2 { display: inline-block; margin-top: 14px; font-weight: 600; font-size: 16px; }
.q-portfolio .pfg { display: grid; grid-template-columns: 420px 322px 322px; grid-template-rows: 215px 215px; gap: 16px; padding: 0 52px; }
.q-portfolio .pfg .pa { grid-row: span 2; }
.q-portfolio .cap { position: absolute; left: 12px; bottom: 12px; background: var(--cd); color: var(--ali); padding: 8px 14px; border-radius: 8px;
  display: flex; flex-direction: column; }
.q-portfolio .cap b { font-size: 14px; } .q-portfolio .cap small { font-size: 12px; color: var(--alm); }
.q-portfolio .blkz { border-radius: 10px; padding: 22px 24px; display: flex; flex-direction: column; }
.q-portfolio .blkz.s { background: var(--sec); color: var(--sect); }
.q-portfolio .blkz.s .kk { color: inherit; opacity: .8; }
.q-portfolio .blkz b { font-family: var(--ft); font-weight: var(--fw); letter-spacing: var(--tr); font-size: 28px; line-height: 1.08; margin-top: 8px; }
.q-portfolio .blkz small { font-size: 14px; margin-top: 6px; opacity: .85; }
.q-portfolio .blkz .lk2 { margin-top: auto; font-weight: 600; font-size: 15px; }
.q-portfolio .blkz.a2 { background: var(--al); color: var(--ali); justify-content: flex-end; }
.q-portfolio .blkz.a2 small { color: var(--alm); opacity: 1; }

/* tarifs */
.q-tarifs .tfh { text-align: center; padding: 4px 120px 0; display: flex; flex-direction: column; align-items: center; }
.q-tarifs .tfh h1 { font-size: 40px; margin-top: 8px; max-width: 880px; }
.q-tarifs .tg { margin-top: 16px; display: inline-flex; background: color-mix(in oklab, var(--ink) 9%, transparent); border-radius: 30px; padding: 4px; font-size: 14px; font-weight: 600; }
.q-tarifs .tg span { padding: 7px 16px; border-radius: 30px; }
.q-tarifs .tg .on { background: var(--sf); color: var(--ink); }
.q-tarifs .tg i { font-style: normal; color: var(--acc); }
.q-tarifs .tfz { position: absolute; left: 0; right: 0; top: 400px; bottom: 0; }
.q-tarifs .tfc { position: absolute; left: 81px; right: 81px; top: 316px; display: grid; grid-template-columns: repeat(3, 330px); gap: 24px; z-index: 2; align-items: start; }
.q-tarifs .tc { padding: 26px 26px 24px; display: flex; flex-direction: column; gap: 12px; position: relative; border-radius: 14px; }
.q-tarifs .tc.mid { background: var(--sec); color: var(--sect); margin-top: -14px; padding-top: 40px;
  box-shadow: 0 24px 40px -26px rgba(20,24,30,.55); }
.q-tarifs .nm { font-size: 19px; font-weight: 700; }
.q-tarifs .pz { display: flex; align-items: baseline; gap: 6px; flex-wrap: wrap; }
.q-tarifs .pz b { font-family: var(--ft); font-weight: var(--fw); letter-spacing: var(--tr); font-size: 34px; line-height: 1.1; white-space: nowrap; }
.q-tarifs .pz small { font-size: 15px; }
.q-tarifs .mid .pz small, .q-tarifs .mid .ftz { color: inherit; }
.q-tarifs .ftz { display: flex; flex-direction: column; gap: 8px; font-size: 14px; padding: 14px 0 6px;
  border-top: 1px solid color-mix(in oklab, currentColor 16%, transparent); }
.q-tarifs .ftz span { display: flex; gap: 8px; align-items: center; }
.q-tarifs .ftz .ic { color: var(--alk); font-size: 16px; }
.q-tarifs .mid .ftz .ic { color: inherit; }
.q-tarifs .pop { position: absolute; top: 12px; right: 14px; font-style: normal; background: var(--acc); color: var(--acct); font-size: 12px; font-weight: 700;
  padding: 4px 10px; border-radius: 20px; }
.q-tarifs .mid .ab1 { background: var(--cd); color: var(--ali); }

/* événement */
.q-evenement .ev { position: absolute; left: 0; right: 0; top: 86px; bottom: 0; display: grid; grid-template-columns: 1fr 410px; }
.q-evenement .colg { padding: 22px 46px 0 52px; display: flex; flex-direction: column; }
.q-evenement .hd { display: flex; gap: 18px; align-items: center; }
.q-evenement .dte { width: 86px; height: 92px; background: var(--acc); color: var(--acct); border-radius: 12px; display: flex; flex-direction: column; align-items: center;
  justify-content: center; }
.q-evenement .dte b { font-family: var(--ft); font-weight: var(--fw); font-size: 44px; line-height: 1; }
.q-evenement .dte small { font-size: 13px; font-weight: 700; letter-spacing: .12em; }
.q-evenement .lieu { display: flex; gap: 6px; align-items: center; font-size: 16px; margin-top: 6px; }
.q-evenement h1 { font-size: 52px; margin-top: 22px; }
.q-evenement .colg p { font-size: 17px; margin-top: 14px; }
.q-evenement .cdn { display: flex; gap: 12px; margin-top: 22px; }
.q-evenement .cdn div { width: 86px; padding: 10px 0; border-radius: 10px; background: color-mix(in oklab, var(--ink) 8%, transparent); display: flex; flex-direction: column; align-items: center; }
.q-evenement .cdn b { font-family: var(--ft); font-weight: var(--fw); font-size: 30px; line-height: 1.1; }
.q-evenement .cdn small { font-size: 12px; color: var(--mut); }
.q-evenement .bt { margin-top: 26px; }
.q-evenement .cold { padding: 34px 38px; display: flex; flex-direction: column; }
.q-evenement .tt { font-family: var(--ft); font-weight: var(--fw); letter-spacing: var(--tr); font-size: 28px; margin-bottom: 10px; }
.q-evenement .pg { display: grid; grid-template-columns: 112px 1fr; gap: 10px; padding: 15px 0; border-bottom: 1px solid color-mix(in oklab, var(--ali) 12%, transparent);
  align-items: baseline; }
.q-evenement .pg b { font-size: 17px; color: var(--alk); white-space: nowrap; }
.q-evenement .pg span { font-size: 16px; }
.q-evenement .pl { margin-top: auto; display: flex; gap: 14px; align-items: center; background: var(--sec); color: var(--sect); padding: 16px 18px; border-radius: 12px; }
.q-evenement .pl .ic { font-size: 24px; }
.q-evenement .pl span { display: flex; flex-direction: column; font-size: 16px; }
.q-evenement .pl small { color: inherit; opacity: .85; font-size: 14px; }

/* appli */
.q-appli .apl { position: absolute; left: 52px; top: 120px; width: 520px; }
.q-appli .apl h1 { font-size: 50px; margin-top: 12px; }
.q-appli .bdgs { display: flex; gap: 12px; margin-top: 28px; }
.q-appli .bdg2 { display: flex; gap: 10px; align-items: center; background: var(--ink); color: var(--bg); padding: 9px 18px 9px 14px; border-radius: 10px; }
.q-appli .bdg2 .ic { font-size: 24px; }
.q-appli .bdg2 span { display: flex; flex-direction: column; line-height: 1.15; }
.q-appli .bdg2 small { font-size: 11px; opacity: .8; } .q-appli .bdg2 b { font-size: 16px; }
.q-appli .rt { display: flex; gap: 10px; align-items: center; margin-top: 22px; font-size: 15px; color: var(--mut); }
.q-appli .rt b { color: var(--ink); }
.q-appli .apz { position: absolute; right: 52px; top: 100px; width: 520px; height: 620px; background: var(--sec); border-radius: 28px; overflow: hidden; }
.q-appli .phn { position: absolute; width: 238px; height: 488px; background: var(--ali); border-radius: 36px; padding: 9px;
  box-shadow: 0 30px 50px -30px rgba(10,12,16,.7); }
.q-appli .ph1 { left: 44px; top: 58px; } .q-appli .ph2 { left: 250px; top: 118px; }
.q-appli .scr { width: 100%; height: 100%; background: var(--al); color: var(--ali); border-radius: 28px; padding: 26px 16px 0; display: flex; flex-direction: column; gap: 10px;
  overflow: hidden; position: relative; }
.q-appli .hi { font-size: 13px; }
.q-appli .heroz { background: var(--abtn); color: var(--abtnt); border-radius: 16px; padding: 14px 16px; display: flex; flex-direction: column; }
.q-appli .heroz small { color: inherit; opacity: .85; font-size: 12px; }
.q-appli .heroz b { font-family: var(--fs); font-weight: var(--fsw); font-size: 25px; line-height: 1.15; white-space: nowrap; }
.q-appli .heroz span { font-size: 11.5px; opacity: .9; }
.q-appli .heroz b.lg { font-size: 19px; }
.q-appli .rw { display: flex; gap: 9px; align-items: center; background: var(--cd); border-radius: 12px; padding: 9px 10px; }
.q-appli .rw i { width: 28px; height: 28px; border-radius: 8px; background: color-mix(in oklab, var(--aacc) 40%, var(--cd)); flex: 0 0 auto; }
.q-appli .rw div { flex: 1; min-width: 0; display: flex; flex-direction: column; }
.q-appli .rw b { font-size: 12px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.q-appli .rw small { font-size: 10.5px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.q-appli .rw em { font-style: normal; font-size: 11.5px; font-weight: 700; white-space: nowrap; }
.q-appli .tbz { position: absolute; left: 0; right: 0; bottom: 0; height: 52px; background: var(--cd); display: flex; justify-content: space-around; align-items: center;
  font-size: 20px; color: var(--alm); }
.q-appli .tbz .ic:first-child { color: var(--alk); }
.q-appli .h2 { font-family: var(--fs); font-weight: var(--fsw); font-size: 21px; }
.q-appli .tls { display: grid; grid-template-columns: 1fr 1fr; gap: 9px; }
.q-appli .tl { background: var(--cd); border-radius: 12px; padding: 10px; display: flex; flex-direction: column; gap: 3px; }
.q-appli .tl i { height: 62px; border-radius: 8px; margin-bottom: 4px; background: color-mix(in oklab, var(--sec) 55%, var(--cd)); }
.q-appli .tl.t1 i { background: color-mix(in oklab, var(--aacc) 55%, var(--cd)); }
.q-appli .tl.t2 i { background: color-mix(in oklab, var(--abtn) 45%, var(--cd)); }
.q-appli .tl.t3 i { background: color-mix(in oklab, var(--sec) 30%, var(--cd)); }
.q-appli .tl b { font-size: 11.5px; line-height: 1.2; height: 28px; overflow: hidden; }
.q-appli .tl small { font-size: 11px; font-weight: 700; color: var(--alk); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

/* institution */
.q-institution .ut { height: 38px; background: var(--sec); color: var(--sect); display: flex; gap: 30px; align-items: center; padding: 0 52px; font-size: 13px; }
.q-institution .ut span { display: flex; gap: 7px; align-items: center; }
.q-institution .ut .lgz { margin-left: auto; font-weight: 700; }
.q-institution nav { padding-top: 0; height: 80px; }
.q-institution .ih { display: grid; grid-template-columns: 1fr 470px; gap: 50px; padding: 12px 52px 0; height: 316px; }
.q-institution .ih h1 { font-size: 44px; }
.q-institution .ih p { font-size: 17px; margin-top: 14px; }
.q-institution .srch2 { margin-top: 22px; display: flex; gap: 12px; align-items: center; background: var(--sf); color: var(--mut); border-radius: 40px; padding: 6px 6px 6px 18px;
  font-size: 15px; max-width: 520px; box-shadow: 0 0 0 1px color-mix(in oklab, var(--ink) 14%, transparent); }
.q-institution .srch2 span { flex: 1; }
.q-institution .srch2 i { font-style: normal; background: var(--btn); color: var(--btnt); padding: 10px 18px; border-radius: 40px; font-weight: 600; }
.q-institution .iq { position: absolute; left: 0; right: 0; top: 446px; bottom: 0; padding: 26px 52px; }
.q-institution .g4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; margin-top: 16px; }
.q-institution .qa { padding: 20px; display: flex; flex-direction: column; gap: 4px; position: relative; height: 196px; }
.q-institution .ci { width: 46px; height: 46px; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 23px; margin-bottom: 12px;
  background: color-mix(in oklab, var(--aacc) 22%, var(--cd)); color: var(--ali); }
.q-institution .qa b { font-size: 17px; font-weight: 700; line-height: 1.2; }
.q-institution .qa small { font-size: 13.5px; }
.q-institution .go { position: absolute; right: 18px; bottom: 18px; font-size: 18px; color: var(--alk); }

/* page personnelle */
.q-landing .ld { position: absolute; left: 0; right: 0; top: 86px; bottom: 0; display: grid; grid-template-columns: 1fr 520px; }
.q-landing .colg { padding: 40px 30px 0 52px; display: flex; flex-direction: column; }
.q-landing h1 { font-size: 56px; margin-top: 14px; }
.q-landing .sts { display: flex; gap: 0; margin-top: 64px; }
.q-landing .sts div { padding-right: 30px; margin-right: 30px; border-right: 1px solid color-mix(in oklab, var(--ink) 16%, transparent); display: flex; flex-direction: column; }
.q-landing .sts div:last-child { border: 0; }
.q-landing .sts b { font-family: var(--ft); font-weight: var(--fw); letter-spacing: var(--tr); font-size: 32px; line-height: 1.1; }
.q-landing .sts small { font-size: 14px; color: var(--mut); }
.q-landing .cold { position: relative; }
.q-landing .disc { position: absolute; width: 470px; height: 470px; border-radius: 50%; background: var(--sec); left: 30px; top: 60px; }
.q-landing .arch { position: absolute; left: 90px; top: 64px; border-radius: 180px 180px 14px 14px; }
.q-landing .qt { position: absolute; left: 0; bottom: 46px; width: 300px; padding: 16px 18px; display: flex; flex-direction: column; gap: 6px; z-index: 2; }
.q-landing .qt span { font-size: 15px; line-height: 1.4; }
.q-landing .qt small { font-size: 13px; }

/* services */
.q-services .svh { display: grid; grid-template-columns: 1fr 470px; gap: 50px; padding: 14px 52px 0; height: 330px; }
.q-services .svh h1 { font-size: 48px; margin-top: 12px; }
.q-services .svh p { font-size: 17px; margin-top: 14px; }
.q-services .svh .bt { margin-top: 22px; }
.q-services .svc { position: absolute; left: 0; right: 0; top: 440px; bottom: 0; padding: 30px 52px; }
.q-services .g4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; }
.q-services .sv { padding: 20px 20px 16px; display: flex; flex-direction: column; gap: 4px; height: 256px; }
.q-services .ci { width: 48px; height: 48px; border-radius: 12px; background: var(--sec); color: var(--sect); display: flex; align-items: center; justify-content: center;
  font-size: 23px; margin-bottom: 12px; }
.q-services .sv b { font-family: var(--fs); font-weight: var(--fsw); letter-spacing: var(--fst); font-size: 21px; line-height: 1.12; }
.q-services .sv small { font-size: 14px; }
.q-services .sv .ftz { margin-top: auto; display: flex; justify-content: space-between; align-items: center; padding-top: 12px; font-size: 15px; font-weight: 700;
  color: var(--alk); border-top: 1px solid color-mix(in oklab, var(--ali) 10%, transparent); }

/* fiche produit */
.q-produit nav { height: 86px; }
.q-produit .pd { position: absolute; left: 0; right: 0; top: 86px; bottom: 0; display: grid; grid-template-columns: 580px 1fr; gap: 52px; padding: 8px 52px 34px; }
.q-produit .colg { border-radius: 16px; padding: 30px; display: flex; flex-direction: column; gap: 14px; align-items: center; }
.q-produit .main { border-radius: 12px; }
.q-produit .pk { position: relative; display: flex; align-items: center; justify-content: center; }
.q-produit .pk .bx { position: relative; z-index: 2; width: 210px; height: 290px; border-radius: 12px; background: var(--btn); color: var(--btnt);
  padding: 22px 20px; display: flex; flex-direction: column; gap: 8px; box-shadow: 0 24px 40px -18px rgba(0,0,0,.45), inset -14px 0 0 rgba(0,0,0,.08); }
.q-produit .pk .bx small { font-size: 13px; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; }
.q-produit .pk .bx b { font-family: var(--fs); font-weight: var(--fsw); font-size: 27px; line-height: 1.08; }
.q-produit .pk .bx i { display: block; width: 46px; height: 4px; border-radius: 2px; background: var(--acc); margin-top: 4px; }
.q-produit .pk .bx span { margin-top: auto; font-size: 44px; opacity: .9; }
.q-produit .pk .bx2 { position: absolute; z-index: 1; width: 170px; height: 236px; border-radius: 12px; background: var(--sec); transform: translate(118px, 30px) rotate(7deg);
  box-shadow: 0 20px 30px -16px rgba(0,0,0,.35); }
.q-produit .pk .omb { position: absolute; bottom: 70px; left: 50%; width: 300px; height: 22px; margin-left: -150px; border-radius: 50%; background: rgba(0,0,0,.12); filter: blur(6px); }
.q-produit .ths { display: flex; gap: 12px; }
.q-produit .th { border-radius: 8px; opacity: .75; }
.q-produit .th.on { opacity: 1; box-shadow: 0 0 0 2.5px var(--ali); }
.q-produit .cold { display: flex; flex-direction: column; padding-top: 18px; min-width: 0; }
.q-produit .crumb { font-size: 13px; color: var(--mut); }
.q-produit h1 { font-size: 44px; margin-top: 12px; }
.q-produit .rt { display: flex; gap: 10px; align-items: center; margin-top: 10px; font-size: 14px; color: var(--mut); }
.q-produit .pz { font-family: var(--ft); font-weight: var(--fw); letter-spacing: var(--tr); font-size: 34px; margin-top: 16px; }
.q-produit .cold p { font-size: 16px; margin-top: 10px; }
.q-produit .lb { font-size: 13px; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: var(--mut); margin-top: 22px; }
.q-produit .chs { display: flex; gap: 10px; margin-top: 10px; }
.q-produit .chs span { padding: 9px 16px; border-radius: 8px; font-size: 15px; font-weight: 600; box-shadow: inset 0 0 0 1.5px color-mix(in oklab, var(--ink) 22%, transparent); }
.q-produit .chs .on { box-shadow: inset 0 0 0 2.5px var(--ink); }
.q-produit .buy { display: flex; gap: 14px; margin-top: 26px; }
.q-produit .qty { display: flex; gap: 18px; align-items: center; padding: 0 18px; border-radius: 40px; box-shadow: inset 0 0 0 1.5px color-mix(in oklab, var(--ink) 22%, transparent); font-size: 17px; }
.q-produit .buy .ab1 { background: var(--btn); color: var(--btnt); flex: 1; padding: 16px 24px; }
.q-produit .rs { display: flex; gap: 26px; margin-top: 22px; font-size: 14px; color: var(--mut); }
.q-produit .rs span { display: flex; gap: 8px; align-items: center; }
.q-produit .rs .ic { font-size: 19px; color: var(--ink); }

/* corrections après relecture */
.q-tableau .mn span { opacity: 1; }
.q-tableau .rw .dot { display: flex; align-items: center; justify-content: center; color: var(--ali); font-size: 18px; }
.q-tableau .ch svg { margin-top: 4px; }
.q-tableau .lgs { display: flex; gap: 18px; font-size: 12.5px; color: var(--alm); }
.q-tableau .lg { display: flex; gap: 7px; align-items: center; }
.q-tableau .lg i { width: 10px; height: 10px; border-radius: 3px; }
.q-tableau .ls { gap: 6px; }
.q-tableau .ls .hdr { margin-bottom: 8px; }
.q-evenement .colg p { color: var(--ink); }
.q-evenement .cdn small { color: var(--ink); opacity: .8; }
.q-evenement .cold { justify-content: center; }
.q-evenement .pgs { display: flex; flex-direction: column; }
.q-evenement .pg { padding: 18px 0; }
.q-evenement .pl { margin-top: 26px; }
.q-tarifs .tg i { background: var(--ink); color: var(--bg); padding: 2px 8px; border-radius: 10px; margin-left: 4px; font-size: 12px; }
.q-tarifs .tgp { margin-top: 14px; font-size: 17px; max-width: 640px; color: var(--mut); }
.q-landing .rond { position: absolute; left: 50px; top: 80px; border-radius: 50%; }
.q-appli .rw i { display: flex; align-items: center; justify-content: center; color: var(--ali); font-size: 16px; }
.q-appli .tls { grid-template-columns: 1fr; gap: 8px; }
.q-appli .tl { flex-direction: column; padding: 0; overflow: hidden; gap: 0; }
.q-appli .tl .vz { border-radius: 12px 12px 0 0; }
.q-appli .tl > div { padding: 6px 10px 7px; display: flex; flex-direction: column; gap: 1px; }
.q-appli .tl b { height: auto; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; min-width: 0; }
.q-portfolio .cap b { font-size: 15px; }
"""
