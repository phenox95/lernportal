"""Laubblatt und Blattquerschnitt im Durchlicht-Look, gezeichnet (keine Fotos). Jede Vergrößerung wird neu gezeichnet und bleibt scharf.
    python3 blatt.py laub AUSGABE.png            Laubblatt von oben, 2560x1440
    python3 blatt.py quer AUSGABE.png X Y B [PX] Ausschnitt des Querschnitts: linke obere Ecke X, Y und Breite B in Welteinheiten (ganz: 0 0 1600), PX Bildpunkte breit
"""
import math, random, sys
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, gaussian_filter1d
from scipy.spatial import Voronoi, cKDTree

GRUND = (243, 240, 231)
CO2_TOR = (955, 800)                                     # Spaltöffnung
BUENDEL = (430, 600, 185, 140)                           # Leitbündel: Mitte, Halbachsen
ZIEL = (842, 235)                                        # Chloroplast, in den die Kamera eintaucht


def glatt(p, sig=2.0, n=90):
    """Schließt einen Linienzug und rundet ihn."""
    p = np.asarray(p, float); q = np.vstack([p, p[:1]]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; t = np.linspace(0, s[-1], n, endpoint=False)
    return np.stack([gaussian_filter1d(np.interp(t, s, q[:, k]), sig, mode="wrap") for k in (0, 1)], 1)


def zitter(p, a, r):
    """Kleine Unregelmäßigkeit entlang des Umrisses."""
    n = len(p); w = np.linspace(0, 2 * math.pi, n, endpoint=False); d = sum(r.uniform(-1, 1) * np.sin(k * w + r.uniform(0, 6.3)) / k ** .6 for k in range(2, 9)); m = p.mean(0); v = p - m
    return m + v * (1 + a * d / (np.hypot(*v.T) + 1e-6))[:, None]


def zellen():
    """Alle Zellen als Liste: (Umriss, Tiefe 0 vorn bis 2 hinten, Art, Wandstärke)."""
    r = random.Random(11); Z = []
    def kasten(x0, x1, y0, y1, tiefe, art, wand, rund=5):
        p = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; Z.append((zitter(glatt(p, rund, 110), 2.6, r), tiefe, art, wand))
    for tiefe in (2, 1, 0):                              # hinten zuerst
        x = -60 - tiefe * 31                             # obere Haut
        while x < 1660: b = r.uniform(95, 170); kasten(x, x + b - 3, 52 + r.uniform(-4, 4), 116 + r.uniform(-7, 7), tiefe, "haut", 3.2, 5); x += b
        x = -50 - tiefe * 23                             # Palisadengewebe
        while x < 1650:
            b = r.uniform(58, 78); o = 120 + r.uniform(-3, 5); u = r.uniform(385, 445) - tiefe * 8
            if r.random() < .26 and not (tiefe == 0 and 780 < x < 900): m = r.uniform(235, 300); kasten(x, x + b - 2, o, m, tiefe, "pal", 2.1, 7); kasten(x, x + b - 2, m + 3, u, tiefe, "pal", 2.1, 7)
            else: kasten(x, x + b - 2, o, u, tiefe, "pal", 2.1, 8)
            x += b
        P = []                                           # Schwammgewebe: unregelmäßig, mit Lufträumen
        for _ in range(9000):
            q = (r.uniform(-60, 1660), r.uniform(462, 752))
            if all((q[0] - a) ** 2 + (q[1] - c) ** 2 > 76 ** 2 for a, c in P): P.append(q)
        bx, by, ba, bb = BUENDEL; V = Voronoi(np.array(P + [(x, y) for x in range(-200, 1801, 80) for y in (375, 835)]))
        for i, q in enumerate(P):
            reg = V.regions[V.point_region[i]]
            if -1 in reg or not reg: continue
            if ((q[0] - bx) / (ba + 34)) ** 2 + ((q[1] - by) / (bb + 34)) ** 2 < 1: continue
            if abs(q[0] - CO2_TOR[0]) < 74 - tiefe * 14 and q[1] > 560: continue
            if r.random() < .10 + .06 * tiefe: continue
            e = V.vertices[reg]; e = np.array(q) + (e - q) * r.uniform(.86, 1.0) * np.array([[r.uniform(.84, 1.06)] for _ in e]); Z.append((zitter(glatt(e, 4.6, 100), 3.4, r), tiefe, "schwamm", 2.2))
        x = -40 - tiefe * 37                             # untere Haut mit Spaltöffnung
        while x < 1660:
            b = r.uniform(100, 165); x1 = x + b - 3; tx = CO2_TOR[0]
            if x < tx + 34 and x1 > tx - 34:
                if tx - 34 - x > 30: kasten(x, tx - 34, 774, 830, tiefe, "haut", 3, 5)
                x = tx + 34; continue
            kasten(x, x1, 774 + r.uniform(-4, 4), 830 + r.uniform(-4, 4), tiefe, "haut", 3, 5); x += b
    for s in (-1, 1):                                    # Schließzellen
        w = np.linspace(0, 2 * math.pi, 60, endpoint=False); Z.append((np.stack([CO2_TOR[0] + s * 22 + 13 * np.cos(w) + s * 2.5 * np.cos(2 * w), CO2_TOR[1] + 27 * np.sin(w)], 1), 0, "schliess", 3.4))
    bx, by, ba, bb = BUENDEL                             # Leitbündel
    n = 25
    for i in range(n):                                   # Scheide
        w = i / n * 2 * math.pi; dw = 2 * math.pi / n; e = [(bx + (ba + a) * math.cos(w + c), by + (bb + a) * math.sin(w + c)) for a, c in ((-14, 0), (-14, dw * .95), (24, dw * .95), (24, 0))]; Z.append((zitter(glatt(e, 5, 80), 1.4, r), 0, "scheide", 2.6))
    P = []; vers = 0
    while vers < 14000:
        vers += 1; q = (r.uniform(bx - ba, bx + ba), r.uniform(by - bb, by + bb)); holz = q[1] < by - 4; ab = r.uniform(25, 33) if holz else r.uniform(12, 18)
        if ((q[0] - bx) / (ba - 24)) ** 2 + ((q[1] - by) / (bb - 24)) ** 2 < 1 and all((q[0] - a) ** 2 + (q[1] - c) ** 2 > ((ab + d) / 2) ** 2 for a, c, d in P): P.append((*q, ab))
    aussen = [(bx + (ba - 8) * math.cos(w), by + (bb - 8) * math.sin(w)) for w in np.linspace(0, 6.283, 44, endpoint=False)]; V = Voronoi(np.array([p[:2] for p in P] + aussen + [(bx + 420 * math.cos(w), by + 420 * math.sin(w)) for w in np.linspace(0, 6.283, 20, endpoint=False)]))
    for i, q in enumerate(P):
        reg = V.regions[V.point_region[i]]
        if -1 in reg or not reg: continue
        e = np.array(q[:2]) + (V.vertices[reg] - q[:2]) * .97; holz = q[1] < by - 4 and q[2] > 24; Z.append((glatt(e, 3.4, 60), 0, "holz" if holz else "sieb", 3.6 if holz else 1.3))
    return Z


FARBE = {"haut": ((228, 232, 208), (128, 138, 96)), "pal": ((214, 225, 184), (92, 112, 58)), "schwamm": ((217, 227, 189), (96, 116, 62)), "schliess": ((196, 214, 156), (70, 92, 40)),
         "scheide": ((222, 228, 196), (110, 122, 78)), "holz": ((238, 222, 206), (150, 78, 58)), "sieb": ((214, 222, 208), (104, 120, 116))}


def chloro(d, saat, unscharf):
    """Ein Chloroplast im Durchlicht: Scheibe mit körnigen Stapeln, zum Malnehmen."""
    d = max(5, int(d)); n = int(d * 1.5) + 4; r = np.random.default_rng(saat); y, x = np.mgrid[:n, :n] - (n - 1) / 2; w = np.arctan2(y, x); ra = d / 2 * (1 + .05 * np.sin(2 * w + saat) + .03 * np.sin(3 * w + 2 * saat))
    m = np.clip((ra - np.hypot(x, y * 1.22)) / max(1, d * .035) + .5, 0, 1); k = gaussian_filter(r.standard_normal((n, n)), max(.6, d * .030)); k = np.clip(k / (k.std() + 1e-6) * .5 + .5, 0, 1)
    k = .55 + .45 * k; k = k * (1 - .15 * np.hypot(x, y) / d); a = m * k
    if unscharf: a = gaussian_filter(m * .74, unscharf)
    s = 1 - a[..., None] * np.array([.70, .37, .86]); im = Image.fromarray((np.clip(s, 0, 1) * 255).astype("u1"))
    return im.rotate(r.uniform(-60, 60), Image.BICUBIC, fillcolor=(255, 255, 255))


def mal(bild, stueck, x, y):
    x, y = int(round(x)), int(round(y)); w, h = stueck.size; W, H = bild.size; k = (max(0, x), max(0, y), min(W, x + w), min(H, y + h))
    if k[2] <= k[0] or k[3] <= k[1]: return
    bild.paste(ImageChops.multiply(bild.crop(k), stueck.crop((k[0] - x, k[1] - y, k[2] - x, k[3] - y))), k[:2])


def innen(p, u):                                         # Punkt im Vieleck
    x, y = u; a, b = p, np.roll(p, -1, 0); c = (a[:, 1] > y) != (b[:, 1] > y); return np.count_nonzero(c & (x < (b[:, 0] - a[:, 0]) * (y - a[:, 1]) / (b[:, 1] - a[:, 1] + 1e-9) + a[:, 0])) % 2 == 1


def quer(X0, Y0, B, W=3840):
    H = W * 9 // 16; s = W / B; um = lambda p: [tuple(q) for q in (np.asarray(p) - (X0, Y0)) * s]; bild = Image.new("RGB", (W, H), GRUND); r = random.Random(3); Z = zellen(); nr = 0
    kut = Image.new("RGB", (W, H), "white"); x = np.arange(-20, 1640, 14.); ku = lambda f, a: np.stack([x, a + 2.5 * np.sin(x / 90 + f) + 1.5 * np.sin(x / 31 + f)], 1)
    ImageDraw.Draw(kut).polygon(um(np.vstack([ku(0, 38), ku(1, 53)[::-1]])), fill=(236, 226, 178)); ImageDraw.Draw(kut).line(um(ku(0, 38)), fill=(170, 160, 105), width=max(1, int(1.6 * s))); bild = ImageChops.multiply(bild, kut)
    for tiefe in (2, 1, 0):
        lage = Image.new("RGB", (W, H), "white"); weich = {2: 3.4, 1: 1.5, 0: 0}[tiefe] * s
        for p, t, art, wand in Z:
            if t != tiefe: continue
            nr += 1; lo, hi = p.min(0) - 14, p.max(0) + 14; q = random.Random(nr)
            if hi[0] < X0 or lo[0] > X0 + B or hi[1] < Y0 or lo[1] > Y0 + B * 9 / 16: continue
            w, h = [max(4, int(v)) for v in (hi - lo) * s]; st = Image.new("RGB", (w, h), "white"); d = ImageDraw.Draw(st); e = [tuple(v) for v in (p - lo) * s]; f, kante = FARBE[art]; hell = tuple(int(v + (255 - v) * (.18 + .16 * tiefe)) for v in f)
            d.polygon(e, fill=hell); zu = e + e[:2]; wb = max(1, wand * s)
            mitt = tuple((a + 2 * b) // 3 for a, b in zip(kante, f)); d.line(zu, fill=mitt, width=max(1, int(wb * 2.1)), joint="curve"); d.line(zu, fill=kante, width=max(1, int(wb * .62)), joint="curve")
            if s > 3: st = st.filter(ImageFilter.GaussianBlur(.42 * s))
            if art == "haut" and tiefe == 0 and q.random() < .3:       # Zellkern
                c = p.mean(0) + (q.uniform(-20, 20), 4); R = 11; k = Image.new("RGB", (w, h), "white"); kd = ImageDraw.Draw(k); c = (c - lo) * s; kd.ellipse([c[0] - R * s, c[1] - R * .8 * s, c[0] + R * s, c[1] + R * .8 * s], fill=(214, 206, 214)); st = ImageChops.multiply(st, k.filter(ImageFilter.GaussianBlur(1.2 * s)))
            zahl = {"pal": 40, "schwamm": 15, "schliess": 9, "scheide": 2}.get(art, 0); zahl = int(zahl * (.6 if tiefe == 2 else 1) * ((hi[1] - lo[1]) / 330 if art == "pal" else 1)); sitz = []
            for _ in range(zahl * 14):
                if len(sitz) >= zahl: break
                u = (q.uniform(lo[0], hi[0]), q.uniform(lo[1], hi[1])); g = q.uniform(13, 18) * (.62 if art == "schliess" else 1)
                if not innen(p.mean(0) + (p - p.mean(0)) * (1 - 9 / max(18, min(hi - lo) / 2)), u) or any((u[0] - a) ** 2 + (u[1] - b) ** 2 < (g * .52) ** 2 for a, b in sitz): continue
                if tiefe == 0 and math.hypot(u[0] - ZIEL[0], u[1] - ZIEL[1]) < 17: continue
                sitz.append(u); sp = chloro(g * s, nr * 97 + len(sitz), 0 if tiefe or q.random() < .55 else q.choice((.9, 1.7)) * s); mal(st, sp, (u[0] - lo[0]) * s - sp.width / 2, (u[1] - lo[1]) * s - sp.height / 2)
            mal(lage, st, (lo[0] - X0) * s, (lo[1] - Y0) * s)
        if tiefe == 0: sp = chloro(24 * s, 5, 0).rotate(0); mal(lage, sp, (ZIEL[0] - X0) * s - sp.width / 2, (ZIEL[1] - Y0) * s - sp.height / 2)
        if weich: lage = lage.filter(ImageFilter.GaussianBlur(weich)); lage = Image.blend(lage, Image.new("RGB", (W, H), "white"), .30)
        bild = ImageChops.multiply(bild, lage)
    g = np.random.default_rng(1).normal(0, 3.2, (H, W, 1)); wolke = gaussian_filter(np.random.default_rng(2).normal(size=(H // 16, W // 16)), 14); wolke = np.asarray(Image.fromarray((wolke / wolke.std() * 3).astype("f4")).resize((W, H), Image.BICUBIC))[..., None]
    return Image.fromarray(np.clip(np.asarray(bild, "f4") + g + wolke, 0, 255).astype("u1"))


def laub(W=2560, H=1440):
    r = np.random.default_rng(4); y, x = np.mgrid[:H, :W].astype("f4"); lx, rx, my = 330., 2230., 760.; mitte = lambda q: my + 60 * np.sin((q - lx) / (rx - lx) * 2.4) - 40; u = np.clip((x - lx) / (rx - lx), 0, 1)
    breite = 470 * np.maximum(0, np.sin(np.pi * u ** .78)) ** .82 * (1 - .10 * u); z_ = (x + 12 * np.sin(x / 170) + 30) / 47; zahn = np.minimum(1, breite / 160) * 8 * (.5 - .5 * np.cos(2 * np.pi * (z_ % 1) ** 1.7)); v = y - mitte(x); innen_ = np.clip(breite - zahn - np.abs(v) + .5, 0, 1) * ((x > lx) & (x < rx))
    ader = np.zeros((H, W), "f4")                       # 0 bis 1, je heller desto dicker die Ader
    def netz(ab, saat, breit, st):
        q = np.random.default_rng(saat); gx, gy = np.meshgrid(np.arange(0, W + ab, ab), np.arange(0, H + ab, ab)); p = np.stack([gx.ravel(), gy.ravel()], 1) + q.uniform(-.42, .42, (gx.size, 2)) * ab; d, _ = cKDTree(p).query(np.stack([x.ravel(), y.ravel()], 1).astype("f4"), k=2, workers=1); e = (d[:, 1] - d[:, 0]).reshape(H, W); return st * np.clip(1 - e / breit, 0, 1)
    ader = np.maximum(ader, netz(15, 1, 2.6, .30)); ader = np.maximum(ader, netz(54, 2, 4.2, .52))
    im = Image.new("L", (W, H)); d = ImageDraw.Draw(im); q = random.Random(2)
    for i in range(13):                                  # Seitenadern
        for sg in (-1, 1):
            x0 = lx + 90 + i * 135 + (32 if sg > 0 else 0); 
            if x0 > rx - 70: continue
            p = []; bb = 470 * math.sin(math.pi * min(1, (x0 + 160 - lx) / (rx - lx)) ** .78) ** .82 if x0 + 160 < rx else 60
            for k in range(41):
                t = k / 40; p.append((x0 + 235 * t ** 1.35 * (bb / 470) ** .5 + q.uniform(-.8, .8), float(mitte(x0)) + sg * bb * .96 * t))
            for k in range(40): d.line(p[k:k + 2], fill=205, width=max(2, int(9 * (1 - k / 44))))
            for k in range(6, 38, 6):                    # kleine Nebenadern
                a = p[k]; l = q.uniform(55, 95); d.line([a, (a[0] + l * .55, a[1] - sg * l * .32), (a[0] + l, a[1] - sg * l * .30)], fill=150, width=3, joint="curve")
    p = [(q_, float(mitte(q_))) for q_ in np.linspace(lx, rx, 160)]
    for k in range(159): d.line(p[k:k + 2], fill=255, width=max(3, int(20 * (1 - k / 175))))
    ader = np.maximum(ader, np.asarray(im.filter(ImageFilter.GaussianBlur(1.4)), "f4") / 255)
    wolke = gaussian_filter(r.standard_normal((H // 8, W // 8)), 7); wolke = np.asarray(Image.fromarray((wolke / wolke.std()).astype("f4")).resize((W, H), Image.BICUBIC)); korn = gaussian_filter(r.standard_normal((H, W)).astype("f4"), 1.1); korn /= korn.std()
    neben = gaussian_filter(np.asarray(im, "f4") / 255, 16); hell = 1 + .05 * wolke + .055 * korn - .20 * neben; f = np.array([92, 134, 44], "f4") * hell[..., None]; f = f + (np.array([198, 209, 128], "f4") - f) * (ader ** 1.1)[..., None] * .82
    f *= (1 - .28 * np.exp(-np.maximum(0, breite - np.abs(v)) / 9))[..., None]; g = np.array(GRUND, "f4") * np.ones((H, W, 1), "f4")
    sch = gaussian_filter(np.roll(innen_, (14, 8), (0, 1)).astype("f4"), 16)[..., None]; g *= 1 - .20 * sch
    st = Image.new("L", (W, H)); sd = ImageDraw.Draw(st); sp = [(lx + 8 - 250 * t, float(mitte(lx)) + 60 * t * t) for t in np.linspace(0, 1, 30)]                       # Blattstiel
    for k in range(29): sd.line(sp[k:k + 2], fill=255, width=int(20 + 8 * (k / 29) ** 3))
    a = np.asarray(st.filter(ImageFilter.GaussianBlur(1)), "f4")[..., None] / 255; g = g + (np.array([150, 170, 82], "f4") * (1 + .04 * korn[..., None]) - g) * a; aus = g + (f - g) * innen_[..., None]
    return Image.fromarray(np.clip(aus + r.normal(0, 2, (H, W, 1)), 0, 255).astype("u1"))


if __name__ == "__main__":
    if sys.argv[1] == "laub": laub().save(sys.argv[2])
    else: a = sys.argv; quer(float(a[3]), float(a[4]), float(a[5]), int(a[6]) if len(a) > 6 else 3840).save(a[2])
