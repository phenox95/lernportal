"""Gemeinsame Bausteine der Reihe Evolution (Bio 10) für die Präsentationen im Garden-Stil.
Fotos liegen in ../bilder/, Nachweis in bilder.json. Übungen: assets/garden/praes-ueben.js."""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 4, "tools"))
from praes_garden import Bilder, seite  # noqa: E402
from praes_uebung import DICHT, SATZ, silben  # noqa: E402

ORDNER = "biologie/klasse-10/evolution/"
PHASE = "Biologie, Klasse 10, Evolution"
FOTOS = Bilder("../../bilder", os.path.join(HIER, "bilder.json"))


def nachweis(*namen):
    return '<p class="pr-nachweis ge-fest">%s</p>' % " · ".join(dict.fromkeys(n if " " in n else FOTOS.nachweis(n) for n in namen))


def hundert(voll, name):
    """100 Punkte, davon voll ausgefüllt. Ausgefüllt und leer unterscheiden sich auch ohne Farbe."""
    p = "".join('<circle cx="%d" cy="%d" r="8.5" class="%s"/>' % (12 + i % 10 * 24, 12 + i // 10 * 24, "ev-voll" if i < voll else "ev-leer") for i in range(100))
    return '<svg class="ev-hundert" viewBox="0 0 240 240" role="img" aria-label="%s">%s</svg>' % (name, p)


STIL = "<style>\n" + DICHT + SATZ + """.ev-hundert { display: block; width: 100%; max-width: 270px; height: auto; }
.ev-voll { fill: currentColor; stroke: currentColor; stroke-width: 2; }
.ev-leer { fill: none; stroke: currentColor; stroke-width: 2; opacity: .55; }
"""


def zeige(ordner, titel, beschreibung, folien, spiel, stil=""):
    seite(ORDNER + ordner, titel, beschreibung, [silben(f) for f in folien], "praes-b10-ev-" + ordner, fach="bio", stil=STIL + stil + "</style>\n", ueben=True, spiel=spiel)
