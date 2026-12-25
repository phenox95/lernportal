#!/usr/bin/env python3
"""Reliefkarten für die Reihe Risikoräume (Geo 7) aus echten Höhendaten.
Höhen und Meerestiefen: Terrain Tiles (AWS Open Data, terrarium). Küsten, Seen, Flüsse, Grenzen: Natural Earth 1:10 Mio. (gemeinfrei).
Vorher die Dateien ne_10m_{land,lakes,rivers_lake_centerlines,admin_0_boundary_lines_land}.geojson von github.com/nvkelso/natural-earth-vector
als .json in den Arbeitsordner legen. Aufruf: python3 karten.py ARBEITSORDNER ZIELORDNER [name …]
Schreibt je Karte ein webp und karten.json mit der Lage der Orte in Prozent (für Markierungen in HTML)."""
import concurrent.futures as cf
import io
import json
import math
import os
import sys
import urllib.request

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, gaussian_filter

KARTEN = {
    # name: (West, Süd, Ost, Nord, Breite in Pixeln, Zoom der Kacheln, Grenzen, Orte)
    "europa": (-11, 34.2, 41, 59, 1600, 6, True, {"Italien": (12.6, 42.8), "Sizilien": (14.1, 37.55), "Deutschland": (10.2, 51.2), "Frankreich": (2.4, 46.9), "Spanien": (-3.8, 40.2), "Griechenland": (21.9, 39.4), "Türkei": (33.5, 39.2), "Polen": (19.4, 52.1), "Ukraine": (31.3, 49.2), "Mittelmeer": (18.2, 34.9), "Atlantik": (-8.6, 46.2), "Tunesien": (9.4, 35.2)}),
    "sizilien": (11.9, 36.45, 16.0, 38.65, 1400, 9, False, {"Ätna": (14.995, 37.752), "Palermo": (13.36, 38.115), "Catania": (15.087, 37.502), "Messina": (15.55, 38.19), "Syrakus": (15.29, 37.075), "Agrigent": (13.58, 37.31), "Italien (Festland)": (15.93, 38.3)}),
    "asche": (-27, 39.5, 31, 68.5, 1500, 5, True, {"Island": (-18.6, 65.0), "Berlin": (13.4, 52.5)}),  # nach vulkanausbruch/bilder
    "jangtse": (89.5, 21.5, 127, 38.8, 1800, 6, True, {"Chongqing": (106.55, 29.56), "Drei-Schluchten-Damm": (111.0, 30.82), "Wuhan": (114.3, 30.6), "Shanghai": (121.47, 31.23), "Pazifischer Ozean": (125, 27.3), "Hochland von Tibet": (93.5, 33.5), "Quelle": (91.1, 33.45), "Nanjing": (118.8, 32.06)}),
}


def merc(lat):
    return math.degrees(math.asinh(math.tan(math.radians(lat))))


def kachel(ordner, z, x, y):
    pfad = "%s/%d_%d_%d.png" % (ordner, z, x, y)
    if not os.path.exists(pfad):
        u = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/%d/%d/%d.png" % (z, x, y)
        open(pfad, "wb").write(urllib.request.urlopen(u, timeout=30).read())
    a = np.asarray(Image.open(pfad).convert("RGB"), np.float32)
    return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768


def hoehen(ordner, z, w, s, o, n, breite, hoehe):
    t = 2 ** z
    px = lambda lon: (lon + 180) / 360 * t * 256
    py = lambda lat: (180 - merc(lat)) / 360 * t * 256
    x0, x1, y0, y1 = px(w), px(o), py(n), py(s)
    tx, ty = range(int(x0 // 256), int(x1 // 256) + 1), range(int(y0 // 256), int(y1 // 256) + 1)
    feld = np.zeros((len(ty) * 256, len(tx) * 256), np.float32)
    with cf.ThreadPoolExecutor(12) as e:
        for (i, j), a in zip([(i, j) for i in range(len(ty)) for j in range(len(tx))], e.map(lambda q: kachel(ordner, z, *q), [(x, y) for y in ty for x in tx])):
            feld[i * 256:i * 256 + 256, j * 256:j * 256 + 256] = a
    box = (x0 - tx[0] * 256, y0 - ty[0] * 256, x1 - tx[0] * 256, y1 - ty[0] * 256)
    return np.asarray(Image.fromarray(feld).resize((breite, hoehe), Image.BICUBIC, box=box))


def ringe(geo):
    g = geo["geometry"]
    if not g:
        return []
    k = g["coordinates"]
    return {"Polygon": lambda: [k], "MultiPolygon": lambda: k, "LineString": lambda: [[k]], "MultiLineString": lambda: [[r] for r in k]}[g["type"]]()


def stufen(v, ks, fs):
    return np.stack([np.interp(v, ks, [f[i] for f in fs]) for i in range(3)], -1).astype(np.float32)


def zeichne(ordner, ziel, name):
    w, s, o, n, breite, z, grenzen, orte = KARTEN[name]
    f = breite / (o - w)
    hoehe = round((merc(n) - merc(s)) * f)
    P = lambda lon, lat: ((lon - w) * f, (merc(n) - merc(max(min(lat, 84), -84))) * f)
    lade = lambda d: json.load(open("%s/ne_10m_%s.json" % (ordner, d)))["features"]
    h = hoehen(ordner + "/t", z, w, s, o, n, breite, hoehe)
    M = 2  # Umrisse doppelt so groß
    land = Image.new("L", (breite * M, hoehe * M))
    kueste = Image.new("L", land.size)
    zl, zk = ImageDraw.Draw(land), ImageDraw.Draw(kueste)
    drin = lambda r: max(p[0] for p in r) > w - 1 and min(p[0] for p in r) < o + 1 and max(p[1] for p in r) > s - 1 and min(p[1] for p in r) < n + 1
    male = lambda r: [(x * M, y * M) for x, y in (P(p[0], p[1]) for p in r)]
    for datei, fuell in (("land", 255), ("lakes", 0)):
        for geo in lade(datei):
            if datei == "lakes" and (geo["properties"].get("scalerank") or 9) > 5:
                continue
            for poly in ringe(geo):
                for i, r in enumerate(poly):
                    if drin(r):
                        p = male(r)
                        zl.polygon(p, fill=fuell if i == 0 else 255 - fuell)
                        zk.line(p + [p[0]], fill=255, width=3)
    klein = lambda b: np.asarray(b.resize((breite, hoehe), Image.LANCZOS), np.float32) / 255
    m = klein(land)[..., None]
    km = 111.3 * math.cos(math.radians((s + n) / 2)) / f  # Kilometer je Bildpunkt
    gy, gx = np.gradient(gaussian_filter(h, .8))
    k = 0.0028 / km * (1.0 if km > 1 else .55)
    q = 1 / np.sqrt(1 + (gx * k) ** 2 + (gy * k) ** 2)
    schatten = np.clip(.42 + .72 * (gx * k * .55 + gy * k * .62 + .75) * q, .45, 1.22)[..., None]
    la = stufen(np.maximum(h, 0), [0, 80, 300, 800, 1600, 2800, 4200, 6000], [(196, 214, 158), (190, 208, 148), (210, 210, 150), (222, 200, 144), (200, 168, 122), (178, 148, 116), (206, 192, 170), (250, 250, 250)]) * schatten
    ty, tx = np.gradient(gaussian_filter(h, 2))
    see = stufen(-h, [0, 100, 800, 2500, 5000, 8000], [(212, 231, 235), (194, 221, 228), (166, 204, 217), (138, 184, 204), (108, 160, 188), (70, 122, 158)]) * np.clip(1 + (tx + ty) * .0006 / km, .85, 1.1)[..., None]
    bild = see * (1 - m) + la * m
    ab = distance_transform_edt(m[..., 0] < .5)
    for r, a in ((6, .4), (13, .25), (22, .14)):  # Wasserlinien wie in alten Atlanten
        l = (np.clip(1.2 - np.abs(ab - r), 0, 1) * a)[..., None]
        bild = bild * (1 - l) + np.array((44, 92, 122)) * l
    im = Image.fromarray(np.clip(bild, 0, 255).astype(np.uint8)).resize(land.size, Image.LANCZOS)
    d = ImageDraw.Draw(im)
    for geo in lade("rivers_lake_centerlines"):
        e = geo["properties"]
        haupt = name == "jangtse" and (e.get("name_en") or e.get("name") or "") in ("Yangtze", "Chang Jiang", "Jinsha", "Tongtian", "Tuotuo", "Yangtze River")
        if (e.get("scalerank") or 9) > (5 if name == "jangtse" else 6) and not haupt:
            continue
        for poly in ringe(geo):
            if drin(poly[0]):
                d.line(male(poly[0]), fill=(24, 84, 150) if haupt else (92, 146, 186), width=11 if haupt else 3, joint="curve")
    if name == "jangtse":  # Natural Earth endet vor der Trichtermündung
        d.line(male([(119.606, 32.197), (119.85, 32.27), (120.05, 31.98), (120.35, 31.93), (120.65, 32.02), (120.9, 31.8), (121.15, 31.72)]), fill=(24, 84, 150), width=11, joint="curve")
    if grenzen:
        for geo in lade("admin_0_boundary_lines_land"):
            for poly in ringe(geo):
                if drin(poly[0]):
                    d.line(male(poly[0]), fill=(96, 58, 44), width=4, joint="curve")
    im.paste((29, 46, 40), (0, 0), kueste)
    im.resize((breite, hoehe), Image.LANCZOS).save("%s/karte-%s.webp" % (ziel, name), quality=86)
    print(name, breite, hoehe, "km/Pixel %.2f" % km)
    return {"w": breite, "h": hoehe, "orte": {o_: [round(P(*q)[0] / breite * 100, 1), round(P(*q)[1] / hoehe * 100, 1)] for o_, q in orte.items()}}


if __name__ == "__main__":
    ordner, ziel = sys.argv[1:3]
    os.makedirs(ordner + "/t", exist_ok=True)
    pfad = ziel + "/karten.json"
    alle = json.load(open(pfad)) if os.path.exists(pfad) else {}
    for name in sys.argv[3:] or KARTEN:
        alle[name] = zeichne(ordner, ziel, name)
    json.dump(alle, open(pfad, "w"), ensure_ascii=False, indent=1)
