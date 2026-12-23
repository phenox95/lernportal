"""Szenen Molekül und Atom, gezeichnet mit numpy: matte Kugeln mit Umrisslinien wie in Biologie-Fachbüchern, heller Grund.
Längen in 0,1 nm.   python3 molekuel-atom.py molekuel|atom ORDNER VON BIS [SCHRITT] [BREITE]
Molekül: Chlorophyll a, Lage der Atome aus chlorophyll-bauen.py. Atom: Punkte = mögliche Orte der Elektronen.
"""
import json, math, os, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

ART, ORT, VON, BIS = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); SCHRITT = int(sys.argv[5]) if len(sys.argv) > 5 else 1
W = int(sys.argv[6]) if len(sys.argv) > 6 else 1280; H = W * 9 // 16; K = 2; os.makedirs(ORT, exist_ok=True)
weich = lambda t: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., t)))
PAPIER = np.array([.865, .895, .835]); TINTE = np.array([.10, .15, .11])
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "chlorophyll.json"))); SY = [a[0] for a in d["atome"]]; P = np.array([a[1:] for a in d["atome"]], float); MG = SY.index("Mg")
N = P[[i for i, s in enumerate(SY) if s == "N"]]; nor = np.cross(N[0] - N[1], N[0] - N[2]); nor /= np.linalg.norm(nor); fern = P[np.argmax(np.linalg.norm(P, axis=1))]
P = P - P[MG]; x = fern - nor * fern.dot(nor); x /= np.linalg.norm(x); y = np.cross(nor, x); P = P @ np.stack([x, y, nor]).T      # Ring in der Bildebene, Schwanz nach rechts
if P[:, 2].sum() < 0: P = P * [1, -1, -1]                       # Schwanz nach hinten (z = Tiefe)
ALT = {"C": ((.37, .41, .40), 1.02), "H": ((.93, .93, .89), .66), "O": ((.74, .29, .22), 1.0), "N": ((.27, .43, .69), 1.02), "Mg": ((.33, .62, .27), 1.22)}
F = np.array([ALT[s][0] for s in SY]); R = np.array([ALT[s][1] for s in SY])


def dreh(a, b, c):
    ca, sa, cb, sb, cc, sc = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c)
    return np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]]) @ np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]]) @ np.array([[cc, -sc, 0], [sc, cc, 0], [0, 0, 1]])


rng = np.random.default_rng(6); MITTE = np.array([(P[:, 0].min() + P[:, 0].max()) / 2, (P[:, 1].min() + P[:, 1].max()) / 2, 0]); FERN = []
schwer = np.array([s != "H" for s in SY])
for i in range(900):                                             # viele weitere Moleküle dicht gepackt dahinter und ringsum
    p = np.array([rng.uniform(-230, 230), rng.uniform(-135, 135), rng.uniform(15, 120) if rng.random() < .8 else rng.uniform(-8, 15)])
    if p[2] < 22 and abs(p[0] - MITTE[0]) < 40 and abs(p[1] - MITTE[1]) < 24: continue
    if any(np.linalg.norm((p - q[0]) * [1, 1, 1.2]) < 17 for q in FERN): continue
    FERN.append((p, dreh(*rng.uniform(0, 6.28, 3)), rng.uniform(-1, 1)))


def kugeln(mitte, breite, C, RR, FF, NEB):
    """Zeichnet Kugeln mit Tiefenpuffer. Gibt Farbe, Tiefe und Umriss-Kennung zurück."""
    w, h = W * K, H * K; D = breite * 1.5; bild = np.tile((PAPIER * .92).astype("f"), (h, w, 1)); tiefe = np.full((h, w), 1e4, "f"); nr = np.zeros((h, w), "int32")
    q = C - mitte; zz = D + q[:, 2]; s = w / breite * D / np.maximum(zz, 1e-3); X, Y, r = w / 2 + q[:, 0] * s, h / 2 + q[:, 1] * s, RR * s
    for i in np.flatnonzero((zz > D * .35) & (X + r > 0) & (X - r < w) & (Y + r > 0) & (Y - r < h)):
        a, b, c, e = max(0, int(X[i] - r[i])), min(w, int(X[i] + r[i]) + 2), max(0, int(Y[i] - r[i])), min(h, int(Y[i] + r[i]) + 2)
        if b <= a or e <= c: continue
        yy, xx = np.ogrid[c:e, a:b]; u, v = (xx - X[i]) / r[i], (yy - Y[i]) / r[i]; n = 1 - u * u - v * v; n2 = np.sqrt(np.maximum(n, 0)); z = q[i, 2] - n2 * RR[i]; m = (n > 0) & (z < tiefe[c:e, a:b])
        if not m.any(): continue
        l = .74 + .26 * n2 + .10 * (-.5 * u - .7 * v) * n2 ** .5; f = FF[i] * l[..., None]; f = f * (1 - NEB[i]) + PAPIER * .92 * NEB[i]
        bild[c:e, a:b][m] = f[m]; tiefe[c:e, a:b][m] = z[m]; nr[c:e, a:b][m] = i + 1
    return bild, tiefe, nr


def fertig(bild, tiefe, nr, breite, f, neb):
    w = W * K; t = np.minimum(tiefe, 60)
    sch = np.clip((t - gaussian_filter(t, w * .012)) / 9, 0, 1) * .55 + np.clip((t - gaussian_filter(t, w * .0035)) / 3, 0, 1) * .35       # Schatten in Vertiefungen
    sch = np.where(nr > 0, np.minimum(sch, .55), np.minimum(sch, .5) * .22); sch *= np.clip(1 - tiefe / 40, .18, 1); bild *= (1 - sch)[..., None]
    k = 1; kante = np.zeros_like(t)
    for a in (0, 1):
        for s in (k, -k):
            kante = np.maximum(kante, np.clip((np.roll(t, s, a) - t - .25) / 1.2, 0, 1) * (np.roll(nr, s, a) != nr))
    for a in (0, 1): kante = np.maximum(kante, np.maximum(np.roll(kante, 1, a), 0))
    kante *= (.85 * (1 - np.clip(tiefe / 70, 0, .85))); bild = bild * (1 - kante[..., None]) + TINTE * kante[..., None]
    a = bild.reshape(H, K, W, K, 3).mean((1, 3)); return koernung(a, f)


def koernung(a, f, st=.012):
    r = np.random.default_rng(f // 2); g = gaussian_filter(r.normal(size=(H, W)), .8) * st * 2 + r.normal(size=(H, W)) * st * .3; yy, xx = np.mgrid[0:H, 0:W]; v = 1 - .10 * (((xx - W / 2) / W * 2) ** 2 + ((yy - H / 2) / H * 2) ** 2)
    return Image.fromarray((np.clip((a + g[..., None]) * v[..., None], 0, 1) * 255).astype("u1"))


def molekuel(f):                                                 # 142 Bilder
    ein = weich(f / 58.); nah = weich((f - 82) / 58.); b0, b1, b2 = 300., 47., 4.6
    breite = math.exp(math.log(b0) + (math.log(b1) - math.log(b0)) * ein + (math.log(b2) - math.log(b1)) * nah); w = (breite - b2) / (b0 - b2) if f < 0 else min(1, (breite - b2) / (b1 - b2))
    A = dreh(-.42 * (1 - nah) + .20 * (1 - ein), .30 * (1 - nah) - .8 * (1 - ein), .10 + .05 * math.sin(f / 30)); mitte = (A @ MITTE) * [1, 1, 0] * w
    C, RR, FF, NB = [P @ A.T], [R], [F], [np.zeros(len(P))]; wabe = math.sin(f / 22.)
    for p, B, g in FERN:
        C.append((P[schwer] @ B.T + p + [g * wabe * .8, g * .6 * wabe, 0])); RR.append(R[schwer] * 1.25); t = np.clip((p[2] + 25) / 130, .12, .93); c = np.array([.40 + .05 * g, .57 + .05 * g, .34]); FF.append(np.tile(c, (schwer.sum(), 1)) * .92); NB.append(np.full(schwer.sum(), t * (.75 + .25 * ein)))
    bild, tiefe, nr = kugeln(mitte, breite, np.concatenate(C), np.concatenate(RR), np.concatenate(FF), np.concatenate(NB)); return fertig(bild, tiefe, nr, breite, f, 0)


# ---- Atom: 3 Schalen (2, 8 und 2 Elektronen) als Punktwolke, der Kern als winziger Punkt
g = np.random.default_rng(12); n = 90000; wahl = g.random(n); rr = np.abs(np.where(wahl < .14, g.gamma(4, .030, n), np.where(wahl < .56, g.normal(.46, .075, n), g.normal(.88, .115, n)))); q = g.normal(size=(n, 3)); q /= np.linalg.norm(q, axis=1)[:, None]; WOLKE = q * rr[:, None]; SCH = np.where(wahl < .14, 0, np.where(wahl < .56, 1, 2)); GR = g.uniform(.6, 1.35, n)
def atom(f):                                                     # 140 Bilder
    fahrt = weich(f / 74.); breite = 3.75 - .55 * fahrt ; A = dreh(-.35, .35 + f * .0045, .1); Q = WOLKE @ A.T; auf = weich((f - 14) / 50.); w, h = W * K, H * K; D = 6.
    vorn = np.clip(-Q[:, 2] / .25, 0, 1); keil = np.exp(-(np.hypot(Q[:, 0], Q[:, 1]) / .60) ** 6); da = GR * 0 + (np.random.default_rng(4).random(n) > auf * vorn * keil * .97)      # vorn öffnet sich die Wolke zur Mitte
    s = w / breite * D / (D + Q[:, 2]); X, Y = w / 2 + Q[:, 0] * s, h / 2 + Q[:, 1] * s; bild = np.tile((PAPIER * 1.02).astype("f"), (h, w, 1))
    FA = np.array([[.80, .52, .16], [.16, .42, .22], [.36, .60, .33]]); o = np.argsort(-Q[:, 2]); r0 = w * .00078
    for i in o[(da > 0)[o]]:
        r = r0 * GR[i] * (1 - .28 * Q[i, 2]) * (.9 if SCH[i] else .75); a, c = int(X[i] - r), int(Y[i] - r); m = int(2 * r) + 2
        if a < 0 or c < 0 or a + m >= w or c + m >= h: continue
        t = .06 + .42 * (Q[i, 2] + 1) / 2; yy, xx = np.ogrid[c:c + m, a:a + m]; k = ((xx - X[i]) ** 2 + (yy - Y[i]) ** 2 < r * r); bild[c:c + m, a:a + m][k] = FA[SCH[i]] * (1 - t) + PAPIER * t
    an = weich((f - 58) / 5.); puls = 1 + .9 * math.exp(-max(0, f - 60) / 7.) if f >= 58 else 1
    if an > 0:                                                   # Atomkern: 24 Kernteilchen als kleiner Haufen, stark vergrößert
        kr = np.random.default_rng(3).normal(size=(24, 3)); kr = kr / np.linalg.norm(kr, axis=1)[:, None] * (np.random.default_rng(5).random(24) ** .33)[:, None]; e = w * .0085 * an * puls ** .5
        rad = np.hypot(np.arange(w) - w / 2, (np.arange(h) - h / 2)[:, None]) / w; hof = (np.exp(-(rad / .026) ** 2) * .85 * an)[..., None]; bild = bild * (1 - hof) + np.array([.97, .965, .92]) * hof
        for j in np.argsort(-kr[:, 2]):
            r = e * .40; cx, cy = w / 2 + kr[j, 0] * e * .75, h / 2 + kr[j, 1] * e * .75; a, c = int(cx - r - 1), int(cy - r - 1); m = int(2 * r) + 4; yy, xx = np.ogrid[c:c + m, a:a + m]; z = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
            fa = np.array([.76, .25, .17] if j % 2 else [.86, .62, .28]); bild[c:c + m, a:a + m][z < 1] = (fa * (1 - .25 * z[..., None] ** 2))[z < 1]; bild[c:c + m, a:a + m][(z < 1) & (z > .82)] = [.30, .10, .07]
    return koernung(bild.reshape(H, K, W, K, 3).mean((1, 3)), f)


for f in range(VON, BIS + 1, SCHRITT):
    z = f"{ORT}/f{f:03d}.png"
    if not os.path.exists(z): (molekuel if ART == "molekuel" else atom)(f).save(z)
