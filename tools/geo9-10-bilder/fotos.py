#!/usr/bin/env python3
"""Schneidet die Fotos für die Präsentationen in Geo 9 (Dunkelflaute, Mini-COP31) und Geo 10 (Globalisierung) zu und schreibt die Nachweise.
Aufruf: python3 tools/geo9-10-bilder/fotos.py <Ordner mit den Originalen, Dateiname = ID aus Open Images>
Die Originale liegen im S3-Speicher open-images-dataset (train, validation oder test/<ID>.jpg), alle CC BY 2.0.
Ergebnis je Reihe: bilder/<name>.webp und quelle/bilder.json. Karte weg-der-jacke.webp: tools/weltkarte-relief.py"""
import json
import os
import sys

from PIL import Image

GEO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "geografie")
F = "https://www.flickr.com/photos/"
# Reihe: Name: (Original, Ausschnitt links, oben, rechts, unten, Titel, Urheber, Seite)
FOTOS = {
    "klasse-9": {
        "windraeder": ("64753f9e88a293fe", (0, 60, 1024, 688), "Wind Turbines", "Roman Boed", F + "romanboed/9284155017"),
        "solar-schnee": ("28cc8be399e919bc", (60, 110, 900, 625), "Solar panels in the snow", "Mike Weston", F + "mikeweston/2211625393"),
        "kraftwerk": ("5062025bd783f4c4", (0, 40, 1024, 683), "RWE Kraftwerk Niederaußem, Dirk Jansen", "campact", F + "campact/16960948837"),
        "strommast": ("f1176e813c1b2c7b", (0, 60, 834, 960), "Pylons in the snow", "Glen", F + "l2f1/5262349546"),
        "e-auto": ("c41b5abf963fa3fa", (60, 60, 984, 660), "Chevy Volt ChargePoint Charging Station", "Steven Depolo", F + "stevendepolo/6450031175"),
        "plenum": ("951dfbe50b756f57", (0, 60, 1024, 681), "Pre-sessional workshop in the main plenary hall", "UNclimatechange", F + "unfccc/5584118675"),
        "kemer": ("39ba85bb02c45603", (60, 60, 1024, 640), "Kemer, Antalya", "Murat Güre", F + "gcg72/13700252855"),
    },
    "klasse-10/globalisierung": {
        "jacke": ("05961f951c695772", (210, 0, 760, 1024), "Polo Country jacket", "Robert Sheie", F + "85546319@N04/14349079313"),
        "feld": ("41832a7eed349ef2", None, "Cotton Harvest", "Kimberly Vardeman", F + "kimberlykv/4083839769"),
        "ernte": ("fa174daa1debb730", None, "Cotton Harvest", "Kimberly Vardeman", F + "kimberlykv/4087951240"),
        "weben": ("c4754baaa2f3d356", None, "Punch-Card Loom", "Danny Howard", F + "dannyman/4739449755"),
        "faerben": ("c57ae8c619c36dd6", (0, 0, 1024, 768), "De Ploeg textiles", "BobMacInnes", F + "lonetown/2855747744"),
        "naehen": ("bead2b2a242e29bd", (0, 130, 1024, 898), "Working on our new denim popover", "Tradlands", F + "tradlands/16698520412"),
        "schiff": ("339de428ada8cf52", None, "Container Ship", "alan miles", F + "alanrmiles/3312687965"),
        "laden": ("57f6bf7b4d698978", (180, 60, 924, 618), "garment rack", "Martha W McQuade", F + "uniform-studio/3833010191"),
        "tragen": ("4863ec1cba8e9dcc", (30, 150, 768, 703), "Vest - with jacket", "Alex Skud Bayley", F + "alexsbayley/7181167406"),
        "altkleider": ("7e28852bfe60be90", (200, 60, 1024, 678), "Glass and old clothes collection point in Aachen", "Peter Köves", F + "peterkoeves/4147452005"),
        "kanal": ("fc8ad05c110f0c88", None, "Snow melt irrigation", "Jeremy Buckingham", F + "62459458@N08/7644960676"),
        "jeans": ("ca31dd7f162e0872", (260, 60, 830, 1010), "Worn Denim", "Jereme Rauckman", F + "rauckhaus/10303055946"),
        "wanne": ("29d8bdf275dd39f2", (0, 100, 1024, 700), "Bathtub", "Daniel Morrison", F + "danielmorrison/309290285"),
        "sneaker": ("4a8aab69703f967c", (60, 40, 960, 715), "VINTAGE NIKE CANVAS SNEAKERS 8", "BIG TOE", F + "85835212@N00/4203287994"),
        "pullover": ("c2783a3a75a7081d", (0, 0, 1024, 768), "Oxford & Fulham Sweater", "m01229", F + "39908901@N06/6882006090"),
        "popcorn": ("851b33d39e14f68b", (104, 0, 920, 612), "Popcorn time!", "Jeff", F + "teknokool/6020135612"),
        "kleiderberg": ("b726cc7f70753d2f", None, "Malaysia, Sabah", "garycycles8", F + "garycycles8/9208602569"),
    },
}


def main(quelle):
    for reihe, fotos in FOTOS.items():
        daten = {}
        for name, (datei, box, titel, urheber, seite) in fotos.items():
            voll = Image.open(os.path.join(quelle, datei + ".jpg")).convert("RGB")
            im = voll.crop(box) if box else voll
            im.save(os.path.join(GEO, reihe, "bilder", name + ".webp"), quality=80, method=5)
            daten[name] = dict(titel=titel, lizenz="CC BY 2.0", urheber=urheber, seite=seite, w=im.width, h=im.height)
            if im.size != voll.size:
                daten[name]["bearbeitet"] = "Ausschnitt"
        json.dump(daten, open(os.path.join(GEO, reihe, "quelle", "bilder.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


main(sys.argv[1])
