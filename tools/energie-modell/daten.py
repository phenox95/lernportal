#!/usr/bin/env python3
"""Messreihen für werkzeuge/energiebilanz: python3 -I daten.py ZWISCHENORDNER ZIEL/daten.js

CO2: Indicators of Global Climate Change (Forster u. a.), github.com/ClimateIndicator/forcing-timeseries, weltweites Jahresmittel in ppm.
Temperatur: NOAA GlobalTemp (über github.com/datasets/global-temp, Quelle „GCAG“), umgerechnet auf das Mittel 1850 bis 1900.
"""
import csv
import json
import pathlib
import sys
import urllib.request

ZW = pathlib.Path(sys.argv[1]); ZW.mkdir(parents=True, exist_ok=True)
Q = {"co2.csv": "https://raw.githubusercontent.com/ClimateIndicator/forcing-timeseries/main/output/ghg_concentrations.csv",
     "temp.csv": "https://raw.githubusercontent.com/datasets/global-temp/master/data/annual.csv"}
for name, url in Q.items():
    if not (ZW / name).exists():
        urllib.request.urlretrieve(url, ZW / name)
co2 = {int(z["YYYY"]): float(z["CO2"]) for z in csv.DictReader(open(ZW / "co2.csv"))}
co2 = {j: co2[j] if j in co2 else co2[1750] + (co2[1850] - co2[1750]) * (j - 1750) / 100 for j in range(1750, 2026)}
t = {int(z["Year"]): float(z["Mean"]) for z in csv.DictReader(open(ZW / "temp.csv")) if z["Source"] == "GCAG"}
null = sum(t[j] for j in range(1850, 1901)) / 51
pathlib.Path(sys.argv[2]).write_text(
    "/* Gemacht mit tools/energie-modell/daten.py. co2: Jahre 1750 bis 2025 in ppm. temp: 1850 bis 2025, Unterschied zum Mittel 1850 bis 1900 in Grad */\n"
    f"window.ENERGIEDATEN = {{co2:{json.dumps([round(co2[j], 1) for j in range(1750, 2026)], separators=(',', ':'))},temp:{json.dumps([round(t[j] - null, 2) for j in range(1850, 2026)], separators=(',', ':'))}}};\n", encoding="utf-8")
