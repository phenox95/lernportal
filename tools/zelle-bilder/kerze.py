#!/usr/bin/env python3
"""Kerze aus dem Foto kerze.webp freistellen: kerze-an.webp (mit Flamme) und kerze-aus.webp (nur der Kerzenkörper mit Docht).
Aufruf: python3 tools/zelle-bilder/kerze.py (Foto: Indi Samarajiva, CC BY 2.0, Nachweis in quelle/bilder.json)"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ORT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../biologie/klasse-7/zelle/bilder/")
foto = Image.open(ORT + "kerze.webp").convert("RGB")
W, H = foto.size
a = np.asarray(foto).astype(np.float32)
yy, xx = np.mgrid[:H, :W].astype(np.float32)

# Kerzenkörper: Umriss von Hand, unten aufgehellt, weil das Licht der Flamme dort im Foto endet
maske = Image.new("L", (W * 2, H * 2), 0)
z = ImageDraw.Draw(maske)
z.polygon([(494, 1256), (524, 1530), (720, 1530), (710, 1256)], fill=255)
z.ellipse((494, 1204, 710, 1316), fill=255)
z.ellipse((524, 1500, 720, 1556), fill=255)
koerper = np.asarray(maske.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1))).astype(np.float32) / 255
hell = a.max(2)
mitte = np.array([np.median(hell[y, 285:335]) for y in range(H)], np.float32)
faktor = np.clip(150 / np.maximum(mitte, 24), 1, 4.2)[:, None]
faktor = np.where(yy > 650, faktor, 1)
wachs = np.clip(a * faktor[..., None], 0, 255)

# Flamme: vordere Flammenzunge, Umriss von Hand, weich auslaufend
maske = Image.new("L", (W, H), 0)
ImageDraw.Draw(maske).polygon([(322, 214), (313, 240), (299, 290), (285, 370), (274, 440), (269, 490), (271, 550), (280, 596), (292, 622), (318, 622), (334, 590), (342, 520), (346, 440), (344, 370), (338, 300), (330, 245)], fill=255)
weich = np.asarray(maske.filter(ImageFilter.GaussianBlur(5))).astype(np.float32) / 255
flamme = np.clip(weich * 1.25, 0, 1) * np.clip((hell - 30) / 90, 0, 1)


def speichern(rgb, alpha, name):
    aus = Image.fromarray(np.dstack([rgb, np.clip(alpha, 0, 1) * 255]).astype(np.uint8), "RGBA").crop((200, 190, 420, 790))
    aus.save(ORT + name, quality=88, method=6)

alpha = np.maximum(koerper, flamme)
speichern(np.where((koerper > .5)[..., None] & (flamme < .5)[..., None], wachs, a), alpha, "kerze-an.webp")

# Ohne Flamme: kühleres, dunkleres Wachs, Lichtfleck der Flamme weg, Docht dunkel
grau = wachs.mean(2, keepdims=True)
kalt = np.clip((wachs * .35 + grau * .65) * np.array([1.0, .97, .88], np.float32) * .95, 0, 255)
bild = Image.fromarray(np.dstack([kalt, koerper * 255]).astype(np.uint8), "RGBA").resize((W * 2, H * 2), Image.LANCZOS)
z = ImageDraw.Draw(bild)
z.ellipse((496, 1206, 708, 1314), fill=(150, 142, 124, 255))
z.ellipse((532, 1222, 676, 1298), fill=(112, 106, 93, 255))
z.line([(606, 1262), (602, 1222), (610, 1186), (622, 1170)], fill=(22, 18, 16, 255), width=12, joint="curve")
bild.resize((W, H), Image.LANCZOS).crop((200, 190, 420, 790)).save(ORT + "kerze-aus.webp", quality=88, method=6)
