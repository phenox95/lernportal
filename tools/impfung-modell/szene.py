"""Masernvirus, Antikörper und Rand einer Gedächtniszelle. Eiweiße aus gemessenen Strukturen (Protein Data Bank, CC0):
1IGT Antikörper, 2RKC Hämagglutinin, 5YXW Fusionseiweiß. Hülle, Anordnung und Stiele sind nachgebaut.
    python3 szene.py BREITE AUSGABE [KUGELN=Ordner von membran.py]"""
import sys, math, os
import numpy as np, gemmi
sys.path.insert(0, os.environ.get("KUGELN", "../film-wald-atom")); import membran as M
W, AUS = int(sys.argv[1]), sys.argv[2]; H = W * 9 // 16; K = 2; rng = np.random.default_rng(7)
def lesen(d, ketten=None):
    p = [(a.pos.tolist(), c.name) for c in gemmi.read_structure(d)[0] if not ketten or c.name in ketten for r in c if r.name != "HOH" for a in r if a.element.name != "H"]; return np.array([q[0] for q in p], "f"), np.array([q[1] for q in p])
X, F, R, NR = [], [], [], []; nr = [10]
def dazu(p, farbe, r=1.9, einz=True):
    n = len(p); f = np.tile(np.array(farbe, "f"), (n, 1)) * (1 + rng.normal(0, .035, (n, 1))); X.append(p.astype("f")); F.append(np.clip(f, 0, 1)); R.append(np.full(n, r, "f")); nr[0] += 1; NR.append(np.full(n, nr[0], "i4"))
def basis(z, dreh):                                       # Drehung, die z-Achse auf Richtung z legt
    z = z / np.linalg.norm(z); a = np.cross(z, [0, 1, .3]); a /= np.linalg.norm(a); b = np.cross(z, a); c, s = math.cos(dreh), math.sin(dreh); return np.array([a * c + b * s, -a * s + b * c, z])
def achse(p, oben):                                       # Hauptachsen, längste nach z, "oben" zeigt nach +z
    q = p - p.mean(0); v = np.linalg.svd(q[::7], full_matrices=False)[2]; B = np.array([v[1], v[2], v[0]]); B[1] = np.cross(B[2], B[0]); q = q @ B.T
    return q
# Antikörper: Fc nach -z, Arme nach +z
A, k = lesen("1igt.cif.gz"); fc = np.isin(k, ["E", "F"]); m = A.mean(0); fuss = A[fc].mean(0); z = (m - fuss) / np.linalg.norm(m - fuss); arme = A[(k == "A")].mean(0) - A[(k == "C")].mean(0); x = arme - z * (arme @ z); x /= np.linalg.norm(x); AK = (A - m) @ np.array([x, np.cross(z, x), z]).T; print("Ak", AK.min(0), AK.max(0))
HK = achse(lesen("2rkc.cif.gz")[0], 1); FK = achse(lesen("5yxw.cif.gz")[0], 1); print("H", len(HK), HK.max(0) - HK.min(0), "F", len(FK), FK.max(0) - FK.min(0))
HK = HK[:, [1, 0, 2]] if False else HK
# Virus
RV, VM = 560., np.array([-540., 0., 0.]); n = 84000; i = np.arange(n) + .5; ph = np.arccos(1 - 2 * i / n); th = math.pi * (1 + 5 ** .5) * i
u = np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], 1); well = 1 + .012 * np.sin(u[:, 0] * 5 + 1) + .014 * np.sin(u[:, 1] * 4) + .01 * np.sin(u[:, 2] * 6); vo = u[:, 2] < .35                       # Kamera schaut entlang +z, vorne ist kleines z
dazu((VM + u * RV * well[:, None] + rng.normal(0, 1.4, (n, 3)))[vo], (.80, .73, .55), 5.2)
ns = 210; i = np.arange(ns) + .5; ph = np.arccos(1 - 2 * i / ns); th = math.pi * (1 + 5 ** .5) * i; us = np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], 1); us += rng.normal(0, .035, us.shape); us /= np.linalg.norm(us, axis=1)[:, None]; HV = []
for j, z in enumerate(us):
    if z[2] > .42: continue
    h = j % 3 != 0; q = HK if h else FK; B = basis(z, rng.uniform(0, 6.28)); lang = q[:, 2].max(); ab = 42 if h else 8
    if h:                                                 # Kopf quer auf einem Stiel
        q = q[:, [0, 2, 1]]; lang = q[:, 2].max(); t = np.linspace(0, ab + 6, 26); st = np.concatenate([np.stack([6 * np.cos(t * .22 + a), 6 * np.sin(t * .22 + a), t], 1) for a in (0, 1.57, 3.14, 4.71)]); dazu(VM + z * RV + st @ B, (.66, .33, .24), 3.4)
    p = q + np.array([0, 0, lang + ab]); dazu(VM + z * RV + p @ B, (.78, .36, .25) if h else (.88, .62, .28), 2.1)
    if h: HV.append((z, VM + z * (RV + lang * 2 + ab)))
print("Stacheln", len(HV))
# Antikörper haften mit den Armen am Virus
blau = [(.27, .47, .70), (.33, .54, .76), (.23, .41, .62)]; HV.sort(key=lambda a: a[1][2]); wahl = [q for q in HV if q[0][0] > -.25 and q[0][2] < .15]; frei = []; akp = []
for z, sp in wahl:
    if any(np.linalg.norm(sp - f) < 170 for f in frei) or len(frei) >= 15: continue
    frei.append(sp); r = z + rng.normal(0, .22, 3); r /= np.linalg.norm(r); B = basis(-r, rng.uniform(0, 6.28)); q = AK * np.array([1, 1, 1]); arm = np.array([AK[k == "A"].mean(0)[0] * 1.25, 0, AK[:, 2].max()]); p = (q - arm) @ B + sp - z * 6; dazu(p, blau[len(frei) % 3], 2.1); akp.append((p.mean(0)))
# freie Antikörper
for c in ((330, 520, -60), (420, 60, 60), (330, -360, -160), (170, 640, 40), (60, -640, 60), (480, 300, -140), (420, -620, 30), (300, 260, 260), (560, -160, 200), (-1130, 560, 0), (-1120, -600, 60), (250, -150, 300)):
    B = basis(rng.normal(size=3), rng.uniform(0, 6.28)); p = AK @ B + np.array(c, "f"); dazu(p, blau[int(rng.integers(3))], 2.1); akp.append(p.mean(0))
# Gedächtniszelle: riesige Kugel, nur der Rand ist zu sehen
RZ, ZM = 2600., np.array([3240., -260., 600.]); lim = 1300
g = 6.6; yy, zz = np.meshgrid(np.arange(-lim, lim, g), np.arange(-900, 1500, g)); yy = yy + rng.normal(0, 1.6, yy.shape); zz = zz + rng.normal(0, 1.6, zz.shape); d = RZ ** 2 - (yy) ** 2 - (zz - 0) ** 2
def zell(y, z): return ZM[0] - np.sqrt(np.maximum(RZ ** 2 - (y - ZM[1]) ** 2 - (z - ZM[2]) ** 2, 0)) + 16 * np.sin(y / 95.) * np.sin(z / 120. + 1) + 9 * np.sin(y / 41. + z / 60.)
p = np.stack([zell(yy, zz), yy, zz], -1).reshape(-1, 3); dazu(p, (.66, .66, .74), 5.4); rz = []
for _ in range(400):
    if len(rz) >= 40: break
    y, z = rng.uniform(-760, 760), rng.uniform(-420, 260); q = np.array([zell(y, z), y, z])
    if any(np.linalg.norm(q - o) < 150 for o in rz): continue
    rz.append(q); no = q - ZM; no /= np.linalg.norm(no); no += rng.normal(0, .12, 3); B = basis(no, rng.uniform(0, 6.28)); p = (AK - np.array([0, 0, AK[:, 2].min() - 14])) @ B + q; dazu(p, (.20, .36, .58), 2.1); t = np.linspace(-6, 20, 14); dazu(q + np.stack([5 * np.cos(t), 5 * np.sin(t), t], 1) @ B, (.20, .36, .58), 3.2)
for _ in range(150):                                      # andere Eiweiße in der Zellhaut
    y, z = rng.uniform(-900, 900), rng.uniform(-600, 900); q = np.array([zell(y, z), y, z]); s = rng.uniform(10, 24); v = rng.normal(size=(90, 3)); v = v / np.linalg.norm(v, axis=1)[:, None] * rng.random((90, 1)) ** .33 * s * np.array([.7, 1, 1]); dazu(q + v, [(.58, .62, .52), (.70, .58, .60), (.55, .57, .68)][int(rng.integers(3))], 4.2)
X, F, R, NR = np.concatenate(X), np.concatenate(F), np.concatenate(R), np.concatenate(NR); print(len(X), "Kugeln")
br = 2450.; D = br * 1.7; m = np.array([-30., 0., -100.], "f"); w, h = W * K, H * K; s0 = w / br; bild = np.tile(M.PAPIER, (h, w, 1)).astype("f"); ti = np.full((h, w), 1e4, "f"); tn = np.zeros((h, w), "i4")
M.kugeln(X, F, R, NR, m, D, s0, bild, ti, tn, 60., 1500., M.PAPIER, np.ones(len(X), bool)); bild = M.tusche(bild, ti, tn, br, 1, .9); M.koernung(bild.reshape(H, K, W, K, 3).mean((1, 3)), 1, .007).save(AUS)
def pro(p): s = s0 * D / (D + p[2] - m[2]); return round(float((w / 2 + (p[0] - m[0]) * s) / w * 100), 1), round(float((h / 2 - (p[1] - m[1]) * s) / h * 100), 1)
print("Ak", [pro(a) for a in akp]); print("Rez", [pro(a) for a in rz]); print("Stachel", [pro(a[1]) for a in HV[:14]])
