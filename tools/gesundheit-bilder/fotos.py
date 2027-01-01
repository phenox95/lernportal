#!/usr/bin/env python3
"""Schneidet die Fotos für die Präsentationen Bio 9, Gesundheit und Krankheit, zu und schreibt die Nachweise.
Aufruf: python3 tools/gesundheit-bilder/fotos.py <Ordner mit den Originalen, Dateiname wie in FOTOS>
Quellen: Open Images (Flickr, Dateiname = ID, S3-Speicher open-images-dataset) und Wikimedia Commons (thumb.wikimedia.org, langsam abrufen).
Keine erkennbaren Personen: nur Hände, Rücken oder sehr weit weg.
Ergebnis: biologie/klasse-9/gesundheit/bilder/<name>.webp und biologie/klasse-9/gesundheit/quelle/bilder.json"""
import json
import os
import sys

from PIL import Image

REIHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "biologie", "klasse-9", "gesundheit")
F, W = "https://www.flickr.com/photos/", "https://commons.wikimedia.org/wiki/File:"
BY2, FREI = "CC BY 2.0", "Public domain"
# Name: (Original, Ausschnitt, Titel, Urheber, Lizenz, Seite)
FOTOS = {
    "rollstuhl-sport": ("7f2e94832cb54db1", (250, 0, 1024, 576), "A Swedish player on the Paralympics symbol", "Thomas Davies", BY2, F + "thomasdavies88/9375612533"),
    "garten": ("1ae357176fa936c5", None, "team planting", "popofatticus", BY2, F + "barretthall/444874447"),
    "fussball": ("9ed13550db287822", (150, 0, 1024, 656), "Soccer Ball", "Jarrett Campbell", BY2, F + "wjarrettc/4393850108"),
    "balkone": ("c9935decbb4c8244", (0, 128, 1024, 896), "Brown and plastic. Blue and metal.", "Jon Worth", BY2, F + "83015819@N00/19886174872"),
    "park": ("e950e9b7c5fed6e5", None, "Ludington City Park 1", "Doug Coldwell", BY2, F + "22738816@N07/15812677677"),
    "gemuese": ("44cdd8e670b3e50b", (0, 300, 686, 814), "Fresh Vegetables", "ConstructionDealMkting", BY2, F + "constructiondeal_marketing/4463639314"),
    "schreibtisch": ("3b34de2ece02686a", None, "My Desk", "Bill Bradford", BY2, F + "mrbill/30504979"),
    "freunde": ("7e8150d7a161748c", (180, 20, 1024, 653), "Construction Worker", "David D", BY2, F + "104419843@N02/14810166273"),
    "klassenraum": ("4c0a167b86e711a7", (0, 0, 915, 686), "Classroom.", "MIKI Yoshihito", BY2, F + "mujitra/8260317699"),
    "laufen": ("4c3945584bc5c189", (0, 0, 911, 683), "Joggers, Central Park", "vincent desjardins", BY2, F + "endymion120/5484232220"),
    "wecker": ("02db070dfd08ca85", (112, 0, 1024, 683), "Insomnia", "Benjamin Watson", BY2, F + "schnappischnap/8969004201"),
    "inhalator": ("001bd2b02311a445", (0, 60, 752, 960), "Inhaler", "allispossible.org.uk", BY2, F + "wheatfields/3027302566"),
    "taschentuecher": ("1fb6d2817102d292", None, "Tissues", "Jeremy Tenenbaum", BY2, F + "typicalgenius/2387799278"),
    "birkenpollen": ("15862df7bf736c51", (120, 0, 888, 576), "Bjørkepollen, birch pollen", "NTNU, Faculty of Natural Sciences and Technology", BY2, F + "92416586@N05/14160017336"),
    "impfstoff": ("77c12485bbf897ef", None, "Syringe and Vaccine", "NIAID", BY2, F + "niaid/14329622976"),
    "haendewaschen": ("9d3df5eaa22490b7", (180, 120, 1024, 768), "How to use the handwashing station", "SuSanA Secretariat", BY2, F + "gtzecosan/5982447844"),
    "impfung": ("df4a083bd7377bd5", (0, 0, 1024, 900), "Flu Vaccination Grippe", "Daniel Paquet", BY2, F + "danielpaquet/5116253616"),
    "nudelsalat": ("352bc50bba7eb5f4", None, "Pasta salad!", "Heather", BY2, F + "verybadlady/3813528998"),
    "joghurt": ("9fa49541da20b683", None, "Yogurt in a Ceramic Cup", "Chris Waits", BY2, F + "chriswaits/5712024628"),
    "kaese": ("4b6d3c391753e5ce", None, "Cheese Board", "Kimberly Vardeman", BY2, F + "kimberlykv/7231683588"),
    "spruehflasche": ("739f06c22d1f1edb", (0, 100, 763, 1000), "Spray Bottle", "Alisha Vargas", BY2, F + "alishav/3259545450"),
    "hautbakterien": ("922d4e976fbd7142", (0, 200, 787, 790), "Staphylococcus epidermidis Bacteria", "NIAID", BY2, F + "niaid/5613984108"),
    "erde": ("13856f8db1297b29", None, "Planting soil and compost", "Wellington Family Farm", BY2, F + "wellingtonfamilyfarm/8639775118"),
    "schulbus": ("fb09d84d165adb68", None, "School bus", "Kevin Dooley", BY2, F + "pagedooley/2474926476"),
    "schulbusse": ("54969f5f6f724f06", None, "School Bus on Maui", "James Brennan", BY2, F + "james_brennan/19767662239"),
    "schimmel": ("7dc852c3ed0e1759", (0, 60, 1024, 768), "Leben mit Schimmel und Wasserschäden", "GSW Immobilien", BY2, F + "82188336@N02/7531048992"),
    "stethoskop": ("03557be5d5d284fe", None, "Stethoscope", "Tess Watson", BY2, F + "tessawatson/383858154"),
    "stuehle": ("d400f1b90c595e37", (0, 150, 1024, 918), "School Desks", "r reeves", BY2, F + "idogcow/16740375884"),
    "masernvirus": ("Measles_virus.JPG", None, "Measles virus", "CDC, Cynthia S. Goldsmith, William Bellini", FREI, W + "Measles_virus.JPG"),
    "tetanus": ("Clostridium_tetani_01.png", None, "Clostridium tetani", "CDC", FREI, W + "Clostridium_tetani_01.png"),
    "salmonellen": ("SalmonellaNIAID.jpg", None, "Salmonella typhimurium", "Rocky Mountain Laboratories, NIAID, NIH", FREI, W + "SalmonellaNIAID.jpg"),
    "milchsaeurebakterien": ("Lactobacillus_sp_01.png", None, "Lactobacillus sp.", "CDC, Mike Miller", FREI, W + "Lactobacillus_sp_01.png"),
    "darmbakterien": ("EscherichiaColi_NIAID.jpg", None, "E. coli Bacteria", "NIAID", BY2, W + "E._coli_Bacteria_%287316101966%29.jpg"),
}


def main(quelle):
    daten = {}
    ziel = os.path.join(REIHE, "bilder")
    os.makedirs(ziel, exist_ok=True)
    for name, (datei, box, titel, urheber, lizenz, seite) in FOTOS.items():
        pfad = [p for p in (os.path.join(quelle, datei + x) for x in ("", ".jpg", ".png")) if os.path.exists(p)][0]
        bild = Image.open(pfad).convert("RGBA" if datei.startswith("frei-") else "RGB")
        if box:
            bild = bild.crop(box)
        bild.thumbnail((1200, 1200))
        bild.save(os.path.join(ziel, name + ".webp"), quality=84, method=6)
        daten[name] = {"titel": titel, "lizenz": lizenz, "urheber": urheber, "seite": seite, "w": bild.width, "h": bild.height}
        if box or datei.startswith("frei-"):
            daten[name]["bearbeitet"] = "Ausschnitt" if box else "freigestellt"
    json.dump(daten, open(os.path.join(REIHE, "quelle", "bilder.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
