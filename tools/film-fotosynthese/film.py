"""Film „Fotosynthese“ (2. Fassung, Mikroskop-Look): setzt jedes Bild aus gezeichneten Hintergründen und den Teilchen zusammen.
    python3 film.py bild ZIEL VON BIS [SCHRITT]   schreibt ZIEL/f0000.png …
    python3 film.py lage                          schreibt lage.json (Namen für die Filmseite, Prozent)
Braucht im selben Ordner: laub.png, q0.png (0 0 1600), q1.png, q2.png (blatt.py), grau.png, gruen.png (chloroplast.py), teilchen.png + teilchen.json (teilchen.py), andika-b.ttf
"""
import json, math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter

W, H, FPS, DAUER = 1280, 720, 24, 18.6
LICHT = 11.0
SCHNITT_X = 1290
ZIEL, BENDE = (842, 235), 44.
EBENEN = [("q0.png", 0, 0, 1600.), ("q1.png", 642, 122.5, 400.), ("q2.png", 787, 204.0625, 110.)]

kl = lambda v: min(1., max(0., v))
w3 = lambda v: (lambda q: q * q * (3 - 2 * q))(kl(v))
ein = lambda v: kl(v) ** 3
aus3 = lambda v: 1 - (1 - kl(v)) ** 3
def feder(v, a=1.4): v = kl(v); return 1 + (a + 1) * (v - 1) ** 3 + a * (v - 1) ** 2
def zurueck(v, a=1.5): v = kl(v); return (a + 1) * v ** 3 - a * v ** 2    # erst kurz zurück, dann los
misch = lambda a, b, t: a + (b - a) * t

# Plätze im Chloroplasten-Bild, in Anteilen der Bildbreite und -höhe
K = 98 / 36 / 20
def platz(x, z): return .5 + x * K, .5 - z * K * 16 / 9
q = random.Random(4); j = lambda: q.uniform(-.05, .05)
P_H2O = [platz(x + j(), z + j()) for x, z in [(-3.18, 1.55), (-2.46, 1.40), (-3.20, .92), (-2.58, .70), (-3.16, .30), (-2.92, -.24)]]
P_CO2 = [platz(x + j(), z + j()) for x, z in [(-3.06, -.76), (-2.30, -.92), (-3.10, -1.24), (-2.34, -1.42), (-3.06, -1.70), (-2.30, -1.86 + .02)]]
P_O2 = [platz(x + j(), z + j()) for x, z in [(2.44, 1.46), (3.10, 1.62), (2.58, .96), (3.22, 1.10), (2.92, .56), (3.20, .06)]]
P_Z = platz(2.86, -1.10)
STAPEL = [(.30, .56), (.29, .40), (.38, .30), (.45, .45), (.53, .47), (.47, .53)]     # hier geht Wasser hinein, hier entsteht Sauerstoff
RAUM = [(.33, .66), (.40, .57), (.36, .50), (.45, .69), (.43, .62), (.40, .72)]
O_AUS = [(.62, .29), (.55, .30), (.62, .47), (.70, .48), (.69, .55), (.75, .50)]
GR = {"co2": .33, "h2o": .34, "o2": .36, "zucker": .43}


def kurve(p, t):
    """Weicher Weg durch Punkte (Catmull-Rom)."""
    n = len(p) - 1; u = kl(t) * n; i = min(n - 1, int(u)); u -= i; a, b, c, d = [np.array(p[min(n, max(0, k))], float) for k in (i - 1, i, i + 1, i + 2)]
    return .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)


def kamera_b(t):
    """Blattquerschnitt: Mitte und Breite des Ausschnitts."""
    v = w3((t - 5.5) / 3.1); b = 1600 * (BENDE / 1600) ** v; a = (1600 - b) / (1600 - BENDE); return misch(800, ZIEL[0], a), misch(450, ZIEL[1], a), b


def zustand(t):
    """Alle Teilchen zur Zeit t: (Stoff, Nummer, x, y in Anteilen, Größe, Deckkraft, Drehung)."""
    Z = []; ruhe = lambda i, a=.0035: (a * math.sin(t * 1.5 + i * 1.9), a * 1.6 * math.sin(t * 1.9 + i * 2.7)); dreh = lambda i: 5 * math.sin(t * 1.1 + i * 2.1)
    if 2.9 < t < 8.8:
        cx, cy, b = kamera_b(t); h = b * 9 / 16
        for st, plaetze, start, weg in (("co2", P_CO2, 3.0, [(955, 960), (955, 800), (962, 690), (935, 560), (884, 462), (862, 360)]), ("h2o", P_H2O, 3.2, [(452, 520), (520, 470), (612, 452), (705, 458), (790, 440), (822, 340)])):
            for i in range(6):
                s = start - .15 + .40 * i; v = (t - s) / (8.25 - .02 * i - s) if i else (t - s) / (7.9 - s)
                if v <= 0: continue
                v = kl(v); v = 1 - (1 - v) ** 1.7 if v < 1 else 1
                e = (ZIEL[0] + (plaetze[i][0] - .5) * BENDE, ZIEL[1] + (plaetze[i][1] - .5) * BENDE * 9 / 16); x, y = kurve([(a + (7 if i % 2 else -7) * (k > 1) * (st == 'co2'), c + (9 if i % 2 else -9) * (0 < k < 5) * (st == 'h2o')) for k, (a, c) in enumerate(weg)] + [e], v)
                f = w3((t - 6.0) / 2.4); g = GR[st] * misch(.62, 1, f); an = aus3((t - s) / .35) if st == "h2o" else 1; a, c = ruhe(i); Z.append((st, i, (x - cx) / b + .5 + a * f, (y - cy) / h + .5 + c * f, g * (.4 + .6 * an), an, dreh(i)))
    if t >= 8.8:
        for st, plaetze, ziele, s0 in (("h2o", P_H2O, STAPEL, LICHT + .75), ("co2", P_CO2, RAUM, LICHT + .95)):
            for i in range(6):
                s = s0 + .13 * i; v = (t - s) / 1.05; a, c = ruhe(i); a *= 1 - kl(v * 4); c *= 1 - kl(v * 4)
                if v < 1: p = zurueck(v); k = kl((v - .72) / .28); Z.append((st, i, misch(plaetze[i][0], ziele[i][0], p) + a, misch(plaetze[i][1], ziele[i][1], p) + c, GR[st] * (1 - .5 * w3((v - .35) / .65)), 1 - k * k, dreh(i)))
        for i in range(6):                               # Sauerstoff: leicht und schnell
            v = (t - (13.25 + .17 * i)) / 1.25
            if v > 0: p = feder(v); a, c = ruhe(i + 3, .0035 * kl(v)); Z.append(("o2", i, misch(O_AUS[i][0], P_O2[i][0], p) + a, misch(O_AUS[i][1], P_O2[i][1], p) + c, GR["o2"] * misch(.35, 1, aus3(v)), kl(v * 5), dreh(i)))
        v = (t - 14.35) / 1.55                           # Traubenzucker: schwer und langsam
        if v > 0: e = w3(kl(v / .45)); p = kl((v - .38) / .62) ** 2.1; n = max(0, t - 15.9); Z.append(("zucker", 0, misch(.55, P_Z[0], p), misch(.60, P_Z[1], p) - .035 * math.sin(math.pi * p) + .010 * math.exp(-n * 7) * math.sin(n * 26) * (v > 1), GR["zucker"] * misch(.25, 1, e), kl(v * 5), 0))
        for st, plaetze, s0 in (("h2o", P_H2O, 16.35), ("co2", P_CO2, 16.45)):     # neue Stoffe stehen bereit
            for i in range(6):
                v = (t - s0 - .07 * i) / .95
                if v > 0: p = aus3(v); a, c = ruhe(i, .0035 * kl(v)); Z.append((st, i, misch(plaetze[i][0] - .30, plaetze[i][0], p) + a, plaetze[i][1] + c, GR[st], 1, dreh(i)))
    return Z


class Film:
    def __init__(s):
        s.laub = Image.open("laub.png").convert("RGB"); s.eb = [(Image.open(n).convert("RGB"), x, y, b) for n, x, y, b in EBENEN]
        s.grau, s.gruen = [np.asarray(Image.open(n).convert("RGB").resize((W * 5 // 4, H * 5 // 4), Image.LANCZOS)) for n in ("grau.png", "gruen.png")]
        hh, ww = s.grau.shape[:2]; y, x = np.mgrid[:hh:4, :ww:4].astype("f4"); x /= ww; y /= hh; dx, dy = .34, .94; lang = (x - .30) * dx + y * dy * .5625     # Weg entlang des Lichts
        quer = np.abs((x - .33) * dy * 1.0 - y * .5625 * dx * 1.0); s.weg = lang / lang.max(); s.strahl = np.clip(1 - (quer - .16 - .20 * y) / .16, 0, 1); s.strahl = s.strahl ** 2 * (3 - 2 * s.strahl)
        r = np.random.default_rng(3); a = Image.fromarray(r.uniform(0, 1, (7, 11)).astype("f4")).resize((x.shape[1], x.shape[0]), Image.NEAREST); s.eigen = gaussian_filter(np.asarray(a), 6)
        T = Image.open("teilchen.png").convert("RGBA"); s.t = {}
        for n, (x0, x1) in json.load(open("teilchen.json")).items():
            k = T.crop((x0, 0, x1, T.height)); bb = k.getbbox(); m = (T.height // 2 - bb[1], bb[3] - T.height // 2); hh = max(m) + 40; k = k.crop((0, T.height // 2 - hh, k.width, T.height // 2 + hh)); s.t[n] = k

    def teilchen(s, bild, Z):
        for st, i, x, y, g, a, d in Z:
            if a <= .01: continue
            k = s.t[st]; w, h = max(4, round(k.width * g)), max(4, round(k.height * g)); k = k.resize((w, h), Image.LANCZOS)
            if abs(d) > .1: k = k.rotate(d, Image.BICUBIC)
            if a < 1: k.putalpha(k.getchannel("A").point(lambda v: int(v * a)))
            px, py = x * W - w / 2, y * H - h / 2; ix, iy = math.floor(px), math.floor(py); k = k.transform(k.size, Image.AFFINE, (1, 0, -(px - ix), 0, 1, -(py - iy)), Image.BILINEAR)
            al = k.getchannel("A"); sch = Image.new("L", (w + 24, h + 24)); sch.paste(al, (15, 18)); sch = sch.filter(ImageFilter.GaussianBlur(5)).point(lambda v: int(v * .38)); bild.paste((20, 26, 26), (ix - 12, iy - 12), sch); bild.paste(k, (ix, iy), k)
        return bild

    def a(s, t):                                         # Laubblatt
        v = w3((t - 1.1) / 1.7) ** 1.6; b = 2560 * (520 / 2560) ** v; h = b * 9 / 16; an = (2560 - b) / (2560 - 520); cx, cy = misch(1280, SCHNITT_X, an), misch(720, 640, an)
        im = s.laub.resize((W, H), Image.LANCZOS, box=(cx - b / 2, cy - h / 2, cx + b / 2, cy + h / 2)); l = w3((t - .55) / .65)
        if l > 0:                                        # Schnittlinie
            o = Image.new("L", (W * 2, H * 2)); d = ImageDraw.Draw(o); f = 2 * W / b; X = (SCHNITT_X - cx + b / 2) * f; y = 240
            while y < 240 + 1000 * l: d.line([(X, (y - cy + h / 2) * f), (X, (min(y + 34, 240 + 1000 * l) - cy + h / 2) * f)], fill=255, width=int(9 * f)); y += 60
            o = o.resize((W, H), Image.BOX); im.paste((20, 40, 24), (0, 0), o.filter(ImageFilter.MaxFilter(5))); im.paste((255, 255, 255), (0, 0), o)
        return im

    def b(s, t):                                         # Blattquerschnitt
        cx, cy, b = kamera_b(t); h = b * 9 / 16; out = None
        for n, (im, x0, y0, br) in enumerate(s.eb):
            k = im.width / br; box = ((cx - b / 2 - x0) * k, (cy - h / 2 - y0) * k, (cx + b / 2 - x0) * k, (cy + h / 2 - y0) * k); grenze = br * .93; an = 1 if n == 0 else w3((grenze - b) / (grenze * .25))
            if an <= 0 or min(box[:2]) < -.01 or box[2] > im.width + .01 or box[3] > im.height + .01: continue
            if n < 2 and b < s.eb[n + 1][3] * .69: continue
            c = im.resize((W, H), Image.LANCZOS if box[2] - box[0] > W else Image.BICUBIC, box=box); out = c if out is None or an >= 1 else Image.blend(out, c, an)
        return out

    def c(s, t):                                         # Chloroplast: grau und dunkel, bis das Licht kommt
        l = t - LICHT; gr = lambda a: np.asarray(Image.fromarray(a.astype("f4")).resize((s.grau.shape[1], s.grau.shape[0]), Image.BILINEAR))[..., None]
        front = np.clip((l / .75 * 1.25 - s.weg) / .25, 0, 1) if l > 0 else 0 * s.weg; gru = np.clip((l - .25 - .55 * s.weg - .45 * s.eigen) / .45, 0, 1) if l > 0 else front
        g = gr(gru); bild = s.grau * (1 - g) + s.gruen * g; hell = front * (.30 + .70 * s.strahl); hell = gr(hell); dunkel = np.array([.57, .60, .65], "f4"); licht = np.array([1.08, 1.05, .93], "f4")
        bild = bild * (dunkel + (licht - dunkel) * hell); im = Image.fromarray(np.clip(bild, 0, 255).astype("u1")); z = 1.25 / (1 + .045 * w3((t - 8.6) / 8)); bw, bh = W * z, H * z; mx, my = im.width / 2, im.height / 2; n = max(0, t - 15.9); sto = 3.0 * math.exp(-n * 9) * math.sin(n * 40) if n else 0
        return im.resize((W, H), Image.LANCZOS, box=(mx - bw / 2, max(0, min(im.height - bh, my - bh / 2 + sto)), mx + bw / 2, max(0, min(im.height - bh, my - bh / 2 + sto)) + bh))

    def bild(s, t):
        if t < 2.35: im = s.a(t)
        elif t < 2.85: im = Image.blend(s.a(t), s.b(t), w3((t - 2.35) / .5))
        elif t < 8.15: im = s.b(t)
        elif t < 8.75: im = Image.blend(s.b(t), s.c(t), w3((t - 8.15) / .6))
        else: im = s.c(t)
        return s.teilchen(im, zustand(t))


def lage():
    """Orte der Namen, sechsmal je Sekunde."""
    N = []; R = lambda a, b: [a + k / 6 for k in range(int((b - a) * 6) + 1)]
    def b_ort(t, x, y): cx, cy, b = kamera_b(t); return round(100 * ((x - cx) / b + .5), 1), round(100 * ((y - cy) / (b * 9 / 16) + .5), 1)
    def teil(t, st, i): return next((round(100 * z[2], 1), round(100 * z[3], 1)) for z in zustand(t) if z[0] == st and z[1] == i)
    def neu(nr, n, seite, a, b, f, bis=True): N.append(dict(nr=nr, name=n, seite=seite, von=a, bis=b if bis else None, bahn=[(round(t, 2), *f(t)) for t in R(a, b)]))
    neu(1, "Laubblatt", "oben", .2, 1.4, lambda t: (32, 27)); neu(2, "Spaltöffnung", "rechts", 3.0, 5.7, lambda t: b_ort(t, 975, 803)); neu(3, "Leitbündel", "unten", 3.0, 5.7, lambda t: b_ort(t, 430, 700))
    neu(4, "Kohlenstoffdioxid", "rechts", 4.4, 6.4, lambda t: (lambda p: (round(p[0] + 3.4, 1), p[1]))(teil(t, "co2", 0))); neu(5, "Wasser", "oben", 4.4, 6.4, lambda t: (lambda p: (p[0], round(p[1] - 4.2, 1)))(teil(t, "h2o", 0)))
    neu(6, "Chloroplast", "oben", 9.0, LICHT, lambda t: (50, 28)); neu(5, "Wasser", "rechts", 9.0, LICHT, lambda t: (19.5, 32)); neu(4, "Kohlenstoffdioxid", "rechts", 9.0, LICHT, lambda t: (22, 88))
    neu(7, "Licht", "rechts", LICHT + .4, DAUER, lambda t: (34, 7), False); neu(8, "Sauerstoff", "links", 14.9, DAUER, lambda t: (79, 21), False); neu(9, "Traubenzucker", "links", 16.0, DAUER, lambda t: (81.5, 88), False)
    neu(5, "Wasser", "rechts", 17.4, DAUER, lambda t: (19.5, 32), False); neu(4, "Kohlenstoffdioxid", "rechts", 17.4, DAUER, lambda t: (22, 88), False); neu(6, "Chloroplast", "oben", 16.0, DAUER, lambda t: (50, 28), False)
    json.dump(N, open("lage.json", "w"), ensure_ascii=False)


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    if sys.argv[1] == "lage": lage()
    else:
        z = sys.argv[2]; os.makedirs(z, exist_ok=True); F = Film()
        for n in range(int(sys.argv[3]), min(int(sys.argv[4]), int(DAUER * FPS)), int(sys.argv[5]) if len(sys.argv) > 5 else 1): F.bild(n / FPS).save(f"{z}/f{n:04d}.png", compress_level=1)
