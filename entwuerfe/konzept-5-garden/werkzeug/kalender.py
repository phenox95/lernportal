#!/usr/bin/env python3
"""Baut die Kalenderseite im Garden-Stil.
Vorlage: kalender/ im echten Portal (kalender.json, assets/js/kalender.js).
Die Daten kommen aus kalender.json und projects.json und stehen als JSON in der Seite, damit sie auch ohne Server laufen.
Nur Klasse, Fach, Wochentag und Stunde, keine Namen, keine Räume, nichts zu Noten.

    python3 entwuerfe/konzept-5-garden/werkzeug/kalender.py
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import FUSS, ENTWURF, REPO, PORTAL  # noqa: E402


def lies(name):
    """Stand aus main bevorzugen (der Entwurfszweig kann älter sein), sonst die Datei im Arbeitsbaum."""
    try:
        return json.loads(subprocess.check_output(["git", "-C", REPO, "show", "origin/main:" + name]))
    except Exception:
        return json.load(open(os.path.join(REPO, name), encoding="utf-8"))


kal = lies("kalender.json")
proj = lies("projects.json")
proj = proj if isinstance(proj, list) else proj.get("projects", [])
pfade = {p for e in kal["eintraege"] for p in e.get("material", [])}
NEU = {"biologie/klasse-9/gesundheit/allergie/": "stunde-allergie.html", "biologie/klasse-9/nervensystem/nervenzelle/": "lernmodul-nervenzelle.html"}
material = {p["path"]: {"t": bauen.stunden_titel(p), "art": p.get("type", ""), "url": NEU.get(p["path"], PORTAL + p["path"])}
            for p in proj if p.get("path") in pfade}
DATEN = {"lerngruppen": kal["lerngruppen"], "eintraege": kal["eintraege"], "frei": kal["frei"], "material": material}

SEITE = bauen.kopf("Kalender", "Was war in deiner Lerngruppe dran? Wähle deine Gruppe und tippe auf einen Tag.", "kalender") + """
<main id="inhalt" class="kal-g" data-fach="">
<section class="titel rahmen" aria-labelledby="h-kal">
  <div class="titel-text">
    <div><h1 id="h-kal">Kalender</h1>
      <p class="lead" style="margin-top:1.25rem">Hier siehst du, was in deiner Lerngruppe wann dran war. Gefehlt? Dann holst du es hier nach.</p></div>
    <div class="kal-g-wahl"><label for="kal-gruppe"><b>Meine Lerngruppe</b></label>
      <select id="kal-gruppe" class="kal-g-select"></select>
      <p class="kal-g-naechste" id="kal-naechste" aria-live="polite"></p>
      <p class="klein neben" id="kal-ferien"></p></div>
  </div>
</section>
<noscript><p class="rahmen">Diese Seite braucht JavaScript.</p></noscript>
<section class="abschnitt rahmen kal-g-raster-teil" aria-labelledby="kal-monat">
  <div class="kal-g-monat">
    <div class="kal-g-kopf"><h2 id="kal-monat">Monat</h2>
      <p class="kal-g-blaettern"><button type="button" class="kal-g-pfeil" id="kal-zurueck" aria-label="Voriger Monat"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg></button>
      <button type="button" class="knopf" id="kal-heute">Heute</button>
      <button type="button" class="kal-g-pfeil" id="kal-weiter" aria-label="Nächster Monat"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg></button></p></div>
    <div class="kal-g-raster" id="kal-raster" role="grid" aria-labelledby="kal-monat"></div>
    <ul class="kal-g-legende klein" aria-label="Legende">
      <li><span class="kal-g-l unterricht"></span>Unterricht</li><li><span class="kal-g-l eintrag">●</span>Es ist etwas eingetragen</li>
      <li><span class="kal-g-l ferien"></span>Ferien</li><li><span class="kal-g-l frei"></span>Feiertag oder unterrichtsfrei</li></ul>
  </div>
  <div class="kal-g-tag"><h2 id="kal-tag-titel">Tag wählen</h2><div id="kal-tag-inhalt" aria-live="polite"><p class="klein neben">Tippe im Kalender auf einen Tag.</p></div></div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-liste">
  <div class="abschnitt-kopf"><h2 id="h-liste">Was war dran?</h2><p class="mass">Alles, was in deiner Gruppe eingetragen ist. Das Neueste steht oben.</p></div>
  <div id="kal-liste" class="kal-g-liste"></div>
  <p class="klein neben">Ferien und freie Tage: Senatsverwaltung für Bildung, Jugend und Familie Berlin. Gemerkt wird nur deine Lerngruppe, auf diesem Gerät.</p>
</section>
</main>
<script type="application/json" id="kal-daten">""" + json.dumps(DATEN, ensure_ascii=False).replace("</", "<\\/") + """</script>
<script src="kalender.js" defer></script>
""" + FUSS
open(os.path.join(ENTWURF, "kalender.html"), "w", encoding="utf-8").write(SEITE)
print("kalender.html geschrieben: %d Gruppen, %d Einträge, %d Materialien." % (len(kal["lerngruppen"]), len(kal["eintraege"]), len(material)))
