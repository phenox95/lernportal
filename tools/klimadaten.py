#!/usr/bin/env python3
"""Echte Daten für die Diagramm-Werkzeuge: python3 klimadaten.py <Zwischenordner>

Schreibt daten/klimastreifen.json, werkzeuge/klimadiagramm/orte.js und daten/laender-co2.json.
Quellen: GHCN-Daily (NOAA, Tageswerte je Station), NASA GISTEMP v4 (über github.com/datasets/global-temp),
Our World in Data (github.com/owid/co2-data: Global Carbon Budget, Maddison Project Database 2023, Bevölkerung).
Tagesmittel = (Tageshöchstwert + Tagestiefstwert) / 2. Der Deutsche Wetterdienst mittelt anders, deshalb weichen die Werte etwas ab.
"""
import calendar, collections, csv, json, pathlib, sys, urllib.request

ZW = pathlib.Path(sys.argv[1]); ZW.mkdir(parents=True, exist_ok=True)
ZIEL = pathlib.Path(__file__).resolve().parent.parent / "daten"
VON, BIS = 1991, 2020


def lade(url, name):
    p = ZW / name
    if not p.exists():
        urllib.request.urlretrieve(url, p)
    return open(p, encoding="utf-8")


def station(nr):
    """Monatsmittel der Temperatur und Monatssummen des Niederschlags, nur ungerügte Tageswerte."""
    tage = collections.defaultdict(dict)
    for z in csv.reader(lade(f"https://noaa-ghcn-pds.s3.amazonaws.com/csv/by_station/{nr}.csv", nr + ".csv")):
        if z[2] in ("TMAX", "TMIN", "PRCP") and not z[5]:
            tage[z[1]][z[2]] = int(z[3]) / 10
    t, n = collections.defaultdict(list), collections.defaultdict(list)
    for tag, w in tage.items():
        k = int(tag[:4]), int(tag[4:6])
        if "TMAX" in w and "TMIN" in w:
            t[k].append((w["TMAX"] + w["TMIN"]) / 2)
        if "PRCP" in w:
            n[k].append(w["PRCP"])
    return t, n


def jahresmittel(t):
    aus = []
    for j in range(min(t)[0], max(t)[0] + 1):
        mon = [t.get((j, m), []) for m in range(1, 13)]
        laenge = [calendar.monthrange(j, m)[1] for m in range(1, 13)]
        if all(len(x) >= 25 for x in mon):
            aus.append([j, round(sum(sum(x) / len(x) * l for x, l in zip(mon, laenge)) / sum(laenge), 2)])
        else:
            print("  unvollständig, ausgelassen:", j)
    return aus


def normal(nr):
    t, n = station(nr); T, N = [], []
    for m in range(1, 13):
        l = lambda j: calendar.monthrange(j, m)[1]
        a = [sum(t[j, m]) / len(t[j, m]) for j in range(VON, BIS + 1) if len(t.get((j, m), [])) >= 25]
        b = [sum(n[j, m]) / len(n[j, m]) * l(j) for j in range(VON, BIS + 1) if len(n.get((j, m), [])) >= l(j) - 3]
        T.append(round(sum(a) / len(a), 1)); N.append(round(sum(b) / len(b))); print("   ", m, len(a), len(b), end="")
    print("\n  ", nr, "Jahr", round(sum(T) / 12, 1), "°C", sum(N), "mm", T, N)
    return T, N


def schreibe(name, d):
    (ZIEL / name).write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")


erde = [[int(z["Year"]), round(float(z["Mean"]), 2)] for z in csv.DictReader(lade("https://raw.githubusercontent.com/datasets/global-temp/master/data/annual.csv", "erde.csv")) if z["Source"] == "GISTEMP" and int(z["Year"]) <= 2025]
schreibe("klimastreifen.json", {"potsdam": jahresmittel(station("GM000003342")[0]), "erde": erde})

# Kürzel, Name, Land, Station, Breite, Länge, Höhe in m (aus ghcnd-stations.txt)
# Tamanrasset: Reihe endet 2004, je Monat 8 bis 13 gültige Jahre. Cayenne: Temperatur aus 10 bis 12 Jahren.
ORTE = (("spitzbergen", "Spitzbergen", "Norwegen", "SV000001008", 78.25, 15.47, 28), ("jakutsk", "Jakutsk", "Russland", "RSM00024959", 62.02, 129.72, 98),
        ("berlin", "Berlin-Dahlem", "Deutschland", "GM000003319", 52.46, 13.30, 51), ("newyork", "New York", "USA", "USW00094728", 40.78, -73.97, 40),
        ("malaga", "Málaga", "Spanien", "SP000006155", 36.67, -4.49, 7), ("tamanrasset", "Tamanrasset", "Algerien", "AG000060680", 22.80, 5.43, 1362),
        ("cayenne", "Cayenne", "Französisch-Guayana", "FG000081405", 4.83, -52.37, 9), ("darwin", "Darwin", "Australien", "ASN00014015", -12.42, 130.89, 30),
        ("alice", "Alice Springs", "Australien", "ASN00015590", -23.80, 133.89, 546), ("perth", "Perth", "Australien", "ASN00009021", -31.93, 115.98, 15))
zeilen_js = [json.dumps(dict(zip(("id", "ort", "land", "t", "n"), (k, o, land, *normal(nr))), lage=[b, l, h]), ensure_ascii=False, separators=(",", ":")) for k, o, land, nr, b, l, h in ORTE]
(ZIEL.parent / "werkzeuge/klimadiagramm/orte.js").write_text(f"/* Mittel {VON} bis {BIS} aus GHCN-Daily (NOAA), gerechnet mit tools/klimadaten.py. t in °C, n in mm, lage: Breite, Länge, Höhe in m */\nwindow.KLIMAORTE = [\n  " + ",\n  ".join(zeilen_js) + "\n];\n", encoding="utf-8")

JAHR = "2022"  # letztes Jahr mit Wirtschaftsdaten im Maddison-Datensatz
EU = "Deutschland:DEU Frankreich:FRA Polen:POL Schweden:SWE Norwegen:NOR Schweiz:CHE Spanien:ESP Italien:ITA Vereinigtes_Königreich:GBR Ukraine:UKR Russland:RUS"
AS = "China:CHN Indien:IND Japan:JPN Südkorea:KOR Indonesien:IDN Bangladesch:BGD Pakistan:PAK Vietnam:VNM Philippinen:PHL Iran:IRN Saudi-Arabien:SAU Katar:QAT Mongolei:MNG Türkei:TUR"
AF = "Nigeria:NGA Äthiopien:ETH Ägypten:EGY Südafrika:ZAF Kenia:KEN DR_Kongo:COD Marokko:MAR Ghana:GHA Tschad:TCD Libyen:LBY"
AM = "USA:USA Kanada:CAN Mexiko:MEX Brasilien:BRA Argentinien:ARG Kolumbien:COL Peru:PER Chile:CHL Kuba:CUB Haiti:HTI Costa_Rica:CRI"
OZ = "Australien:AUS Neuseeland:NZL"
zeilen = {z["iso_code"]: z for z in csv.DictReader(lade("https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv", "co2.csv")) if z["year"] == JAHR}
laender = []
for kontinent, liste in (("Europa", EU), ("Asien", AS), ("Afrika", AF), ("Amerika", AM), ("Ozeanien", OZ)):
    for eintrag in liste.split():
        name, iso = eintrag.split(":"); z = zeilen[iso]
        if not (z["gdp"] and z["co2_per_capita"]):
            print("  ohne Wert:", name); continue
        ew = float(z["population"])
        laender.append([name.replace("_", " "), round(float(z["gdp"]) / ew / 100) * 100, round(float(z["co2_per_capita"]), 2 if float(z["co2_per_capita"]) < 1 else 1), round(ew / 1e6, 1), kontinent])


def kontinente():
    """Kleine Weltkarte als Legende: Umrisse je Kontinent aus daten/laender.json (Natural Earth), stark vereinfacht, 360 x 145 Einheiten."""
    NAME = {"Europe": "Europa", "Asia": "Asien", "Africa": "Afrika", "North America": "Amerika", "South America": "Amerika", "Oceania": "Ozeanien"}
    aus = collections.defaultdict(str)
    for land in json.load(open(ZIEL / "laender.json", encoding="utf-8"))["laender"]:
        if land["k"] not in NAME:
            continue
        for ring in land["r"]:
            pkt, letzt = [], None
            for lon, lat in ring:
                if letzt is None or abs(lon - letzt[0]) + abs(lat - letzt[1]) > 1.6:
                    pkt.append(f"{lon + 180:.0f} {85 - lat:.0f}"); letzt = lon, lat
            if len(pkt) > 3:
                aus[NAME[land["k"]]] += "M" + "L".join(pkt) + "Z"
    return dict(aus)


welt = next(z for z in csv.DictReader(lade("https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv", "co2.csv")) if z["country"] == "World" and z["year"] == JAHR)
schreibe("laender-co2.json", {"jahr": int(JAHR), "welt": round(float(welt["co2_per_capita"]), 1), "karte": kontinente(), "laender": laender})
for l in laender: print("  ", *l)
