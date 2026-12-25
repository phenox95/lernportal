#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Impfen, Fortsetzung USA. Schreibt ../praesentation/index.html. Folien: ../../quelle/impfen.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
import impfen as I  # noqa: E402
from praes_garden import titel  # noqa: E402

I.zeige("impfen-usa", "Impfen: Masern in den USA (Bio 9)", "Präsentation Biologie Klasse 9, Folgestunde zum Impfen: Masern in den USA, Impfquote, Quellencheck und Debatte Runde 2.", [
    titel(R.PHASE, "Impfen: Masern in den USA", "Folgestunde", R.FOTOS.figur("schulbus", "Gelber Schulbus in den USA", "Schulbus in den USA.", "pr-titel-foto")),
    I.do_now_usa(), I.sammler(2), I.schaetzen(), I.quote(), I.quellen(), I.elimination(), I.runde2(6), I.runde3("Nach Runde 1 (letzte Stunde)"), I.tafelbild(6, True), I.exit_ticket(7, True)])
