#!/usr/bin/env python3
"""Baut die Materialübersicht (materialien.html): alle sichtbaren Seiten aus projects.json,
gruppiert nach Fach und Themenfeld, mit Symbol je Themenfeld und je Art und Filtern.
Schülertexte: nur Titel, Art und Klasse, keine Lehrkraft-Beschreibungen.
Art-Symbole: Lucide (ISC-Lizenz), liegen in werkzeug/lucide-art/.

    python3 entwuerfe/konzept-5-garden/werkzeug/material.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import e, projekte, felder, anzahl, titel, stunden_titel, symbol, PORTAL, FUSS, ENTWURF, HIER  # noqa: E402

bauen.NAV[1] = ("biologie.html", "Biologie", "bio")
bauen.NAV[2] = ("geografie.html", "Geografie", "geo")

FACH = {"Biologie": "bio", "Geografie": "geo"}
ART = {  # Art -> (Kurzname, Symbol)
    "Materialseite": ("Stunde", "book-open"),
    "Interaktives Suchsel": ("Suchsel", "grid-3x3"),
    "Interaktive Präsentation": ("Präsentation", "presentation"),
    "Präsentation": ("Präsentation", "presentation"),
    "Lernmodul": ("Lernmodul", "puzzle"),
    "Interaktive Übung": ("Übung", "pencil-line"),
    "Simulation": ("Simulation", "activity"),
    "Arbeitsblatt": ("Arbeitsblatt", "printer"),
}


# Stunden, die es im Entwurf schon im neuen Stil gibt
NEU = {"biologie/klasse-9/gesundheit/allergie": "stunde-allergie.html", "biologie/klasse-9/nervensystem/nervenzelle": "lernmodul-nervenzelle.html"}
# Alle Stunden haben jetzt eine Stundenseite im Entwurf (werkzeug/stunden.py, gleiche Kennung)
for _p in projekte:
    if _p.get("type") in ("Materialseite", "Interaktive Präsentation", "Präsentation") and _p["subject"] in ("Biologie", "Geografie"):
        _t = _p["path"].strip("/").split("/")
        NEU.setdefault(_p["path"].strip("/"), "stunde.html#" + _p["subject"][0].lower() + re.sub(r"\D", "", _t[1]) + "-" + "-".join(_t[2:]))
NEU.update({p["path"].strip("/"): "suchsel.html#s-" + p["path"].rstrip("/").split("/")[-1].replace("suchsel-", "") for p in projekte if p.get("type") == "Interaktives Suchsel"})


def art_symbol(name):
    s = open(os.path.join(HIER, "lucide-art", name + ".svg"), encoding="utf-8").read()
    inner = re.search(r"<svg[^>]*>(.*)</svg>", s, re.S).group(1)
    inner = re.sub(r"\s+", " ", inner).strip()
    return ('<svg class="sym-art" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>' % inner)


def klasse_num(g):
    m = re.search(r"\d+", g)
    return int(m.group()) if m else 99


liste = [p for p in projekte if p["subject"] in FACH]
arten = sorted({ART.get(p["type"], (p["type"], "book-open"))[0] for p in liste})
klassen = sorted({p["grade"] for p in liste}, key=klasse_num)

gruppen = ""
for fach in ("Biologie", "Geografie"):
    k = FACH[fach]
    gruppen += '<section class="mat-fach %s" data-fach="%s" aria-labelledby="h-%s"><h2 id="h-%s">%s</h2>' % (k, fach, k, k, fach)
    for t in felder[fach]:
        eintraege = [p for p in liste if p["subject"] == fach and p.get("themenfeld") == t["nr"]]
        if not eintraege:
            continue
        eintraege.sort(key=lambda p: (klasse_num(p["grade"]), p.get("reihe", ""), p.get("folge", 0), p["title"]))
        gruppen += ('<div class="mat-feld" id="feld-%s-%s" data-feld="%s-%s"><h3 class="mat-feld-kopf">%s<span class="mat-feld-titel"><span class="nr">%s</span> %s</span>'
                    '<span class="mat-zahl klein neben"></span></h3><ul class="mat-liste">' % (k, t["nr"].replace(".", "-"), k, t["nr"], symbol(t["icon"]), t["nr"], e(t["kurz"])))
        for p in eintraege:
            kurz, sym = ART.get(p["type"], (p["type"], "book-open"))
            reihe = titel(p["reihe"]) if p.get("reihe") else ""
            name = stunden_titel(p)
            gruppen += ('<li data-fach="%s" data-klasse="%s" data-art="%s" data-text="%s"><a class="mat-zeile" href="%s">'
                        '<span class="mat-titel">%s</span>'
                        '<span class="mat-meta klein">%s<span>%s</span><span class="mat-klasse">%s</span></span></a></li>'
                        % (e(fach), e(p["grade"]), e(kurz), e((name + " " + reihe).lower()), NEU.get(p["path"].strip("/"), PORTAL + e(p["path"])),
                           e(name), art_symbol(sym), e(kurz), e(p["grade"].replace("Klasse ", "Kl. "))))
        gruppen += "</ul></div>"
    gruppen += "</section>"


kacheln = ""
for fach in ("Biologie", "Geografie"):
    k = FACH[fach]
    kacheln += '<div class="kach-fach %s"><h2>%s</h2>' % (k, fach)
    for klassen_gruppe in ("7/8", "9/10"):
        fs = [t for t in felder[fach] if t["klassen"] == klassen_gruppe]
        if not fs:
            continue
        kacheln += '<h3 class="kach-klasse">Klasse %s</h3><ul class="kachel-reihe">' % klassen_gruppe
        for t in fs:
            n = anzahl(fach, t["nr"])
            zahl = ("%d Material%s" % (n, "" if n == 1 else "ien")) if n else "Noch kein Material"
            inner = '<span class="kachel-kopf">%s<span class="nr">%s</span></span><span class="kachel-name">%s</span><span class="kachel-zahl klein">%s</span>' % (symbol(t["icon"]), t["nr"], e(t["kurz"]), zahl)
            if n:
                kacheln += '<li><a class="kachel" href="#feld-%s-%s" data-feld="%s-%s">%s</a></li>' % (k, t["nr"].replace(".", "-"), k, t["nr"], inner)
            else:
                kacheln += '<li><span class="kachel leer">%s</span></li>' % inner
        kacheln += "</ul>"
    kacheln += "</div>"


def auswahl(name, bezeichnung, werte):
    o = '<option value="">Alle</option>' + "".join('<option value="%s">%s</option>' % (e(w), e(w)) for w in werte)
    return '<div class="filter-feld"><label for="f-%s"><b>%s</b></label><select id="f-%s">%s</select></div>' % (name, bezeichnung, name, o)


SEITE = bauen.kopf("Material: Lernportal (Entwurf 5)", "Alle Seiten zum Lernen, sortiert nach Fach und Themenfeld. Filter nach Fach, Klasse und Art.", "material")
SEITE += """<main id="inhalt">
<section class="titel rahmen" aria-labelledby="h-mat">
  <div class="titel-text">
    <div>
      <h1 id="h-mat">Material</h1>
      <p class="lead" style="margin-top:1.25rem">Alle Seiten zum Üben und Lernen, nach Fach und Themenfeld geordnet.</p>
    </div>
    <p class="neben mass">Wähle Fach, Klasse und Art. Oder suche nach einem Wort.</p>
  </div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-kacheln">
  <div class="abschnitt-kopf"><h2 id="h-kacheln">Themenfelder nach Rahmenlehrplan</h2><p class="mass">Tippe auf ein Themenfeld. Darunter erscheinen seine Seiten.</p></div>
""" + kacheln + """
</section>
<section class="abschnitt rahmen" aria-labelledby="h-liste" id="liste">
  <h2 class="mat-sr" id="h-liste">Filter und Liste</h2>
  <form class="filter" onsubmit="return false">
    <div class="filter-feld"><label for="f-text"><b>Suche</b></label><input type="search" id="f-text" autocomplete="off"></div>
""" + auswahl("fach", "Fach", ["Biologie", "Geografie"]) + auswahl("klasse", "Klasse", klassen) + auswahl("art", "Art", arten) + """
  </form>
  <p class="klein neben" id="f-zahl" aria-live="polite"></p>
  <p class="klein" id="f-feld" hidden><span id="f-feld-name"></span> <button class="textlink" type="button" id="f-feld-weg">Alle Themenfelder zeigen</button></p>
  <div id="material-liste">""" + gruppen + """</div>
  <p id="f-leer" class="lead" hidden>Nichts gefunden. Ändere die Filter oder das Suchwort.</p>
</section>
</main>
<script src="material.js" defer></script>
"""
SEITE += FUSS
open(os.path.join(ENTWURF, "materialien.html"), "w", encoding="utf-8").write(SEITE)
print("materialien.html geschrieben, %d Einträge." % len(liste))
