import cv2, numpy as np
from scipy import ndimage as ndi
src = cv2.imread('/home/user/Enomah/produits/nuances/marque/logo-emk-blue-diamond.png')
g = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY).astype(np.float32)
mu = cv2.blur(g, (7, 7)); sd = np.sqrt(np.maximum(cv2.blur(g*g, (7, 7)) - mu*mu, 0))
b, gg, r = cv2.split(src.astype(np.float32))
blue = b > r + 40
m = ((sd > 9) | blue).astype(np.uint8)
lab, n = ndi.label(m); s = ndi.sum(m, lab, range(1, n+1)); keep = np.isin(lab, np.where(s > 400)[0] + 1)
small = cv2.resize(src, (256, 256), interpolation=cv2.INTER_AREA)
msk = cv2.resize(cv2.dilate(keep.astype(np.uint8)*255, np.ones((15, 15), np.uint8)), (256, 256)) > 0
bg = cv2.inpaint(small, msk.astype(np.uint8)*255, 12, cv2.INPAINT_TELEA)
bg = cv2.resize(cv2.GaussianBlur(bg, (0, 0), 3), (1024, 1024), interpolation=cv2.INTER_CUBIC).astype(np.float32)
bgg = cv2.cvtColor(bg.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
d = np.abs(src.astype(np.float32) - bg).max(2)
inv = ~keep; hl, hn = ndi.label(inv); idx = range(1, hn+1)
area = ndi.sum(inv, hl, idx); md = ndi.mean(d, hl, idx)
keep |= np.isin(hl, [i+1 for i in range(hn) if area[i] < 80 or (md[i] > 28 and area[i] < 500)])
keep = cv2.morphologyEx(keep.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)) > 0
dist = ndi.distance_transform_edt(keep)
# bande externe : on garde le contour sombre gravé, pas le halo clair
dark = np.clip((bgg - g - 10) / 30, 0, 1)
a = np.where(dist > 4, 1.0, np.where(keep, dark, 0.0)).astype(np.float32)
# diamant : polygone net, anneau autour = seulement l'or véritable
D = (b > r + 100).astype(np.uint8)
D = cv2.morphologyEx(D, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
l2, n2 = ndi.label(D); sz = ndi.sum(D, l2, range(1, n2+1)); D = l2 == (np.argmax(sz) + 1)
D = ndi.binary_fill_holes(D)
Dd = cv2.dilate(D.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
ring = (cv2.dilate(D.astype(np.uint8), np.ones((51, 51), np.uint8)) > 0) & ~Dd
gold = np.clip((r - b - 90) / 30, 0, 1)
a = np.where(Dd, 1.0, np.where(ring, a * gold, a))
# poches de halo enfermées entre les volutes : remplissage depuis le fond, arrêté par le contour gravé sombre
bar = cv2.dilate((g < 70).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
l3, _ = ndi.label(~bar); sd3 = np.unique(l3[(a < .05) & ~bar]); fl = np.isin(l3, sd3[sd3 > 0])
fl[590:] = False; fl &= ~Dd
mu5 = cv2.blur(g, (5, 5)); sd5 = np.sqrt(np.maximum(cv2.blur(g*g, (5, 5)) - mu5*mu5, 0))
l4, n4 = ndi.label(fl & (a > .5))
for i in range(1, n4+1):
    mm = l4 == i
    if mm.sum() > 450 and sd5[mm].mean() > 25: fl &= ~mm   # volute pleine, pas du halo
a = np.where(fl, 0.0, a)
a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), .55)
cv2.imwrite('logo-sans-halo.png', np.dstack([src, (a*255).astype(np.uint8)]))
for name, bgc in (('navy', (0x30, 0x15, 0x0B)), ('white', (255, 255, 255))):
    out = src*a[..., None] + np.array(bgc, np.float32)*(1-a[..., None]); cv2.imwrite(f'prev-{name}.png', out.astype(np.uint8))
