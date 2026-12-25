"""Gemeinsame Bausteine der Reihe Genetik (Bio 10) für die Präsentationen im Garden-Stil.
Fotos liegen in ../bilder/ mit Nachweis in bilder.json und entstehen mit tools/genetik-bilder. Übungen: assets/garden/praes-ueben.js."""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 4, "tools"))
from praes_garden import Bilder, bild, e, seite  # noqa: E402
from praes_uebung import DICHT, FRAGE, VORLESEN, aussagen, karte, knoepfe, kurz, luecke, schreib, wahl, ziel, zwei  # noqa: E402,F401

ORDNER = "biologie/klasse-10/genetik/"
PHASE = "Biologie, Klasse 10, Genetik"
B = "../../../bilder/"
GARDEN = "../../../../../../assets/garden/bilder/"
FOTOS = Bilder("../../../bilder", os.path.join(HIER, "bilder.json"))

STIL = "<style>\n" + DICHT.replace("%", "%%") + "%s</style>\n"


def nachweis(*namen):
    """Bildnachweise für eine Folie, im Fluss unter den Bildern"""
    return '<p class="pr-nachweis ge-fest">%s</p>' % " · ".join(dict.fromkeys(n if "<" in n or " " in n else FOTOS.nachweis(n) for n in namen))


def stammbaum(schluessel, breit=None, fragen=False):
    return '<div class="ub-stamm" data-stammbaum="%s"%s%s></div>' % (schluessel, ' data-fragen="ja"' if fragen else "", ' style="width:%dpx"' % breit if breit else "")


def zeige(ordner, titel, beschreibung, folien, stil="", stammbaeume=False, skript="", direkt=False):
    """direkt=True: ältere Stunden, deren Präsentation selbst unter <ordner>/index.html liegt"""
    tiefe = "../" * (ordner.count("/") + 5)
    if stammbaeume:
        skript = '<script src="%sassets/js/stammbaum.js"></script>\n<script src="../../stammbaumanalyse/stammbaeume.js"></script>\n' % tiefe + skript
    if direkt:
        folien = [f.replace("../../../bilder/", "../../bilder/") for f in folien]
        return seite(ORDNER + ordner, titel, beschreibung, folien, "praes-b10-ge-" + ordner.split("/")[-1], stil=STIL % stil, skript=skript, ueben=True, direkt=True, zurueck="../" * (ordner.count("/") + 3), zurueck_text="Zu Biologie")
    seite(ORDNER + ordner, titel, beschreibung, folien, "praes-b10-ge-" + ordner.split("/")[-1], stil=STIL % stil, skript=skript, ueben=True)
