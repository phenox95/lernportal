#!/usr/bin/env python3
"""Baut die Geografie-Seite von Entwurf 5 „Garden“ (geografie.html).

Klimastreifen aus GISTEMP (werkzeug/gistemp.csv), erfundene Insel aus hoehen.py
(nur beim Bauen wird matplotlib gebraucht), Themenfelder aus themenfelder.json.

    python3 entwuerfe/konzept-5-garden/werkzeug/bauen.py
    python3 entwuerfe/konzept-5-garden/werkzeug/geo.py
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
import hoehen  # noqa: E402
from bauen import e, felder, anzahl, symbol, PORTAL, FUSS, ENTWURF, HIER  # noqa: E402

bauen.NAV[2] = ("geografie.html", "Geografie", "geo")
bauen.NAV[1] = ("biologie.html", "Biologie", "bio")

# ---------------------------------------------------------------- Klimastreifen
werte = []
with open(os.path.join(HIER, "gistemp.csv"), encoding="utf-8") as f:
    for z in csv.DictReader(f):
        if z["Source"] == "GISTEMP":
            werte.append((int(z["Year"]), float(z["Mean"])))
werte.sort()
grenze = max(abs(w) for _, w in werte)
N_STUFEN = 16
breite = 1000.0 / len(werte)
rects = ""
for i, (jahr, w) in enumerate(werte):
    st = max(0, min(N_STUFEN - 1, int((w + grenze) / (2 * grenze) * N_STUFEN)))
    rects += '<rect class="s%d" x="%.3f" width="%.3f" height="100" data-j="%d" data-w="%.2f"/>' % (st, i * breite, breite + 0.4, jahr, w)
ERSTES, LETZTES = werte[0][0], werte[-1][0]
SKALA = ["#08306B", "#08519C", "#2171B5", "#4292C6", "#6BAED6", "#9ECAE1", "#C6DBEF", "#DEEBF7",
         "#FEE0D2", "#FCBBA1", "#FC9272", "#FB6A4A", "#EF3B2C", "#CB181D", "#A50F15", "#67000D"]

# ---------------------------------------------------------------- Insel
D = hoehen.bauen()
hoehen.relief(os.path.join(ENTWURF, "bilder", "insel-relief.webp"), os.path.join(ENTWURF, "garden.css"))
H = hoehen.H
ORTE = []
for buchst, name, x0, y0, ziel in [("A", "Hafen", 252, 128, 0.8), ("B", "Fischerdorf", 78, 70, 3.5),
                                   ("C", "Bauernhof", 150, 150, 12), ("D", "Berghütte", 118, 100, 120)]:
    x, y, h = hoehen.suche_ort(x0, y0, ziel)
    ORTE.append((buchst, name, x, H - y, h, y))
FARBEN = ["Bis 10 m", "10 bis 20 m", "20 bis 40 m", "40 bis 80 m", "80 bis 120 m", "120 bis 160 m", "Über 160 m"]


def zahl(h):
    return ("%.1f" % h).replace(".", ",")


baender = '<image href="bilder/insel-relief.webp" x="0" y="0" width="300" height="200" preserveAspectRatio="none"/>'
linien = "".join('<path class="hl%s" d="%s"/>' % (" z" if h % 50 == 0 else "", d) for h, d in D["linien"])
flut = "".join('<path class="flut" data-s="%d" d="%s"/>' % (s, d) for s, d, _ in D["flut"])
anteile = {s: a for s, _, a in D["flut"]}
# Beschriftung der Zählhöhenlinien (50, 100, 150 m) links vom großen Berg entlang y = 88
beschr = ""
def erster(punkte, hz):
    for x, y in punkte:
        if hoehen.hoehe(x, y) >= hz:
            return x, y
    return None
# jede Beschriftung auf einer eigenen Linie, damit sie sich nicht berühren
for hz, punkte, ank in ((50, [(x, 88) for x in range(0, 125)], "end"),
                        (100, [(125, y) for y in range(0, 90)], "middle"),
                        (150, [(x, 92) for x in range(200, 125, -1)], "start")):
    p = erster(punkte, hz)
    if p:
        beschr += '<text class="hz" x="%d" y="%d" style="text-anchor:%s">%d</text>' % (p[0] + (-3 if ank == "end" else 3 if ank == "start" else 0), H - p[1] - 1, ank, hz)
orte_svg = "".join('<circle class="ort" cx="%d" cy="%d" r="3.2"/><text class="ort-t" x="%d" y="%d">%s</text>' % (x, y, x + 6, y + 1, b)
                   for b, n, x, y, h, _ in ORTE)
orte_li = "".join('<li data-h="%s"><b>%s</b> %s: <span class="hoehe">%s m über dem Meer.</span> <span class="stand">Trocken.</span></li>'
                  % (h, b, e(n), zahl(h)) for b, n, x, y, h, _ in ORTE)
legende = "".join('<li><span class="sw h%d"></span>%s</li>' % (i, t) for i, t in enumerate(FARBEN))
profil = hoehen.D if False else D["profil"]
GRUND = 72.0
pts = " ".join("%d,%.1f" % (x, GRUND - 0.4 * h) for x, h in profil)
profil_d = "M0 %.0f L%s L%d %.0f Z" % (GRUND, pts.replace(" ", " L"), hoehen.B, GRUND)
GRENZEN = hoehen.STUFEN
schichten = ""
for i in range(7):
    unten = GRENZEN[i]
    oben = GRENZEN[i + 1] if i < 6 else 200
    y1 = GRUND - 0.4 * oben
    schichten += '<rect class="h%d" x="0" y="%.1f" width="300" height="%.1f"/>' % (i, y1, 0.4 * (oben - unten))
achse_p = "".join('<line class="p-tick" x1="0" y1="%.1f" x2="300" y2="%.1f"/><text class="p-tickt" x="24" y="%.1f">%d m</text>' % (GRUND - 0.4 * hh, GRUND - 0.4 * hh, GRUND - 0.4 * hh - 1.5, hh) for hh in (50, 100, 150))

THEMEN = ""
for t in felder["Geografie"]:
    n = anzahl("Geografie", t["nr"])
    ziel_href = "klimawandel.html" if t["nr"] == "3.6" else "%sgeografie/#tf-%s" % (PORTAL, t["nr"].replace(".", "-"))
    THEMEN += ('<li><a class="zeile" href="%s"><span class="zeile-kopf">%s<span><span class="zeile-titel">%s</span>'
               '<span class="zeile-text">Klasse %s</span></span></span><span class="zeile-info">%s</span></a></li>'
               % (ziel_href, symbol(t["icon"]), e(t["titel"].replace(" – ", ": ")), e(t["klassen"]),
                  ("%d Material%s" % (n, "" if n == 1 else "ien")) if n else "Noch keine Materialien"))
ANZ = sum(1 for p in bauen.projekte if p["subject"] == "Geografie")
B_ORT = next(o for o in ORTE if o[0] == "B")
loesung_b = "Dorf B liegt bei %s m über dem Meer. Es wird überflutet, sobald der Meeresspiegel um 5 m steigt, bei 2 m noch nicht." % zahl(B_ORT[4])

SEITE = bauen.kopf("Geografie: Lernportal (Entwurf 5)", "Geografie, Klasse 7 bis 10: Klimastreifen zum Aufbauen, eine Höhenlinien-Karte mit steigendem Meeresspiegel und alle Themenfelder.", "geo")
SEITE += """<main id="inhalt" class="fach-geo">
<section class="fach-hero" aria-labelledby="h-geo">
  <div class="rahmen fach-hero-innen">
    <div class="fach-hero-text">
      <h1 id="h-geo">Geografie</h1>
      <p class="lead">Von Karten und Klima bis zu Migration und Ressourcen. @@ANZ@@ Materialien für Klasse&nbsp;7 bis&nbsp;10.</p>
    </div>
    <figure class="fach-hero-bild">
      <img src="bilder/start-aletsch.webp" alt="Blick aus einem Lärchenwald auf den Aletschgletscher in den Schweizer Alpen." width="1280" height="819">
      <figcaption>Aletschgletscher, Schweiz. Foto: JoachimKohler-HB, <a href="https://commons.wikimedia.org/wiki/File:Aletschgletscher,_Aletschwald_und_Wannenh%C3%B6rner_(2017).jpg" rel="noopener">Wikimedia Commons</a>, CC BY-SA 4.0, verkleinert.</figcaption>
    </figure>
  </div>
</section>

<section class="abschnitt rahmen" aria-labelledby="h-klima">
  <div class="abschnitt-kopf">
    <h2 id="h-klima">Wie warm wurde die Erde seit @@ERSTES@@?</h2>
    <p class="mass">Jeder Streifen ist ein Jahr. Spiele die Jahre ab oder ziehe den Regler.</p>
  </div>
  <div class="klima" id="klima">
    <div class="klima-bild">
      <svg class="klima-svg" id="klima-svg" viewBox="0 0 1000 100" preserveAspectRatio="none" role="img" aria-label="@@JAHRE@@ senkrechte Streifen, ein Streifen je Jahr. Links überwiegt Blau, ab etwa 1980 wird es immer roter. Die letzten Streifen sind dunkelrot.">@@RECTS@@</svg>
      <span class="klima-marke" id="klima-marke" hidden></span>
    </div>
    <div class="achse"><span>@@ERSTES@@</span><span>1950</span><span>@@LETZTES@@</span></div>
    <div class="klima-regler" id="klima-regler" hidden>
      <label for="klima-jahr"><b>Bis Jahr</b> <span id="klima-wert" class="neben"></span></label>
      <input id="klima-jahr" type="range" min="@@ERSTES@@" max="@@LETZTES@@" step="1" value="@@LETZTES@@">
      <div class="steuerung"><button class="knopf voll" type="button" id="klima-spiel">Abspielen</button></div>
    </div>
    <p class="klein neben klima-quelle"><span class="legende-farbe kalt" aria-hidden="true"></span>kühler als im Mittel 1951 bis 1980, <span class="legende-farbe warm" aria-hidden="true"></span>wärmer. Daten: NASA GISS, GISTEMP v4, gemeinfrei, über github.com/datasets/global-temp (CC BY 4.0). Farbskala nach Ed Hawkins, eigene Darstellung.</p>
  </div>
  <div class="aufgabe">
    <p><b>Aufgabe</b> <span class="niveau" title="Niveau: Regel">●●○</span></p>
    <p><b>Beschreibe</b> die Entwicklung der Streifen von @@ERSTES@@ bis heute. Nenne das Jahr, ab dem fast alle Streifen rot sind.</p>
    <details class="loesung"><summary>Lösung zeigen</summary>
      <p>Bis etwa 1930 sind die meisten Streifen blau, die Erde war kühler als im Mittel 1951 bis 1980. Danach wechseln die Farben. Ab etwa 1980 werden die Streifen immer häufiger und immer dunkler rot. Seit etwa 2000 sind fast alle Streifen rot.</p>
    </details>
  </div>
</section>

<section class="band" aria-labelledby="h-insel">
  <div class="rahmen">
    <div class="abschnitt-kopf">
      <h2 id="h-insel">Was passiert, wenn das Meer steigt?</h2>
      <p class="mass">Die Insel ist erfunden. Lies die Höhenlinien und stelle den Meeresspiegel ein.</p>
    </div>
    <div class="insel" id="insel">
      <figure class="karte">
        <svg id="insel-svg" viewBox="0 0 300 200" width="300" height="200" role="img" aria-labelledby="insel-titel">
          <title id="insel-titel">Karte einer erfundenen Insel mit Höhenlinien alle 10 m. Zwei Berge, ringsum flaches Land. Vier Orte A bis D.</title>
          <defs>
            <pattern id="flutmuster" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect class="flut-grund" width="5" height="5"/><line class="flut-strich" x1="0" y1="0" x2="0" y2="5"/></pattern>
          </defs>
          <rect class="meer" width="300" height="200"/>
          @@BAENDER@@
          <g class="flutgruppe">@@FLUT@@</g>
          @@LINIEN@@
          <path class="kueste" d="@@KUESTE@@"/>
          @@BESCHR@@
          <line class="schnitt" x1="0" y1="@@YPROFIL@@" x2="300" y2="@@YPROFIL@@"/>
          <text class="ab" x="4" y="@@YPROFIL_T@@">A</text><text class="ab" x="289" y="@@YPROFIL_T@@">B</text>
          @@ORTE@@
          <g class="massstab"><line x1="12" y1="190" x2="112" y2="190"/><line x1="12" y1="187" x2="12" y2="193"/><line x1="112" y1="187" x2="112" y2="193"/><text x="62" y="183">1 km</text></g>
        </svg>
        <figcaption class="klein neben">Erfundene Insel, Höhenlinien alle 10 m, dicke Linien alle 50 m. Schnitt von A nach B unten. Karte: eigene Darstellung nach einer Formel, kein echtes Gelände.</figcaption>
      </figure>
      <div class="insel-rechts">
        <div class="pegel" id="pegel" hidden>
          <label for="pegel-regler"><b>Meeresspiegel steigt um</b> <span id="pegel-wert" class="neben"></span></label>
          <input id="pegel-regler" type="range" min="0" max="5" step="1" value="0">
          <p class="klein neben" id="pegel-anteil"></p>
        </div>
        <ul class="orte" id="orte" aria-live="polite">@@ORTE_LI@@</ul>
        <ul class="legende-karte klein">@@LEGENDE@@<li><span class="sw meerprobe"></span>Meer</li><li><span class="sw flutprobe"></span>überflutet</li></ul>
      </div>
    </div>
    <figure class="profil">
      <svg id="profil-svg" viewBox="0 0 300 76" width="300" height="76" role="img" aria-label="Geländeschnitt von A nach B. Links flaches Land, in der Mitte ein hoher Berg, rechts ein zweiter kleinerer Berg.">
        <rect class="meer" width="300" height="76"/>
        <clipPath id="profil-clip"><path d="@@PROFIL@@"/></clipPath>
        <g clip-path="url(#profil-clip)">@@SCHICHTEN@@</g>
        @@ACHSE_P@@
        <path class="profil-land" d="@@PROFIL@@"/>
        <rect id="profil-wasser" class="profil-wasser" x="0" y="72" width="300" height="0"/>
        <text class="ab" x="4" y="9">A</text><text class="ab" x="289" y="9">B</text>
        <line id="profil-linie" class="profil-linie" x1="0" y1="72" x2="300" y2="72"/>
      </svg>
      <figcaption class="klein neben">Schnitt von A nach B, Höhe 4-fach überhöht gezeichnet. Die Linie zeigt den Meeresspiegel.</figcaption>
    </figure>
    <div class="aufgabe">
      <p><b>Aufgabe</b> <span class="niveau" title="Niveau: Regel">●●○</span></p>
      <p><b>Ermittle</b>, bei welchem Meeresspiegel Dorf B überflutet wird. <b>Begründe</b> mit seiner Höhe über dem Meer.</p>
      <details class="loesung"><summary>Lösung zeigen</summary><p>@@LOESUNG@@</p></details>
    </div>
  </div>
</section>

@@ERDE@@
<section class="abschnitt rahmen ohne-linie" aria-labelledby="h-themen">
  <div class="abschnitt-kopf">
    <h2 id="h-themen">Alle Themenfelder</h2>
    <p class="mass">Nach dem Rahmenlehrplan Berlin-Brandenburg. Der Link zu Klimawandel führt auf die Beispiel-Themenseite, die anderen ins echte Portal.</p>
  </div>
  <ul class="zeilen themen">@@THEMEN@@</ul>
</section>
</main>
<script src="geo-daten.js" defer></script>
<script src="geo.js" defer></script>
"""

SCHALEN = [
    ("1", "Erdkruste", "fest", "5 bis 70 km dick", "Unter Ozeanen dünn, unter Gebirgen dick. Auf ihr leben wir."),
    ("2", "Oberer Mantel", "fest, in Teilen zähflüssig", "bis 660 km Tiefe", "Auf einer zähen Schicht gleiten die Erdplatten. Hier entsteht Magma."),
    ("3", "Unterer Mantel", "fest", "bis 2.900 km Tiefe", "Heißes Gestein steigt sehr langsam auf und sinkt wieder ab, wenige Zentimeter im Jahr."),
    ("4", "Äußerer Kern", "flüssig", "bis 5.100 km Tiefe", "Flüssiges Eisen und Nickel. Es erzeugt das Magnetfeld der Erde."),
    ("5", "Innerer Kern", "fest", "bis 6.371 km Tiefe", "Etwa so heiß wie die Oberfläche der Sonne. Der hohe Druck hält ihn fest."),
]
FILMPOS = [(13.2, 50.0), (40.0, 50.0), (65.5, 50.0), (85.7, 50.0), (96.8, 50.0)]
NRPOS = [(80, 10), (80, 23), (80, 36), (80, 49), (80, 62)]   # Zahlen in einer Spalte rechts neben der Erde
ZIEL = [(52, 10.3), (52, 12.6), (52, 21), (52, 35.5), (52, 46.5)]   # Punkt in der Schicht, auf den die Linie zeigt
ERDE = ('<section class="abschnitt rahmen" aria-labelledby="h-erde"><div class="abschnitt-kopf"><h2 id="h-erde">Reise zum Erdmittelpunkt</h2>'
        '<p class="mass">Schau zu, wie die Erde sich öffnet und in ihre Schalen zerfällt. Am Ende bohrst du selbst in die Tiefe.</p></div>'
        '<figure class="erd-film"><div class="erd-film-bild" id="erd-film-bild">'
        '<video id="erd-video" muted playsinline preload="metadata" controls poster="bilder/erde-film-start.webp" width="960" height="540" '
        'aria-label="Film ohne Ton: Die Erde dreht sich herein. Ein Achtel ist herausgeschnitten. Kruste, oberer Mantel, unterer Mantel, äußerer Kern und innerer Kern gleiten auseinander, liegen kurz nebeneinander und setzen sich wieder zusammen.">'
        '<source src="bilder/erde-film.webm" type="video/webm"><source src="bilder/erde-film.mp4" type="video/mp4"></video>'
        + "".join('<span class="erd-film-nr%s" style="left:%s%%;top:%s%%" aria-hidden="true"><b>%s</b>%s</span>' % (" rechts" if x > 90 else "", x, y + dy, n, t) for (x, y), dy, (n, t, *_) in zip(FILMPOS, (30, 30, 30, 30, 38), SCHALEN))
        + '<div class="erd-stapel" id="erd-stapel">'
        + "".join('<img class="erd-hell" data-schicht="%d" src="bilder/erde-%d.webp" width="960" height="540" loading="lazy" alt="">' % (i, i) for i in range(6))
        + '<span class="erd-bohrung" id="erd-bohrung" aria-hidden="true"></span><span class="erd-kopf" id="erd-kopf" aria-hidden="true"></span>'
        + '<svg class="erd-linien" viewBox="0 0 960 540" aria-hidden="true">'
        + "".join('<line x1="%s" y1="%s" x2="%s" y2="%s"/><circle cx="%s" cy="%s" r="4"/>' % (zx * 9.6, zy * 5.4, nx * 9.6 - 16, ny * 5.4, zx * 9.6, zy * 5.4) for (zx, zy), (nx, ny) in zip(ZIEL, NRPOS))
        + '</svg>'
        + "".join('<button type="button" class="mikro-nr" data-schicht="%s" style="left:%s%%;top:%s%%" aria-label="Zu Schicht %s: %s">%s</button><span class="erd-name" style="left:%s%%;top:%s%%" aria-hidden="true">%s</span>' % (n, NRPOS[i][0], NRPOS[i][1], n, t, n, NRPOS[i][0], NRPOS[i][1], t) for i, (n, t, *_) in enumerate(SCHALEN))
        + '</div></div>'
        '<div class="erd-film-steuer" id="erd-film-steuer" hidden><button type="button" class="knopf voll" id="erd-abspielen">Abspielen</button>'
        '<div class="regler"><label for="erd-film-zeit"><b>Selbst zerlegen</b></label><input type="range" id="erd-film-zeit" min="0" max="1000" step="1" value="0"></div></div>'
        '<figcaption class="bildzeile">Eigener Film, mit Blender gerendert, ohne Ton. Erdoberfläche: NASA Blue Marble (gemeinfrei). Gestein und Glut sind nachgebildet. Die Größen der Schalen stimmen zueinander, nur die Kruste ist dicker.</figcaption></figure>'
        '<div class="erd-raster"><div><h3 class="erd-unter">Bohre selbst</h3>'
        '<div class="regler erd-regler"><label for="erd-tiefe"><b>Tiefe</b></label><input type="range" id="erd-tiefe" min="0" max="6371" step="1" value="0">'
        '<p class="erd-anzeige" id="erd-anzeige" aria-live="polite"><span class="erd-km">0 km</span></p>'
        '<div class="erd-thermo" id="erd-thermo-feld" hidden><span class="erd-t-rohr"><span class="erd-t-fuell" id="erd-thermo"></span></span>'
        '<span class="erd-t-skala klein neben"><span>15 °C</span><span>6.000 °C</span></span><span class="klein neben">Schätzwerte, keine Messwerte.</span></div></div>'
        '<div class="aufgabe"><p><b>Aufgabe</b> <span class="niveau" title="Niveau: Mindest">●○○</span></p>'
        '<p><b>Ermittle</b> mit dem Regler, in welcher Tiefe das Erdinnere flüssig wird.</p>'
        '<details class="loesung"><summary>Lösung zeigen</summary><p>Ab etwa 2.900 km Tiefe. Dort beginnt der äußere Kern aus flüssigem Eisen und Nickel.</p></details></div>'
        '<div class="aufgabe"><p><b>Aufgabe</b> <span class="niveau" title="Niveau: Erweiterung">●●●</span></p>'
        '<p><b>Erkläre</b>, warum der innere Kern fest ist, obwohl er heißer ist als der flüssige äußere Kern.</p>'
        '<details class="loesung"><summary>Lösung zeigen</summary><p>Im inneren Kern ist der Druck viel höher. Der hohe Druck presst das Eisen so stark zusammen, dass es trotz der Hitze nicht schmilzt. Im äußeren Kern ist der Druck kleiner, dort ist das Eisen flüssig.</p></details></div></div>'
        '<ol class="f-fragen erd-liste">' + "".join('<li data-schicht="%s"><span class="f-nr">%s</span><div><h3>%s</h3><p class="klein neben"><b>%s</b>, %s</p><p>%s</p></div></li>' % ((x[0],) + x) for x in SCHALEN) + '</ol>'
        '</div></section><script src="erde.js" defer></script>')
for k, v in {"ANZ": str(ANZ), "ERSTES": str(ERSTES), "LETZTES": str(LETZTES), "JAHRE": str(len(werte)), "RECTS": rects,
             "BAENDER": baender, "SCHICHTEN": schichten, "ACHSE_P": achse_p, "FLUT": flut, "LINIEN": linien, "KUESTE": D["kueste"], "BESCHR": beschr,
             "YPROFIL": str(H - 88), "YPROFIL_T": str(H - 88 - 3), "ORTE": orte_svg, "ORTE_LI": orte_li, "LEGENDE": legende,
             "PROFIL": profil_d, "LOESUNG": loesung_b, "THEMEN": THEMEN, "ERDE": ERDE}.items():
    SEITE = SEITE.replace("@@%s@@" % k, v)
SEITE += FUSS
open(os.path.join(ENTWURF, "geografie.html"), "w", encoding="utf-8").write(SEITE)
# Farben und Anteile für das Skript (Daten, keine Farben)
import json  # noqa: E402
open(os.path.join(ENTWURF, "geo-daten.js"), "w", encoding="utf-8").write(
    "/* erzeugt von werkzeug/geo.py */\nwindow.GEO = " + json.dumps({"pegel": hoehen.PEGEL, "anteil": {str(k): v for k, v in anteile.items()}}) + ";\n")
print("geografie.html geschrieben (%d KB)." % (len(SEITE) // 1024), "Orte:", [(o[0], o[4]) for o in ORTE])
