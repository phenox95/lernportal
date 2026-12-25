"""Gemeinsame Bausteine der Reihe Stoffwechsel des Menschen (Bio 7) für die Präsentationen im Garden-Stil.
Fotos liegen in ../bilder/, Nachweis in bilder.json. Übungen: assets/garden/praes-ueben.js."""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 4, "tools"))
from praes_garden import Bilder, seite  # noqa: E402
from praes_uebung import DICHT, SATZ, silben  # noqa: E402

ORDNER = "biologie/klasse-7/stoffwechsel/"
PHASE = "Biologie, Klasse 7, Stoffwechsel"
FOTOS = Bilder("../../bilder", os.path.join(HIER, "bilder.json"))


def nachweis(*namen):
    def eins(n):
        if " " in n:
            return n
        t = FOTOS.nachweis(n)
        return t.replace("Foto:", "Zeichnung:", 1) if n == "magen-schnitt" else t
    return '<p class="pr-nachweis ge-fest">%s</p>' % " · ".join(dict.fromkeys(eins(n) for n in namen))


# Beschriftung des Magens: Text, Lage des Textes, Ankerart, Linie von, Linie bis (Maße des Bildes 1440 × 942)
TEILE = (("Speiseröhre", 560, 70, "middle", (690, 62), (838, 122)),
         ("Dünndarm", 150, 130, "middle", (150, 148), (150, 262)),
         ("Magenausgang", 20, 640, "start", (150, 600), (222, 438)),
         ("Muskelschicht", 1470, 330, "start", (1462, 322), (1408, 322)),
         ("Falten", 1470, 720, "start", (1462, 712), (1180, 740)))


def magen(pfad="../../bilder/magen-schnitt.webp", farbe="currentColor", groesse=44):
    """Aufgeschnittener Magen (Gray’s Anatomy, 1918) mit deutscher Beschriftung"""
    return ('<svg class="sw-magen" viewBox="0 0 1780 950" role="img" aria-label="Aufgeschnittener Magen. Oben kommt die Speiseröhre an, links geht es durch den Magenausgang in den Dünndarm. Die Wand besteht aus Muskeln, innen liegen Falten.">'
            '<image href="%s" x="0" y="0" width="1440" height="942"/>' % pfad +
            "".join('<path d="M%d %dL%d %d" stroke="%s" stroke-width="4" fill="none"/><circle cx="%d" cy="%d" r="8" fill="%s"/><text x="%d" y="%d" text-anchor="%s" font-size="%d" font-weight="700" fill="%s">%s</text>'
                    % (a + b + (farbe,) + b + (farbe, x, y, art, groesse, farbe, t)) for t, x, y, art, a, b in TEILE) + '</svg>')


STIL = "<style>\n" + DICHT + SATZ + """.sw-magen { display: block; width: 100%; height: auto; }

.pr-titelfolie h1 { font-size: 72px; }
.sw-gross .pr-auftrag { font-size: 27px; margin-bottom: 16px; }
.sw-gross .pr-hilfe { margin-bottom: 16px; font-size: 22px; line-height: 1.45; }
"""


def zeige(ordner, titel, beschreibung, folien, spiel, stil=""):
    seite(ORDNER + ordner, titel, beschreibung, [silben(f) for f in folien], "praes-b7-sw-" + ordner, fach="bio", stil=STIL + stil + "</style>\n", ueben=True, spiel=spiel)
