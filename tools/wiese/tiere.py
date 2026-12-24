#!/usr/bin/env python3
"""Freigestellte Tierfotos für die Wiese: python3 tiere.py <Ordner mit frei-<Fotonummer>.png> <Zielordner>

Freigestellt mit dem Modell isnet-general-use (rembg). Hier: verkleinern, Farben an das Licht der Wiese angleichen, Füße im Gras verschwinden lassen."""
import sys, pathlib, numpy as np
from PIL import Image
ein, aus = map(pathlib.Path, sys.argv[1:3]); aus.mkdir(parents=True, exist_ok=True)
# Name: (iNaturalist-Foto, Höhe in Pixeln, Sättigung, Helligkeit, Anteil der Höhe im Gras)
for name, (nr, h, satt, hell, gras) in {"hase-1": (118417722, 300, .95, 1.02, .07), "hase-2": (197382374, 230, .8, 1.0, .05), "hase-3": (76911835, 300, 1.05, 1.05, .07), "fuchs": (543807440, 260, .95, .97, .06)}.items():
    im = Image.open(ein/f"frei-{nr}.png"); im = im.resize((round(im.width*h/im.height), h), Image.LANCZOS); a = np.asarray(im, np.float32).copy()
    g = a[..., :3].mean(-1, keepdims=True); a[..., :3] = np.clip((g+(a[..., :3]-g)*satt)*hell*(np.array([1.1, .97, .88]) if name == "hase-2" else 1), 0, 255)
    a[..., 3] = np.clip((a[..., 3]-40)*1.22, 0, 255)  # Rand etwas enger
    r = np.random.default_rng(nr); halm = np.zeros(im.width)
    for _ in range(im.width//2):  # Halme decken die Füße unterschiedlich hoch ab
        x, b, q = r.uniform(0, im.width), r.uniform(1, 2.6), r.uniform(.2, 1.7); halm = np.maximum(halm, q*np.clip(1-np.abs(np.arange(im.width)-x)/b, 0, 1))
    y = (h-np.arange(h))[:, None]/(h*gras); a[..., 3] *= np.clip((y-halm[None])*3+.5, 0, 1)
    Image.fromarray(a.astype(np.uint8), "RGBA").save(aus/f"{name}.webp", quality=82, method=6); print(name, im.size, (aus/f"{name}.webp").stat().st_size)
