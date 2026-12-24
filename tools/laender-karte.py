#!/usr/bin/env python3
"""Baut daten/laender.json für das Länder-Quiz aus Natural Earth (1:10 Mio., deutsche Sicht auf Grenzen, gemeinfrei).

1. ne_10m_admin_0_countries_deu.geojson laden (github.com/nvkelso/natural-earth-vector, Ordner geojson)
2. vereinfachen, ohne Lücken zwischen Nachbarn:
   mapshaper ne_10m_admin_0_countries_deu.geojson -simplify visvalingam weighted interval=6000 keep-shapes -clean -o klein.geojson precision=0.01
3. python3 tools/laender-karte.py klein.geojson

Felder: n Namen, k Kontinent, e Einwohner, s eigener Staat (1), m Mittelpunkt für die Beschriftung, r Umrisse.
"""
import json, pathlib, sys
ziel = pathlib.Path(__file__).resolve().parent.parent / "daten/laender.json"
KONT = {"Seychelles": "Africa", "Mauritius": "Africa", "Maldives": "Asia"}

def flaeche(r):
    return abs(sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(r, r[1:])))/2

aus = []
for f in json.load(open(sys.argv[1]))["features"]:
    p, g = f["properties"], f["geometry"]
    if not g or p["TYPE"] in ("Indeterminate", "Lease") or not p["POP_EST"]:
        if not g or p["NAME_EN"] != "Antarctica":
            continue
    ringe = [[[round(x, 2), round(y, 2)] for x, y in ring] for poly in
             (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]) for ring in poly]
    ringe.sort(key=flaeche, reverse=True)
    ringe = [r for i, r in enumerate(ringe) if i == 0 or flaeche(r) > .012]
    aus.append({"n": {s: p["NAME_"+s.upper()] for s in ("de", "en", "ar", "tr", "uk", "ru", "pl", "fa")},
                "k": KONT.get(p["NAME_EN"], p["CONTINENT"]), "e": int(p["POP_EST"]),
                "s": int(p["TYPE"] in ("Sovereign country", "Country", "Sovereignty", "Disputed") and p["NAME_EN"] != "Western Sahara" and p["SOVEREIGNT"] == p["ADMIN"]),
                "m": [round(p["LABEL_X"], 1), round(p["LABEL_Y"], 1)], "r": ringe})
aus.sort(key=lambda l: -flaeche(l["r"][0]))  # kleine Länder liegen oben
json.dump({"quelle": "Natural Earth, 1 : 10 Mio., Grenzen in deutscher Sicht (gemeinfrei). Vereinfacht, kein amtliches Kartenwerk", "laender": aus},
          open(ziel, "w"), ensure_ascii=False, separators=(",", ":"))
print(len(aus), sum(l["s"] for l in aus), ziel.stat().st_size)
print("kein Staat:", [l["n"]["de"] for l in aus if not l["s"] and l["e"] > 1e6])
print("Staaten je Kontinent:", {k: sum(l["s"] for l in aus if l["k"] == k) for k in {l["k"] for l in aus}})
