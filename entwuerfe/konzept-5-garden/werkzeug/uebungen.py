"""Digitale Aufgaben und Übungen der Stunden (Lernmodule, interaktive Übungen) im Garden-Rahmen.

Weg: Die Übungsseiten des Portals bleiben inhaltlich, wie sie sind. Das Skript nimmt den Inhalt der Seite
(alles im <body>), setzt ihn in den Garden-Rahmen (Kopf, Seitentitel, Fußzeile aus bauen.py) und lädt die
Bausteine des Portals aus portal/ (lernmodul.js, schrittfilm.js, beschriften.js und deren CSS).
Die Portal-Leiste (material.js, prefs.js, vorlesen.js) entfällt: Lesemodus und Vorlesen kommen aus garden.js
und bausteine.js. Die Garden-Haut steht in uebung-haut.css (Farben, Schrift, eckig).

Aufruf: python3 werkzeug/uebungen.py   (liest origin/main aus dem Arbeitsbaum, Standard /tmp/echt)
Ausgabe: uebung-<kennung>.html, uebungen/<kennung>/ (eigene Dateien der Seite), portal/ (Bausteine),
         daten/uebungen.json (Liste für stunde.html und materialien.html)."""
import html
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(__file__))
import bauen  # noqa: E402
from bauen import e, FUSS, ENTWURF  # noqa: E402

ECHT = os.environ.get("ECHT", "/tmp/echt")
PORTAL = "https://phenox95.github.io/lernportal/"

# Bausteine des Portals, die mitkommen (alles andere aus assets/ wird weggelassen oder ins Portal verlinkt)
BAUSTEINE_JS = {"lernmodul.js", "schrittfilm.js", "beschriften.js"}
BAUSTEINE_CSS = {"material.css", "lernmodul.css", "schrittfilm.css", "beschriften.css"}
WEG = {"prefs.js", "material.js", "vorlesen.js", "materialseite.js", "styles.css", "materialseite.css", "themenfarben.css"}
# Unterordner einer Seite, die nicht mitkommen (eigene Seiten, Lehrkraft-Material gehört nicht ins öffentliche Portal)
NICHT_KOPIEREN = {"lehrkraft", "praesentation", "uebung"}

TYPEN = {"Lernmodul", "Interaktive Übung", "Simulation"}


def kennung(pfad):
    """biologie/klasse-9/nervensystem/signalweg/ -> b9-nervensystem-signalweg (wie stunden.py)."""
    teile = pfad.strip("/").split("/")
    fach = teile[0][0]
    klasse = re.sub(r"\D", "", teile[1])
    return "-".join([fach + klasse] + teile[2:])


def quellen():
    """Alle Übungsseiten: Einträge aus projects.json plus Unterseiten …/uebung/ von Materialseiten."""
    projekte = json.load(open(os.path.join(ECHT, "projects.json"), encoding="utf-8"))
    liste = []
    for p in projekte:
        if p.get("sichtbar") is False or not p["path"].startswith(("biologie/", "geografie/")):
            continue
        if p["type"] in TYPEN:
            liste.append({"pfad": p["path"], "titel": p["title"], "typ": p["type"], "beschreibung": p.get("description", ""),
                          "fach": p["subject"], "klasse": p["grade"], "stunde": ""})
        ub = os.path.join(ECHT, p["path"], "uebung", "index.html")
        if p["type"] == "Materialseite" and os.path.exists(ub):
            liste.append({"pfad": p["path"].rstrip("/") + "/uebung/", "titel": "Übung: " + p["title"], "typ": "Übung zur Stunde",
                          "beschreibung": p.get("description", ""), "fach": p["subject"], "klasse": p["grade"], "stunde": p["path"]})
    return liste


def tag_attr(tag, name):
    m = re.search(r'\b%s="([^"]*)"' % name, tag)
    return html.unescape(m.group(1)) if m else ""


def url_umschreiben(text, kenn, tiefe):
    """src/href in Markup: eigene Dateien -> uebungen/<kennung>/, Portal-Pfade -> Portal-Adresse oder portal/."""
    def ersetze(m):
        attr, wert = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|data:|#|javascript:)", wert) or wert == "":
            return m.group(0)
        if wert.startswith("../"):
            rest = wert
            for _ in range(tiefe):
                if rest.startswith("../"):
                    rest = rest[3:]
            name = rest.split("?")[0].split("/")[-1]
            if rest.startswith("assets/") and (name in BAUSTEINE_JS or name in BAUSTEINE_CSS):
                return '%s="portal/%s"' % (attr, name)
            return '%s="%s%s"' % (attr, PORTAL, rest)
        return '%s="uebungen/%s/%s"' % (attr, kenn, wert)
    return re.sub(r'\b(src|href|data-src|poster)="([^"]*)"', ersetze, text)


def css_begrenzen(css):
    """Seitenweite Selektoren einer Portalseite (html, body, main, :root, header) auf den Inhalt begrenzen."""
    def sel(m):
        teile = []
        for t in m.group(1).split(","):
            t = re.sub(r"^\s*(:root|html|body)\b", " .ub-portal", t)
            t = re.sub(r"(^|\s)main\b", r"\1[data-portal-main]", t)
            t = re.sub(r"^\s*\*", " .ub-portal *", t)
            teile.append(t)
        return ",".join(teile) + "{"
    return re.sub(r"(?m)(^[^{}@]*?)\{", sel, css)


def css_flach(name):
    """Bausteine-CSS ohne Schriftdateien und ohne Themenfarben (die Haut setzt die Farben)."""
    s = open(os.path.join(ECHT, "assets", "css", name), encoding="utf-8").read()
    s = re.sub(r'@import url\("themenfarben\.css"\);\s*', "", s)
    s = re.sub(r"@font-face\s*\{[^}]*\}\s*", "", s)
    s = re.sub(r'url\("?\.\./img/[^)"]*"?\)', "none", s)
    return "/* Aus dem Lernportal (assets/css/%s), für den Garden-Entwurf ohne Schriften und Themenfarben. */\n" % name + s


def baue(q):
    kenn = kennung(q["pfad"])
    quelle = os.path.join(ECHT, q["pfad"])
    roh = open(os.path.join(quelle, "index.html"), encoding="utf-8").read()
    tiefe = q["pfad"].strip("/").count("/") + 1
    kopf, body_tag, rumpf = re.match(r"(?s).*?<head>(.*?)</head>\s*(<body[^>]*>)(.*)</body>", roh).groups()

    # Skripte und Stile aus dem Kopf der Seite
    css, js, inline = [], [], []
    for m in re.finditer(r'<link rel="stylesheet" href="([^"]+)">', kopf):
        name = m.group(1).split("?")[0].split("/")[-1]
        if name in WEG:
            continue
        css.append(m.group(1))
    for m in re.finditer(r'<script src="([^"]+)"[^>]*></script>', kopf):
        name = m.group(1).split("?")[0].split("/")[-1]
        if name in WEG:
            continue
        js.append(m.group(1))
    for m in re.finditer(r"(?s)<style>(.*?)</style>", kopf):
        inline.append(css_begrenzen(re.sub(r"@font-face\s*\{[^}]*\}\s*", "", m.group(1))))

    rumpf = re.sub(r"(?s)<noscript>.*?</noscript>", "", rumpf)
    rumpf = re.sub(r"(?s)<style>(.*?)</style>", lambda m: "<style>%s</style>" % css_begrenzen(re.sub(r"@font-face\s*\{[^}]*\}\s*", "", m.group(1))), rumpf)
    # Mystery: optionale Fotos von Familien (data-bild) bleiben weg (keine erkennbaren Personen), es gilt die Zeichnung
    ohne = set(re.findall(r'data-bild="([^"]+)"', rumpf))
    rumpf = re.sub(r'\sdata-bild="[^"]*"', "", rumpf)
    # Kopf der Portalseite vor <main> (Zurück-Link, Titel) entfällt: den Seitenkopf stellt der Garden-Rahmen
    i = rumpf.find("<main")
    if i > 0:
        rumpf = re.sub(r"(?s)<header\b.*?</header>", "", rumpf[:i]) + rumpf[i:]
    # <main> wird zu <div>, damit die Garden-Seite genau ein main hat
    rumpf = re.sub(r"<main([^>]*)>", r'<div\1 data-portal-main>', rumpf, count=1).replace("</main>", "</div>", 1)
    # Skripte im Rumpf mit src: Portal-Leiste weglassen
    def skript(m):
        name = m.group(1).split("?")[0].split("/")[-1]
        return "" if name in WEG else m.group(0)
    rumpf = re.sub(r'<script src="([^"]+)"[^>]*></script>', skript, rumpf)
    rumpf = url_umschreiben(rumpf, kenn, tiefe)

    # eigene Dateien der Seite kopieren
    ziel = os.path.join(ENTWURF, "uebungen", kenn)
    if os.path.isdir(ziel):
        shutil.rmtree(ziel)
    for wurzel, ordner, dateien in os.walk(quelle):
        ordner[:] = [o for o in ordner if not (wurzel == quelle and o in NICHT_KOPIEREN)]
        for d in dateien:
            if wurzel == quelle and (d == "index.html" or d in ohne):
                continue
            rel = os.path.relpath(os.path.join(wurzel, d), quelle)
            os.makedirs(os.path.dirname(os.path.join(ziel, rel)), exist_ok=True)
            shutil.copy2(os.path.join(wurzel, d), os.path.join(ziel, rel))

    def pfad_von(href):
        return url_umschreiben('href="%s"' % href, kenn, tiefe)[6:-1]

    fach_kurz = "bio" if q["fach"] == "Biologie" else "geo"
    seite = bauen.kopf(q["titel"] + " (Entwurf 5)", q["beschreibung"], fach_kurz)
    links = ['<link rel="stylesheet" href="portal/material.css">'] + ['<link rel="stylesheet" href="%s">' % pfad_von(h) for h in css if "material.css" not in h]
    links.append('<link rel="stylesheet" href="uebung-haut.css">')
    if inline:
        links.append("<style>%s</style>" % "\n".join(inline))
    seite = seite.replace("</head>", "\n".join(links) + "\n</head>", 1)
    klassen = tag_attr(body_tag, "class")
    zurueck = ('<a href="stunde.html#%s">Zur Stunde</a>' % kennung(q["stunde"])) if q["stunde"] else '<a href="materialien.html">Alle Materialien</a>'
    seite += """
<main id="inhalt" class="ub-g" data-werkzeug="uebung">
<section class="titel rahmen" aria-labelledby="h-ub">
  <p class="klein neben"><b>%s</b>&nbsp; %s · %s · %s</p>
  <div class="titel-text"><div><h1 id="h-ub">%s</h1><p class="lead" style="margin-top:1.25rem">%s</p></div></div>
</section>
<div class="ub-rahmen rahmen"><div class="lp-seite ub-portal %s" data-subject="%s" data-grade="%s" data-dichte="%s">
%s
</div></div>
<p class="rahmen klein neben ub-herkunft">Inhalt aus dem Lernportal: <a href="%s%s">Originalseite öffnen</a></p>
</main>
""" % (e(q["fach"]), e(q["klasse"]), e(q["typ"]), zurueck, e(q["titel"]), e(q["beschreibung"]), e(klassen), e(q["fach"]), e(q["klasse"]),
       "9-10" if re.search(r"\b(9|10)\b", q["klasse"]) else "7-8", rumpf, PORTAL, q["pfad"])
    seite += "".join('<script src="%s" defer></script>\n' % pfad_von(s) for s in js) + FUSS
    open(os.path.join(ENTWURF, "uebung-%s.html" % kenn), "w", encoding="utf-8").write(seite)
    return {"kennung": kenn, "datei": "uebung-%s.html" % kenn, "titel": q["titel"], "typ": q["typ"], "fach": q["fach"],
            "klasse": q["klasse"], "stunde": kennung(q["stunde"]) if q["stunde"] else "", "pfad": q["pfad"]}


def main():
    os.makedirs(os.path.join(ENTWURF, "portal"), exist_ok=True)
    for name in BAUSTEINE_CSS:
        open(os.path.join(ENTWURF, "portal", name), "w", encoding="utf-8").write(css_flach(name))
    for name in BAUSTEINE_JS:
        shutil.copy2(os.path.join(ECHT, "assets", "js", name), os.path.join(ENTWURF, "portal", name))
    liste = [baue(q) for q in quellen()]
    os.makedirs(os.path.join(ENTWURF, "daten"), exist_ok=True)
    json.dump(liste, open(os.path.join(ENTWURF, "daten", "uebungen.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for u in liste:
        print(u["datei"])


if __name__ == "__main__":
    main()
