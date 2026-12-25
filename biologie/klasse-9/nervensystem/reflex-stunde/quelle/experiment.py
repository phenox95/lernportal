#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, „Macht Ablenkung langsamer?“. Schreibt ../experiment/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, titel, folie, loesung  # noqa: E402

B = "../../bilder/"
# Foto und Lineal wie in reiz-reaktion (tools/nervensystem-bilder/hand.py), das Lineal hängt hier noch über der Hand
VERSUCH = R.grafik("130 0 720 518", "Ein Lineal hängt senkrecht über einer offenen Hand. Gleich fällt es zwischen Daumen und Finger.",
                   R.svgbild(B + "fang-hand.webp", 1024, 737) + '<g transform="translate(0 -936)">%s</g>' % R.svgbild(B + "fang-lineal.webp", 128, 1580, 398, -274) + R.svgbild(B + "fang-daumen.webp", 188, 220, 370, 340))


STIL = """<style>
.ex-raster { display: grid; grid-template-columns: minmax(0, 1fr) 420px; grid-gap: 40px; }
.ex-rechnung { padding: 18px 22px; background: var(--color-paper-2); font-size: 22px; line-height: 1.35; }
.ex-rechnung p { margin: 0 0 6px; }
.ex-rechnung p:last-child { margin: 0; }
</style>
"""

FOLIEN = [
    titel(R.PHASE, "Macht Ablenkung langsamer?", "Themenfeld 3.6, Nr. 10, Teil 2", R.FOTOS.figur("handy", "Zwei Hände halten ein Handy, von hinten über die Schulter gesehen.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Reflex und Reaktion",
          auftrag(1, "<b>Vergleiche</b> Reflex und Reaktion in zwei Punkten.") + wort(["Rü-cken-mark", "Ge-hirn", "wil-lent-lich"]) + R.VORLESEN +
          loesung("Reflex: über das Rückenmark, sehr schnell, immer gleich.<br>Reaktion: über das Gehirn, langsamer, durch Übung und Ablenkung beeinflussbar.")),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Unsere Hypothesen",
          '<div class="pr-bild-raster"><div><p class="pr-gross">Drei Gruppen lesen ihre Hypothese vor. Die Klasse hört zu.</p>' + auftrag(1, "<b>Entscheide</b>: Welche Hypothese prüfen wir heute alle?") +
          '<p class="pr-gross pr-sonne" style="margin-top:28px"><b>Die Frage der letzten Stunde bleibt:<br>Macht Ablenkung die Reaktion langsamer?</b></p></div>' + R.FOTOS.figur("handy", "Zwei Hände halten ein Handy.") + '</div>', "pr-dunkel"),

    folie("Erarbeitung", kopfzeile("Erarbeitung, Messen", 18, "zu dritt, Lineal und Heft"), "Messen mit Kontrolle",
          '<div class="ex-raster"><div>' + auftrag(1, "<b>Führe</b> das Experiment durch. Rollen: Lineal fallen lassen, fangen, notieren. Wechselt nach jeder Runde.") +
          auftrag(2, "<b>Miss</b> jede Person 5-mal ohne Ablenkung (Kontrolle) und 5-mal mit Ablenkung. Notiere in cm.", "●○○") + auftrag(3, "<b>Berechne</b> für beide Reihen den Mittelwert.", "●●○") +
          '<p class="pr-tipp">Messtabelle wie im Arbeitsblatt „Reaktionszeit messen“ aus Nr. 1.</p></div><div><div class="ex-rechnung"><p><b>Mittelwert</b></p><p>Alle Werte addieren. Dann durch die Zahl der Werte teilen.</p><p>Beispiel:<br>16 + 20 + 18 + 22 + 19 = 95<br>95 : 5 = <b>19 cm</b></p></div>'
          '<figure class="pr-foto" style="width:310px;margin:14px 0 0">' + VERSUCH + '<figcaption>' + R.FOTOS.nachweis("fang-hand") + '</figcaption></figure></div></div>'),

    folie("Klassenwerte", kopfzeile("Sicherung, Klassenwerte", 10, "alle"), "Unsere Klasse misst",
          '<p class="pr-lead pr-klein-lead">Jede Gruppe nennt ihre Mittelwerte <b>mit Ablenkung</b> in cm. Wir tragen sie ein.</p><div data-klassenmessung data-max="50" data-key="lp-reflex-ablenkung-klasse"></div>'
          '<p class="pr-tipp">Zum Vergleich: die Werte ohne Ablenkung an der Tafel. Die Werte bleiben nur auf diesem Gerät.</p>'),

    folie("Auswertung", kopfzeile("Auswertung", 8, "in der Gruppe, dann allein"), "Was zeigen unsere Daten?",
          auftrag(1, "<b>Beschreibe</b> das Ergebnis: Ist der Mittelwert mit Ablenkung größer oder kleiner?", "●○○") + auftrag(2, "<b>Erläutere</b> einen Messfehler bei eurem Experiment und wie er das Ergebnis verändert.", "●●○") +
          auftrag(3, "<b>Beurteile</b>, ob eure Hypothese bestätigt ist. Gehe auf einen Ausreißer ein.", "●●●") + '<p class="pr-hilfe">Der Mittelwert mit Ablenkung ist …<br>Ein Messfehler ist … Dadurch wird der Wert …<br>Die Hypothese ist bestätigt, weil …</p>'),

    folie("Reflexion", kopfzeile("Reflexion", 3, "allein, Zettel"), "Exit-Ticket",
          '<p class="pr-leitfrage" data-leitfrage>Macht Ablenkung die Reaktion langsamer?</p>' + auftrag(1, "<b>Erkläre</b>, warum ein Reflex schneller ist als eine Reaktion, auch ohne Ablenkung.") + '<p class="pr-tipp">Danach: Lineale zurück.</p>'),
]

R.zeige("reflex-stunde/experiment", "Macht Ablenkung langsamer? (Bio 9)", "Präsentation Biologie Klasse 9: Reaktionszeit mit und ohne Ablenkung messen und auswerten.", FOLIEN, stil=STIL, messen=True, direkt=True)
