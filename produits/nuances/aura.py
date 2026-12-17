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


def main():
    ox, oy = M + L, M + T  # coin haut gauche de la maquette dans l'image
    size = (round((W + L + R + 2 * M) * PX), round((H + T + B + 2 * M) * PX))
    aura = couche((M, M, M + L + W + R, M + T + H + B), 4, 3.6, .42, size)
    # ombre de contact, serrée sous le bord bas (≈ box-shadow 0 6px 12px -4px à l'échelle de la maquette)
    contact = couche((ox + .4, oy + .6, ox + W - .4, oy + H + .2), 1.6, .6, .30, size)
    alpha = ImageChops.screen(aura, contact)  # les deux ombres superposées
    img = Image.new("RGBA", size, COUL + (0,))
    img.putalpha(alpha)
    out = Path(__file__).parent / "marque" / "aura.png"
    img.save(out, optimize=True)
    print(f"aura : {size[0]}×{size[1]} px → {out} ({out.stat().st_size // 1024} Ko)")


if __name__ == "__main__":
    main()
