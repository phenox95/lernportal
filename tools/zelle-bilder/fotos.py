#!/usr/bin/env python3
"""Schneidet die Fotos für die Präsentationen Bio 7, Die Zelle, zu und schreibt die Nachweise.
Aufruf: python3 tools/zelle-bilder/fotos.py <Ordner mit den Originalen, Dateiname wie in FOTOS>
Quellen: Open Images (Flickr, Dateiname = ID, S3-Speicher open-images-dataset), iNaturalist (i<Foto-Nummer>, S3-Speicher
inaturalist-open-data/photos/<Nummer>/original.jpg) und Wikimedia Commons (thumb.wikimedia.org, langsam abrufen).
Dateien frei-<name>.png sind freigestellt (freistellen.py, Modell U-2-Net, Apache-2.0).
Ergebnis: biologie/klasse-7/zelle/bilder/<name>.webp und biologie/klasse-7/zelle/quelle/bilder.json"""
import json
import os
import sys

from PIL import Image

ZELLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "biologie", "klasse-7", "zelle")
F, I, W = "https://www.flickr.com/photos/", "https://www.inaturalist.org/photos/", "https://commons.wikimedia.org/wiki/File:"
BY2, BY4, CC0, FREI = "CC BY 2.0", "CC BY 4.0", "CC0", "Public domain"
# Name: (Original, Ausschnitt, Titel, Urheber, Lizenz, Seite)
FOTOS = {
    "kork": ("4c48edaca65d18de", (204, 268, 844, 668), "Cork", "Jameson Fink", BY2, F + "jamesonfink/5600617693"),
    "kork-hooke": ("cork", "kork", "Cork, Micrographia, Schem. XI (1665)", "Robert Hooke", FREI, W + "Cork_Micrographia_Hooke.png"),
    "mikroskop-hooke": ("Hooke-microscope.png", None, "Mikroskop, Micrographia (1665)", "Robert Hooke", FREI, W + "Hooke-microscope.png"),
    "mikroskop": ("dd519c2ee4a76db8", (90, 0, 900, 686), "School laboratory microscope", "Siyavula Education", BY2, F + "121935927@N06/13691723024"),
    "wasserpest": ("Cellules_dElodée.JPG", (0, 0, 960, 720), "Cellules d’Elodée", "Toony", "CC BY-SA 3.0", W + "Cellules_d%27Elod%C3%A9e.JPG"),
    "strausseneier": ("3f06b3c6d0663e9f", (260, 240, 780, 580), "Ostrich Eggs", "JeffChristiansen", BY2, F + "jeffchristiansen/13899272729"),
    "fabrik": ("2bea602568995392", (0, 60, 900, 660), "Trona Factory 1", "Omar Bárcena", BY2, F + "omaromar/15400383"),
    "teich": ("54876274ee93e24e", None, "Water Lily", "Jereme Rauckman", BY2, F + "rauckhaus/12095315925"),
    "blattadern": ("6be82bc1228b263d", None, "Leaf Veins, Backyard Leaf, 100x", "Robert Nunnally", BY2, F + "46183897@N00/3316786407"),
    "euglena-1": ("i197899020", (0, 0, 881, 560), "Euglena geniculata", "zookanthos", BY4, I + "197899020"),
    "euglena-2": ("i197899008", None, "Euglena geniculata", "zookanthos", BY4, I + "197899008"),
    "euglena-3": ("i197898999", None, "Euglena geniculata", "zookanthos", BY4, I + "197898999"),
    "pantoffeltier": ("i128479300", (260, 180, 1560, 1880), "Paramecium multimicronucleatum", "Christine Young", BY4, I + "128479300"),
    "pantoffeltier-quer": ("i235142172", (20, 300, 1000, 760), "Paramecium caudatum", "Валерия Ковалева", BY4, I + "235142172"),
    "amoebe": ("i2385726", (40, 50, 360, 290), "Amoeba proteus", "Don Loarie", BY4, I + "2385726"),
    "weide": ("69eae72366587276", (60, 100, 768, 900), "Weeping Willow", "Jim Linwood", BY2, F + "brighton/3640098969"),
    "blatt": ("cfe705485a6115c9", (0, 40, 1024, 616), "leaf", "Bijoy Mohan", BY2, F + "bijoymohan/631110814"),
    "tomaten": ("12f0ca039affa643", (0, 150, 683, 700), "Tomato plant", "Elias Gayles", BY2, F + "elias_daniel/8127933567"),
    "pflanzenlampen": ("8a5a1795c4056072", (0, 0, 660, 530), "Grumman Greenhouse", "R'lyeh Imaging", BY2, F + "radio_free_rlyeh/7055751633"),
    "kerze": ("90d48ce9c79361cc", (60, 100, 700, 1024), "Candle Flame Behind Glass", "Indi Samarajiva", BY2, F + "indi/4210536818"),
    "maus": ("frei-maus.png", None, "Wood Mouse (Apodemus sylvaticus)", "Spencer Wright", BY2, F + "spencer77/6153586825"),
    "minze": ("frei-minze.png", None, "spearmint", "Stacy Spensley", BY2, F + "notahipster/3477075655"),
    "priestley-buch": ("J._Priestley,_Experiments_and_Observations_Wellcome_L0033944.jpg", (47, 30, 899, 1485), "J. Priestley, Experiments and Observations", "Wellcome Collection", BY4, W + "J._Priestley,_Experiments_and_Observations_Wellcome_L0033944.jpg"),
    "blattquerschnitt": ("Bifacial_leaf_cross_section.jpg", (0, 40, 960, 1090), "Bifacial leaf cross section", "Mnolf", "CC BY-SA 3.0", W + "Bifacial_leaf_cross_section.jpg"),
    "seerose": ("2ebfab38745e15eb", None, "Water lily", "David Spender", BY2, F + "dspender/2564236129"),
    "seerose-querschnitt": ("Angiosperm_Leaf_Mesophyll_Arrangement_in_Leaf_Blade_of_Nymphea_(37531059286).jpg", (0, 80, 960, 541), "Leaf Blade of Nymphea", "Berkshire Community College Bioscience Image Library", CC0, W + "Angiosperm_Leaf_Mesophyll_Arrangement_in_Leaf_Blade_of_Nymphea_(37531059286).jpg"),
    "keimlinge": ("c4c833bd7eae3a7d", (60, 380, 980, 980), "Sprouting mung beans", "feli*", BY2, F + "absolut_feli/6955510259"),
    "kartoffeln": ("461bab1cda8201a5", None, "Potatoes", "jamonation", BY2, F + "jamonation/5935031211"),
    "moosglas": ("1aac64ee9368a3d9", (120, 20, 860, 680), "Moss terrarium in a glass sphere", "Gergely Hideg", BY2, F + "85316082@N03/13878317105"),
    "fichten-winter": ("e21ee5cfc37123ae", (0, 0, 1024, 700), "Seven Spruce Golf Course in winter", "Fort Simpson Chamber of Commerce", BY2, F + "fortsimpsonchamber/6455055777"),
    "laubwald-winter": ("978374f5d61cf783", None, "Winter Forest", "Scott Wylie", BY2, F + "scotbot/11337652886"),
    "fichtennadeln": ("41666bc7ee758f4a", (0, 324, 683, 1024), "Spruce", "maciekbor", BY2, F + "maciekbor/2428309902"),
    "buchenblaetter": ("61215b7901d07485", None, "beech01", "DaveBleasdale", BY2, F + "sidelong/5391404824/"),
    "weihnachtsbaum": ("8ed0e63721fe5276", (0, 20, 683, 960), "Christmas Tree 2013", "Andrew E. Russell", BY2, F + "25949441@N02/11446359606"),
}


def main(quelle):
    daten = {}
    ziel = os.path.join(ZELLE, "bilder")
    os.makedirs(ziel, exist_ok=True)
    for name, (datei, box, titel, urheber, lizenz, seite) in FOTOS.items():
        pfad = [p for p in (os.path.join(quelle, datei + x) for x in ("", ".jpg", ".png")) if os.path.exists(p)][0]
        bild = Image.open(pfad).convert("RGBA" if datei.startswith("frei-") else "RGB")
        if box == "kork":  # runder Ausschnitt der Tafel, 8 zu 5 wie das Foto des Korkens
            b, h = bild.size
            box = (int(.045 * b), int(.17 * h), int(.95 * b), int(.17 * h) + int(.905 * b * 5 / 8))
        if box:
            bild = bild.crop(box)
        bild.thumbnail((1200, 1200))
        bild.save(os.path.join(ziel, name + ".webp"), quality=84, method=6)
        daten[name] = {"titel": titel, "lizenz": lizenz, "urheber": urheber, "seite": seite, "w": bild.width, "h": bild.height}
        if box or datei.startswith("frei-"):
            daten[name]["bearbeitet"] = "Ausschnitt" if box else "freigestellt"
    json.dump(daten, open(os.path.join(ZELLE, "quelle", "bilder.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
