#!/usr/bin/env python3
"""Baut daten/bevoelkerung.json fuer werkzeuge/bevoelkerung/ (Alterspyramiden).

Quelle: World Population Prospects 2019, United Nations Population Division,
Lizenz CC BY 3.0 IGO. Die Textfassungen liegen im R-Paket wpp2019 auf dem
CRAN-Spiegel bei GitHub (raw.githubusercontent.com/cran/wpp2019/master/data/).
Dateien: popM.txt, popF.txt (1950-2020), popMprojMed.txt, popFprojMed.txt
(Vorausberechnung, mittlere Variante, 2025-2100). Angaben in Tausend.

Ausgabe je Land: 21 Altersgruppen (0-4 bis 100+) mal Jahre in Fuenf-Schritten,
Maenner und Frauen getrennt, auf Tausend gerundet.

Aufruf: python3 tools/bevoelkerung-modell/daten.py
"""
import json, pathlib, urllib.request

WURZEL = pathlib.Path(__file__).resolve().parent.parent.parent
ZIEL = WURZEL / "daten" / "bevoelkerung.json"
CACHE = pathlib.Path("/tmp/lp-wpp")
BASIS = "https://raw.githubusercontent.com/cran/wpp2019/master/data/"
LAENDER = [
    (900, "Welt"), (276, "Deutschland"), (392, "Japan"), (156, "China"),
    (356, "Indien"), (566, "Nigeria"), (76, "Brasilien"), (818, "Ägypten"),
    (792, "Türkei"), (840, "USA"),
]
ALTER = ["0-4", "5-9", "10-14", "15-19", "20-24", "25-29", "30-34", "35-39", "40-44",
         "45-49", "50-54", "55-59", "60-64", "65-69", "70-74", "75-79", "80-84",
         "85-89", "90-94", "95-99", "100+"]


def hole(name):
    CACHE.mkdir(parents=True, exist_ok=True)
    p = CACHE / name
    if not p.exists():
        with urllib.request.urlopen(urllib.request.Request(BASIS + name, headers={"User-Agent": "lernportal-daten"}), timeout=180) as r:
            p.write_bytes(r.read())
    return p


def lies(name):
    """{code: {alter: {jahr: wert}}}"""
    zeilen = hole(name).read_text(encoding="utf-8").splitlines()
    kopf = zeilen[0].split("\t")
    jahre = [j.strip('"') for j in kopf[3:]]
    aus = {}
    for z in zeilen[1:]:
        t = z.split("\t")
        if len(t) < 4:
            continue
        code = int(t[0].strip('"'))
        alter = t[2].strip('"')
        aus.setdefault(code, {})[alter] = {j: float(v) for j, v in zip(jahre, t[3:]) if v not in ("", "NA")}
    return aus


def main():
    teile = {s: (lies("pop%s.txt" % s), lies("pop%sprojMed.txt" % s)) for s in ("M", "F")}
    jahre = sorted({int(j) for a in teile["M"][0][900].values() for j in a} |
                   {int(j) for a in teile["M"][1][900].values() for j in a})
    daten = {}
    for code, name in LAENDER:
        land = {}
        for s in ("M", "F"):
            reihe = []
            for alter in ALTER:
                werte = []
                for j in jahre:
                    q = teile[s][0][code].get(alter, {}) if j <= 2020 else teile[s][1][code].get(alter, {})
                    werte.append(round(q.get(str(j), 0.0)))
                reihe.append(werte)
            land[s] = reihe
        daten[name] = land
    ZIEL.parent.mkdir(parents=True, exist_ok=True)
    ZIEL.write_text(json.dumps({
        "quelle": ("World Population Prospects 2019, United Nations Population Division, CC BY 3.0 IGO. "
                   "Werte in Tausend. Ab 2025 Vorausberechnung (mittlere Variante). "
                   "Rechenweg: tools/bevoelkerung-modell/daten.py"),
        "jahre": jahre, "alter": ALTER, "laender": [n for _, n in LAENDER], "daten": daten,
    }, ensure_ascii=False, separators=(",", ":")))
    d = daten["Deutschland"]
    print("Jahre:", jahre[0], "bis", jahre[-1], "(", len(jahre), ")")
    for j in (1950, 2020, 2060):
        i = jahre.index(j)
        ges = sum(d["M"][k][i] + d["F"][k][i] for k in range(len(ALTER)))
        u15 = sum(d["M"][k][i] + d["F"][k][i] for k in range(3))
        ue65 = sum(d["M"][k][i] + d["F"][k][i] for k in range(13, len(ALTER)))
        print("Deutschland %d: %.1f Mio., unter 15: %.1f %%, 65 und aelter: %.1f %%"
              % (j, ges / 1000, 100 * u15 / ges, 100 * ue65 / ges))
    print("geschrieben:", ZIEL, ZIEL.stat().st_size, "Bytes")


if __name__ == "__main__":
    main()
