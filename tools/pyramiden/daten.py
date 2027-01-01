#!/usr/bin/env python3
"""Echte Bevölkerungspyramiden für die Reihe Migration (Geo 8).
Quelle: Vereinte Nationen, World Population Prospects 2024 (CC BY 3.0 IGO), über das R-Paket github.com/PPgp/wpp2024.
Aufruf: python3 tools/pyramiden/daten.py <Ordner des Klons>   (braucht pip install rdata)
Ergebnis: geografie/klasse-8/migration/quelle/pyramiden.json: je Land und Jahr die Anteile der 21 Altersgruppen
(0 bis 4, 5 bis 9, … 100 und älter) an der ganzen Bevölkerung in Prozent, Männer und Frauen, dazu die Einwohner in Millionen.
Jahre bis 2023 sind Schätzungen, danach ist es die mittlere Projektion. Stand jeweils 31. Dezember."""
import json
import os
import sys
import warnings

import rdata

warnings.filterwarnings("ignore")
LAENDER = {566: "nigeria", 356: "indien", 156: "china", 276: "deutschland"}
JAHRE = list(range(1953, 2024, 5)) + list(range(2028, 2054, 5))
ZIEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "geografie/klasse-8/migration/quelle/pyramiden.json")


def main(ordner):
    aus = {n: {} for n in LAENDER.values()}
    for datei in ("popAge1dt", "popprojAge1dt"):
        d = list(rdata.read_rda(os.path.join(ordner, "data", datei + ".rda")).values())[0]
        d["year"] = d["year"].astype(int)
        d = d[d["country_code"].isin(LAENDER) & d["year"].isin(JAHRE)]
        for (land, jahr), g in d.groupby(["country_code", "year"]):
            summe = float(g["popM"].sum() + g["popF"].sum())
            gruppe = (g["age"].astype(int) // 5).clip(upper=20)
            anteil = lambda s: [round(float(x) / summe * 100, 2) for x in g[s].groupby(gruppe).sum()]
            aus[LAENDER[int(land)]][int(jahr)] = dict(mio=round(summe / 1000, 1), m=anteil("popM"), f=anteil("popF"))
    json.dump(aus, open(ZIEL, "w", encoding="utf-8"), separators=(",", ":"))
    for n, j in aus.items():
        x = j[2023]
        print(n, len(j), "Jahre |", x["mio"], "Mio. | unter 15: %.1f %% | ab 65: %.1f %%" % (sum(x["m"][:3] + x["f"][:3]), sum(x["m"][13:] + x["f"][13:])), "| 2053:", j[2053]["mio"])


if __name__ == "__main__":
    main(sys.argv[1])
