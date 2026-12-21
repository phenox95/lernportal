#!/usr/bin/env python3
"""Übernimmt Seiten aus Entwurf 5 „Garden“ ins Portal (Ausrollen Stück für Stück, ab 21.12.2026).

Liest die Seiten aus dem Entwurfs-Branch (Standard: origin/entwurf/konzept-5-garden),
setzt sie an ihren Portal-Ort und biegt alle Pfade um:
  - Stil und Skripte auf assets/garden/ (Andika aus assets/fonts/),
  - Kopf und Fußzeile auf die bestehenden Portalseiten,
  - Links auf Entwurfsseiten, die noch nicht übernommen sind, auf ihr Gegenstück im Portal,
  - Links auf https://phenox95.github.io/lernportal/... auf relative Pfade.
Der Hinweis „Entwurf 5 … Prototyp“ fällt weg. Bestehende Portalseiten werden nicht angefasst.

Aufruf:  git fetch --depth=1 origin entwurf/konzept-5-garden:refs/remotes/origin/entwurf/konzept-5-garden
         python3 tools/garden-uebernehmen.py            (schreibt alle Seiten aus SEITEN)
         python3 tools/garden-uebernehmen.py --pruefen  (nur prüfen, ob alle lokalen Links ein Ziel haben)

Neue Etappe: Seiten in SEITEN eintragen, Skripte in SKRIPTE, dann ausführen.
"""
import os, re, subprocess, sys

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.environ.get("GARDEN_REF", "origin/entwurf/konzept-5-garden")
ENTWURF = "entwuerfe/konzept-5-garden/"

# Entwurfsseite -> Ort im Portal (Ordner mit index.html). Etappe 1: Werkzeuge.
SEITEN = {
    "werkzeug-reaktion.html": "werkzeuge/reaktion/",
    "werkzeug-raeuber-beute.html": "werkzeuge/raeuber-beute/",
    "werkzeug-klimadiagramm.html": "werkzeuge/klimadiagramm/",
    "werkzeug-erdbebenkarte.html": "werkzeuge/erdbebenkarte/",
    "werkzeug-kreuzung.html": "werkzeuge/kreuzung/",
    "werkzeug-mikroskop.html": "werkzeuge/mikroskop/",
    "werkzeug-massstab.html": "werkzeuge/massstab/",
    "werkzeug-weltzeit.html": "werkzeuge/weltzeit/",
    "quellenblatt.html": "werkzeuge/quellenblatt/",
    # Etappe 2: übrige Labor-Nachbauten (Inhalt und Skripte der Laborseiten, Garden-Rahmen) und Karteikasten
    "karteikasten.html": "werkzeuge/karteikasten/",
}
for _n in ("farbmesser hoerbereich kompass schatten seismograph rueckkanal papierkarten planspiel zaehlbogen mystery "
           "energiebilanz klimaszenarien meeresspiegel meeresspiegel-karte wirkungsgefuege phet-selektion laenderquiz "
           "strom warming streuplot vergleich").split():
    SEITEN["werkzeug-%s.html" % _n] = "werkzeuge/%s/" % _n

# Übersichtsseite werkzeuge/: Gruppen mit (Ordner unter werkzeuge/, Titel, Einordnung, Original im Labor)
UEBERSICHT = [
    ("Biologie", [
        ("reaktion", "Wie schnell reagierst du?", "Klasse 9, Nervensystem", "reaktion"),
        ("raeuber-beute", "Räuber und Beute", "Ökologie, Modell", "raeuber-beute"),
        ("kreuzung", "Kreuzungsquadrat", "Klasse 10, Genetik", "kreuzung"),
        ("mikroskop", "Mikroskop-Bild vermessen", "Zelle", "mikroskop"),
        ("farbmesser", "Kamera-Farbmesser", "mit Kamera", "farbmesser"),
        ("hoerbereich", "Hörbereich", "mit Ton, Sinnesorgane", "hoerbereich"),
        ("phet-selektion", "Natürliche Selektion", "Simulation, Evolution", "phet-selektion"),
    ]),
    ("Geografie", [
        ("klimadiagramm", "Klimadiagramm zeichnen", "Klima", "klimadiagramm"),
        ("erdbebenkarte", "Karte ohne Karte: Erdbeben", "Plattentektonik", "erdbeben"),
        ("massstab", "Schulhof-Maßstab", "Karten", "massstab"),
        ("weltzeit", "Weltzeit-Uhr", "Orientierung", "weltzeit"),
        ("kompass", "Kompass", "mit Sensor", "kompass"),
        ("schatten", "Schatten und Sonnenstand", "Erde und Sonne", "schatten"),
        ("seismograph", "Handy-Seismograf", "mit Sensor, Risikoräume", "seismograph"),
        ("laenderquiz", "Länder-Quiz", "Orientierung", "laenderquiz"),
    ]),
    ("Klima, Energie und Daten", [
        ("energiebilanz", "Energiebilanz der Erde", "Modell", "energiebilanz"),
        ("klimaszenarien", "Klimaszenarien", "Lehrmodell", "klimaszenarien"),
        ("meeresspiegel", "Meeresspiegelanstieg", "Modell", "meeresspiegel"),
        ("meeresspiegel-karte", "Meeresspiegel auf der Karte", "Karte mit Höhendaten", "meeresspiegel-karte"),
        ("strom", "Strommix in Deutschland", "echte Daten", "strom"),
        ("warming", "Warming Stripes selbst machen", "Darstellen", "warming"),
        ("streuplot", "Streudiagramm selbst deuten", "Daten analysieren", "streuplot"),
        ("wirkungsgefuege", "Wirkungsgefüge", "Systeme erschließen", "wirkungsgefuege"),
    ]),
    ("Für den Unterricht", [
        ("zaehlbogen", "Zählbogen mit Klassendatensatz", "Daten erheben", "zaehlbogen"),
        ("mystery", "Mystery digital", "Zusammenhänge erklären", "mystery"),
        ("rueckkanal", "Rückkanal per QR", "Ergebnisse sammeln", "rueckkanal"),
        ("papierkarten", "Papierkarten-Abstimmung", "Abstimmen ohne Handys", "papierkarten"),
        ("planspiel", "Planspiel Klimaverhandlung", "Urteilen", "planspiel"),
    ]),
    ("Für alle Fächer", [
        ("karteikasten", "Karteikasten", "Begriffe üben", "karteikasten"),
        ("quellenblatt", "Quellenblatt und Lizenz-Check", "Quellen angeben", "quellenblatt"),
        ("vergleich", "Vorher-Nachher-Schieber", "Bilder vergleichen", "vergleich"),
    ]),
]

# Skripte, die nach assets/garden/ kommen (Entwurfsname -> Portalname)
SKRIPTE = {"werkzeuge.js": "werkzeuge.js", "werkzeuge-mehr.js": "werkzeuge-mehr.js"}

# Entwurfsseiten, die (noch) nicht übernommen sind -> bestehende Portalseite
GEGENSTUECK = {
    "index.html": "", "biologie.html": "biologie/", "geografie.html": "geografie/",
    "materialien.html": "alle/", "stunde.html": "alle/", "bne.html": "bne/",
    "nachrichten.html": "nachrichten/", "begriffe.html": "begriffe/", "kalender.html": "kalender/",
    "hilfe.html": "hilfe/", "impressum.html": "impressum/", "datenschutz.html": "datenschutz/",
    "lehrkraft.html": "lehrkraft/", "suchsel.html": "suchsel/", "labor.html": "labor/",
    "fakten.html": "fakten/",
    "sprachen.html": "labor/begriffe-sprachen/", "LIZENZEN.md": "assets/garden/LIZENZEN.md",
    "werkzeug-erdbeben.html": "labor/erdbeben/",
}

# Dateien im Entwurf -> Portal
DATEIEN = {
    "garden.css": "assets/garden/garden.css",
    "garden.js": "assets/garden/garden.js",
    "schrift/andika-regular.woff2": "assets/fonts/andika-regular.woff2",
    "schrift/andika-bold.woff2": "assets/fonts/andika-bold.woff2",
    "schrift/vollkorn-600-latin.woff2": "assets/garden/schrift/vollkorn-600-latin.woff2",
    "schrift/vollkorn-600-latin-ext.woff2": "assets/garden/schrift/vollkorn-600-latin-ext.woff2",
    "labor-haut.css": "assets/garden/labor-haut.css",
    "qrcode.js": "assets/js/qrcode.js",
    # Portal-Skripte, im Entwurf unverändert kopiert (gleiche Datei): auf das Original zeigen
    "portal/jsQR.js": "assets/js/vendor/jsQR.js",
    "portal/hilfen.js": "assets/js/hilfen.js",
    "portal/vergleich.js": "assets/js/vergleich.js",
    "portal/lernmodul.js": "assets/js/lernmodul.js",
    "portal/beschriften.js": "assets/js/beschriften.js",
    "portal/schrittfilm.js": "assets/js/schrittfilm.js",
    "daten/stunden-begriffe.js": "assets/garden/daten/stunden-begriffe.js",
}
# Entwurfsdateien, die so wie sie sind nach assets/garden/ kommen
KOPIEN = {"labor-haut.css": "assets/garden/labor-haut.css",
          "daten/stunden-begriffe.js": "assets/garden/daten/stunden-begriffe.js"}
for _e, _p in SKRIPTE.items():
    DATEIEN[_e] = "assets/garden/" + _p

PORTAL_URL = "https://phenox95.github.io/lernportal/"


def git_show(pfad):
    return subprocess.run(["git", "-C", WURZEL, "show", REF + ":" + ENTWURF + pfad],
                          check=True, capture_output=True).stdout.decode("utf-8")


def ziel_fuer(href):
    """Portal-Pfad (relativ zur Wurzel) für einen Entwurfs-Link, oder None (unverändert lassen)."""
    if href.startswith(PORTAL_URL):
        return href[len(PORTAL_URL):]
    if re.match(r"^(https?:|mailto:|#|data:|//|'|\{)", href) or href == "":
        return None
    name, _, anker = href.partition("#")
    if name in SEITEN:
        p = SEITEN[name]
    elif name in DATEIEN:
        p = DATEIEN[name]
    elif name in GEGENSTUECK:
        p = GEGENSTUECK[name]
    elif name.startswith("werkzeug-") and name.endswith(".html"):
        p = "labor/" + name[len("werkzeug-"):-len(".html")] + "/"
    else:
        raise SystemExit("Unbekannter Link im Entwurf: " + href)
    return p + ("#" + anker if anker else "")


def umbiegen(html, ort):
    tiefe = ort.strip("/").count("/") + 1
    vor = "../" * tiefe

    def ersetze(m):
        attr, href = m.group(1), m.group(2)
        z = ziel_fuer(href)
        if z is None:
            return m.group(0)
        return '%s="%s"' % (attr, (vor + z) if z else vor)

    html = re.sub(r'\b(href|src)="([^"]*)"', ersetze, html)
    # Board: inset ausschreiben (Papierkarten aus dem Labor)
    html = re.sub(r"inset:(\d+%)", r"top:\1;right:\1;bottom:\1;left:\1", html)
    html = re.sub(r'<p class="hinweis">Entwurf 5[^<]*</p>\n?', "", html)
    html = html.replace(" (Entwurf 5)</title>", "</title>")
    if "stunde.html" not in SEITEN:  # „Alle Stunden“ zeigte sonst doppelt auf alle/
        html = re.sub(r'<li><a href="(\.\./)*alle/">Alle Stunden</a></li>', "", html)
    html = re.sub(r'<meta name="claude:search"[^>]*>\n?', "", html)
    if re.search(r"Entwurf|Prototyp", html):
        for z in html.splitlines():
            if re.search(r"Entwurf|Prototyp", z):
                print("  Achtung, Entwurfswort in", ort, ":", z.strip()[:120])
    return html


def skript_anpassen(js):
    js = js.replace("/* Entwurf 5 Garden:", "/* Garden (Portal-Fassung aus Entwurf 5, geschrieben von tools/garden-uebernehmen.py):", 1)
    # Daten liegen im Portal in daten/ an der Wurzel; Pfad relativ zum Skript (assets/garden/)
    js = js.replace('x.open("GET", "daten/erdbeben.json");',
                    'x.open("GET", BASIS + "../../daten/erdbeben.json");')
    if "BASIS +" in js and "var BASIS" not in js:
        js = js.replace('"use strict";',
                        '"use strict";\n  /* Portal-Fassung: Pfade relativ zu diesem Skript (assets/garden/) */\n'
                        '  var BASIS = (document.currentScript && document.currentScript.src || "").replace(/[^\\/]*$/, "");', 1)
    return js


def uebersicht():
    """werkzeuge/index.html: Rahmen (Kopf, Fuß) aus der ersten übernommenen Seite, eigener Hauptteil."""
    vorlage = open(os.path.join(WURZEL, "werkzeuge", UEBERSICHT[0][1][0][0], "index.html"), encoding="utf-8").read()
    kopf, rest = vorlage.split('<main id="inhalt"', 1)
    fuss = rest[rest.index("</main>") + len("</main>"):]
    fuss = re.sub(r'<script src="[^"]*werkzeuge(-mehr)?\.js"[^>]*></script>\n?', "", fuss)
    def hoch(t):  # Pfade eine Ebene höher (werkzeuge/x/ -> werkzeuge/)
        return re.sub(r'\b(href|src)="\.\./\.\./', r'\1="../', t)
    kopf, fuss = hoch(kopf), hoch(fuss)
    kopf = re.sub(r"<title>[^<]*</title>", "<title>Werkzeuge zum Ausprobieren</title>", kopf)
    kopf = re.sub(r'<meta name="description" content="[^"]*">',
                  '<meta name="description" content="Werkzeuge für Biologie und Geografie zum Ausprobieren: messen, zeichnen, vermessen, Quellen prüfen.">', kopf)
    kopf = re.sub(r'<script src="[^"]*werkzeuge(-mehr)?\.js"[^>]*></script>\n?', "", kopf)
    gruppen, alt = "", ""
    for i, (gruppe, eintraege) in enumerate(UEBERSICHT):
        karten = "".join(
            '<li><a class="lab-g-karte" href="%s/"><span class="lab-g-titel">%s</span>'
            '<span class="lab-g-tags">%s</span></a></li>' % (o, t, f) for o, t, f, _ in eintraege)
        gruppen += ('<section class="abschnitt rahmen" aria-labelledby="h-g%d">\n'
                    '  <div class="abschnitt-kopf"><h2 id="h-g%d">%s</h2></div>\n'
                    '  <ul class="lab-g-liste">%s</ul>\n</section>\n') % (i, i, gruppe, karten)
        alt += "".join('<li><a href="../labor/%s/">%s</a></li>' % (l, t) for _, t, _, l in eintraege)
    main = """<main id="inhalt" class="lab-g">
<section class="titel rahmen" aria-labelledby="h-wz">
  <div class="titel-text">
    <div><h1 id="h-wz">Werkzeuge zum Ausprobieren</h1>
      <p class="lead" style="margin-top:1.25rem">Hier misst, zeichnest und vermisst du selbst. Deine Eingaben bleiben auf diesem Gerät.</p><p class="mass" style="margin-top:1rem">Niveau der Aufgaben: ●○○ Mindest, ●●○ Regel, ●●● Erweiterung. Alle Texte kannst du dir vorlesen lassen.</p></div>
  </div>
</section>
""" + gruppen + """<section class="abschnitt rahmen" aria-labelledby="h-alt">
  <div class="abschnitt-kopf"><h2 id="h-alt">Die bisherigen Fassungen</h2><p class="mass">Die Werkzeuge gibt es weiter im Labor, im bisherigen Aussehen.</p></div>
  <ul class="klein">""" + alt + """</ul>
</section>
</main>"""
    html = kopf + main + fuss
    os.makedirs(os.path.join(WURZEL, "werkzeuge"), exist_ok=True)
    open(os.path.join(WURZEL, "werkzeuge", "index.html"), "w", encoding="utf-8").write(html)
    print("Seite werkzeuge/ (Übersicht)")


def pruefen():
    fehler = 0
    for ort in list(SEITEN.values()) + ["werkzeuge/"]:
        if not os.path.isfile(os.path.join(WURZEL, ort, "index.html")):
            print("Fehlt Seite:", ort); fehler += 1; continue
        datei = os.path.join(WURZEL, ort, "index.html")
        html = open(datei, encoding="utf-8").read()
        for href in re.findall(r'\b(?:href|src)="([^"#]*)', html):
            if not href or re.match(r"^(https?:|mailto:|data:|'|\{)", href):
                continue
            z = os.path.normpath(os.path.join(WURZEL, ort, href))
            if not (os.path.isfile(z) or os.path.isfile(os.path.join(z, "index.html"))):
                print("Fehlt:", ort, "->", href)
                fehler += 1
    print("Links geprüft:", "alle vorhanden" if not fehler else "%d fehlen" % fehler)
    return fehler


def main():
    if "--pruefen" in sys.argv:
        sys.exit(1 if pruefen() else 0)
    for e, p in SKRIPTE.items():
        js = skript_anpassen(git_show(e))
        open(os.path.join(WURZEL, "assets/garden", p), "w", encoding="utf-8").write(js)
        print("Skript", p)
    for e, p in KOPIEN.items():
        os.makedirs(os.path.dirname(os.path.join(WURZEL, p)), exist_ok=True)
        open(os.path.join(WURZEL, p), "w", encoding="utf-8").write(git_show(e))
        print("Datei", p)
    for e, ort in SEITEN.items():
        os.makedirs(os.path.join(WURZEL, ort), exist_ok=True)
        open(os.path.join(WURZEL, ort, "index.html"), "w", encoding="utf-8").write(umbiegen(git_show(e), ort))
        print("Seite", ort)
    uebersicht()
    sys.exit(1 if pruefen() else 0)


if __name__ == "__main__":
    main()
