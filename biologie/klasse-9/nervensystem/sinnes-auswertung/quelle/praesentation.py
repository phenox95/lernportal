#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, „Sinnesleistungen auswerten“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, selbst, titel, folie, loesung, qr, bild  # noqa: E402

B = "../../bilder/"

STIL = """<style>
.sa-raster { display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr); grid-gap: 36px; -webkit-align-items: start; align-items: start; }
.sa-raster blockquote { margin: 0; padding: 28px; background: var(--color-paper-3); font-family: var(--font-display); font-weight: 600; font-size: 34px; line-height: 1.3; color: var(--color-ink); }
.sa-tabelle { max-height: 480px; overflow: auto; font-size: 24px; line-height: 1.4; }
.sa-tabelle h3 { margin: 6px 0 2px; font-size: 24px; }
.sa-tabelle .pr-tab { margin-bottom: 12px; }
.sa-drei { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 22px; margin-bottom: 18px; }
.sa-drei > div { background: var(--color-paper-2); font-size: 21px; line-height: 1.35; }
.sa-drei img, .sa-drei svg { display: block; width: 100%; height: 158px; object-fit: cover; background: #fff; }
.sa-drei h3 { margin: 12px 16px 4px; font-size: 27px; }
.sa-drei p { margin: 0 16px 14px; font-size: 21px; line-height: 1.35; }
.sa-braille img { height: 190px; object-fit: cover; }
.zp-haut { fill: #F0C4A8; }
.zp-feld { fill: #F7DCC8; stroke: #9B6044; stroke-width: 1.5; }
.zp-feld.an { fill: #F0B429; stroke: #8A4A1E; stroke-width: 3; }
.zp-zelle { fill: #6B3A22; }
.zp-spitzen path { fill: #54605C; stroke: #2E3936; stroke-width: 1.5; }
</style>
"""


def haut(dicht, x0):
    """Hautschnitt: Tastsinneszellen (rot) unter der Oberhaut, dicht oder weit auseinander, mit Nervenfasern"""
    mitten = [x0 + 20 + 36 * i for i in range(5)]
    welle = "".join("L%d 104 Q%d 78 %d 104" % (m - 12, m, m + 12) for m in mitten)
    zellen = "".join('<path d="M%d 114 Q%d 150 %d 184" style="fill:none;stroke:#D9A21B;stroke-width:3.5"/><ellipse cx="%d" cy="106" rx="6" ry="10" style="fill:#A8452E"/><path d="M%d 102 h9 M%d 107 h9 M%d 112 h9" style="stroke:#F2CDB5;stroke-width:1.5"/>'
                     % (m, m, x0 + 92, m, m - 4, m - 4, m - 4) for m in (mitten if dicht else (mitten[0], mitten[4])))
    return ('<rect x="%d" y="44" width="184" height="146" style="fill:#F4D3BD"/><path d="M%d 46 Q%d 38 %d 46 V104 %s H%dZ" style="fill:#D99A78"/>%s'
            % (x0, x0, x0 + 92, x0 + 184, "L%d 104 " % (x0 + 184) + " ".join("L%d 104 Q%d 78 %d 104" % (m + 12, m, m - 12) for m in reversed(mitten)), x0, zellen))


SPITZEN = R.grafik("0 0 400 200", "Hautschnitt: In der Fingerkuppe liegen fünf Tastsinneszellen dicht nebeneinander, im Nacken nur zwei weit auseinander.",
                   haut(True, 6) + haut(False, 210) + '<text x="98" y="30" class="fett" text-anchor="middle" style="font-size:22px">Fingerkuppe</text><text x="302" y="30" class="fett" text-anchor="middle" style="font-size:22px">Nacken</text>')

FOLIEN = [
    titel(R.PHASE, "Sinnes&shy;leistungen auswerten", "Pflichtexperiment", R.FOTOS.figur("cochlea", "Hörschnecke einer Maus im Mikroskop, grün leuchtend, mit Reihen von Hörsinneszellen.", "Hörschnecke mit Reihen von Hörsinneszellen.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Nur eine Spitze?",
          auftrag(1, "<b>Erkläre</b> in einem Satz, warum an Station B manchmal nur eine Spitze aufgesetzt wurde.") + wort(["Kon-trol-le", "ra-ten", "Ver-suchs-per-son"]) + R.VORLESEN),

    folie("Impuls", kopfzeile("Impuls", 3, "alle, erst still schauen"), "Unsere Messwerte",
          '<div class="sa-raster"><div class="sa-tabelle" id="ktab"><p>Hier erscheint die Klassentabelle aus der letzten Stunde, wenn sie auf diesem Gerät gespeichert ist.</p>'
          '<p>Sonst: Tabelle an der Tafel oder <a href="../../sinnes-stationen/stationen/#klasse" target="_blank" rel="noopener">Klassentabelle öffnen</a>.</p></div><blockquote>„Ich höre den Ton bei 15.000 Hz nicht mehr.“</blockquote></div>'),

    fragenfeld(2, ["Was fällt euch auf?", "Welcher Wert passt nicht ins Bild?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 12, "Stationsgruppe, Infokarte"), "Warum messen wir das?",
          auftrag(1, "<b>Lies</b> die Infokarte deiner Station. Markiere pro Satz höchstens ein bis zwei Schlüsselwörter.") + auftrag(2, "<b>Beschreibe</b> euer Ergebnis mit den Werten aus dem Planungsbogen.", "●○○") +
          auftrag(3, "<b>Erkläre</b> euer Ergebnis mit der Infokarte. Nutze das Wort Sinneszellen.", "●●○") + auftrag(4, "<b>Erläutere</b> einen Messfehler an eurer Station.", "●●○") +
          auftrag(5, "<b>Beurteile</b>, ob eure Hypothese bestätigt ist. Deute einen Ausreißer.", "●●●") + '<p class="pr-hilfe" style="font-size:23px">Ein Messfehler war … Dadurch ist der Wert zu hoch / zu niedrig, weil …<br>Ihr dürft euch die Infokarte vorlesen lassen.</p>'),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 11, "gemischte Gruppen A, B, C"), "Erklärt euch die Stationen",
          auftrag(1, "<b>Erkläre</b> den anderen dein Stationsergebnis in 2 Minuten: Ergebnis, Erklärung, Messfehler.") + auftrag(2, "<b>Notiere</b> die Ergebnisse der anderen Stationen im Notizraster.", "●○○") +
          '<p class="pr-hilfe">Reihenfolge: A, dann B, dann C. Wer zuhört, darf nachfragen.</p>'),

    folie("Sicherung", kopfzeile("Sicherung", 7, "alle"), "Was erklärt unsere Messwerte?",
          '<div class="sa-drei"><div class="pr-schritt" data-s="1">' + R.FOTOS.img("augenhintergrund", "Netzhaut mit hellem Fleck, dort verlässt der Sehnerv das Auge") + '<h3>A Blinder Fleck</h3><p>Wo der Sehnerv das Auge verlässt, liegen keine Lichtsinneszellen. Das Gehirn füllt die Lücke.</p></div>'
          '<div class="pr-schritt" data-s="2">' + SPITZEN + '<h3>B Zwei Spitzen</h3><p>In der Fingerkuppe liegen die Tastsinneszellen dicht, im Nacken weit auseinander.</p></div>'
          '<div class="pr-schritt" data-s="3">' + R.FOTOS.img("cochlea", "Reihen von Hörsinneszellen in der Hörschnecke") + '<h3>C Hörbereich</h3><p>Hörsinneszellen für hohe Töne gehen mit dem Alter und durch Lärm kaputt. Sie wachsen nicht nach.</p></div></div>'
          '<p class="pr-merk pr-schritt" data-s="4">Wie empfindlich ein Sinnesorgan ist, hängt davon ab, wie viele Sinneszellen dort liegen und ob sie funktionieren.</p>'
          '<p class="pr-nachweis">A: %s. C: %s. B: eigene Zeichnung, vereinfacht.</p>' % (R.FOTOS.nachweis("augenhintergrund"), R.FOTOS.nachweis("cochlea")), "", "data-aufbau data-einfach"),

    folie("Transfer", kopfzeile("Transfer", 5, "allein, dann zu zweit"), "Lesen mit den Fingern",
          '<div class="pr-halb"><div><p class="pr-lead pr-klein-lead">Blinde Menschen lesen Braille mit der Fingerkuppe, nicht mit dem Handrücken.</p>' + auftrag(1, "<b>Erkläre</b> das mit der Lage der Tastsinneszellen.", "●●○", True) +
          auftrag(2, "<b>Erläutere</b>, was laute Musik über Kopfhörer für Station C bedeutet.", "●●●", True) + '<figure class="pr-foto sa-braille">' + R.FOTOS.img("braille", "Seite mit Braille-Schrift: erhabene Punkte auf Papier") + '<figcaption>%s</figcaption></figure></div>' % R.FOTOS.nachweis("braille") +
          '<div data-vermuten><p class="vm-frage"><b>Vermute</b>: Braille-Punkte liegen 2,5 mm auseinander. Wo spürst du zwei Punkte?</p><div class="vm-wahl"><button type="button">Fingerkuppe</button><button type="button">Handrücken</button><button type="button">an beiden</button></div>'
          '<div class="vm-pruefen" data-zweipunkt><div class="rg-knoepfe zp-stellen" style="margin-bottom:8px"><button type="button" class="b sec" data-d="2" aria-pressed="true">Fingerkuppe</button> <button type="button" class="b sec" data-d="10" aria-pressed="false">Handfläche</button> '
          '<button type="button" class="b sec" data-d="25" aria-pressed="false">Handrücken</button> <button type="button" class="b sec" data-d="35" aria-pressed="false">Unterarm</button></div>'
          '<div class="rg-zeile"><label for="zp-a" style="min-width:0">Abstand</label><input type="range" id="zp-a" min="1" max="50" value="2.5" step="0.5"><output for="zp-a" id="zp-aus" style="min-width:90px">2,5 mm</output></div>'
          '<svg class="rg-bild zp-bild" viewBox="0 0 640 96" role="img" aria-label="Modell der Haut"><defs><clipPath id="zp-rand"><rect x="0" y="0" width="640" height="96"/></clipPath></defs><rect class="zp-haut" x="0" y="44" width="640" height="52"/>'
          '<g class="zp-felder" clip-path="url(#zp-rand)"></g><g class="zp-spitzen"></g></svg><p class="rg-erg" id="zp-erg" aria-live="polite">1 Feld getroffen: Du spürst 1 Spitze.</p>'
          '<p class="rg-hinweis">Jedes Kästchen ist das Feld einer Tastsinneszelle. Die Werte sind gerundete Richtwerte.</p></div></div></div>'),

    folie("Reflexion", kopfzeile("Reflexion", 2, "alle"), "Daumen-Abfrage",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' + auftrag(1, "<b>Beurteile</b> mit dem Daumen: War unsere Messung zuverlässig? Nenne einen Grund.") +
          '<p class="pr-tipp">Hausaufgabe: Vervollständige dein Versuchsprotokoll (Erklärung, Messfehler).</p>'),
]

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "skript.html"), encoding="utf-8") as d:
    SKRIPT = d.read()

R.zeige("sinnes-auswertung", "Sinnesleistungen auswerten (Bio 9)", "Präsentation Biologie Klasse 9: Messwerte der drei Stationen erklären.", FOLIEN, stil=STIL, skript=SKRIPT, messen=True)
