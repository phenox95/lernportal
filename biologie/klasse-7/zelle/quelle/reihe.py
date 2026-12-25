"""Gemeinsame Bausteine der Reihe Die Zelle (Bio 7) für die Präsentationen im Garden-Stil.
Fotos liegen in ../bilder/ mit Nachweis in bilder.json und entstehen mit tools/zelle-bilder. Übungen: assets/garden/praes-ueben.js."""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 4, "tools"))
from praes_garden import Bilder, auftrag, bild, e, folie, kopfzeile, seite, selbst  # noqa: E402
from praes_uebung import DICHT, FRAGE, SATZ, VORLESEN, aussagen, buch, deck, entdecker, folge, haken, janein, karte, kette, knoepfe, kurz, luecke, lupe, matrix, merksatz, mikroskop, reiter, schreib, silben, wahl, ziel, zwei  # noqa: E402,F401

ORDNER = "biologie/klasse-7/zelle/"
PHASE = "Biologie, Klasse 7, Die Zelle"
GARDEN = "../../../../../assets/garden/bilder/"
FOTOS = Bilder("../../bilder", os.path.join(HIER, "bilder.json"))
ZWIEBEL = 'Foto: Adrian J. Hunter, CC BY-SA 3.0, <a href="https://commons.wikimedia.org/wiki/File:Cells_from_a_red_onion_epidermal_peel.tif" rel="noopener">Wikimedia Commons</a>'
TIERZELLE = 'Tierzelle: OpenOrganelle, HHMI Janelia, <a href="https://openorganelle.janelia.org/" rel="noopener">CC BY 4.0</a>, Ausschnitt'
NERVENZELLE = 'Nervenzelle: eigenes Bild, Zellkörper nach Messdaten von H01, Harvard University und Google, CC BY 4.0'
MODELLBILD = "Zellmodell: eigene Berechnung"
TIERMODELL = 'Tierzelle: berechnet aus Schnittbildern von OpenOrganelle, HHMI Janelia, <a href="https://openorganelle.janelia.org/" rel="noopener">CC BY 4.0</a>'
AUFGABEN = {"Zellwand": "Gibt der Zelle ihre feste Form und schützt sie.", "Zellmembran": "Grenzt die Zelle ab. Bestimmt, welche Stoffe hinein- und hinausgelangen.", "Zellplasma": "Füllt die Zelle aus. Hier laufen viele Vorgänge der Zelle ab.",
            "Vakuole": "Speichert Wasser und gelöste Stoffe. Macht die Zelle fest.", "Zellkern": "Enthält die Erbsubstanz und steuert die Prozesse in der Zelle.", "Chloroplast": "Stellt mit Licht Traubenzucker her (Fotosynthese).", "Mitochondrium": "Gewinnt Energie aus Traubenzucker („Kraftwerk der Zelle“)."}
# Ziffer oder Name steht bei (x, y), die Linie zeigt auf (px, py). Bildpunkte der Zellmodelle, 1600 x 900
PFLANZE = {"Zellwand": (180, 850, 290, 725), "Zellmembran": (720, 850, 836, 659), "Zellplasma": (960, 48, 958, 168), "Vakuole": (650, 48, 700, 325), "Zellkern": (52, 365, 300, 365), "Chloroplast": (1240, 48, 1215, 190), "Mitochondrium": (1500, 60, 1370, 186)}
TIER = {"Zellkern": (330, 48, 530, 440), "Zellmembran": (1540, 60, 1330, 300), "Zellplasma": (1200, 850, 965, 575), "Mitochondrium": (930, 48, 815, 272)}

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
.ze-gl { display: -webkit-flex; display: flex; -webkit-flex-wrap: wrap; flex-wrap: wrap; -webkit-align-items: center; align-items: center; margin: 14px 0; font-size: 24px; font-weight: 700; }
.ze-gl > * { margin: 4px 10px 4px 0; }
.ze-gl i { font-style: normal; font-size: 28px; color: #1F6A19; }
.ze-gl .ub-ziel { display: inline-block; min-width: 196px; height: 52px; }
.ze-gl .ub-ziel .ub-karte, .ze-ueber .ub-ziel .ub-karte { width: 100%; min-height: 0; height: 100%; margin: 0; padding: 0 6px; text-align: center; font-weight: 700; }
.ze-ueber { position: relative; background: #fff; }
.ze-ueber > img, .ze-ueber > svg { display: block; width: 100%; height: auto; }
.ze-ueber .ub-ziel { position: absolute; height: 40px; min-height: 0; padding: 0; margin: -20px 0 0; background: #fff; }
.ze-ueber .ub-ziel .ub-karte { font-size: 19px; }
.ub-ziel:not([data-viele]) .ub-karte { display: block; }
.ze-weiss { padding: 8px; background: #fff; }
.ze-weiss > img, .ze-weiss > svg { display: block; width: 100%; height: auto; }
.ze-modell { display: block; width: 100%; height: auto; }
.ze-link { padding: 18px 22px; background: var(--color-paper-2); }
.ze-karten { display: grid; grid-gap: 18px; }
.ze-karten > div { padding: 14px 18px; background: var(--color-paper-2); }
.ze-karten h3 { margin: 0 0 6px; font-size: 25px; }
.ze-karten p { margin: 0 0 8px; font-size: 20px; line-height: 1.36; }
.ze-karten p:last-child { margin-bottom: 0; }
.ze-karten .pr-niveau { font-size: 18px; }
.pr-dunkel .ze-karten > div { background: rgba(255, 255, 255, .09); }
.ze-text { padding: 14px 20px; background: var(--color-paper-2); font-size: 20px; line-height: 1.38; }
.ze-text p { max-width: none; margin: 0 0 9px; }
.ze-text p:last-child { margin-bottom: 0; }
.ze-vor { display: -webkit-flex; display: flex; -webkit-align-items: center; align-items: center; margin-top: 10px; }
.ze-vor .knopf { margin-right: 14px; min-height: 42px; padding: 4px 16px; font-size: 18px; }
.ze-vor .pr-tipp { margin: 0; }
html.lp-lesen-schmal .pr-folie .ze-ueber .ub-ziel.ub-ziel { height: 26px !important; margin-top: -13px !important; min-width: 0 !important; }
html.lp-lesen-schmal .pr-folie .ze-gl .ub-ziel.ub-ziel { min-width: 190px !important; }
html.lp-lesen-schmal .pr-folie .ze-ueber .ub-ziel .ub-karte { min-height: 0; padding: 0; font-size: 11px; line-height: 1; }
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


def svg(datei, name):
    """Zeichnung aus <stunde>/quelle/<name>.svg, passt zum Arbeitsblatt"""
    return open(os.path.join(os.path.dirname(os.path.abspath(datei)), name + ".svg"), encoding="utf-8").read().replace("\n", "")


def weiss(inhalt, text=""):
    return '<div class="ze-weiss">%s</div>%s' % (inhalt, '<p class="pr-nachweis ge-fest">%s</p>' % text if text else "")


def gleichung(teile):
    """Wortgleichung. teile: "{Wasser}" ist ein Feld zum Füllen, "+" und "→" sind Zeichen, alles andere steht fest da"""
    return '<div class="ze-gl">' + "".join(ziel(x[1:-1], "Feld in der Wortgleichung") if x[0] == "{" else "<i>%s</i>" % x if x in "+→=" else "<span>%s</span>" % x for x in teile) + '</div>'


def ueber(img, felder):
    """Felder zum Beschriften auf einem Bild. felder: (Wort, links in %, Mitte oben in %, Breite in %)"""
    return '<div class="ze-ueber">%s%s</div>' % (img, "".join(ziel(w, "Feld %d" % (i + 1), "left:%s%%;top:%s%%;width:%s%%" % (x, y, b)) for i, (w, x, y, b) in enumerate(felder)))


def vorrat(*woerter):
    return '<div class="ub-vorrat">' + "".join(karte(w) for w in woerter) + '</div>'


def lesetext(absaetze, knopf="", quelle="Eigener Text."):
    """Materialtext mit Vorlese-Knopf"""
    return ('<div class="ze-text ub-lesetext">%s</div>' % "".join("<p>%s</p>" % a for a in absaetze) + ('<div class="ze-vor"><button type="button" class="knopf" data-liest-vor>%s vorlesen</button><p class="pr-tipp">oder: Dein Tandem liest vor. %s</p></div>' % (knopf, quelle) if knopf else ""))


def tabelle(kopf, zeilen, knopf="Lösung zeigen", spalten=()):
    """Tabelle zum Aufdecken: erste Spalte steht fest, die anderen Felder öffnen sich beim Antippen"""
    return ('<div data-aufdeck class="ub-voll"><table class="pr-tab"><thead><tr>%s</tr></thead><tbody>%s</tbody></table><div class="ub-knoepfe"><button type="button" class="knopf ub-alle">%s</button><button type="button" class="knopf ub-neu">Verdecken</button></div></div>'
            % ("".join('<th%s>%s</th>' % (' style="width:%s"' % spalten[i] if i < len(spalten) else "", k) for i, k in enumerate(kopf)), "".join("<tr><td><b>%s</b></td>%s</tr>" % (z[0], "".join("<td>%s</td>" % deck(x) for x in z[1:])) for z in zeilen), knopf))


def prueft(liste, knopf="Prüft die Antwort"):
    """Kriterien für die Klasse, erst nach der eigenen Antwort aufklappen"""
    return '<details class="ze-prueft"><summary>%s</summary>%s</details>' % (e(knopf), haken(liste))


def ich_kann(minuten, saetze, dazu=""):
    return folie("Ich kann", kopfzeile("Reflexion", minuten, "allein"), "Was kann ich schon?", '<p class="pr-tipp" style="margin:0 0 14px">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' + selbst(saetze) + dazu, "ge-dicht")


def zellmodell(breit=560):
    """Pflanzenzelle aus dem Modell (assets/garden/bilder/zelle) mit Namen an den Teilen"""
    teile = (("Zellkern", 300, 330, 235, 70, "middle"), ("Chloroplast", 765, 185, 690, 70, "middle"), ("Mitochondrium", 1365, 185, 1190, 70, "middle"),
             ("Zellwand", 420, 760, 300, 890, "middle"), ("Zellmembran", 836, 659, 720, 890, "middle"), ("Vakuole", 1262, 480, 1290, 890, "middle"))
    svg = "".join('<path d="M%d %dL%d %d" stroke="#fff" stroke-width="9"/><path d="M%d %dL%d %d" stroke="#1b241d" stroke-width="4"/><circle cx="%d" cy="%d" r="8" fill="#1b241d" stroke="#fff" stroke-width="3"/><text x="%d" y="%d" text-anchor="%s">%s</text>'
                  % ((x, y, a, b + (14 if b < 400 else -44)) * 2 + (x, y, a, b, w, n)) for n, x, y, a, b, w in teile)
    return ('<svg class="ze-modell" viewBox="60 20 1440 890" width="%d" height="%d" role="img" aria-label="Schema einer Pflanzenzelle, oben aufgeschnitten, mit Namen: %s"><image href="../../bilder/modell-pflanzenzelle.webp" x="0" y="0" width="1600" height="900"/><g font-family="Andika, sans-serif" font-size="50" font-weight="700" fill="#1b241d">%s</g></svg>'
            % (breit, breit * 890 // 1440, ", ".join(t[0] for t in teile), svg))


def zellschema(name, drauf="", rand=560):
    """Pflanzenzelle aus dem Modell mit Platz links und rechts, drauf: SVG in den Bildpunkten 0..1600 x 0..900"""
    return '<svg class="ze-schema" viewBox="%d 40 %d 850" role="img" aria-label="%s"><rect x="%d" y="40" width="%d" height="850" fill="#EFF1E3"/><image href="../../bilder/modell-pflanzenzelle.webp" x="0" y="0" width="1600" height="900"/>%s</svg>' % (-rand, 1600 + 2 * rand, e(name), -rand, 1600 + 2 * rand, drauf)


def _linie(x, y, px, py):
    return '<path d="M%d %dL%d %d" stroke="#fff" stroke-width="10"/><path d="M%d %dL%d %d" stroke="#1b241d" stroke-width="4"/><circle cx="%d" cy="%d" r="9" fill="#1b241d" stroke="#fff" stroke-width="3"/>' % ((x, y, px, py) * 2 + (px, py))


def zellbild(welt):
    """Bild der Zelle im SVG, welt: pflanze oder tier"""
    return '<image href="%s" x="0" y="0" width="1600" height="900"/>' % ("../../bilder/modell-pflanzenzelle.webp" if welt == "pflanze" else GARDEN + "zelle/tier-3.webp")


def zellziffern(welt, nummern, name):
    """Zellmodell mit Ziffern. nummern: {Teil: Ziffer}"""
    orte = PFLANZE if welt == "pflanze" else TIER
    return '<svg class="ze-modell" viewBox="0 0 1600 900" width="1600" height="900" role="img" aria-label="%s">%s%s</svg>' % (e(name), zellbild(welt), "".join(
        _linie(*orte[t]) + '<circle cx="%d" cy="%d" r="38" fill="#fff" stroke="#1b241d" stroke-width="4"/><text x="%d" y="%d" font-family="Andika, sans-serif" font-size="50" font-weight="700" text-anchor="middle" fill="#1b241d">%d</text>' % (orte[t][:2] + (orte[t][0], orte[t][1] + 17, n)) for t, n in nummern.items()))


def zellnamen(welt, teile, name):
    """Zellmodell mit Namen, teile: ((Teil, Textmitte x, y der Grundlinie), …)"""
    orte = PFLANZE if welt == "pflanze" else TIER
    return '<svg class="ze-modell" viewBox="0 -70 1600 1060" width="1600" height="1060" role="img" aria-label="%s"><rect y="-70" width="1600" height="1060" fill="#EFF1E3"/>%s%s</svg>' % (e(name), zellbild(welt), "".join(
        _linie(x, y + (16 if y < 400 else -52), *orte[t][2:]) + '<text x="%d" y="%d" font-family="Andika, sans-serif" font-size="56" font-weight="700" text-anchor="middle" fill="#1b241d">%s</text>' % (x, y, t) for t, x, y in teile))


def zellpunkte(welt, teile):
    """Für entdecker(): Ziffernpunkte mit Linie. Gibt (SVG, Punkte) zurück"""
    orte = PFLANZE if welt == "pflanze" else TIER
    return zellbild(welt) + "".join(_linie(*orte[t]) for t in teile), [(orte[t][0], orte[t][1], t, AUFGABEN[t]) for t in teile]


def trainer(auftrag_, nachweis_=True):
    """Mikroskop-Trainer mit dem Foto der Zwiebelhaut"""
    return mikroskop(GARDEN + "zelle/zwiebelhaut-%sx.webp").replace("{auftrag}", auftrag_) + ('<p class="pr-nachweis ge-fest">%s. Die Bilder für 4× und 10× sind aus diesem Foto zusammengesetzt.</p>' % ZWIEBEL if nachweis_ else "")


def praeparate():
    return ('<p>Schau dir echte Präparate am Bildschirm an. Du kannst vergrößern und durch die Schärfeebenen gehen. Das ist kostenlos und ohne Anmeldung.</p><p class="ze-link"><a href="https://www.uni-due.de/bioslides" target="_blank" rel="noopener noreferrer"><b>UDE BioSLiDES öffnen</b></a><br>'
            'Virtuelle Mikroskopie der Universität Duisburg-Essen: Präparate von Pflanzen, Tieren und Mikroorganismen</p><p class="pr-tipp">Der Link öffnet eine externe Seite in einem neuen Tab. Inhalte und Datenschutz dieser Seite liegen nicht beim Lernportal.</p>')


def zeige(ordner, titel, beschreibung, folien, stil="", skript="", direkt=False):
    """direkt=True: ältere Stunden, deren Präsentation selbst unter <ordner>/index.html liegt"""
    if direkt:
        folien = [f.replace(GARDEN, GARDEN[3:]).replace("../../bilder/", "../bilder/") for f in folien]
        return seite(ORDNER + ordner, titel, beschreibung, [silben(f) for f in folien], "praes-b7-ze-" + ordner, stil="<style>\n" + DICHT + SATZ + STIL + stil + "</style>\n", skript=skript, ueben=True, direkt=True, zurueck="../../../../biologie/", zurueck_text="Zu Biologie")
    seite(ORDNER + ordner, titel, beschreibung, [silben(f) for f in folien], "praes-b7-ze-" + ordner, stil="<style>\n" + DICHT + SATZ + STIL + stil + "</style>\n", skript=skript, ueben=True)
