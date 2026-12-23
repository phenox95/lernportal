"""Gesteinsschnitte malen: Lagen folgen den alten Oberflächen, die Struktur kommt aus echten Gesteinsfotos (Poly Haven, CC0).
holen() lädt die Fotos nach fotos/. lagen() malt einen Vulkankörper, sediment() und kalk() den Untergrund."""
import json, os, urllib.request, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, gaussian_filter1d, map_coordinates
FOTOS = dict(bank="cliff_side", kluft="marble_cliff_01", fels="rock_face_03", grus="gravel_floor_02", brand="burned_ground_01", block="marble_cliff_03")
def holen():
    os.makedirs("fotos", exist_ok=True)
    for a in FOTOS.values():
        if os.path.exists(f"fotos/{a}.jpg"): continue
        d = json.load(urllib.request.urlopen(f"https://api.polyhaven.com/files/{a}")); k = [q for q in d if q.lower() in ("diffuse", "diff", "col1", "col_01")][0]
        urllib.request.urlretrieve(d[k]["2k"]["jpg"]["url"], f"fotos/{a}.jpg")
_c = {}
def foto(n):                                              # Helligkeit des Fotos ohne große Flecken, Mittel 0, Streuung 1
    if n not in _c:
        a = np.asarray(Image.open(f"fotos/{FOTOS[n]}.jpg").convert("L")).astype(np.float32); a = a - gaussian_filter(a, 120, mode="wrap"); _c[n] = np.clip(a / a.std(), -2.8, 2.8)
    return _c[n]
def nimm(n, u, v, px):                                    # u, v in Bildpunkten des Schnitts, px: Foto-Punkte je Bildpunkt
    b = foto(n); b = gaussian_filter(b, max(0, px * .4 - .2), mode="wrap") if px > 1 else b
    return map_coordinates(b, [v * px, u * px], order=1, mode="wrap").astype(np.float32)
def rau(rng, H, W, s, sx=None):
    k = max(1, int(min(s, sx or s) / 3)); g = gaussian_filter(rng.normal(0, 1, (H // k + 2, W // k + 2)).astype(np.float32), (s / k, (sx or s) / k), mode="wrap")
    if k > 1: g = map_coordinates(g, np.meshgrid(np.arange(H) / k, np.arange(W) / k, indexing="ij"), order=1)
    return g[:H, :W] / g.std()
def ton(a, b, k): k = np.clip(k, 0, 1)[..., None]; return np.array(a, np.float32) * (1 - k) + np.array(b, np.float32) * k
def lagen(rng, v, tief, N, U, asche=.5, alt=0., grob=1., gr=None, gleich=0.):
    """v: 0 (alt) bis 1 (jung) im Vulkankörper; tief: Dicke des Körpers in Bildpunkten; U: Weg entlang des Hangs; asche: Anteil (Feld oder Zahl)"""
    H, W = v.shape; g = rau(rng, H, W, 26) if gr is None else gr; g1 = rau(rng, H, W, 3.2); g0 = rau(rng, H, W, 1.0)
    # ungleich dicke Lagen
    di = rng.uniform(.45, 1.7, N + 2) * (1 - gleich) + gleich; gz = np.concatenate([[0], np.cumsum(di)]); gz = gz / gz[N]
    vv = np.clip(v + .012 * g / max(1, N / 12) + (.10 - .06 * gleich) / N * g1, 0, .9999); n = np.searchsorted(gz, vv, side="right") - 1; f = (vv - gz[n]) / (gz[n + 1] - gz[n]); dl = tief * (gz[n + 1] - gz[n])      # Dicke der Lage in Punkten
    # Lavaströme sind Linsen: je Lage eine eigene Dickenkurve entlang des Hangs
    K = 700; ku = gaussian_filter1d(rng.normal(0, 1, (N + 2, K)), 15 * grob, axis=1, mode="wrap"); ku = ku / ku.std(); r = rng.random(N + 2); u = np.clip(U / W * K, 0, K - 1).astype(int)
    lin = np.clip(.42 + .34 * ku[n, u] + .25 * (r[n] - .5) - (np.asarray(asche) - .5) * 1.1, 0, .93); lin = np.where(lin < .12, 0, lin)
    lava = f < lin; q = np.where(lava, f / np.maximum(lin, .01), (f - lin) / np.maximum(1 - lin, .01)); T_ = f * dl
    # Lava: dicht und geklüftet, oben und unten schlackig, oben rot gebrannt
    kl = nimm("kluft", U + n * 311, T_ + n * 177, 1.7); fe = nimm("fels", U + n * 97, T_ + n * 53, 1.3)
    cl = ton((88, 84, 86), (58, 56, 60), r[n] + .18 * g + .4 * alt) * (1 + .15 * np.minimum(kl, .8) + .07 * fe)[..., None]
    dicht = np.minimum(q * lin * dl, (1 - q) * lin * dl); rand = np.clip(1 - dicht / 5., 0, 1); ro = np.clip(1.25 - (1 - q) * lin * dl / 6., 0, 1) * (.45 + .55 * (r[(n * 7) % N] > .35)) * np.clip(dl / 40, .12, 1); cl = cl * (1 - .55 * ro[..., None]) + np.array((138, 78, 56), np.float32) * .55 * ro[..., None]; cl *= (1 + .16 * rand * g0)[..., None]
    # Asche: feine Bänder, Körner, einzelne Brocken
    band = np.interp(((1 - q) * (1 - lin) * dl / 3.4 + r[n] * 9 + .35 * g1) % 9, np.arange(10), [.1, .8, .3, .95, .2, .55, 0, .7, .4, .1]); gu = nimm("grus", U + n * 41, T_ + n * 29, 1.6); br = nimm("brand", U + n * 71, T_ + n * 13, 1.2)
    ca = ton((186, 156, 120), (134, 108, 88), .55 * band + .35 * r[(n * 5) % N] + .12 * g + .3 * alt) * (1 + .11 * gu + .07 * br)[..., None]
    bo = np.maximum(0, rau(rng, H, W, 2.6, 3.6) - 2.0) * (dl > 9); ca = ca * (1 - np.clip(bo * 1.6, 0, .55))[..., None] + np.array((60, 54, 53), np.float32) * np.clip(bo * 1.6, 0, .55)[..., None]
    c = np.where(lava[..., None], cl, ca)
    ab = np.minimum(np.abs(f - lin), np.minimum(f, 1 - f)) * dl; c *= (1 - .42 * np.clip(1.25 - ab, 0, 1) * np.clip(dl / 9, .15, 1))[..., None]
    return c * (1 + .045 * g)[..., None], lava
def sediment(rng, X, t, U, breite, ton_a=(206, 184, 146), ton_b=(128, 110, 92), falten=1.):
    """gefaltete und zerbrochene Meeresablagerungen; t: Tiefe unter der Oberkante in Bildpunkten"""
    H, W = t.shape; g = rau(rng, H, W, 40); g1 = rau(rng, H, W, 3); x = X / breite
    # Schuppen: schräge Bruchflächen, an denen die Schichten versetzt sind
    s = (x * 5.2 - t / breite * 9. + .05 * g); n = np.floor(s); off = np.sin(n * 12.9) * 43758.5 % 1
    h = t + falten * (26 * np.sin(x * 21 + n * 2.1 + t / 190) + 13 * np.sin(x * 47 + n + t / 90)) + off * 120 + 5 * g
    B = np.array([.15, .8, .35, .95, .5, .1, .7, .3, .9, .25, .6, 0, .75, .4, 1., .2]); gr = np.cumsum([.7, 1.6, .5, 1.1, .4, 2.2, .6, .9, 1.7, .4, .8, 1.3, .5, 1.9, .6, .8]); y = (h / 19.) % gr[-1]; k = np.searchsorted(gr, y, side='right').clip(0, 15); un = np.concatenate([[0], gr])[k]; q = np.minimum(y - un, gr[k] - y); ba = B[k]
    p = nimm("bank", U * .9 + n * 211, h, 1.5); c = ton(ton_a, ton_b, ba * .95 + .15 * g) * (1 + .13 * p)[..., None]
    c *= (1 - .34 * np.clip(1.5 - q * 19 / 1.3, 0, 1) * (.35 + .65 * np.abs(np.sin(k * 5.1))))[..., None]
    br = np.abs(s - np.round(s)) / 9. * breite; c *= (1 - .55 * np.clip(1.8 - br / 1.1, 0, 1))[..., None]; return c * (1 + .03 * g1)[..., None]
def kalk(rng, X, t, U, a=(176, 170, 158), b=(134, 130, 124)):
    H, W = t.shape; g = rau(rng, H, W, 60); p = nimm("block", U * .8, t * .8, 1.25); k = nimm("kluft", U * .7 + 300, t * .7, 1.0); y = t / 58. + .10 * g; q = y % 1; n = np.floor(y)
    c = ton(a, b, .35 + .28 * g + .3 * np.sin(n * 2.4)) * (1 + .11 * p + .07 * np.minimum(k, 1))[..., None]; return c * (1 - .35 * np.clip(1.5 - np.minimum(q, 1 - q) * 58 / 1.4, 0, 1))[..., None]
def kluefte(rng, H, W, zahl, laenge):                      # feine Risse
    from PIL import ImageDraw
    im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im)
    for _ in range(zahl):
        x, y = rng.uniform(0, W), rng.uniform(0, H); w = rng.choice([1.35, 1.75, .5]) + rng.normal(0, .15); p = [(x, y)]
        for _ in range(int(rng.uniform(.3, 1) * laenge / 9)): w += rng.normal(0, .11); x += 9 * np.cos(w); y += 9 * np.sin(w); p.append((x, y))
        d.line(p, fill=int(rng.uniform(90, 255)), width=int(rng.choice([1, 1, 2])))
    return gaussian_filter(np.asarray(im).astype(np.float32) / 255, .6)
