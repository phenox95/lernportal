"""Schritt 1: Fotos von iNaturalist laden und die Fische freistellen (BiRefNet lite als ONNX, läuft ohne Grafikkarte).
Je Foto zwei Durchgänge: erst das ganze Bild, dann nur der Ausschnitt mit dem Fisch (feinerer Rand). Etwa 25 Sekunden je Foto.
Modell (224 MB): https://huggingface.co/onnx-community/BiRefNet_lite-ONNX, onnx/model.onnx
Aufruf: python3 tools/aquarium-fische/freistellen.py <Arbeitsordner> <Pfad zu model.onnx>"""
import os
import sys
import urllib.request

import numpy as np
import onnxruntime as ort
from PIL import Image, ImageOps

RIFF = "https://inaturalist-open-data.s3.amazonaws.com/photos/6928856/original.jpg"
FOTOS = {
    "clown17": "https://inaturalist-open-data.s3.amazonaws.com/photos/265708494/original.jpg",
    "doktor64": "https://inaturalist-open-data.s3.amazonaws.com/photos/454911297/original.jpg",
    "falter15": "https://inaturalist-open-data.s3.amazonaws.com/photos/473229855/original.jpeg",
    "kaiser66": "https://inaturalist-open-data.s3.amazonaws.com/photos/252004756/original.jpg",
    "fahnen77": "https://inaturalist-open-data.s3.amazonaws.com/photos/252003883/original.jpg",
    "kugel43": "https://inaturalist-open-data.s3.amazonaws.com/photos/332683918/original.jpg",
    "zwerg8": "https://inaturalist-open-data.s3.amazonaws.com/photos/602307735/original.jpg",
    "halfter26": "https://inaturalist-open-data.s3.amazonaws.com/photos/311080230/original.jpeg",
    "gelbdoktor53": "https://inaturalist-open-data.s3.amazonaws.com/photos/167690701/original.jpg",
    "picasso26": "https://inaturalist-open-data.s3.amazonaws.com/photos/528449051/original.jpg",
}
ordner, modell = sys.argv[1:3]


def laden(url, name):
    ziel = os.path.join(ordner, name + ".jpg")
    if not os.path.exists(ziel):
        anfrage = urllib.request.Request(url, headers={"User-Agent": "bildsuche/1.0"})
        with open(ziel, "wb") as d:
            d.write(urllib.request.urlopen(anfrage, timeout=90).read())
    return ziel


laden(RIFF, "riff")
optionen = ort.SessionOptions()
optionen.enable_cpu_mem_arena = False                        # sonst reicht der Arbeitsspeicher nicht
optionen.enable_mem_pattern = False
netz = ort.InferenceSession(modell, optionen, providers=["CPUExecutionProvider"])


def maske(im):
    a = np.asarray(im.resize((1024, 1024), Image.LANCZOS), np.float32) / 255
    a = ((a - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype(np.float32)
    y = netz.run(None, {netz.get_inputs()[0].name: a})[-1].squeeze()
    if y.min() < 0 or y.max() > 1.01:
        y = 1 / (1 + np.exp(-y))
    return Image.fromarray((y * 255).astype("uint8")).resize(im.size, Image.LANCZOS)


for name, url in FOTOS.items():
    im = ImageOps.exif_transpose(Image.open(laden(url, name))).convert("RGB")
    m = maske(im)
    b = m.point(lambda v: 255 * (v > 100)).getbbox()
    p = int(.12 * max(b[2] - b[0], b[3] - b[1]))
    aus = im.crop((max(0, b[0] - p), max(0, b[1] - p), min(im.width, b[2] + p), min(im.height, b[3] + p)))
    aus.putalpha(maske(aus))
    aus.save(os.path.join(ordner, "frei_%s.png" % name))
    print(name, aus.size, flush=True)
