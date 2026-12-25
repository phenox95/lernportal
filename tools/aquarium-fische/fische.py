"""Schritt 2: freigestellte Fotos (Schritt 1, freistellen.py) zu Bildern fürs Aquarium machen.
Größtes Teil behalten, Rand säubern, waagerecht drehen, Kopf nach rechts, 560 Pixel lang, WebP.
Aufruf: python3 tools/aquarium-fische/fische.py <Arbeitsordner>"""
import os
import sys

import cv2
import numpy as np
from PIL import Image

ORT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets/garden/bilder/aquarium/fische-echt")
# Name: (freigestelltes Bild, Kopf im Foto links, Drehung in Grad gegen den Uhrzeigersinn, Sättigung (negativ: vorher Farbstich ausgleichen), Helligkeit)
FISCHE = {
    "clownfisch": ("clown17", True, 0, 1.08, 1.05),
    "doktorfisch": ("doktor64", True, -8, 1.0, 1.0),
    "falterfisch": ("falter15", True, -10, 1.05, 1.0),
    "kaiserfisch": ("kaiser66", False, 0, 1.0, 1.05),
    "fahnenbarsch": ("fahnen77", True, 0, 1.0, 1.0),
    "kugelfisch": ("kugel43", True, 12, 1.0, 1.0),
    "zwergbarsch": ("zwerg8", True, -9, 0.88, 1.0),
    "halfterfisch": ("halfter26", False, 0, -1.0, 1.0),
    "segelflosser": ("gelbdoktor53", False, 0, 1.0, 1.0),
    "picassofisch": ("picasso26", False, 0, 1.0, 1.0),
}


def fertig(pfad, links, grad, satt, hell):
    a = np.array(Image.open(pfad))
    al = a[..., 3]
    n, l, st, _ = cv2.connectedComponentsWithStats((al > 60).astype("uint8"))
    teil = cv2.dilate((l == 1 + st[1:, 4].argmax()).astype("uint8"), np.ones((5, 5)))
    al = al * teil
    # Randfarbe des Fotos entfernen: Farbe aus dem Inneren nach außen ziehen
    d = max(3, a.shape[1] // 260)
    kern = (cv2.erode(al, np.ones((d, d))) > 235).astype("float32")
    rgb = a[..., :3].astype("float32")
    s = d * 1.6
    innen = cv2.GaussianBlur(rgb * kern[..., None], (0, 0), s) / np.maximum(cv2.GaussianBlur(kern, (0, 0), s), 1e-3)[..., None]
    nah = np.clip(cv2.GaussianBlur(kern, (0, 0), s) * 20, 0, 1)
    m = (1 - kern) * nah
    rgb = rgb * (1 - m[..., None]) + innen * m[..., None]
    if satt < 0:                                             # Farbstich des Wassers ausgleichen (Schwarz und Weiß des Tiers als Bezug)
        satt = -satt
        lo, hi = np.percentile(rgb[al > 250], (4, 97), axis=0)
        rgb = (rgb - lo) * 215 / (hi - lo) + 14
    grau = rgb.mean(2, keepdims=True)
    rgb = np.clip((grau + (rgb - grau) * satt) * hell, 0, 255)
    al = np.clip((al.astype("float32") - 40) * 255 / 200, 0, 255)
    im = Image.fromarray(np.dstack([rgb, al]).astype("uint8"), "RGBA").convert("RGBa")   # vormultipliziert: keine Farbsäume beim Verkleinern
    if grad:
        im = im.rotate(grad, Image.BICUBIC, expand=True)
    if links:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im = im.crop(im.getchannel("a").point(lambda v: 255 * (v > 20)).getbbox())
    im = im.resize((560, round(560 * im.height / im.width)), Image.LANCZOS).convert("RGBA")
    return im


if __name__ == "__main__":
    os.makedirs(ORT, exist_ok=True)
    for name, (quelle, *rest) in FISCHE.items():
        pfad = os.path.join(sys.argv[1], "frei_%s.png" % quelle)
        if not os.path.exists(pfad):
            print("fehlt", pfad)
            continue
        im = fertig(pfad, *rest)
        ziel = os.path.join(ORT, name + ".webp")
        im.save(ziel, quality=84, alpha_quality=90, method=6)
        print(name, im.size, os.path.getsize(ziel) // 1024, "KB")
