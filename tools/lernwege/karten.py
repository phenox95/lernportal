"""Reliefkarten Haiti und Chile im gleichen Maßstab für den Lernweg „Zwei Beben, ein Rätsel“ (Geo 7).

Höhen: Terrain Tiles (AWS Open Data). 1200 x 750 Punkte sind 240 x 150 km, 250 Punkte sind 50 km.
Gibt die Lage der Orte in Bildpunkten aus. Erdbebenzentren: USGS.

    python3 tools/lernwege/karten.py zielordner
"""
import math
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

ZOOM, B, H, KM = 9, 1200, 750, 240
LAGER = "/tmp/hoehenkacheln"
QUELLE = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/%d/%d/%d.png"


def punkt(breite, laenge):
    n = 256 * 2 ** ZOOM
    s = math.sin(math.radians(breite))
    return (laenge + 180) / 360 * n, (0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * n


def kachel(t):
    pfad = "%s/%d-%d.png" % ((LAGER,) + t)
    if not os.path.exists(pfad):
        subprocess.run(["curl", "-sf", "--retry", "3", "-o", pfad, QUELLE % ((ZOOM,) + t)], check=True)
    a = np.asarray(Image.open(pfad).convert("RGB")).astype("f4")
    return t, a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768


def faerben(h, stufen, farben):
    return np.stack([np.interp(h, stufen, np.array(farben)[:, i]) for i in range(3)], -1)


def karte(ziel, breite, laenge, orte):
    meter = 156543.03 * math.cos(math.radians(breite)) / 2 ** ZOOM
    f = KM * 1000 / B / meter
    cx, cy = punkt(breite, laenge)
    x0, y0 = cx - B / 2 * f, cy - H / 2 * f
    tx = range(int(x0 // 256), int((x0 + B * f) // 256) + 1)
    ty = range(int(y0 // 256), int((y0 + H * f) // 256) + 1)
    with ThreadPoolExecutor(8) as ex:
        k = dict(ex.map(kachel, [(x, y) for x in tx for y in ty]))
    alles = np.vstack([np.hstack([k[(x, y)] for x in tx]) for y in ty])
    yy, xx = np.mgrid[0:H, 0:B].astype("f4")
    h = map_coordinates(alles, [y0 + yy * f - ty[0] * 256, x0 + xx * f - tx[0] * 256], order=1)
    land = h > 0.5
    dy, dx = np.gradient(gaussian_filter(h, 0.7), KM * 1000 / B)
    steil = np.where(land, 3.2, 1.2)
    licht = np.clip((1 + steil * 0.7 * (dx + dy)) / np.sqrt(1 + steil ** 2 * (dx ** 2 + dy ** 2)), 0.35, 1.35)[..., None]
    boden = faerben(h, [0, 150, 500, 1200, 2500, 4000],
                    [[176, 196, 140], [196, 207, 150], [219, 208, 160], [203, 176, 130], [190, 170, 150], [240, 238, 235]])
    meer = faerben(h, [-6000, -3000, -500, -100, 0],
                   [[70, 116, 150], [92, 142, 174], [134, 180, 203], [160, 201, 217], [182, 216, 226]])
    bild = np.where(land[..., None], boden * (0.45 + 0.55 * licht), meer * (0.8 + 0.2 * licht))
    Image.fromarray(np.clip(bild, 0, 255).astype("u1")).save(ziel, quality=84)
    for name, ort in orte.items():
        X, Y = punkt(*ort)
        print(os.path.basename(ziel), name, round((X - x0) / f), round((Y - y0) / f))


os.makedirs(LAGER, exist_ok=True)
karte(sys.argv[1] + "/karte-haiti.webp", 18.55, -72.45, {"Port-au-Prince": (18.543, -72.339), "Zentrum": (18.443, -72.571)})
karte(sys.argv[1] + "/karte-chile.webp", -36.45, -72.75, {"Concepción": (-36.827, -73.050), "Zentrum": (-36.122, -72.898)})
