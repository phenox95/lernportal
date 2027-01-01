#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Impfen, Doppelstunde. Schreibt ../praesentation/index.html. Folien: ../../quelle/impfen.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
import impfen as I  # noqa: E402
from praes_garden import titel  # noqa: E402

I.zeige("impfen-doppelstunde", "Impfen: Doppelstunde (Bio 9)", "Präsentation Biologie Klasse 9, Doppelstunde zum Impfen: Ausbruchsspiel, Debatte in vier Rollen, Masern in den USA und Exit-Ticket.", [
    titel(R.PHASE, "Impfen: ja oder nein?", "Doppelstunde", R.FOTOS.figur("masernvirus", "Masernvirus im Elektronenmikroskop", "Masernvirus im Elektronenmikroskop.", "pr-titel-foto")),
    I.do_now(), I.impuls(), I.fragen(), I.regeln(), I.spielfeld(5), I.auswertung(), I.beleg(4), I.debatte(13), I.blitzlicht(),
    I.sammler(3, True), I.schaetzen(), I.quote(), I.quellen(), I.elimination(), I.runde2(8), I.runde3("Nach Runde 1 (Blitzlicht)"), I.tafelbild(6, True), I.exit_ticket(8, True)])
