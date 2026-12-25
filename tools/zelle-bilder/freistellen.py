#!/usr/bin/env python3
"""Stellt ein Motiv frei: python3 tools/zelle-bilder/freistellen.py <u2net.onnx> <Foto> <ziel.png>
Modell: U-2-Net (Apache-2.0), huggingface.co/BritishWerewolf/U-2-Net, onnx/model.onnx. Braucht onnxruntime, numpy, Pillow."""
import sys

import numpy as np
import onnxruntime
from PIL import Image, ImageFilter

modell, foto, ziel = sys.argv[1:4]
sitzung = onnxruntime.InferenceSession(modell)
bild = Image.open(foto).convert("RGB")
a = np.asarray(bild.resize((320, 320), Image.LANCZOS)).astype("f4") / 255
a = (a / a.max() - [.485, .456, .406]) / [.229, .224, .225]
r = np.squeeze(sitzung.run(None, {sitzung.get_inputs()[0].name: a.transpose(2, 0, 1)[None].astype("f4")})[0])
r = (r - r.min()) / (r.max() - r.min())
maske = Image.fromarray((np.clip((r - .35) / .4, 0, 1) * 255).astype("u1")).resize(bild.size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(1))
bild = bild.convert("RGBA")
bild.putalpha(maske)
bild = bild.crop(maske.point(lambda v: 255 if v > 60 else 0).getbbox())
bild.thumbnail((700, 700))
bild.save(ziel)
