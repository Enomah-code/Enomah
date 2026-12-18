"""Dessine l'aura floue posée sous chaque maquette des fiches (marque/aura.png).

L'ombre est calculée une fois ici et partagée par toutes les pages : un flou CSS serait recalculé
et incrusté en image dans le PDF pour chacune des 620 maquettes, et alourdirait le fichier de plusieurs dizaines de Mo.
Les cotes sont en mm, celles de style.css (.top .mw::after) : la maquette fait 117 × 74,1 mm.
"""
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter

PX = 5                      # pixels par mm
W, H = 117, 117 * 760 / 1200  # maquette
M = 11                      # marge laissée au flou autour de la boîte (≈ 3 écarts-types)
L, T, R, B = 2.6, 2.6, 2.6, 3.4  # débord de l'aura autour de la maquette (le bas un peu plus, la lumière vient d'en haut)
COUL = (24, 38, 70)


def couche(box, rayon, sigma, alpha, size):
    """Un rectangle arrondi de la couleur de l'ombre, flouté (gaussien, sigma en mm)."""
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle([round(v * PX) for v in box], rayon * PX, fill=round(255 * alpha))
    return m.filter(ImageFilter.GaussianBlur(sigma * PX))


def dessiner(nom, w, m, deb, sigma, alpha_aura):
    """Aura d'une maquette de largeur w mm : m = marge du flou, deb = (gauche, haut, droite, bas) débord de l'aura."""
    h = w * 760 / 1200
    l, t, r, b = deb
    ox, oy = m + l, m + t  # coin haut gauche de la maquette dans l'image
    size = (round((w + l + r + 2 * m) * PX), round((h + t + b + 2 * m) * PX))
    aura = couche((m, m, m + l + w + r, m + t + h + b), 3, sigma, alpha_aura, size)
    # ombre de contact, serrée sous le bord bas
    contact = couche((ox + .4, oy + .6, ox + w - .4, oy + h + .2), 1.4, .55, .30, size)
    alpha = ImageChops.screen(aura, contact)  # les deux ombres superposées
    img = Image.new("RGBA", size, COUL + (0,))
    img.putalpha(alpha)
    out = Path(__file__).parent / "marque" / nom
    img.save(out, optimize=True)
    print(f"aura : {size[0]}×{size[1]} px → {out} ({out.stat().st_size // 1024} Ko)")


def main():
    dessiner("aura.png", W, M, (L, T, R, B), 3.6, .42)
    # fiches en 5 zones : maquette de 98 mm, aura plus serrée pour ne pas déborder sur la colonne des couleurs
    dessiner("aura-fiche.png", 98, 6, (1.2, 1.2, 1.2, 2), 1.9, .34)
    # une palette par page : maquette de 160 mm
    dessiner("aura-page.png", 160, 8.5, (1.5, 1.5, 1.5, 2.5), 2.6, .34)


if __name__ == "__main__":
    main()
