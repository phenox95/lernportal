"""Gemeinsame Bausteine der Reihe Die Zelle (Bio 7) für die Präsentationen im Garden-Stil.
Fotos liegen in ../bilder/ mit Nachweis in bilder.json und entstehen mit tools/zelle-bilder. Übungen: assets/garden/praes-ueben.js."""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 4, "tools"))
from praes_garden import Bilder, auftrag, bild, e, folie, kopfzeile, seite, selbst  # noqa: E402
from praes_uebung import DICHT, FRAGE, SATZ, VORLESEN, aussagen, buch, deck, haken, janein, karte, knoepfe, kurz, luecke, lupe, merksatz, reiter, schreib, silben, wahl, ziel, zwei  # noqa: E402,F401

ORDNER = "biologie/klasse-7/zelle/"
PHASE = "Biologie, Klasse 7, Die Zelle"
GARDEN = "../../../../../assets/garden/bilder/"
FOTOS = Bilder("../../bilder", os.path.join(HIER, "bilder.json"))
ZWIEBEL = 'Foto: Adrian J. Hunter, CC BY-SA 3.0, <a href="https://commons.wikimedia.org/wiki/File:Cells_from_a_red_onion_epidermal_peel.tif" rel="noopener">Wikimedia Commons</a>'
TIERZELLE = 'Tierzelle: OpenOrganelle, HHMI Janelia, <a href="https://openorganelle.janelia.org/" rel="noopener">CC BY 4.0</a>, Ausschnitt'
NERVENZELLE = 'Nervenzelle: eigenes Bild, Zellkörper nach Messdaten von H01, Harvard University und Google, CC BY 4.0'
MODELLBILD = "Zellmodell: eigene Berechnung"

STIL = """
.ze-foto img { display: block; width: 100%; height: auto; }
.ze-foto p { margin: 0; padding: 6px 12px; background: var(--color-paper-2); font-size: 21px; font-weight: 700; }
.pr-dunkel .ze-foto p { background: rgba(255, 255, 255, .09); color: var(--color-tinte-kopf); }
.ze-prueft { margin-top: 14px; }
.ze-prueft summary { font-size: 21px; font-weight: 700; cursor: pointer; }
.ze-prueft .ub-haken { min-height: 44px; padding-top: 7px; padding-bottom: 7px; font-size: 20px; }
.ze-prueft .ub-haken::before { top: 8px; }
.ze-frei { min-height: 34px; }
.ub-deck { display: block; width: 100%; min-height: 40px; padding: 4px 8px; background: var(--color-druck-papier); text-align: left; }
.ub-deck.offen { background: none; }
.pr-tab .ub-deck { font-size: inherit; }
.gl-zeilen { padding: 14px 20px; background: var(--color-paper-2); font-size: 20px; line-height: 1.36; }
.gl-zeilen p { max-width: none; margin: 0 0 9px; }
.gl-zeilen p:last-child { margin-bottom: 0; }
html.lp-lesen-schmal .pr-folie .ub-deck { min-height: 34px; padding: 2px 4px; }
"""


def nachweis(*namen):
    """Bildnachweise für eine Folie, im Fluss unter den Bildern. Gleiche Lizenz und Quelle hintereinander: nur der Name je Bild."""
    fest = [n for n in namen if n not in FOTOS.daten]
    fotos = [n for n in namen if n in FOTOS.daten]
    if len(fotos) > 2 and len({(FOTOS.daten[n]["lizenz"], FOTOS.daten[n]["seite"].split("/")[2]) for n in fotos}) == 1:
        d = FOTOS.daten[fotos[0]]
        fest.insert(0, "Fotos: %s, %s, %s" % (" · ".join('<a href="%s" rel="noopener">%s</a>' % (e(FOTOS.daten[n]["seite"]), e(FOTOS.daten[n]["urheber"])) for n in fotos), d["lizenz"], "Flickr" if "flickr" in d["seite"] else "iNaturalist"))
        fotos = []
    return '<p class="pr-nachweis ge-fest">%s</p>' % " · ".join([FOTOS.nachweis(n) for n in fotos] + fest)


def foto(name, alt, text="", stil=""):
    return '<div class="ze-foto"%s>%s%s</div>' % (' style="%s"' % stil if stil else "", FOTOS.img(name, alt), "<p>%s</p>" % text if text else "")


def frei(img, text="", stil=""):
    """Bild aus einem anderen Ordner, img: <img>-Tag"""
    return '<div class="ze-foto"%s>%s%s</div>' % (' style="%s"' % stil if stil else "", img, "<p>%s</p>" % text if text else "")


def prueft(liste, knopf="Prüft die Antwort"):
    """Kriterien für die Klasse, erst nach der eigenen Antwort aufklappen"""
    return '<details class="ze-prueft"><summary>%s</summary>%s</details>' % (e(knopf), haken(liste))


def ich_kann(minuten, saetze, dazu=""):
    return folie("Ich kann", kopfzeile("Reflexion", minuten, "allein"), "Was kann ich schon?", '<p class="pr-tipp" style="margin:0 0 14px">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' + selbst(saetze) + dazu, "ge-dicht")


def zellmodell(breit=560):
    """Pflanzenzelle aus dem Modell (assets/garden/bilder/zelle) mit Namen an den Teilen"""
    teile = (("Zellkern", 300, 330, 235, 70, "middle"), ("Chloroplast", 765, 185, 690, 70, "middle"), ("Mitochondrium", 1365, 185, 1190, 70, "middle"),
             ("Zellwand", 420, 760, 300, 890, "middle"), ("Zellmembran", 836, 659, 720, 890, "middle"), ("Vakuole", 1010, 470, 1290, 890, "middle"))
    svg = "".join('<path d="M%d %dL%d %d" stroke="#fff" stroke-width="9"/><path d="M%d %dL%d %d" stroke="#1b241d" stroke-width="4"/><circle cx="%d" cy="%d" r="8" fill="#1b241d" stroke="#fff" stroke-width="3"/><text x="%d" y="%d" text-anchor="%s">%s</text>'
                  % ((x, y, a, b + (14 if b < 400 else -44)) * 2 + (x, y, a, b, w, n)) for n, x, y, a, b, w in teile)
    return ('<svg class="ze-modell" viewBox="60 20 1440 890" width="%d" height="%d" role="img" aria-label="Schema einer Pflanzenzelle, oben aufgeschnitten, mit Namen: %s"><image href="../../bilder/modell-pflanzenzelle.webp" x="0" y="0" width="1600" height="900"/><g font-family="Andika, sans-serif" font-size="50" font-weight="700" fill="#1b241d">%s</g></svg>'
            % (breit, breit * 890 // 1440, ", ".join(t[0] for t in teile), svg))


def zeige(ordner, titel, beschreibung, folien, stil="", skript=""):
    seite(ORDNER + ordner, titel, beschreibung, [silben(f) for f in folien], "praes-b7-ze-" + ordner, stil="<style>\n" + DICHT + SATZ + STIL + stil + "</style>\n", skript=skript, ueben=True)
