"""Fotos für „Der Wald als Zeitzeuge“ (Bio 8) zuschneiden: python3 fotos.py <Ordner mit den Originalen>
Unterordner: oi (Open Images, <Nummer>.jpg), in (iNaturalist, <Fotonummer>.jpg), gr (Wikimedia Commons, Name der Datei, 960 bis 1280 Pixel breit), kw (dasselbe, 500 Pixel)
früher und heute: Beide Fotos zeigen den Glockenturm der Heilandskirche in Sacrow von derselben Seite. Er ist die Marke, an der die Bilder übereinanderliegen."""
import json
import os
import sys

from PIL import Image

ZIEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "biologie", "klasse-8", "lebensraeume", "wald-als-zeitzeuge")
COMMONS = "https://commons.wikimedia.org/wiki/File:"
FLICKR = "https://www.flickr.com/photos/"
INAT = "https://www.inaturalist.org/observations/"
COLIN = ("Colin Smith", "CC BY-SA 2.0")
# Name: (Datei, Ausschnitt oder None, Breite, Titel, Urheber, Lizenz, Seite)
FOTOS = {
    "koenigswald": ("gr/Der_Königswald_am_Sacrower_See.jpg", None, 1200, "Der Königswald am Sacrower See", "Frau Finn", "CC BY-SA 4.0", COMMONS + "Der_K%C3%B6nigswald_am_Sacrower_See.jpg"),
    "forstweg": ("kw/Koenigswald_-_Forstweg_(Forest_Track)_-_geo.hlipp.de_-_34715.jpg", None, 500, "Koenigswald, Forstweg", *COLIN, COMMONS + "Koenigswald_-_Forstweg_(Forest_Track)_-_geo.hlipp.de_-_34715.jpg"),
    "pfuhl": ("kw/Koenigswald_-_Pfuhl_(Woodland_Pool)_-_geo.hlipp.de_-_34712.jpg", None, 500, "Koenigswald, Pfuhl", *COLIN, COMMONS + "Koenigswald_-_Pfuhl_(Woodland_Pool)_-_geo.hlipp.de_-_34712.jpg"),
    "schutzgebiet": ("kw/Koenigswald_-_Naturschutzgebiet_(Nature_Reserve)_-_geo.hlipp.de_-_34711.jpg", (0, 0, 500, 330), 500, "Koenigswald, Naturschutzgebiet", *COLIN, COMMONS + "Koenigswald_-_Naturschutzgebiet_(Nature_Reserve)_-_geo.hlipp.de_-_34711.jpg"),
    "holz": ("kw/Sacrow_-_Luisenberg_-_geo.hlipp.de_-_34664.jpg", (0, 25, 500, 355), 500, "Sacrow, Luisenberg", *COLIN, COMMONS + "Sacrow_-_Luisenberg_-_geo.hlipp.de_-_34664.jpg"),
    "wegstein": ("kw/Koenigswald_-_Wegweiser_(Waymarker)_-_geo.hlipp.de_-_34714.jpg", None, 500, "Koenigswald, Wegweiser", *COLIN, COMMONS + "Koenigswald_-_Wegweiser_(Waymarker)_-_geo.hlipp.de_-_34714.jpg"),
    "baerlauch": ("gr/Wild_garlic_field_at_Sacrower_See.jpg", None, 1100, "Wild garlic field at Sacrower See", "S.Makhin", "CC BY 4.0", COMMONS + "Wild_garlic_field_at_Sacrower_See.jpg"),
    "wald-stumpf": ("oi/0932394c5c2892ba.jpg", None, 1024, "Herbstlicher Waldspaziergang (02)", "Pixelteufel", "CC BY 2.0", FLICKR + "99667320@N06/15859771125"),
    "mischwald": ("oi/7fa49fc8e914422b.jpg", None, 1024, "Autumn, Bonescrew", "Scott Wylie", "CC BY 2.0", FLICKR + "scotbot/11147332846"),
    "kiefernforst": ("oi/0822d6f2496ee2b0.jpg", (0, 40, 1024, 723), 1024, "Pine Trees", "Smabs Sputzer", "CC BY 2.0", FLICKR + "10413717@N08/6224045817"),
    "kronen": ("in/83029982.jpg", (0, 60, 1024, 470), 1024, "Pinus sylvestris", "Alexis Tinker-Tsavalas", "CC BY 4.0", INAT + "52237860"),
    "blick-hoch": ("oi/2ad0e7202ac05ced.jpg", (0, 100, 768, 612), 768, "Treetops at Pacific Spirit Park", "Steve Cavers", "CC BY 2.0", FLICKR + "stevecavers/14833363995"),
    "moos": ("oi/85ed0aca82cc14a9.jpg", (0, 0, 1024, 600), 1024, "Tree Trunk Moss", "Ian....See", "CC BY 2.0", FLICKR + "colstie/4306537592"),
    "jahresringe": ("oi/88a6c9a35c5785c3.jpg", (0, 100, 1024, 783), 900, "wood", "Brian Snelson", "CC BY 2.0", FLICKR + "exfordy/1562076323"),
    "birkenholz": ("oi/318a1d86b5deb84a.jpg", None, 900, "In a Bluebell Wood - 6", "Garry Knight", "CC BY 2.0", FLICKR + "garryknight/14341605430"),
    "humus": ("oi/b2856eed196c4bb7.jpg", (100, 120, 700, 720), 600, "Hiking 15", "Parker Knight", "CC BY 2.0", FLICKR + "rocketboom/17038109995"),
    "jungpflanze": ("oi/cd1c71501984bf04.jpg", (341, 0, 1024, 683), 683, "Sapling in Pine Needles 3", "Tim McNamara", "CC BY 2.0", FLICKR + "33911344@N03/13817027335"),
    "spazieren": ("oi/3679970debb42bf8.jpg", None, 900, "Christmas day walk in the woods", "Photo Monkey", "CC BY 2.0", FLICKR + "photomonkey/15518643414"),
    "weg": ("oi/5350fd704aacaca1.jpg", None, 900, "Rendlesham Forest", "Draco2008", "CC BY 2.0", FLICKR + "draco2008/2726288590"),
    "pilz": ("in/236039404.jpg", None, 800, "Fomes fomentarius", "Oisín", "CC BY 4.0", INAT + "138133191"),
    "hummel": ("in/150333221.jpg", (110, 0, 918, 808), 800, "Bombus pascuorum", "Julius P", "CC BY 4.0", INAT + "90930047"),
    "reh": ("in/470993988.jpg", (170, 0, 853, 683), 683, "Capreolus capreolus", "Dr. Sven Gippner", "CC BY 4.0", INAT + "262127490"),
    "specht": ("in/265011624.jpg", (0, 180, 640, 820), 640, "Dendrocopos major", "Christoph Moning", "CC BY 4.0", INAT + "153437997"),
    "assel": ("in/349441573.jpg", (100, 0, 783, 683), 683, "Porcellio scaber", "Alexis Tinker-Tsavalas", "CC BY 4.0", INAT + "198281575"),
    "spechthoehlen": ("in/751758664.jpg", None, 768, "Dryocopus martius", "Ingmar Gaberle", "CC BY 4.0", INAT + "408918087"),
    "waldlicht": ("gr/Berlin_Kladow_Wald_beim_Gross_Glienicker_See_08.04.2012_18-05-17.jpg", None, 1000, "Berlin Kladow, Wald beim Groß Glienicker See", "Dirk Ingo Franke", "CC BY 3.0", COMMONS + "Berlin_Kladow_Wald_beim_Gross_Glienicker_See_08.04.2012_18-05-17.jpg"),
    "schild-1989": ("gr/Gedenktafel_Deutsche_Teilung_Grenze_Spandau_zu_Grossglienicke.jpg", None, 1000, "Gedenktafel Deutsche Teilung, Grenze Spandau zu Groß Glienicke", "Pemba.mpimaji", "CC BY-SA 3.0", COMMONS + "Gedenktafel_Deutsche_Teilung_Grenze_Spandau_zu_Grossglienicke.jpg"),
    "park-heute": ("gr/Sacrower-See-und-Koenigswald-msu--6756.jpg", None, 1100, "Schlosspark Sacrow", "Matthias Süßen", "CC BY-SA 4.0", COMMONS + "Sacrower-See-und-Koenigswald-msu--6756.jpg"),
    "mauer-1980": ("gr/SacrowKirche1980Nord.png", None, 960, "Heilandskirche in Sacrow 1980", "Michael Cramer", "CC BY-SA 3.0", COMMONS + "SacrowKirche1980Nord.png"),
}

daten = {}


def sichern(im, name, titel, urheber, lizenz, seite, bearbeitet=""):
    im.save(os.path.join(ZIEL, "bilder", name + ".webp"), quality=76, method=6)
    daten[name] = dict(titel=titel, lizenz=lizenz, urheber=urheber, seite=seite, w=im.width, h=im.height)
    if bearbeitet:
        daten[name]["bearbeitet"] = bearbeitet


for name, (datei, feld, breite, titel, urheber, lizenz, seite) in FOTOS.items():
    im = Image.open(os.path.join(sys.argv[1], datei)).convert("RGB")
    if feld:
        im = im.crop(feld)
    if im.width != breite:
        im = im.resize((breite, round(im.height * breite / im.width)), Image.LANCZOS)
    sichern(im, name, titel, urheber, lizenz, seite, "Ausschnitt" if feld else "")

alt = Image.open(os.path.join(sys.argv[1], "gr/SacrowKirche1980Nord.png")).convert("RGB")
alt = alt.resize((round(alt.width * 1.026), round(alt.height * 1.026)), Image.LANCZOS).crop((6, 3, 981, 581))
neu = Image.open(os.path.join(sys.argv[1], "gr/Sacrower-See-und-Koenigswald-msu--6662.jpg")).convert("RGB").crop((79, 191, 1054, 769))
sichern(alt, "frueher", *FOTOS["mauer-1980"][3:], "Ausschnitt")
sichern(neu, "heute", "Schlosspark Sacrow, Blick auf die Heilandskirche", "Matthias Süßen", "CC BY-SA 4.0", COMMONS + "Sacrower-See-und-Koenigswald-msu--6662.jpg", "Ausschnitt")
json.dump(daten, open(os.path.join(ZIEL, "quelle", "bilder.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
