"""Télécharge les polices des 32 duos (Fontsource, sous-ensemble latin) et vérifie
qu'elles contiennent tous les caractères du français. Usage : python3 verifier_polices.py"""
import io, subprocess, sys, tarfile, tempfile, urllib.request
from pathlib import Path
from fontTools.ttLib import TTFont
from polices import DUOS, gras, polices_a_telecharger

DEST = Path(__file__).parent / "polices-web"
FR = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789éèêëàâäîïôöùûüÿçœæÉÈÊËÀÂÎÏÔÙÛÜÇŒÆ«»’–—…€%"


def need():
    s = set(polices_a_telecharger())
    for d in DUOS.values():  # le gras (600) de la police de texte, si elle existe
        s.add((d["texte"][0], gras(d["texte"][0])))
    return sorted(s)


def fetch_pkg(slug, tmp):
    out = subprocess.run(["npm", "pack", f"@fontsource/{slug}", "--silent"], cwd=tmp, capture_output=True, text=True)
    tgz = Path(tmp) / out.stdout.strip().splitlines()[-1]
    with tarfile.open(tgz) as t:
        t.extractall(Path(tmp) / slug, filter="data")
    return Path(tmp) / slug / "package" / "files"


def main():
    DEST.mkdir(exist_ok=True)
    report, missing_w = [], []
    with tempfile.TemporaryDirectory() as tmp:
        pk = {}
        for slug, w in need():
            if slug not in pk:
                pk[slug] = fetch_pkg(slug, tmp)
            src = pk[slug] / f"{slug}-latin-{w}-normal.woff2"
            if not src.exists():
                missing_w.append(f"{slug} {w}")
                continue
            (DEST / src.name).write_bytes(src.read_bytes())
            cmap = TTFont(io.BytesIO(src.read_bytes())).getBestCmap()
            absent = [ch for ch in FR if ord(ch) not in cmap]
            report.append((slug, w, absent))
    ok = True
    for slug, w, absent in report:
        flag = "OK " if not absent else "MANQUE " + "".join(absent)
        if absent:
            ok = False
        print(f"{slug:24s} {w}  {flag}")
    print("graisses indisponibles :", missing_w or "aucune")
    print("fichiers :", len(list(DEST.glob('*.woff2'))))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
