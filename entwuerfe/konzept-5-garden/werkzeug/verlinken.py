#!/usr/bin/env python3
"""Biegt Links auf Stunden im echten Portal auf die Stundenseiten des Entwurfs um (stunde.html#…).
Zuletzt ausführen, nach allen anderen Generatoren. Stundenseite, Lehrkraft-Bereich, Labor und Werkzeuge
verlinken das echte Portal absichtlich (Vergleich, Original) und bleiben unverändert.

    python3 entwuerfe/konzept-5-garden/werkzeug/verlinken.py
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bauen import ENTWURF, PORTAL, projekte  # noqa: E402

ziele = {}
for p in projekte:
    if p["type"] in ("Materialseite", "Interaktive Präsentation", "Präsentation") and p["subject"] in ("Biologie", "Geografie"):
        t = p["path"].strip("/").split("/")
        ziele[p["path"]] = "stunde.html#" + p["subject"][0].lower() + re.sub(r"\D", "", t[1]) + "-" + "-".join(t[2:])
ziele["biologie/klasse-9/gesundheit/allergie/"] = "stunde-allergie.html"
AUS = {"stunde.html", "stunde-allergie.html", "lehrkraft.html", "labor.html", "praesentation-allergie.html"}
gesamt = 0
for f in sorted(glob.glob(os.path.join(ENTWURF, "*.html"))):
    name = os.path.basename(f)
    if name in AUS or name.startswith("werkzeug-"):
        continue
    s = open(f, encoding="utf-8").read()
    n = 0
    for pfad, z in ziele.items():
        alt = 'href="%s%s"' % (PORTAL, pfad)
        if alt in s:
            n += s.count(alt)
            s = s.replace(alt, 'href="%s"' % z)
    if n:
        open(f, "w", encoding="utf-8").write(s)
        gesamt += n
        print("%s: %d Links" % (name, n))
print("%d Links auf Stundenseiten umgebogen." % gesamt)

# Übungen und Lernmodule (werkzeug/uebungen.py): auch von stunde.html aus auf die Garden-Fassung
liste = os.path.join(ENTWURF, "daten", "uebungen.json")
if os.path.exists(liste):
    import json
    ub = {u["pfad"]: u["datei"] for u in json.load(open(liste, encoding="utf-8"))}
    n_ub = 0
    for f in sorted(glob.glob(os.path.join(ENTWURF, "*.html"))):
        name = os.path.basename(f)
        if name.startswith(("uebung-", "werkzeug-")) or name in ("lehrkraft.html", "labor.html"):
            continue
        s = open(f, encoding="utf-8").read()
        n = 0
        for pfad, z in ub.items():
            for alt in ('href="%s%s"' % (PORTAL, pfad), 'href="%s%sindex.html"' % (PORTAL, pfad)):
                if alt in s:
                    n += s.count(alt)
                    s = s.replace(alt, 'href="%s"' % z)
        if n:
            open(f, "w", encoding="utf-8").write(s)
            n_ub += n
            print("%s: %d Übungslinks" % (name, n))
    print("%d Links auf Übungen umgebogen." % n_ub)
