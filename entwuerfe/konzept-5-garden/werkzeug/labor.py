#!/usr/bin/env python3
"""Baut die nachgebauten Labor-Werkzeuge und die kleine Labor-Seite im Garden-Stil.
Vorlage: labor/ im echten Portal (Stand origin/main).
Felix' Entscheidung 18.12.: Labor aufteilen. Schülerwerkzeuge kommen auf die Fachseiten,
Ablauf-Werkzeuge später in den Lehrkraft-Bereich, das Labor bleibt eine kleine Testseite.
Erste vier Nachbauten: Reaktionstest, Räuber und Beute (Bio), Klimadiagramm, Karte ohne Karte (Geo).

    python3 entwuerfe/konzept-5-garden/werkzeug/labor.py
Schreibt werkzeug-*.html, labor.html, daten/erdbeben.json und ergänzt biologie.html/geografie.html.
"""
import html
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import FUSS, ENTWURF, REPO, PORTAL, e  # noqa: E402


def git(name):
    return subprocess.check_output(["git", "-C", REPO, "show", "origin/main:" + name]).decode("utf-8")


def niveau(n):
    return '<span class="lm-g-niveau" title="Niveau %s">%s</span>' % (("Mindest", "Regel", "Erweiterung")[n - 1], "●" * n + "○" * (3 - n))


def aufgabe(nr, n, auftrag, rest=""):
    return ('<section class="lm-g-aufgabe" aria-labelledby="a%d"><p class="lm-g-kopf"><b id="a%d">Aufgabe %d</b>%s</p><p class="lm-g-auftrag">%s</p>%s</section>'
            % (nr, nr, nr, niveau(n), auftrag, rest))


def bausteine(*s):
    return '<div class="lm-g-hilfe"><p class="lm-g-hilfe-titel">Satzbausteine</p><ul>' + "".join("<li>%s</li>" % e(x) for x in s) + "</ul></div>"


def schreib(id_, nr, zeilen=4):
    return ('<label class="vh" for="%s">Schreibraum für Aufgabe %d</label><textarea class="lm-g-schreib" id="%s" rows="%d" data-merken></textarea>'
            % (id_, nr, id_, zeilen))


def seite(datei, titel, beschreibung, ort, lead, inhalt, fach, schluessel):
    s = bauen.kopf(titel, beschreibung, fach) + """
<main id="inhalt" class="wz-g" data-werkzeug="%s">
<section class="titel rahmen" aria-labelledby="h-wz">
  <p class="klein neben">%s</p>
  <div class="titel-text">
    <div><h1 id="h-wz">%s</h1><p class="lead" style="margin-top:1.25rem">%s</p></div>
    <aside class="lm-g-legende" aria-labelledby="h-so"><p><b id="h-so">So arbeitest du</b></p>
      <p class="klein">Jede Aufgabe hat ein Niveau: ●○○ Mindest, ●●○ Regel, ●●● Erweiterung. Du darfst dir alle Texte vorlesen lassen. Deine Eingaben bleiben auf diesem Gerät.</p></aside>
  </div>
</section>
%s
</main>
<script src="werkzeuge.js" defer></script>
""" % (schluessel, ort, e(titel), e(lead), inhalt) + FUSS
    open(os.path.join(ENTWURF, datei), "w", encoding="utf-8").write(s)


# 1 Reaktionstest (Vorlage labor/reaktion/)
REAKTION = """
<section class="abschnitt rahmen" aria-labelledby="h-test">
  <h2 class="vh" id="h-test">Reaktionstest</h2>
  <div class="wz-g-raster">
  <div>
  """ + aufgabe(1, 1, '<b>Vermute</b>, wie viele Millisekunden du brauchst, bis du tippst. 1 Sekunde sind 1000 Millisekunden (ms).',
                '<p class="wz-g-eingabe"><label for="rt-vermutung">Meine Vermutung:</label> <input id="rt-vermutung" class="wz-g-zahl" type="number" inputmode="numeric" min="50" max="3000" step="10" data-merken> ms</p>') + """
  """ + aufgabe(2, 1, '<b>Miss</b> zehn Versuche. Warte, bis im Feld JETZT steht. Dann tippe so schnell du kannst.',
                '<button type="button" class="wz-g-feld" id="rt-feld">Tippe hier, um zu starten</button>'
                '<p class="lm-g-rm" id="rt-status" aria-live="polite">Zu früh getippt? Dann zählt der Versuch nicht.</p>') + """
  </div>
  <div>
    <figure class="wz-g-bild" aria-labelledby="rt-cap">
      <svg id="rt-diagramm" viewBox="0 0 420 240" role="img" aria-labelledby="rt-cap"></svg>
      <figcaption id="rt-cap" class="klein">Deine Versuche in Millisekunden. Je kürzer der Balken, desto schneller warst du.
        <span class="wz-g-leg"><span class="wz-g-l gruen"></span>Mittelwert</span> <span class="wz-g-leg"><span class="wz-g-l rot-strich"></span>Vermutung</span></figcaption>
    </figure>
    <dl class="wz-g-werte"><div><dt>Mittelwert</dt><dd id="rt-mw">noch offen</dd></div><div><dt>Median</dt><dd id="rt-md">noch offen</dd></div><div><dt>Schnellster</dt><dd id="rt-mn">noch offen</dd></div></dl>
    <div class="lm-g-leiste wz-g-leiste"><button type="button" class="knopf" id="rt-neu">Neu beginnen</button><button type="button" class="knopf" id="rt-kopieren">Werte kopieren</button></div>
  </div>
  </div>
  <div class="wz-g-aufgaben">
  """ + aufgabe(3, 2, '<b>Vergleiche</b> deinen Mittelwert mit deiner Vermutung und mit deinem ersten Versuch.',
                bausteine("Mein Mittelwert ist … ms. Ich hatte … ms vermutet.", "Der erste Versuch war schneller / langsamer, weil …") + schreib("rt-s3", 3)) + """
  """ + aufgabe(4, 3, '<b>Beurteile</b>, ob das Gerät nur deine Reaktion misst. Denke an den Bildschirm und an das Tippen.',
                bausteine("Das Gerät misst auch …, denn …", "Deshalb ist meine echte Reaktionszeit eher …") + schreib("rt-s4", 4)) + """
  </div>
  <p class="klein neben">Nachgebaut aus dem Labor im Portal: <a href=\"""" + PORTAL + """labor/reaktion/">Reaktionstest (Original)</a>.</p>
</section>
"""
seite("werkzeug-reaktion.html", "Wie schnell reagierst du?", "Reaktionstest: vermuten, zehnmal messen, Mittelwert und Median vergleichen.",
      '<a href="biologie.html">Biologie</a>, Klasse 9, Werkzeug zum Thema Nervensystem',
      "Ein Signal läuft vom Auge über das Gehirn bis in den Finger. Wie lange dauert das? Miss es selbst.",
      REAKTION, "biologie", "reaktion")

# 2 Räuber und Beute (Vorlage labor/raeuber-beute/)
RB = """
<section class="abschnitt rahmen" aria-labelledby="h-rb">
  <h2 class="vh" id="h-rb">Räuber und Beute</h2>
  <div class="wz-g-raster breit-links">
  <div>
  """ + aufgabe(1, 1, '<b>Vermute</b>, was mit der Zahl der Füchse passiert, wenn es plötzlich sehr viele Hasen gibt. Schreibe deine Vermutung auf, bevor du startest.',
                schreib("rb-s1", 1, 3)) + """
    <figure class="wz-g-bild" aria-labelledby="rb-cap">
      <svg id="rb-diagramm" viewBox="0 0 640 300" role="img" aria-labelledby="rb-cap"></svg>
      <figcaption id="rb-cap" class="klein">Anzahl der Tiere über die Zeit, im Modell. <span class="wz-g-leg"><span class="wz-g-l gruen"></span>Hasen (Beute)</span> <span class="wz-g-leg"><span class="wz-g-l rot-strich"></span>Füchse (Räuber)</span></figcaption>
    </figure>
    <div class="lm-g-leiste wz-g-leiste"><button type="button" class="knopf voll" id="rb-start">Start</button><button type="button" class="knopf" id="rb-zurueck">Zurücksetzen</button></div>
  </div>
  <div class="wz-g-regler">
    <p class="wz-g-regler-titel"><b>Regler</b></p>
    <label for="rb-a">Hasen vermehren sich <output id="rb-a-w"></output></label><input id="rb-a" type="range" min="0.3" max="1.2" step="0.05" value="0.7">
    <label for="rb-f">Füchse fangen Hasen <output id="rb-f-w"></output></label><input id="rb-f" type="range" min="0.2" max="1.5" step="0.05" value="0.8">
    <label for="rb-s">Füchse sterben <output id="rb-s-w"></output></label><input id="rb-s" type="range" min="0.2" max="1.2" step="0.05" value="0.6">
    <p class="klein neben">Die Regler zeigen, wie stark etwas ist: wenig, mittel oder viel.</p>
  </div>
  </div>
  <div class="wz-g-aufgaben">
  """ + aufgabe(2, 2, '<b>Vergleiche</b> die Kurven mit deiner Vermutung. <b>Erkläre</b> danach, warum die Kurve der Füchse immer etwas später steigt als die Kurve der Hasen.',
                bausteine("Ich hatte vermutet, dass … Im Modell …", "Die Füchse werden erst später mehr, weil …") + schreib("rb-s2", 2)) + """
  """ + aufgabe(3, 2, '<b>Beschreibe</b>, was passiert, wenn du einen Regler veränderst. Wähle einen Regler und probiere zwei Werte aus.',
                bausteine("Wenn die Füchse mehr Hasen fangen, dann …", "Die Kurven werden höher / flacher / schneller.") + schreib("rb-s3", 3)) + """
  """ + aufgabe(4, 3, '<b>Beurteile</b>, wo das Modell anders ist als die Natur. Denke an Futter für die Hasen, an Krankheiten und an andere Tiere.',
                bausteine("Im Modell gibt es kein/keine …", "In der Natur kommt noch dazu, dass …") + schreib("rb-s4", 4)) + """
  </div>
  <p class="klein neben">Modell: vereinfachtes Räuber-Beute-Modell nach Lotka und Volterra. Die Zahlen sind Modellwerte, keine Zählung echter Tiere. Nachgebaut aus dem Labor im Portal: <a href=\"""" + PORTAL + """labor/raeuber-beute/">Räuber und Beute (Original)</a>.</p>
</section>
"""
seite("werkzeug-raeuber-beute.html", "Hasen und Füchse", "Räuber und Beute: erst vermuten, dann im Modell simulieren und das Modell beurteilen.",
      '<a href="biologie.html">Biologie</a>, Klasse 7 und 8, Werkzeug zum Thema Ökosysteme',
      "Gibt es viele Hasen, finden Füchse viel Futter. Was passiert dann mit beiden? Erst vermuten, dann im Modell nachsehen.",
      RB, "biologie", "raeuber-beute")

# 3 Klimadiagramm (Vorlage labor/klimadiagramm/)
MONATE = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]
zeilen = "".join('<tr><th scope="row">%s</th>%s</tr>' % (lab, "".join(
    '<td><input class="wz-g-kd" type="text" inputmode="decimal" data-k="%s" data-i="%d" aria-label="%s %s"></td>' % (k, i, name, m)
    for i, m in enumerate(MONATE))) for k, lab, name in (("t", "°C", "Temperatur"), ("n", "mm", "Niederschlag")))
KD = """
<section class="abschnitt rahmen" aria-labelledby="h-kd">
  <h2 class="vh" id="h-kd">Klimadiagramm</h2>
  <div class="wz-g-kd-kopf">
    <p class="wz-g-eingabe"><label for="kd-ort">Ort:</label> <input id="kd-ort" class="wz-g-text" type="text" maxlength="30"></p>
    <div class="lm-g-leiste wz-g-leiste"><button type="button" class="knopf" id="kd-berlin">Berlin laden</button><button type="button" class="knopf" id="kd-leer">Leeres Raster</button></div>
  </div>
  <div class="lm-g-scroll"><table class="wz-g-tabelle"><thead><tr><th scope="col"><span class="vh">Wert</span></th>""" + "".join('<th scope="col">%s</th>' % m for m in MONATE) + """</tr></thead><tbody>""" + zeilen + """</tbody></table></div>
  <figure class="wz-g-bild wz-g-kd-bild" aria-labelledby="kd-cap">
    <svg id="kd-diagramm" viewBox="0 0 760 420" role="img" aria-labelledby="kd-cap"></svg>
    <figcaption id="kd-cap" class="klein"><span class="wz-g-leg"><span class="wz-g-l warm"></span>Temperatur in °C (Linie, linke Achse)</span> <span class="wz-g-leg"><span class="wz-g-l kalt"></span>Niederschlag in mm (Säulen, rechte Achse)</span> Regel: 10 °C entsprechen 20 mm.</figcaption>
  </figure>
  <p class="klein neben" id="kd-hinweis">Die Werte für Berlin sind gerundete Beispielwerte, keine amtlichen Messwerte. Echte Werte findest du im Atlas oder beim Deutschen Wetterdienst.</p>
  <div class="wz-g-aufgaben">
  """ + aufgabe(1, 1, '<b>Beschreibe</b> das Klimadiagramm von Berlin. Nenne den wärmsten und den kältesten Monat und den Monat mit dem meisten Niederschlag.',
                bausteine("Der wärmste Monat ist …, der kälteste Monat ist …", "Es fällt am meisten Niederschlag im …") + schreib("kd-s1", 1) +
                '<div class="lm-g-leiste"><button type="button" class="knopf" id="kd-kennwerte" aria-expanded="false" aria-controls="kd-ausw">Kennwerte prüfen</button></div><p class="lm-g-rm" id="kd-ausw" aria-live="polite" hidden></p>') + """
  """ + aufgabe(2, 2, '<b>Vergleiche</b> Berlin mit einem zweiten Ort. Trage dazu mit „Leeres Raster“ die Werte aus deinem Atlas ein.',
                bausteine("Im Vergleich zu Berlin ist es in … wärmer / kälter, weil …", "In … fällt mehr / weniger Niederschlag.") + schreib("kd-s2", 2)) + """
  """ + aufgabe(3, 3, '<b>Ordne</b> den zweiten Ort einer Klimazone zu. <b>Begründe</b> deine Zuordnung mit zwei Werten aus dem Diagramm.',
                schreib("kd-s3", 3)) + """
  </div>
  <p class="klein neben">Nachgebaut aus dem Labor im Portal: <a href=\"""" + PORTAL + """labor/klimadiagramm/">Klimadiagramm (Original)</a>.</p>
</section>
"""
seite("werkzeug-klimadiagramm.html", "Klimadiagramm zeichnen", "Zwölf Monatswerte eintragen, das Klimadiagramm entsteht, dann beschreiben und vergleichen.",
      '<a href="geografie.html">Geografie</a>, Werkzeug zum Thema Klima',
      "Trage Temperatur und Niederschlag für zwölf Monate ein. Das Diagramm zeichnet sich selbst. Dann liest du es wie ein Profi.",
      KD, "geografie", "klimadiagramm")

# 4 Karte ohne Karte (Vorlage labor/erdbeben/), Daten aus daten/ im Portal
beben = json.loads(git("daten/erdbeben.json"))
welt = json.loads(git("daten/weltkarte.json"))
platten = json.loads(git("daten/plattengrenzen.json"))
W, H = 720, 360


def px(lon, lat):
    return "%.1f %.1f" % ((lon + 180) / 360 * W, (90 - lat) / 180 * H)


land = "".join("M" + "L".join(px(*p) for p in r) + "Z" for r in welt["ringe"])
pl = []
for li in platten["linien"]:
    teil = "M" + px(*li[0])
    for a, b in zip(li, li[1:]):
        teil += ("M" if abs(b[0] - a[0]) > 180 else "L") + px(*b)
    pl.append(teil)
os.makedirs(os.path.join(ENTWURF, "daten"), exist_ok=True)
json.dump({"quelle": beben["quelle"], "abruf": beben["abruf"], "beben": beben["beben"]},
          open(os.path.join(ENTWURF, "daten", "erdbeben.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
abruf = ".".join(reversed(beben["abruf"].split("-")))
EB = """
<section class="abschnitt rahmen" aria-labelledby="h-eb">
  <h2 class="vh" id="h-eb">Erdbebenkarte</h2>
  <div class="wz-g-eb-steuer">
    <div class="wz-g-stufen" role="group" aria-label="Was die Karte zeigt">
      <button type="button" class="su-g-fknopf" data-st="0" aria-pressed="true">1 Nur Punkte</button>
      <button type="button" class="su-g-fknopf" data-st="1" aria-pressed="false">2 Mit Küsten</button>
      <button type="button" class="su-g-fknopf" data-st="2" aria-pressed="false">3 Mit Plattengrenzen</button></div>
    <p class="wz-g-eingabe"><label for="eb-mag">Mindeststärke: <output id="eb-mag-w">4,5</output></label> <input id="eb-mag" type="range" min="4.5" max="7" step="0.1" value="4.5"></p>
    <button type="button" class="su-g-fknopf" id="eb-tiefe" aria-pressed="false">Tiefe zeigen</button>
  </div>
  <figure class="wz-g-karte" aria-labelledby="eb-cap">
    <svg id="eb-karte" viewBox="0 0 720 360" role="img" aria-labelledby="eb-cap">
      <rect class="eb-meer" width="720" height="360"/>
      <path class="eb-land" d=\"""" + land + """\"/>
      <path class="eb-platten" d=\"""" + "".join(pl) + """\"/>
      <g id="eb-punkte"></g>
    </svg>
    <figcaption id="eb-cap" class="klein"><span id="eb-zahl"></span> Jeder Punkt ist ein Erdbeben der Stärke 4,5 oder mehr, in 30 Tagen bis zum """ + abruf + """. Größere Punkte bedeuten stärkere Beben.
      <span class="wz-g-tiefe-leg" id="eb-leg" hidden><span class="wz-g-leg"><span class="wz-g-p flach"></span>flach, bis 70 km</span> <span class="wz-g-leg"><span class="wz-g-p mittel"></span>mittel, 70 bis 300 km</span> <span class="wz-g-leg"><span class="wz-g-p tief"></span>tief, über 300 km</span></span></figcaption>
  </figure>
  <p class="lm-g-rm" id="eb-info" aria-live="polite">Tippe einen Punkt an. Dann siehst du Stärke, Tiefe und Datum.</p>
  <div class="wz-g-aufgaben">
  """ + aufgabe(1, 1, '<b>Beschreibe</b>, wo die Punkte liegen. Schau nur auf die Punkte (Stufe 1). Schreibe danach eine Frage auf, die dir dazu einfällt.',
                bausteine("Die Punkte liegen vor allem …", "Fast keine Punkte gibt es …", "Ich frage mich, warum …") + schreib("eb-s1", 1, 3) +
                '<p class="wz-g-eingabe"><label for="eb-frage"><b>Unsere Frage für heute</b></label></p><textarea class="lm-g-schreib" id="eb-frage" rows="2" data-merken></textarea>') + """
  """ + aufgabe(2, 2, '<b>Vergleiche</b> die Lage der Punkte mit den Plattengrenzen (Stufe 3). Was fällt dir auf?',
                bausteine("Die meisten Erdbeben liegen …", "Wo keine Plattengrenze ist, …") + schreib("eb-s2", 2)) + """
  """ + aufgabe(3, 3, '<b>Erkläre</b> mit „Tiefe zeigen“, warum es an manchen Küsten auch sehr tiefe Erdbeben gibt. Nutze die Wörter Platte und abtauchen.',
                schreib("eb-s3", 3)) + """
  </div>
  <p class="klein neben">Erdbeben: U.S. Geological Survey, gemeinfrei, Abruf """ + abruf + """. Küsten: Natural Earth, gemeinfrei. Plattengrenzen: Peter Bird (2003), aufbereitet von fraxen/tectonicplates, Open Data Commons Attribution License 1.0.
    Nachgebaut aus dem Labor im Portal: <a href=\"""" + PORTAL + """labor/erdbeben/">Karte ohne Karte (Original)</a>.</p>
</section>
"""
seite("werkzeug-erdbebenkarte.html", "Wo bebt die Erde?", "Erdbebenpunkte als Impuls: erst nur Punkte, dann Küsten, dann Plattengrenzen.",
      '<a href="geografie.html">Geografie</a>, Klasse 7, Werkzeug zum Thema Risikoräume',
      "Auf dieser Karte siehst du zuerst nur Punkte. Jeder Punkt ist ein Erdbeben aus den letzten 30 Tagen. Was fällt dir auf?",
      EB, "geografie", "erdbeben")

# Kleine Labor-Seite: was nachgebaut ist und wohin der Rest zieht
quelle = git("labor/index.html")
EINTRAEGE = {}
for href, titel, text, tags in re.findall(r'<li><a href="([^"]+)">(.*?)</a><p>(.*?)</p>((?:<span class="tag">.*?</span>)*)</li>', quelle):
    k = href.strip("/").split("/")[-1] if not href.startswith("..") else "referentenansicht"
    EINTRAEGE[k] = (html.unescape(titel), PORTAL + "labor/" + href if not href.startswith("..") else PORTAL + href[3:])
NACHGEBAUT = [("reaktion", "werkzeug-reaktion.html", "Biologie"), ("raeuber-beute", "werkzeug-raeuber-beute.html", "Biologie"),
              ("klimadiagramm", "werkzeug-klimadiagramm.html", "Geografie"), ("erdbeben", "werkzeug-erdbebenkarte.html", "Geografie")]
ZIELE = [
    ("Kommt auf die Fachseiten", ["hoerbereich", "seismograph", "farbmesser", "mikroskop", "kompass", "massstab", "schatten", "kreuzung", "energiebilanz",
                                  "klimaszenarien", "meeresspiegel", "wirkungsgefuege", "mystery", "phet-selektion", "laenderquiz", "weltzeit",
                                  "meeresspiegel-karte", "strom", "warming", "streuplot", "zaehlbogen", "vergleich"]),
    ("Kommt auf alle Seiten", ["vorlesen", "lesedarstellung", "hilfen", "begriffe-sprachen", "karteikasten", "quellenblatt"]),
    ("Kommt in den Lehrkraft-Bereich", ["donow", "rueckkanal", "papierkarten", "planspiel", "referentenansicht"]),
]
alle = [k for k, _, _ in NACHGEBAUT] + [k for _, ks in ZIELE for k in ks]
fehlt = sorted(set(EINTRAEGE) - set(alle))
if fehlt or len(alle) != len(set(alle)) or set(alle) - set(EINTRAEGE):
    raise SystemExit("Zuordnung prüfen: %s %s" % (fehlt, sorted(set(alle) - set(EINTRAEGE))))
neu = "".join('<li><a class="lab-g-karte" href="%s"><span class="lab-g-titel">%s</span><span class="lab-g-tags">%s, im neuen Stil</span></a></li>'
              % (d, e(EINTRAEGE[k][0]), f) for k, d, f in NACHGEBAUT)
rest = "".join('<div class="lab-g-ziel"><h3>%s</h3><ul class="lab-g-kurz">%s</ul></div>'
               % (e(z), "".join('<li><a href="%s">%s</a></li>' % (e(EINTRAEGE[k][1]), e(EINTRAEGE[k][0])) for k in ks)) for z, ks in ZIELE)
LAB = bauen.kopf("Labor", "Neue Werkzeuge im Test. Was fertig ist, zieht auf die Fachseiten.", "labor") + """
<main id="inhalt" class="lab-g">
<section class="titel rahmen" aria-labelledby="h-lab">
  <div class="titel-text">
    <div><h1 id="h-lab">Labor</h1>
      <p class="lead" style="margin-top:1.25rem">Hier testen wir neue Werkzeuge. Was gut funktioniert, zieht auf die Seiten für Biologie und Geografie.</p></div>
  </div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-neu">
  <div class="abschnitt-kopf"><h2 id="h-neu">Schon im neuen Stil</h2><p class="mass">Diese vier Werkzeuge stehen auch auf den Fachseiten.</p></div>
  <ul class="lab-g-liste">""" + neu + """</ul>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-rest">
  <div class="abschnitt-kopf"><h2 id="h-rest">Noch im alten Labor</h2><p class="mass">""" + str(len(alle) - len(NACHGEBAUT)) + """ Werkzeuge. Die Links führen ins echte Portal.</p></div>
  <div class="lab-g-ziele">""" + rest + """</div>
</section>
</main>
""" + FUSS
open(os.path.join(ENTWURF, "labor.html"), "w", encoding="utf-8").write(LAB)

# Fachseiten: Abschnitt „Ausprobieren“ vor </main> einsetzen (ein alter Abschnitt wird ersetzt)
WZ = (("werkzeug-reaktion.html", "Wie schnell reagierst du?", "Reaktionszeit zehnmal messen, Mittelwert und Median vergleichen.", "Biologie"),
      ("werkzeug-raeuber-beute.html", "Hasen und Füchse", "Erst vermuten, dann im Modell nachsehen, wie Räuber und Beute sich verändern.", "Biologie"),
      ("werkzeug-klimadiagramm.html", "Klimadiagramm zeichnen", "Monatswerte eintragen, das Diagramm entsteht, dann beschreiben und vergleichen.", "Geografie"),
      ("werkzeug-erdbebenkarte.html", "Wo bebt die Erde?", "Erdbeben der letzten 30 Tage als Punkte. Erst nur Punkte, dann Küsten und Platten.", "Geografie"))
for datei, fach in (("biologie.html", "Biologie"), ("geografie.html", "Geografie")):
    karten = "".join('<li><a class="lab-g-karte" href="%s"><span class="lab-g-titel">%s</span><span class="lab-g-text">%s</span></a></li>'
                     % (d, e(t), e(x)) for d, t, x, f in WZ if f == fach)
    block = ('<!-- ausprobieren -->\n<section class="abschnitt rahmen" aria-labelledby="h-aus"><div class="abschnitt-kopf"><h2 id="h-aus">Ausprobieren</h2>'
             '<p class="mass">Werkzeuge zum Messen, Simulieren und Zeichnen. Sie laufen auch an der Tafel. <a href="labor.html">Mehr im Labor</a></p></div>'
             '<ul class="lab-g-liste">%s</ul></section>\n<!-- /ausprobieren -->\n' % karten)
    p = os.path.join(ENTWURF, datei)
    t = open(p, encoding="utf-8").read()
    t = re.sub(r"<!-- ausprobieren -->.*?<!-- /ausprobieren -->\n", "", t, flags=re.S)
    j = t.rindex("</main>")
    t = t[:j] + block + t[j:]
    open(p, "w", encoding="utf-8").write(t)
print("4 Werkzeuge, labor.html und Fachseiten geschrieben. %d Erdbeben." % len(beben["beben"]))
