"""Hämoglobin einzeln in 6 Drehungen (oben Original, unten mit gelbem Valin) aus 2HBS (CC0): KUGELN=Ordner von membran.py python3 haemoglobin.py AUSGABE.webp"""
import sys, os, numpy as np
ZIEL = sys.argv[1]; hier = os.path.dirname(os.path.abspath(__file__)); sys.argv = ["", "640", "x"]
exec(open(hier + "/molekuele.py").read().split("# DNA: Stück")[0])
from PIL import Image
from scipy.spatial.transform import Rotation as RO
w1 = np.isin(ch8, list("ABCD")); q0 = Q[w1] - Q[w1].mean(0); f0 = np.array(F)[w1]; r0 = np.array(R)[w1]; n0 = np.array(NR)[w1]; PX = 112; aus = Image.new("RGBA", (6 * PX, 2 * PX))
for k in range(6):
    q = q0 @ RO.from_euler("xyz", [(0, 0, 0), (70, 20, 0), (140, -30, 60), (30, 110, 20), (-60, 60, 120), (200, 30, -50)][k], degrees=True).as_matrix().T
    for z in (0, 1):
        f, n, r = f0.copy(), n0.copy(), r0.copy(); g = (n >= 40) & (n < 50)
        if not z: f[g] = (.70, .36, .27); n[g] -= 40; r[g] /= 1.35
        else: r[g] *= 1.5
        w = PX * 4; br = 76.; b = np.tile(M.PAPIER, (w, w, 1)).astype("f"); ti = np.full((w, w), 1e4, "f"); tn = np.zeros((w, w), "i4")
        M.kugeln(q.astype("f"), f.astype("f"), r.astype("f"), (n + 1).astype("i4"), np.zeros(3, "f"), br * 5, w / br, b, ti, tn, 1e6, 1e7, M.PAPIER, np.ones(len(q), bool)); b = M.tusche(b, ti, tn, br, 1, 1.); a = np.asarray(M.koernung(b, 1, 0).convert("RGB"))
        aus.paste(Image.fromarray(np.dstack([a, ((tn > 0) * 255).astype("u1")])).resize((PX, PX), Image.LANCZOS), (k * PX, z * PX))
aus.save(ZIEL, quality=86, method=6)
