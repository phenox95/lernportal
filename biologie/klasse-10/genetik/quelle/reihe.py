"""Gemeinsame Bausteine der Reihe Genetik (Bio 10) für die Präsentationen im Garden-Stil.
Fotos liegen in ../bilder/ mit Nachweis in bilder.json und entstehen mit tools/genetik-bilder. Übungen: assets/garden/praes-ueben.js."""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 4, "tools"))
from praes_garden import Bilder, bild, e, seite  # noqa: E402

ORDNER = "biologie/klasse-10/genetik/"
PHASE = "Biologie, Klasse 10, Genetik"
B = "../../../bilder/"
GARDEN = "../../../../../../assets/garden/bilder/"
FOTOS = Bilder("../../../bilder", os.path.join(HIER, "bilder.json"))
VORLESEN = '<p class="pr-tipp">Du arbeitest allein und leise. Du darfst dir die Aufgabe vorlesen lassen.</p>'
FRAGE = '<p class="pr-unsere">Unsere Frage für heute: <b data-leitfrage></b></p>'

STIL = """<style>
.ge-dicht h2 { font-size: 44px; margin: 2px 0 16px; }
.ge-dicht .pr-auftrag { max-width: none; font-size: 22px; line-height: 1.32; margin-bottom: 10px; }
.ge-dicht .pr-nr { width: auto; min-width: 32px; padding-right: 8px; font-size: 26px; }
.ge-dicht .pr-niveau { margin-top: 1px; font-size: 17px; }
.ge-dicht .pr-hilfe { max-width: none; margin-top: 10px; padding: 10px 16px; font-size: 20px; line-height: 1.35; }
.ge-dicht .pr-tipp { font-size: 18px; margin-top: 8px; }
.ge-zwei { display: grid; grid-gap: 32px; -webkit-align-items: start; align-items: start; }
.ge-text { padding: 14px 20px; background: var(--color-paper-2); font-size: 20px; line-height: 1.38; }
.ge-text h3 { margin: 0 0 8px; font-size: 24px; }
.ge-text p { margin: 0 0 8px; }
.ge-text p:last-child { margin-bottom: 0; }
.ge-kette { margin: 0; font-size: 20px; }
.pr-nachweis.ge-fest { position: static; margin-top: 10px; }
.pr-folie sup { font-size: .65em; line-height: 0; }
.pr-dunkel .ge-text { background: rgba(255, 255, 255, .09); color: var(--color-tinte-ink); }
.pr-dunkel .ge-text b, .pr-dunkel .ge-text h3 { color: var(--color-tinte-kopf); }
%s</style>
"""


def nachweis(*namen):
    """Bildnachweise für eine Folie, im Fluss unter den Bildern"""
    return '<p class="pr-nachweis ge-fest">%s</p>' % " · ".join(n if "<" in n or " " in n else FOTOS.nachweis(n) for n in namen)


def zwei(links, rechts, spalten):
    return '<div class="ge-zwei" style="grid-template-columns:%s"><div>%s</div><div>%s</div></div>' % (spalten, links, rechts)


def knoepfe(loesen=False, neu=True):
    return ('<div class="ub-knoepfe"><button type="button" class="knopf voll ub-pruefen">Prüfen</button>' + ('<button type="button" class="knopf ub-neu">Neu</button>' if neu else "") +
            ('<button type="button" class="knopf ub-loesen">Lösung</button>' if loesen else "") + '<span class="ub-stand" role="status"></span></div>')


def karte(text, wert=None):
    return '<button type="button" class="ub-karte" data-w="%s">%s</button>' % (e(wert or text), text)


def ziel(ok, name, stil="", viele=False, vorn=""):
    return '<span class="ub-ziel" data-ok="%s" tabindex="0" role="button" aria-label="%s"%s%s>%s</span>' % (e(ok), e(name), " data-viele" if viele else "", ' style="%s"' % stil if stil else "", vorn)


def wahl(antworten):
    """antworten: (Text, richtig, Rückmeldung)"""
    return '<div data-wahlfrage><div class="ub-wahl">' + "".join('<button type="button"%s data-fb="%s">%s</button>' % (" data-richtig" if r else "", e(fb), t) for t, r, fb in antworten) + '</div><p class="ub-stand" role="status"></p></div>'


def aussagen(liste, loesen=True):
    """liste: (Satz, True/False, Begründung)"""
    return '<div data-jn>' + "".join('<div class="ub-aussage" data-a="%s"><p class="ub-satz">%s</p><p class="ub-jn"><button type="button" data-w="ja" aria-pressed="false">richtig</button><button type="button" data-w="nein" aria-pressed="false">falsch</button></p>%s</div>'
                                     % ("ja" if r else "nein", s, '<p class="ub-grund">%s</p>' % g if g else "") for s, r, g in liste) + knoepfe(loesen) + '</div>'


def schreib(name, platzhalter="", hoch=56):
    return '<div class="ub-schreib" contenteditable="true" role="textbox" aria-multiline="true" aria-label="%s" data-platzhalter="%s" style="min-height:%dpx"></div>' % (e(name), e(platzhalter), hoch)


def luecke(name, breit=200):
    return '<span class="ub-luecke" contenteditable="true" role="textbox" aria-label="%s" style="min-width:%dpx"></span>' % (e(name), breit)


def stammbaum(schluessel, breit=None, fragen=False):
    return '<div class="ub-stamm" data-stammbaum="%s"%s%s></div>' % (schluessel, ' data-fragen="ja"' if fragen else "", ' style="width:%dpx"' % breit if breit else "")


def kurz(html, knopf="Abgleich"):
    return '<details class="pr-loesung ub-kurz"><summary>%s</summary><p>%s</p></details>' % (e(knopf), html)


def zeige(ordner, titel, beschreibung, folien, stil="", stammbaeume=False, skript=""):
    tiefe = "../" * (ordner.count("/") + 5)
    if stammbaeume:
        skript = '<script src="%sassets/js/stammbaum.js"></script>\n<script src="../../stammbaumanalyse/stammbaeume.js"></script>\n' % tiefe + skript
    seite(ORDNER + ordner, titel, beschreibung, folien, "praes-b10-ge-" + ordner.split("/")[-1], stil=STIL % stil, skript=skript, ueben=True)
