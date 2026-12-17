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
NAV = [("index.html", "Start", "start"), (PORTAL + "biologie/", "Biologie", "bio"), (PORTAL + "geografie/", "Geografie", "geo"),
       (PORTAL + "alle/", "Themen entdecken", "alle"), (PORTAL + "begriffe/", "Begriffe", "begriffe")]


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
<p class="hinweis">Entwurf 5 „Garden“. Ein Prototyp, nicht das echte Portal. Links zu Fächern und Stunden führen ins echte Portal.</p>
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
    <ul class="klein"><li><a href="%(p)sbiologie/">Biologie</a></li><li><a href="%(p)sgeografie/">Geografie</a></li><li><a href="%(p)salle/">Alle Materialien</a></li><li><a href="%(p)sbegriffe/">Begriffe</a></li></ul>
    <ul class="klein"><li><a href="%(p)shilfe/">Hilfe</a></li><li><a href="%(p)simpressum/">Impressum</a></li><li><a href="%(p)sdatenschutz/">Datenschutz</a></li><li><a href="LIZENZEN.md">Bildnachweise und Lizenzen</a></li></ul>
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


ICONS = {'cell': '<circle cx="12" cy="12" r="9.5"/><circle cx="10" cy="11" r="3"/><circle cx="16" cy="16" r="1"/><circle cx="16" cy="8" r="1"/>', 'leaf': '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.1-6C9.5 14.5 12 13 13 12"/>', 'cycle': '<path d="M3 12a9 9 0 0 1 15-6.7L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-15 6.7L3 16"/><path d="M8 16H3v5"/>', 'heart': '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/>', 'cross': '<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>', 'bolt': '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>', 'dna': '<path d="M7 3c0 6 10 6 10 9s-10 3-10 9"/><path d="M17 3c0 6-10 6-10 9s10 3 10 9"/><path d="M8.5 7h7"/><path d="M8.5 17h7"/>', 'tree': '<path d="M12 21V11"/><path d="m12 11-6-5"/><path d="m12 14 6-6"/><circle cx="6" cy="5" r="1.6"/><circle cx="18" cy="7" r="1.6"/><circle cx="12" cy="3.5" r="1.6"/>', 'mountain': '<path d="m8 3 4 8 5-5 5 15H2z"/>', 'exchange': '<path d="m17 3 4 4-4 4"/><path d="M3 7h18"/><path d="m7 21-4-4 4-4"/><path d="M21 17H3"/>', 'globe': '<circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19"/><path d="M12 2.5c2.8 2.7 4 5.9 4 9.5s-1.2 6.8-4 9.5c-2.8-2.7-4-5.9-4-9.5s1.2-6.8 4-9.5z"/>', 'scale': '<path d="M12 3v18"/><path d="M5 21h14"/><path d="M5 7h14"/><path d="m5 7-3 7a3.5 3.5 0 0 0 6 0z"/><path d="m19 7-3 7a3.5 3.5 0 0 0 6 0z"/>', 'drop': '<path d="M12 2.5S5 10 5 14.5a7 7 0 0 0 14 0C19 10 12 2.5 12 2.5z"/>', 'thermo': '<path d="M14 14.8V4a2 2 0 0 0-4 0v10.8a4 4 0 1 0 4 0z"/>', 'network': '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="19" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="m12 7.5-6.2 9.2"/><path d="m12 7.5 6.2 9.2"/><path d="M7.5 19h9"/>', 'flag': '<path d="M5 22V3"/><path d="M5 4h13l-2 4 2 4H5"/>'}


def symbol(name):
    return ('<svg class="sym" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>' % ICONS[name])


def tf_liste(fach, n=4):
    """Die n Themenfelder mit den meisten Materialien, als Haarlinien-Liste."""
    k = sorted(felder[fach], key=lambda t: -anzahl(fach, t["nr"]))[:n]
    k.sort(key=lambda t: t["nr"])
    ziel = PORTAL + ("biologie/" if fach == "Biologie" else "geografie/")
    return "".join('<li><a href="%s#tf-%s"><span class="nr">%s</span>%s<span>%s</span></a></li>'
                   % (ziel, t["nr"].replace(".", "-"), t["nr"], symbol(t["icon"]), e(t["kurz"])) for t in k)


def einstieg(fach, klasse, text):
    mat = sum(1 for p in projekte if p["subject"] == fach)
    mit = sum(1 for t in felder[fach] if anzahl(fach, t["nr"]))
    ziel = PORTAL + ("biologie/" if fach == "Biologie" else "geografie/")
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
<section class="titel rahmen" aria-labelledby="h-start">
  <div class="titel-text">
    <div>
      <h1 id="h-start">Biologie und Geografie zum Selbermachen.</h1>
      <p class="lead" style="margin-top:1.25rem">Stunden, Übungen und Lernmodule für Klasse&nbsp;7 bis&nbsp;10.</p>
    </div>
    <form class="suche" action="%(p)salle/" role="search">
      <label for="q">Suche ein Thema</label>
      <div class="suche-zeile"><input id="q" name="q" type="search" placeholder="zum Beispiel Vulkan" autocomplete="off"><button class="knopf voll" type="submit">Suchen</button></div>
    </form>
  </div>
  <figure class="foto">
    <img src="bilder/start-aletsch.webp" width="1280" height="853" alt="Blick aus einem Lärchenwald im Herbst auf den Aletschgletscher in den Schweizer Alpen. Im Hintergrund liegen schneebedeckte Berge.">
    <figcaption><b>Der Aletschgletscher in der Schweiz.</b> Im Vordergrund wächst Lärchenwald, dahinter liegt das Eis. Wie hängen beides und das Klima zusammen? Foto: JoachimKohler-HB, <a href="https://commons.wikimedia.org/wiki/File:Aletschgletscher,_Aletschwald_und_Wannenh%%C3%%B6rner_(2017).jpg" rel="noopener">Wikimedia Commons</a>, CC BY-SA 4.0, verkleinert.</figcaption>
  </figure>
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
    start(streifen())
    print("index.html und bilder/streifen.svg geschrieben.")
