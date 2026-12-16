#!/usr/bin/env bash
# Reconstruit tous les livrables NUANCES.
set -euo pipefail
cd "$(dirname "$0")"
python3 generer.py
python3 construire_pdf.py
node rendu.js
python3 visuels.py >/dev/null
sed -i 's#"\.\./polices/#"../../polices/#g' livrables/visuels/*.html
node visuels.js
tmp=$(mktemp -d)
mkdir -p "$tmp/NUANCES/fichiers-codes"
cp livrables/NUANCES-palettes-de-couleurs.pdf LISEZ-MOI.txt "$tmp/NUANCES/"
cp livrables/data/* "$tmp/NUANCES/fichiers-codes/"
rm -f livrables/NUANCES-pack-acheteur.zip
(cd "$tmp" && zip -qr9 "$OLDPWD/livrables/NUANCES-pack-acheteur.zip" NUANCES)
rm -rf "$tmp"
ls -la livrables/*.pdf livrables/*.zip
