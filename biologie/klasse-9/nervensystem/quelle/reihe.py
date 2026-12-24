"""Gemeinsame Grafiken der Reihe Nervensystem (Bio 9) für die Präsentationen im Garden-Stil.
Fotos liegen in ../bilder/ mit Nachweis in bilder.json, eigene 3D-Bilder in assets/garden/bilder/nervenzelle/ und in ../bilder/.
Die 3D-Bilder entstehen mit tools/nervenzelle-modell/modell.py und tools/nervensystem-bilder (Fotos)."""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 4, "tools"))
from praes_garden import Bilder, e, seite  # noqa: E402

FOTOS = Bilder("../../bilder", os.path.join(HIER, "bilder.json"))
ORDNER = "biologie/klasse-9/nervensystem/"
PHASE = "Biologie, Klasse 9, Nervensystem"
GARDEN = "../../../../../assets/garden/bilder/"
VORLESEN = '<p class="pr-tipp">Du arbeitest allein und leise. Du darfst dir die Aufgabe vorlesen lassen.</p>'


def svgbild(pfad, w, h, x=0, y=0, cls=""):
    """Bild in einem SVG (xlink für ältere Boards)"""
    return '<image%s xlink:href="%s" href="%s" x="%s" y="%s" width="%s" height="%s"/>' % ((' class="%s"' % cls) if cls else "", pfad, pfad, x, y, w, h)


def grafik(box, alt, inhalt, cls="", stil=""):
    return '<svg class="pr-grafik%s" viewBox="%s" xmlns:xlink="http://www.w3.org/1999/xlink" role="img" aria-label="%s"%s>%s</svg>' % (
        (" " + cls) if cls else "", box, e(alt), (' style="%s"' % stil) if stil else "", inhalt)


def name(x, y, text, zx, zy, anker="start", gr=36, cls="", ab=None):
    """Name mit Strich zum Bauteil. ab = Startpunkt des Strichs, sonst knapp unter oder über dem Text"""
    ax, ay = ab or (x, y + (12 if zy > y else -gr))
    return ('<path class="strich %s" d="M%s %s L%s %s"/><circle cx="%s" cy="%s" r="5"/><text class="fett %s" x="%s" y="%s" text-anchor="%s" style="font-size:%spx">%s</text>'
            % (cls, ax, ay, zx, zy, zx, zy, cls, x, y, anker, gr, text))


def nummer(x, y, n, zx, zy, r=26):
    return ('<path class="strich" d="M%s %s L%s %s"/><circle cx="%s" cy="%s" r="5"/><circle class="nr" cx="%s" cy="%s" r="%s"/><text class="nr-t" x="%s" y="%s" style="font-size:%spx">%s</text>'
            % (x, y, zx, zy, zx, zy, x, y, r, x, y + r * .38, r * 1.2, n))


ZELLE = svgbild(GARDEN + "nervenzelle/ganz.webp", 1920, 1080)
ZELLE_ALT = ("Eigenes 3D-Modell einer Nervenzelle: links der Zellkörper mit violettem Zellkern und verzweigten Dendriten, "
             "in der Mitte das Axon mit heller Myelinscheide in Abschnitten, einer davon aufgeschnitten, rechts verzweigte Enden mit Endknöpfchen.")
MODELL_HINWEIS = "Eigenes 3D-Modell. Zellkörper nach einer echten Zelle aus dem menschlichen Gehirn (Daten: H01, Harvard und Google, CC BY 4.0). Axon stark verkürzt, Farben ausgedacht."


def koerper(inhalt="", box="0 0 904 1504", alt="Umriss eines Menschen mit Gehirn, Rückenmark und Nerven.", cls=""):
    """Nervensystem des Menschen (OpenStax), Maße 904 × 1504, darüber eigene Zeichnung"""
    return grafik(box, alt, svgbild("../../bilder/nervensystem.webp", 904, 1504) + inhalt, cls)


def zeige(ordner, titel, beschreibung, folien, **kw):
    seite(ORDNER + ordner, titel, beschreibung, folien, "praes-b9-ns-" + ordner, **kw)
