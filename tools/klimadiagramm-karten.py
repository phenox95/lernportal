#!/usr/bin/env python3
"""Zwölf Weltkarten für werkzeuge/klimadiagramm: python3 -I klimadiagramm-karten.py karten.npy ZIELORDNER

karten.npy kommt aus tools/jahreszeiten-modell/karten.py (NASA Blue Marble Next Generation, 2004, 4096 x 2048 je Monat).
Ausschnitt 85° Nord bis 60° Süd, 1440 x 580 Bildpunkte, WebP. Land wird leicht aufgehellt.
"""
import sys
import cv2
import numpy as np

A = np.load(sys.argv[1], mmap_mode="r")
oben, unten = round((90 - 85) / 180 * 2048), round((90 + 60) / 180 * 2048)
for m in range(12):
    b = cv2.resize(np.asarray(A[m, oben:unten]), (1440, 580), interpolation=cv2.INTER_AREA)
    b = (255 * (b / 255.0) ** 0.78).astype(np.uint8)
    cv2.imwrite(f"{sys.argv[2]}/welt-{m + 1:02d}.webp", b[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, 66])
