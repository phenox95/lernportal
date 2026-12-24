#!/usr/bin/env python3
"""Landschaft für werkzeuge/energiebilanz: python3 klima.py <Ordner grün> <Ordner verschneit> <Zielordner>

Vorher rechnen: kueste.py klima … <Ordner grün> 1600 56 0 und kueste.py klima … <Ordner verschneit> 1600 56 1.
Ergebnis: gruen.webp (mit Meer), weiss.webp (Schnee und Eis), grenze.webp (Grau 0 bis 255: ab welchem Anteil Eis ein Bildpunkt weiß wird).
"""
import math, pathlib, sys
import numpy as np
from PIL import Image
from scipy import ndimage
W, M, V0, V1 = math.radians(28), .086, -.5, 3.0
g, w, aus = map(pathlib.Path, sys.argv[1:4]); aus.mkdir(parents=True, exist_ok=True)
lade = lambda p: (np.asarray(Image.open(p/"klima.png").convert("RGBA"), np.float32), np.load(p/"klima-h.npy"))
(a, h), (b, _) = lade(g), lade(w); ny, nx = h.shape
v = (V1-(np.arange(ny)+.5)/ny*(V1-V0))[:, None]*np.ones((1, nx)); z0 = v/math.cos(W)/M; y = v/math.sin(W); x = np.arange(nx)[None]/nx*9
hinten = (v-2.7*math.sin(W))/math.cos(W)/M; leer = np.isnan(h); H = np.where(leer, np.where(z0 < -6.5, 99, hinten), h)
rng = np.random.default_rng(2); rausch = lambda s, k: (lambda q: q/q.std())(ndimage.gaussian_filter(rng.standard_normal((ny, nx)), (s*.5, s), mode="nearest")) * k
t = -H; oben = z0 > 0; nass = (t > .02) & (oben | ((z0-H)/math.sin(W) > .6))
tiefe = np.where(oben, t, z0-H)/math.sin(W); wellen = (np.sin(x*7+y*23+2*np.sin(x*2.3+y*5))+np.sin(y*41-x*5+1.7*np.sin(x*3.1)))*3.5*oben+np.where(oben, 70*np.clip((.3-t)/.3, 0, 1), 0)
s = np.where(oben, np.clip(.42*t/.35, 0, .42), 0); k = s+(1-s)*(1-np.exp(-.2*tiefe)); q = 1-np.exp(-.09*tiefe)
def meer(bild):
    e = bild.copy()
    for i, (c0, c1) in enumerate(((74, -50), (158, -62), (186, -44))): e[..., i] = np.where(nass, bild[..., i]*(1-k)+(c0+c1*q)*k+wellen, bild[..., i])
    e[..., 3] = np.where(nass, 255, bild[..., 3]); return e
A, B = meer(a), meer(b)
# Packeis: Schollen (Voronoi) mit dunklen Rinnen, vorn als Eisschicht zu sehen
p = rng.uniform([0, 0], [4.2, 2.8], (150, 2)); d = np.sort(np.stack([np.hypot(x-px, y-py) for px, py in p], -1).astype(np.float32), -1)[..., :2]
rinne = np.clip((d[..., 1]-d[..., 0])/.035, 0, 1); eis = np.stack([225+rausch(6, 5), 235+rausch(6, 4), 243+rausch(6, 3)], -1)*(.55+.45*rinne[..., None])+np.array([0, 8, 14])*(1-rinne[..., None])
flaeche = nass & oben; vorn = nass & ~oben & (z0 > -.55)
B[..., :3] = np.where(flaeche[..., None], eis, B[..., :3]); B[..., :3] = np.where(vorn[..., None], np.array([196, 220, 234]), B[..., :3])
g_land = .2+.62*(1-np.clip(H/17, 0, 1))+rausch(5, .018)+rausch(16, .025); g_meer = .62+.34*np.clip(1-y/2.7, 0, 1)+rausch(22, .03)
G = np.where(flaeche | vorn, g_meer, g_land); G = np.where(leer & ~nass, .3, G)
for n, e in (("gruen", A), ("weiss", B)): Image.fromarray(np.clip(e, 0, 255).astype(np.uint8), "RGBA").save(aus/f"{n}.webp", quality=85, method=6)
Image.fromarray((np.clip(G, 0, .99)*255).astype(np.uint8)).convert("RGB").save(aus/"grenze.webp", quality=80, method=6)
