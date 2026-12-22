"""Verbindet die drei Szenen des Films „Fotosynthese“ (Überblendung 10 Bilder) und legt eine Vignette darüber (Szene 3 schwächer).
    python3 fotosynthese-schnitt.py SZENE1 SZENE2 SZENE3 ZIEL
"""
import glob, os, sys
from PIL import Image, ImageFilter
ordner, ziel, BLENDE = sys.argv[1:4], sys.argv[4], 10
os.makedirs(ziel, exist_ok=True)
sz = [sorted(glob.glob(os.path.join(o, "f*.png"))) for o in ordner]
assert [len(s) for s in sz] == [72, 126, 216], [len(s) for s in sz]
W, H = 960, 540
v = Image.new("L", (W // 4, H // 4), 105); v.paste(255, (30, 14, W // 4 - 30, H // 4 - 14)); v = v.filter(ImageFilter.GaussianBlur(20)).resize((W, H), Image.BICUBIC)
v3 = v.point(lambda w: 215 + int(w * 40 / 255))      # Szene 3 hat einen eigenen dunklen Rand, die Stoffe dort bleiben hell
grund = Image.new("RGB", (W, H), (10, 13, 16))


def lade(p):
    im = Image.open(p).convert("RGBA"); b = grund.copy(); b.paste(im, (0, 0), im); return b


n = 0
for s, liste in enumerate(sz):
    for i, p in enumerate(liste[(BLENDE if s else 0):]):
        im = lade(p); j = i + (BLENDE if s else 0); rest = len(liste) - j
        if s < 2 and rest <= BLENDE:
            t = (BLENDE - rest + 1) / (BLENDE + 1); im = Image.blend(im, lade(sz[s + 1][BLENDE - rest]), t * t * (3 - 2 * t))
        k = v3 if s == 2 else (Image.blend(v, v3, (BLENDE - rest + 1) / (BLENDE + 1)) if s == 1 and rest <= BLENDE else v)
        Image.composite(im, grund, k).save(os.path.join(ziel, "f%04d.png" % n)); n += 1
print(n, "Bilder")
