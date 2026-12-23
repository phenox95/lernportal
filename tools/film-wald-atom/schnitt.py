"""Verbindet die fünf Szenen (Überblendung 10 Bilder).
    python3 schnitt.py ORDNER ZIEL      (ORDNER enthält s1 bis s5 aus rendern.sh)
"""
import os, sys
from PIL import Image
ordner, ziel, BLENDE = sys.argv[1], sys.argv[2], 10
LAENGEN = [216, 132, 122, 304, 210]; os.makedirs(ziel, exist_ok=True)
sz = [[os.path.join(ordner, "s%d" % (i + 1), "f%03d.png" % f) for f in range(n)] for i, n in enumerate(LAENGEN)]
fehlt = [p for liste in sz for p in liste if not os.path.exists(p)]
assert not fehlt, fehlt[:5]
n = 0
for s in range(5):
    for i in range(BLENDE if s else 0, LAENGEN[s]):
        im = Image.open(sz[s][i]).convert("RGB"); rest = LAENGEN[s] - i
        if s < 4 and rest <= BLENDE:
            t = (BLENDE - rest + 1) / (BLENDE + 1); im = Image.blend(im, Image.open(sz[s + 1][BLENDE - rest]).convert("RGB"), t * t * (3 - 2 * t))
        im.save(os.path.join(ziel, "f%04d.png" % n), compress_level=1); n += 1
print(n, "Bilder,", n / 24, "s")
