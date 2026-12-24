#!/usr/bin/env python3
"""Macht aus den Renderbildern die Dateien für die Seite: python3 packen.py <Renderordner> <Zielordner>

<name>.webp Bild, <name>-h.webp Höhen (verlustfrei): Rot = (Höhe + 1) * 15 (fein, -1 bis 16 m), Grün = (Höhe + 22) * 4 (grob, -22 bis 41 m),
Blau = 255, wo Gelände ist. Neben und hinter dem Block steht die Höhe, in der der Blick den Block hinten verlässt; unter dem Block 255.
Deichhöhen: deich-<m>.webp und deich-<m>-h.webp sind Streifen (STREIFEN, Anteil der Bildbreite), die über das Bild polder gelegt werden.
"""
import math, pathlib, sys
import numpy as np
from PIL import Image
W, M, TIEFE = math.radians(28), .086, 2.7
VMIN, VMAX = {"atoll": -1.80}, {"delta": 2.75, "steil": 4.25, "polder": 2.65, "atoll": 1.95}
BODEN = {"atoll": -22}; STREIFEN = (.24, .46)
ein, aus = map(pathlib.Path, sys.argv[1:3]); aus.mkdir(parents=True, exist_ok=True)
def lade(datei, name):
    h = np.load(datei.with_name(datei.stem+"-h.npy")); ny, nx = h.shape; v0 = VMIN.get(name, -1.12)
    v = VMAX[name]-(np.arange(ny)+.5)/ny*(VMAX[name]-v0); leer = np.isnan(h)
    hinten = (v-TIEFE*math.sin(W))/math.cos(W)/M; vorn = v/math.cos(W)/M
    hinten = np.where(vorn < BODEN.get(name, -13.5), 99, hinten)
    k = np.where(leer, hinten[:, None], h)
    return Image.open(datei).convert("RGBA"), Image.fromarray(np.stack([np.clip(np.round((k+1)*15), 0, 255), np.clip(np.round((k+22)*4), 0, 255), np.where(leer, 0, 255)], -1).astype(np.uint8))
def sichern(b, h, n): b.save(aus/f"{n}.webp", quality=86, method=6); h.save(aus/f"{n}-h.webp", lossless=True, method=6)
for n in ("delta", "steil", "polder", "atoll"):
    if (ein/f"{n}.png").exists(): sichern(*lade(ein/f"{n}.png", n), n)
for m in range(11):
    if (ein/f"d{m}/polder.png").exists():
        b, h = lade(ein/f"d{m}/polder.png", "polder"); k = (round(STREIFEN[0]*b.width), 0, round(STREIFEN[1]*b.width), b.height); sichern(b.crop(k), h.crop(k), f"deich-{m}")
