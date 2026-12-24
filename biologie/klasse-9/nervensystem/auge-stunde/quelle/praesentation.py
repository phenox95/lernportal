#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, Stunde 3, Teil 1 „Das Auge: Bau“. Schreibt ../praesentation/index.html"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, selbst, titel, folie, loesung, qr, bild  # noqa: E402

B = "../../bilder/"
G = R.GARDEN

IMPULS = '<div class="pr-halb">' + R.FOTOS.figur("kamera", "Eine schwarze Kamera mit großem Objektiv.", "Kamera.") + R.FOTOS.figur("auge-foto", "Ein braunes Auge, ganz nah.", "Auge.") + '</div>'
KAMERA = R.grafik("0 0 1024 620", "Foto einer Kamera mit Namen: Linse vorn im Objektiv, Blende im Objektiv, Sensor innen im Gehäuse.",
                  '<rect width="1024" height="620" style="fill:#d9d6d3"/>' + R.svgbild(B + "kamera.webp", 1024, 600) +
                  R.name(150, 90, "Linse", 520, 370, "start", 46) + R.name(560, 604, "Blende (im Objektiv)", 610, 350, "middle", 40) + R.name(1000, 540, "Sensor (innen)", 800, 270, "end", 40, ab=(870, 500)))

# Namen am Schnitt (1160 × 1000); erscheinen mit der Tabellenzeile
TEILE = [("Hornhaut", "schützt, bricht das Licht", (-108, 250, "Hornhaut", 58, 430, "start")),
         ("Iris mit Pupille", "regelt, wie viel Licht ins Auge fällt", (10, 60, "Iris", 172, 330, "start")),
         ("Linse", "bündelt das Licht auf der Netzhaut", (250, 975, "Linse", 262, 590, "middle")),
         ("Glaskörper", "hält das Auge in Form", (560, 660, "Glaskörper", 520, 520, "middle")),
         ("Netzhaut", "Lichtsinneszellen wandeln Licht in Nervensignale um", (1140, 70, "Netzhaut", 800, 330, "end")),
         ("Sehnerv", "leitet die Signale zum Gehirn", (1150, 985, "Sehnerv", 1010, 690, "end"))]
SCHNITT = R.grafik("-110 0 1290 1010", "Eigene Zeichnung: Schnitt durch das Auge mit Hornhaut, Iris, Linse, Glaskörper, Netzhaut und Sehnerv. Das Licht kommt von links.",
                   R.svgbild(G + "auge/schnitt.webp", 1160, 1000) + "".join('<g class="pr-s" data-s="%d">%s</g>' % (i + 1, R.name(x, y, t, zx, zy, a, 46, ab=(x + (70 if a == "start" else -90 if a == "end" else 0), y + 14 if zy > y else y - 44)))
                                                                             for i, (n_, f_, (x, y, t, zx, zy, a)) in enumerate(TEILE)), stil="max-height:470px")

FOLIEN = [
    titel(R.PHASE, "Das Auge: Bau", "Themenfeld 3.6, Nr. 3, Teil 1", R.FOTOS.figur("iris", "Eine grün-braune Iris mit schwarzer Pupille, ganz nah.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Das Sinnesorgan Auge",
          auftrag(1, "<b>Nenne</b> die Reizart, die das Auge aufnimmt, und seine Sinneszellen.") + auftrag(2, "<b>Beschreibe</b> in einem Satz, was eine Sinneszelle mit dem Reiz macht.") + wort(["Reiz-art", "Licht-sin-nes-zel-len", "Ner-ven-sig-nal"]) + R.VORLESEN +
          loesung("1 Licht, Lichtsinneszellen. 2 Die Sinneszelle wandelt den Reiz in ein Nervensignal um.")),

    folie("Impuls", kopfzeile("Impuls", 3, "alle, erst still schauen"), "Kamera und Auge", IMPULS +
          '<p class="pr-gross" style="margin:0">Eine Kamera macht ein Foto. Dein Auge macht in jeder Sekunde viele Bilder. <b class="pr-sonne">Ohne Akku. Ohne Speicherkarte.</b></p>', "pr-dunkel"),

    fragenfeld(2, ["Was fällt euch auf?", "Was haben Kamera und Auge gemeinsam?", "Was wollt ihr über das Auge herausfinden?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 15, "allein, Vorlesen-Knopf"), "Das Auge erkunden",
          '<div class="pr-qr-raster"><div>' + auftrag(1, "<b>Erkunde</b> den Schnitt durch das Auge (M1). Tippe jedes Teil an und <b>lies</b> die Funktion.") + auftrag(2, "<b>Beschreibe</b> zwei Teile in eigenen Worten (Aufgabe 1).", "●○○") +
          auftrag(3, "<b>Benenne</b> die markierten Teile (Aufgabe 2). Wähle erst „Kernbegriffe“, dann „Alle Teile“.", "●●○") +
          '<p class="pr-hilfe">Lege im Heft eine Tabelle an: <b>Teil des Auges</b> | <b>Aufgabe</b>.<br>Ohne Gerät: Ein Tandem liest die Texte vor.</p></div>' + qr(R.ORDNER + "auge-bau/", "Lernmodul im Portal") + '</div>'),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 10, "zu zweit"), "Ist das Auge eine Kamera?",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Ordne</b> jedem Teil der Kamera das passende Teil des Auges zu (Aufgabe 3 im Lernmodul). Prüft selbst.", "●●○") + auftrag(2, "<b>Vergleiche</b>: Nenne einen Unterschied zwischen Kamera und Auge.", "●●○") +
          auftrag(3, "<b>Erkläre</b>, warum sich die Pupille bei hellem Licht verkleinert (Aufgabe 4).", "●●●") + '<p class="pr-hilfe" style="font-size:23px">Bei der Kamera …, beim Auge dagegen …<br>Die Iris arbeitet wie …</p></div>'
          '<figure class="pr-foto">' + KAMERA +
          '<figcaption>' + R.FOTOS.nachweis("kamera") + '</figcaption></figure></div>'),

    folie("Sicherung", kopfzeile("Sicherung", 8, "alle, ins Heft"), "Bau des Auges",
          '<div class="pr-halb"><div>' + SCHNITT + '</div><table class="pr-tab"><thead><tr><th style="width:38%">Teil</th><th>Aufgabe</th></tr></thead><tbody>' +
          "".join('<tr class="pr-schritt" data-s="%d"><td>%s</td><td>%s</td></tr>' % (i + 1, t[0], t[1]) for i, t in enumerate(TEILE)) + '</tbody></table></div>'
          '<p class="pr-nachweis">Eigene Zeichnung, vereinfacht. Das Licht kommt von links.</p>', "", "data-aufbau data-einfach"),

    folie("Reflexion", kopfzeile("Reflexion", 4, "allein"), "Unsere Frage und ich",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' + auftrag(1, "<b>Notiere</b>: Was kannst du zu unserer Frage schon beantworten? Was fehlt noch?") +
          selbst(("Ich kann die Teile des Auges <b>benennen</b>.", "Ich kann <b>beschreiben</b>, welche Aufgabe die Teile haben.", "Ich kann Auge und Kamera <b>vergleichen</b>.")) + '<p class="pr-tipp">Das ist nur für dich.</p>'),
]

R.zeige("auge-stunde", "Das Auge: Bau (Bio 9)", "Präsentation Biologie Klasse 9: Bau des Auges im Vergleich mit einer Kamera.", FOLIEN)
