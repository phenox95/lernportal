"""Szene Membran bis Molekül: eine einzige Fahrt vom Stapel (190 nm breit) bis zum Magnesium-Atom (0,46 nm breit).
Eiweiße, Farbstoffe und Fette aus membran-bauen.py, jede Kugel ist ein Atom an der gemessenen Stelle. Längen in 0,1 nm.
    python3 membran.py SZENE.npz ORDNER VON BIS [SCHRITT] [BREITE]        (Bilder 0 bis 303)
"""
import math, os, sys
import numpy as np
from numba import njit
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom

weich = lambda t: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., t)))
PAPIER = np.array([.895, .905, .86], "f"); TINTE = np.array([.10, .14, .12], "f"); K = 2; N_BILD = 304
ALT = {"C": ((.37, .41, .40), 1.02), "H": ((.93, .93, .89), .66), "O": ((.74, .29, .22), 1.0), "N": ((.27, .43, .69), 1.02), "Mg": ((.33, .62, .27), 1.22)}


@njit(cache=True, fastmath=True)
def kugeln(X, F, R, NR, m, D, s0, bild, tiefe, nr, n0, n1, papier, wo):
    """Kugeln mit Tiefenpuffer. n0, n1: Tiefe, in der der Dunst beginnt und voll ist."""
    h, w = tiefe.shape
    for i in range(X.shape[0]):
        if not wo[i]: continue
        z0 = X[i, 2] - m[2]; zz = D + z0
        if zz < D * .3: continue
        s = s0 * D / zz; r = R[i] * s; x = w * .5 + (X[i, 0] - m[0]) * s; y = h * .5 - (X[i, 1] - m[1]) * s
        if x + r < 0 or x - r > w or y + r < 0 or y - r > h or r < .05: continue
        t = min(.90, max(0., (z0 - n0) / (n1 - n0)))
        for v in range(max(0, int(y - r)), min(h, int(y + r) + 2)):
            q = (v + .5 - y) / r
            for u in range(max(0, int(x - r)), min(w, int(x + r) + 2)):
                p = (u + .5 - x) / r; n = 1 - p * p - q * q
                if n <= 0: continue
                n = math.sqrt(n); z = z0 - n * R[i]
                if z >= tiefe[v, u]: continue
                tiefe[v, u] = z; nr[v, u] = NR[i]; l = (.76 + .24 * n + .10 * (-.5 * p - .7 * q) * math.sqrt(n)) * (1 - t)
                for c in range(3): bild[v, u, c] = F[i, c] * l + papier[c] * t


def grossglatt(t, sig):                                  # weiches Bild, bei großen Weiten in kleiner Auflösung
    if sig < 6: return gaussian_filter(t, sig)
    k = 8 if sig > 16 else 4; a = t[:t.shape[0] // k * k, :t.shape[1] // k * k].reshape(t.shape[0] // k, k, t.shape[1] // k, k).mean((1, 3)); a = gaussian_filter(a, sig / k)
    return np.asarray(Image.fromarray(a).resize((t.shape[1], t.shape[0]), Image.BILINEAR))


def tusche(bild, tiefe, nr, breite, linie, stark=1., dunst=1e9, stufe=0):
    """Schatten in Vertiefungen und Umrisslinien zwischen verschiedenen Teilen."""
    w = tiefe.shape[1]; e = max(breite, 30.) / 47.; t = np.minimum(tiefe, 60 * e ** .75 + 40 * (e > 3)); sch = np.zeros_like(t)
    for sig, st, a in ((.012, 9 * e ** .75, .50), (.0035, 3 * e ** .75, .34)): sch += np.clip((t - grossglatt(t, w * sig)) / st, 0, 1) * a
    leer = nr == 0; sch = np.where(leer, np.minimum(sch, .5) * .2, np.minimum(sch, .58)); sch *= np.clip(1 - tiefe / dunst, 0, 1); bild *= (1 - sch * stark)[..., None]; kante = np.zeros_like(t); g = stufe or .25 + .9 * min(4, e) * (e > 1.5)
    for a in (0, 1):
        for s in (1, -1): kante = np.maximum(kante, np.clip((np.roll(t, s, a) - t - g) / (1.2 * e ** .5), 0, 1) * (np.roll(nr, s, a) != nr))
    if linie > 1:
        for a in (0, 1): kante = np.maximum(kante, np.roll(kante, 1, a))
    kante *= .80 * stark * (1 - np.clip(tiefe / min(dunst, 70 * e), 0, .8 if dunst > 1e8 else 1)); return bild * (1 - kante[..., None]) + TINTE * kante[..., None]


def koernung(a, f, st=.011):
    H, W = a.shape[:2]; r = np.random.default_rng(f // 2); g = gaussian_filter(r.normal(size=(H, W)), .8) * st * 2 + r.normal(size=(H, W)) * st * .3; yy, xx = np.mgrid[0:H, 0:W]; v = 1 - .09 * (((xx - W / 2) / W * 2) ** 2 + ((yy - H / 2) / H * 2) ** 2)
    return Image.fromarray((np.clip((a + g[..., None]) * v[..., None], 0, 1) * 255).astype("u1"))


class Szene:
    def __init__(s, datei):
        d = np.load(datei); s.X, s.F, s.R, s.G, s.NR, s.U = d["X"], d["F"].astype("f") / 255, d["R"], d["G"], d["N"], d["U"]; s.HX = d["HX"]; s.HE = [str(e) for e in d["HE"]]; s.mg = s.HX[int(d["mg"])]
        s.HF = np.array([ALT[e][0] for e in s.HE], "f"); s.HR = np.array([ALT[e][1] for e in s.HE], "f"); s.schwer = np.array([e != "H" for e in s.HE]); s.mitte = (s.HX.min(0) + s.HX.max(0)) / 2; r = np.random.default_rng(4); n = int(s.NR.max()) + 1
        s.ph = r.uniform(0, 6.28, (n, 3)).astype("f"); s.am = np.where(np.bincount(s.NR, minlength=n) < 60, .7, .25).astype("f"); u = int(s.U.max()) + 1; s.up = r.uniform(0, 6.28, (u, 3)).astype("f"); s.uw = r.uniform(.6, 1.3, (u, 3)).astype("f")

    def kamera(s, f):
        """Mitte, Breite und Blendwerte für Bild f."""
        B = (1860., 880., 150., 36., 4.6); a, b, c, e = weich(f / 74.), weich((f - 66) / 74.), weich((f - 158) / 56.), weich((f - 246) / 58.)
        breite = math.exp(math.log(B[0]) + sum((math.log(B[i + 1]) - math.log(B[i])) * p for i, p in enumerate((a, b, c, e)))); m1 = np.array([s.mg[0], -190., 0.]); m2 = np.array([s.mg[0], -128., 0.])
        w = (breite - B[2]) / (B[1] - B[2]) if breite < B[1] else 1.; w = max(0., min(1., w)); m = m1 + (m2 - m1) * a; m = s.mitte * (1 - w) + m * w; v = 1 - max(0., min(1., (breite - B[4]) / (B[3] - B[4]))); m = m * (1 - v) + s.mg * v
        return m.astype("f"), breite, weich((f - 128) / 26.), weich((f - 172) / 34.), weich((f - 250) / 40.)

    def bild(s, f, W):
        H = W * 9 // 16; w, h = W * K, H * K; m, br, durch, held, atom = s.kamera(f); D = br * 1.5; t = f / 24.
        X = s.X + (np.sin(s.ph + t * 5.)[s.NR] * s.am[s.NR][:, None]) * max(.0, 1 - held)
        los = s.U > 0; X[los] += (np.sin(s.up + t * 1.1 * s.uw) * 9)[s.U[los]]; halb = br * .5 * (1 + 430 / D) + 8; wo = (abs(X[:, 0] - m[0]) < halb) & (abs(X[:, 1] - m[1]) < halb * .5625 + 8)
        neu = lambda: (np.tile(PAPIER, (h, w, 1)).astype("f"), np.full((h, w), 1e4, "f"), np.zeros((h, w), "i4")); s0 = w / br; aus = None; fern = max(260., br * .55)
        if durch < 1:
            bi, ti, nr = neu(); kugeln(X, s.F, s.R, s.NR, m, D, s0, bi, ti, nr, 10., fern + 260, PAPIER, wo); grün = np.tile(np.array([.20, .47, .19], "f"), (65, 1)); kugeln(s.HX[s.schwer], grün, s.HR[s.schwer] * 1.8, np.full(65, 1 << 29), m, D, s0, bi, ti, nr, 10., fern + 260, PAPIER, np.ones(65, bool)); aus = tusche(bi, ti, nr, br, 2 if br < 1200 else 1)
        if durch > 0:                                    # Eiweiß wird durchsichtig: nur noch blass, die Farbstoffe treten hervor
            b2, t2, n2 = neu(); eiw = wo & (s.G == 1) & (X[:, 2] - m[2] > 6 * held - 30)
            kugeln(X, s.F, s.R, s.NR, m, D, s0, b2, t2, n2, 10., fern, PAPIER, eiw); hell = tusche(b2, t2, n2, br, 1, .6); blass = .74 + .10 * held; hell = hell * (1 - blass) + PAPIER * blass
            if br < 200: hell = np.stack([grossglatt(hell[..., c], 2 + 24 * held * min(1., 36 / br)) for c in range(3)], -1)
            b3 = hell.astype("f"); t3 = np.full((h, w), 1e4, "f"); n3 = np.zeros((h, w), "i4"); vor = X[:, 2] - m[2] > (2.5 if held > .02 else -99)
            if 0 < held: vor |= X[:, 2] - m[2] < -99
            pig = wo & (s.G == 2) & vor; kugeln(X, s.F * (1 - .15 * held) + .08 * held, s.R * .92, s.NR, m, D, s0, b3, t3, n3, 2. + 30 * (1 - held), 34 + 90 * (1 - held), PAPIER, pig)
            if held > 0 or True:                         # der eine Farbstoff, auf den es zugeht: alle 137 Atome
                gr = np.array([.20, .47, .19], "f"); q = held; R = np.where(s.schwer, s.HR * (1.7 * (1 - q) + q), s.HR * q); kugeln(s.HX, gr * (1 - q) + s.HF * q, R.astype("f"), np.arange(137) + (1 << 29) if q > .3 else np.full(137, 1 << 29), m, D, s0, b3, t3, n3, 40., 400., PAPIER, R > .02)
            b3 = tusche(b3, t3, n3, br, 2, 1., 34 + 90 * (1 - held), .35); aus = b3 if aus is None else aus * (1 - durch) + b3 * durch
        return koernung(aus.reshape(H, K, W, K, 3).mean((1, 3)), f)


if __name__ == "__main__":
    datei, ORT, VON, BIS = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); SCHRITT = int(sys.argv[5]) if len(sys.argv) > 5 else 1; W = int(sys.argv[6]) if len(sys.argv) > 6 else 1280; os.makedirs(ORT, exist_ok=True); S = None
    for f in range(VON, BIS + 1, SCHRITT):
        z = f"{ORT}/f{f:03d}.png"
        if os.path.exists(z): continue
        S = S or Szene(datei); S.bild(f, W).save(z)
