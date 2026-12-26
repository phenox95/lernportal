#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Kennzeichen des Lebendigen. Schreibt ../index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

F = "https://www.flickr.com/photos/"
OBJEKTE = (("Stein", "stein", "Ein großer Stein auf einer Wiese"), ("Zimmerpflanze", "zimmerpflanze", "Eine Zimmerpflanze im Topf"), ("Katze", "katze", "Eine Katze"), ("Same", "same", "Bohnensamen in einer Hand"),
           ("Feuer", "feuer", "Ein Feuer in einem Feuerkorb"), ("Virus", "virus", "Modell eines Virus: Kugel mit Stacheln"), ("Roboter", "roboter", "Ein weißer Roboter"), ("Wolke", "wolke", "Eine kleine Wolke am blauen Himmel"))
QUELLEN = (("Stein", "KurtClark", F + "kdavidclark/4438696208"), ("Zimmerpflanze", "eurok", F + "21025851@N00/2169195446"), ("Feuer", "Wesley Fryer", F + "wfryer/6704103585"), ("Roboter", "Anna Lagercrantz", F + "smakfull/297976530"), ("Wolke", "daveynin", F + "daveynin/8186181663"),
           ("Katze", "Astra", "https://www.inaturalist.org/observations/53244978"), ("Same", "Alejandro Alfredo Aguirre", "https://www.inaturalist.org/observations/92988921"))
KENNZEICHEN = ("Stoffwechsel", "Wachstum", "Bewegung", "Reizbarkeit", "Fortpflanzung")


def b(n, alt=""):
    w, h = (720, 540) if n == "zimmerpflanze" else (640, 440)
    return bild("bilder/%s.webp" % n, w, h, alt)


def nachweis(*namen):
    q = [[x for x in teil if not namen or x[0] in namen] for teil in (QUELLEN[:5], QUELLEN[5:])]
    return '<p class="pr-nachweis ge-fest">Fotos: %s, CC BY 2.0, Flickr · %s, CC BY 4.0, iNaturalist · Virus: eigenes Modell</p>' % tuple(", ".join('%s <a href="%s" rel="noopener">%s</a>' % (n, s, u) for n, u, s in t) for t in q)


STIL = """
.ke-acht { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 14px; }
.ke-acht div { position: relative; background: #fff; }
.ke-acht img { display: block; width: 100%; height: 206px; object-fit: cover; }
.ke-acht p { margin: 0; padding: 5px 12px; background: var(--color-tinte-kopf); font-size: 21px; font-weight: 700; color: #072311; }
.ge-zwei .ke-acht img { height: 176px; }
.ke-sort .ub-vorrat { min-height: 0; }
.ke-sort .ub-karte { width: 126px; margin: 0 8px 8px 0; padding: 0; text-align: center; font-size: 17px; font-weight: 700; }
.ke-sort .ub-karte img { display: block; width: 100%; height: 72px; object-fit: cover; pointer-events: none; }
.ke-felder { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 16px; }
.ke-felder > div { padding: 0; }
.ke-felder h3 { margin: 0 0 6px; font-size: 24px; }
.ke-felder .ub-ziel { display: -webkit-flex; display: flex; -webkit-flex-wrap: wrap; flex-wrap: wrap; -webkit-align-content: flex-start; align-content: flex-start; padding: 10px 0 0 10px; }
.ke-klein .ke-felder .ub-ziel { min-height: 372px; }
.ke-gross .ke-felder .ub-ziel { min-height: 250px; }
.ke-gross .ub-karte { width: 133px; }
.ke-klein .ub-karte { width: 118px; font-size: 15px; }
.ke-fuenf { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); grid-gap: 16px; margin-top: 26px; }
.ke-fuenf > div { padding: 16px; background: var(--color-paper-2); }
.ke-fuenf h3 { margin: 0 0 14px; font-size: 24px; }
.ke-fuenf p { margin: 0 0 6px; font-size: 18px; }
.ke-tab td { width: 50%; padding: 6px; vertical-align: top; }
.ke-matrix .pr-auftrag { font-size: 20px; }
html.lp-lesen-schmal .pr-folie .ke-acht img, html.lp-lesen-schmal .pr-folie .ub-karte img { height: 80px !important; width: 100% !important; }
html.lp-lesen-schmal .pr-folie .ke-felder.ke-felder { grid-template-columns: repeat(3, minmax(0, 1fr)) !important; grid-gap: 6px; }
html.lp-lesen-schmal .pr-folie .ke-felder .ub-ziel.ub-ziel { min-height: 210px !important; padding: 4px 0 0 4px; }
html.lp-lesen-schmal .pr-folie .ke-felder .ub-karte { width: 90%; }
"""


def sortieren(cls, text="", knopf='<div class="ub-knoepfe"><button type="button" class="knopf ub-neu">Neu</button></div>'):
    vorrat = '<div class="ub-vorrat">' + "".join(R.karte(b(d) + n, n) for n, d, _ in OBJEKTE) + '</div>'
    felder = '<div class="ke-felder">' + "".join('<div><h3>%s</h3>%s</div>' % (z, R.ziel("", "Feld: " + z, viele=True)) for z in ("lebt", "lebt nicht", "strittig")) + '</div>'
    return '<div data-ablegen class="ke-sort %s">%s</div>' % (cls, R.zwei(text + vorrat + knopf, felder, "560px minmax(0,1fr)") if text else vorrat + felder + knopf)


FOLIEN = [
    titel(R.PHASE, "Kennzeichen des Lebendigen", "Stunde 1 der Reihe Die Zelle", '<figure class="pr-titel-foto">%s<figcaption>Bohnensamen. Foto: <a href="%s" rel="noopener">Alejandro Alfredo Aguirre</a>, CC BY 4.0, iNaturalist</figcaption></figure>' % (b("same", "Bunte Bohnensamen in einer Hand"), QUELLEN[6][2])),

    folie("Impuls", kopfzeile("Impuls", 0, "alle"), "Was lebt? Was lebt nicht?", '<div class="ke-acht ub-raster-2">' + "".join('<div>%s<p>%s</p></div>' % (b(d, a), n) for n, d, a in OBJEKTE) + '</div>' + nachweis(), "ge-dicht pr-dunkel"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Welche Frage stellt sich euch?"]),

    folie("Zuordnen", kopfzeile("Erarbeitung I", 5, "allein, still"), "Lebt es oder lebt es nicht?", sortieren("ke-klein", auftrag(1, "<b>Ordne</b> die acht Objekte für dich allein ein: „lebt“, „lebt nicht“ oder „strittig“.", "●○○ D") + auftrag(2, "<b>Benenne</b> zu jedem Objekt ein Merkmal, das deine Entscheidung stützt.", "●●○ E") +
          '<p class="pr-hilfe" style="margin-bottom:12px"><b>Satzanfänge:</b> Ich entscheide „lebt“, weil das Objekt … · Ich bin unsicher bei …, weil …</p>'), "ge-dicht"),

    folie("Vergleichen", kopfzeile("Erarbeitung I", 11, "in der Gruppe"), "Einigt euch in der Gruppe", R.zwei(auftrag(1, "<b>Vergleicht</b> eure Einzelergebnisse in der Gruppe.") + auftrag(2, "<b>Einigt</b> euch auf eine gemeinsame Zuordnung.") + auftrag(3, "<b>Stellt</b> eure fünf wichtigsten Merkmale <b>dar</b>.") + '<p class="pr-hilfe"><b>Uneinig?</b> Nutzt das Feld „strittig“.</p>',
          '<div class="ke-acht" style="grid-template-columns:repeat(2,minmax(0,1fr))">' + "".join('<div>%s<p style="background:var(--color-paper-2);color:inherit">%s</p></div>' % (b(d, a), n) for n, d, a in OBJEKTE if d in ("same", "feuer", "virus", "roboter")) + '</div>' + nachweis("Same", "Feuer", "Roboter"), "minmax(0,1fr) 560px")),

    folie("Unsere Zuordnung", kopfzeile("Sicherung, Zuordnung", 10, "alle"), "Unsere Zuordnung", sortieren("ke-gross", knopf='<div class="ub-knoepfe"><button type="button" class="knopf ub-neu">Neu</button><span class="pr-tipp" style="margin:0 0 0 14px">Sortiert gemeinsam. Besprecht die strittigen Karten.</span></div>'), "ge-dicht"),

    folie("Fünf Kennzeichen", kopfzeile("Erarbeitung II", 8, "alle"), "Die fünf Kennzeichen des Lebendigen", auftrag(1, "<b>Ordne</b> den Fachbegriffen die Alltagsbegriffe aus dem Tafelbild zu.", "●○○ D") + '<div class="ke-fuenf">' + "".join('<div><h3>%s</h3><p>Alltagsbegriff:</p>%s</div>' % (k, R.schreib("Alltagsbegriff zu " + k, "Eintippen", 130)) for k in KENNZEICHEN) + '</div>', "ge-dicht"),

    folie("Kennzeichen-Check", kopfzeile("Erarbeitung II", 6, "zu zweit"), "Welche Kennzeichen treffen zu?", auftrag(1, "<b>Prüfe</b>, welche Kennzeichen zutreffen. Tippe die Felder an. <b>Vergleiche</b> die Summen. Bei manchen Objekten gibt es keine eindeutige Antwort.", "●●○ E") +
          R.matrix(("Objekt", "Stoff&shy;wechsel", "Wachs&shy;tum", "Bewe&shy;gung", "Reiz&shy;barkeit", "Fort&shy;pflanzung", "Summe"), [b(d) + n for n, d, _ in OBJEKTE]), "ge-dicht ke-matrix"),

    folie("Kriterien", kopfzeile("Sicherung, Kriterien", 10, "alle"), "Warum war die Zuordnung so schwer?", R.FRAGE + auftrag(1, "<b>Erörtere</b>, warum die Zuordnung bei Same, Feuer, Virus und Roboter besonders schwerfiel.", "●●● F") +
          '<table class="pr-tab ke-tab"><thead><tr><th>Unsere Kriterien</th><th>Strittige Fälle</th></tr></thead><tbody>' + "".join('<tr><td>%s</td><td>%s</td></tr>' % (R.schreib("Kriterium %d" % i, "", 66), R.schreib("Strittiger Fall %d" % i, "", 66)) for i in range(1, 5)) + '</tbody></table>', "ge-dicht"),

    R.merksatz(4, "allein, dann am Board", "Ob etwas lebt, erkennt man nicht immer auf den ersten Blick. Biologinnen und Biologen prüfen fünf Kennzeichen: " + "{%s}, {%s}, {%s}, {%s} und {%s}" % (("|".join(KENNZEICHEN),) * 5) + ". Ein Lebewesen zeigt {alle} fünf Kennzeichen.",
               ("Wachstum", "einige", "Reizbarkeit", "Farbe", "Stoffwechsel", "alle", "Fortpflanzung", "Bewegung"), titel_="Merksatz: Was lebt?", aufgabe="<b>Ergänze</b> den Merksatz. Schreibe ihn danach ins Heft. Zwei Wörter passen nicht.", niveau="●○○ D").replace('class="mi-satz"', 'class="mi-satz" style="font-size:25px;line-height:2.2"'),

    folie("Ausblick und Hausaufgabe", kopfzeile("Ausblick", 5, "alle"), "Ausblick und Hausaufgabe", R.zwei('<h3>Hausaufgabe</h3>' + auftrag(1, "<b>Nenne</b> ein Beispiel aus deinem Alltag, bei dem du unsicher wärst, ob es lebt.", "●○○ D") + auftrag(2, "<b>Erläutere</b> deine Unsicherheit in ein bis zwei Sätzen.", "●●○ E") + '<p class="pr-hilfe" style="margin-top:34px"><b>Nächste Stunde:</b> Wie hat man die Zelle entdeckt?</p>',
          R.foto("kork-hooke", "Alte Zeichnung von dünnen Korkscheiben mit vielen kleinen Kammern", "Zeichnung von Robert Hooke, 1665") + R.nachweis("kork-hooke"), "minmax(0,1fr) 380px")),

    R.ich_kann(2, ("Ich kann Merkmale <b>nennen</b>, an denen man Lebendiges erkennt.", "Ich kann die fünf Kennzeichen des Lebendigen <b>nennen</b>.", "Ich kann <b>begründen</b>, warum Virus, Same oder Feuer schwierige Fälle sind.")),
]

R.zeige("kennzeichen-des-lebendigen", "Kennzeichen des Lebendigen (Bio 7)", "Präsentation Biologie Klasse 7: Was lebt, was lebt nicht? Die fünf Kennzeichen des Lebendigen.", FOLIEN, STIL, direkt=True)
