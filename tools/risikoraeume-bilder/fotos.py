#!/usr/bin/env python3
"""Schneidet die Fotos der Reihe Risikoräume (Geo 7) zu und schreibt die Nachweise.
Aufruf: python3 tools/risikoraeume-bilder/fotos.py <Ordner mit den Originalen, Dateiname wie in der Liste>
Ergebnis: geografie/klasse-7/risikoraeume/bilder/<name>.webp und geografie/klasse-7/risikoraeume/quelle/bilder.json
Flickr-Fotos kommen aus Open Images (S3-Speicher open-images-dataset, train/<ID>.jpg), Wikimedia-Fotos in 1280 px über thumb.wikimedia.org.
Die Einträge „gerechnet“ in bilder.json (Karten) lässt das Skript stehen."""
import json
import os
import sys

from PIL import Image

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
REIHE = os.path.join(REPO, "geografie/klasse-7/risikoraeume")
F, W = "https://www.flickr.com/photos/", "https://commons.wikimedia.org/wiki/File:"
CC, SA = "CC BY 2.0", "CC BY-SA 2.0"
# Name: (Original, Ausschnitt links, oben, rechts, unten, Titel, Urheber, Lizenz, Seite)
FOTOS = {
    "aetna-haus": ("haus", (14, 90, 1266, 1000), "House in Etna lava", "Alle", SA, W + "House_in_Etna_lava.jpg"),
    "aetna-weinberg": ("5536cd8a", (0, 330, 768, 1024), "Etna Wine Agriturismo", "Neil Weightman", CC, F + "neil_weightman/270110858"),
    "aetna-trauben": ("39aefa33", (0, 0, 1024, 768), "Etna Wine Agriturismo", "Neil Weightman", CC, F + "neil_weightman/270110436"),
    "aetna-nacht": ("f9dbc798", (150, 130, 950, 700), "Fantastic Etna", "Marilena Marchese", CC, F + "marilenamarchese_photography/11650616746"),
    "aetna-catania": ("7e14a469", (0, 0, 1024, 577), "Via Etna", "dom fellowes", CC, F + "domfell/15012034128"),
    "schaf-1": ("50854d33", (80, 0, 953, 582), "Best Lamb Ever", "Mats Lindh", CC, F + "fiskfisk/878569964"),
    "schaf-2": ("59f65491", (0, 90, 1024, 773), "pyscho sheep", "Anthony Easton", CC, F + "pinkmoose/2173744423"),
    "schaf-3": ("0696e47c", (150, 20, 900, 520), "Curious Lamb", "xlibber", CC, F + "xlibber/17363256192"),
    "schaf-4": ("01c152fb", (150, 160, 930, 680), "Lambs", "U.S. Department of Agriculture", CC, F + "usdagov/8723729224"),
    "schaf-5": ("938745a2", (100, 40, 1000, 640), "Mr. Sheep", "Kevin Krejci", CC, F + "kevinkrejci/4814690614"),
    "schaf-6": ("09371cfa", (130, 260, 760, 680), "Black sheep", "tup wanders", CC, F + "tupwanders/3566538964"),
    "schaf-7": ("fa338205", (60, 40, 1000, 667), "Nuzzling Sheep", "Clara S.", CC, F + "pictureclara/4085021600"),
    "schaf-8": ("5dcd8b30", (0, 60, 1024, 743), "Sheep - Melton High Wood", "David Wright", CC, F + "dhwright/13578407475"),
    "schaf-9": ("54d11c2f", (60, 60, 1020, 700), "fat lamb", "Peter Shanks", CC, F + "botheredbybees/1419241651"),
    "tokio-abend": ("58c7b450", (0, 0, 1024, 683), "Tokyo Skyline", "marc emer", CC, F + "capones/8021303712"),
    "tokio-tag": ("bd4105e7", (0, 100, 1024, 768), "Tokyo Tower", "Kentaro Ohno", CC, F + "inucara/4571082846"),
    "tokio-meer": ("05086c2f", (0, 200, 1024, 575), "Sky Deck, Roppongi Hills Mori Tower", "Dick Thomas Johnson", CC, F + "31029865@N06/6841169603"),
    "kobe-strasse": ("7c6acb33", (0, 0, 1024, 679), "Great Hanshin-Awaji Earthquake", "Masahiko OHKUBO", CC, F + "mah_japan/4478740217"),
    "haiti-haus": ("748eba10", (0, 0, 940, 683), "Haiti", "Cambodia4kids.org Beth Kanter", CC, F + "cambodia4kidsorg/4294001146"),
    "haiti-zelte": ("28898767", (0, 60, 1024, 741), "International Medical Surgery Response Team in Haiti", "DVIDSHUB", CC, F + "dvids/4292588119"),
    "haiti-hang": ("cfe280ce", (0, 0, 1024, 683), "Villa Rosa in Port au Prince, Haiti", "Trocaire", CC, F + "trocaire/6633879983"),
    "chile-haus": ("concepcion", (0, 0, 1280, 854), "2010 Chile earthquake - Building destroyed in Concepción", "Claudio Núñez", SA, W + "2010_Chile_earthquake_-_Building_destroyed_in_Concepci%C3%B3n.jpg"),
    "chile-hochhaus": ("b25ab84a", (0, 0, 1024, 768), "terremoto en temuco-intendencia", "Pablo Trincado", CC, F + "pablotrincado/4395913969"),
    "chile-strasse": ("90ad52b1", (0, 60, 1024, 768), "terremoto en temuco", "Pablo Trincado", CC, F + "pablotrincado/4396688100"),
    "indien-strasse": ("34f2956f", (6, 6, 1018, 760), "Flooding in the streets of New Delhi after monsoon rains", "NRDC pix", CC, F + "nrdcpix/6153537927"),
    "indien-trocken": ("90b94bc8", (0, 60, 1024, 768), "Indian rural workers in the dry fields", "Ben Sutherland", CC, F + "bensutherland/3536365794"),
    "indien-reis": ("62489f97", (0, 60, 1024, 768), "Monsoon Magic: Pune/ Poona", "shankar s.", CC, F + "shankaronline/7637917170"),
    "indien-brunnen": ("d0ddde50", (0, 60, 1024, 768), "Visiting Bore Wells near Nadikotkur, India", "Heather Cowper", CC, F + "heatheronhertravels/16588542496/"),
    "china-damm": ("damm", (0, 0, 1280, 795), "Three Gorges Dam, China 2009", "Le Grand Portage, Bearbeitung: Rehman", CC, W + "ThreeGorgesDam-China2009.jpg"),
    "china-schlucht": ("09163870", (0, 0, 1024, 768), "Three Gorges Cruise", "Mulligan Stu", CC, F + "mulliganstu/8260414929"),
    "china-schiff": ("90126dbb", (0, 60, 1024, 702), "Truck traffic on the Yangtze", "!eberhard", CC, F + "91293200@N00/240546093"),
    "china-reisfeld": ("8cb203cf", (0, 0, 1024, 678), "Shaxi, Yunnan", "Nick", CC, F + "34517490@N00/20333870003"),
    "china-terrassen": ("a86b96f3", (0, 90, 1024, 768), "Irrigation fields, Yunnan, China", "Global Water Forum", CC, F + "globalwaterforum/7746269384/"),
    "china-altstadt": ("linhai", (0, 0, 1280, 960), "Flood in ZheJiang LinHai", "Gilbert Han", "CC BY-SA 4.0", W + "Flood_in_ZheJiang_LinHai.jpg"),
    "china-bach": ("lanxi", (0, 100, 1280, 960), "201406 Flood in Lingdong, Lanxi", "MNXANL", "CC BY-SA 4.0", W + "201406_Flood_in_Lingdong,_Lanxi.jpg"),
}


def main(quelle):
    pfad = os.path.join(REIHE, "quelle", "bilder.json")
    alt = json.load(open(pfad, encoding="utf-8")) if os.path.exists(pfad) else {}
    daten = {k: v for k, v in alt.items() if v.get("gerechnet")}
    for name, (datei, box, titel, urheber, lizenz, seite) in FOTOS.items():
        voll = Image.open(os.path.join(quelle, datei + ".jpg")).convert("RGB")
        im = voll.crop(box)
        if name.startswith("schaf"):
            im = im.resize((600, 400), Image.LANCZOS)
        im.save(os.path.join(REIHE, "bilder", name + ".webp"), quality=80, method=5)
        daten[name] = dict(titel=titel, lizenz=lizenz, urheber=urheber, seite=seite, w=im.width, h=im.height)
        if box != (0, 0) + voll.size:
            daten[name]["bearbeitet"] = "Ausschnitt"
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    json.dump(daten, open(pfad, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


main(sys.argv[1])
