"""Bild „Enzym mit Milchzucker“ für den Lernweg „Wer verträgt Milch?“ (Bio 10).

Struktur 1JYN (PDBe): Beta-Galactosidase aus E. coli mit gebundener Laktose.
Alle Atome als Kugeln, Laktose hervorgehoben. Blick in die Tasche des Enzyms.

    curl -o 1jyn.cif https://www.ebi.ac.uk/pdbe/entry-files/download/1jyn.cif
    python3 tools/lernwege/enzym.py 1jyn.cif ziel.webp
"""
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, maximum_filter

RADIUS = {"C": 1.7, "N": 1.55, "O": 1.52, "S": 1.8}
BREITE, HOEHE, FEIN, SICHT = 1200, 720, 2, 92.0  # SICHT: Breite in Ångström

spalten, atome = [], []
for zeile in open(sys.argv[1]):
    if zeile.startswith("_atom_site."):
        spalten.append(zeile.strip().split(".")[1])
    elif zeile.startswith(("ATOM", "HETATM")):
        f = dict(zip(spalten, zeile.split()))
        atome.append((f["group_PDB"], f["label_comp_id"], f["auth_asym_id"], f["type_symbol"],
                      float(f["Cartn_x"]), float(f["Cartn_y"]), float(f["Cartn_z"]), f["label_asym_id"]))

kette = [a for a in atome if a[0] == "ATOM" and a[2] == "A"]
eiweiss = np.array([a[4:7] for a in kette])
zucker = {}
for a in atome:
    if a[1] in ("BGC", "GAL", "LAT", "LBT"):
        zucker.setdefault(a[7], []).append(a)
naechster = min(zucker.values(), key=lambda l: np.linalg.norm(
    eiweiss[:, None] - np.array([a[4:7] for a in l])[None], axis=2).min(0).mean())
laktose = np.array([a[4:7] for a in naechster])
mitte = laktose.mean(0)

# Freie Blickrichtung zur Tasche: Richtung mit den wenigsten Atomen vor dem Zucker
k = np.arange(4000) + 0.5
phi, th = np.pi * (1 + 5 ** 0.5) * k, np.arccos(1 - 2 * k / 4000)
richtungen = np.c_[np.cos(phi) * np.sin(th), np.sin(phi) * np.sin(th), np.cos(th)]
def verdeckt(r):
    v = eiweiss[:, None] - laktose[None]
    t = v @ r
    return ((t > 0) & (np.linalg.norm(v - t[..., None] * r, axis=2) < 1.9)).any(0).sum()
blick = min(richtungen, key=verdeckt)
print("Atome der Laktose:", len(laktose), "verdeckt:", verdeckt(blick))
rechts = np.cross([0.2, 1, 0.1], blick); rechts /= np.linalg.norm(rechts)
dreh = np.array([rechts, np.cross(blick, rechts), blick])

w, h = BREITE * FEIN, HOEHE * FEIN
mass = w / SICHT
punkte = np.vstack([eiweiss, laktose])
radien = np.array([RADIUS.get(a[3], 1.7) for a in kette + naechster])
ziel = mitte * 0.55 + eiweiss.mean(0) * 0.45
p = (punkte - ziel) @ dreh.T
tiefe = np.full((h, w), -1e9, "f4")
farbe = np.zeros((h, w, 3), "f4")
normal = np.zeros((h, w, 3), "f4")
for i, (x, y, z) in enumerate(p):
    r = radien[i] * mass
    cx, cy = w / 2 + x * mass, h / 2 - y * mass
    x0, x1, y0, y1 = max(0, int(cx - r)), min(w, int(cx + r) + 2), max(0, int(cy - r)), min(h, int(cy + r) + 2)
    if x0 >= x1 or y0 >= y1:
        continue
    yy, xx = np.mgrid[y0:y1, x0:x1]
    nx, ny = (xx - cx) / r, (yy - cy) / r
    q = 1 - nx * nx - ny * ny
    nz = np.sqrt(np.clip(q, 0, 1))
    zz = z + nz * radien[i]
    vorn = (q > 0) & (zz > tiefe[y0:y1, x0:x1])
    tiefe[y0:y1, x0:x1][vorn] = zz[vorn]
    normal[y0:y1, x0:x1][vorn] = np.stack([nx, -ny, nz], -1)[vorn]
    farbe[y0:y1, x0:x1][vorn] = (222, 44, 132) if i >= len(kette) else (136, 150, 142)

da = tiefe > -1e8
grund = np.where(da, tiefe, tiefe[da].min() - 6)
schatten = sum(np.clip((gaussian_filter(grund, s * mass) - grund) / t, 0, 1) for s, t in ((1.5, 6), (5, 14))) / 2
licht = np.clip(normal @ np.array([-0.45, 0.55, 0.7]), 0, 1)
bild = farbe * (0.5 + 0.62 * licht[..., None]) * (1 - 0.72 * schatten[..., None])
rand = np.clip((maximum_filter(grund, 5) - grund - 2.5) / 5, 0, 1)
bild *= 1 - 0.55 * rand[..., None]
hinten = np.array([232, 231, 220], "f4") * (1 - 0.3 * gaussian_filter(da.astype("f4"), 2.5 * mass)[..., None])
bild = np.where(da[..., None], bild, hinten)
Image.fromarray(np.clip(bild, 0, 255).astype("u1")).resize((BREITE, HOEHE), Image.LANCZOS).save(sys.argv[2], quality=86)
