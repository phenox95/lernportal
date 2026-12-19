#!/usr/bin/env python3
"""Baut die Startseite von Entwurf 5 „Garden“.

Liest projects.json und themenfelder.json aus dem Portal und die
GISTEMP-Temperaturdaten aus werkzeug/gistemp.csv. Schreibt index.html
und bilder/streifen.svg. Läuft einmal beim Bauen, die Seite braucht
danach keinen Build-Schritt.

    python3 entwuerfe/konzept-5-garden/werkzeug/bauen.py
"""
import csv
import html
import json
import os
import re

HIER = os.path.dirname(os.path.abspath(__file__))
ENTWURF = os.path.dirname(HIER)
REPO = os.path.dirname(os.path.dirname(ENTWURF))
PORTAL = "https://phenox95.github.io/lernportal/"

projekte = [p for p in json.load(open(os.path.join(REPO, "projects.json"), encoding="utf-8")) if p.get("sichtbar", True)]
felder = json.load(open(os.path.join(REPO, "themenfelder.json"), encoding="utf-8"))
e = html.escape


def anzahl(fach, nr):
    return sum(1 for p in projekte if p["subject"] == fach and p.get("themenfeld") == nr)


def projekt(pfad):
    return next(p for p in projekte if p["path"] == pfad)


def titel(t):
    """Gedankenstrich in Stundentiteln als Doppelpunkt. RLP-Titel bleiben wörtlich."""
    return t.replace(" – ", ": ")


def stunden_titel(p):
    t = p["title"]
    for weg in ("Die Zelle – ", "Gesundheit – Krankheit – ", "Der Hundezuchtverein – "):
        if t.startswith(weg):
            t = t[len(weg):]
    return re.sub(r"^Stunde \d+: ", "", titel(t))


# ---------------------------------------------------------------------------
# Kopf und Fuß
# ---------------------------------------------------------------------------
NAV = [("index.html", "Start", "start"), ("biologie.html", "Biologie", "bio"), ("geografie.html", "Geografie", "geo"),
       ("materialien.html", "Material", "material"),
       ("bne.html", "Nachhaltigkeit", "bne"), ("nachrichten.html", "Nachrichten", "nachrichten"),
       ("begriffe.html", "Begriffe", "begriffe"), ("kalender.html", "Kalender", "kalender")]


def kopf(seite_titel, beschreibung, seite):
    links = "".join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if s == seite else "", t) for h, t, s in NAV)
    menue = "".join('<li><a href="%s">%s</a></li>' % (h, t) for h, t, s in NAV)
    return """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="claude:search" content="Entwurf 5 für ein Lernportal Biologie und Geografie, Klasse 7 bis 10, im Hallmark-Theme Garden: Vollkorn-Überschriften, Andika-Fließtext, ein Foto mit Wald und Gletscher, zwei Einstiege, Fragen aus dem Unterricht, Lernmodule, Klimastreifen, Lesemodus.">
<meta name="description" content="%s">
<meta name="robots" content="noindex">
<link rel="preload" href="schrift/andika-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="schrift/vollkorn-600-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="garden.css">
<script src="garden.js"></script>
</head>
<body>
<a class="sprung" href="#inhalt">Zum Inhalt</a>
<p class="hinweis">Entwurf 5 „Garden“. Ein Prototyp, nicht das echte Portal. Was noch nicht nachgebaut ist, öffnet das echte Portal.</p>
<header class="kopf">
  <div class="rahmen">
    <a class="marke" href="index.html">Lernportal <span>Bio und Geo</span></a>
    <nav class="hauptnav" aria-label="Hauptnavigation">%s</nav>
    <button class="knopf" type="button" data-oeffnet="feld-lesen" hidden>Lesen</button>
    <button class="knopf knopf-menue" type="button" data-oeffnet="feld-menue" hidden>Menü</button>
  </div>
</header>
<div class="feld" id="feld-menue"><div class="rahmen"><nav aria-label="Menü"><ul class="menue-liste">%s</ul></nav></div></div>
<div class="feld" id="feld-lesen" role="region" aria-label="Lesemodus"><div class="rahmen"><p class="klein neben" style="margin-bottom:1rem">Stelle ein, wie du am besten liest. Die Einstellung gilt für alle Seiten und bleibt nur auf diesem Gerät.</p><div class="lesen-gruppen" id="lesen-gruppen"></div></div></div>
""" % (e(seite_titel), e(beschreibung), links, menue)


FUSS = """<footer class="fuss">
  <div class="rahmen">
    <div><p class="marke">Lernportal</p><p class="klein neben mass">Material für Biologie und Geografie, Klasse 7 bis 10. Frei nutzbar, ohne Anmeldung. Eingaben bleiben auf deinem Gerät.</p></div>
    <ul class="klein"><li><a href="stunde.html">Alle Stunden</a></li><li><a href="materialien.html">Alle Materialien</a></li><li><a href="karteikasten.html">Karteikasten</a></li><li><a href="sprachen.html">Begriffe in Familiensprachen</a></li><li><a href="suchsel.html">Suchsel</a></li><li><a href="labor.html">Labor</a></li></ul>
    <ul class="klein"><li><a href="hilfe.html">Hilfe</a></li><li><a href="lehrkraft.html">Für Lehrkräfte</a></li><li><a href="quellenblatt.html">Quellenblatt</a></li><li><a href="impressum.html">Impressum</a></li><li><a href="datenschutz.html">Datenschutz</a></li><li><a href="LIZENZEN.md">Bildnachweise und Lizenzen</a></li></ul>
  </div>
</footer>
</body>
</html>
""" % {"p": PORTAL}


# ---------------------------------------------------------------------------
# Datenstreifen aus GISTEMP (echte Messwerte, ein Streifen je Jahr)
# ---------------------------------------------------------------------------
def streifen():
    werte = []
    with open(os.path.join(HIER, "gistemp.csv"), encoding="utf-8") as f:
        for z in csv.DictReader(f):
            if z["Source"] == "GISTEMP":
                werte.append((int(z["Year"]), float(z["Mean"])))
    werte.sort()
    # Farbskala wie bei Ed Hawkins' Warming Stripes, Grenzen symmetrisch um 0.
    skala = ["#08306B", "#08519C", "#2171B5", "#4292C6", "#6BAED6", "#9ECAE1", "#C6DBEF", "#DEEBF7",
             "#FEE0D2", "#FCBBA1", "#FC9272", "#FB6A4A", "#EF3B2C", "#CB181D", "#A50F15", "#67000D"]
    grenze = max(abs(w) for _, w in werte)
    breite = 1000.0 / len(werte)
    rects = []
    for i, (jahr, w) in enumerate(werte):
        stufe = max(0, min(len(skala) - 1, int((w + grenze) / (2 * grenze) * len(skala))))
        rects.append('<rect x="%.3f" y="0" width="%.3f" height="100" fill="%s"><title>%d: %+.2f °C</title></rect>'
                     % (i * breite, breite + 0.4, skala[stufe], jahr, w))
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 100" preserveAspectRatio="none">'
           + "".join(rects) + "</svg>\n")
    open(os.path.join(ENTWURF, "bilder", "streifen.svg"), "w", encoding="utf-8").write(svg)
    return werte[0][0], werte[-1][0], len(werte), sorted(werte, key=lambda x: -x[1])[:3]


# ---------------------------------------------------------------------------
# Startseite
# ---------------------------------------------------------------------------
FRAGEN = [  # echte Stunden aus projects.json (Stand 16.12.2026), Fragen aus den Stundentiteln
    ("Biologie", "biologie/klasse-9/nervensystem/signalweg-stunde/", "Warum zuckt die Hand zuerst?"),
    ("Biologie", "biologie/klasse-7/zelle/fotosynthese-1/", "Woher nimmt die Pflanze ihre Masse?"),
    ("Geografie", "geografie/klasse-9/ressourcen/dunkelflaute/", "Woher kommt Strom ohne Wind und Sonne?"),
    ("Biologie", "biologie/klasse-10/genetik/hundezuchtverein/laktose/", "Milch für alle?"),
]
MODULE = [  # Texte für Schülerinnen und Schüler neu geschrieben (projects.json spricht zur Lehrkraft)
    ("biologie/klasse-9/nervensystem/erregungsleitung/",
     "Zwei Signale laufen um die Wette. Du vermutest und erklärst."),
    ("geografie/klasse-8/migration/mystery-familien/",
     "Zwei Familien, Nigeria und Berlin. Du ordnest 14 Hinweise."),
    ("biologie/klasse-10/genetik/hundezuchtverein/muenzwurf/",
     "Du wirfst Münzen für 20 Welpen und vergleichst."),
]


# Lucide 1.2.100 (ISC), siehe schrift/../LIZENZEN.md; Schlüssel = Symbolname in themenfelder.json
ICONS = {'cell': '<path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18h8M3 22h18m-7 0a7 7 0 1 0 0-14h-1m-4 6h2m-2-2a2 2 0 0 1-2-2V6h6v4a2 2 0 0 1-2 2Zm3-6V3a1 1 0 0 0-1-1H9a1 1 0 0 0-1 1v3"/>', 'leaf': '<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8c0 5.5-4.78 10-10 10"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/></g>', 'cycle': '<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"><path d="M21 12a9 9 0 0 0-9-9a9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5m-5 4a9 9 0 0 0 9 9a9.75 9.75 0 0 0 6.74-2.74L21 16"/><path d="M16 16h5v5"/></g>', 'heart': '<path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2 9.5a5.5 5.5 0 0 1 9.591-3.676a.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5c0 2.29-1.5 4-3 5.5l-5.492 5.313a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5"/>', 'cross': '<path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 9a2 2 0 0 0-2 2v2a2 2 0 0 0 2 2h4a1 1 0 0 1 1 1v4a2 2 0 0 0 2 2h2a2 2 0 0 0 2-2v-4a1 1 0 0 1 1-1h4a2 2 0 0 0 2-2v-2a2 2 0 0 0-2-2h-4a1 1 0 0 1-1-1V4a2 2 0 0 0-2-2h-2a2 2 0 0 0-2 2v4a1 1 0 0 1-1 1z"/>', 'bolt': '<path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z"/>', 'dna': '<path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="m10 16l1.5 1.5M14 8l-1.5-1.5M15 2c-1.798 1.998-2.518 3.995-2.807 5.993M16.5 10.5l1 1M17 6l-2.891-2.891M2 15c6.667-6 13.333 0 20-6m-2 0l.891.891M3.109 14.109L4 15m2.5-2.5l1 1M7 18l2.891 2.891M9 22c1.798-1.998 2.518-3.995 2.807-5.993"/>', 'tree': '<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"><path d="M10 10v.2A3 3 0 0 1 8.9 16H5a3 3 0 0 1-1-5.8V10a3 3 0 0 1 6 0m-3 6v6m6-3v3"/><path d="M12 19h8.3a1 1 0 0 0 .7-1.7L18 14h.3a1 1 0 0 0 .7-1.7L16 9h.2a1 1 0 0 0 .8-1.7L13 3l-1.4 1.5"/></g>', 'mountain': '<path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="m8 3l4 8l5-5l5 15H2z"/>', 'exchange': '<path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 3L4 7l4 4M4 7h16m-4 14l4-4l-4-4m4 4H4"/>', 'globe': '<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20a14.5 14.5 0 0 0 0-20M2 12h20"/></g>', 'scale': '<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"><path d="M12 3v18m7-13l3 8a5 5 0 0 1-6 0zV7"/><path d="M3 7h1a17 17 0 0 0 8-2a17 17 0 0 0 8 2h1M5 8l3 8a5 5 0 0 1-6 0zV7m2 14h10"/></g>', 'drop': '<path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5S5 13 5 15a7 7 0 0 0 7 7"/>', 'thermo': '<path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 4v10.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0"/>', 'network': '<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"><rect width="6" height="6" x="16" y="16" rx="1"/><rect width="6" height="6" x="2" y="16" rx="1"/><rect width="6" height="6" x="9" y="2" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3m-7-4V8"/></g>', 'flag': '<path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 22V4a1 1 0 0 1 .4-.8A6 6 0 0 1 8 2c3 0 5 2 7.333 2q2 0 3.067-.8A1 1 0 0 1 20 4v10a1 1 0 0 1-.4.8A6 6 0 0 1 16 16c-3 0-5-2-8-2a6 6 0 0 0-4 1.528"/>'}


def symbol(name):
    return ('<svg class="sym" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>' % ICONS[name])


def tf_liste(fach, n=4):
    """Die n Themenfelder mit den meisten Materialien, als Haarlinien-Liste."""
    k = sorted(felder[fach], key=lambda t: -anzahl(fach, t["nr"]))[:n]
    k.sort(key=lambda t: t["nr"])
    kurz = "bio" if fach == "Biologie" else "geo"
    return "".join('<li><a href="materialien.html#feld-%s-%s"><span class="nr">%s</span>%s<span>%s</span></a></li>'
                   % (kurz, t["nr"].replace(".", "-"), t["nr"], symbol(t["icon"]), e(t["kurz"])) for t in k)


def einstieg(fach, klasse, text):
    mat = sum(1 for p in projekte if p["subject"] == fach)
    mit = sum(1 for t in felder[fach] if anzahl(fach, t["nr"]))
    ziel = "biologie.html" if fach == "Biologie" else "geografie.html"
    return """<section class="einstieg %(k)s" aria-labelledby="h-%(k)s">
      <h2 id="h-%(k)s">%(fach)s</h2>
      <p class="satz"><b>%(mat)d Materialien</b> in %(mit)d von 8 Themenfeldern.</p>
      <ul class="tfliste" aria-label="Themenfelder mit den meisten Materialien">%(liste)s</ul>
      <a class="pfeil" href="%(ziel)s">Alle Themenfelder in %(fach)s <svg width="18" height="12" viewBox="0 0 18 12" aria-hidden="true" focusable="false"><path d="M0 6h16M11 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2"/></svg></a>
    </section>""" % {"k": "bio" if fach == "Biologie" else "geo", "fach": fach, "mat": mat, "mit": mit,
                     "liste": tf_liste(fach), "ziel": ziel}


def start(daten):
    erstes, letztes, jahre, waermste = daten
    fragen = []
    for fach, pfad, frage in FRAGEN:
        p = projekt(pfad)
        fragen.append('<li><a class="zeile" href="%s%s"><span><span class="zeile-frage">%s</span>'
                      '</span><span class="zeile-info"><span class="fach">%s</span>, %s</span></a></li>'
                      % (PORTAL, pfad, e(frage), fach, e(p["grade"])))
    module = []
    for pfad, text in MODULE:
        p = projekt(pfad)
        module.append('<li><a class="zeile" href="%s%s"><span><span class="zeile-titel">%s</span>'
                      '<span class="zeile-text">%s</span></span><span class="zeile-info">%s, <span class="fach">%s</span>, %s</span></a></li>'
                      % (PORTAL, pfad, e(titel(p["title"])), e(text), e(p["type"]), p["subject"], e(p["grade"])))
    w = ", ".join("%d (%s °C)" % (j, ("%+.2f" % v).replace(".", ",")) for j, v in waermste)
    seite = kopf("Lernportal Biologie und Geografie (Entwurf 5)",
                 "Material für Biologie und Geografie, Klasse 7 bis 10: Stunden, Lernmodule und Übungen.", "start")
    seite += """<main id="inhalt">
<section class="start-hero" aria-labelledby="h-start">
  <img class="start-hero-bild" src="bilder/start-aletsch.webp" width="1280" height="853" alt="Blick aus einem Lärchenwald im Herbst auf den Aletschgletscher in den Schweizer Alpen. Im Hintergrund liegen schneebedeckte Berge.">
  <div class="rahmen">
    <div class="start-hero-panel">
      <h1 id="h-start">Biologie und Geografie zum Selbermachen.</h1>
      <p class="lead">Stunden, Übungen und Lernmodule für Klasse&nbsp;7 bis&nbsp;10.</p>
      <form class="suche" action="%(p)salle/" role="search">
      <label for="q">Suche ein Thema</label>
      <div class="suche-zeile"><input id="q" name="q" type="search" placeholder="zum Beispiel Vulkan" autocomplete="off"><button class="knopf voll" type="submit">Suchen</button></div>
    </form>
    </div>
    <p class="bildzeile"><b>Der Aletschgletscher in der Schweiz.</b> Im Vordergrund wächst Lärchenwald, dahinter liegt das Eis. Wie hängen beides und das Klima zusammen? Foto: JoachimKohler-HB, <a href="https://commons.wikimedia.org/wiki/File:Aletschgletscher,_Aletschwald_und_Wannenh%%C3%%B6rner_(2017).jpg" rel="noopener">Wikimedia Commons</a>, CC BY-SA 4.0, verkleinert.</p>
  </div>
</section>

<div class="einstiege rahmen">
    %(bio)s
    %(geo)s
</div>

<section class="abschnitt kurz rahmen" aria-labelledby="h-fragen">
  <div class="abschnitt-kopf">
    <h2 id="h-fragen">Gerade im Unterricht</h2>
    <p class="mass">Mit diesen Fragen arbeiten Klassen gerade.</p>
  </div>
  <ul class="zeilen kompakt">%(fragen)s</ul>
</section>

<section class="band" aria-labelledby="h-module">
  <div class="rahmen">
    <div class="abschnitt-kopf">
      <h2 id="h-module">Selbst ausprobieren</h2>
      <p class="mass">Lernmodule und Übungen für Handy, Tablet und Rechner.</p>
    </div>
    <ul class="zeilen">%(module)s</ul>
  </div>
</section>

<section class="abschnitt rahmen ohne-linie" aria-labelledby="h-daten">
  <div class="daten-kopf">
    <p class="zahlen"><span class="figur" aria-hidden="true">%(jahre)d</span></p>
    <div>
      <h2 id="h-daten">%(jahre)d Jahre, %(jahre)d Streifen</h2>
      <p class="mass" style="margin-top:0.75rem">Jeder Streifen ist ein Jahr, von %(erstes)d bis %(letztes)d. Die Farbe zeigt, wie warm es auf der ganzen Erde war.</p>
    </div>
  </div>
  <figure class="abb">
    <img class="daten" src="bilder/streifen.svg" width="1000" height="100" alt="%(jahre)d senkrechte Streifen. Links überwiegt Blau, ab etwa 1980 wird es immer roter. Die letzten Streifen sind dunkelrot.">
    <div class="achse" aria-hidden="true"><span>%(erstes)d</span><span>1950</span><span>%(letztes)d</span></div>
    <figcaption><span class="legende-farbe kalt" aria-hidden="true"></span>kühler als im Mittel 1951 bis 1980, <span class="legende-farbe warm" aria-hidden="true"></span>wärmer. Die wärmsten Jahre: %(w)s.
      <span class="quelle">Daten: NASA GISS, GISTEMP v4, gemeinfrei, über github.com/datasets/global-temp (CC BY 4.0). Farbskala nach Ed Hawkins, eigene Darstellung.</span></figcaption>
  </figure>
  <p class="lies-so"><b>Lies so:</b> Suche den ersten roten Streifen. Zähle dann, wie viele blaue Streifen danach noch kommen. Mehr dazu: <a href="%(p)sgeografie/klasse-9/klimawandel/klima-info/">Klimawandel und Klimaschutz</a>, <a href="%(p)sgeografie/klasse-9/ressourcen/dunkelflaute/">Strom ohne Wind und Sonne</a>.</p>
</section>


<section class="abschnitt rahmen" aria-labelledby="h-meldungen">
  <div class="abschnitt-kopf">
    <h2 id="h-meldungen">Aus den Nachrichten</h2>
    <p class="mass">In einfachen Worten.</p>
  </div>
  <div class="meldungen">
    <article class="meldung"><p class="klein neben">6.12.2026, tagesschau.de, Geografie</p><h3><a href="https://www.tagesschau.de/wirtschaft/energie/energiewende-strom-speicher-100.html" rel="noopener">Wo die Energiewende gerade in Fahrt kommt</a></h3><p class="neben">Batteriespeicher nehmen Strom auf, wenn viel Wind weht.</p></article>
    <article class="meldung"><p class="klein neben">22.11.2026, ZDFheute, Geografie</p><h3><a href="https://www.zdfheute.de/politik/ausland/cop-31-klimakonferenz-antalya-100.html" rel="noopener">COP31 endet ohne gemeinsame Erklärung</a></h3><p class="neben">Die Staaten stritten über den Ausstieg aus Kohle, Öl und Gas.</p></article>
    <article class="meldung"><p class="klein neben">18.11.2026, tagesschau.de, Biologie</p><h3><a href="https://www.tagesschau.de/ausland/amerika/masern-usa-118.html" rel="noopener">Warum die USA nicht mehr masernfrei sind</a></h3><p class="neben">So viele Masernfälle gab es seit über 35 Jahren nicht.</p></article>
  </div>
</section>
</main>
""" % {"p": PORTAL, "fragen": "".join(fragen), "module": "".join(module), "jahre": jahre, "erstes": erstes,
       "letztes": letztes, "w": w,
       "bio": einstieg("Biologie", "Leben verstehen", "Von der Zelle bis zum Nervensystem und zu den Genen: Du beobachtest, vermutest und erklärst."),
       "geo": einstieg("Geografie", "Räume verstehen", "Von Vulkanen und Klima bis zu Migration und Ressourcen: Du wertest Karten und Daten aus und urteilst begründet.")}
    seite += FUSS
    open(os.path.join(ENTWURF, "index.html"), "w", encoding="utf-8").write(seite)


if __name__ == "__main__":
    import start as startseite  # Fassung 19.12. nach der echten Startseite (werkzeug/start.py); start() oben ist die alte Fassung
    n, frage = startseite.bauen_start(streifen())
    print("index.html und bilder/streifen.svg geschrieben (%d Einträge im Suchindex, Impuls: %s)." % (n, frage))
