#!/usr/bin/env python3
"""Baut die Materialübersicht (materialien.html): alle sichtbaren Seiten aus projects.json
mit Filter nach Fach, Klasse und Art. Schülertexte: nur Titel, Reihe und Angaben, keine Lehrkraft-Beschreibungen.

    python3 entwuerfe/konzept-5-garden/werkzeug/material.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import e, projekte, titel, stunden_titel, PORTAL, FUSS, ENTWURF  # noqa: E402

bauen.NAV[1] = ("biologie.html", "Biologie", "bio")
bauen.NAV[2] = ("geografie.html", "Geografie", "geo")
bauen.NAV.insert(3, ("materialien.html", "Material", "material"))

FACH = {"Biologie": "bio", "Geografie": "geo"}


def klasse_num(g):
    m = re.search(r"\d+", g)
    return int(m.group()) if m else 99


liste = [p for p in projekte if p["subject"] in FACH]
liste.sort(key=lambda p: (p["subject"], klasse_num(p["grade"]), p.get("reihe", ""), p.get("folge", 0), p["title"]))
arten = sorted({p["type"] for p in liste})
klassen = sorted({p["grade"] for p in liste}, key=klasse_num)

zeilen = ""
for p in liste:
    reihe = titel(p["reihe"]) if p.get("reihe") else None
    name = stunden_titel(p)
    info = '<span class="fach">%s</span>, %s, %s' % (e(p["subject"]), e(p["grade"]), e(p["type"]))
    if reihe:
        info += ", Reihe " + e(reihe)
    zeilen += ('<li data-fach="%s" data-klasse="%s" data-art="%s" data-text="%s"><a class="zeile" href="%s%s">'
               '<span><span class="zeile-titel">%s</span></span><span class="zeile-info">%s</span></a></li>'
               % (e(p["subject"]), e(p["grade"]), e(p["type"]), e((name + " " + (reihe or "")).lower()),
                  PORTAL, e(p["path"]), e(name), info))


def auswahl(name, bezeichnung, werte):
    o = '<option value="">Alle</option>' + "".join('<option value="%s">%s</option>' % (e(w), e(w)) for w in werte)
    return '<div class="filter-feld"><label for="f-%s"><b>%s</b></label><select id="f-%s">%s</select></div>' % (name, bezeichnung, name, o)


SEITE = bauen.kopf("Material: Lernportal (Entwurf 5)", "Alle Seiten zum Lernen, sortiert nach Fach und Klasse. Filter nach Fach, Klasse und Art.", "material")
SEITE += """<main id="inhalt">
<section class="titel rahmen" aria-labelledby="h-mat">
  <div class="titel-text">
    <div>
      <h1 id="h-mat">Material</h1>
      <p class="lead" style="margin-top:1.25rem">Alle Seiten zum Üben und Lernen an einem Ort.</p>
    </div>
    <p class="neben mass">Wähle Fach, Klasse und Art. Oder suche nach einem Wort.</p>
  </div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-liste">
  <div class="abschnitt-kopf"><h2 id="h-liste">Alle Seiten</h2></div>
  <form class="filter" onsubmit="return false">
    <div class="filter-feld"><label for="f-text"><b>Suche</b></label><input type="search" id="f-text" autocomplete="off"></div>
""" + auswahl("fach", "Fach", ["Biologie", "Geografie"]) + auswahl("klasse", "Klasse", klassen) + auswahl("art", "Art", arten) + """
  </form>
  <p class="klein neben" id="f-zahl" aria-live="polite"></p>
  <ul class="zeilen" id="material-liste">""" + zeilen + """</ul>
  <p id="f-leer" class="lead" hidden>Nichts gefunden. Ändere die Filter oder das Suchwort.</p>
</section>
</main>
<script src="material.js" defer></script>
"""
SEITE += FUSS
open(os.path.join(ENTWURF, "materialien.html"), "w", encoding="utf-8").write(SEITE)
print("materialien.html geschrieben, %d Einträge." % len(liste))
