"""Szene Atom: Wolke aus Punkten (mögliche Orte der Elektronen), aufgeschnitten, dann im echten Maßstab hinein bis zum Atomkern.
Längen in 0,1 nm. Nachbaratome stehen an den Stellen aus membran-bauen.py.
    python3 atom.py SZENE.npz ORDNER VON BIS [SCHRITT] [BREITE]        (Bilder 0 bis 209)
"""
import math, os, sys
import numpy as np
from numba import njit
from PIL import Image
from membran import PAPIER, koernung, kugeln, tusche, weich

K, FM = 2, 1e-5                                          # 1 fm = 0,00001 mal 0,1 nm
def lauf(f): return math.exp(math.log(4.6) + (math.log(20 * FM) - math.log(4.6)) * weich((f - 62) / 104.) + math.log(.93) * weich((f - 150) / 90.))      # Bildbreite


@njit(cache=True, fastmath=True)
def punkte(Q, F, G, breite, bild):
    h, w = bild.shape[:2]; D = breite * 1.5
    for i in range(Q.shape[0]):
        zz = D + Q[i, 2]
        if zz < D * .12 or G[i] <= 0: continue
        s = w / breite * D / zz; x, y = w * .5 + Q[i, 0] * s, h * .5 - Q[i, 1] * s; r = w * .00074 * G[i] * min(3., (D / zz) ** 1.2)
        if x < -r or y < -r or x > w + r or y > h + r: continue
        t = min(.88, max(0., .10 + .30 * Q[i, 2] / min(1.3, breite * .5)))
        for v in range(max(0, int(y - r)), min(h, int(y + r) + 2)):
            for u in range(max(0, int(x - r)), min(w, int(x + r) + 2)):
                a = min(1., max(0., r + .5 - math.hypot(u + .5 - x, v + .5 - y))) * (1 - t)
                for c in range(3): bild[v, u, c] += (F[i, c] - bild[v, u, c]) * a


g = np.random.default_rng(12)
def wolke(n, teile):                                     # teile: (Anteil, Radius, Breite, Farbe)
    wahl = g.choice(len(teile), n, p=[t[0] for t in teile]); r0, b, fa = (np.array([t[i] for t in teile]) for i in (1, 2, 3)); r = np.where(r0[wahl] < .1, g.gamma(3, .026, n), np.abs(g.normal(r0[wahl], b[wahl]))); q = g.normal(size=(n, 3)); q /= np.linalg.norm(q, axis=1)[:, None]; return q * r[:, None], fa[wahl] * g.uniform(.85, 1.1, (n, 1))


def bauen(datei):
    d = np.load(datei); HX, HE = d["HX"] - d["HX"][int(d["mg"])], [str(e) for e in d["HE"]]; P, F, W = [], [], []
    q, fa = wolke(300000, [(.10, .05, .03, (.80, .48, .12)), (.50, .52, .085, (.13, .40, .22)), (.40, 1.06, .14, (.36, .62, .32))]); P.append(q); F.append(fa); W.append(np.ones(len(q)))
    for p, e in zip(HX, HE):                             # Nachbarn: 4 Stickstoff-Atome und weiter außen Kohlenstoff
        if e == "Mg" or np.linalg.norm(p[:2]) > 4.6 or e == "H": continue
        fa = dict(N=(.27, .43, .69), O=(.74, .29, .22)).get(e, (.42, .46, .45)); q, fb = wolke(60000, [(.12, .04, .03, fa), (.88, .62, .20, fa)]); P.append(q + p); F.append(fb); W.append(np.full(len(q), 0.))
    P, F, W = (np.concatenate(a).astype("f") for a in (P, F, W)); o = np.argsort(-P[:, 2]); r = np.random.default_rng(3); C = r.normal(size=(24, 3)) * 2
    for _ in range(4000):                                # 24 Kernteilchen dicht gepackt
        v = C[:, None] - C[None]; a = np.linalg.norm(v, axis=2) + np.eye(24) * 9; C += .1 * (v / a[..., None] * np.clip(1.62 - a, 0, 1)[..., None]).sum(1) - .004 * C
    art = np.zeros(24, int); art[np.argsort(C @ [.3, .5, .8] + r.normal(0, 3, 24))[:12]] = 1; print("Kern-Durchmesser", round(2 * np.linalg.norm(C, axis=1).max() + 1.6, 1), "fm"); return P[o], F[o], W[o], g.uniform(.65, 1.3, len(P)).astype("f"), g.random(len(P)), C.astype("f"), art


def bild(S, f, W):
    P, F, M, GR, zuf, C, art = S; H = W * 9 // 16; w, h = W * K, H * K; b = lauf(f); wi = .30 * weich((f - 4) / 90.) ; c, s = math.cos(wi), math.sin(wi); A = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]], "f"); Q = P @ A.T
    auf = weich((f - 14) / 34.); schnitt = np.clip(-Q[:, 2] / .10, 0, 1) * np.clip((1.75 - np.hypot(Q[:, 0], Q[:, 1])) / .1, 0, 1); G = GR * (zuf > auf * schnitt) * np.where(M > 0, 1, .85)
    im = np.tile(PAPIER * 1.03, (h, w, 1)).astype("f"); punkte(Q, F, G.astype("f"), b, im); q = 7.6 * FM / b; e = max(1., .0042 / q); X = (C + .06 * np.sin(f / 24. * 9 + np.arange(72).reshape(24, 3) * 1.7)).astype("f") @ A.T * np.float32(FM / b * 30 * e)      # Kern nie kleiner als ein sichtbarer Punkt
    if f >= 30:                                          # Kernteilchen: 12 Protonen (rot), 12 Neutronen (ocker)
        an = weich((f - 30) / 12.); t = np.full((h, w), 1e4, "f"); nr = np.zeros((h, w), "i4"); fa = np.where(art[:, None] == 1, [[.76, .30, .22]], [[.86, .70, .42]]).astype("f"); kugeln(X, fa, np.full(24, .92 * FM / b * 30 * e * an, "f"), np.arange(1, 25), np.zeros(3, "f"), 45., w / 30., im, t, nr, 1e3, 1e4, PAPIER, np.ones(24, bool))
        if q > .02: im = tusche(im, t, nr, 30., 2, weich((q - .02) / .1), 1e9, .15)
    return koernung(im.reshape(H, K, W, K, 3).mean((1, 3)), f)


if __name__ == "__main__":
    datei, ORT, VON, BIS = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); SCHRITT = int(sys.argv[5]) if len(sys.argv) > 5 else 1; W = int(sys.argv[6]) if len(sys.argv) > 6 else 1280; os.makedirs(ORT, exist_ok=True); S = None
    for f in range(VON, BIS + 1, SCHRITT):
        z = f"{ORT}/f{f:03d}.png"
        if not os.path.exists(z): S = S or bauen(datei); bild(S, f, W).save(z)
