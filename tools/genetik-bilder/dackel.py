"""Fotos für „Mendels erste Regel“ und „Hundezuchtverein, Teil 2“ zuschneiden: python3 dackel.py <Ordner mit den Originalen>
Originale: https://open-images-dataset.s3.amazonaws.com/<Teil>/<Nummer>.jpg (Dateinamen: Nummer bei Open Images)"""
import json
import os
import sys

from PIL import Image

G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "biologie", "klasse-10", "genetik")
FLICKR = "https://www.flickr.com/photos/"
# Name: (Nummer, Ausschnitt, Größe, Titel, Urheber, Seite)
FOTOS = {
    "dackel-kurz": ("ab09482198d41a86", (100, 60, 900, 685), (800, 625), "Dachshund Sitting on Stairs", "Howard Young", "94798824@N00/4025601923"),
    "dackel-lang": ("07a447a00aee8cb6", (80, 55, 976, 755), (800, 625), "主人を待つミニチュアダックスフンド", "Toshihiro Gamo", "dakiny/8735667364"),
    "kopf-kurz": ("76b801c7187ab910", (175, 0, 860, 685), (420, 420), "Odie Dachshund", "Howard Young", "howardoyoung/4272305744"),
    "kopf-lang": ("12397e0f154faea2", (30, 0, 670, 640), (420, 420), "Molly the Dachshund in Her Dog Bed", "Howard Young", "howardoyoung/4342904161"),
    "erbsen": ("0bda465f69a6ec15", (0, 0, 1024, 683), (1024, 683), "Peas", "A Thomas McPunk", "126763824@N06/18674529740"),
}

pfad = os.path.join(G, "quelle", "bilder.json")
daten = json.load(open(pfad, encoding="utf-8"))
for name, (nr, feld, groesse, titel, urheber, seite) in FOTOS.items():
    im = Image.open(os.path.join(sys.argv[1], nr + ".jpg")).convert("RGB")
    ganz = feld == (0, 0) + im.size
    im.crop(feld).resize(groesse, Image.LANCZOS).save(os.path.join(G, "bilder", name + ".webp"), quality=84, method=6)
    daten[name] = dict(titel=titel, lizenz="CC BY 2.0", urheber=urheber, seite=FLICKR + seite, w=groesse[0], h=groesse[1])
    if not ganz:
        daten[name]["bearbeitet"] = "Ausschnitt"
json.dump(daten, open(pfad, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
