"""Gemeinsame Bausteine der Reihe Stoffwechsel des Menschen (Bio 7) für die Präsentationen im Garden-Stil.
Fotos liegen in ../bilder/, Nachweis in bilder.json. Übungen: assets/garden/praes-ueben.js."""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 4, "tools"))
from praes_garden import Bilder, seite  # noqa: E402
from praes_uebung import DICHT, SATZ, silben  # noqa: E402

ORDNER = "biologie/klasse-7/stoffwechsel/"
PHASE = "Biologie, Klasse 7, Stoffwechsel"
FOTOS = Bilder("../../bilder", os.path.join(HIER, "bilder.json"))


def nachweis(*namen):
    def eins(n):
        if " " in n:
            return n
        t = FOTOS.nachweis(n)
        for w, namen in (("Zeichnung:", ("magen-schnitt", "speicheldruesen", "zotten-zeichnung")), ("Wandtafel:", ("wandtafel", "verdauung", "verdauung-grau")), ("Röntgenbild:", ("roentgen",)), ("MRT-Film:", ("mrt-aus", "mrt-ein"))):
            if n in namen:
                t = t.replace("Foto:", w, 1)
        return t
    return '<p class="pr-nachweis ge-fest">%s</p>' % " · ".join(dict.fromkeys(eins(n) for n in namen))


# Beschriftung des Magens: Text, Lage des Textes, Ankerart, Linie von, Linie bis (Maße des Bildes 1440 × 942)
TEILE = (("Speiseröhre", 560, 70, "middle", (690, 62), (838, 122)),
         ("Dünndarm", 150, 130, "middle", (150, 148), (150, 262)),
         ("Magenausgang", 20, 640, "start", (150, 600), (222, 438)),
         ("Muskelschicht", 1470, 330, "start", (1462, 322), (1408, 322)),
         ("Falten", 1470, 720, "start", (1462, 712), (1180, 740)))


def magen(pfad="../../bilder/magen-schnitt.webp", farbe="currentColor", groesse=44):
    """Aufgeschnittener Magen (Gray’s Anatomy, 1918) mit deutscher Beschriftung"""
    return ('<svg class="sw-magen" viewBox="0 0 1780 950" role="img" aria-label="Aufgeschnittener Magen. Oben kommt die Speiseröhre an, links geht es durch den Magenausgang in den Dünndarm. Die Wand besteht aus Muskeln, innen liegen Falten.">'
            '<image href="%s" x="0" y="0" width="1440" height="942"/>' % pfad +
            "".join('<path d="M%d %dL%d %d" stroke="%s" stroke-width="4" fill="none"/><circle cx="%d" cy="%d" r="8" fill="%s"/><text x="%d" y="%d" text-anchor="%s" font-size="%d" font-weight="700" fill="%s">%s</text>'
                    % (a + b + (farbe,) + b + (farbe, x, y, art, groesse, farbe, t)) for t, x, y, art, a, b in TEILE) + '</svg>')


# Speicheldrüsen: Text, Lage des Textes, Ankerart, Linie von, Linie bis (Maße des Bildes 960 × 829)
DRUESEN_MUND = (("Ohrspeicheldrüse", -20, 560, "end", (-8, 548), (215, 480)),
                ("Unterkieferdrüse", -20, 760, "end", (-8, 748), (425, 655)),
                ("Unterzungendrüse", 820, 640, "start", (808, 628), (650, 628)),
                ("Zunge", 820, 480, "start", (808, 470), (600, 548)))


def speicheldruesen(pfad="../../bilder/speicheldruesen.webp", farbe="#111", groesse=50):
    """Speicheldrüsen im Kopf (Gray’s Anatomy, 1918), gelb eingefärbt, mit deutscher Beschriftung"""
    rand = round(groesse * 9.4) + 30
    breit = rand + 850 + round(groesse * 9.4)
    return ('<svg class="sw-druesen" viewBox="%d 0 %d 829" role="img" aria-label="Kopf von der Seite, Wange geöffnet. Drei Speicheldrüsen sind gelb: vor dem Ohr, unter dem Unterkiefer und unter der Zunge.">'
            '<rect x="%d" y="0" width="%d" height="829" fill="#fff"/><image href="%s" x="0" y="0" width="960" height="829"/>' % (-rand, breit, -rand, breit, pfad) +
            "".join('<path d="M%d %dL%d %d" stroke="%s" stroke-width="4" fill="none"/><circle cx="%d" cy="%d" r="8" fill="%s"/><text x="%d" y="%d" text-anchor="%s" font-size="%d" font-weight="700" fill="%s">%s</text>'
                    % (a + b + (farbe,) + b + (farbe, x, y, art, groesse, farbe, t)) for t, x, y, art, a, b in DRUESEN_MUND) + '</svg>')


# Darmzotten: Text, Lage des Textes, Linie von, Linie bis (Maße des Bildes 528 × 690)
ZOTTEN = (("Zotte", 560, 60, (550, 48), (440, 60)),
          ("dünne Wand", 560, 150, (550, 138), (486, 138)),
          ("Blutgefäße", 560, 240, (550, 228), (462, 205)),
          ("Lymphgefäß", 560, 330, (550, 318), (440, 290)))


def zotten(pfad="../../bilder/zotten-zeichnung.webp", farbe="#111", groesse=40):
    """Darmzotten mit Blutgefäßen (Gray’s Anatomy, 1918) mit deutscher Beschriftung"""
    breit = 575 + round(groesse * 6.4)
    return ('<svg class="sw-zotten" viewBox="0 0 %d 690" role="img" aria-label="Fünf Zotten nebeneinander, stark vergrößert. Jede sieht aus wie ein Finger. Außen ist eine dünne Wand, innen liegen viele feine Blutgefäße und ein Lymphgefäß.">'
            '<rect width="%d" height="690" fill="#fff"/><image href="%s" x="0" y="0" width="528" height="690"/>' % (breit, breit, pfad) +
            "".join('<path d="M%d %dL%d %d" stroke="#fff" stroke-width="10" fill="none"/><path d="M%d %dL%d %d" stroke="%s" stroke-width="4" fill="none"/><circle cx="%d" cy="%d" r="8" fill="%s" stroke="#fff" stroke-width="3"/><text x="%d" y="%d" font-size="%d" font-weight="700" fill="%s">%s</text>'
                    % (a + b + a + b + (farbe,) + b + (farbe, x, y, groesse, farbe, t)) for t, x, y, a, b in ZOTTEN) + '</svg>')


# Weg der Nahrung: Name, Lage des Textes, Ankerart, Linie von, Linie bis (Maße des Bildes 1128 × 1588)
STATIONEN = (("Mund", 330, 100, "end", (350, 80), (505, 75)),
             ("Speiseröhre", 800, 330, "start", (785, 310), (635, 310)),
             ("Magen", 1010, 640, "start", (995, 640), (800, 740)),
             ("Dünndarm", -60, 1260, "end", (-40, 1240), (330, 1160)),
             ("Dickdarm", 1200, 1220, "start", (1185, 1200), (1055, 1200)),
             ("After", 780, 1612, "start", (765, 1592), (625, 1545)))
DRUESEN = (("Leber", 110, 440, "end", (130, 440), (330, 560)),
           ("Bauchspeicheldrüse", 1010, 850, "start", (995, 850), (850, 895)))


def verdauung(zahlen=False, druesen=False, datei="verdauung", farbe="currentColor", groesse=62, breite="-400 -20 2010 1660"):
    """Verdauungsorgane nach einer Wandtafel von Émile Deyrolle, mit Namen oder mit Zahlen"""
    s = ('<svg class="sw-weg" viewBox="%s" role="img" aria-label="Der Weg der Nahrung durch den Körper: Mund, Speiseröhre, Magen, Dünndarm, Dickdarm, After.">'
         '<image href="../../bilder/%s.webp" x="0" y="0" width="1128" height="1588"/>' % (breite, datei))
    for i, (t, x, y, art, a, b) in enumerate(STATIONEN + (DRUESEN if druesen else ())):
        s += '<path d="M%d %dL%d %d" stroke="%s" stroke-width="5" fill="none"/><circle cx="%d" cy="%d" r="10" fill="%s"/>' % (a + b + (farbe,) + b + (farbe,))
        if zahlen and i < len(STATIONEN):
            mx = a[0] + (-46 if art == "end" else 46)
            s += '<circle cx="%d" cy="%d" r="48" fill="#fff" stroke="%s" stroke-width="5"/><text x="%d" y="%d" text-anchor="middle" font-size="64" font-weight="700" fill="#111">%d</text>' % (mx, a[1], farbe, mx, a[1] + 23, i + 1)
        else:
            s += '<text x="%d" y="%d" text-anchor="%s" font-size="%d" font-weight="700" fill="%s">%s</text>' % (x, y, art, groesse, farbe, t)
    return s + '</svg>'


def mrt(pfad="../../bilder/mrt-%s.webp", linie="#ffb000", groesse=44):
    """Zwei Standbilder aus einem MRT-Film: links ausgeatmet, rechts eingeatmet, das Zwerchfell als Linie"""
    s = '<svg class="sw-mrt" viewBox="0 0 1480 800" role="img" aria-label="Zwei MRT-Bilder vom Brustkorb. Links ausgeatmet: Das Zwerchfell steht hoch, die Lunge ist klein. Rechts eingeatmet: Das Zwerchfell steht tief, die Lunge ist groß.">'
    for x, name, kopf, weg, hoch, lunge in ((0, "aus", "ausgeatmet", "M112 535C160 480 230 462 300 474S420 486 470 486S580 480 628 520", 575, 340), (760, "ein", "eingeatmet", "M112 650C160 585 250 560 330 552S540 545 640 650", 640, 440)):
        s += ('<g transform="translate(%d 0)"><text x="360" y="52" text-anchor="middle" font-size="%d" font-weight="700" fill="currentColor">%s</text><image href="%s" x="0" y="80" width="720" height="720"/><g transform="translate(0 80)">'
              '<path d="%s" fill="none" stroke="#111" stroke-width="16" stroke-linecap="round"/><path d="%s" fill="none" stroke="%s" stroke-width="9" stroke-linecap="round"/>'
              '<g font-size="%d" font-weight="700" fill="#fff" stroke="#111" stroke-width="9" paint-order="stroke" stroke-linejoin="round" text-anchor="middle"><text x="205" y="%d">Lunge</text><text x="500" y="%d">Herz</text><text x="350" y="%d">Zwerchfell</text></g></g></g>'
              % (x, groesse, kopf, pfad % name, weg, weg, linie, groesse, lunge - 60, 405 if x == 0 else 445, hoch)
              )
    return s + "</svg>"


def flasche(namen=True, farbe="currentColor", ballon="#e8505b", groesse=30):
    """Lungenmodell aus einer Flasche: links Ruhe, rechts Haut nach unten gezogen"""
    s = '<svg class="sw-flasche" viewBox="0 0 %d 560" role="img" aria-label="Zwei Flaschen ohne Boden. Oben hängt ein Ballon hinein, unten ist eine Ballonhaut gespannt. Links ist der Ballon klein. Rechts wird die Haut nach unten gezogen, der Ballon ist groß.">' % (960 if namen else 720)
    for x, bal, haut in ((0, "M150 62C148 120 138 150 136 190C134 224 146 240 160 240S186 224 184 190C182 150 172 120 170 62Z", "M62 452Q160 462 258 452"),
                         (360, "M150 62C148 110 92 160 84 240C78 318 118 356 160 356S242 318 236 240C228 160 172 110 170 62Z", "M62 452C110 470 140 520 160 528S210 470 258 452")):
        s += ('<g transform="translate(%d 0)"><path d="M136 58V96C136 130 62 140 62 196V452H258V196C258 140 184 130 184 96V58Z" fill="#8fc4dc" fill-opacity=".22" stroke="%s" stroke-width="5" stroke-linejoin="round"/>'
              '<path d="%s" fill="%s" fill-opacity=".85" stroke="%s" stroke-width="4"/><path d="M132 74V52Q132 44 142 44H178Q188 44 188 52V74" fill="none" stroke="%s" stroke-width="9" stroke-linecap="round"/>'
              '<path d="%s" fill="none" stroke="%s" stroke-width="9" stroke-linecap="round"/><path d="M58 432V460M262 432V460" stroke="%s" stroke-width="9" stroke-linecap="round"/></g>' % (x, farbe, bal, ballon, farbe, ballon, haut, ballon, ballon))
    s += '<path d="M520 540v-6" stroke="%s" stroke-width="5"/>' % farbe
    if namen:
        for t, y, zx, zy in (("Öffnung", 60, 552, 52), ("Flasche", 170, 610, 190), ("Ballon", 280, 594, 262), ("Ballonhaut", 480, 582, 474)):
            s += '<path d="M700 %dL%d %d" stroke="%s" stroke-width="4"/><circle cx="%d" cy="%d" r="7" fill="%s"/><text x="710" y="%d" font-size="%d" font-weight="700" fill="%s">%s</text>' % (y - 10, zx, zy, farbe, zx, zy, farbe, y, groesse, farbe, t)
    return s + "</svg>"


def rollen(liste):
    """Rollenkarten nebeneinander. liste: (Rolle, Auftrag)"""
    return '<ul class="sw-rollen" style="grid-template-columns:repeat(%d,minmax(0,1fr))">' % len(liste) + "".join("<li><b>%s</b>%s</li>" % x for x in liste) + "</ul>"


def saetze(liste):
    """Mehrere Gesprächs- oder Schreibhilfen als große Zeilen"""
    return '<ul class="sw-saetze">' + "".join("<li>%s</li>" % x for x in liste) + "</ul>"


STIL = "<style>\n" + DICHT + SATZ + """.sw-magen { display: block; width: 100%; height: auto; }

.sw-weg { display: block; margin: 0 auto; width: auto; max-width: 100%; height: 470px; }
html.lp-lesen-schmal .pr-folie .sw-weg { width: 100%; height: auto; }
.pr-titelfolie h1 { font-size: 72px; }
.sw-rollen { display: grid; grid-gap: 16px; margin: 0 0 18px; padding: 0; list-style: none; }
.sw-rollen li { padding: 14px 18px; border: 1px solid var(--color-rule); font-size: 23px; line-height: 1.35; }
.sw-rollen b { display: block; margin: 0 0 4px; font-size: 27px; }
.sw-mrt, .sw-flasche { display: block; width: 100%; height: auto; }
.sw-saetze { margin: 0 0 18px; padding: 0; list-style: none; }
.sw-saetze li { padding: 12px 0; border-bottom: 1px solid var(--color-rule); font-size: 28px; line-height: 1.35; }
html.lp-lesen-schmal .pr-folie .sw-rollen { grid-template-columns: 1fr !important; }
.sw-gross .pr-auftrag { font-size: 27px; margin-bottom: 16px; }
.sw-gross .pr-hilfe { margin-bottom: 16px; font-size: 22px; line-height: 1.45; }
"""


def zeige(ordner, titel, beschreibung, folien, spiel, stil=""):
    seite(ORDNER + ordner, titel, beschreibung, [silben(f) for f in folien], "praes-b7-sw-" + ordner, fach="bio", stil=STIL + stil + "</style>\n", ueben=True, spiel=spiel)
