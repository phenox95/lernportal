#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Mikroskopieren leicht gemacht. Schreibt ../index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

# Feld (links in %, Mitte in %, Breite in %) und Punkt am Gerät in Bildpunkten 810 x 686, Bild unten auf 660 beschnitten
TEILE = (("Okular", 72, 6, 27, ((455, 30),)), ("Objektivrevolver", 1, 24, 27, ((292, 188),)), ("Objektiv", 1, 38, 27, ((262, 232),)), ("Objekttisch", 1, 49, 27, ((236, 305),)), ("Blende", 1, 60, 27, ((306, 343),)), ("Lampe", 1, 71, 27, ((312, 450),)),
         ("Stativ", 72, 38, 27, ((536, 265),)), ("Grob- und Feintrieb", 72, 56, 27, ((528, 360), (472, 431))), ("Fuß", 72, 78, 27, ((555, 560),)))


def geraet():
    w, h = 810, 660
    linien = "".join('<path d="M%.0f %.0fL%d %d" stroke="#fff" stroke-width="6"/><path d="M%.0f %.0fL%d %d" stroke="#1b241d" stroke-width="2.6"/><circle cx="%d" cy="%d" r="6" fill="#1b241d" stroke="#fff" stroke-width="2.4"/>' % (((x + (b if x < 50 else 0)) * w / 100, y * h / 100, px, py) * 2 + (px, py))
                     for _, x, y, b, orte in TEILE for px, py in orte)
    return '<svg viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="Lichtmikroskop mit neun Linien zu den Bauteilen"><image href="../../bilder/mikroskop.webp" width="810" height="686"/>%s</svg>' % (w, h, w, h, linien)


STIL = """
.mg-gross { height: 520px; overflow: hidden; background: #fff; }
.mg-gross img { display: block; width: 100%; height: auto; }
.ze-ueber .ub-ziel .ub-karte { padding: 0 2px; font-size: 16px; white-space: nowrap; }
.pr-folie[data-einfach] .mg-fragen .pr-schritt { max-width: none; margin: 0 0 18px; padding: 0 0 18px; border-bottom: 2px solid rgba(255, 255, 255, .3); font-size: 30px; }
.mg-folge .ub-schritt { min-height: 84px; }
html.lp-lesen-schmal .pr-folie .mg-gross { height: auto !important; }
html.lp-lesen-schmal .pr-folie .ze-ueber .ub-ziel .ub-karte { font-size: 9px; }
"""

FOLIEN = [
    titel(R.PHASE, "Mikroskopieren leicht gemacht", "Stunde 4 der Reihe Die Zelle", R.FOTOS.figur("mikroskop", "Ein Lichtmikroskop steht auf einem Tisch", "", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:62px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Zellen sichtbar machen", R.zwei(auftrag(1, "<b>Nenne</b> zwei Zellen, die man nur mit dem Mikroskop sehen kann.", "●○○ D") + R.VORLESEN + R.kurz("Zum Beispiel: Bakterium (1–10 µm), rote Blutzelle (ca. 7 µm), Mycoplasma (0,1–1 µm). Das Straußenei (ca. 15 cm) sieht man dagegen ohne Mikroskop.", "Lösung zeigen"),
          R.foto("strausseneier", "Straußeneier", "Straußeneier") + R.nachweis("strausseneier"), "minmax(0,1fr) 420px")),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Ein Gerät aus dem Fachraum", R.zwei('<div class="mg-gross">%s</div>' % R.FOTOS.img("mikroskop", "Ein Lichtmikroskop auf einem Tisch"), '<div class="mg-fragen">' + "".join('<p class="pr-schritt" data-s="%d">%s</p>' % x for x in ((1, "Was fällt euch auf?"), (2, "Was überrascht euch?"), (3, "Welche Frage stellt sich euch?"))) + '</div>' + R.nachweis("mikroskop"), "660px minmax(0,1fr)"), "ge-dicht pr-dunkel", "data-aufbau data-einfach"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Welche Frage stellt sich euch?"]),

    folie("Bauteile", kopfzeile("Erarbeitung 1", 8, "zu zweit"), "Die Bauteile des Mikroskops", '<div data-ablegen>' + R.zwei(R.ueber(geraet(), [t[:4] for t in TEILE]), auftrag(1, "<b>Beschrifte</b> die Bauteile des Mikroskops. Ziehe die Wörter in die Felder oder tippe sie an.", "●○○ D") + R.vorrat("Fuß", "Stativ", "Objektiv", "Okular", "Blende", "Objekttisch", "Objektivrevolver", "Lampe", "Grob- und Feintrieb") + R.knoepfe(True) + R.nachweis("mikroskop"), "650px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Bedienung", kopfzeile("Erarbeitung 2", 6, "zu zweit"), "Das Mikroskop richtig bedienen", '<div class="mg-folge">' + auftrag(2, "<b>Bringe</b> die Hinweise zur Bedienung in die richtige Reihenfolge. Tippe sie der Reihe nach an.", "●●○ E") + R.folge((
        (4, "Stelle mit Grobtrieb und Feintrieb scharf. Mit der Blende regelst du Helligkeit und Kontrast."), (1, "Trage das Mikroskop mit beiden Händen am Stativ und am Fuß."), (6, "Schalte die Lampe aus und ziehe vorsichtig den Stecker. Trage das Mikroskop in den Schrank und säubere den Arbeitsplatz."),
        (3, "Beginne immer mit der kleinsten Vergrößerung, also mit dem kürzesten Objektiv."), (5, "Stelle den Objektivrevolver erst auf das nächstgrößere Objektiv, wenn das Bild in der Vergrößerung davor scharf ist."), (2, "Lege den Objektträger mit dem Objekt auf den Objekttisch.")), loesen=True) + '</div>', "ge-dicht"),

    folie("Mikroskop-Trainer", kopfzeile("Erarbeitung 2", 5, "zu zweit"), "Mikroskop-Trainer", R.trainer(auftrag(3, "<b>Wende</b> die Hinweise <b>an</b>: <b>Stelle</b> das Zwiebelhäutchen scharf. Beginne mit dem kleinsten Objektiv.", "●●○ E")), "ge-dicht"),

    folie("Mehr Präparate", kopfzeile("Vertiefung", 0, "freiwillig"), "Mehr Präparate erkunden", R.zwei(R.praeparate(), R.foto("seerose-querschnitt", "Querschnitt durch ein Seerosenblatt unter dem Mikroskop", "Seerose, Querschnitt") + R.nachweis("seerose-querschnitt"), "minmax(0,1fr) 460px")),

    R.ich_kann(2, ("Ich kann die Bauteile eines Mikroskops <b>benennen</b>.", "Ich kann die Hinweise zur Bedienung in der richtigen Reihenfolge <b>nennen</b>.", "Ich kann mit dem kleinsten Objektiv <b>beginnen</b> und das Bild scharf <b>stellen</b>.")),
]

R.zeige("mikroskopieren-leicht-gemacht", "Mikroskopieren leicht gemacht (Bio 7)", "Präsentation Biologie Klasse 7: Bauteile des Mikroskops, richtige Bedienung und ein Mikroskop-Trainer.", FOLIEN, STIL, direkt=True)
