"""Verbindet die fünf Szenen (Überblendung 10 Bilder) und dunkelt die Ränder leicht ab.
    python3 schnitt.py ORDNER ZIEL      (ORDNER enthält s1 bis s5 aus rendern.sh)
"""
import os, sys
from PIL import Image, ImageEnhance, ImageFilter
ordner, ziel, BLENDE = sys.argv[1], sys.argv[2], 10
LAENGEN = [216, 132, 84, 132, 140]; os.makedirs(ziel, exist_ok=True)
sz = [[os.path.join(ordner, "s%d" % (i + 1), "f%03d.png" % f) for f in range(n)] for i, n in enumerate(LAENGEN)]
RUHE = 36      # Im Wald steht die Kamera bis Bild 36 fast still: nur jedes 4. Bild ist gerendert, dazwischen wird gemischt.
fehlt = [p for s, liste in enumerate(sz) for f, p in enumerate(liste) if not os.path.exists(p) and not (s == 0 and f < RUHE and f % 4)]
assert not fehlt, fehlt
W, H = 960, 540; grund = Image.new("RGB", (W, H), (10, 13, 16))
rand = Image.new("L", (W // 4, H // 4), 120); rand.paste(255, (26, 12, W // 4 - 26, H // 4 - 12)); rand = rand.filter(ImageFilter.GaussianBlur(20)).resize((W, H), Image.BICUBIC)
STAERKE = [.45, .8, .5, .4, 0]
VIG = [rand.point(lambda w, k=k: 255 - int((255 - w) * k)) for k in STAERKE]


def lade(s, i):
    if s == 0 and i < RUHE and i % 4: return Image.blend(lade(0, i - i % 4), lade(0, i - i % 4 + 4), i % 4 / 4)
    im = Image.open(sz[s][i]).convert("RGBA")
    if s == 0:       # Der Nebel macht den Wald flau: etwas mehr Kontrast und Farbe, bis zur Buche ausgeblendet
        k = min(1, max(0, (108 - i) / 50)); f = im.convert("RGB"); f = ImageEnhance.Color(f).enhance(1 + .22 * k).point(lambda w: int(min(255, max(0, w + k * (.30 * (w - 105)) + 8 * k)))); im = f.convert("RGBA")
    b = grund.copy(); b.paste(im, (0, 0), im); return Image.composite(b, grund, VIG[s])


n = 0
for s in range(5):
    for i in range(BLENDE if s else 0, LAENGEN[s]):
        im = lade(s, i); rest = LAENGEN[s] - i
        if s < 4 and rest <= BLENDE:
            t = (BLENDE - rest + 1) / (BLENDE + 1); im = Image.blend(im, lade(s + 1, BLENDE - rest), t * t * (3 - 2 * t))
        im.save(os.path.join(ziel, "f%04d.png" % n)); n += 1
print(n, "Bilder,", n / 24, "s")
