#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, „Das Auge: Wie entsteht ein Bild?“. Schreibt ../bild/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, titel, folie, loesung  # noqa: E402

B = "../../bilder/"

G = R.GARDEN

# Impuls: Fenster, Lupe, Papier. Das Bild auf dem Papier ist aus dem Fensterfoto gerechnet (um 180 Grad gedreht, wie durch eine echte Sammellinse)
LUPE = ('<g><path d="M606 470 L600 640" style="stroke:#3A2114;stroke-width:26;stroke-linecap:round"/><path d="M602 472 L597 636" style="stroke:#8A5A34;stroke-width:7;stroke-linecap:round"/>'
        '<rect x="591" y="426" width="30" height="52" rx="6" style="fill:url(#au-ring);stroke:#22302A;stroke-width:2"/><ellipse cx="606" cy="272" rx="50" ry="160" style="fill:url(#au-glas);stroke:#22302A;stroke-width:24"/>'
        '<ellipse cx="606" cy="272" rx="50" ry="160" style="fill:none;stroke:url(#au-ring);stroke-width:18"/><path d="M582 160 C566 220 566 300 578 356" style="fill:none;stroke:#fff;stroke-width:8;stroke-linecap:round;opacity:.75"/></g>')
VERSUCH = R.grafik("0 0 1180 660", "Ein helles Fenster mit einem Baum, davor eine Lupe, dahinter ein Blatt Papier. Auf dem Papier erscheint ein kleines Bild des Fensters. Es steht auf dem Kopf.",
                   '<defs><linearGradient id="au-ring" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7C7F82"/><stop offset=".4" stop-color="#F4F5F6"/><stop offset="1" stop-color="#6A6D70"/></linearGradient>'
                   '<radialGradient id="au-glas"><stop offset="0" stop-color="#DFF3F5" stop-opacity=".5"/><stop offset="1" stop-color="#8FC3CC" stop-opacity=".55"/></radialGradient></defs>' + R.svgbild(B + "fenster.webp", 510, 485, 0, 40) +
                   '<path d="M410 74 L606 116 L606 428 L410 410 Z" style="fill:#FFF6D8;opacity:.13"/>'
                   '<g class="au-papier">' + R.svgbild(B + "papier-scharf.webp", 319, 580, 830, 0) + '<g class="au-weich">' + R.svgbild(B + "papier-unscharf.webp", 319, 580, 830, 0) + '</g></g>' + LUPE +
                   "".join('<text class="hell fett" x="%d" y="645" text-anchor="middle" style="font-size:34px">%s</text>' % t for t in ((225, "Fenster"), (700, "Lupe"), (985, "Papier"))))

STIL = """<style>
/* Film Lupe, 9 s: Das Papier geht vor und zurück, das Bild wird scharf. Grundzustand = scharf */
.au-weich { opacity: 0; }
.pr-film-an .au-papier { -webkit-animation: au-papier 9s ease-in-out both; animation: au-papier 9s ease-in-out both; }
.pr-film-an .au-weich { -webkit-animation: au-weich 9s ease-in-out both; animation: au-weich 9s ease-in-out both; }
@-webkit-keyframes au-papier { 0%, 8% { -webkit-transform: translateX(-130px); } 50%, 56% { -webkit-transform: translateX(30px); } 80%, 100% { -webkit-transform: none; } }
@keyframes au-papier { 0%, 8% { transform: translateX(-130px); } 50%, 56% { transform: translateX(30px); } 80%, 100% { transform: none; } }
@-webkit-keyframes au-weich { 0%, 22% { opacity: 1; } 41%, 43% { opacity: 0; } 50%, 58% { opacity: .8; } 78%, 100% { opacity: 0; } }
@keyframes au-weich { 0%, 22% { opacity: 1; } 41%, 43% { opacity: 0; } 50%, 58% { opacity: .8; } 78%, 100% { opacity: 0; } }
.au-raster { display: grid; grid-template-columns: 850px minmax(0, 1fr); grid-gap: 34px; -webkit-align-items: center; align-items: center; }
.au-liste { list-style: none; margin: 0; padding: 0; font-size: 22px; line-height: 1.3; }
.au-liste li { position: relative; padding: 8px 0 8px 46px !important; border-bottom: 2px solid var(--color-rule); }
.au-liste li > b:first-child { position: absolute; left: 0; top: 6px; width: 32px; height: 32px; border-radius: 50%; background: var(--color-ink); color: #fff; font-size: 19px; line-height: 32px; text-align: center; }
.au-strahl { fill: none; stroke-width: 7; stroke-linejoin: round; stroke-linecap: round; }
.pr-loesung .pr-halb figcaption { font-size: 15px; }
@media (prefers-reduced-motion: reduce) { .au-papier, .au-weich { -webkit-animation: none !important; animation: none !important; } }
</style>
"""

NUMMERN = [(-60, 250, 58, 430), (30, 90, 172, 330), (262, 960, 262, 590), (560, 660, 520, 520), (1090, 60, 800, 330), (1100, 930, 1010, 690)]
AUGE = R.svgbild(G + "auge/schnitt.webp", 1160, 1000)
DO_NOW = R.grafik("-110 0 1290 1010", "Eigene Zeichnung: Schnitt durch das Auge. Sechs Teile sind mit den Nummern 1 bis 6 markiert.",
                  AUGE + "".join(R.nummer(x, y, i + 1, zx, zy, 44) for i, (x, y, zx, zy) in enumerate(NUMMERN)), stil="max-height:470px")

ROT, BLAU = "#C2331C", "#1F5FA8"


def nr(x, y, n):
    return '<circle class="nr" cx="%d" cy="%d" r="38"/><text class="nr-t" x="%d" y="%d" style="font-size:46px">%d</text>' % (x, y, x, y + 16, n)


# Strahlen: rot von oben am Fenster, blau von unten. Beide Bündel gehen durch die Pupille und kreuzen sich im Auge
STRAHLEN = R.grafik("-620 0 1800 1010", "Schnitt durch das Auge mit Lichtstrahlen vom Fenster. Nacheinander erscheinen: Licht bis zur Linse, gebündeltes Licht, kleines Bild auf dem Kopf an der Netzhaut, Lichtsinneszellen, Signal im Sehnerv zum Gehirn.",
                    R.svgbild(B + "fenster.webp", 420, 399, -600, 300) + AUGE +
                    '<g class="pr-s" data-s="1"><path class="au-strahl" style="stroke:%s" d="M-345 345 L56 440 L250 458 M-345 345 L44 500 L250 520"/><path class="au-strahl" style="stroke:%s" d="M-345 655 L56 560 L250 542 M-345 655 L44 500 L250 480"/>' % (ROT, BLAU) + nr(-60, 330, 1) + '</g>'
                    '<g class="pr-s" data-s="2"><path class="au-strahl" style="stroke:%s" d="M250 458 L812 566 M250 520 L812 566"/><path class="au-strahl" style="stroke:%s" d="M250 542 L812 434 M250 480 L812 434"/>' % (ROT, BLAU) + nr(420, 390, 2) + '</g>'
                    '<g class="pr-s" data-s="3">' + R.svgbild(B + "fenster-kopf.webp", 130, 140, 676, 430) + '<rect x="676" y="430" width="130" height="140" style="fill:none;stroke:#111;stroke-width:4"/>' + nr(740, 370, 3) + '</g>'
                    '<g class="pr-s" data-s="4"><path d="M812 430 Q826 500 812 570" style="fill:none;stroke:#F5B62E;stroke-width:20;stroke-linecap:round"/>' + nr(930, 460, 4) + '</g>'
                    '<g class="pr-s" data-s="5"><path d="M868 610 L1090 695 m-46 -44 l46 44 -62 18" style="fill:none;stroke:#111;stroke-width:14;stroke-linecap:round;stroke-linejoin:round"/><text class="fett" x="1090" y="846" text-anchor="middle" style="font-size:52px">zum</text><text class="fett" x="1090" y="904" text-anchor="middle" style="font-size:52px">Gehirn</text>' + nr(1080, 590, 5) + '</g>')
SCHRITTE = ["Das Licht geht durch Hornhaut, Pupille und Linse.", "Hornhaut und Linse bündeln das Licht.", "Auf der Netzhaut entsteht ein kleines Bild. Es steht auf dem Kopf.",
            "Die Lichtsinneszellen wandeln das Licht in Nervensignale um.", "Der Sehnerv leitet die Signale zum Gehirn. Das Gehirn macht daraus das Bild, das wir sehen."]

FOLIEN = [
    titel(R.PHASE, "Das Auge: Wie entsteht ein Bild?", "Themenfeld 3.6, Nr. 3, Teil 2", R.FOTOS.figur("lupe", "Eine Lupe mit Metallring liegt auf einem Holztisch. In der Linse spiegelt sich Licht.", "Lupe.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Sechs Teile",
          '<div class="pr-halb"><div>' + DO_NOW + '</div><div>' + auftrag(1, "<b>Benenne</b> die Teile 1 bis 6. Schreibe ins Heft: 1 = …") + R.VORLESEN +
          loesung("1 Hornhaut, 2 Iris, 3 Linse, 4 Glaskörper, 5 Netzhaut, 6 Sehnerv") + '</div></div>'),

    folie("Impuls", kopfzeile("Impuls", 3, "alle, erst still schauen"), "Das Fenster auf dem Papier",
          '<div class="au-raster"><div>' + VERSUCH + '</div><div><p class="pr-gross" style="font-size:27px">Eine Lupe hängt zwischen Fenster und Papier.</p><p class="pr-gross" style="font-size:27px">Das Papier wird langsam vor und zurück bewegt.</p>'
          '<p class="pr-gross pr-sonne"><b>Schaut genau hin.</b></p><button type="button" class="knopf" data-film-neu>Noch einmal</button></div></div><p class="pr-nachweis">' + R.FOTOS.nachweis("fenster") + '. Bild auf dem Papier aus dem Foto berechnet.</p>', "pr-dunkel", "data-film"),

    fragenfeld(2, ["Was seht ihr auf dem Papier?", "Was überrascht euch?", "Was hat das mit unserem Auge zu tun?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I, Versuch", 12, "zu zweit, Lupe und weißes Blatt"), "Ein Bild mit der Lupe",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Führe</b> den Versuch durch: Verschiebe das Papier, bis das Bild scharf ist.") + auftrag(2, "<b>Beschreibe</b> das Bild: Ist es größer oder kleiner? Steht es richtig herum?", "●○○") +
          auftrag(3, "<b>Ordne</b> zu: Welches Teil des Auges ist die Lupe, welches das Papier?", "●●○") + auftrag(4, "<b>Zeichne</b> zwei Lichtstrahlen: von oben und von unten am Fenster durch die Lupe aufs Papier.", "●●●") + '</div>'
          '<div>' + R.FOTOS.figur("lupe", "Eine Lupe mit Metallring auf einem Holztisch.") + '<p class="pr-tipp">Ohne Lupe: Eine Lupe für alle am Fenster, alle schauen zu. Ohne Sonne geht auch eine helle Lampe.</p></div></div>'),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II, Versuch", 8, "zu zweit"), "Die Pupille beobachten",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Beobachte</b>: Dein Partner hält 10 Sekunden die Hände vor die Augen und öffnet sie dann zum Fenster hin. Schau auf die Pupille.") + auftrag(2, "<b>Beschreibe</b>, was mit der Pupille passiert.", "●○○") +
          auftrag(3, "<b>Erkläre</b> mit dem Wort Iris, warum das wichtig ist.", "●●○") + '<p class="pr-hilfe" style="font-size:23px">Im Hellen wird die Pupille …<br>Die Iris … So kommt … Licht auf die Netzhaut.</p></div>'
          '<div><p class="pr-merk" style="margin-top:0;font-size:23px"><b>Sicher arbeiten:</b> Nie in die Sonne schauen. Nie mit einer Lampe direkt ins Auge leuchten.</p>' +
          loesung('<span class="pr-halb" style="display:grid;grid-gap:12px">' + "".join('<span>%s<small style="display:block;font-size:16px"><b>%s</b> %s</small></span>' % (R.FOTOS.img(n, a), t, R.FOTOS.nachweis(n)) for n, a, t in
                                                                (("iris", "Ein Auge im Hellen: Die schwarze Pupille ist klein.", "Kleine Pupille."), ("pupille-gross", "Ein Auge im Dunkeln: Die schwarze Pupille ist groß.", "Große Pupille."))) + '</span>', "Fotos zum Vergleich, nach dem Versuch") + '</div></div>'),

    folie("Sicherung", kopfzeile("Sicherung", 7, "alle, ins Heft"), "So entsteht ein Bild im Auge",
          '<div class="pr-halb" style="grid-template-columns:700px minmax(0,1fr)"><div>' + STRAHLEN + '<p class="pr-tipp" style="font-size:16px">Eigene Zeichnung, vereinfacht. ' + R.FOTOS.nachweis("fenster") + '</p></div><ol class="au-liste">' +
          "".join('<li class="pr-schritt" data-s="%d"><b>%d</b>%s</li>' % (i + 1, i + 1, s) for i, s in enumerate(SCHRITTE)) + '</ol></div>'
          '<p class="pr-merk pr-schritt" data-s="6" style="margin-top:14px">Wir sehen mit dem Auge <b>und</b> mit dem Gehirn.</p>', "", "data-aufbau data-einfach"),

    folie("Transfer", kopfzeile("Transfer", 4, "allein, dann zu zweit"), "Warum steht die Welt nicht kopf?",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Erkläre</b>, warum wir die Welt richtig herum sehen, obwohl das Bild auf der Netzhaut auf dem Kopf steht.", "●●○") +
          auftrag(2, "<b>Beurteile</b> den Satz: „Das Auge ist eine Kamera.“ Nenne ein Argument dafür und eines dagegen.", "●●●") + wort(["Netz-haut", "Seh-nerv", "Ge-hirn", "um-ge-kehrt"]) + '</div>' + R.FOTOS.figur("kamera", "Eine schwarze Kamera mit großem Objektiv.") + '</div>'),

    folie("Reflexion", kopfzeile("Reflexion", 3, "allein, Zettel"), "Exit-Ticket",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' + auftrag(1, "<b>Ordne</b> die Stationen des Lichts: Netzhaut, Linse, Hornhaut, Sehnerv, Pupille.") +
          '<p class="pr-tipp">Neue Fragen kommen auf die Lernlandkarte.</p>'),
]

R.zeige("auge-stunde/bild", "Das Auge: Wie entsteht ein Bild? (Bio 9)", "Präsentation Biologie Klasse 9: Versuch mit der Lupe, Pupille und Bild auf der Netzhaut.", FOLIEN, stil=STIL, direkt=True)
