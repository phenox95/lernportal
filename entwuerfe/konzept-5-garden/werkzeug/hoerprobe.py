"""Hörprobe Vorlesen: Gerätestimme und vorab erzeugte Piper-Stimmen nebeneinander (Entwurf 5 Garden)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import bauen  # noqa: E402
from bauen import FUSS, e  # noqa: E402

HIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STIMMEN = [
    ("geraet", "Stimme des Geräts", "Klingt auf jedem Gerät anders. Braucht keine Datei."),
    ("de-thorsten-high", "Thorsten, hohe Qualität", "Piper, frei (CC0). Etwa 6 KB pro Sekunde."),
    ("de-thorsten-medium", "Thorsten, mittlere Qualität", "Piper, frei (CC0). Gleiche Dateigröße, kleineres Modell beim Bauen."),
    ("de-kerstin-low", "Kerstin, einfache Qualität", "Piper, frei (CC0). Frauenstimme, aber nur in einfacher Qualität."),
]

daten = json.load(open(os.path.join(HIER, "bilder/vorlesen/probe-de-thorsten-high.json")))
text = daten["text"]

knoepfe = "".join(
    '<li class="hp-stimme"><button type="button" class="knopf hp-knopf" data-stimme="%s" aria-pressed="false">%s</button>'
    '<span class="klein neben">%s</span></li>' % (k, e(t), e(b)) for k, t, b in STIMMEN)

inhalt = """<main id="inhalt">
<div class="rahmen">
  <p class="klein neben"><a href="labor.html">Labor</a>, Hörprobe</p>
  <h1 class="titel-seite">Welche Stimme liest vor?</h1>
  <p class="lead mass">Derselbe Text, vier Stimmen. Höre sie an und achte darauf, ob die Markierung mit der Stimme mitläuft.</p>
  <ol class="hp-liste">%s</ol>
  <div class="hp-text" id="hp-text" aria-live="off">%s</div>
  <p class="klein neben mass">Die Piper-Dateien wurden vorab erzeugt, auf dem Rechner, der die Seite baut. Beim Abspielen wird nichts gesendet. Die Wortmarken sind geschätzt: Die Länge jedes Satzes ist genau, die Wörter darin werden nach ihrer Lautzahl verteilt.</p>
</div>
</main>
<script src="hoerprobe.js"></script>
""" % (knoepfe, " ".join('<span class="gv-w">%s</span>' % e(w) for w in text.split()))

html = bauen.kopf("Hörprobe Vorlesen, Entwurf 5 Garden", "Vier Stimmen zum Vorlesen im Vergleich.", "labor") + inhalt + FUSS
open(os.path.join(HIER, "hoerprobe-vorlesen.html"), "w").write(html)
print("hoerprobe-vorlesen.html geschrieben")
