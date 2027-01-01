"""Lädt die Fotos (Open Images, CC BY 2.0), die Holzoberfläche (Poly Haven, CC0) und die Schrift Andika in den aktuellen Ordner.
Urheber und Adressen: biologie/klasse-9/nervensystem/quelle/bilder.json"""
import json, os, sys, urllib.request
from fontTools.ttLib import TTFont
FOTOS = "29c74a4c7bc7b60e 00688065e9534392 005cc1a30d8029f9 7fc0230d52501fb8 22deedaf203d1221 06ec7c0ae457b4f4 0252e1bb567f3687 aa058343886ada8d 2bc2fcf0db9a2b05".split()


def hole(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})).read()


os.makedirs("roh", exist_ok=True)
for i in FOTOS:
    for teil in ("train", "validation", "test"):
        try:
            open("roh/%s.jpg" % i, "wb").write(hole("https://open-images-dataset.s3.amazonaws.com/%s/%s.jpg" % (teil, i))); break
        except urllib.error.HTTPError:
            continue
open("holz.jpg", "wb").write(hole(json.loads(hole("https://api.polyhaven.com/files/ash_veneer"))["Diffuse"]["2k"]["jpg"]["url"]))
f = TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets/fonts/andika-regular.woff2")); f.flavor = None; f.save("andika.ttf")
