"""Gemeinsame Bausteine der Reihe Gesundheit – Krankheit (Bio 9) für die Präsentationen im Garden-Stil.
Die Bausteine selbst kommen aus der Reihe Die Zelle (biologie/klasse-7/zelle/quelle/reihe.py), hier stehen Ort, Kopfzeile und Fotos dieser Reihe.
Fotos liegen in ../bilder/ mit Nachweis in bilder.json und entstehen mit tools/gesundheit-bilder/fotos.py."""
import importlib.util
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.join(HIER, *[".."] * 4)
sys.path.insert(0, os.path.join(WURZEL, "tools"))
_p = importlib.util.spec_from_file_location("zelle_reihe", os.path.join(WURZEL, "biologie", "klasse-7", "zelle", "quelle", "reihe.py"))
Z = importlib.util.module_from_spec(_p)
_p.loader.exec_module(Z)

ORDNER = "biologie/klasse-9/gesundheit/"
PHASE = "Biologie, Klasse 9, Gesundheit und Krankheit"
FOTOS = Z.FOTOS = Z.Bilder("../../bilder", os.path.join(HIER, "bilder.json"))
from praes_garden import bild, e, folie, kopfzeile, seite, selbst  # noqa: E402,F401
from praes_uebung import aussagen, haken, janein, karte, knoepfe, kurz, luecke, reiter, schreib, treffer, wahl, ziel, zwei  # noqa: E402,F401

FRAGE, nachweis, foto, frei, weiss, vorrat, lesetext, tabelle, prueft, ich_kann, silben = (
    Z.FRAGE, Z.nachweis, Z.foto, Z.frei, Z.weiss, Z.vorrat, Z.lesetext, Z.tabelle, Z.prueft, Z.ich_kann, Z.silben)

STIL = """
.gs-zitat { margin: 0; padding: 22px 28px; background: rgba(255, 255, 255, .09); font-size: 31px; line-height: 1.35; color: var(--color-tinte-kopf); }
.gs-zitat small { display: block; margin-bottom: 8px; font-size: 20px; font-weight: 700; color: #F2B21B; }
.gs-zitate { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 24px; }
.gs-zitate .ze-foto img { height: 300px; object-fit: cover; }
.gs-vier { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 14px; }
.gs-drei { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 16px; }
.gs-korb > p { margin: 0 0 6px; font-size: 20px; font-weight: 700; }
.gs-korb .ub-ziel { display: block; min-height: 150px; padding: 8px; }
.gs-korb .ub-ziel .ub-karte { width: 100%; min-height: 42px; margin: 0 0 6px; padding: 4px 10px; font-size: 18px; line-height: 1.25; }
.gs-pool .ub-karte { min-height: 44px; padding: 5px 14px; font-size: 19px; line-height: 1.25; text-align: left; }
.gs-tab { width: 100%; border-collapse: collapse; }
.gs-tab th, .gs-tab td { padding: 6px 10px 6px 0; border-bottom: 2px solid var(--color-line, #c9d0bf); font-size: 20px; text-align: left; vertical-align: middle; }
.gs-tab .ub-schreib { font-size: 20px; }
.ze-foto img[src*="freunde"] { object-position: 50% 14%; }
.gs-zahl { display: grid; grid-gap: 12px; }
.gs-zahl > div { position: relative; }
.gs-zahl .ub-zahl { display: block; width: 100%; min-height: 104px; padding: 8px 12px; background: var(--color-paper-2); font-size: 20px; line-height: 1.25; color: var(--color-ink); }
.gs-zahl .ub-anz { display: block; min-height: 48px; font-size: 38px; font-weight: 700; line-height: 48px; color: #1F6A19; }
.gs-zahl .ub-anz:empty::after { content: "0"; }
.gs-zahl .ub-minus { position: absolute; right: 0; top: 0; }
.gs-eins > div { display: -webkit-flex; display: flex; }
.gs-eins .ub-haken { width: auto; -webkit-flex: 1; flex: 1; margin-right: 10px; padding: 8px 10px; min-height: 52px; border: 2px solid var(--color-ink); background: #fff; font-size: 22px; text-align: center; }
html.lp-lesen-schmal .pr-folie .gs-zahl.gs-zahl { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; }
html.lp-lesen-schmal .pr-folie .gs-zitate.gs-zitate, html.lp-lesen-schmal .pr-folie .gs-drei.gs-drei { grid-template-columns: minmax(0, 1fr) !important; }
html.lp-lesen-schmal .pr-folie .gs-vier.gs-vier { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; }
html.lp-lesen-schmal .pr-folie .gs-korb .ub-ziel.ub-ziel { min-height: 64px !important; }
html.lp-lesen-schmal .pr-folie .gs-zitat { font-size: 21px; }
"""


def koerbe(felder, cls="gs-vier", hoch=150):
    """Felder, in die mehrere Karten passen. felder: (Überschrift als HTML, Wert)"""
    return '<div class="%s">%s</div>' % (cls, "".join('<div class="gs-korb"><p>%s</p>%s</div>' % (k, ziel(w, k.split(">")[-1] if "<" in k else k, "min-height:%dpx" % hoch, viele=True)) for k, w in felder))


def pool(karten):
    """karten: (Text, Wert)"""
    return '<div class="ub-vorrat gs-pool">%s</div>' % "".join(karte(t, w) for t, w in karten)


def zahlen(felder, spalten):
    """Die Klasse zählt mit: Tippen zählt hoch, der Strich zählt zurück"""
    return '<div data-zaehlen="zahl" class="gs-zahl" style="grid-template-columns:repeat(%d,minmax(0,1fr))">%s</div>' % (spalten, "".join('<div><button type="button" class="ub-zahl"><span class="ub-anz"></span>%s</button><button type="button" class="ub-minus" aria-label="Eins weniger">−</button></div>' % f for f in felder))


def eins(antworten):
    """Eine Antwort wählen, ohne richtig oder falsch"""
    return '<div class="gs-eins">%s</div>' % haken(antworten).replace("data-haken", 'data-haken="eins"', 1)


def zeige(ordner, titel, beschreibung, folien, stil="", skript=""):
    seite(ORDNER + ordner, titel, beschreibung, [silben(f) for f in folien], "praes-b9-gs-" + ordner, stil="<style>\n" + Z.DICHT + Z.SATZ + Z.STIL + STIL + stil + "</style>\n", skript=skript, ueben=True)
