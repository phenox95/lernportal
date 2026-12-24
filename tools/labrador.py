#!/usr/bin/env python3
"""Zwei freigestellte Labrador-Welpen für werkzeuge/kreuzung: python3 labrador.py <schwarz.png> <braun.png> <Zielordner>

Freigestellt mit isnet-general-use (rembg). Ausschnitt Kopf und Brust, gleiche Größe für beide Farben, dazu ein kleiner Kopf für die Würfe."""
import sys, pathlib, numpy as np
from PIL import Image
from scipy import ndimage
aus = pathlib.Path(sys.argv[3]); aus.mkdir(parents=True, exist_ok=True)
# Ausschnitte in Anteilen der Breite: links, oben, Seitenlänge
for name, datei, gross, kopf in (("schwarz", sys.argv[1], (.17, -.03, .93), (.30, -.02, .74)), ("braun", sys.argv[2], (-.04, -.03, 1.06), (.0, -.02, .98))):
    im = Image.open(datei); a = np.asarray(im).copy(); l, n = ndimage.label(a[..., 3] > 60); g = np.argmax(ndimage.sum(np.ones_like(l), l, range(1, n+1)))+1
    maske = ndimage.binary_dilation(l == g, iterations=2); al = np.clip((a[..., 3].astype(float)-70)*1.4, 0, 255)*maske; a[..., 3] = al; im = Image.fromarray(a, "RGBA"); w = im.width
    for art, (x, y, s), px in (("", gross, 360), ("-klein", kopf, 96)):
        q = im.crop((round(x*w), round(y*w), round((x+s)*w), round((y+s)*w))).resize((px, px), Image.LANCZOS); p = aus/f"{name}{art}.webp"; q.save(p, quality=84, method=6); print(p.name, p.stat().st_size)
