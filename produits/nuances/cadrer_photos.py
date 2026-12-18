"""Repère la zone nette de chaque photo, pour cadrer les maquettes sur le sujet et jamais sur un flou.

Écrit photos/foyers.json : taille, zone nette (x0, y0, x1, y1 en fractions), centre, grille de netteté 16×10,
et les visages (détecteur YuNet, modeles/yunet_n_640_640.onnx, licence MIT) pour ne jamais couper une tête.
Les corrections faites à l'œil sont dans MANUEL et remplacent le calcul.
Usage : python3 cadrer_photos.py
"""
import colorsys
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

PH = Path(__file__).parent / "photos"
MODELE = Path(__file__).parent / "modeles" / "yunet_n_640_640.onnx"
# Visages que le détecteur ne voit pas (casque, profil, contre-jour) : boîtes posées à l'œil.
VISAGES_MANUELS = {"BTPC": [[0.3, 0.2, 0.4, 0.38], [0.64, 0.17, 0.74, 0.36]], "SERV": [[0.26, 0.1, 0.38, 0.32]]}
GX, GY = 16, 10
SEUIL = 0.35

# Corrections à l'œil : zone du sujet (x0, y0, x1, y1), et "plein": False pour ne pas mettre la photo en plein cadre.
MANUEL = {
    "BANK": {"zone": [0.56, 0.08, 0.86, 1.0]},   # le conseiller, pas seulement l'écran
    "ECOM": {"plein": False},                     # vue de dessus coupée en plein cadre
    "PHOT": {"plein": False},                     # il ne reste que le bras et l'appareil
    "SUPR": {"plein": False},                     # silhouette floue à côté du sujet
    "WAXA": {"plein": False, "zone": [0.28, 0.0, 0.72, 1.0]},  # photo verticale : garder la tête
    "BTPC": {"zone": [0.52, 0.12, 0.98, 0.95]},   # l'ouvrier au casque, pas les fers flous du premier plan
    "COAC": {"plein": False, "zone": [0.22, 0.3, 0.58, 0.8]},  # les deux femmes nettes, pas l'homme flou
    "FORM": {"zone": [0.3, 0.12, 0.78, 1.0]},     # l'étudiant, sans les silhouettes floues du fond
    "PUBL-2": {"zone": [0.45, 0.28, 0.85, 1.0]},  # l'agent en orange
    "SERV": {"zone": [0.3, 0.0, 0.8, 1.0]},       # garder la tête de l'artisan
    "VOYG-3": {"zone": [0.18, 0.08, 0.58, 0.95]}, # les girafes entières, tête comprise
    "SPRT": {"zone": [0.1, 0.1, 0.9, 1.0]},       # toute l'équipe, sans couper les têtes
}


def analyse(path):
    im = Image.open(path).convert("L")
    W, H = im.size
    a = np.asarray(im.resize((640, round(640 * H / W))), dtype=np.float32)
    lap = np.abs(a[1:-1, 1:-1] * 4 - a[:-2, 1:-1] - a[2:, 1:-1] - a[1:-1, :-2] - a[1:-1, 2:])
    h, w = lap.shape
    g = np.array([[np.percentile(lap[j * h // GY:(j + 1) * h // GY, i * w // GX:(i + 1) * w // GX], 90)
                   for i in range(GX)] for j in range(GY)])
    g = g / (g.max() + 1e-6)
    ys, xs = np.nonzero(g >= SEUIL)
    wt = g[g >= SEUIL]

    def pct(v, q):
        o = np.argsort(v)
        c = np.cumsum(wt[o]) / wt.sum()
        return float(v[o][np.searchsorted(c, q)])

    zone = [pct(xs, .08) / GX, pct(ys, .08) / GY, (pct(xs, .92) + 1) / GX, (pct(ys, .92) + 1) / GY]
    c = [(np.average(xs, weights=wt) + .5) / GX, (np.average(ys, weights=wt) + .5) / GY]
    return dict(W=W, H=H, zone=[round(v, 3) for v in zone], c=[round(float(v), 3) for v in c],
                grille=np.round(g, 2).tolist(), couleurs=dominantes(path), visages=visages(path))


def visages(path):
    """Boîtes des visages (x0, y0, x1, y1 en fractions de la photo)."""
    im = cv2.imread(str(path))
    H, W = im.shape[:2]
    s = 960 / max(W, H)
    g = cv2.resize(im, (round(W * s), round(H * s)))
    det = cv2.FaceDetectorYN_create(str(MODELE), "", (g.shape[1], g.shape[0]), 0.72, 0.3, 50)
    r = det.detect(g)[1]
    gw, gh = g.shape[1], g.shape[0]
    return [] if r is None else [[round(float(x) / gw, 3), round(float(y) / gh, 3), round(float(x + w) / gw, 3), round(float(y + h) / gh, 3)]
                                 for x, y, w, h in (f[:4] for f in r)]


def dominantes(path, n=6):
    """Les n couleurs dominantes de la photo : [part, teinte en degrés, luminosité, saturation]."""
    im = Image.open(path).convert("RGB").resize((160, 110))
    q = im.quantize(n, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()
    out = []
    for cnt, i in sorted(q.getcolors(), reverse=True):
        h, l, s = colorsys.rgb_to_hls(*(v / 255 for v in pal[i * 3:i * 3 + 3]))
        out.append([round(cnt / (160 * 110), 3), round(h * 360), round(l, 3), round(s, 3)])
    return out


if __name__ == "__main__":
    cred = json.loads((PH / "credits.json").read_text(encoding="utf-8"))
    out = {}
    for k in sorted(cred):
        out[k] = analyse(PH / f"{k}.jpg")
        if k in VISAGES_MANUELS:
            out[k]["visages"] = VISAGES_MANUELS[k]
        if k in MANUEL:
            m = MANUEL[k]
            if "zone" in m:
                x0, y0, x1, y1 = m["zone"]
                out[k]["zone"], out[k]["c"] = m["zone"], [round((x0 + x1) / 2, 3), round((y0 + y1) / 2, 3)]
            if "plein" in m:
                out[k]["plein"] = m["plein"]
    (PH / "foyers.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    print(len(out), "photos analysées →", PH / "foyers.json")
