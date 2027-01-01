"""Gemeinsame Grafiken der Reihe Nervensystem (Bio 9) für die Präsentationen im Garden-Stil.
Fotos liegen in ../bilder/ mit Nachweis in bilder.json, eigene 3D-Bilder in assets/garden/bilder/nervenzelle/ und in ../bilder/.
Die 3D-Bilder entstehen mit tools/nervenzelle-modell/modell.py und tools/nervensystem-bilder (Fotos)."""
import math
import os
import random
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


def schema():
    """Schema einer Nervenzelle als Strichzeichnung wie im Schulbuch, Maße 1160 × 600"""
    z = random.Random(7)
    teile = []

    def ast(x, y, w, dicke, tiefe):
        lang = (58 + 30 * z.random()) * (.82 ** (4 - tiefe))
        x2, y2 = x + math.cos(w) * lang, y + math.sin(w) * lang
        kx, ky = (x + x2) / 2 + z.uniform(-9, 9), (y + y2) / 2 + z.uniform(-9, 9)
        teile.append((dicke, "M%.0f %.0f Q%.0f %.0f %.0f %.0f" % (x, y, kx, ky, x2, y2)))
        if tiefe > 1:
            for d in (-.42, .4):
                ast(x2, y2, w + d + z.uniform(-.14, .14), dicke * .62, tiefe - 1)

    for grad in (118, 158, 200, 244, 292, 66):
        w = math.radians(grad)
        ast(235 + math.cos(w) * 52, 300 + math.sin(w) * 52, w, 17, 4)
    enden = [(1050, 160), (1096, 232), (1110, 312), (1088, 392), (1036, 456)]
    zweige = "".join("M905 300 C960 300 %d %d %d %d" % (x - 90, y, x, y) for x, y in enden)
    innen = "#F1D9E4"
    t = "".join('<path d="%s" style="fill:none;stroke:#111;stroke-width:%.1f;stroke-linecap:round"/>' % (d, b + 6) for b, d in teile)
    t += '<path d="M280 300 H905%s" style="fill:none;stroke:#111;stroke-width:22;stroke-linecap:round"/>' % zweige
    t += '<path d="M180 262 C200 222 268 224 288 258 C306 276 318 288 336 291 V309 C318 312 304 326 288 344 C264 376 204 374 182 340 C164 316 166 286 180 262 Z" style="fill:%s;stroke:#111;stroke-width:4"/>' % innen
    t += "".join('<path d="%s" style="fill:none;stroke:%s;stroke-width:%.1f;stroke-linecap:round"/>' % (d, innen, b) for b, d in teile)
    t += '<path d="M280 300 H905%s" style="fill:none;stroke:%s;stroke-width:15;stroke-linecap:round"/>' % (zweige, innen)
    t += '<circle cx="233" cy="300" r="27" style="fill:#8E6BB5;stroke:#111;stroke-width:3.5"/><circle cx="240" cy="294" r="8" style="fill:#4B2F6E"/>'
    t += "".join('<rect x="%d" y="273" width="116" height="54" rx="25" style="fill:#F6E3A6;stroke:#111;stroke-width:4"/><path d="M%d 286 h84 M%d 314 h84" style="stroke:#C9A64A;stroke-width:3;stroke-linecap:round"/>' % (x, x + 16, x + 16) for x in (356, 490, 624, 758))
    t += "".join('<circle cx="%d" cy="%d" r="19" style="fill:%s;stroke:#111;stroke-width:4"/>' % (x + 8, y, innen) for x, y in enden)
    return grafik("-90 0 1260 600", "Schema einer Nervenzelle: links verzweigte Dendriten und Zellkörper mit Zellkern, in der Mitte das Axon mit vier Abschnitten Myelinscheide, rechts fünf Endknöpfchen. Ein Pfeil zeigt die Signalrichtung nach rechts.",
                  '<rect x="-90" width="1260" height="600" style="fill:#fff"/>' + t +
                  '<path d="M440 215 H790 m-26 -20 l28 20 -28 20" style="fill:none;stroke:#A8452E;stroke-width:8;stroke-linecap:round;stroke-linejoin:round"/>')


def zeige(ordner, titel, beschreibung, folien, **kw):
    seite(ORDNER + ordner, titel, beschreibung, folien, "praes-b9-ns-" + ordner, **kw)
