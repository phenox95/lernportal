#!/usr/bin/env python3
"""Baut entwuerfe/konzept-2-atlas/daten.js aus den echten Portaldaten.

Aufruf im Repository-Stamm:  python3 entwuerfe/konzept-2-atlas/werkzeug/daten-bauen.py

Liest nur (ändert nichts): projects.json, themenfelder.json, bne.json,
nachrichten.json, impuls.json, daten/weltkarte.json, daten/plattengrenzen.json,
daten/erdbeben.json, daten/meeresspiegel.json und die Begriffe (lp-spiel-daten)
einzelner Präsentationen. Dazu zwei Messreihen, die im Ordner werkzeug/ liegen:
gistemp.csv und co2-mlo.csv (Quellen siehe LIESMICH.md).

Warum vorab bauen? Die Prototypen sollen auch ohne Server (Doppelklick, Artifact)
laufen. Ein JS-Datenfile braucht kein fetch().
"""
import csv, json, math, os, re

STAMM = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
ZIEL = os.path.join(STAMM, "entwuerfe", "konzept-2-atlas", "daten.js")
WZ = os.path.dirname(os.path.abspath(__file__))

def lies(p):
    with open(os.path.join(STAMM, p), encoding="utf-8") as f:
        return json.load(f)

# ---------- Equal-Earth-Projektion (flächentreu, Šavrič u. a. 2018) ----------
A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
M = math.sqrt(3) / 2
XMAX, YMAX = 2.70663, 1.31731
B = 1000.0                       # Breite der Karte in SVG-Einheiten
S = B / (2 * XMAX)
H = round(2 * YMAX * S)          # Höhe (gerundet)

def proj(lon, lat):
    l, p = math.radians(lon), math.radians(lat)
    t = math.asin(M * math.sin(p))
    t2 = t * t; t6 = t2 * t2 * t2
    x = 2 * math.sqrt(3) * l * math.cos(t) / (3 * (9 * A4 * t6 * t2 + 7 * A3 * t6 + 3 * A2 * t2 + A1))
    y = t * (A1 + A2 * t2 + t6 * (A3 + A4 * t2))
    return round(B / 2 + x * S, 1), round(H / 2 - y * S, 1)

def pfad(ringe, schliessen=True):
    out = []
    for r in ringe:
        if len(r) < 2:
            continue
        pts = [proj(lo, la) for lo, la in r]
        s = "M" + " ".join(f"{x:g},{y:g}" for x, y in pts)
        out.append(s + ("Z" if schliessen else ""))
    return "".join(out)

def gradnetz():
    teile = []
    for lat in range(-60, 61, 30):
        teile.append([(lo, lat) for lo in range(-180, 181, 5)])
    for lon in range(-180, 181, 30):
        teile.append([(lon, la) for la in range(-90, 91, 5)])
    return pfad(teile, False)

def rahmen():
    r = [(-180, la) for la in range(-90, 91, 5)] + [(180, la) for la in range(90, -91, -5)]
    return pfad([r])

# Planquadrate wie im Schulatlas: 12 Spalten A–L, 6 Zeilen 1–6 über dem Kartenblatt
SPALTEN, ZEILEN = 12, 6
def planquadrat(x, y):
    s = min(SPALTEN - 1, int(x / (B / SPALTEN)))
    z = min(ZEILEN - 1, int(y / (H / ZEILEN)))
    return "ABCDEFGHIJKL"[s] + str(z + 1)

# ---------- Materialien ----------
projekte = [p for p in lies("projects.json") if p.get("sichtbar") is not False and p.get("subject") in ("Biologie", "Geografie")]
tf = lies("themenfelder.json")
tf_titel = {(f, t["nr"]): t["titel"] for f in ("Biologie", "Geografie") for t in tf[f]}

def material(p):
    return {
        "t": p["title"], "f": p["subject"], "k": p.get("grade", ""), "a": p.get("type", ""),
        "tf": p.get("themenfeld"), "r": p.get("reihe"), "b": p.get("description", ""),
        "p": p["path"], "d": p.get("dauer"), "n": p.get("niveau"), "bne": p.get("bne") or [],
        "datum": p.get("datum"), "fo": p.get("folge"),
    }

materialien = [material(p) for p in projekte]

# ---------- Orte (Geografie) und Größenordnungen (Biologie) ----------
# Jeder Ort fasst echte Materialien zusammen (Pfad-Anfang). Koordinaten gerundet.
ORTE = [
    ("Ätna", 37.75, 14.99, "3.1", "Vulkanismus", ["geografie/klasse-7/risikoraeume/aetna", "geografie/klasse-7/risikoraeume/vulkanausbruch"]),
    ("Tokio", 35.68, 139.69, "3.1", "Erdbeben", ["geografie/klasse-7/risikoraeume/erdbeben-tokio"]),
    ("Haiti", 18.54, -72.34, "3.1", "Erdbeben", ["geografie/klasse-7/risikoraeume/erdbeben-haiti-chile"]),
    ("Chile", -36.8, -73.05, "3.1", "Erdbeben", ["geografie/klasse-7/risikoraeume/erdbeben-haiti-chile"]),
    ("Mumbai", 19.08, 72.88, "3.1", "Monsun", ["geografie/klasse-7/risikoraeume/monsun"]),
    ("Jangtse", 30.59, 114.3, "3.1", "Hochwasser", ["geografie/klasse-7/risikoraeume/jangtse"]),
    ("Nigeria", 9.06, 7.49, "3.2", "Bevölkerung", ["geografie/klasse-8/migration"]),
    ("Berlin", 52.52, 13.4, "3.5", "Energiewende", ["geografie/klasse-9/ressourcen"]),
    ("Antalya", 36.9, 30.7, "3.6", "COP31", ["geografie/klasse-9/klimawandel/mini-cop31", "geografie/klasse-10/globalisierung/weltklimakonferenz-cop31"]),
    ("Aralsee", 45.0, 60.0, "3.7", "Baumwolle", ["geografie/klasse-10/globalisierung/rohstoff-baumwolle"]),
]
orte = []
for name, lat, lon, nr, thema, praefixe in ORTE:
    x, y = proj(lon, lat)
    pfade = [m["p"] for m in materialien if any(m["p"].startswith(pr) for pr in praefixe) and m["a"] != "Interaktives Suchsel"]
    orte.append({"n": name, "x": x, "y": y, "pq": planquadrat(x, y), "nr": nr, "thema": thema, "m": pfade, "lat": lat, "lon": lon})

# ---------- Erdbeben, Plattengrenzen ----------
beben_roh = lies("daten/erdbeben.json")
beben = []
for lo, la, mag, tiefe, datum in beben_roh["beben"]:
    x, y = proj(lo, la)
    beben.append([x, y, mag, tiefe])
platten = lies("daten/plattengrenzen.json")

# ---------- Klimadaten ----------
temp = []
with open(os.path.join(WZ, "gistemp.csv"), encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["Source"] == "GISTEMP" and int(row["Year"]) <= 2025:
            temp.append([int(row["Year"]), round(float(row["Mean"]), 2)])
temp.sort()
co2 = []
with open(os.path.join(WZ, "co2-mlo.csv"), encoding="utf-8") as f:
    for row in csv.reader(f):
        if row and row[0].isdigit():
            co2.append([int(row[0]), round(float(row[1]), 1)])
meer = lies("daten/meeresspiegel.json")

# ---------- Begriffe aus geprüften Präsentationen ----------
def begriffe(pfad):
    t = open(os.path.join(STAMM, pfad), encoding="utf-8").read()
    m = re.search(r'id="lp-spiel-daten"[^>]*>(.*?)</script>', t, re.S)
    d = json.loads(m.group(1))
    return [p[:2] for p in d["paare"]] if d.get("geprueft") else []

# ---------- Übergreifend ----------
bne = lies("bne.json")
zaehl = {}
for m in materialien:
    for z in m["bne"]:
        zaehl[z] = zaehl.get(z, 0) + 1
ziele = [{"nr": z["nr"], "t": z["titel"], "k": z.get("kurz"), "n": zaehl.get(z["nr"], 0)} for z in bne["ziele"]]
nachr = lies("nachrichten.json")["eintraege"]
nachr = sorted(nachr, key=lambda e: e["datum"], reverse=True)[:6]
impuls = lies("impuls.json")
woche = [w for w in impuls["wochen"] if w["ab"] <= "2026-12-16"][-1]

strom_roh = lies("daten/strom.json")
def gw(namen, i):
    return round(sum(strom_roh["reihen"][n][i] or 0 for n in namen if n in strom_roh["reihen"]) / 1000, 1)
idx = range(0, len(strom_roh["zeit"]), 2)
strom = {"zeit": [strom_roh["zeit"][i] for i in idx],
         "wind": [gw(["Wind Onshore", "Wind Offshore"], i) for i in idx],
         "sonne": [gw(["Photovoltaik"], i) for i in idx],
         "fossil": [gw(["Braunkohle", "Steinkohle", "Erdgas", "Sonstige Konventionelle"], i) for i in idx],
         "quelle": strom_roh["vermerk"] + " Lizenz CC BY 4.0. Abruf " + strom_roh["abruf"] + "."}

daten = {
    "stand": "2026-12-16",
    "karte": {"b": B, "h": H, "land": pfad(lies("daten/weltkarte.json")["ringe"]), "netz": gradnetz(), "rahmen": rahmen(),
               "spalten": SPALTEN, "zeilen": ZEILEN},
    "platten": pfad(platten["linien"], False),
    "beben": beben,
    "bebenQuelle": beben_roh["quelle"], "bebenAbruf": beben_roh.get("abruf"),
    "orte": orte,
    "materialien": materialien,
    "themenfelder": {f: [{"nr": t["nr"], "t": t["titel"], "kurz": t.get("kurz"), "kl": t["klassen"]} for t in tf[f]] for f in ("Biologie", "Geografie")},
    "strom": strom, "temp": temp, "co2": co2,
    "meer": {"quelle": meer["quelle"], "einheit": meer.get("einheit"), "werte": meer.get("werte") or meer.get("reihe") or meer.get("daten")},
    "begriffeKlima": begriffe("geografie/klasse-9/klimawandel/klima-info/index.html") + begriffe("geografie/klasse-9/klimawandel/mini-cop31/praesentation/index.html")[:4],
    "begriffeBeben": begriffe("geografie/klasse-7/risikoraeume/erdbeben-tokio-1/praesentation/index.html")[:3],
    "ziele": ziele,
    "nachrichten": [{"d": e["datum"], "t": e["titel"], "q": e["quelle"], "l": e["link"], "e": e.get("einordnung", ""), "f": e.get("faecher")} for e in nachr],
    "woche": {k: woche.get(k) for k in ("ab", "klasse", "frage", "erklaerung", "bild", "bildAlt", "bildQuelle", "material", "bne")},
}

with open(ZIEL, "w", encoding="utf-8") as f:
    f.write("/* Automatisch erzeugt von werkzeug/daten-bauen.py – nicht von Hand ändern. */\n")
    f.write("window.ATLAS = ")
    json.dump(daten, f, ensure_ascii=False, separators=(",", ":"))
    f.write(";\n")
print(ZIEL, os.path.getsize(ZIEL), "Bytes;", len(materialien), "Materialien;", len(beben), "Beben; Höhe", H)
