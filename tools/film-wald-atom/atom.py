"""Szene 5 des Films „Vom Wald bis zum Atom“: das Magnesium-Atom, mit numpy gezeichnet.
Die Atomhülle ist ein Nebel aus vielen Punkten (Aufenthaltsbereich der Elektronen, 3 Schalen), der Atomkern ein Lichtpunkt.
    python3 atom.py AUSGABE_ORDNER [BILD ...]
"""
import os, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom

AUS = sys.argv[1]; os.makedirs(AUS, exist_ok=True); ENDE = 139; W, H = 960, 540; LICHT = 58
rng = np.random.default_rng(12); n = 150000
wahl = rng.random(n); r = np.where(wahl < .10, rng.gamma(4, .030, n), np.where(wahl < .52, rng.normal(.46, .085, n), rng.normal(.86, .115, n))); r = np.abs(r)
d = rng.standard_normal((n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; P = d * r[:, None] * 1.02
FARBE = np.array([[.16, .62, .34], [.20, .72, .52], [.62, .88, .70]]); K = np.where(wahl < .10, 2, np.where(wahl < .52, 1, 0))
weich = lambda t: (lambda x: x * x * (3 - 2 * x))(np.clip(t, 0, 1))
yy, xx = np.mgrid[0:H, 0:W].astype("float32")
q = np.hypot((xx - W / 2) / W, (yy - H / 2) / W)


def matt(a, s):
    k = 4 if s > 6 else 1
    if k == 1: return gaussian_filter(a, s)
    b = gaussian_filter(a.reshape(H // k, k, W // k, k).mean((1, 3)), s / k); return zoom(b, k, order=1)


for f in ([int(x) for x in sys.argv[2:]] or range(ENDE + 1)):
    fahrt = weich(f / 74.0); D = 5.0 - 1.05 * fahrt                        # Kamera wird langsamer und steht, bevor das Licht angeht
    w = .25 + .0052 * f; c, s = np.cos(w), np.sin(w); Q = np.stack([P[:, 0] * c + P[:, 1] * s, -P[:, 0] * s + P[:, 1] * c, P[:, 2]], 1); t = .30; Q = np.stack([Q[:, 0], Q[:, 1] * np.cos(t) - Q[:, 2] * np.sin(t), Q[:, 1] * np.sin(t) + Q[:, 2] * np.cos(t)], 1)
    tiefe = D + Q[:, 1]; px = W / 2 + Q[:, 0] / tiefe / .72 * W; py = H / 2 - Q[:, 2] / tiefe / .72 * W
    offen = weich((f - 14) / 52.0); vorn = Q[:, 1] < 0
    g = np.where(vorn, 1 - .62 * offen * np.exp(-(np.hypot(Q[:, 0], Q[:, 2]) / .62) ** 4), 1.0) * (D / tiefe) ** 2       # der Nebel öffnet sich zur Mitte
    an = np.clip((f - LICHT) / 3.0, 0, 1); blitz = np.exp(-max(0, f - LICHT - 3) / 9.0) if f >= LICHT else 0; kern = an * (.62 + .75 * blitz)
    dunkel = 1 - .42 * weich((f - 20) / 34.0) * (1 - .35 * an)
    g = g * (dunkel + 1.5 * kern * np.exp(-(r / .30) ** 1.2))
    bild = np.zeros((H, W, 3), "float32"); ix = px.astype(int); iy = py.astype(int); ok = (ix >= 0) & (ix < W) & (iy >= 0) & (iy < H)
    for k in range(3):
        m = ok & (K == k); a = np.bincount(iy[m] * W + ix[m], g[m], W * H).reshape(H, W); a = .10 * matt(a, .9) + .52 * matt(a, 5) + .42 * matt(a, 16)
        bild += a[..., None] * FARBE[k] * (.95, .52, .17)[k]
    bild = 1 - np.exp(-bild * 1.05)
    # Atomkern: winziger, harter Lichtpunkt mit weichem Schein
    R = q * W; punkt = np.exp(-(R / 3.4) ** 4); schein = .55 * np.exp(-(R / 13) ** 1.3) + .20 * np.exp(-(R / 60) ** 1.1)
    L = (kern * 1.5 * punkt)[..., None] * (1, .97, .88) + (kern * schein)[..., None] * (1.0, .86, .55)
    grund = np.array([10, 13, 16]) / 255 * (1 - .35 * offen)
    bild = grund + bild * (1 - grund); bild = 1 - (1 - np.clip(bild, 0, 1)) * (1 - np.clip(L, 0, 1))
    Image.fromarray((np.clip(bild, 0, 1) * 255 + rng.random((H, W, 1)) * .8).astype("uint8")).save(os.path.join(AUS, "f%03d.png" % f))
