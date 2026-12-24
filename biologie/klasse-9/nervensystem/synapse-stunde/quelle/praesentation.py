#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, „Die Synapse“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, selbst, titel, folie, loesung, qr, bild  # noqa: E402

B = "../../bilder/"
G = R.GARDEN

# Film: Fahrt vom Endknöpfchen der ganzen Zelle hinein in den Spalt
def schild(x, y, text, zx, zy, breit):
    return ('<path d="M%d %d L%d %d" style="stroke:#F5B62E;stroke-width:9;fill:none"/><circle cx="%d" cy="%d" r="15" style="fill:#F5B62E"/><rect x="%d" y="%d" width="%d" height="92" rx="12" style="fill:#0E1E17"/>'
            '<text class="hell fett" x="%d" y="%d" text-anchor="middle" style="font-size:60px">%s</text>' % (x, y, zx, zy, zx, zy, x - breit // 2, y - 46, breit, x, y + 20, text))


SPALT = R.grafik("0 0 1920 1080", "Aufnahme im Elektronenmikroskop: rechts ein Endknöpfchen mit vielen kleinen Bläschen, links daneben die nächste Zelle. Dazwischen ist ein schmaler Spalt.",
                 '<g class="sy-zelle">' + R.svgbild(G + "nervenzelle/ganz.webp", 1920, 1080) + '</g><g class="sy-nah">' + R.svgbild(B + "synapse-em.webp", 1920, 1440, 0, -250) +
                 '<g class="sy-namen">' + schild(1560, 120, "Endknöpfchen", 1530, 330, 470) + schild(420, 960, "nächste Zelle", 1010, 740, 450) + schild(1000, 120, "Spalt", 1190, 610, 230) + '</g></g>')

STIL = """<style>
/* Film Spalt, 6,5 s: erst die ganze Zelle, dann Fahrt zum Endknöpfchen, dann die Aufnahme im Elektronenmikroskop. Grundzustand = Spalt */
.sy-zelle { opacity: 0; -webkit-transform-origin: 1800px 575px; transform-origin: 1800px 575px; }
.sy-nah { -webkit-transform-origin: 1190px 600px; transform-origin: 1190px 600px; }
.pr-film-an .sy-namen { -webkit-animation: sy-namen 6.5s both; animation: sy-namen 6.5s both; }
@-webkit-keyframes sy-namen { 0%, 88% { opacity: 0; } 97%, 100% { opacity: 1; } }
@keyframes sy-namen { 0%, 88% { opacity: 0; } 97%, 100% { opacity: 1; } }
.pr-film-an .sy-zelle { -webkit-animation: sy-zelle 6.5s ease-in both; animation: sy-zelle 6.5s ease-in both; }
.pr-film-an .sy-nah { -webkit-animation: sy-nah 6.5s ease-out both; animation: sy-nah 6.5s ease-out both; }
@-webkit-keyframes sy-zelle { 0%, 20% { opacity: 1; -webkit-transform: none; } 56% { opacity: 1; } 62%, 100% { opacity: 0; -webkit-transform: scale(7); } }
@keyframes sy-zelle { 0%, 20% { opacity: 1; transform: none; } 56% { opacity: 1; } 62%, 100% { opacity: 0; transform: scale(7); } }
@-webkit-keyframes sy-nah { 0%, 52% { opacity: 0; -webkit-transform: scale(.6); } 60% { opacity: 1; } 100% { opacity: 1; -webkit-transform: none; } }
@keyframes sy-nah { 0%, 52% { opacity: 0; transform: scale(.6); } 60% { opacity: 1; } 100% { opacity: 1; transform: none; } }
.sy-raster { display: grid; grid-template-columns: 740px minmax(0, 1fr); grid-gap: 32px; -webkit-align-items: center; align-items: center; }
.sy-sicher { display: grid; grid-template-columns: 640px minmax(0, 1fr); grid-gap: 28px; }
.sy-liste { list-style: none; margin: 0; padding: 0; font-size: 23px; line-height: 1.3; }
.sy-liste li { position: relative; padding: 9px 0 9px 46px !important; border-bottom: 2px solid var(--color-rule); }
.sy-liste li b { position: absolute; left: 0; top: 7px; width: 32px; height: 32px; border-radius: 50%; background: var(--color-ink); color: #fff; font-size: 19px; line-height: 32px; text-align: center; }
.sy-pfeil { fill: none; stroke: #A8452E; stroke-width: 12; stroke-linecap: round; stroke-linejoin: round; }
@media (prefers-reduced-motion: reduce) { .sy-zelle, .sy-nah, .sy-namen { -webkit-animation: none !important; animation: none !important; } }
</style>
"""


def punkte(liste):
    return "".join('<circle cx="%d" cy="%d" r="9" style="fill:#F5B62E;stroke:#9A5B0A;stroke-width:2.5"/>' % p for p in liste)


def nr(x, y, n):
    return '<circle class="nr" cx="%d" cy="%d" r="36"/><text class="nr-t" x="%d" y="%d" style="font-size:44px">%d</text>' % (x, y, x, y + 15, n)


REZEPTOR = "".join('<path d="M1118 %d H1078 l-24 -20 M1078 %d l-24 20" style="fill:none;stroke:#2F6FB0;stroke-width:15;stroke-linecap:round;stroke-linejoin:round"/>' % (y, y) for y in (260, 360, 460, 560, 660))
BLASEN = "".join('<path d="M908 %d a46 46 0 1 0 0 72" style="fill:#E9E2F6;stroke:#7B62A3;stroke-width:8"/>%s' % (y - 36, punkte([(866, y - 14), (884, y + 12), (858, y + 16)])) for y in (310, 460, 610))
TRANSPORT = "".join('<rect x="880" y="%d" width="40" height="52" rx="10" style="fill:#6DA06F;stroke:#2F5B33;stroke-width:4"/>' % y for y in (180, 710))
SCHEMA = R.grafik("150 40 1450 850", "Schnitt durch eine Synapse. Nacheinander erscheinen: Signal am Endknöpfchen, Bläschen an der Membran, Transmitter im Spalt, Transmitter an Rezeptoren, neues Signal, Transporter.",
                  R.svgbild(G + "synapse/schnitt.webp", 1600, 900) + REZEPTOR + TRANSPORT +
                  '<g class="pr-s" data-s="1"><path class="sy-pfeil" d="M170 440 H420 m-34 -28 l36 28 -36 28"/>' + nr(280, 372, 1) + '</g><g class="pr-s" data-s="2">' + BLASEN + nr(790, 545, 2) + '</g>'
                  '<g class="pr-s" data-s="3">' + punkte([(940, 300), (966, 336), (950, 420), (990, 452), (960, 520), (998, 566), (944, 610), (984, 640), (1000, 380), (972, 262)]) + '<path class="sy-pfeil" style="stroke-width:8" d="M930 778 H1050 m-22 -18 l22 18 -22 18"/>' + nr(990, 840, 3) + '</g>'
                  '<g class="pr-s" data-s="4">' + punkte([(1052, y) for y in (260, 360, 460, 560, 660)]) + nr(1180, 360, 4) + '</g><g class="pr-s" data-s="5"><path class="sy-pfeil" d="M1200 460 H1500 m-34 -28 l36 28 -36 28"/>' + nr(1350, 392, 5) + '</g>'
                  '<g class="pr-s" data-s="6"><path class="sy-pfeil" style="stroke-width:8" d="M1010 206 H846 m22 -18 l-22 18 22 18"/>' + nr(976, 136, 6) + '</g>')
SCHRITTE = ["Ein elektrisches Signal kommt am Endknöpfchen an.", "Bläschen verschmelzen mit der Membran.", "Transmitter wandern durch den Spalt.", "Transmitter docken an Rezeptoren an.", "In der nächsten Zelle entsteht ein neues Signal.", "Transporter holen die Transmitter zurück."]

FOLIEN = [
    titel(R.PHASE, "Die Synapse", "Themenfeld 3.6, Nr. 8, Teil 1", R.FOTOS.figur("synapse-em", "Schwarz-weiße Aufnahme: ein großes, rundes Zellende mit vielen kleinen Bläschen, daneben andere Zellen.", "Menschliches Gehirn im Elektronenmikroskop, sehr stark vergrößert.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Myelinscheide und Schnürring",
          auftrag(1, "<b>Erkläre</b>, warum ein Signal im Axon mit Myelinscheide schneller ist als ohne.") + wort(["My-e-lin-schei-de", "Schnür-ring", "sprin-gen"]) + R.VORLESEN +
          loesung("Das Signal springt von Schnürring zu Schnürring. Es läuft nicht Stück für Stück. Deshalb ist es schneller.")),

    folie("Impuls", kopfzeile("Impuls", 3, "alle, erst still schauen"), "Eine Lücke",
          '<div class="sy-raster"><div>' + SPALT + '</div><div><p class="pr-gross" style="font-size:28px">Im Elektronenmikroskop sieht man: Das Endknöpfchen berührt die nächste Zelle nicht.</p><p class="pr-gross" style="font-size:28px">Der Spalt ist rund 2.000-mal dünner als ein Haar.</p>'
          '<p class="pr-gross pr-sonne"><b>Trotzdem kommt das Signal an.</b></p><button type="button" class="knopf" data-film-neu>Noch einmal</button><p class="pr-nachweis" style="margin-top:14px">' + R.FOTOS.nachweis("synapse-em") + '</p></div></div>', "pr-dunkel", "data-film"),

    fragenfeld(2, ["Was überrascht euch?", "Was wisst ihr schon über das Endknöpfchen?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung", kopfzeile("Erarbeitung", 16, "zu zweit, ein Gerät"), "Der Synapsen-Baukasten",
          '<div class="pr-qr-raster"><div>' + auftrag(1, "<b>Ordne</b> die Schritte an der Synapse. Sage erst vorher, dann prüfe mit dem Modell M1 (Aufgabe 1).", "●○○") + auftrag(2, "<b>Beschreibe</b>, wie das Signal über den Spalt kommt. Nutze den Wortspeicher (Aufgabe 2).", "●●○") +
          auftrag(3, "<b>Entscheide</b> bei jeder Aussage: stimmt oder stimmt nicht. Teste dazu das Modell (Aufgabe 3).", "●●○") + wort(["Bläs-chen", "Trans-mit-ter", "Re-zep-tor", "sy-nap-ti-scher Spalt", "Trans-por-ter"]) +
          '<p class="pr-tipp">Teil 2 „Stoff X“ im Lernmodul kommt später in der Reihe.</p></div>' + qr(R.ORDNER + "synapse/", "Lernmodul im Portal") + '</div>'),

    folie("Sicherung", kopfzeile("Sicherung", 10, "alle, ins Heft"), "Vom Endknöpfchen zur nächsten Zelle",
          '<div class="sy-sicher"><div>' + SCHEMA + '<p class="pr-tipp" style="margin-top:8px;font-size:17px">Eigene Zeichnung, vereinfacht. <a href="../../../../../werkzeuge/synapse/" target="_blank" rel="noopener">Film und Modell zur Synapse</a></p></div><ol class="sy-liste">' +
          "".join('<li class="pr-schritt" data-s="%d"><b>%d</b>%s</li>' % (i + 1, i + 1, s) for i, s in enumerate(SCHRITTE)) + '</ol></div>'
          '<p class="pr-merk pr-schritt" data-s="7" style="margin-top:14px">An der <b>Synapse</b> wird das elektrische Signal zu einem Stoff-Signal (Transmitter) und dann wieder zu einem elektrischen Signal.</p>', "", "data-aufbau data-einfach"),

    folie("Reflexion", kopfzeile("Reflexion", 3, "allein"), "Unsere Frage und ich",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' + selbst(("Ich kann die Teile einer Synapse <b>benennen</b>.", "Ich kann die Schritte an der Synapse in der richtigen Reihenfolge <b>beschreiben</b>.")) + '<p class="pr-tipp">Das ist nur für dich.</p>'),
]

R.zeige("synapse-stunde", "Die Synapse (Bio 9)", "Präsentation Biologie Klasse 9: Wie das Signal über den synaptischen Spalt kommt.", FOLIEN, stil=STIL)
