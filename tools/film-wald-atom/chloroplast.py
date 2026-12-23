"""Chloroplast im Schnitt, gezeichnet nach echten Elektronenmikroskop-Bildern (kein Foto).
Alles liegt als Linien vor und wird für jede Vergrößerung neu gezeichnet, darum bleibt es auch nah scharf.
1 Welteinheit = 3,1 nm. Aufruf: chloroplast.py ORDNER VON BIS [SCHRITT] [BREITE]   (Bilder 0 bis 119, 24 B/s)
"""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, map_coordinates

ORT, VON, BIS = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); SCHRITT = int(sys.argv[4]) if len(sys.argv) > 4 else 1
W = int(sys.argv[5]) if len(sys.argv) > 5 else 1920; H = W * 9 // 16; os.makedirs(ORT, exist_ok=True); random.seed(8)


weich = lambda t: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, t)))


def ln(saat, fr):
    a = np.random.default_rng(saat).normal(size=400); a = gaussian_filter(a, 1.2); a /= a.std(); return lambda x: np.interp((np.asarray(x, float) + 3000) * fr % 399, np.arange(400), a)


def feld(sig, saat, q=8):
    a = gaussian_filter(np.random.default_rng(saat).normal(size=(1400 // q, 2300 // q)), sig / q); return a / a.std()


n1, n2, n3, n4 = ln(1, .0035), ln(2, .004), ln(3, .006), ln(4, .012)
V = [feld(130, 21), feld(40, 22), feld(130, 23), feld(40, 24)]
def hole(f, x, y): return map_coordinates(f, [(np.asarray(y) + 160) / 8, (np.asarray(x) + 190) / 8], order=1, mode="nearest")
def biege(p):                                            # verbiegt alles leicht, damit nichts wie mit dem Lineal wirkt
    p = np.asarray(p, float); x, y = p[:, 0], p[:, 1]; return np.stack([x - 15 * hole(V[2], x, y) - 3.5 * hole(V[3], x, y), y - 15 * hole(V[0], x, y) - 3.5 * hole(V[1], x, y)], 1)


CX, L, HM, P = 965, 800, 335, 5.6                        # P = Abstand zweier Membranen im Stapel (17 nm)
def c(x): u = (x - CX) / L; return 505 + 70 * u * u - 28 * u + 7 * n1(x)
def h(x): u = np.minimum(1, np.abs(x - CX) / L); return HM * (1 - u ** 2.5) ** .62 * (1 + .03 * n2(x))
def yv(x, t): return c(x) + t * h(x) * .98 + 3.2 * n3(x + t * 2000)
def drin(x, y, r=16): return abs(x - CX) < L - 20 and abs(y - c(x)) < h(x) - r
F = []                                                   # Zeichenliste: (Art, Punkte, Grau, Breite, Held)
def flaeche(p, g, held=0): F.append(("f", biege(p), g, 0, held))
def linie(p, g, b, held=0): F.append(("l", biege(p), g, b, held))
def membran(p, g=46, b=2.5, held=0): F.append(("m", biege(p), g, b, held))
def punkt(x, y, r, g, held=0): F.append(("p", biege([(x, y)]), g, r, held))


def rand_(off, n=700):
    w = np.linspace(0, 2 * math.pi, n, endpoint=False) + .004; x = CX + L * np.sign(np.cos(w)) * np.abs(np.cos(w)) ** .9; s = np.sign(np.sin(w))
    y = c(x) + s * h(x) + 5 * n3(x * 1.4 + s * 900) * np.minimum(1, np.abs(np.sin(w)) * 3); m = np.stack([x, y], 1); t = np.roll(m, -3, 0) - np.roll(m, 3, 0); t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9
    m += np.stack([t[:, 1], -t[:, 0]], 1) * -off; return np.concatenate([m, m[:1]])
def rund(x, y, a, b, t=0, un=.05, saat=1, n=70):
    w = np.linspace(0, 2 * math.pi, n); nn = ln(saat, 1.0); r = 1 + un * (nn(5 + 4 * np.cos(w)) + nn(50 + 4 * np.sin(w))) / 1.5; u, v = a * r * np.cos(w), b * r * np.sin(w); return np.stack([x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t)], 1)


# ------------------------------------------------------------ Umgebung: Vakuole, Zellplasma, Zellwand, Nachbarn
X = np.arange(-420, 2360, 12.)
vak = lambda x: 40 + 34 * n1(x + 700) + 6 * n4(x)
wand = lambda x: 985 + 16 * n1(x + 1500) - 30 * ((x - 960) / 960) ** 2
flaeche(np.concatenate([[(-420, -500)], np.stack([X, vak(X)], 1), [(2360, -500)]]), 226); membran(np.stack([X, vak(X)], 1), 92, 2.8)
def mito(x, y, a, b, t, saat):
    flaeche(rund(x, y, a, b, t, .05, saat), 206); flaeche(rund(x, y, a - 7, b - 7, t, .05, saat), 140)
    r = random.Random(saat); ct, st = math.cos(t), math.sin(t); u = -a * .86
    while u < a * .86:                                   # Einfaltungen der inneren Membran
        hh = b * math.sqrt(max(0, 1 - (u / a) ** 2)) - 9; oben = r.random() < .5; l = r.uniform(.9, 1.6) * hh; br = r.uniform(5, 8); s = -1 if oben else 1; ws = np.linspace(0, 1, 12); q = r.uniform(-14, 14)
        p = [(u - br / 2 + q * k, s * (hh - l * k)) for k in ws] + [(u + br / 2 + q * k, s * (hh - l * k)) for k in ws[::-1]]; p = [(x + i * ct - j * st, y + i * st + j * ct) for i, j in p]
        flaeche(p, 214); membran(p, 66, 2.0); u += r.uniform(13, 21)
    membran(rund(x, y, a, b, t, .05, saat), 60, 2.5); membran(rund(x, y, a - 7, b - 7, t, .05, saat), 62, 2.3)
    for _ in range(9): punkt(x + r.uniform(-.7, .7) * a * ct, y + r.uniform(-.5, .5) * b, r.uniform(2.5, 4), 60)
orte = [(150, 250, 165, 74, -.45, 5), (1735, 845, 190, 80, -.32, 6)]
def nah_mito(x, y): return any(((x - m[0]) / m[2]) ** 2 + ((y - m[1]) / (m[3] * 1.5)) ** 2 < 1.1 for m in orte)
for _ in range(9000):
    x, y = random.uniform(-300, 2220), random.uniform(20, 990)
    if y > vak(x) + 8 and y < wand(x) - 14: punkt(x, y, random.uniform(1.3, 2.7), random.randint(92, 142))
def er(x0, x1, y0, saat):                                # raues Membransystem mit Körnchen (Ribosomen)
    k = ln(saat, .006); x = np.arange(x0, x1, 9.); y = y0 + 22 * k(x); b = 5 + 2.2 * k(x * 2.2 + 300); b[0] = b[-1] = .5
    p = np.concatenate([np.stack([x, y - b], 1), np.stack([x, y + b], 1)[::-1]]); flaeche(p, 214); membran(np.concatenate([p, p[:1]]), 74, 2.1)
    for i in range(1, len(x) - 1):
        for s in (-1, 1):
            if random.random() < .8: punkt(x[i] + random.uniform(-3, 3), y[i] + s * (b[i] + 3.6), 2.5, 66)
for a in [(-250, 420, 905, 31), (-200, 300, 940, 32), (1430, 2150, 130, 33), (1520, 2200, 170, 34), (-300, 30, 420, 35), (520, 1180, 905, 36)]: er(*a)
for m in orte: mito(*m)
for gx, gy, n in [(1640, 255, 16), (330, 110, 12), (120, 800, 14), (1800, 330, 12)]:
    for _ in range(n):
        x, y, r = gx + random.gauss(0, 55), gy + random.gauss(0, 32), random.uniform(7, 20)
        if drin(x, y, -r - 12) or nah_mito(x, y): continue
        p = rund(x, y, r * random.uniform(1, 1.4), r, random.uniform(0, 3), .10, int(x * 3 + y)); flaeche(p, random.randint(196, 220)); membran(p, random.randint(74, 104), 2.1)
flaeche(np.concatenate([np.stack([X, wand(X)], 1), [(2360, 1700), (-420, 1700)]]), 138)
for i in range(90): linie(np.stack([X, wand(X) + 4 + i * 5.2 + 3 * n4(X + i * 60)], 1), 138 + random.randint(-15, 13), random.uniform(1.5, 5))
membran(np.stack([X, wand(X) - 9 + 3 * n4(X + 99)], 1), 66, 2.5)

# ------------------------------------------------------------ Hülle und Grundsubstanz
flaeche(rand_(0), 207); flaeche(rand_(8), 165)
for _ in range(9500):
    x, y = random.uniform(170, 1760), random.uniform(130, 900); r = random.uniform(1.0, 2.7)
    if drin(x, y): punkt(x, y, r, random.randint(116, 153))
r2 = random.Random(77)
for i in range(46000):                                   # Rubisco (Ringe) und Ribosomen (dunkel), dicht in der ganzen Grundsubstanz
    x, y = r2.uniform(170, 1760), r2.uniform(130, 900)
    if not drin(x, y): continue
    if i % 48 == 0: punkt(x, y, r2.uniform(2.5, 3.2), r2.randint(66, 92)); punkt(x + 1.2, y - 2, 1.7, 84); continue
    r = r2.uniform(1.4, 2.0); g = r2.randint(116, 150); punkt(x, y, r, g); punkt(x, y, r * .45, g + 30)
KO = [(640, 585, 138, 58, .04), (1330, 410, 105, 43, .05)]
def frei(x, y, m=1.12): return all(((x - k[0]) / k[2]) ** 2 + ((y - k[1]) / k[3]) ** 2 > m * m for k in KO)
# Stapel: der grüne zuerst gesetzt, die anderen füllen auf
ebenen = np.linspace(-.82, .82, 11); ST = [(985, 1125, float(ebenen[5]) - .06, 13)]
for t in ebenen:
    x = CX - L * .94 + random.uniform(0, 110)
    while x < CX + L * .92:
        b, n = random.uniform(75, 180), random.randint(5, 15)
        if h(x) * (1 - abs(t)) > n * P / 2 + 13 and h(x + b) * (1 - abs(t)) > n * P / 2 + 13 and all(frei(x + b * q, yv(x + b * q, t) + w, 1.12) for w in (-n * P / 2, 0, n * P / 2) for q in (0, .5, 1)):
            if all(x > q[1] + 16 or x + b < q[0] - 16 or abs(yv(x + b / 2, t) - yv(x + b / 2, q[2])) > (n + q[3]) * P / 2 + 8 for q in ST): ST.append((x, x + b, t, n))
        x += b + random.uniform(25, 110)
HELD = ST[0]
for x0, x1, t, n in ST:                                  # Verbindungen: laufen aus dem Stapel heraus zum Nachbarn
    held = (x0, x1, t, n) == HELD
    for k in range(n + 1):
        if random.random() > (.55 if not held else .7): continue
        s = random.choice((-1, 1)); a = x1 - 12 if s > 0 else x0 + 12; l = random.uniform(70, 340); o = (k - n / 2) * P; zug = random.uniform(-10, 10)
        lauf = lambda x, a=a, l=l, o=o, zug=zug, d=0: yv(x, t) + o * (1 - .35 * np.minimum(1, abs(x - a) / l)) + zug * (np.minimum(1, abs(x - a) / l)) ** 2 + d
        xs = np.linspace(min(a, a + s * l), max(a, a + s * l), max(6, int(l / 6))); ys = lauf(xs); gut = [drin(u, v, 13) and bool(frei(u, v)) for u, v in zip(xs, ys)]
        if sum(gut) < 5: continue
        xs, ys = xs[gut], ys[gut]; dk = np.full(len(xs), 1.9) + .5 * n4(xs + k * 90); dk[0] = dk[-1] = .3; m = np.concatenate([np.stack([xs, ys - dk], 1), np.stack([xs, ys + dk], 1)[::-1]]); flaeche(m, 172); membran(np.concatenate([m, m[:1]]), 84, 1.7)
ZIEL = None
for x0, x1, t, n in ST:
    held = int((x0, x1, t, n) == HELD); sch = random.uniform(-45, 45) * (1 - .6 * held); un = 13 * (1 - .5 * held); g0 = random.randint(-6, 14) * (1 - held)
    for k in range(n):                                   # jede Scheibe: flacher Sack mit heller Mitte
        q = (k + .5) / n - .5; a = x0 + sch * q + 80 * q * q + random.uniform(-un, un); e = x1 + sch * q - 80 * q * q + random.uniform(-un, un); o = (k + .5 - n / 2) * P; x = np.linspace(a, e, max(8, int((e - a) / 5))); y = yv(x, t) + o; ha = np.full(len(x), P * .5 - 1.0); ha[0] = ha[-1] = .5; ha[1] = ha[-2] = 1.3
        p = np.concatenate([np.stack([x, y - ha], 1), np.stack([x, y + ha], 1)[::-1]]); flaeche(np.concatenate([[(a, y[0] - P / 2)], np.stack([x, y - P / 2], 1), np.stack([x, y + P / 2], 1)[::-1]]), 78 + g0, held); flaeche(p, 146 + g0 // 2, held); membran(np.concatenate([p, p[:1]]), 38 + g0, 2.0, held)
        if held and k == 0: i = len(x) // 2; ZIEL = biege([(x[i], y[i])])[0]
for x, y, a, b, t in KO:                                 # Stärkekörner mit feinen Schichten
    flaeche(rund(x, y, a, b, t, .035, int(x)), 210)
    for k in np.arange(.93, .1, -.085): linie(rund(x - a * .22 * (1 - k), y, a * k, b * k, t, .035, int(x)), 203 + random.randint(-5, 4), 1.6)
    linie(rund(x, y, a, b, t, .035, int(x)), 138, 2.6)
for _ in range(34):                                      # Fetttröpfchen
    x = random.uniform(240, 1700); t = random.uniform(-.85, .85); y = float(yv(x, t))
    if drin(x, y, 24) and frei(x, y, 1.2) and not any(q[0] - 16 < x < q[1] + 16 and abs(y - yv(x, q[2])) < q[3] * P / 2 + 14 for q in ST):
        for _ in range(random.randint(1, 3)):
            r = random.uniform(5, 12); p = rund(x + random.uniform(-15, 15), y + random.uniform(-9, 9), r, r * .88, 0, .05, int(x)); flaeche(p, random.randint(32, 50)); linie(p, 24, 1.5)
# Eiweiße in den Membranen des grünen Stapels, sichtbar erst in der Nahsicht
for k in range(HELD[3] + 1):
    for s in (-1, 1):
        x = HELD[0] + 22
        while x < HELD[1] - 22:
            punkt(x, float(yv(x, HELD[2])) + (k - HELD[3] / 2) * P + s * random.uniform(.5, 1.3), random.uniform(.55, 1.15), random.randint(20, 62), 1); x += random.uniform(1.6, 4.5)
membran(rand_(0), 56, 2.6); membran(rand_(8), 58, 2.6)
GR = [(f[1].min(0) - 12, f[1].max(0) + 12) for f in F]
def kachel(sig, saat):                                   # nahtlos wiederholbares Rauschen für die Nahsicht
    a = gaussian_filter(np.random.default_rng(saat).normal(size=(512, 512)), sig, mode="wrap"); return (a / a.std()).astype("f")
KA = [kachel(s, 40 + i) for i, s in enumerate((2, 3, 2, 2, 3))]
def korn(i, wx, wy, texel): return map_coordinates(KA[i], [wy / texel, wx / texel], order=1, mode="grid-wrap")
GEW = [feld(170, 3), feld(150, 4), feld(40, 5), feld(12, 6)]


def bild(cx, cy, breite, f, gruen):
    """Zeichnet den Ausschnitt mit Mittelpunkt (cx, cy) und Breite in Welteinheiten."""
    K = 2; s = W * K / breite; x0, y0 = cx - breite / 2, cy - breite * 9 / 32; im = Image.new("L", (W * K, H * K), 203); d = ImageDraw.Draw(im); tint = Image.new("L", (W * K // 4, H * K // 4), 0); td = ImageDraw.Draw(tint); fein = s / K > 5
    um = lambda p: list(map(tuple, (p - [x0, y0]) * s))
    for (art, p, g, b, held), (lo, hi) in zip(F, GR):
        if hi[0] < x0 or hi[1] < y0 or lo[0] > x0 + breite or lo[1] > y0 + breite * 9 / 16: continue
        q = um(p)
        if art == "p": r = b * s; d.ellipse([q[0][0] - r, q[0][1] - r, q[0][0] + r, q[0][1] + r], fill=g)
        if art == "p" and held: r /= 4; td.ellipse([q[0][0] / 4 - r, q[0][1] / 4 - r, q[0][0] / 4 + r, q[0][1] / 4 + r], fill=255)
        if art == "p": continue
        if art == "f": d.polygon(q, fill=g)
        else:
            d.line(q, fill=g, width=max(1, round(b * s)), joint="curve")
            if art == "m" and fein: d.line(q, fill=int(g + 74 * min(1, (s / K - 5) / 8)), width=max(1, round(b * s * .30)), joint="curve")   # nah: Membran als Doppelschicht
        if held:
            q4 = [(x / 4, y / 4) for x, y in q]
            if art == "f": td.polygon(q4, fill=255)
            else: td.line(q4, fill=255, width=max(1, round(b * s / 4)))
    a = np.asarray(im.resize((W, H), Image.BOX)).astype("f"); t = np.asarray(tint.resize((W, H), Image.BILINEAR)).astype("f") / 255; k = W / 1920
    nah = weich((math.log(W / breite) - math.log(2.2)) / 1.6)
    if nah > 0:                                          # Nahsicht: Eiweiße in den Membranen, unscharfe Ränder, körniges Material
        yy, xx = np.mgrid[0:H, 0:W].astype("f"); wx, wy = x0 + xx * breite / W, y0 + yy * breite / W; px = W / breite; dv = [.16 * korn(i, wx, wy, .55) + .10 * korn(i + 2, wx, wy, .22) for i in (0, 1)]
        nahbild = map_coordinates(gaussian_filter(a, .13 * px), [yy + dv[0] * px, xx + dv[1] * px], order=1, mode="nearest"); t = map_coordinates(t, [yy + dv[0] * px, xx + dv[1] * px], order=1, mode="nearest")
        nahbild = 112 + (nahbild - 112) * .92 + 8 * korn(4, wx, wy, .62) + 9 * korn(3, wx, wy, .26) + 6 * korn(0, wx, wy, .11); a = a * (1 - nah) + nahbild * nah
    yy, xx = np.mgrid[0:H:4, 0:W:4]; wx, wy = x0 + xx * breite / W, y0 + yy * breite / W
    gross = lambda i: np.asarray(Image.fromarray(hole(GEW[i], wx, wy).astype("f")).resize((W, H), 2))
    un = np.clip(gross(0) * .35 + .35, 0, 1); a = gaussian_filter(a, .75 * k) * (1 - un) + gaussian_filter(a, 1.9 * k) * un
    a = a * (1 + .045 * gross(1)) + 5 * gross(2) + 3.5 * gross(3); r = np.random.default_rng(f // 2)
    a += gaussian_filter(r.normal(size=(H, W)).astype("f"), .9 * max(k, .6)) * 20 + r.normal(size=(H, W)) * 3.5; a = (a - 120) * 1.12 + 122
    yy, xx = np.mgrid[0:H, 0:W]; a *= 1 - .10 * (((xx - W / 2) / W * 2) ** 2 + ((yy - H / 2) / H * 2) ** 2)
    t = gaussian_filter(t, 1.4 * k)[..., None] * gruen; g = np.clip(a, 0, 255)[..., None]; grau = g * np.array([.985, .99, 1.]); gr = g * np.array([.64, 1.04, .46]) + np.array([4, 24, 2])
    return Image.fromarray(np.clip(grau * (1 - t) + gr * t, 0, 255).astype("u1"))


if __name__ == "__main__":
    A, B = (965., 520., 1840.), (float(ZIEL[0]), float(ZIEL[1]) + 2.75, 45.7)      # Ende passt genau auf das erste Bild von membran.py: gleicher Maßstab, oberste Scheibe an gleicher Stelle
    for f in range(VON, BIS + 1, SCHRITT):
        z = f"{ORT}/f{f:03d}.png"
        if os.path.exists(z): continue
        p = weich((f - 44) / 78.); br = A[2] * (B[2] / A[2]) ** p * (1 - .03 * weich(f / 44.) * (1 - p)); w = (br - B[2]) / (A[2] - B[2])
        bild(B[0] + (A[0] - B[0]) * w, B[1] + (A[1] - B[1]) * w, br, f, .72 * weich((f - 18) / 22.)).save(z)
