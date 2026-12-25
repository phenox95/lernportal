#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 7, Risikoräume, Monsun in Indien. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
import monsun as M  # noqa: E402
from praes_garden import titel  # noqa: E402

FOLIEN = [
    titel(R.PHASE, "Monsun in Indien", "Dasselbe Land, zwei Gesichter", R.FOTOS.figur("indien-reis", "Grüne Reisfelder vor Bergen in Westindien. Der Himmel ist voller Wolken.", "", "pr-titel-foto")),
    M.donow(tipp=True), M.impuls(2, buch=True), M.fragen(3), M.placemat(),
    M.text(6, "Erarbeitung 2", "<b>Lies</b> M1. <b>Markiere</b> je Absatz zwei Schlüsselwörter.", "<b>Vergleiche</b> Sommer- und Wintermonsun in der Tabelle. Nutze M1 und die Karten in M2.", True),
    M.schnitt(5, "Erarbeitung 3"), M.vergleich(5, "Sicherung 1", "von eben", True), M.merksatz(3, "Sicherung 2"), M.diagramm(6, "allein, dann zu zweit", extra=True), M.schluss(M.VERMUTE, "Exit-Ticket"),
]

R.zeige("monsun-indien", "Monsun in Indien (Geo 7)", "Präsentation Geografie Klasse 7: Erklären, warum es in Indien im Sommer so viel und im Winter kaum regnet.", FOLIEN, M.STIL)
