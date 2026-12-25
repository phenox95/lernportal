#!/usr/bin/env python3
"""Baut die Datengrundlage fuer werkzeuge/hochwasser (Spree von der Quelle bis Berlin).

Quellen (beide frei und aus dem Container erreichbar):
- Flusslauf: Natural Earth 10m "rivers_europe" (gemeinfrei), raw.githubusercontent.com
- Hoehen: Copernicus DEM GLO-30 (Copernicus, Amazon Open Data), copernicus-dem-30m.s3.amazonaws.com

Rechenweg
1. Alle Abschnitte mit dem Namen "Spree" werden an ihren Endpunkten zu einem Zug verbunden,
   beginnend an der Quelle (Oberlausitz) und abgeschnitten an der Muendung in die Havel (Spandau).
2. Der Zug wird alle 2 km neu abgetastet (Entfernung auf der Kugel, Erdradius 6371 km).
3. Je Punkt wird aus dem Hoehenmodell das Minimum in einem Fenster von +-7 Zellen (etwa 200 m) genommen.
   Begruendung: der Flusslauf von Natural Earth ist stark vereinfacht und liegt oft einige 100 m neben
   dem echten Bett; der Fluss ist aber die tiefste Stelle im Tal. Danach wird die Reihe flussabwaerts
   monoton gemacht (laufendes Minimum), weil ein Fluss nicht bergauf fliesst.
4. Ausgabe: werkzeuge/hochwasser/lauf.js (Punkte, Kilometer, Hoehen, Orte).

Aufruf: python3 tools/spree-modell/lauf.py
"""
import io, json, math, pathlib, sys, urllib.request
import numpy as np
import tifffile

HIER = pathlib.Path(__file__).resolve().parent
ZIEL = HIER.parent.parent / "werkzeuge" / "hochwasser" / "lauf.js"
CACHE = pathlib.Path("/tmp/lp-spree-cache")
FLUSS = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_rivers_europe.geojson"
COP = ("https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_{ns}{lat:02d}_00_{ew}{lon:03d}_00_DEM"
       "/Copernicus_DSM_COG_10_{ns}{lat:02d}_00_{ew}{lon:03d}_00_DEM.tif")
QUELLE = (14.834483, 51.110582)      # Spreequelle bei Ebersbach-Neugersdorf
MUENDUNG = (13.202729, 52.513454)    # Muendung in die Havel, Berlin-Spandau
SCHRITT = 2.0                        # km zwischen zwei Punkten
R = 6371.0

# Orte am Lauf (Laenge, Breite); der Kilometer wird aus dem Lauf berechnet
# Hinweis: Natural Earth folgt im Oberlauf einem oestlichen Quellarm; Bautzen liegt 24 km daneben
# und bekommt deshalb keinen Punkt. Alle anderen Orte liegen weniger als 3,5 km neben der Linie.
ORTE = [
    ("Oberlauf im Lausitzer Bergland", 14.8345, 51.1106),
    ("Talsperre Spremberg", 14.4360, 51.5620),
    ("Cottbus", 14.3340, 51.7600),
    ("Spreewald (Lübbenau)", 13.9970, 51.8630),
    ("Lübben", 13.8930, 51.9440),
    ("Berlin-Köpenick", 13.5760, 52.4400),
    ("Berlin-Mitte", 13.4000, 52.5180),
]


def hole(url, name):
    CACHE.mkdir(parents=True, exist_ok=True)
    p = CACHE / name
    if not p.exists():
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "lernportal-daten"}), timeout=300) as r:
            p.write_bytes(r.read())
    return p


def weg(a, b):
    """Entfernung in km zwischen zwei Punkten (Laenge, Breite)."""
    la1, la2 = math.radians(a[1]), math.radians(b[1])
    dl = math.radians(b[0] - a[0])
    dp = la2 - la1
    x = math.sin(dp / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(min(1.0, math.sqrt(x)))


def zug_bauen():
    d = json.loads(hole(FLUSS, "rivers_europe.geojson").read_text())
    teile = []
    for f in d["features"]:
        if f["properties"].get("name") != "Spree":
            continue
        g = f["geometry"]
        teile += (g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]])
    teile = [[tuple(p) for p in t] for t in teile if len(t) > 1]
    # am Punkt, der der Quelle am naechsten liegt, anfangen
    start = min(teile, key=lambda t: min(weg(t[0], QUELLE), weg(t[-1], QUELLE)))
    if weg(start[-1], QUELLE) < weg(start[0], QUELLE):
        start = start[::-1]
    zug, rest = list(start), [t for t in teile if t is not start]
    while rest:
        beste, dreh, abstand = None, False, 1e9
        for t in rest:
            for umdrehen, punkt in ((False, t[0]), (True, t[-1])):
                a = weg(zug[-1], punkt)
                if a < abstand:
                    beste, dreh, abstand = t, umdrehen, a
        if abstand > 25.0:          # weiter entfernte Abschnitte gehoeren nicht mehr dazu
            break
        stueck = beste[::-1] if dreh else beste
        zug += stueck
        rest.remove(beste)
    # an der Muendung abschneiden
    i = min(range(len(zug)), key=lambda k: weg(zug[k], MUENDUNG))
    return zug[:i + 1]


def abtasten(zug, schritt):
    """Punkte in gleichen Abstaenden auf dem Zug."""
    aus, km, uebrig = [zug[0]], [0.0], 0.0
    gesamt = 0.0
    for a, b in zip(zug, zug[1:]):
        s = weg(a, b)
        gesamt += s
        if s <= 0:
            continue
        t = (schritt - uebrig) / s
        while t <= 1.0:
            aus.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
            km.append(km[-1] + schritt)
            t += schritt / s
        uebrig = (uebrig + s) % schritt
    return aus, km, gesamt


class Hoehen:
    def __init__(self):
        self.kacheln = {}

    def kachel(self, la, lo):
        k = (la, lo)
        if k not in self.kacheln:
            name = "cop_%02d_%03d.tif" % (la, lo)
            url = COP.format(ns="N", lat=la, ew="E", lon=lo)
            try:
                a = tifffile.imread(str(hole(url, name))).astype(np.float32)
            except Exception as e:
                print("Kachel fehlt:", la, lo, e, file=sys.stderr)
                a = None
            self.kacheln[k] = a
        return self.kacheln[k]

    def wert(self, lon, lat, fenster=7):
        la, lo = int(math.floor(lat)), int(math.floor(lon))
        a = self.kachel(la, lo)
        if a is None:
            return None
        h, w = a.shape
        y = int(round((la + 1 - lat) * h))
        x = int(round((lon - lo) * w))
        y0, y1 = max(0, y - fenster), min(h, y + fenster + 1)
        x0, x1 = max(0, x - fenster), min(w, x + fenster + 1)
        if y1 <= y0 or x1 <= x0:
            return None
        aus = a[y0:y1, x0:x1]
        aus = aus[aus > -1000]
        return float(aus.min()) if aus.size else None


def main():
    zug = zug_bauen()
    punkte, km, gesamt = abtasten(zug, SCHRITT)
    print("Abschnitte verbunden, Lauflaenge %.0f km, %d Punkte" % (gesamt, len(punkte)))
    H = Hoehen()
    roh = [H.wert(*p) for p in punkte]
    # Luecken fuellen
    letzte = next((v for v in roh if v is not None), 0.0)
    for i, v in enumerate(roh):
        if v is None:
            roh[i] = letzte
        else:
            letzte = v
    # flussabwaerts monoton: laufendes Minimum
    hoehe, m = [], 1e9
    for v in roh:
        m = min(m, v)
        hoehe.append(round(m, 1))
    orte = []
    for name, lon, lat in ORTE:
        i = min(range(len(punkte)), key=lambda k: weg(punkte[k], (lon, lat)))
        orte.append({"name": name, "km": round(km[i], 1), "hoehe": hoehe[i], "nr": i})
    ZIEL.parent.mkdir(parents=True, exist_ok=True)
    ZIEL.write_text("/* Lauf und Hoehen der Spree, erzeugt mit tools/spree-modell/lauf.py */\nvar SPREE_LAUF=" + json.dumps({
        "quelle": ("Flusslauf: Natural Earth 10m (gemeinfrei). Hoehen: Copernicus DEM GLO-30 (Copernicus, "
                   "Amazon Open Data), je Punkt das Minimum im Umkreis von etwa 200 m, flussabwaerts monoton. "
                   "Rechenweg: tools/spree-modell/lauf.py"),
        "schritt_km": SCHRITT,
        "laenge_km": round(km[-1], 1),
        "punkte": [[round(p[0], 4), round(p[1], 4)] for p in punkte],
        "hoehe": hoehe,
        "orte": orte,
    }, ensure_ascii=False, separators=(",", ":")) + ";\n")
    for o in orte:
        assert o["km"] >= 0
        print("%-28s km %6.1f  %5.1f m" % (o["name"], o["km"], o["hoehe"]))
    print("geschrieben:", ZIEL, ZIEL.stat().st_size, "Bytes")


if __name__ == "__main__":
    main()
