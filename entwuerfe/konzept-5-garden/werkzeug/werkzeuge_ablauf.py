#!/usr/bin/env python3
"""Dritte Runde der Labor-Nachbauten im Garden-Stil (21.12.): Sensor- und Kamera-Werkzeuge und Ablauf-Werkzeuge.

Weg wie werkzeug/uebungen.py: Inhalt und Skripte der Laborseiten aus origin/main bleiben, wie sie sind.
Das Skript nimmt den Inhalt von <main> (ohne Zurück-Link und Überschrift), setzt ihn in den Garden-Rahmen
(Kopf, Seitentitel, Fußzeile aus bauen.py) und begrenzt das CSS der Seite (labor.css und <style>) auf .lab-portal.
Die Garden-Haut (Farben, Schrift, eckige Formen) steht in labor-haut.css und setzt die Labor-Variablen
(--dk, --g, --mint, --y, --ink, --grey, --bg) auf die Garden-Farben. Keine Dunkelfassung (Garden hat keine).

Sensoren:  farbmesser, hoerbereich (Bio), kompass, schatten, seismograph (Geo)
Ablauf:    rueckkanal, papierkarten, planspiel, zaehlbogen, mystery

    python3 entwuerfe/konzept-5-garden/werkzeug/werkzeuge_ablauf.py
Danach labor.py und seiten.py ausführen (Labor-Seite, Lehrkraft-Bereich), zuletzt verlinken.py.
Ausgabe: werkzeug-<name>.html, portal/jsQR.js (aus assets/js/vendor, Apache 2.0)."""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import ENTWURF, REPO, PORTAL, FUSS, e  # noqa: E402

# name: (Fach-Kürzel für die Farbe, Pfadzeile, Vorspann, Seite im Menü)
WERKZEUGE = {
    "farbmesser": ("bio", '<a href="biologie.html">Biologie</a>, Werkzeug mit Kamera, Erkenntnisse gewinnen',
                   "Rotkohlsaft wird in Zitrone rot und in Natron grün. Aber wie rot genau? Die Kamera misst den Farbton als Zahl.", "bio"),
    "hoerbereich": ("bio", '<a href="biologie.html">Biologie</a>, Werkzeug mit Ton, Sinnesorgane',
                    "Hörst du einen Ton mit 15 000 Hertz? Viele Erwachsene hören ihn nicht mehr. Teste, wo deine Grenze liegt.", "bio"),
    "kompass": ("geo", '<a href="geografie.html">Geografie</a>, Werkzeug mit Sensor, Sich orientieren',
                "Dein Handy weiß, wo Norden ist. Prüfe, ob es recht hat, und finde die Richtung zu Orten in deiner Schule.", "geo"),
    "schatten": ("geo", '<a href="geografie.html">Geografie</a>, Werkzeug mit Messung, Erde und Sonne',
                 "Um 12 Uhr im Juni ist dein Schatten kurz, im Dezember lang. Wie lang genau? Rechne nach und miss auf dem Schulhof.", "geo"),
    "seismograph": ("geo", '<a href="geografie.html">Geografie</a>, Werkzeug mit Sensor, Risikoräume',
                    "Ein Handy hat einen Sensor für Erschütterungen. Damit wird es zum Seismografen. Klopf auf den Tisch und sieh die Kurve.", "geo"),
    "rueckkanal": ("bio", '<a href="lehrkraft.html">Für Lehrkräfte</a>, Ablauf-Werkzeug, Ergebnisse sammeln',
                   "Gruppen schicken ihr Ergebnis als QR-Code. Die Lehrkraft scannt, alle Ergebnisse stehen gesammelt am Board.", "lehrkraft"),
    "papierkarten": ("bio", '<a href="lehrkraft.html">Für Lehrkräfte</a>, Ablauf-Werkzeug, Abstimmen',
                     "Alle stimmen gleichzeitig ab, mit einer Papierkarte. Die Kamera zählt A, B, C und D. Ohne Handys für die Klasse.", "lehrkraft"),
    "planspiel": ("geo", '<a href="lehrkraft.html">Für Lehrkräfte</a>, Ablauf-Werkzeug, Urteilen',
                  "Sechs Delegationen verhandeln ein Klimaziel. Die Seite gibt Rollen, Uhr und Abstimmung vor.", "lehrkraft"),
    "zaehlbogen": ("bio", '<a href="biologie.html">Biologie</a>, Ablauf-Werkzeug, Daten erheben',
                   "Jede Gruppe zählt, was in ihrem Gebiet lebt. Die Klasse sieht die Summe aller Gruppen.", "bio"),
    "mystery": ("bio", '<a href="biologie.html">Biologie</a>, Ablauf-Werkzeug, Zusammenhänge erklären',
                "Zwei Beete, gleiche Tomaten, aber nur in einem wachsen sie gut. Ordne die Karten so, dass eine Erklärung entsteht.", "bio"),
    # vierte Runde (21.12. vormittags): Modelle, Daten, Karten
    "energiebilanz": ("geo", '<a href="geografie.html">Geografie</a>, Modell, Klimawandel',
                      "Die Sonne schickt Energie, die Erde gibt Wärme ab. Was passiert mit der Temperatur, wenn mehr Eis da ist oder mehr CO₂?", "geo"),
    "klimaszenarien": ("geo", '<a href="geografie.html">Geografie</a>, Modell, Klimawandel',
                       "Weniger Kohle, mehr Bäume, weniger Fleisch: Was senkt die Erwärmung am stärksten? Probiere es mit Reglern aus.", "geo"),
    "meeresspiegel": ("geo", '<a href="geografie.html">Geografie</a>, Modell, Klimawandel und Risikoräume',
                      "Wie viele Häuser stehen unter Wasser, wenn das Meer 1 Meter steigt? Das hängt von der Küste ab.", "geo"),
    "meeresspiegel-karte": ("geo", '<a href="geografie.html">Geografie</a>, Karte, Klimawandel und Risikoräume',
                            "Stell den Meeresspiegel höher und sieh auf echten Höhendaten, welche Küsten und Städte unter Wasser liegen.", "geo"),
    "wirkungsgefuege": ("geo", '<a href="geografie.html">Geografie</a>, Werkzeug, Systeme erschließen',
                        "Was hängt womit zusammen? Lege Kästen an, zieh Pfeile und finde Kreisläufe, die sich selbst verstärken.", "geo"),
    "phet-selektion": ("bio", '<a href="biologie.html">Biologie</a>, Simulation, Evolution',
                       "Weiße Kaninchen im Schnee, braune in der Wüste. Warum ändert sich eine Population? Probiere es in der Simulation aus.", "bio"),
    "laenderquiz": ("geo", '<a href="geografie.html">Geografie</a>, Quiz, Sich orientieren',
                    "Wo liegt Polen, wo Syrien, wo Ghana? Finde die Länder auf der Karte.", "geo"),
    "strom": ("geo", '<a href="geografie.html">Geografie</a>, Daten, Ressourcen und Energie',
              "Woher kommt unser Strom um 3 Uhr nachts? Und woher mittags? Echte Zahlen aus Deutschland, Stunde für Stunde.", "geo"),
    "warming": ("geo", '<a href="geografie.html">Geografie</a>, Werkzeug, Darstellen',
                "Ein Streifen pro Jahr, blau für kalt, rot für warm. Mach aus Zahlen ein Bild und prüfe, wie die Farben wirken.", "geo"),
    "streuplot": ("geo", '<a href="geografie.html">Geografie</a>, Daten, Analysieren',
                  "Jeder Punkt ist ein Land. Haben reiche Länder mehr CO₂ pro Kopf? Lies das Diagramm selbst.", "geo"),
    "vergleich": ("geo", '<a href="geografie.html">Geografie</a>, Baustein, Bilder vergleichen',
                  "Zwei Bilder vom gleichen Ort, ein Regler dazwischen. Was hat sich verändert?", "geo"),
}
ABLAUF = {"rueckkanal", "papierkarten", "planspiel", "zaehlbogen", "mystery"}
SENSOR = {"farbmesser", "hoerbereich", "kompass", "schatten", "seismograph"}


def git(name):
    return subprocess.check_output(["git", "-C", REPO, "show", "origin/main:" + name]).decode("utf-8")


def css_begrenzen(css):
    """Jeden Selektor auf .lab-portal begrenzen. :root, html, body, main werden zu .lab-portal.
    @media/@supports bleiben, @keyframes und @font-face bleiben unberührt, Dunkelfassung fällt weg."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    aus, i, stapel = [], 0, []  # stapel: Art der offenen Blöcke ("at", "kf", "regel")
    while i < len(css):
        j = css.find("{", i)
        k = css.find("}", i)
        if k != -1 and (j == -1 or k < j):
            aus.append(css[i:k + 1])
            if stapel:
                stapel.pop()
            i = k + 1
            continue
        if j == -1:
            aus.append(css[i:])
            break
        vor = css[i:j]
        kopf = vor.strip()
        if kopf.startswith("@"):
            if "prefers-color-scheme" in kopf:
                # ganzen Block überspringen
                tiefe, m = 1, j + 1
                while tiefe and m < len(css):
                    tiefe += {"{": 1, "}": -1}.get(css[m], 0)
                    m += 1
                i = m
                continue
            stapel.append("kf" if "keyframes" in kopf or "font-face" in kopf else "at")
            aus.append(vor + "{")
        elif stapel and stapel[-1] == "kf":
            stapel.append("regel")
            aus.append(vor + "{")
        else:
            teile = []
            for t in kopf.split(","):
                t = t.strip()
                t = re.sub(r"^(:root|html|body|main)\b", ".lab-portal", t)
                if not t.startswith(".lab-portal"):
                    t = ".lab-portal " + t
                teile.append(t)
            stapel.append("regel")
            aus.append(",".join(teile) + "{")
        i = j + 1
    return "".join(aus)


def baue(name):
    fach, ort, lead, menue = WERKZEUGE[name]
    roh = git("labor/%s/index.html" % name)
    titel = re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", roh, re.S).group(1)).strip()
    kopfteil = re.search(r"(?s)<head>(.*?)</head>", roh).group(1)
    stile = [css_begrenzen(s) for s in re.findall(r"(?s)<style>(.*?)</style>", kopfteil)]
    rumpf = re.search(r"(?s)<main>(.*)</main>", roh).group(1)
    rumpf = re.sub(r'<a class="zurueck[^"]*" href="\.\./">[^<]*</a>\s*', "", rumpf, count=1)
    rumpf = re.sub(r"(?s)<h1[^>]*>.*?</h1>\s*", "", rumpf, count=1)
    # Skripte des Portals: qrcode.js liegt im Entwurf, jsQR in portal/
    rumpf = rumpf.replace('src="../../assets/js/qrcode.js"', 'src="qrcode.js"')
    rumpf = rumpf.replace('src="../../assets/js/vendor/jsQR.js"', 'src="portal/jsQR.js"')
    # weitere Bausteine aus assets/js kommen nach portal/ (Inhalt unverändert)
    for js in set(re.findall(r'src="\.\./\.\./assets/js/([a-z0-9-]+\.js)"', rumpf)):
        open(os.path.join(ENTWURF, "portal", js), "w", encoding="utf-8").write(git("assets/js/" + js))
        rumpf = rumpf.replace('src="../../assets/js/%s"' % js, 'src="portal/%s"' % js)
    # Verweise zwischen Laborseiten -> Garden-Seiten
    rumpf = re.sub(r'href="\.\./([a-z-]+)/"', lambda m: 'href="werkzeug-%s.html"' % m.group(1) if m.group(1) in WERKZEUGE else m.group(0), rumpf)
    rumpf = re.sub(r"'\.\./([a-z-]+)/#'", lambda m: "'werkzeug-%s.html#'" % m.group(1) if m.group(1) in WERKZEUGE else m.group(0), rumpf)
    # Daten (../../daten/…) bleiben: Der Entwurf liegt wie labor/<name>/ zwei Ebenen unter der Wurzel des Repos.
    rest = [r for r in re.findall(r'(?:src|href)="(\.\./[^"]*)"', rumpf) if not r.startswith("../../daten/")]
    if rest:
        raise SystemExit("%s: Pfad ins Portal nicht umgebogen: %s" % (name, rest))
    druck = "papierkarten" == name

    seite = bauen.kopf(titel + " (Entwurf 5)", re.sub(r"<[^>]+>", "", lead), menue)
    seite = seite.replace("</head>", '<style>\n%s\n%s\n</style>\n<link rel="stylesheet" href="labor-haut.css">\n</head>'
                          % (LABOR_CSS, "\n".join(stile)), 1)
    seite += """
<main id="inhalt" class="lab-w%s" data-werkzeug="%s">
<section class="titel rahmen%s" aria-labelledby="h-wz">
  <p class="klein neben">%s</p>
  <div class="titel-text"><div><h1 id="h-wz">%s</h1><p class="lead" style="margin-top:1.25rem">%s</p></div>%s</div>
</section>
<div class="lab-rahmen rahmen"><div class="lab-portal" data-fach="%s">
%s
</div></div>
<p class="rahmen klein neben lab-herkunft">Inhalt und Technik aus dem Labor im Portal: <a href="%slabor/%s/">%s (Original)</a>.</p>
</main>
""" % (" lab-druck" if druck else "", name, "", ort, e(titel), lead, (SO_SENSOR % (GERAET[name], "" if name in ("hoerbereich", "schatten") else " Am besten geht es auf einem Handy oder Tablet.")) if name in SENSOR else (SO_ABLAUF if name in ABLAUF else SO_MODELL), fach, rumpf.strip(),
       PORTAL, name, e(titel))
    seite += FUSS
    open(os.path.join(ENTWURF, "werkzeug-%s.html" % name), "w", encoding="utf-8").write(seite)
    return titel


GERAET = {"farbmesser": "Das Werkzeug fragt erst nach dem Antippen nach der Kamera. Es speichert kein Bild.",
          "hoerbereich": "Das Werkzeug spielt nur Töne über den Lautsprecher. Stelle das Gerät vorher leise.",
          "kompass": "Das Werkzeug fragt erst nach dem Antippen nach dem Lagesensor. Es speichert nichts.",
          "schatten": "Die Seite rechnet nur. Messen musst du selbst, mit einem Stab und einem Maßband.",
          "seismograph": "Das Werkzeug fragt erst nach dem Antippen nach dem Bewegungssensor. Es speichert nichts."}
SO_SENSOR = ('<aside class="lm-g-legende" aria-labelledby="h-so"><p><b id="h-so">So arbeitest du</b></p>'
             '<p class="klein">%s Nichts geht ins Internet.%s</p></aside>')
SO_ABLAUF = ('<aside class="lm-g-legende" aria-labelledby="h-so"><p><b id="h-so">So arbeitet ihr</b></p>'
             '<p class="klein">Keine Konten, keine Namen. Ergebnisse stecken nur im QR-Code oder bleiben auf dem Gerät der Lehrkraft. '
             'Die Kamera startet erst nach Antippen und speichert kein Bild.</p></aside>')

SO_MODELL = ('<aside class="lm-g-legende" aria-labelledby="h-so"><p><b id="h-so">So arbeitest du</b></p>'
             '<p class="klein">Lies zuerst die Aufgabe im Kasten. Vermute, dann probiere aus. Die Seite rechnet nur auf deinem Gerät und speichert nichts.</p></aside>')

LABOR_CSS = "/* labor/labor.css aus dem Portal, auf .lab-portal begrenzt */\n" + css_begrenzen(git("labor/labor.css"))


def main():
    os.makedirs(os.path.join(ENTWURF, "portal"), exist_ok=True)
    open(os.path.join(ENTWURF, "portal", "jsQR.js"), "w", encoding="utf-8").write(git("assets/js/vendor/jsQR.js"))
    for name in WERKZEUGE:
        print("werkzeug-%s.html  %s" % (name, baue(name)))


if __name__ == "__main__":
    main()
