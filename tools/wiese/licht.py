#!/usr/bin/env python3
"""Blender-Bild der Wiese fertig machen: python3 licht.py <wiese.png> <wiese.webp>

Verkleinert auf 1600 x 650, hellt auf und gibt dem Himmel (oberes Drittel) mehr Blau."""
import sys, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert("RGB").resize((1600, 650), Image.LANCZOS)).astype(np.float32) / 255
y = np.linspace(0, 1, 650)[:, None]; oben = np.clip((.36 - y) / .06, 0, 1)
a = a ** (1 - .22 * oben - .06)[..., None]
himmel = oben * np.clip((a.min(-1) - .55) / .1, 0, 1)
a = (a + himmel[..., None] * np.array([-.10, -.01, .08])) * 1.04
Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(sys.argv[2], quality=80, method=6)
