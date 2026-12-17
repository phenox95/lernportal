#!/usr/bin/env python3
"""Testseite erdschnitt.html: 3D-Erdschnitt, gerendert mit Blender (werkzeug/blender/erdschnitt.py).
Rendern (nur beim Bauen nötig, pip install bpy in einem venv):
    python erdschnitt.py -- 96 1200   (Samples, Kantenlänge) -> /tmp/b3d/erde.png, danach als WebP nach bilder/
    python3 entwuerfe/konzept-5-garden/werkzeug/erdschnitt.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import FUSS, ENTWURF  # noqa: E402

bauen.NAV[1] = ("biologie.html", "Biologie", "bio")
bauen.NAV[2] = ("geografie.html", "Geografie", "geo")
SCHICHTEN = [
    ("1", "Erdkruste", "fest", "5 bis 70 km dick", "Unter Ozeanen dünn, unter Gebirgen dick. Auf ihr leben wir."),
    ("2", "Erdmantel", "fest, aber zäh wie Knete", "bis 2.900 km Tiefe", "Das Gestein fließt sehr langsam, wenige Zentimeter im Jahr."),
    ("3", "Äußerer Kern", "flüssig", "bis 5.100 km Tiefe", "Flüssiges Eisen und Nickel. Es erzeugt das Magnetfeld der Erde."),
    ("4", "Innerer Kern", "fest", "bis 6.371 km Tiefe", "Etwa so heiß wie die Oberfläche der Sonne. Der hohe Druck hält ihn fest."),
]
POS = {"1": (18.8, 57.5), "2": (32, 33), "3": (40, 45), "4": (49.5, 49.5)}
marken = "".join('<span class="mikro-nr" style="left:%s%%;top:%s%%">%s</span>' % (POS[n][0], POS[n][1], n) for n, *_ in SCHICHTEN)
liste = "".join('<li><span class="f-nr">%s</span><div><h3>%s</h3><p class="klein neben"><b>%s</b>, %s</p><p>%s</p></div></li>' % s for s in SCHICHTEN)

SEITE = bauen.kopf("Test 3D: Schalenbau der Erde (Entwurf 5)", "Test: 3D-Erdschnitt aus Blender mit nummerierten Schichten.", "geo")
SEITE += """<main id="inhalt" class="fach-geo">
<section class="titel rahmen" aria-labelledby="h-e">
  <div class="titel-text"><div><p class="pfad klein">Geografie, Test 3D</p><h1 id="h-e">Der Schalenbau der Erde</h1>
  <p class="lead" style="margin-top:1.25rem">Wie ein Pfirsich: dünne Haut, dickes Fruchtfleisch, harter Kern.</p></div>
  <p class="neben mass">Testbild aus Blender. Die Zahlen im Bild gehören zur Liste daneben.</p></div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-s">
  <div class="erd-raster">
    <figure class="mikro erd-bild">
      <div class="mikro-bild"><img src="bilder/erdschnitt.webp" width="1200" height="1200" alt="Die Erde als Kugel, aus der ein Achtel herausgeschnitten ist. Im Schnitt sieht man eine dünne graue Kruste, einen dicken dunkelroten Mantel, einen orangen äußeren Kern und einen hellgelben inneren Kern in der Mitte."> """ + marken + """</div>
      <figcaption class="bildzeile">Eigenes Bild, mit Blender gerendert. Die Kruste ist dicker gezeichnet, als sie ist. Maßstabsgetreu wäre sie dünner als eine Linie.</figcaption>
    </figure>
    <div><h2 id="h-s">Vier Schalen</h2><ol class="f-fragen erd-liste">""" + liste + """</ol></div>
  </div>
</section>
</main>
"""
SEITE += FUSS
open(os.path.join(ENTWURF, "erdschnitt.html"), "w", encoding="utf-8").write(SEITE)
print("erdschnitt.html geschrieben.")
