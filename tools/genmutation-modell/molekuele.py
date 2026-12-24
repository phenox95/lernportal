"""DNA und Hämoglobin aus gemessenen Strukturen (Protein Data Bank, CC0), jede Kugel ein Atom, alles im gleichen Maßstab.
2HBS: Hämoglobin mit der Sichelzell-Mutation, zwei Moleküle haften aneinander. 1BNA: Stück DNA.
    python3 molekuele.py BREITE AUSGABE      (1bna.cif.gz und 2hbs.cif.gz im Arbeitsordner, membran.py aus tools/film-wald-atom im Pfad)"""
import sys, math, json, os
import numpy as np, gemmi
sys.path.insert(0, os.environ.get("KUGELN", "../film-wald-atom")); import membran as M
W, AUS = int(sys.argv[1]), sys.argv[2]; H = W * 9 // 16; K = 2
RAD = dict(C=1.7, N=1.55, O=1.52, S=1.8, P=1.8, FE=1.5); PAPIER = M.PAPIER
rng = np.random.default_rng(3)
def atome(datei):
    s = gemmi.read_structure(datei)[0]; out = []
    for c in s:
        for r in c:
            if r.name in ("HOH", "SO4", "MG"): continue
            for a in r:
                if a.element.name == "H": continue
                out.append((c.name, r.name, r.seqid.num, a.name, a.element.name.upper(), *a.pos.tolist()))
    return out
F, X, R, NR, ORT = [], [], [], [], {}; n = 1
# Hämoglobin
A = atome("2hbs.cif.gz"); P = np.array([a[5:] for a in A]); ch = np.array([a[0] for a in A]); m1, m2 = P[np.isin(ch, list("ABCD"))].mean(0), P[np.isin(ch, list("EFGH"))].mean(0)
val = P[(ch == "H") & np.array([a[2] == 6 and a[1] == "VAL" for a in A])].mean(0)
ex = (m2 - m1) / np.linalg.norm(m2 - m1); q = val - m1; q = q - ex * (q @ ex); ez = -q / np.linalg.norm(q); w = math.radians(38); ey = np.cross(ez, ex); ez, ey = ez * math.cos(w) + ey * math.sin(w), ey * math.cos(w) - ez * math.sin(w); B = np.array([ex, ey, ez]); Q = (P - (m1 + m2) / 2) @ B.T
nei = math.radians(-13); D = np.array([[math.cos(nei), -math.sin(nei), 0], [math.sin(nei), math.cos(nei), 0], [0, 0, 1]]); Q = Q @ D.T + np.array([36, 0, 0])
FA = dict(A=(.80, .62, .47), C=(.74, .55, .41), B=(.70, .36, .27), D=(.64, .30, .23), E=(.83, .67, .52), G=(.78, .60, .46), F=(.74, .41, .31), H=(.68, .34, .26))
for a, p in zip(A, Q):
    i = "ABCDEFGH".index(a[0]); f = np.array(FA[a[0]]) * (1 + dict(O=-.05, N=-.03, S=.06).get(a[4], 0)); nr = i + 1; r = RAD.get(a[4], 1.7)
    if a[1] == "HEM": f = np.array((.42, .05, .07)); nr = 20 + i; r *= 1.05
    if a[0] in "BDFH" and a[2] == 6 and a[1] == "VAL": f = np.array((.98, .80, .16)); nr = 40 + i; r *= 1.35
    X.append(p); F.append(f); R.append(r); NR.append(nr + a[2] * 100 * (1 if a[1] == "HEM" else 0))
Q = np.array(X); ch8 = np.array([a[0] for a in A])
# DNA: Stück aus 1BNA, dreimal übereinander gesetzt (je 12 Paare, Schraube 3,38 je Paar)
N_ = atome("1bna.cif.gz"); P = np.array([a[5:] for a in N_]); c1 = {(a[0], a[2]): p for a, p in zip(N_, P) if a[3] == "C1'"}
mit = np.array([(c1[("A", i)] + c1[("B", 25 - i)]) / 2 for i in range(1, 13)]); ach = np.linalg.svd(mit - mit.mean(0))[2][0]; ach = ach if ach @ (mit[-1] - mit[0]) > 0 else -ach; u = np.cross(ach, [1, 0, 0]); u /= np.linalg.norm(u); v = np.cross(ach, u); L = (P - mit.mean(0)) @ np.array([u, v, ach]).T
BF = dict(DA=(.36, .60, .33), DT=(.86, .62, .20), DG=(.27, .45, .68), DC=(.72, .33, .28)); RG = "P OP1 OP2 O5' C5' C4' O4' C3' O3' C2' C1'".split()
kipp = math.radians(-16); DK = np.array([[math.cos(kipp), -math.sin(kipp), 0], [math.sin(kipp), math.cos(kipp), 0], [0, 0, 1]]); dna = []
for s in (-1, 0, 1):
    w = math.radians(72 * s * 1.0 + 40); c, z = math.cos(w), math.sin(w)
    for a, p in zip(N_, L):
        x, y = p[0] * c - p[1] * z, p[0] * z + p[1] * c; pos = DK @ np.array([x, p[2] + 40.5 * s, y]) + np.array([-88, 0, 0]); rueck = a[3] in RG
        f = np.array((.63, .64, .62)) if rueck else np.array(BF[a[1]]); X.append(pos); F.append(f); R.append(RAD.get(a[4], 1.7)); NR.append((1000 if rueck else 1001 + a[2]) + (50 if a[0] == "B" else 0) + 200 * s); dna.append((rueck, a[2], pos))
X, F, R, NR = np.array(X, "f"), np.array(F, "f"), np.array(R, "f"), np.array(NR, "i4"); NR += 2000
br = 236.; Dk = br * 2.2; m = np.zeros(3, "f"); h, w = H * K, W * K; X[:, 2] *= -1; X[:, 2] *= -1
bild = np.tile(PAPIER, (h, w, 1)).astype("f"); ti = np.full((h, w), 1e4, "f"); nr = np.zeros((h, w), "i4"); s0 = w / br
M.kugeln(X, F, R, NR, m, Dk, s0, bild, ti, nr, 20., 330., PAPIER, np.ones(len(X), bool)); bild = M.tusche(bild, ti, nr, br, 2, 1.)
M.koernung(bild.reshape(H, K, W, K, 3).mean((1, 3)), 1, .007).save(AUS)
def pro(p): s = s0 * Dk / (Dk + p[2]); return round((w / 2 + p[0] * s) / w * 100, 1), round((h / 2 - p[1] * s) / h * 100, 1)
hem = [i for i, a in enumerate(A) if a[1] == "HEM" and a[4] == "FE"]; vis = lambda p: (lambda x, y: float(ti[min(h - 1, max(0, int(y / 100 * h))), min(w - 1, max(0, int(x / 100 * w)))]) - p[2])(*pro(p))
print("Val", pro(Q[(ch8 == "H") & np.array([a[2] == 6 and a[1] == "VAL" for a in A])].mean(0)), [(A[i][0], pro(Q[i]), round(vis(Q[i]), 1)) for i in hem])
print("Hb", pro(Q[np.isin(ch8, list("ABCD"))].mean(0)), pro(Q[np.isin(ch8, list("EFGH"))].mean(0))); print("Paare", [(k, pro(np.mean([d[2] for d in dna if d[1] in (k, 25 - k) and not d[0]][:1] or [[0, 0, 0]], 0))) for k in (3, 6, 9)])
