"""Outils couleur : OKLab/OKLCH <-> sRGB, contraste WCAG, noms français."""
from __future__ import annotations

import math

# ---------------------------------------------------------------- conversions


def _lin(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _gam(c: float) -> float:
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1 / 2.4)) - 0.055


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def rgb_to_hex(rgb) -> str:
    return "#" + "".join(f"{max(0, min(255, round(v))):02X}" for v in rgb)


def srgb_to_oklab(rgb):
    r, g, b = (_lin(v / 255) for v in rgb)
    l = 0.4122214708 * r + 0.5363015264 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (math.copysign(abs(x) ** (1 / 3), x) for x in (l, m, s))
    return (
        0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_,
        1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_,
        0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_,
    )


def oklab_to_linear(L, a, b):
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    return (
        4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )


def oklch_to_hex(L: float, C: float, H: float) -> str:
    """OKLCH -> hex, en réduisant la chroma jusqu'à entrer dans le gamut sRGB."""
    L = max(0.0, min(1.0, L))

    def lin(c):
        hr = math.radians(H)
        return oklab_to_linear(L, c * math.cos(hr), c * math.sin(hr))

    def ok(c):
        return all(-1e-4 <= v <= 1 + 1e-4 for v in lin(c))

    if not ok(C):
        lo, hi = 0.0, C
        for _ in range(30):
            mid = (lo + hi) / 2
            if ok(mid):
                lo = mid
            else:
                hi = mid
        C = lo
    return rgb_to_hex(tuple(_gam(max(0.0, min(1.0, v))) * 255 for v in lin(C)))


def hex_to_oklch(h: str):
    L, a, b = srgb_to_oklab(hex_to_rgb(h))
    return L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360


def delta_e(h1: str, h2: str) -> float:
    a = srgb_to_oklab(hex_to_rgb(h1))
    b = srgb_to_oklab(hex_to_rgb(h2))
    return math.dist(a, b)


# ---------------------------------------------------------------- contraste


def luminance(h: str) -> float:
    r, g, b = (_lin(v / 255) for v in hex_to_rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(h1: str, h2: str) -> float:
    a, b = luminance(h1), luminance(h2)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def wcag_label(ratio: float) -> str:
    if ratio >= 7:
        return "AAA"
    if ratio >= 4.5:
        return "AA"
    if ratio >= 3:
        return "AA grand texte"
    return "décoratif"


def hex_to_hsl(h: str):
    r, g, b = (v / 255 for v in hex_to_rgb(h))
    mx, mn = max(r, g, b), min(r, g, b)
    l = (mx + mn) / 2
    if mx == mn:
        return 0, 0, round(l * 100)
    d = mx - mn
    s = d / (2 - mx - mn) if l > 0.5 else d / (mx + mn)
    if mx == r:
        hh = (g - b) / d + (6 if g < b else 0)
    elif mx == g:
        hh = (b - r) / d + 2
    else:
        hh = (r - g) / d + 4
    return round(hh * 60) % 360, round(s * 100), round(l * 100)


def hex_to_cmyk(h: str):
    r, g, b = (v / 255 for v in hex_to_rgb(h))
    k = 1 - max(r, g, b)
    if k >= 1:
        return 0, 0, 0, 100
    return tuple(round(x * 100) for x in ((1 - r - k) / (1 - k), (1 - g - k) / (1 - k), (1 - b - k) / (1 - k), k))


# ---------------------------------------------------------------- noms

NAMED = {
    # neutres clairs
    "Ivoire": "#FFFBF0", "Crème": "#F7F0E1", "Lin": "#EFE6D8", "Sable": "#E3D3B5",
    "Coquille d'œuf": "#F2EEE6", "Perle": "#EEF0F2", "Brume": "#E4E9EE", "Pierre": "#C9C3B8",
    "Grège": "#B8AC9C", "Taupe": "#8B7D72", "Gris galet": "#9A9A93", "Gris ardoise": "#5A6470",
    "Anthracite": "#2E3236", "Charbon": "#1E1F22", "Encre": "#141A2A", "Ébène": "#121212",
    "Nacre": "#F6F4F1", "Porcelaine": "#F3F6F7", "Albâtre": "#F4F1EA",
    # teintes pâles
    "Rose pâle": "#F7E3E1", "Bleu pâle": "#E7F0F8", "Vert pâle": "#E8F2E8", "Jaune pâle": "#FBF3D5",
    "Lavande pâle": "#EEEAF7", "Pêche pâle": "#FBE9DE", "Menthe pâle": "#E3F5EE", "Ciel pâle": "#E6F6FB",
    # nuits
    "Vert nuit": "#0F1F1A", "Bordeaux nuit": "#2A0F16", "Prune nuit": "#1E1220", "Brun nuit": "#1F1712",
    "Bleu abysse": "#0B1426", "Pétrole nuit": "#0C1E22", "Olive nuit": "#1A1C10",
    # rouges & roses
    "Rouge carmin": "#B0182A", "Rouge vif": "#E2252B", "Bordeaux": "#6D1A2A", "Grenat": "#8B1E3F",
    "Rouille": "#A2482B", "Brique": "#B3472F", "Terracotta": "#C8643F", "Corail": "#F27463",
    "Saumon": "#F29C86", "Rose poudré": "#E8B9B3", "Vieux rose": "#C08081", "Framboise": "#C5285F",
    "Fuchsia": "#D6247F", "Rose bonbon": "#F48FB1", "Magenta": "#B0127A", "Hibiscus": "#D93A5B",
    # orangés & bruns
    "Orange brûlé": "#CC5500", "Mandarine": "#F5862F", "Abricot": "#F6B184", "Ambre": "#E09A2C",
    "Caramel": "#B9733B", "Cuivre": "#B66A3D", "Pêche": "#F7C8A6", "Cannelle": "#8B4A2B",
    "Chocolat": "#4A2C21", "Café": "#5C3D2E", "Moka": "#7A5644", "Noisette": "#9B7B5B",
    "Châtaigne": "#6B3E2E", "Acajou": "#7A2E1F", "Bronze": "#8C6A3A", "Tabac": "#73513A", "Cacao": "#3B2620",
    # jaunes
    "Moutarde": "#C9A227", "Jaune soleil": "#F6C833", "Safran": "#E8A317", "Or": "#C9A44A",
    "Citron": "#EFE15B", "Vanille": "#F3E5AB", "Ocre": "#C08A2E", "Miel": "#D9A441", "Laiton": "#A88B3D",
    "Karité": "#E9D6A8",
    # verts
    "Vert olive": "#6B7032", "Kaki": "#8A8558", "Vert sauge": "#9CAF88", "Vert mousse": "#5C7A3A",
    "Vert forêt": "#234B33", "Vert sapin": "#1E3D2F", "Vert émeraude": "#128C5E", "Vert jade": "#2E9D7E",
    "Menthe": "#A8E0C2", "Vert amande": "#C8DDB0", "Vert pomme": "#8CC63F", "Vert lime": "#C3E04A",
    "Vert bouteille": "#0F4C3A", "Eucalyptus": "#5F8D7E", "Vert d'eau": "#B4DCCB", "Pistache": "#A9C88A",
    "Vert palmier": "#2F6B3A", "Vert moringa": "#6E8B3D", "Vert prairie": "#1FAA3A",
    "Vert gazon": "#6FA81F", "Vert menthe vif": "#00D9A6", "Turquoise vive": "#00E5C0",
    # bleus-verts
    "Bleu pétrole": "#1D5C63", "Sarcelle": "#167C80", "Turquoise": "#2BB3B1", "Lagon": "#3CC1C9",
    "Aqua": "#7FDBDA",
    # bleus
    "Bleu nuit": "#14213D", "Bleu marine": "#1F2E55", "Bleu roi": "#2747A8", "Bleu cobalt": "#1F4FD1",
    "Bleu azur": "#2D8CFF", "Bleu ciel": "#8EC5F0", "Bleu glacier": "#D4E6F5", "Bleu acier": "#4A6B8A",
    "Bleu ardoise": "#50647C", "Bleu denim": "#3B5B8C", "Bleu canard": "#1F6F8B", "Bleu horizon": "#6FA3D8",
    "Bleu électrique": "#2F5BFF", "Bleu lavande": "#A6B4E8", "Bleu indigo": "#26408B",
    # violets
    "Indigo": "#3B3B98", "Violet": "#6A3FB5", "Améthyste": "#8E5CC2", "Lavande": "#B9A6DE",
    "Lilas": "#C8A2C8", "Prune": "#5E2750", "Aubergine": "#3D1F3A", "Mauve": "#A57AA3",
    "Bissap": "#7A1E48", "Orchidée": "#C965D6", "Violine": "#8A1F8E", "Mûre": "#7E4774",
    "Bois de rose": "#A0606E", "Outremer": "#1E0F82", "Violet profond": "#420076", "Lavande vive": "#BC7EF6",
    "Rose orchidée": "#E08AE8", "Pervenche": "#7B83D6", "Glycine": "#9B7FC4",
    # néons
    "Vert néon": "#39FF88", "Rose néon": "#FF3EA5", "Jaune fluo": "#E8FF3A",
    "Cyan électrique": "#18E1F0", "Orange fluo": "#FF6A2B",
}
_NAMED_LAB = {k: srgb_to_oklab(hex_to_rgb(v)) for k, v in NAMED.items()}


def color_name(h: str) -> str:
    if h.upper() in ("#FFFFFF", "#FFF"):
        return "Blanc"
    lab = srgb_to_oklab(hex_to_rgb(h))
    return min(_NAMED_LAB, key=lambda k: math.dist(lab, _NAMED_LAB[k]))
