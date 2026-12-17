#!/usr/bin/env bash
# Reconstruit tous les livrables NUANCES.
set -euo pipefail
cd "$(dirname "$0")"
python3 generer.py
python3 cadrer_photos.py
python3 aura.py
python3 construire_pdf.py
node rendu.js
python3 visuels.py >/dev/null
node visuels.js
# Le livrable acheteur est le seul PDF (plus de ZIP ni de fichiers de codes).
ls -la livrables/*.pdf
