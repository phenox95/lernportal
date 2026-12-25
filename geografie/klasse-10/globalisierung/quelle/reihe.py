"""Gemeinsame Bausteine der Reihe Globalisierung (Geo 10) für die Präsentationen im Garden-Stil.
Fotos: ../bilder/, Nachweise bilder.json (tools/geo9-10-bilder/fotos.py). Karte weg-der-jacke.webp: tools/weltkarte-relief.py
Übungen: tools/praes_uebung.py und assets/garden/praes-ueben.js. COP31-Entwürfe und Saalfoto: geografie/klasse-9/quelle/reihe.py"""
import importlib.util
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 4, "tools"))
from praes_garden import Bilder, auftrag, e, folie, kopfzeile, seite  # noqa: E402,F401
from praes_uebung import DICHT, SATZ, VORLESEN, aussagen, buch, karte, knoepfe, kurz, merksatz, schieber, schreib, silben, zwei  # noqa: E402,F401

_neun = importlib.util.spec_from_file_location("reihe9", os.path.join(HIER, "..", "..", "..", "klasse-9", "quelle", "reihe.py"))
NEUN = importlib.util.module_from_spec(_neun)
_neun.loader.exec_module(NEUN)

PHASE = "Geografie, Klasse 10, Globalisierung"
FOTOS = Bilder("../../bilder", os.path.join(HIER, "bilder.json"))
FOTOS9 = Bilder("../../../../klasse-9/bilder", os.path.join(HIER, "..", "..", "..", "klasse-9", "quelle", "bilder.json"))
FELDER = ("Wege und Räume", "Wer handelt?", "Folgen für Menschen und Umwelt")
STILL = '<p class="pr-tipp" style="margin-top:16px">Still und allein. Du darfst dir die Aufgabe von deiner Nachbarin oder deinem Nachbarn vorlesen lassen.</p>'
FRAGE = '<p class="pr-unsere" style="margin:0 0 12px">Unsere Frage für heute: <b data-leitfrage></b></p>'
# Stationen der Jacke in der richtigen Reihenfolge: Name, Foto, Beschreibung des Fotos
STATIONEN = (("Baumwolle anbauen", "feld", "Reife Baumwolle auf einem Feld"), ("Spinnen, Weben", "weben", "Webstuhl in einer Fabrik"), ("Färben", "faerben", "Stapel aus farbigen Stoffen"), ("Nähen", "naehen", "Nähmaschine mit dunklem Stoff"),
             ("Schiff", "schiff", "Containerschiff auf dem Meer"), ("Verkauf", "laden", "Kleiderstange mit vielen Jacken und Hemden"), ("Tragen", "tragen", "Eine Person trägt eine Jacke, das Gesicht ist nicht im Bild"), ("Altkleider", "altkleider", "Container für Altkleider und Glas auf einem Parkplatz"))

STIL = "<style>\n" + DICHT + SATZ + """.gb-felder { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 16px; }
.gb-felder h3 { margin: 0 0 6px; font-size: 23px; }
.gb-felder .ub-ziel { display: block; min-height: 190px; padding: 10px; }
.gb-felder .ub-ziel .ub-karte { display: block; margin: 0 0 8px; }
html.lp-lesen-schmal .pr-folie .gb-felder .ub-ziel { min-height: 90px; }
.gb-foto { margin: 0; }
.gb-foto img { display: block; width: 100%; height: auto; }
.gb-wahl { display: grid; grid-gap: 16px; margin: 14px 0; }
.gb-wahl > div { position: relative; background: var(--color-paper-2); }
.gb-wahl .ub-zahl { display: block; width: 100%; min-height: 120px; padding: 8px 14px; text-align: center; font-size: 22px; font-weight: 700; line-height: 1.25; }
.gb-wahl .ub-anz { display: block; min-height: 54px; font: 700 44px/54px Andika, sans-serif; color: #1F6A19; }
.gb-wahl .ub-anz:empty::before { content: "0"; }
.gb-wahl .ub-minus { position: absolute; right: 2px; top: 0; }
"""


def landkarte(nr, aufgabe, niveau, karten):
    """Landkarte der Globalisierung: Karten in drei Felder legen, ohne feste Lösung"""
    return ('<div data-ablegen>' + auftrag(nr, aufgabe, niveau) + '<div class="ub-vorrat">' + "".join(karte(k) for k in karten) + '</div><div class="gb-felder">' +
            "".join('<div><h3>%s</h3><span class="ub-ziel" data-ok="" data-viele tabindex="0" role="button" aria-label="Feld: %s"></span></div>' % (f, f) for f in FELDER) +
            '</div><div class="ub-knoepfe"><button type="button" class="knopf ub-neu">Zurücksetzen</button><span class="pr-tipp" style="margin:0">Karte ziehen oder antippen, dann das Feld antippen.</span></div></div>')


def stimmen(namen, spalten, vorn=None):
    """Abstimmung am Board: antippen zählt. vorn: HTML über dem Knopf, je Name"""
    return '<div data-zaehlen="zahl"><div class="gb-wahl" style="grid-template-columns:repeat(%d,minmax(0,1fr))">' % spalten + "".join(
        '<div>%s<button type="button" class="ub-zahl"><span class="ub-anz"></span><span>%s</span></button><button type="button" class="ub-minus" title="Stimme zurück" aria-label="Stimme zurück bei %s">−</button></div>' % (vorn[i] if vorn else "", n, n) for i, n in enumerate(namen)) + '</div></div>'


def nachweis(*namen):
    """Bildnachweis für eine Folie, im Fluss. Alle Fotos der Reihe: CC BY 2.0"""
    links = ['<a href="%s" rel="noopener">%s</a>' % (e(FOTOS.daten[n]["seite"]), e(FOTOS.daten[n]["urheber"])) for n in namen]
    return '<p class="pr-nachweis ge-fest">%s: %s, CC BY 2.0, Flickr, Ausschnitt</p>' % ("Fotos" if len(links) > 1 else "Foto", " · ".join(dict.fromkeys(links)))


def zeige(ordner, titel, beschreibung, folien, stil="", skript="", direkt=False):
    """direkt=True: ältere Stunde, deren Präsentation selbst unter <ordner>/index.html liegt (Pfade eine Ebene kürzer)"""
    dazu = {}
    if direkt:
        folien = [f.replace("../../bilder/", "../bilder/") for f in folien]
        dazu = dict(direkt=True, zurueck="../../../", zurueck_text="Zu Geografie")
    seite("geografie/klasse-10/globalisierung/" + ordner, titel, beschreibung, [silben(f) for f in folien], "praes-g10-" + ordner, fach="geo", stil=STIL + stil + "</style>\n", skript=skript, ueben=True, **dazu)
