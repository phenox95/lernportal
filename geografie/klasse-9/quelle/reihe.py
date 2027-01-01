"""Gemeinsame Bausteine der Präsentationen in Geo 9 (Dunkelflaute, Mini-COP31) im Garden-Stil.
Fotos: ../bilder/, Nachweise bilder.json (tools/geo9-10-bilder/fotos.py). Übungen: tools/praes_uebung.py und assets/garden/praes-ueben.js
entwuerfe() zeichnet die zwei Entwürfe der COP31 und wird auch in Geo 10 genutzt."""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 3, "tools"))
from praes_garden import Bilder, auftrag, e, folie, kopfzeile, seite  # noqa: E402,F401
from praes_uebung import DICHT, SATZ, VORLESEN, aussagen, buch, knoepfe, kurz, schreib, silben, zwei  # noqa: E402,F401

FOTOS = Bilder("../../../bilder", os.path.join(HIER, "bilder.json"))
IMPULSE = ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]

# Entwürfe der COP31: jede Seite des Textes als kleines Blatt
ENTWURF = """.ge-zwei.en-zwei { -webkit-align-items: stretch; align-items: stretch; }
.en-blatt { padding: 16px 22px 18px; background: rgba(255, 255, 255, .09); }
.en-blatt h3 { margin: 0; font-size: 23px; color: var(--color-tinte-ink); }
.en-zahl { margin: 0 0 8px; font: 700 50px/1.2 Andika, sans-serif; color: var(--color-tinte-kopf); }
.en-blatt svg { display: block; width: 100%; height: auto; }
.en-stellen { margin: 10px 0 0; font-size: 24px; color: var(--color-tinte-kopf); }
.en-stellen b { color: var(--color-sonne); }
.en-blatt [data-teil] { margin: 6px 0 0; font-size: 21px; text-decoration: line-through; color: #ffb4a6; }
"""


def blaetter(anzahl, stellen, wort):
    """Seiten als kleine Blätter, 9 je Reihe. stellen: Nummern der Seiten mit markiertem Satz"""
    s = ['<svg viewBox="0 0 540 172" role="img" aria-label="%d kleine Seiten, auf %s ein markierter Satz zu %s">' % (anzahl, len(stellen) or "keiner", wort)]
    for i in range(anzahl):
        x, y = i % 9 * 60 + 4, i // 9 * 86 + 3
        s.append('<rect x="%d" y="%d" width="52" height="76" fill="#FCFBF5"/>' % (x, y))
        for z in range(10):
            lang = (40, 38, 41, 24)[(z + i) % 4] if z else 26
            mark = i in stellen and z in (4, 5)
            s.append('<path d="M%d %dh%d" stroke="%s" stroke-width="%s"/>' % (x + 6, y + 9 + z * 6.4, 41 if mark else lang, "#D6402B" if mark else "#9AA69D", "5.6" if mark else "2.4"))
    return "".join(s) + "</svg>"


def entwuerfe(wort, streichen=""):
    """Zwei Entwürfe nebeneinander. wort: Beschriftung der markierten Stellen. streichen: HTML, das ein Knopf im zweiten Entwurf zeigt"""
    return ('<div class="ge-zwei en-zwei" style="grid-template-columns:repeat(2,minmax(0,1fr))"><div class="en-blatt"><h3>Entwurf vom Montag, 16.11.</h3><p class="en-zahl">18 Seiten</p>%s<p class="en-stellen">Fossile Brennstoffe: <b>2 Stellen</b> (rot)</p></div>'
            '<div class="en-blatt"><h3>Entwurf vom Donnerstag, 19.11.</h3><p class="en-zahl">halb so lang</p>%s<p class="en-stellen">Fossile Brennstoffe: <b>0 Stellen</b></p>%s</div></div>' % (blaetter(18, (6, 12), wort), blaetter(9, (), wort), streichen))


STIL = "<style>\n" + DICHT + SATZ + ENTWURF + """.gl-zeilen { margin: 0; padding: 14px 20px 12px 12px; background: var(--color-paper-2); font-size: 20px; line-height: 1.42; }
.gl-zeilen p { max-width: none; display: grid; grid-template-columns: 30px minmax(0, 1fr); margin: 0; }
.gl-zeilen i { font-style: normal; font-size: 17px; color: var(--color-muted); }
.gl-zeilen .q { display: block; margin: 8px 0 0 30px; font-size: 15px; line-height: 1.35; color: var(--color-muted); }
html.lp-lesen-schmal .pr-folie .gl-zeilen p { grid-template-columns: 30px minmax(0, 1fr) !important; }
"""


def zeilen(liste, quelle):
    return '<div class="gl-zeilen">%s<p class="q">%s</p></div>' % ("".join("<p><i>%d</i><span>%s</span></p>" % (i + 1, z) for i, z in enumerate(liste)), quelle)


def zeige(ordner, titel, beschreibung, folien, speicher, stil="", skript=""):
    seite("geografie/klasse-9/" + ordner, titel, beschreibung, [silben(f) for f in folien], speicher, fach="geo", stil=STIL + stil + "</style>\n", skript=skript, ueben=True)
