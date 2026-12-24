"""Schneidet die Fotos zu, rechnet die Rot-Grün-Sehschwäche und setzt die Blutbilder. Vorher laden.py, Aufruf im selben Ordner.
Rot-Grün-Sehschwäche: vollständige Deuteranopie nach Machado, Oliveira, Fernandes (2009), gerechnet in linearem RGB.
Blutbilder: gerechnete Zellen aus assets/garden/bilder/genmutation/zellen.webp (Modellseite Genmutation)."""
import json
import os
import random

import numpy as np
from PIL import Image

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
ZIEL = os.path.join(REPO, "biologie/klasse-10/genetik/bilder")
NACHWEIS = os.path.join(REPO, "biologie/klasse-10/genetik/quelle/bilder.json")
F, I = "https://www.flickr.com/photos/", "https://www.inaturalist.org/observations/"
# Name: Ausschnitt (links, oben, rechts, unten), größte Breite, Titel, Urheber, Lizenz, Seite
FOTOS = {
    "labradore": ((0, 20, 1024, 768), 1024, "still playing", "Corrie Barklimore", "CC BY 2.0", F + "corrieb/1183920774"),
    "welpe-schwarz": ((180, 30, 880, 730), 420, "Puppy Belle", "Kevin Tostado", "CC BY 2.0", F + "tostie14/34095624"),
    "welpe-weiss": ((185, 20, 846, 681), 420, "Easter pup", "Martin Thomas", "CC BY 2.0", F + "martin_thomas/3442427730"),
    "hund-saeugt": ((0, 0, 1024, 768), 1024, "Erschöpft aber zufrieden....", "Dirk Verweyen", "CC BY 2.0", F + "dirkverweyen/1997968455"),
    "daumen": ((0, 40, 800, 629), 800, "thumbs up", "Sarah Reid", "CC BY 2.0", F + "sarahreido/3120877348"),
    "obst": ((0, 210, 1024, 768), 1024, "Marché Côte-des-Neiges - pommes", "abdallahh", "CC BY 2.0", F + "husseinabdallah/2254136118"),
    "milch": ((120, 60, 1024, 768), 904, "Banana Bread", "Neil Conway", "CC BY 2.0", F + "neilconway/3283428347/"),
    "kuh": ((60, 60, 860, 560), 800, "Like, Moooo... and stuff!", "amateur photography by michel", "CC BY 2.0", F + "119886413@N05/19190298890"),
    "kamele": ((180, 120, 1024, 540), 844, "Herd of Camels", "Magic Nights Book", "CC BY 2.0", F + "74561832@N04/6773175559"),
    "strand": ((0, 140, 1024, 768), 1024, "Santa Monica Beach", "Simon Shek", "CC BY 2.0", F + "simon_shek/3824794408"),
    "babyfuss": ((14, 40, 1006, 610), 992, "(00)", "Ana_Cotta", "CC BY 2.0", F + "ana_cotta/4500880568"),
    "kopierer": ((40, 0, 1000, 640), 960, "Samsung SCX-3405FW Printer 9", "Vernon Chan", "CC BY 2.0", F + "vernieman/7424900044"),
    "erbse-violett": ((120, 130, 720, 730), 600, "Pisum sativum", "Bob Walker", "CC BY 4.0", I + "110006250"),
    "erbse-weiss": ((60, 200, 660, 800), 600, "Pisum sativum", "Daniel Heras González", "CC BY 4.0", I + "72188232"),
    "reis": ((0, 60, 1000, 560), 800, "Oryza sativa", "Artem Abdukakharov", "CC BY 4.0", I + "402730888"),
    "muecke": ((60, 90, 1024, 740), 964, "Anopheles", "fuzzyspider", "CC BY 4.0", I + "108961487"),
}


def speichern(im, name, qualitaet=82):
    im.save(os.path.join(ZIEL, name + ".webp"), quality=qualitaet, method=6)


def farbsehen(im):
    m = np.array([[.367322, .860646, -.227968], [.280085, .672501, .047413], [-.011820, .042940, .968881]], np.float32)
    a = np.asarray(im, np.float32) / 255
    lin = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4) @ m.T
    lin = lin.clip(0, 1)
    return Image.fromarray(((np.where(lin <= .0031308, lin * 12.92, 1.055 * lin ** (1 / 2.4) - .055)) * 255 + .5).astype(np.uint8))


def blut(form, saat):
    """form 0 = rund, 7 = Sichel. Zellen in drei Tiefen, hinten blasser."""
    bogen = Image.open(os.path.join(REPO, "assets/garden/bilder/genmutation/zellen.webp"))
    b = Image.new("RGB", (900, 600), (250, 238, 226))
    rnd, orte = random.Random(saat), []
    for tiefe, zahl, gr, deck in ((0, 16, 110, .4), (1, 16, 170, 1)):
        for _ in range(zahl):
            for _ in range(200):
                x, y = rnd.uniform(-10, 910), rnd.uniform(-10, 610)
                if all(t != tiefe or (x - u) ** 2 + (y - v) ** 2 > (gr * .92) ** 2 for t, u, v in orte):
                    break
            else:
                continue
            orte.append((tiefe, x, y))
            s, z = rnd.randrange(16), (form if form == 0 else rnd.choice((6, 7, 7)))
            zelle = bogen.crop((s * 160, z * 160, s * 160 + 160, z * 160 + 160)).rotate(rnd.uniform(0, 360), Image.BICUBIC, expand=True)
            zelle = zelle.resize((round(zelle.width * gr / 105), round(zelle.height * gr / 105)), Image.LANCZOS)
            zelle.putalpha(zelle.getchannel("A").point(lambda w, d=deck: int(w * d)))
            b.paste(zelle, (round(x - zelle.width / 2), round(y - zelle.height / 2)), zelle)
    return b


os.makedirs(ZIEL, exist_ok=True)
daten = {}
for name, (box, breite, titel, urheber, lizenz, seite) in FOTOS.items():
    im = Image.open("roh/%s.jpg" % name).convert("RGB").crop(box)
    if im.width > breite:
        im = im.resize((breite, round(im.height * breite / im.width)), Image.LANCZOS)
    speichern(im, name)
    daten[name] = {"titel": titel, "lizenz": lizenz, "urheber": urheber, "seite": seite, "w": im.width, "h": im.height, "bearbeitet": "Ausschnitt"}
    if name == "obst":
        speichern(farbsehen(im), "obst-rot-gruen")
        daten["obst-rot-gruen"] = dict(daten[name], bearbeitet="Ausschnitt, Farben umgerechnet")
speichern(blut(0, 4), "blut-rund")
speichern(blut(7, 9), "blut-sichel")
json.dump(daten, open(NACHWEIS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
