#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Impfen, ja oder nein?. Schreibt ../praesentation/index.html. Folien: ../../quelle/impfen.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
import impfen as I  # noqa: E402
from praes_garden import titel  # noqa: E402

I.zeige("impfen", "Impfen: ja oder nein? (Bio 9)", "Präsentation Biologie Klasse 9: Impfen und Herdenimmunität mit Ausbruchsspiel, Labor und Debatte in vier Rollen.", [
    titel(R.PHASE, "Impfen: ja oder nein?", "Einzelstunde", R.FOTOS.figur("impfstoff", "Spritze in einem Fläschchen mit Impfstoff", "Impfstoff.", "pr-titel-foto")),
    I.do_now(), I.impuls(), I.fragen(), I.regeln(), I.spielfeld(4), I.auswertung(), I.beleg(3), I.debatte(14), I.blitzlicht(), I.ich_kann(), I.exit_ticket(5), I.tafelbild(2)])
