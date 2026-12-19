#!/usr/bin/env python3
"""Baut die statischen Seiten von Entwurf 4 „Mischung“.

Liest projects.json und themenfelder.json aus dem Portal und die
GISTEMP-Temperaturdaten aus werkzeug/gistemp.csv. Schreibt index.html,
biologie.html und bilder/streifen.svg. Läuft einmal beim Bauen des
Entwurfs, die Seiten brauchen danach keinen Build-Schritt.

    python3 entwuerfe/konzept-4-mischung/werkzeug/bauen.py
"""
import csv
import html
import json
import os

HIER = os.path.dirname(os.path.abspath(__file__))
ENTWURF = os.path.dirname(HIER)
REPO = os.path.dirname(os.path.dirname(ENTWURF))
PORTAL = "https://phenox95.github.io/lernportal/"

projekte = [p for p in json.load(open(os.path.join(REPO, "projects.json"), encoding="utf-8")) if p.get("sichtbar", True)]
felder = json.load(open(os.path.join(REPO, "themenfelder.json"), encoding="utf-8"))
e = html.escape


def hoch(n):
    """10 hoch n als HTML."""
    return "10<sup>%s</sup>" % (str(n).replace("-", "&minus;"))


def anzahl(fach, nr):
    return sum(1 for p in projekte if p["subject"] == fach and p.get("themenfeld") == nr)


def tf(fach, nr):
    return next(t for t in felder[fach] if t["nr"] == nr)


# ---------------------------------------------------------------------------
# Gemeinsamer Kopf und Fuß
# ---------------------------------------------------------------------------
def kopf(titel, beschreibung, seite, body_klasse=""):
    nav = [("index.html", "Start", "start", ""), ("biologie.html", "Biologie", "bio", "bio"),
           (PORTAL + "geografie/", "Geografie", "geo", "geo"), (PORTAL + "alle/", "Materialien", "alle", ""),
           (PORTAL + "begriffe/", "Begriffe", "begriffe", "")]
    links = "".join('<a href="%s"%s%s>%s</a>' % (h, ' class="%s"' % k if k else "",
                    ' aria-current="page"' if s == seite else "", t) for h, t, s, k in nav)
    menue = "".join('<li><a href="%s">%s</a></li>' % (h, t) for h, t, s, k in nav)
    return """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="claude:search" content="Entwurf für ein Lernportal Biologie und Geografie, Klasse 7 bis 10. Ein Lineal ordnet alle Themenfelder nach Größe, von der Erde bis zur DNA. Kühles Weiß, Textmarker-Gelb, Fotos mit Bildzeile, Lesemodus.">
<meta name="description" content="%s">
<meta name="robots" content="noindex">
<link rel="preload" href="schrift/andika-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="schrift/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="mischung.css">
<script src="mischung.js"></script>
</head>
<body%s>
<a class="sprung" href="#inhalt">Zum Inhalt</a>
<p class="hinweis">Entwurf 4 „Mischung“. Ein Prototyp, nicht das echte Portal. Links zu einzelnen Stunden führen ins echte Portal.</p>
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
""" % (e(titel), e(beschreibung), ' class="%s"' % body_klasse if body_klasse else "", links, menue)


FUSS = """<footer class="fuss">
  <div class="rahmen">
    <div><p class="marke">Lernportal</p><p class="klein neben mass">Material für Biologie und Geografie, Klasse 7 bis 10. Frei nutzbar, ohne Anmeldung. Eingaben bleiben auf deinem Gerät.</p></div>
    <ul class="klein"><li><a href="biologie.html">Biologie</a></li><li><a href="%(p)sgeografie/">Geografie</a></li><li><a href="%(p)salle/">Alle Materialien</a></li><li><a href="%(p)sbegriffe/">Begriffe</a></li></ul>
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
    # Farbskala wie bei Ed Hawkins' Warming Stripes: 8 Blau- und 8 Rotstufen,
    # Grenzen symmetrisch um 0 (Abweichung vom Mittel 1951 bis 1980).
    skala = ["#08306B", "#08519C", "#2171B5", "#4292C6", "#6BAED6", "#9ECAE1", "#C6DBEF", "#DEEBF7",
             "#FEE0D2", "#FCBBA1", "#FC9272", "#FB6A4A", "#EF3B2C", "#CB181D", "#A50F15", "#67000D"]
    grenze = max(abs(w) for _, w in werte)
    breite = 1000.0 / len(werte)
    rects = []
    for i, (jahr, w) in enumerate(werte):
        stufe = int((w + grenze) / (2 * grenze) * len(skala))
        stufe = max(0, min(len(skala) - 1, stufe))
        rects.append('<rect x="%.3f" y="0" width="%.3f" height="100" fill="%s"><title>%d: %+.2f °C</title></rect>'
                     % (i * breite, breite + 0.4, skala[stufe], jahr, w))
    erstes, letztes = werte[0][0], werte[-1][0]
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 100" preserveAspectRatio="none">'
           + "".join(rects) + "</svg>\n")
    open(os.path.join(ENTWURF, "bilder", "streifen.svg"), "w", encoding="utf-8").write(svg)
    waermste = sorted(werte, key=lambda x: -x[1])[:3]
    return erstes, letztes, len(werte), waermste


# ---------------------------------------------------------------------------
# Startseite
# ---------------------------------------------------------------------------
LINEAL = [
    # (Hochzahl, Ding, Meter in Worten, [(Fach, Nr)])
    (7, "die ganze Erde", "12 742 km Durchmesser", [("Geografie", "3.6"), ("Geografie", "3.7")]),
    (6, "Länder und Kontinente", "Berlin bis Lagos: etwa 5000 km", [("Geografie", "3.2"), ("Geografie", "3.5")]),
    (5, "eine Region", "um einen Vulkan: etwa 100 km", [("Geografie", "3.1")]),
    (3, "ein Wald", "etwa 1 km", [("Biologie", "3.2")]),
    (0, "du", "etwa 1,6 m groß", [("Biologie", "3.6")]),
    (-4, "eine Zelle", "Zwiebelhaut: etwa 0,1 mm", [("Biologie", "3.1")]),
    (-5, "ein Pollenkorn", "etwa 0,03 mm", [("Biologie", "3.5")]),
    (-9, "die DNA", "2 Millionstel Millimeter breit", [("Biologie", "3.7")]),
]


def tf_link(fach, nr):
    t = tf(fach, nr)
    k = "bio" if fach == "Biologie" else "geo"
    ziel = "biologie.html#tf-%s" % nr.replace(".", "-") if k == "bio" else PORTAL + "geografie/#tf-%s" % nr.replace(".", "-")
    return '<li><a href="%s"><span class="nr">%s</span> %s<span class="fach">%s, %d Materialien</span></a></li>' % (
        ziel, nr, e(t["kurz"]), fach, anzahl(fach, nr))


def lineal_html():
    teile = []
    for i, (n, ding, meter, tfs) in enumerate(LINEAL):
        geo = [x for x in tfs if x[0] == "Geografie"]
        bio = [x for x in tfs if x[0] == "Biologie"]
        oben = '<ul class="tf geo">%s</ul>' % "".join(tf_link(*x) for x in geo) if geo else ""
        unten = '<ul class="tf bio">%s</ul>' % "".join(tf_link(*x) for x in bio) if bio else ""
        teile.append('<li class="station%s"><div class="oben">%s</div><div class="linie"><span class="exp num">%s&nbsp;m</span></div>'
                     '<div class="unten"><span class="ding">%s</span><span class="meter">%s</span>%s</div></li>'
                     % (" du" if n == 0 else "", oben, hoch(n), e(ding), e(meter), unten))
        if i + 1 < len(LINEAL):
            weg = list(range(n - 1, LINEAL[i + 1][0], -1))
            if weg:
                teile.append('<li class="luecke"><div class="oben"></div><div class="linie"><span class="vh-gross">übersprungen: %s</span></div><div class="unten"></div></li>'
                             % ", ".join(hoch(x) + "&nbsp;m" for x in weg))
    return "<ol>%s</ol>" % "".join(teile)


FRAGEN = [  # echte Stunden aus projects.json (Stand 16.12.2026), Fragen aus den Stundentiteln
    ("Biologie", "biologie/klasse-9/nervensystem/signalweg-stunde/", "Warum zuckt die Hand zuerst?"),
    ("Biologie", "biologie/klasse-7/zelle/fotosynthese-1/", "Woher nimmt die Pflanze ihre Masse?"),
    ("Geografie", "geografie/klasse-9/ressourcen/dunkelflaute/", "Woher kommt Strom ohne Wind und Sonne?"),
    ("Biologie", "biologie/klasse-10/genetik/hundezuchtverein/laktose/", "Milch für alle?"),
]
MODULE = [  # Texte für Schülerinnen und Schüler neu geschrieben (projects.json spricht zur Lehrkraft)
    ("lernmodul.html", "biologie/klasse-9/nervensystem/erregungsleitung/",
     "Zwei Signale laufen um die Wette. Du vermutest, misst und erklärst, wozu die Hülle um die Nervenfaser da ist."),
    (PORTAL + "biologie/klasse-9/nervensystem/synapse/", "biologie/klasse-9/nervensystem/synapse/",
     "Du löst ein Signal aus und verfolgst, wie es von einer Nervenzelle zur nächsten kommt."),
    (PORTAL + "geografie/klasse-8/migration/mystery-familien/", "geografie/klasse-8/migration/mystery-familien/",
     "Zwei Familien, eine in Nigeria, eine in Berlin. Du ordnest 14 Hinweise und erklärst, warum sie verschieden viele Kinder haben."),
    (PORTAL + "biologie/klasse-10/genetik/hundezuchtverein/muenzwurf/", "biologie/klasse-10/genetik/hundezuchtverein/muenzwurf/",
     "Du wirfst zwei Münzen für 20 Welpen und vergleichst dein Ergebnis mit dem Modell."),
]


def projekt(pfad):
    return next(p for p in projekte if p["path"] == pfad)


def kurz(text, n=150):
    text = text.split(" Stichwörter:")[0]
    return text if len(text) <= n else text[:text.rfind(" ", 0, n)] + " …"


def start(daten):
    erstes, letztes, jahre, waermste = daten
    zeilen = []
    for fach, pfad, frage in FRAGEN:
        p = projekt(pfad)
        k = "bio" if fach == "Biologie" else "geo"
        zeilen.append('<li><a class="zeile mit-info %s" href="%s%s"><span><span class="zeile-frage">%s</span><br>'
                      '<span class="zeile-text">Stunde: %s</span></span><span class="zeile-info"><span class="fach">%s</span> %s, Themenfeld %s</span></a></li>'
                      % (k, PORTAL, pfad, e(frage), e(stunden_titel(p)), fach, e(p["grade"]), p["themenfeld"]))
    module = []
    for ziel, pfad, text in MODULE:
        p = projekt(pfad)
        module.append('<li><a class="zeile mit-info" href="%s"><span><span class="zeile-titel">%s</span><br><span class="zeile-text">%s</span></span>'
                      '<span class="zeile-info">%s, %s, %s</span></a></li>'
                      % (ziel, e(titel(p["title"])), e(text), e(p["type"]), p["subject"], e(p["grade"])))
    w = ", ".join("%d (%s °C)" % (j, ("%+.2f" % v).replace(".", ",")) for j, v in waermste)
    seite = kopf("Lernportal Biologie und Geografie (Entwurf 4)", "Material für Biologie und Geografie, Klasse 7 bis 10, nach Größe geordnet: von der Erde bis zur DNA.", "start")
    seite += """<main id="inhalt">
<div class="rahmen">
  <section class="start-kopf" aria-labelledby="h-start">
    <div>
      <h1 id="h-start">Von der Erde bis zur DNA.</h1>
      <p class="lead">Alles aus dem Unterricht in Biologie und Geografie, Klasse&nbsp;7 bis&nbsp;10.</p>
    </div>
    <form class="suche" action="%(p)salle/" role="search">
      <label for="q">Suche ein Thema</label>
      <div class="suche-zeile"><input id="q" name="q" type="search" placeholder="zum Beispiel Vulkan" autocomplete="off"><button class="knopf voll" type="submit">Suchen</button></div>
    </form>
  </section>

  <section class="lineal" aria-labelledby="h-lineal">
    <h2 id="h-lineal" class="vh">Alle Themenfelder nach Größe</h2>
    <p class="lineal-legende"><span><b>Oben Geografie</b>, die großen Räume.</span><span><b>Unten Biologie</b>, vom Wald bis ins Erbgut.</span><span>Nach rechts wird alles kleiner. Eine Stufe mehr heißt: 10-mal kleiner.</span></p>
    %(lineal)s
  </section>
</div>

<section class="abschnitt rahmen" aria-labelledby="h-fragen">
  <div class="abschnitt-kopf">
    <h2 id="h-fragen">Gerade im Unterricht</h2>
    <p class="neben mass">Mit diesen Fragen arbeiten Klassen gerade. Hinter jeder Frage liegt die ganze Stunde zum Nachlesen.</p>
  </div>
  <ul class="zeilen">%(fragen)s</ul>
</section>

<section class="band" aria-labelledby="h-module">
  <div class="rahmen">
    <div class="abschnitt-kopf">
      <h2 id="h-module">Selbst ausprobieren</h2>
      <p class="mass">Lernmodule und Übungen. Du arbeitest Schritt für Schritt und prüfst selbst, am Handy, am Tablet oder am Rechner.</p>
    </div>
    <ul class="zeilen">%(module)s</ul>
  </div>
</section>

<section class="abschnitt rahmen" aria-labelledby="h-daten">
  <div class="abschnitt-kopf">
    <h2 id="h-daten">%(jahre)d Jahre, %(jahre)d Streifen</h2>
    <p class="neben mass">Jeder Streifen ist ein Jahr, von %(erstes)d bis %(letztes)d. Die Farbe zeigt, wie warm es auf der ganzen Erde war.</p>
  </div>
  <figure class="abb streifen-abb">
    <img class="daten" src="bilder/streifen.svg" width="1000" height="100" alt="%(jahre)d senkrechte Streifen. Links überwiegt Blau, ab etwa 1980 wird es immer roter. Die letzten Streifen sind dunkelrot.">
    <div class="achse" aria-hidden="true"><span>%(erstes)d</span><span>1950</span><span>%(letztes)d</span></div>
    <figcaption><span class="legende-farbe kalt" aria-hidden="true"></span>kühler als im Mittel 1951 bis 1980, <span class="legende-farbe warm" aria-hidden="true"></span>wärmer. Die wärmsten Jahre: %(w)s.
      <span class="quelle">Daten: NASA GISS, GISTEMP v4, gemeinfrei, über github.com/datasets/global-temp (CC BY 4.0). Farbskala nach Ed Hawkins, eigene Darstellung.</span></figcaption>
  </figure>
  <p class="lies-so"><b>Lies so:</b> Suche den ersten roten Streifen. Zähle dann, wie viele blaue Streifen danach noch kommen. Mehr dazu im Themenfeld <a href="%(p)sgeografie/klasse-9/klimawandel/klima-info/">Klimawandel</a>.</p>
</section>

<section class="abschnitt rahmen" aria-labelledby="h-meldungen">
  <div class="abschnitt-kopf">
    <h2 id="h-meldungen">Aus den Nachrichten</h2>
    <p class="neben mass">Unter jeder Meldung steht in einfachen Worten, worum es geht.</p>
  </div>
  <div class="meldungen">
    <article class="meldung"><p class="klein neben">6.12.2026, tagesschau.de, Geografie</p><h3><a href="https://www.tagesschau.de/wirtschaft/energie/energiewende-strom-speicher-100.html" rel="noopener">Wo die Energiewende gerade in Fahrt kommt</a></h3><p class="neben">In Norddeutschland entstehen Batteriespeicher. Sie speichern Strom, wenn viel Wind weht, und geben ihn später ab.</p></article>
    <article class="meldung"><p class="klein neben">22.11.2026, ZDFheute, Geografie</p><h3><a href="https://www.zdfheute.de/politik/ausland/cop-31-klimakonferenz-antalya-100.html" rel="noopener">COP31 endet ohne gemeinsame Erklärung</a></h3><p class="neben">Die Staaten haben sich nicht geeinigt. Der Streit ging um den Ausstieg aus Kohle, Öl und Gas.</p></article>
    <article class="meldung"><p class="klein neben">18.11.2026, tagesschau.de, Biologie</p><h3><a href="https://www.tagesschau.de/ausland/amerika/masern-usa-118.html" rel="noopener">Warum die USA nicht mehr masernfrei sind</a></h3><p class="neben">In den USA gibt es so viele Masernfälle wie seit über 35 Jahren nicht. Passt zur Stunde über das Impfen.</p></article>
  </div>
</section>
</main>
""" % {"p": PORTAL, "lineal": lineal_html(), "fragen": "".join(zeilen), "module": "".join(module),
       "jahre": jahre, "erstes": erstes, "letztes": letztes, "w": w}
    seite += FUSS
    open(os.path.join(ENTWURF, "index.html"), "w", encoding="utf-8").write(seite)


# ---------------------------------------------------------------------------
# Fachseite Biologie: geordnet nach Größe
# ---------------------------------------------------------------------------
STUFEN = [
    {"nr": "3.2", "n": 3, "ding": "ein Wald", "satz": "etwa 1 Kilometer: ein Waldstück",
     "text": "Im Wald hängen Bäume, Pilze, Tiere und Boden voneinander ab. Bei der Exkursion liest du am Wald ab, wie er früher genutzt wurde.",
     "frage": "Der Wald als Zeitzeuge", "frage_von": "biologie/klasse-8/lebensraeume/wald-als-zeitzeuge/",
     "bild": ("bio-buchenwald.webp", 960, 718, "Buchenwald im Gegenlicht. Hohe graue Stämme, darüber grünes und gelbes Laub.",
              "Buchenwald im Gegenlicht. Ein Wald ist ein Lebensraum für Tausende Arten.",
              "Gerda Arendt", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/deed.de",
              "https://commons.wikimedia.org/wiki/File:Beech_forest,_Ehrenbach,_foliage_against_sun.jpg")},
    {"nr": "3.6", "n": 0, "ding": "du", "satz": "etwa 1 Meter: so lang ist eine Nervenzelle vom Rücken bis in den Fuß",
     "text": "Sinnesorgane, Nerven und Gehirn arbeiten zusammen. Du misst deine Reaktionszeit und verfolgst ein Signal vom Reiz bis zum Muskel.",
     "frage": "Was leistet unser Nervensystem?", "frage_von": "biologie/klasse-9/nervensystem/auftakt/",
     "bild": ("bio-nervenzellen.webp", 1200, 1031, "Viele grün leuchtende Punkte auf schwarzem Grund, verbunden durch feine grüne Fäden.",
              "Nervenzellen einer Ratte, im Labor gezüchtet. Ein Eiweiß lässt sie grün leuchten.",
              "ManuelSchottdorf", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/deed.de",
              "https://commons.wikimedia.org/wiki/File:GFP_Neurons.png")},
    {"nr": "3.1", "n": -4, "ding": "eine Zelle", "satz": "etwa 0,1 Millimeter: eine Zelle der Zwiebelhaut",
     "text": "Alle Lebewesen bestehen aus Zellen. Du mikroskopierst, zeichnest Zellen und findest heraus, woher eine Pflanze ihre Masse nimmt.",
     "frage": "Woher nimmt die Pflanze ihre Masse?", "frage_von": "biologie/klasse-7/zelle/fotosynthese-1/",
     "bild": ("bio-zwiebelzellen.webp", 1200, 900, "Längliche Zellen, die wie Mauersteine nebeneinander liegen. Die Zellwände sind dunkle Linien.",
              "Zellen der Zwiebelhaut im Lichtmikroskop, 40-fach vergrößert. Die dunklen Linien sind Zellwände.",
              "loganrickert", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/deed.de",
              "https://commons.wikimedia.org/wiki/File:Onion_Epidermis_Cells_W.M._40x_-_276.jpg")},
    {"nr": "3.5", "n": -5, "ding": "ein Pollenkorn", "satz": "etwa 0,03 Millimeter: ein Pollenkorn. Bakterien sind noch 10-mal kleiner.",
     "text": "Was macht krank, was schützt? Du vergleichst Erreger, prüfst Argumente zum Impfen und erklärst, was bei einer Allergie passiert.",
     "frage": "Was unterscheidet gesund von krank?", "frage_von": "biologie/klasse-9/gesundheit/gesund-oder-krank/",
     "bild": ("bio-pollenkorn.webp", 1000, 1000, "Eine Kugel mit vielen kurzen Stacheln, grau, im Elektronenmikroskop.",
              "Pollenkorn einer Strohblume im Rasterelektronenmikroskop. Das Bild ist 0,04 mm breit.",
              "Pavel.Somov", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/deed.de",
              "https://commons.wikimedia.org/wiki/File:Pollen_grain_of_Helichrysum.png")},
    {"nr": "3.7", "n": -9, "ding": "die DNA", "satz": "etwa 2 Millionstel Millimeter: so breit ist die DNA",
     "text": "Warum sehen Geschwister verschieden aus? Im Hundezuchtverein stellst du Hypothesen auf, wirfst Münzen als Modell und liest Stammbäume.",
     "frage": "Milch für alle?", "frage_von": "biologie/klasse-10/genetik/hundezuchtverein/laktose/",
     "bild": ("bio-welpen.webp", 800, 1067, "Mehrere neugeborene Welpen liegen dicht beieinander. Manche sind hell, manche dunkel, manche gefleckt.",
              "Neugeborene Welpen aus einem Wurf. Sie haben verschiedene Fellfarben.",
              "Wasir kasab", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/deed.de",
              "https://commons.wikimedia.org/wiki/File:Indian_pariah_dog_puppy_litter.jpg")},
]
STUNDE = ("Materialseite", "Interaktive Präsentation")
AUSPROBIEREN = ("Lernmodul", "Simulation", "Interaktive Übung")


def stunden_titel(p):
    t = p["title"]
    for weg in ("Die Zelle – ", "Gesundheit – Krankheit – ", "Der Hundezuchtverein – "):
        if t.startswith(weg):
            t = t[len(weg):]
    return titel(t)


def titel(t):
    """Gedankenstrich in Stundentiteln als Doppelpunkt (Hallmark 19). RLP-Titel bleiben wörtlich."""
    return t.replace(" – ", ": ")


def biologie():
    fach = "Biologie"
    sichtbar = [p for p in projekte if p["subject"] == fach]
    leiste = ['<li><a class="groesser" href="index.html#h-lineal">Größer: Geografie</a></li>']
    stufen = []
    for s in STUFEN:
        t = tf(fach, s["nr"])
        anker = "tf-" + s["nr"].replace(".", "-")
        leiste.append('<li><a href="#%s"><span class="exp num">%s m</span><span class="ding">%s, %s</span></a></li>'
                      % (anker, hoch(s["n"]), e(s["ding"]), e(t["kurz"])))
        alle = [p for p in sichtbar if p.get("themenfeld") == s["nr"]]
        std = sorted([p for p in alle if p["type"] in STUNDE], key=lambda p: (p.get("folge") is None, p.get("folge") or 0, p["title"]))
        aus = sorted([p for p in alle if p["type"] in AUSPROBIEREN], key=lambda p: (p.get("folge") or 0))
        suchsel = [p for p in alle if p["type"] == "Interaktives Suchsel"]

        def zeile(i, p):
            return ('<li><a href="%s%s"><span class="n">%d</span><span><span class="t">%s</span><span class="art">%s, %s%s</span></span></a></li>'
                    % (PORTAL, p["path"], i, e(stunden_titel(p)), e(p["type"].replace("Interaktive ", "")), e(p["grade"]),
                       ", " + e(p["dauer"]) if p.get("dauer") else ""))
        erste = "".join(zeile(i + 1, p) for i, p in enumerate(std[:6]))
        rest = "".join(zeile(i + 7, p) for i, p in enumerate(std[6:]))
        mehr = ('<details class="mehr"><summary>Alle %d Stunden zeigen</summary><ol class="stunden">%s</ol></details>' % (len(std), rest)) if rest else ""
        aus_html = ""
        if aus or suchsel:
            items = "".join('<li><a href="%s%s">%s<span class="art">%s</span></a></li>' % (
                PORTAL if p["path"] != "biologie/klasse-9/nervensystem/erregungsleitung/" else "",
                p["path"] if p["path"] != "biologie/klasse-9/nervensystem/erregungsleitung/" else "lernmodul.html",
                e(titel(p["title"])), e(p["type"].replace("Interaktive ", ""))) for p in aus)
            if suchsel:
                items += '<li><a href="%ssuchsel/">%d Suchsel zum Wiederholen<span class="art">Wörter finden</span></a></li>' % (PORTAL, len(suchsel))
            aus_html = '<div class="ausprobieren"><h3 class="liste-titel">Selbst ausprobieren</h3><ul>%s</ul></div>' % items
        b = s["bild"]
        frage_p = projekt(s["frage_von"])
        stufen.append("""<section class="stufe" id="%(anker)s" aria-labelledby="h-%(anker)s">
  <div class="stufe-kopf">
    <div>
      <p class="groesse"><span class="exp num">%(exp)s m</span><span class="satz">%(satz)s</span></p>
      <h2 id="h-%(anker)s">%(kurz)s</h2>
      <p class="rlp">Themenfeld %(nr)s: %(titel)s. Klasse %(kl)s, %(anz)d Materialien.</p>
      <p class="mass">%(text)s</p>
      <p class="leitfrage-quelle">Eine Stunde daraus:</p>
      <p class="leitfrage"><a href="%(p)s%(fpfad)s">%(frage)s</a></p>
    </div>
    <figure class="abb">
      <img src="bilder/%(bd)s" width="%(bw)d" height="%(bh)d" alt="%(alt)s" loading="lazy">
      <figcaption>%(cap)s<span class="quelle">Foto: %(urh)s, <a href="%(lurl)s">%(liz)s</a>, <a href="%(curl)s">Wikimedia Commons</a>, verkleinert</span></figcaption>
    </figure>
  </div>
  <div class="stufe-teile">
    <div><h3 class="liste-titel">Stunden in der Reihenfolge des Unterrichts</h3><ol class="stunden">%(erste)s</ol>%(mehr)s</div>
    %(aus)s
  </div>
</section>""" % {"anker": anker, "exp": hoch(s["n"]), "satz": e(s["satz"]), "kurz": e(t["kurz"]), "nr": s["nr"],
                 "titel": e(t["titel"]), "kl": t["klassen"], "anz": len(alle), "text": e(s["text"]), "frage": e(s["frage"]),
                 "p": PORTAL, "fpfad": frage_p["path"], "ftitel": e(stunden_titel(frage_p)), "bd": b[0], "bw": b[1], "bh": b[2],
                 "alt": e(b[3]), "cap": e(b[4]) + " ", "urh": e(b[5]), "liz": b[6], "lurl": b[7], "curl": b[8],
                 "erste": erste, "mehr": mehr, "aus": aus_html})
    flecken = []
    for t in felder[fach]:
        if t["nr"] in [s["nr"] for s in STUFEN]:
            continue
        n = anzahl(fach, t["nr"])
        flecken.append("<li><b>%s %s</b>, Klasse %s. %s</li>" % (
            t["nr"], e(t["titel"]), t["klassen"], "Bisher nur %d Suchsel." % n if n else "Noch kein Material."))
    stunden_gesamt = sum(1 for p in sichtbar if p["type"] in STUNDE)
    seite = kopf("Biologie: Lernportal (Entwurf 4)", "Biologie für Klasse 7 bis 10, geordnet nach Größe: vom Wald bis zur DNA.", "bio", "bio")
    seite += """<main id="inhalt" class="rahmen">
  <section class="fach-kopf" aria-labelledby="h-fach">
    <div>
      <h1 id="h-fach">Biologie</h1>
      <p class="lead">Vom Wald bis ins Erbgut: Jedes Themenfeld hat seine Größe.</p>
    </div>
    <p class="zahlen"><span><b class="num">%(std)d</b> Stunden</span><span><b class="num">%(alle)d</b> Materialien</span><span><b class="num">%(tf)d</b> von 8 Themenfeldern</span></p>
  </section>
  <div class="zoom">
    <nav class="leiste" aria-label="Maßstab: Sprung zu einer Größe"><ol>%(leiste)s</ol></nav>
    <div>
%(stufen)s
      <section class="flecken" aria-labelledby="h-flecken">
        <h2 id="h-flecken">Noch ohne Stunde</h2>
        <p class="mass neben" style="margin:0.75rem 0 1.25rem">Zu diesen Themenfeldern aus dem Rahmenlehrplan gibt es noch keine Stunde im Portal.</p>
        <ul>%(flecken)s</ul>
      </section>
    </div>
  </div>
</main>
""" % {"std": stunden_gesamt, "alle": len(sichtbar), "tf": len(STUFEN), "leiste": "".join(leiste),
       "stufen": "\n".join(stufen), "flecken": "".join(flecken)}
    seite += FUSS
    open(os.path.join(ENTWURF, "biologie.html"), "w", encoding="utf-8").write(seite)


if __name__ == "__main__":
    start(streifen())
    biologie()
    print("index.html, biologie.html und bilder/streifen.svg geschrieben.")
