"""Rote Blutzelle, räumlich: Zeile = Form (rund bis Sichel), Spalte = Drehung.  python3 blutzelle.py AUSGABE.webp
Runde Form nach der Formel von Evans und Fung (gemessene Zellen, Durchmesser 7,8 Mikrometer), Sichelform nachgebaut."""
import numpy as np, sys
from scipy import ndimage as N
from PIL import Image
FORMEN, SICHTEN, PX, SS, WEIT = 9, 16, 128, 3, 13.6
th, ph = np.meshgrid(np.linspace(1e-3, np.pi - 1e-3, 520), np.linspace(0, 2 * np.pi, 1040, endpoint=False), indexing="ij")
def rund():
    q = np.sin(th); R = 3.91; z = .5 * np.sqrt(np.clip(1 - q * q, 0, 1)) * (.81 + 7.83 * q ** 2 - 4.39 * q ** 4) * np.sign(np.cos(th)); return np.stack([R * q * np.cos(ph), R * q * np.sin(ph), z], -1)
def sichel():
    x, y, z = np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th); s = x; b = np.sqrt(np.clip(1 - s * s, 0, 1)) + 1e-6; w = 1.42 * (1 - np.abs(s) ** 2.1) ** .72 + .05
    X = 5.7 * np.sign(s) * np.abs(s) ** .92; Y = y / b * w * (1 + .08 * np.sin(5 * s + 1)); Z = z / b * w * .62 * (1 + .10 * np.sin(9 * s) * (y / b)); return np.stack([X, Y + 2.5 * s * s - .9 + .12 * np.sin(7 * s), Z + .25 * np.sin(3 * s)], -1)
A, B = rund(), sichel(); L = np.array([-.45, .72, .53]); L /= np.linalg.norm(L); rng = np.random.default_rng(1); fein = N.gaussian_filter(rng.normal(size=th.shape), (6, 6), mode="wrap"); fein /= fein.std()
def dreh(w, k):                                              # Taumeln: Drehung um eine schräge Achse
    a = np.array([.35, 1, .15]); a /= np.linalg.norm(a); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return (np.eye(3) + np.sin(w) * K + (1 - np.cos(w)) * K @ K) @ np.array([[1, 0, 0], [0, np.cos(k), -np.sin(k)], [0, np.sin(k), np.cos(k)]])
def bild(q, w):
    P = A * (1 - q) + B * q; n = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); n /= np.linalg.norm(n, axis=2, keepdims=True) + 1e-9
    if (n * P).sum() < 0: n = -n
    D = dreh(w, .45 * (1 - .5 * q)); P = P @ D.T; n = n @ D.T; g = PX * SS; s = g / WEIT; x = (g / 2 + P[..., 0] * s).ravel(); y = (g / 2 - P[..., 1] * s).ravel(); z = P[..., 2].ravel(); o = np.argsort(z)
    N_, Z_, F_ = np.zeros((g, g, 3)), np.full((g, g), -99.), np.zeros((g, g)); nf = n.reshape(-1, 3)[o]; ff = fein.ravel()[o]
    for dx in (0, 1):
        for dy in (0, 1):
            i, j = np.clip((y[o]).astype(int) + dy, 0, g - 1), np.clip((x[o]).astype(int) + dx, 0, g - 1); zz = z[o]; m = zz > Z_[i, j] - 1e-6; N_[i[m], j[m]] = nf[m]; Z_[i[m], j[m]] = zz[m]; F_[i[m], j[m]] = ff[m]
    m = N.binary_closing(Z_ > -90, iterations=1); N_ = np.stack([N.gaussian_filter(N_[..., k], 1.4) for k in range(3)], -1); N_ /= np.linalg.norm(N_, axis=2, keepdims=True) + 1e-9
    Zg = np.where(m, Z_, N.minimum_filter(Z_, 3)); Zg = np.where(m, np.maximum(Zg, -8), -8); ao = sum(np.clip((N.gaussian_filter(Zg, r * s) - Zg) / r, 0, 1) for r in (.5, 1.2)) / 2
    d = np.clip((N_ * L).sum(2), -1, 1); wrap = np.clip((d + .45) / 1.45, 0, 1); rand = 1 - np.clip(N_[..., 2], 0, 1); h = L + np.array([0, 0, 1]); h /= np.linalg.norm(h); gl = np.clip((N_ * h).sum(2), 0, 1) ** 38
    F = np.array([.50, .055, .038]) * (1 + .05 * F_[..., None]); E = F * (.20 + 1.35 * wrap[..., None]) * (1 - .75 * ao[..., None]) + np.array([.34, .07, .045]) * (rand ** 2.2)[..., None] * .55 + (gl * .20)[..., None]
    E = np.clip(E, 0, 1) ** (1 / 2.2); al = m.astype(float); kante = N.binary_erosion(m, iterations=2); E = np.where(kante[..., None], E, E * .55)
    im = np.dstack([E * al[..., None], al]).reshape(PX, SS, PX, SS, 4).mean((1, 3)); im[..., :3] /= np.maximum(im[..., 3:], 1e-6); return (np.clip(im, 0, 1) * 255).astype("u1")
bogen = np.zeros((FORMEN * PX, SICHTEN * PX, 4), "u1")
for i in range(FORMEN):
    for j in range(SICHTEN): bogen[i * PX:(i + 1) * PX, j * PX:(j + 1) * PX] = bild(i / (FORMEN - 1), j / SICHTEN * 2 * np.pi)
Image.fromarray(bogen).save(sys.argv[1], quality=84, alpha_quality=90, method=6)
