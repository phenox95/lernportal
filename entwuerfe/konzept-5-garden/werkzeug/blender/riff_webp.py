"""Renders (Hintergrund aus riff.py, Tiere aus fische.py) aus /tmp/riff zuschneiden und als WebP nach bilder/aquarium/ legen.
Gibt die Bildmaße für SPRITES in praes-werkzeuge.js aus (Breite in Bildeinheiten wie bisher, Höhe nach Seitenverhältnis)."""
import os
from PIL import Image

QUELLE = "/tmp/riff"
ZIEL = os.path.join(os.path.dirname(__file__), "..", "..", "bilder", "aquarium")
os.makedirs(os.path.join(ZIEL, "fische"), exist_ok=True)
BREITE = {"clownfisch": 46.8, "riffbarsch": 49.4, "falterfisch": 39.0, "kugelfisch": 42.9,
          "kaiserfisch": 41.6, "fahnenbarsch": 49.4, "qualle": 30.0}

Image.open(os.path.join(QUELLE, "riff-maerchen.png")).convert("RGB").save(
    os.path.join(ZIEL, "riff-maerchen.webp"), "WEBP", quality=80, method=6)
for name, b in BREITE.items():
    im = Image.open(os.path.join(QUELLE, name + ".png")).convert("RGBA")
    box = im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
    rand = 6
    box = (max(0, box[0] - rand), max(0, box[1] - rand), min(im.width, box[2] + rand), min(im.height, box[3] + rand))
    im = im.crop(box)
    im = im.resize((320, round(320 * im.height / im.width)), Image.LANCZOS)
    im.save(os.path.join(ZIEL, "fische", name + ".webp"), "WEBP", quality=85, method=6)
    print('["%s", %.1f, %.1f]' % (name, b, b * im.height / im.width))
