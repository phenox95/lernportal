#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, „Wettlauf der Signale“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, selbst, titel, folie, loesung, qr, bild  # noqa: E402

B = "../../bilder/"
G = R.GARDEN


def faser(datei, y, oben=190, hoch=290):
    return '<svg x="0" y="%d" width="1600" height="%d" viewBox="0 %d 1600 %d">%s</svg>' % (y, hoch, oben, hoch, R.svgbild(G + "nervenzelle/" + datei, 1600, 700))


PULS = '<g class="%s"><circle r="46" style="fill:#FFD84D;opacity:.35"/><circle r="26" style="fill:#FFE98A;stroke:#C2331C;stroke-width:7"/></g>'
WETTLAUF = R.grafik("0 0 1720 760", "Zwei Nervenfasern, gleich lang. Auf Faser A ist das Signal kaum gestartet. Auf Faser B ist das Signal schon am Ziel.",
                    '<text x="10" y="46" class="hell" style="font-size:42px"><tspan style="font-weight:700">Nervenfaser A:</tspan> etwa 1 m pro Sekunde</text>' + faser("faser.webp", 66) + PULS % "we-a" +
                    '<text x="10" y="436" class="hell" style="font-size:42px"><tspan style="font-weight:700">Nervenfaser B:</tspan> etwa 100 m pro Sekunde</text>' + faser("nah.webp", 456) + PULS % "we-b" +
                    '<path d="M1604 66 V746" style="stroke:#fff;stroke-width:6;stroke-dasharray:18 12"/><text x="1626" y="416" class="hell fett" style="font-size:42px">Ziel</text>')

STIL = """<style>
/* Film Wettlauf, 6 s: B ist nach 0,4 s am Ziel, A schafft in 5 s nur ein Achtel (Verhältnis 1 : 100). Grundzustand = Endbild */
.we-a { -webkit-transform: translate(212px, 254px); transform: translate(212px, 254px); }
.we-b { -webkit-transform: translate(1590px, 632px); transform: translate(1590px, 632px); }
.pr-film-an .we-a { -webkit-animation: we-a 6s linear both; animation: we-a 6s linear both; }
.pr-film-an .we-b { -webkit-animation: we-b 6s linear both; animation: we-b 6s linear both; }
@-webkit-keyframes we-a { 0%, 16.6% { -webkit-transform: translate(12px, 271px); } 100% { -webkit-transform: translate(212px, 254px); } }
@keyframes we-a { 0%, 16.6% { transform: translate(12px, 271px); } 100% { transform: translate(212px, 254px); } }
@-webkit-keyframes we-b { 0%, 16.6% { -webkit-transform: translate(12px, 625px); } 20% { -webkit-transform: translate(800px, 594px); } 23.3%, 100% { -webkit-transform: translate(1590px, 632px); } }
@keyframes we-b { 0%, 16.6% { transform: translate(12px, 625px); } 20% { transform: translate(800px, 594px); } 23.3%, 100% { transform: translate(1590px, 632px); } }
.we-pfeil { fill: none; stroke: #A8452E; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }
@media (prefers-reduced-motion: reduce) { .we-a, .we-b { -webkit-animation: none !important; animation: none !important; } }
</style>
"""


def pfeil(x0, y0, x1, y1, h):
    return '<path class="we-pfeil" d="M%d %d Q%d %d %d %d"/><path class="we-pfeil" d="M%d %d l-4 -26 M%d %d l-26 -2"/>' % (x0, y0, (x0 + x1) / 2, (y0 + y1) / 2 - h, x1, y1, x1, y1, x1, y1)


OHNE = "".join(pfeil(20 + 78 * i, 128 - 14 * abs(1 - abs(i - 9) / 9.) * 3, 20 + 78 * i + 66, 128 - 14 * abs(1 - abs(i - 9) / 9.) * 3, 44) for i in range(20))
MIT = pfeil(-40, 420, 424, 505, 150) + pfeil(436, 505, 924, 505, 230) + pfeil(936, 505, 1394, 510, 230) + pfeil(1406, 510, 1700, 470, 130)
SICHERUNG = R.grafik("0 0 1600 700", "Oben ein Axon ohne Myelinscheide, viele kleine Pfeile hintereinander. Unten ein Axon mit Myelinscheide, große Bögen springen von Schnürring zu Schnürring.",
                     '<text x="8" y="36" class="fett" style="font-size:36px">ohne Myelinscheide</text>' + faser("faser.webp", 52, 220, 250) + '<g class="pr-s" data-s="1">' + OHNE + '</g>'
                     '<text x="8" y="352" class="fett" style="font-size:36px">mit Myelinscheide</text>' + faser("nah.webp", 368, 170, 330) + '<g class="pr-s" data-s="2">' + MIT + R.name(930, 688, "Schnürring", 930, 545, "middle", 36, ab=(930, 652)) + '</g>', stil="max-height:405px")

FOLIEN = [
    titel(R.PHASE, "Wettlauf der Signale", "Themenfeld 3.6, Nr. 7", '<figure class="pr-titel-foto">%s<figcaption>Eigenes 3D-Modell einer Nervenfaser</figcaption></figure>' % bild(G + "nervenzelle/nah.webp", 1600, 700, "Eine Nervenfaser mit heller Hülle in Abschnitten.")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Schema und Mikroskop",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Nenne</b> zwei Dinge, die das Schema der Nervenzelle zeigt, aber das Mikroskop nicht.") + auftrag(2, "<b>Erkläre</b> in einem Satz, warum ein Schema ein Modell ist.") +
          wort(["My-e-lin-schei-de", "Sig-nal-rich-tung", "Mo-dell", "ver-ein-facht"]) +
          '</div><figure class="pr-foto">' + bild("../../nervenzelle/bilder/nervenzelle-mikroskop.webp", 640, 480, "Gefärbte Nervenzelle im Lichtmikroskop.") + '<figcaption>Im Mikroskop. Foto: MethoxyRoxy, CC BY-SA 2.5, Wikimedia Commons</figcaption></figure></div>' + R.VORLESEN +
          loesung("1 zum Beispiel Myelinscheide, Endknöpfchen, Signalrichtung. 2 Ein Schema vereinfacht die Wirklichkeit und zeigt nur das Wichtige.")),

    folie("Impuls", kopfzeile("Impuls", 3, "alle, erst still schauen"), "Schnecke oder Rennwagen?",
          WETTLAUF.replace('<svg class="pr-grafik"', '<svg class="pr-grafik" style="max-height:410px"') +
          '<p class="pr-gross" style="margin:14px 0 0;font-size:29px">Beide Nervenfasern sind in deinem Körper. <span class="pr-sonne">1 m pro Sekunde ist langsames Gehen. 100 m pro Sekunde sind 360 km/h.</span></p>', "pr-dunkel", "data-film"),

    fragenfeld(2, ["Was überrascht euch?", "Woran könnte der Unterschied liegen?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 14, "zu zweit, ein Gerät"), "Der Wettlauf im Modell",
          '<div class="pr-qr-raster"><div>' + auftrag(1, "<b>Vermute</b> zuerst: Welches Signal kommt zuerst an? Startet dann den Wettlauf in M1 (Aufgabe 1).") + auftrag(2, "<b>Beschreibe</b> deine Beobachtungen. Entscheide in jeder Zeile: ja oder nein (Aufgabe 2).", "●○○") +
          auftrag(3, "<b>Erkläre</b>, warum das Signal mit Myelinscheide schneller am Ziel ist (Aufgabe 3).", "●●○") + '<p class="pr-hilfe">Das Signal springt von … zu …<br>Deshalb …</p></div>' + qr(R.ORDNER + "erregungsleitung/", "Lernmodul im Portal") + '</div>'),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 8, "zu zweit"), "Wenn die Hülle kaputt ist",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Untersuche</b> mit dem Regler in M1: Wie ändert sich die Zeit bei 1, 2 und 4 beschädigten Abschnitten? Notiere die Zeiten (Aufgabe 4).", "●●○") +
          auftrag(2, "<b>Erläutere</b>, welche Folgen das bei Multipler Sklerose für Bewegungen haben kann (Aufgabe 5).", "●●●") + '<p class="pr-hilfe">Das kennt ihr aus Nr. 6: Bei MS greift das Abwehrsystem die Myelinscheiden an.</p></div><figure class="pr-foto">' +
          bild(G + "nervenzelle/krank.webp", 1600, 700, "Axon mit zerstörter Myelinscheide: Stücke der Hülle sind abgebrochen.") + '<figcaption>Zerstörte Myelinscheide. Eigenes 3D-Modell, vereinfacht.</figcaption></figure></div>'),

    folie("Sicherung", kopfzeile("Sicherung", 7, "alle, ins Heft"), "So läuft das Signal durch das Axon", SICHERUNG +
          '<p class="pr-merk pr-schritt" data-s="3" style="margin-top:12px">Ohne Hülle läuft das Signal Stück für Stück. Mit <b>Myelinscheide</b> springt es von <b>Schnürring</b> zu Schnürring. So ist es viel schneller.</p>', "", "data-aufbau data-einfach"),

    folie("Transfer", kopfzeile("Transfer", 4, "allein, dann zu zweit"), "Wie Dominosteine?",
          '<div class="pr-halb"><div><p class="pr-satz">Ein Schüler sagt: „Das Signal im Axon ist wie eine Reihe Dominosteine. Ein Stein stößt den nächsten an.“</p></div><figure class="pr-foto">' + bild(B + "domino.webp", 1100, 462, "Eine Reihe Dominosteine. Vorn sind die Steine umgefallen, hinten stehen sie noch.") + '<figcaption>Eigene 3D-Szene</figcaption></figure></div>' +
          auftrag(1, "<b>Nenne</b> eine Gemeinsamkeit zwischen Dominoreihe und Signal im Axon.", "●○○") + auftrag(2, "<b>Beurteile</b> den Vergleich: Was passt, was passt nicht? Denke an die Myelinscheide und daran, dass ein Axon viele Signale nacheinander leitet.", "●●●")),

    folie("Reflexion", kopfzeile("Reflexion", 3, "allein, Zettel"), "Exit-Ticket",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' + auftrag(1, "<b>Erkläre</b> in zwei Sätzen, warum manche Signale so viel schneller sind als andere.") + '<p class="pr-tipp">Neue Fragen kommen auf die Lernlandkarte.</p>'),
]

R.zeige("erregungsleitung-stunde", "Wettlauf der Signale (Bio 9)", "Präsentation Biologie Klasse 9: Erregungsleitung mit und ohne Myelinscheide.", FOLIEN, stil=STIL)
