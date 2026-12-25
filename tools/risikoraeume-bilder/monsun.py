#!/usr/bin/env python3
"""Bilder zum Monsun (Geo 7). Aufruf aus der Repo-Wurzel: python3 tools/risikoraeume-bilder/monsun.py
1. regen-winter.webp und regen-sommer.webp: Niederschlag und Wind über Südasien als Karte. Daten: ERA5-Mittel 1990 bis 2019 aus werkzeuge/monsun/wetter.js,
   Untergrund: assets/garden/bilder/monsun/{trocken,gruen}.webp (beide aus tools/monsun-modell).
2. schnitt-*.webp: Standbilder aus dem Film film-monsun.mp4 für die Übung „Wie entsteht der Regen?“, eines mit zwei Pfeilen. Braucht ffmpeg."""
import base64
import json
import os
import re
import subprocess
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
QUELLE = os.path.join(REPO, "assets/garden/bilder/monsun")
ZIEL = os.path.join(REPO, "geografie/klasse-7/risikoraeume/bilder")
B, H, M = 1600, 1665, 2  # Karte des Modells, 1 Einheit = 2,3125 km, Mitte 80 Grad Ost, 20 Grad Nord
BOX = (345, 215, 1445, 1465)  # Ausschnitt Indien
STUFEN = ((60, (222, 238, 240)), (200, (158, 205, 226)), (600, (74, 146, 194)), (1e9, (22, 70, 134)))
TAGE = 365 / 24


def schrift(gr):
    from fontTools.ttLib import TTFont
    ziel = os.path.join(tempfile.gettempdir(), "andika-karte.ttf")
    if not os.path.exists(ziel):
        f = TTFont(os.path.join(REPO, "assets/fonts/andika-bold.woff2" if os.path.exists(os.path.join(REPO, "assets/fonts/andika-bold.woff2")) else "assets/fonts/andika-regular.woff2"))
        f.flavor = None
        f.save(ziel)
    return ImageFont.truetype(ziel, gr)


def ort(lon, lat):
    la, ph, a, b = np.radians((lon, lat, 80., 20.))
    c = np.arccos(np.sin(b) * np.sin(ph) + np.cos(b) * np.cos(ph) * np.cos(la - a))
    k = c / np.sin(c) * 6371
    return 1950 / 2.3125 + k * np.cos(ph) * np.sin(la - a) / 2.3125, (1900 - k * (np.cos(b) * np.sin(ph) - np.sin(b) * np.cos(ph) * np.cos(la - a))) / 2.3125


def pfeil(d, x, y, u, v, laenge, breite, farbe):
    n = np.hypot(u, v)
    e, q = np.array((u, -v)) / n, np.array((v, u)) / n
    a, z = np.array((x, y)) - e * laenge / 2, np.array((x, y)) + e * laenge / 2
    hals = z - e * breite * 2.6
    d.polygon([tuple(p) for p in (a + q * breite * .3, hals + q * breite * .5, hals + q * breite * 1.5, z, hals - q * breite * 1.5, hals - q * breite * .5, a - q * breite * .3)], fill=farbe)


def regenkarten():
    w = json.loads(re.search(r"MONSUN_WETTER=(\{.*\})", open(os.path.join(REPO, "werkzeuge/monsun/wetter.js"), encoding="utf-8").read()).group(1))
    les = lambda k, n, m: np.frombuffer(base64.b64decode(w[k]), np.uint8).reshape(24, n, m).astype(np.float32)
    regen = 60 * (les("r", 104, 100) / 4 / 64) ** 2  # mm je Tag
    u, v = ((les(k, 26, 25) - 128) / 8 for k in "uv")
    for name, monate, unter in (("winter", (11, 0, 1), "trocken"), ("sommer", (5, 6, 7), "gruen")):
        halb = [m * 2 + i for m in monate for i in (0, 1)]
        s = np.asarray(Image.fromarray(regen[halb].sum(0) * TAGE).resize((B, H), Image.BICUBIC))
        s = gaussian_filter(s, 5)
        print(name, {o: int(s[int(ort(*p)[1]), int(ort(*p)[0])]) for o, p in {"Mumbai": (72.88, 19.07), "Cherrapunji": (91.73, 25.27), "Delhi": (77.2, 28.6)}.items()})
        karte = np.asarray(Image.open(os.path.join(QUELLE, unter + ".webp")).convert("RGB"), np.float32)
        meer = (karte[..., 2] > karte[..., 0] + 8)[..., None]
        grau = karte.mean(-1, keepdims=True)
        farbe = np.zeros_like(karte)
        unten = 0
        for g, f in STUFEN:
            farbe[(s >= unten) & (s < g)] = f
            unten = g
        land = farbe * np.clip(grau / 178, .62, 1.12)
        see = np.array((233, 238, 234), np.float32) * np.clip(grau / 200, .9, 1.04)
        bild = np.where(gaussian_filter(meer[..., 0].astype(np.float32), 1)[..., None] > .5, see, land)
        dunkel = np.clip((95 - grau) / 50, 0, 1)  # Küstenlinie behalten
        bild = bild * (1 - dunkel) + np.array((29, 46, 40)) * dunkel
        im = Image.fromarray(np.clip(bild, 0, 255).astype(np.uint8)).crop(BOX)
        im = im.resize((im.width * M, im.height * M), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        ux, vx = u[halb].mean(0), v[halb].mean(0)
        for i in range(26):
            for j in range(25):
                if (i + j) % 2:
                    continue
                x, y = ((j + .5) * B / 25 - BOX[0]) * M, ((i + .5) * H / 26 - BOX[1]) * M
                st = np.hypot(ux[i, j], vx[i, j])
                iy, ix = int((i + .5) * H / 26), int((j + .5) * B / 25)
                if meer[max(0, iy - 12):iy + 12, max(0, ix - 12):ix + 12].mean() > .85 and st > .8 and 0 < x < im.width and 0 < y < im.height:
                    pfeil(d, x, y, ux[i, j], vx[i, j], 76 + 9 * min(st, 9), 11, (188, 74, 30))
        f = schrift(62)
        for o, p, a in (("Mumbai", (72.88, 19.07), "rm"), ("Cherrapunji", (91.73, 25.27), "rm")):
            x, y = ((q - e_) * M for q, e_ in zip(ort(*p), BOX))
            d.ellipse((x - 17, y - 17, x + 17, y + 17), fill=(29, 46, 40), outline="white", width=6)
            d.text((x - 32, y), o, font=f, fill=(20, 32, 28), anchor=a, stroke_width=9, stroke_fill="white")
        im.resize((im.width * 9 // 20, im.height * 9 // 20), Image.LANCZOS).save(os.path.join(ZIEL, "regen-%s.webp" % name), quality=84)


def standbilder():
    t = tempfile.mkdtemp()
    for name, s in (("trocken", 0), ("wind", 3), ("regen", 9), ("winter", 29)):
        p = os.path.join(t, name + ".png")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(s), "-i", os.path.join(QUELLE, "film-monsun.mp4"), "-frames:v", "1", p], check=True)
        im = Image.open(p).convert("RGB")
        im.save(os.path.join(ZIEL, "schnitt-%s.webp" % name), quality=84)
        if name == "trocken":
            g = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
            d = ImageDraw.Draw(g)
            f = schrift(84)
            for b, x, y, u, v, farbe in (("A", 830, 760, 1, .62, (188, 74, 30)), ("B", 1770, 790, -.75, -.66, (26, 62, 118))):
                pfeil(d, x, y, u, v, 520, 62, "white")
                pfeil(d, x, y, u, v, 480, 46, farbe)
                e = np.array((u, -v)) / np.hypot(u, v)
                x2, y2 = np.array((x, y)) - e * 330
                d.ellipse((x2 - 66, y2 - 66, x2 + 66, y2 + 66), fill=farbe, outline="white", width=8)
                d.text((x2, y2), b, font=f, fill="white", anchor="mm")
            g.resize(im.size, Image.LANCZOS).save(os.path.join(ZIEL, "schnitt-pfeile.webp"), quality=84)


regenkarten()
standbilder()
