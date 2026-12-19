#!/usr/bin/env python3
"""Erdtextur (equirektangulär) aus Natural Earth ne_50m_land.geojson (gemeinfrei).
Farbe grob nach Breitengrad: Tropen grün, Trockengürtel sandig, Nadelwald dunkel, Tundra, Eis.
    python3 erdtextur.py land.geojson ausgabe.png
"""
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
W, H = 4096, 2048
m = Image.new("L", (W, H), 0); dr = ImageDraw.Draw(m)
d = json.load(open(sys.argv[1]))
px = lambda c: ((c[0] + 180) / 360 * W, (90 - c[1]) / 180 * H)
for f in d["features"]:
    g = f["geometry"]; polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    for p in polys:
        dr.polygon([px(c) for c in p[0]], fill=255)
        for hole in p[1:]:
            dr.polygon([px(c) for c in hole], fill=0)
mask = np.asarray(m.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32) / 255
lat = np.linspace(90, -90, H)[:, None] * np.ones((1, W)); al = np.abs(lat)
rng = np.random.default_rng(3)
nz = np.asarray(Image.fromarray((rng.random((64, 128)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
def mix(a, b, t):
    t = np.clip(t, 0, 1)[..., None]; return a * (1 - t) + b * t
gruen = np.array([0.20, 0.33, 0.12]); dunkel = np.array([0.13, 0.25, 0.10]); sand = np.array([0.62, 0.53, 0.34])
tundra = np.array([0.38, 0.38, 0.30]); eis = np.array([0.88, 0.90, 0.92])
c = mix(dunkel[None, None] * np.ones((H, W, 1)), gruen, (al - 5) / 15)
c = mix(c, sand, np.exp(-((al - 24) / 9) ** 2) * (0.55 + 0.6 * nz))
c = mix(c, dunkel, np.exp(-((al - 50) / 10) ** 2) * 0.5)
c = mix(c, tundra, (al - 58) / 8)
c = mix(c, eis, (al - 66) / 4)
ozean = np.array([0.02, 0.07, 0.20]); flach = np.array([0.04, 0.15, 0.30])
blur = np.asarray(m.filter(ImageFilter.GaussianBlur(10))).astype(np.float32) / 255
o = mix(ozean[None, None] * np.ones((H, W, 1)), flach, blur * 0.8)
o = mix(o, eis * 0.92, (lat - 80) / 4)
rgb = mix(o, c, mask)
Image.fromarray((np.clip(rgb, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)).save(sys.argv[2])
Image.fromarray((mask * 255).astype(np.uint8)).save(sys.argv[2].replace(".png", "-maske.png"))
