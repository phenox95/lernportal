#!/usr/bin/env python3
"""Fotos für die fünf älteren Geografie-Stunden (Paket 12) zuschneiden: python3 fotos.py <Ordner mit den Originalen>
oi/<Nummer>.jpg: Open Images (Flickr, CC BY 2.0), die Seite steht jeweils dahinter. g_<Name>: Wikimedia Commons, 1280 Pixel breit.
Schreibt je Stunde bilder/*.webp und quelle/bilder.json. Karte karte-asche.webp (Vulkanausbruch): tools/risikoraeume-bilder/karten.py"""
import json
import os
import sys

from PIL import Image

GEO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "geografie")
F, W, CC = "https://www.flickr.com/photos/", "https://commons.wikimedia.org/wiki/File:", "CC BY 2.0"
ALLAWAY = ("Richard Allaway", CC)
AETNA = "klasse-7/risikoraeume/aetna-tourismus/bilder/"
# Stunde: {Name: (Datei, Ausschnitt oder None, Breite, Titel, Urheber, Lizenz, Seite)}
STUNDEN = {
    "klasse-7/risikoraeume/aetna-tourismus": {
        "busse": (AETNA + "foto-a.jpg", None, 1024, "Mount Etna", *ALLAWAY, F + "geographyalltheway_photos/8154167103"),
        "katze": (AETNA + "kleinkind-muede.jpg", None, 640, "Gähnende Katze", "michael_baltic", CC, F + "michael_baltic/3133548286"),
        "krater": ("oi/329d5bd0.jpg", (0, 150, 1024, 768), 1024, "Mount Etna crater", "Bernt Rostad", CC, F + "brostad/14068048864"),
        "schild": ("oi/bc61793f.jpg", None, 1024, "Mount Etna - Warning Volcanic Ash!", *ALLAWAY, F + "geographyalltheway_photos/8154170335"),
        "schnee": ("oi/e41371ab.jpg", (0, 130, 1024, 768), 1024, "Etna-Volcano-Sicily", "gnuckx", CC, F + "gnuckx/3495549201"),
        "seilbahn": ("oi/fc5a3fc1.jpg", None, 1024, "Mount Etna - the top of the cable car", *ALLAWAY, F + "geographyalltheway_photos/8154182646"),
    },
    "klasse-7/risikoraeume/vulkanausbruch": {
        "asche": ("g_Eyjafjallajokull-April-17.JPG", None, 1280, "Eyjafjallajokull-April-17.JPG", "Árni Friðriksson", "CC BY-SA 3.0", W + "Eyjafjallajokull-April-17.JPG"),
        "glut": ("g_Eyjafjallajökull_major_eruption_20100510.jpg", None, 1280, "Eyjafjallajökull major eruption 20100510", "David Karnå", "CC BY 1.0", W + "Eyjafjallaj%C3%B6kull_major_eruption_20100510.jpg"),
        "hof": ("oi/98880972.jpg", None, 1024, "Iceland Volcano", "Mark Bray", CC, F + "braydawg/8554826085"),
        "fuji": ("oi/be8f29f1.jpg", None, 1024, "Mt. Fuji.", "skyseeker", CC, F + "skyseeker/300856592"),
        "mauna-loa": ("oi/807d2ad9.jpg", (0, 40, 1024, 480), 1024, "Lava flows on the slopes of Mauna Loa", "Roy Luck", CC, F + "royluck/3762678808"),
    },
    "klasse-10/globalisierung/globalisierung-als-netz": {
        "singapur": ("oi/ee380898.jpg", (0, 100, 1024, 768), 1024, "Singapore CBD Beyond the Port", "Ash Kyd", CC, F + "ashkyd/3980665574"),
        "container": ("oi/0c243b25.jpg", None, 1024, "Hong Kong: Containers Terminal Port", "Miran Rijavec", CC, F + "miran/2268102708"),
        "mine": ("oi/8585789c.jpg", None, 1024, "Sunlight and Clouds on the Rock Face at Kennecott Copper Mine", "Phil Scoville", CC, F + "philscoville/3622180977"),
        "handy": ("oi/ef72428a.jpg", (130, 100, 930, 700), 800, "3D printed iPhone 4", "Creative Tools", CC, F + "creative_tools/5217217993"),
        "bangalore": ("oi/15ec9432.jpg", (0, 180, 1024, 768), 1024, "bangalore", "Waag Sarai Exchange Platform", CC, F + "exchange_platform/105772295"),
    },
    "klasse-9/klimawandel/escape-climate-change": {
        "kisten": ("oi/eb911031.jpg", (0, 120, 1024, 768), 1024, "New living room full of moving boxes", "brownpau", CC, F + "brownpau/16943503132"),
        "schloss": ("oi/b0e0dc04.jpg", (0, 60, 768, 1000), 768, "Parental padlock", "rjp", CC, F + "zimpenfish/5655704124"),
        "tresor": ("oi/a2f8a935.jpg", None, 768, "Bank Vault", "Littletowngirl", CC, F + "9610720@N03/3445567628"),
        "brief": ("oi/c3be73e1.jpg", None, 1024, "Back of circa 1855 envelope", "Wystan", CC, F + "70251312@N00/14303647018"),
        "holz": ("oi/8e2a655c.jpg", None, 1024, "Secondhand wooden blocks", "Suzette", CC, F + "suzettesuzette/4963232190"),
    },
    "klasse-9/ressourcen/erneuerbare-energien/heizen-verkehr": {
        "altbau": ("oi/5c069c9b.jpg", None, 1024, "Berlin Kreuzberg - Bergmannstraße", "Oh-Berlin.com", CC, F + "oh-berlin/5471300600"),
        "rohbau": ("oi/5bc10071.jpg", (0, 180, 740, 768), 740, "New apartments, old station", "Matthew Rutledge", CC, F + "rutlo/3422938794"),
        "waermepumpe": ("oi/fa03035e.jpg", (0, 30, 768, 700), 768, "Heat pump wiring and plumbing", "Bryn Pinzgauer", CC, F + "12394349@N06/3376192167"),
        "laden": ("oi/18601389.jpg", None, 1024, "Elektroauto, Reinhardtstraße, Berlin-Mitte", "Steffen Zahn", CC, F + "steffenz/8131485383"),
        "stau": ("oi/b57a5baa.jpg", (0, 180, 640, 700), 640, "traffic jam on i-280", "Steven Damron", CC, F + "sadsnaps/3731785154"),
        "tram": ("oi/ad9fb392.jpg", None, 1024, "Berlin: Spandauer Straße", "Jorge Franganillo", CC, F + "franganillo/16183142635"),
    },
}

if __name__ == "__main__":
    ein = sys.argv[1]
    for stunde, fotos in STUNDEN.items():
        ziel = os.path.join(GEO, stunde)
        for o in ("bilder", "quelle"):
            os.makedirs(os.path.join(ziel, o), exist_ok=True)
        nachweise = {}
        for name, (datei, box, breite, titel, urheber, lizenz, seite) in fotos.items():
            im = Image.open(os.path.join(GEO if datei.startswith("klasse") else ein, datei)).convert("RGB")
            if box:
                im = im.crop(box)
            if im.width > breite:
                im = im.resize((breite, round(im.height * breite / im.width)), Image.LANCZOS)
            im.save(os.path.join(ziel, "bilder", name + ".webp"), quality=80, method=6)
            nachweise[name] = {"titel": titel, "lizenz": lizenz, "urheber": urheber, "seite": seite, "w": im.width, "h": im.height}
            if box:
                nachweise[name]["bearbeitet"] = "Ausschnitt"
        json.dump(nachweise, open(os.path.join(ziel, "quelle", "bilder.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(stunde, len(nachweise))
