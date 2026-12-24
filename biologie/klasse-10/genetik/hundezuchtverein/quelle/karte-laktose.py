#!/usr/bin/env python3
"""Baut die Weltkarte Laktoseintoleranz (Stunde 7) als Bild: Länderfarben über echtem, schattiertem Relief.
Klassen nach dem Schulbuch, S. 139, Material A (schematisch). Umrisse: daten/laender.json (Natural Earth, gemeinfrei),
Relief: assets/garden/bilder/weltkarte-relief.jpg (tools/weltkarte-relief.py). Legende und Alternativtext stehen in laktose/quelle/praesentation.py.
Aufruf im Repo-Stamm: python3 biologie/klasse-10/genetik/hundezuchtverein/quelle/karte-laktose.py"""
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

C1={'Norway','Sweden','Finland','Denmark','Iceland','United Kingdom','Ireland'}
C2={'Canada','United States of America','France','Germany','Netherlands','Belgium','Luxembourg','Switzerland','Austria','Czech Republic','Slovakia','Poland','Hungary','Slovenia','Croatia','Bosnia and Herzegovina','Serbia','Montenegro','Kosovo','Albania','North Macedonia','Bulgaria','Romania','Moldova','Ukraine','Belarus','Lithuania','Latvia','Estonia','Russia','Kazakhstan','Mongolia','Georgia','Armenia','Azerbaijan','Australia','New Zealand'}
C3={'Spain','Portugal','Italy','Greece','Cyprus','Turkish Republic of Northern Cyprus'}
C4={'Morocco','Western Sahara','Algeria','Tunisia','Libya','Egypt','Mauritania','Mali','Niger','Chad','Sudan','Turkey','Syria','Lebanon','Israel','Palestine','Jordan','Iraq','Iran','Saudi Arabia','Kuwait','Qatar','United Arab Emirates','Oman','Yemen','Turkmenistan','Uzbekistan','Kyrgyzstan','Tajikistan','Afghanistan','Pakistan','India','Nepal','Bhutan','Bangladesh','Sri Lanka','Ethiopia','Eritrea','Djibouti','Somalia','Somaliland','Mexico','South Africa','Lesotho','Eswatini','Namibia','Botswana'}
SKIP={'Antarctica','French Southern and Antarctic Lands'}
FARBEN = {1: (176, 224, 200), 2: (58, 158, 138), 3: (52, 116, 176), 4: (98, 96, 178), 5: (47, 36, 96)}
# Die Westsahara fehlt in laender.json (Status umstritten); hier grob nach Natural Earth, damit kein Loch in der Karte bleibt
WESTSAHARA = [(-13.17, 27.67), (-8.67, 27.67), (-8.67, 26), (-12, 26), (-12, 23.45), (-13.1, 22.8), (-13, 21.33), (-16.97, 21.33), (-17.05, 20.8),
              (-16.9, 22), (-16.3, 22.9), (-15.9, 23.7), (-15, 24.6), (-14.8, 25.4), (-14.4, 26.2), (-13.5, 26.7)]
OBEN, UNTEN, LINKS = 83.5, -57, -170  # Ausschnitt; die Karte beginnt bei 170° West, damit Ostsibirien ganz bleibt
ZIEL = "biologie/klasse-10/genetik/bilder/karte-laktose.webp"

relief = Image.open("assets/garden/bilder/weltkarte-relief.jpg").convert("RGB")
B, H = relief.size
FEIN = 2  # Umrisse doppelt so groß zeichnen, dann verkleinern: glatte Kanten


def punkt(lon, lat):
    return (lon + 180) / 360 * B * FEIN, (90 - lat) / 180 * H * FEIN


land, grenzen = Image.new("L", (B * FEIN, H * FEIN)), Image.new("L", (B * FEIN, H * FEIN))
farbe = Image.new("RGB", (B * FEIN, H * FEIN))
zl, zg, zf = ImageDraw.Draw(land), ImageDraw.Draw(grenzen), ImageDraw.Draw(farbe)
for l in [{"n": {"en": "Western Sahara"}, "r": [WESTSAHARA]}] + json.load(open("daten/laender.json"))["laender"]:
    n = l["n"]["en"]
    if n in SKIP:
        continue
    k = 1 if n in C1 else 2 if n in C2 else 3 if n in C3 else 4 if n in C4 else 5
    for ring in l["r"]:
        kk = 5 if n == "France" and min(lo for lo, la in ring) < -30 else k
        quer = any(lo < -150 for lo, la in ring) and any(lo > 150 for lo, la in ring)
        for versatz in ((0, -360) if quer else (0,)):
            p = [punkt((lo + 360 if quer and lo < 0 else lo) + versatz, la) for lo, la in ring]
            zf.polygon(p, fill=FARBEN[kk]); zl.polygon(p, fill=255); zg.line(p + [p[0]], fill=255, width=2)
klein = lambda b: np.asarray(b.resize((B, H), Image.LANCZOS), np.float32)
r = np.asarray(relief, np.float32) / 255
hell = r.mean(2)
grund = np.asarray(relief.convert("L").filter(ImageFilter.GaussianBlur(40)), np.float32) / 255
schatten = np.clip(1 + (hell - grund) * 1.9, .62, 1.38)[..., None]
m, g = klein(land)[..., None] / 255, klein(grenzen)[..., None] / 255
meer = np.array([226, 234, 230], np.float32) * np.clip(1 + (hell - grund) * .5, .93, 1.05)[..., None]
bild = meer * (1 - m) + np.clip(klein(farbe) * schatten, 0, 255) * m
bild = bild * (1 - g * .55 * m) + 250 * g * .55 * m
bild = np.roll(bild, -round((LINKS + 180) / 360 * B), axis=1)
aus = Image.fromarray(np.clip(bild, 0, 255).astype(np.uint8)).crop((0, round((90 - OBEN) / 180 * H), B, round((90 - UNTEN) / 180 * H)))
aus.resize((1800, round(aus.height * 1800 / B)), Image.LANCZOS).save(ZIEL, quality=84)
print(ZIEL, aus.size)
