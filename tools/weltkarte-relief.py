#!/usr/bin/env python3
"""Zeichnet die Weltkarte mit Relief und Meerestiefe für die Geografie-Werkzeuge (Erdbebenkarte, Weltzeit, Meeresspiegel).

Ausgabe: assets/garden/bilder/weltkarte-relief.jpg (2:1, Längen- und Breitengrad gleichabständig, 180 W bis 180 O, 90 N bis 90 S).
Quellen: Höhen und Tiefen aus den Terrarium-Kacheln (Tilezen/Mapzen: ETOPO1, GMTED2010, SRTM u. a.), Küsten: Natural Earth (gemeinfrei).
Benötigt: numpy, scipy, pillow. Aufruf: python3 tools/weltkarte-relief.py <Ordner mit z4-Kacheln x-y.png> <ne_50m_admin_0_countries.geojson>
Kacheln: https://s3.amazonaws.com/elevation-tiles-prod/terrarium/4/{x}/{y}.png
Ausschnitt mit mehr Einzelheiten, freiwillig: zusätzlich <Zoom der Kacheln> <West,Nord,Ost,Süd> <Breite in Pixeln> <Zieldatei>
(fehlende Kacheln außerhalb des Ausschnitts sind erlaubt), zum Beispiel für den Weg der Jacke in Geo 10:
python3 tools/weltkarte-relief.py kacheln laender.geojson 5 -14,57,128,5 2240 geografie/klasse-10/globalisierung/bilder/weg-der-jacke.webp
"""
import json, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

kacheln, laender = pathlib.Path(sys.argv[1]), sys.argv[2]
B, H, G = 2400, 1200, 2  # G: doppelt gerechnet, dann verkleinert
ziel = pathlib.Path(__file__).resolve().parent.parent / "assets/garden/bilder/weltkarte-relief.jpg"
ZOOM, WEST, NORD, OST, SUED = 4, -180, 90, 180, -90
if len(sys.argv) > 3:
    ZOOM, B, ziel = int(sys.argv[3]), int(sys.argv[5]), pathlib.Path(sys.argv[6])
    WEST, NORD, OST, SUED = (float(v) for v in sys.argv[4].split(","))
    H = round(B*(NORD - SUED)/(OST - WEST))
N = 256*2**ZOOM

merc = np.zeros((N, N), np.float32)
for x in range(2**ZOOM):
    for y in range(2**ZOOM):
        if ZOOM > 4 and not (kacheln / f"{x}-{y}.png").exists():
            continue
        a = np.asarray(Image.open(kacheln / f"{x}-{y}.png").convert("RGB"), np.float32)
        merc[y*256:y*256+256, x*256:x*256+256] = a[..., 0]*256 + a[..., 1] + a[..., 2]/256 - 32768

w, h = B*G, H*G
lat = np.radians(np.clip(NORD - (np.arange(h)+.5)*(NORD - SUED)/h, -85.0, 85.0))
yy = (1 - np.arcsinh(np.tan(lat))/np.pi)/2*N - .5
xx = ((np.arange(w)+.5)*(OST - WEST)/w + WEST + 180)*N/360 - .5
z = ndimage.map_coordinates(merc, np.meshgrid(yy, xx, indexing="ij"), order=1, mode="nearest").astype(np.float32)

land, eis = Image.new("L", (w, h)), Image.new("L", (w, h))
for f in json.load(open(laender))["features"]:
    g = f["geometry"]
    for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
        for bild, ja in ((land, True), (eis, f["properties"]["ADMIN"] in ("Greenland", "Antarctica"))):
            if ja:
                ImageDraw.Draw(bild).polygon([((p[0]-WEST)*w/(OST-WEST), (NORD-p[1])*h/(NORD-SUED)) for p in poly[0]], fill=255)
land = np.asarray(land) > 0
breite = NORD - (np.arange(h)+.5)*(NORD - SUED)/h
eis = (np.asarray(eis) > 0) & ((z > 500) | (breite[:, None] < -60))
if (np.abs(breite) > 84.9).any():
    z[np.abs(breite) > 84.9] = z[np.abs(breite) > 84.9].mean(axis=1, keepdims=True)  # Kacheln enden bei 85 Grad

def farben(wert, stufen):
    s = [a for a, _ in stufen]
    c = np.array([[int(f[i:i+2], 16) for i in (1, 3, 5)] for _, f in stufen], np.float32)
    return np.stack([np.interp(wert, s, c[:, k]) for k in range(3)], -1).astype(np.float32)

bild = np.where(land[..., None],
    farben(z, [(0, "#A9C48F"), (200, "#BFD09C"), (500, "#DDD9A6"), (1200, "#D9BF8A"), (2500, "#BC9468"), (4500, "#A98A72"), (6000, "#EDE6DC")]),
    farben(z, [(-9000, "#5F8CA8"), (-6000, "#7FA8C0"), (-4000, "#9CBFD2"), (-2500, "#B3D0DE"), (-200, "#CFE2EA"), (0, "#DCEAEF")]))
bild[eis] = (240, 243, 243)

# Licht von links oben
gy, gx = np.gradient(ndimage.gaussian_filter(z, 1.1))
staerke = np.where(land, .0022, .0009)
licht = np.clip(1 + np.tanh((gx + gy)*staerke)*.42, .5, 1.3)
bild = np.clip(bild*licht[..., None], 0, 255)
rand = land ^ ndimage.binary_erosion(land, iterations=2)
bild[rand] = bild[rand]*.45 + np.array([60, 84, 78])*.55
Image.fromarray(bild.astype(np.uint8)).resize((B, H), Image.LANCZOS).save(ziel, quality=80, **({} if ziel.suffix == ".webp" else dict(optimize=True, progressive=True)))
print(ziel, ziel.stat().st_size)
