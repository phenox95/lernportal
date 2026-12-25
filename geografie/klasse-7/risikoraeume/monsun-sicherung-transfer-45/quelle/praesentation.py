#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 7, Risikoräume, Monsun in Indien, 45 Minuten mit Wiederaufnahme. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
import monsun as M  # noqa: E402
from praes_garden import auftrag, folie, kopfzeile, titel  # noqa: E402

FRAGE = '<p class="pr-unsere">Unsere Frage: <span class="ub-luecke" data-gleich="frage" contenteditable="true" role="textbox" aria-label="Unsere Frage eintragen" style="min-width:760px"></span></p>'

FOLIEN = [
    titel(R.PHASE, "Monsun in Indien", "Dasselbe Land, zwei Gesichter", R.FOTOS.figur("indien-reis", "Grüne Reisfelder vor Bergen in Westindien. Der Himmel ist voller Wolken.", "", "pr-titel-foto")),
    M.donow(),
    folie("Wiederaufnahme", kopfzeile("Wiederaufnahme", 2, "alle"), "Unsere Frage und unsere Vermutungen", FRAGE + auftrag(1, "<b>Lies</b> die Placemat-Antwort deiner Gruppe. <b>Nenne</b> eine Vermutung, die wir heute prüfen.", "●○○ D") +
          auftrag(2, "<b>Nenne</b> eine Information, die du brauchst, um die Vermutung zu prüfen.", "●●○ E")).replace("<h2>", '<h2 style="font-size:46px">', 1),
    M.text(7, "Erarbeitung 1", "<b>Lies</b> M1. <b>Markiere</b> je Absatz zwei Schlüsselwörter.", "<b>Vergleiche</b> Sommer- und Wintermonsun in der Tabelle."),
    M.schnitt(6, "Erarbeitung 2"),
    folie("Vermutungen prüfen", kopfzeile("Sicherung 1, Vermutungen prüfen", 5, "Gruppe, dann Tafel"), "Hatten wir recht?",
          auftrag(1, "<b>Prüft</b> jede Vermutung auf eurer Placemat mit M1 und dem Modell. <b>Schreibt</b> daneben: stimmt, stimmt nicht oder unklar. <small>(2 Min.)</small>", "●●○ E", True) +
          auftrag(2, "<b>Berichtigt</b> falsche Vermutungen mit einer anderen Farbe. <b>Schreibt</b> den Grund dazu. <small>(2 Min.)</small>", "●●○ E", True) + auftrag(3, "<b>Vergleicht</b> eure Antwort mit einer Gruppe an der Tafel. <small>(1 Min.)</small>", "●○○ D", True) +
          '<p class="pr-hilfe" style="margin-bottom:18px"><b>Satzbausteine:</b> Wir haben vermutet, dass … Das stimmt, weil … · Das stimmt nicht, denn … · Das ist noch unklar, weil …</p>' + auftrag("+", "<b>Fertig?</b> <b>Erkläre</b>, wie du deine Vermutung heute verbessert hast.", "●●● F", True)),
    M.vergleich(5, "Sicherung 2", "von eben"), M.merksatz(4, "Sicherung 3", FRAGE), M.diagramm(9, "allein, dann zu zweit"), M.schluss(M.VERMUTE, "Exit-Ticket"),
]

R.zeige("monsun-sicherung-transfer-45", "Monsun in Indien, 45 Minuten (Geo 7)", "Präsentation Geografie Klasse 7: Vermutungen zum Monsun prüfen, Sommer- und Wintermonsun vergleichen, Klimadiagramm Mumbai auswerten.", FOLIEN, M.STIL)
