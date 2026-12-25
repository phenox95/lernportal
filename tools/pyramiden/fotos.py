#!/usr/bin/env python3
"""Schneidet die Fotos der Reihe Migration (Geo 8) zu und schreibt die Nachweise.
Aufruf: python3 tools/pyramiden/fotos.py <Ordner mit den Originalen, Dateiname = ID aus Open Images>
Die Originale liegen im S3-Speicher open-images-dataset (train/<ID>.jpg oder test/<ID>.jpg), alle CC BY 2.0.
Ergebnis: geografie/klasse-8/migration/bilder/<name>.webp und geografie/klasse-8/migration/quelle/bilder.json"""
import json
import os
import sys

from PIL import Image

REIHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "geografie/klasse-8/migration")
F = "https://www.flickr.com/photos/"
# Name: (Original, Ausschnitt links, oben, rechts, unten, Titel, Urheber, Seite)
FOTOS = {
    "mumbai-bahnsteig": ("da41601150630d82", (250, 100, 1024, 725), "Mumbai Suburban Railway system - Stations", "Jorge Láscar", F + "jlascar/4558356869"),
    "kano-daecher": ("6a4ced9d8959e783", (0, 190, 1024, 768), "Kano Roofs", "Eugene Kim", F + "eekim/2634300443"),
    "klassenraum": ("680b517313b05f29", (100, 0, 1024, 682), "makerere classroom", "OER Africa", F + "oerafrica/7683577136"),
    "schild-alte-menschen": ("e7b2e578bdae85a0", (0, 0, 1024, 768), "Elderly People Street Sign", "Ethan Prater", F + "eprater/3159233339"),
    "delhi-bahnhof": ("16b96a55109df1bb", (200, 0, 1024, 532), "Old Delhi Railway Station", "Varun Shiv Kapur", F + "varunshiv/4143457474"),
    "china-plakate": ("01cfa4e37e3aac53", (120, 0, 924, 640), "have one child", "Jimmie", F + "jimmiehomeschoolmom/3527511671"),
    "lupe-akte": ("b1d78074f78c5a2c", None, "Magnifying glass", "Siri Hardeland", F + "sirihardeland/5432836109"),
    "alte-fotos": ("34e17a1be3550a74", None, "old photos", "Lisa Brank", F + "evilpeach/107445326"),
}


def main(quelle):
    daten = {}
    for name, (datei, box, titel, urheber, seite) in FOTOS.items():
        voll = Image.open(os.path.join(quelle, datei + ".jpg")).convert("RGB")
        im = voll.crop(box) if box else voll
        im.save(os.path.join(REIHE, "bilder", name + ".webp"), quality=80, method=5)
        daten[name] = dict(titel=titel, lizenz="CC BY 2.0", urheber=urheber, seite=seite, w=im.width, h=im.height)
        if im.size != voll.size:
            daten[name]["bearbeitet"] = "Ausschnitt"
    json.dump(daten, open(os.path.join(REIHE, "quelle", "bilder.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


main(sys.argv[1])
