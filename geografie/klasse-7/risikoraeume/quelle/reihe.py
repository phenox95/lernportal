"""Gemeinsame Bausteine der Reihe Risikoräume (Geo 7) für die Präsentationen im Garden-Stil.
Bilder liegen in ../bilder/ und entstehen mit tools/risikoraeume-bilder (Fotos, Karten, Regen und Wind). Fotonachweise: bilder.json.
Übungen: tools/praes_uebung.py und assets/garden/praes-ueben.js."""
import json
import math
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 4, "tools"))
from praes_garden import Bilder, auftrag, bild, e, folie, kopfzeile, seite  # noqa: E402,F401
from praes_uebung import DICHT, FRAGE, VORLESEN, aussagen, buch, daten, karte, knoepfe, kurz, luecke, reiter, schreib, treffer, wahl, ziel, zwei  # noqa: E402,F401

ORDNER = "geografie/klasse-7/risikoraeume/"
PHASE = "Geografie, Klasse 7, Risikoräume"
B = "../../bilder/"
GARDEN = "../../../../../assets/garden/bilder/"
FOTOS = Bilder("../../bilder", os.path.join(HIER, "bilder.json"))
IMPULSE = ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]
NEU = '<div class="ub-knoepfe"><button type="button" class="knopf ub-neu">Neu</button></div>'

TERRAIN = '<a href="https://github.com/tilezen/joerd/blob/master/docs/attribution.md">Terrain Tiles</a>'
RELIEF = "Karte: eigene Rechnung. Höhen: " + TERRAIN + " (SRTM, GMTED2010, ETOPO1), Umrisse: Natural Earth"
MONSUNBILD = "Bild: eigene Rechnung. Höhen: " + TERRAIN + ", Wind und Regen: ERA5, Copernicus, Land: Sentinel-2, ESA WorldCover"
ERA5 = "Karten: eigene Rechnung. Niederschlag und Wind: ERA5, Mittel 1990 bis 2019 (Copernicus Climate Change Service, bearbeitet), Höhen: " + TERRAIN

STIL = "<style>\n" + DICHT.replace("%", "%%") + """.ri-foto img { display: block; width: 100%%; height: auto; }
.ri-bild { position: relative; }
.ri-bild img { display: block; width: 100%%; height: auto; }
.ri-bild svg { position: absolute; left: 0; top: 0; width: 100%%; height: 100%%; }
.ri-meldung { padding: 20px 26px; background: rgba(255, 255, 255, .09); }
.ri-meldung p { margin: 0; font-size: 22px; line-height: 1.35; color: var(--color-tinte-ink); }
.ri-meldung .ri-zahl { margin: 6px 0; font: 700 44px/1.15 Andika, sans-serif; color: var(--color-sonne); }
.ri-meldung .ri-ort { font-weight: 700; color: var(--color-tinte-kopf); }
.ri-meldung small { display: block; margin-top: 8px; font-size: 15px; line-height: 1.35; }
.ri-meldung a { color: inherit; }
.pr-dunkel h3 { margin: 0 0 8px; font-size: 26px; color: var(--color-tinte-kopf); }
.ri-tab .pr-tab .ub-schreib { min-height: 50px; padding: 4px 10px; font-size: 19px; }
.ri-tab .pr-tab thead th { font-size: 22px; }
.ri-tab .pr-tab td { padding: 5px 8px; }
%s</style>
"""


def nachweis(*namen):
    """Bildnachweise für eine Folie, im Fluss unter den Bildern"""
    return '<p class="pr-nachweis ge-fest">%s</p>' % " · ".join(n if "<" in n or " " in n else FOTOS.nachweis(n) for n in namen)


def foto(name, alt, stil=""):
    return '<div class="ri-foto"%s>%s</div>' % (' style="%s"' % stil if stil else "", FOTOS.img(name, alt))


# Karten: Grenzen wie in tools/risikoraeume-bilder/karten.py (West, Süd, Ost, Nord), Breite und Höhe in Pixeln
KARTEN = {"europa": (-11, 34.2, 41, 59, 1600, 1140), "sizilien": (11.9, 36.45, 16.0, 38.65, 1400, 948), "jangtse": (89.5, 21.5, 127, 38.8, 1800, 967)}


def lage(name, lon, lat):
    """Lage eines Ortes auf der Karte in Prozent der Breite und Höhe"""
    w, s, o, n, _, _ = KARTEN[name]
    m = lambda b: math.asinh(math.tan(math.radians(b)))
    return round((lon - w) / (o - w) * 100, 2), round((m(n) - m(lat)) / (m(n) - m(s)) * 100, 2)


def kartenbild(name, alt):
    return bild("%skarte-%s.webp" % (B, name), KARTEN[name][4], KARTEN[name][5], alt)


MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]


def saeulen(werte, bis, schritt, alt, w=640, h=400, namen=MONATE, kurz_=None, zweit=None, reihen=("", ""), einheit="Niederschlag in mm"):
    """Niederschlagsdiagramm. Säulen lassen sich antippen (data-saeulen am umgebenden Element). zweit: zweite Reihe, gestrichelt."""
    li, un, ob = 78, 40, 46
    y = lambda v: h - un - v / bis * (h - un - ob)
    s = ['<svg class="ub-diagramm" viewBox="0 0 %d %d" role="group" aria-label="%s"><text x="10" y="24">%s</text>' % (w, h, e(alt), einheit)]
    for v in range(0, bis + 1, schritt):
        s.append('<path class="sa-gitter" d="M%d %.1fH%d"/><text x="%d" y="%.1f" text-anchor="end">%s</text>' % (li, y(v), w - 12, li - 10, y(v) + 6, format(v, ",").replace(",", " ")))
    f = (w - 12 - li) / len(werte)
    for i, v in enumerate(werte):
        x = li + i * f
        paar = [(v, "", reihen[0])] + ([(zweit[i], ' class="zweit"', reihen[1])] if zweit else [])
        b = f * .72 / len(paar)
        for k, (q, kl, wo) in enumerate(paar):
            s.append('<rect%s x="%.1f" y="%.1f" width="%.1f" height="%.1f" data-w="%d" data-m="%s"/>' % (kl, x + f * .14 + k * b, y(q), b - (4 if zweit else 0), max(1.5, h - un - y(q)), q, e(namen[i] + (", " + wo if wo else ""))))
        s.append('<text x="%.1f" y="%d" text-anchor="middle">%s</text>' % (x + f / 2, h - 12, (kurz_ or [n[0] for n in namen])[i]))
    return "".join(s) + '<path d="M%d %dH%d" stroke="#1d2e28" stroke-width="2.5"/></svg>' % (li, h - un, w - 12)


def zeige(ordner, titel, beschreibung, folien, stil="", skript="", direkt=False):
    """direkt=True: ältere Stunden, deren Präsentation selbst unter <ordner>/index.html liegt (Pfade eine Ebene kürzer)"""
    dazu = {}
    if direkt:
        folien = [f.replace("../../../../../assets/", "../../../../assets/").replace("../../bilder/", "../bilder/") for f in folien]
        dazu = dict(direkt=True, zurueck="../../../", zurueck_text="Zu Geografie")
    seite(ORDNER + ordner, titel, beschreibung, folien, "praes-g7-" + ordner, fach="geo", stil=STIL % stil, skript=skript, ueben=True, **dazu)
