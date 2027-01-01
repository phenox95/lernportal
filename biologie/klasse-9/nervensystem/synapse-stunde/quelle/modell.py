#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, „Die Synapse im Modell“. Schreibt ../modell/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, titel, folie, loesung, qr, bild  # noqa: E402

MASS = (1920, 1080)

G = R.GARDEN
TABELLE = [("die Reihenfolge der Schritte", "die echte Größe: der Spalt ist winzig"), ("dass Transmitter den Spalt überqueren", "das Tempo: in echt dauert es nur Bruchteile einer Sekunde"),
           ("dass Transmitter an Rezeptoren passen", "die Zahl: in echt sind es sehr viele Transmitter")]
MODELL = R.grafik("150 40 1450 850", "Schnitt durch eine Synapse im Modell: links das Endknöpfchen mit Bläschen, dann ein heller Spalt, rechts die nächste Zelle mit Rezeptoren.", R.svgbild(G + "synapse/schnitt.webp", 1600, 900))


def person(name, foto, alt, satz):
    return '<figure class="sm-person">%s<figcaption>%s</figcaption></figure>' % (R.FOTOS.img(foto, alt), R.FOTOS.nachweis(foto)) + '<div class="sm-satz"><b>%s</b><p>%s</p></div>' % (name, satz)


STIL = """<style>
.pr-titel-foto img { object-position: 100% 50%; }
.sm-zwei { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 40px; }
.sm-person { margin: 0; }
.sm-person img { display: block; width: 100%; height: 310px; object-fit: cover; }
.sm-person figcaption { margin-top: 6px; font-size: 15px; }
.sm-satz { margin-top: 14px; }
.sm-satz b { color: var(--color-sonne); font-size: 26px; }
.sm-satz p { margin: 4px 0 0; font-size: 29px; line-height: 1.35; color: var(--color-tinte-ink); }
.sm-paar { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 18px; }
.sm-paar .pr-foto img, .sm-paar .pr-grafik { width: 100%; height: 215px; object-fit: cover; }
html.lp-lesen-schmal .pr-folie .sm-person img { height: auto; }
</style>
"""

FOLIEN = [
    titel(R.PHASE, "Die Synapse im Modell", "Themenfeld 3.6, Nr. 8, Teil 2", '<figure class="pr-titel-foto">%s<figcaption>Unser Modell. Eigene Zeichnung.</figcaption></figure>' % bild(G + "synapse/modell.webp", *MASS, "Modell einer Synapse mit Endknöpfchen, Bläschen und nächster Zelle.")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Sechs Schritte",
          auftrag(1, "<b>Ordne</b> die Schritte an der Synapse: Rezeptoren, Signal am Endknöpfchen, Spalt, Bläschen, neues Signal, Transporter") + wort(["Bläs-chen", "Trans-mit-ter", "Re-zep-tor", "Trans-por-ter"]) + R.VORLESEN +
          loesung("Signal am Endknöpfchen → Bläschen verschmelzen → Transmitter durch den Spalt → an Rezeptoren → neues Signal → Transporter holen Transmitter zurück.")),

    folie("Impuls", kopfzeile("Impuls", 3, "alle, erst still lesen"), "Zwei Vergleiche",
          '<div class="sm-zwei"><div>' + person("Ali", "funke", "Ein lila Blitz springt von einem Gerät mit grünem Licht durch die Luft.", "„An der Synapse springt ein Funke über die Lücke. Wie beim Strom.“") + '</div><div>' +
          person("Sara", "briefkasten", "Ein gelber Briefkasten mit dem Wort Post.", "„An der Synapse ist es wie bei der Post. Ein Brief wird hinübergetragen.“") + '</div></div>', "pr-dunkel"),

    fragenfeld(2, ["Wer hat recht?", "Was passt bei Ali, was bei Sara?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung", kopfzeile("Erarbeitung, Modellkritik", 15, "zu zweit, ein Gerät"), "Was zeigt unser Modell?",
          '<div class="pr-qr-raster"><div>' + auftrag(1, "<b>Beurteile</b> die Vergleiche von Ali und Sara mit dem Modell M1. Nenne je einen Grund.", "●○○") +
          auftrag(2, "<b>Beurteile</b> das Modell M1: Was zeigt es gut? Was zeigt es nicht oder falsch? Nenne zu beidem zwei Punkte (Aufgabe 4).", "●●○") +
          auftrag(3, "<b>Entwickle</b> einen eigenen Vergleich aus dem Alltag für die Synapse. Erkläre, wo er passt und wo nicht.", "●●●") +
          '<p class="pr-hilfe" style="font-size:23px">Denke an Größe, Tempo, Zahl der Transmitter, Farbe und daran, was nach dem Signal mit den Transmittern passiert.</p></div>' + qr(R.ORDNER + "synapse/", "Lernmodul im Portal") + '</div>'),

    folie("Sicherung", kopfzeile("Sicherung", 10, "alle, ins Heft"), "Stärken und Grenzen des Modells",
          auftrag(1, "<b>Vergleiche</b> eure Punkte. Ergänzt die Tabelle im Heft.", klein=True) + '<div class="pr-halb" style="grid-template-columns:380px minmax(0,1fr)"><div class="sm-bilder"><figure class="pr-foto" style="margin:0">' + MODELL + '<figcaption><b>Modell.</b> Eigene Zeichnung.</figcaption></figure>'
          '<figure class="pr-foto" style="margin:8px 0 0;width:225px">' + R.FOTOS.img("synapse-em", "Echte Synapse im Elektronenmikroskop: Endknöpfchen mit vielen kleinen Bläschen.") + '<figcaption><b>Echt.</b> ' + R.FOTOS.nachweis("synapse-em") + '</figcaption></figure></div>'
          '<div><table class="pr-tab"><thead><tr><th style="width:45%">Das Modell zeigt gut …</th><th>Das Modell zeigt nicht oder falsch …</th></tr></thead><tbody>' +
          "".join('<tr class="pr-schritt" data-s="%d"><td style="font-weight:400">%s</td><td>%s</td></tr>' % ((i + 1,) + z) for i, z in enumerate(TABELLE)) + '</tbody></table>'
          '<p class="pr-merk pr-schritt" data-s="4" style="margin-top:16px;font-size:24px">Ein <b>Modell</b> vereinfacht. Es hilft beim Erklären, aber es hat Grenzen. Ein Funke springt nicht über: Transmitter tragen das Signal.</p></div></div>', "", "data-aufbau data-einfach"),

    folie("Transfer", kopfzeile("Transfer", 4, "allein, dann zu zweit"), "Eine Einbahnstraße",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Erkläre</b>, warum das Signal an der Synapse nur in eine Richtung läuft. Schau im Modell, wo die Bläschen und wo die Rezeptoren sitzen.", "●●●") +
          '<p class="pr-hilfe">Die Bläschen liegen nur im … Die Rezeptoren liegen nur an der … Deshalb …</p></div><figure class="pr-foto">' + bild(G + "synapse/modell.webp", *MASS, "Modell einer Synapse.") + '<figcaption>Unser Modell. Eigene Zeichnung.</figcaption></figure></div>'),

    folie("Reflexion", kopfzeile("Reflexion", 3, "allein, Zettel"), "Exit-Ticket",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' + auftrag(1, "<b>Erkläre</b> in zwei Sätzen, wie das Signal über den Spalt kommt.") + '<p class="pr-tipp">Neue Fragen kommen auf die Lernlandkarte.</p>'),
]

R.zeige("synapse-stunde/modell", "Die Synapse im Modell (Bio 9)", "Präsentation Biologie Klasse 9: Vergleiche und Modell der Synapse prüfen, Stärken und Grenzen.", FOLIEN, stil=STIL, direkt=True)
