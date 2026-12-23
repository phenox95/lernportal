"""Einzelbilder für die Animation: Masernvirus und Antikörper mit durchsichtigem Grund (Formen aus szene.py).
    KUGELN=Ordner von membran.py python3 teilchen.py ORDNER   (im Ordner mit den cif.gz-Dateien)"""
import sys, os, numpy as np
ORT = sys.argv[1]; hier = os.path.dirname(os.path.abspath(__file__)); sys.argv = ["", "640", "x"]
exec(open(hier + "/szene.py").read().split("# Antikörper haften")[0])
from PIL import Image
def bild(name, X, F, R, NR, mitte, br, px):
    w = px * 3; s0 = w / br; D = br * 6; b = np.tile(M.PAPIER, (w, w, 1)).astype("f"); ti = np.full((w, w), 1e4, "f"); tn = np.zeros((w, w), "i4")
    M.kugeln(X.astype("f"), F.astype("f"), R.astype("f"), NR, np.array(mitte, "f"), D, s0, b, ti, tn, 1e6, 1e7, M.PAPIER, np.ones(len(X), bool)); b = M.tusche(b, ti, tn, br, 1, 1.0)
    im = M.koernung(b, 1, 0) if not hasattr(b, "save") else b; a = np.asarray(im.convert("RGB")); al = ((tn > 0) * 255).astype("u1"); Image.fromarray(np.dstack([a, al])).resize((px, px), Image.LANCZOS).save(f"{ORT}/{name}.png")
X, F, R, NR = np.concatenate(X), np.concatenate(F), np.concatenate(R), np.concatenate(NR)
bild("virus", X, F, R, NR, VM, 1560., 200)
for k, (a, b) in enumerate(((0, 0), (.5, .3), (1.0, -.3))):                 # Arme nach oben, verschieden gedreht
    ca, sa, cb, sb = np.cos(a), np.sin(a), np.cos(b), np.sin(b); q = np.stack([AK[:, 0] * ca + AK[:, 1] * sa, AK[:, 2] * cb + (AK[:, 1] * ca - AK[:, 0] * sa) * sb, (AK[:, 1] * ca - AK[:, 0] * sa) * cb - AK[:, 2] * sb], 1)
    f = np.tile(np.array((.22, .44, .70), "f"), (len(q), 1)) * (1 + rng.normal(0, .04, (len(q), 1))); bild(f"anti-{k}", q, f, np.full(len(q), 2.3, "f"), np.full(len(q), 7, "i4"), (0, 0, 0), 190., 90)
