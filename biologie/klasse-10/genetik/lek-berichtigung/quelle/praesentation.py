#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 10, Genetik, Berichtigung der ersten Lernerfolgskontrolle. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, titel, folie  # noqa: E402

R.FOTOS.ordner = "../../bilder"
STIL = """
.le-foto img { display: block; width: 100%; height: auto; }
.le-zitat { margin: 0 0 24px; padding: 26px 30px; background: rgba(255, 255, 255, .09); font: 500 36px/1.3 var(--font-display, serif); color: var(--color-tinte-kopf); }
.le-pruef { margin: 0 0 18px; }
.le-pruef .pr-schritt { display: -webkit-flex; display: flex; padding: 13px 0; border-bottom: 2px solid var(--color-rule); font-size: 26px; line-height: 1.35; }
.le-pruef .pr-schritt.an { display: -webkit-flex; display: flex; }
.le-pruef b { -webkit-flex: none; flex: none; width: 230px; color: var(--color-ink); }
"""

FOLIEN = [
    titel(R.PHASE, "LEK 1: Berichtigung", "Kopiergenauigkeit der DNA", R.FOTOS.figur("kopierer", "Ein Kopierer mit offener Klappe.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Phasen der Mitose",
          auftrag("→", "<b>Nenne</b> die vier Phasen der Mitose in der richtigen Reihenfolge.") + R.VORLESEN +
          '<figure style="margin:22px 0 0"><img src="../../../../../assets/garden/bilder/mitose-zwiebelwurzel.webp" alt="Zellen einer Zwiebelwurzel unter dem Mikroskop. Einige teilen sich gerade." style="display:block;width:560px;height:300px;object-fit:cover" width="1280" height="819"></figure>'
          '<p class="pr-tipp">Zellen in der Wurzelspitze einer Zwiebel. Einige teilen sich gerade.</p>'
          + R.nachweis('Foto: Josef Reischig, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>, <a href="https://commons.wikimedia.org/wiki/File:Mitosis_(261_13)_Pressed;_root_meristem_of_onion_(cells_in_prophase,_metaphase,_anaphase,_telophase).jpg">Wikimedia Commons</a>, bearbeitet')),

    folie("Impuls", kopfzeile("Impuls", 3, "alle"), "Was fällt euch auf?",
          R.zwei('<p class="le-zitat">„Beim Kopieren der DNA passieren keine Fehler.“</p><p class="le-zitat">„Beim Kopieren der DNA passieren ständig Fehler.“</p>', '<div class="le-foto">' + R.FOTOS.img("kopierer", "Ein Kopierer") + '</div>' + R.nachweis("kopierer"), "minmax(0,1fr) 420px"), "pr-dunkel"),

    folie("Erarbeitung", kopfzeile("Erarbeitung, Baustein B für alle", 10, "allein, ins Heft"), "Kopiergenauigkeit beurteilen",
          '<p class="pr-impuls" style="margin:0 0 18px"><b>Beurteile:</b> „Die Zelle kopiert ihre DNA sehr genau, aber nicht fehlerfrei.“</p>' +
          auftrag(1, "<b>Beschreibe</b>, wie ein Kopierfehler entstehen kann.", "●●○ F–G") + auftrag(2, "<b>Nenne</b>, was die Zelle gegen den Fehler tut.", "●○○ E–F") + auftrag(3, "<b>Erkläre</b>, was passiert, wenn ein Fehler bleibt.", "●●○ F–G") +
          auftrag(4, "<b>Beurteile</b>: Stimmt die Aussage? Begründe mit 1 bis 3.", "●●● G–H") +
          '<p class="pr-hilfe"><b>Wortspeicher:</b> Ko-pier-feh-ler · Re-pa-ra-tur · Mu-ta-ti-on · En-zym · Toch-ter-zel-le<br><b>Satzbausteine:</b> Ein Fehler entsteht, wenn … · Die Zelle repariert … · Bleibt ein Fehler, heißt das … · Die Folge ist …</p>'),

    folie("Sicherung", kopfzeile("Sicherung, Baustein B", 5, "alle"), "Prüfe dich",
          '<p class="pr-tipp" style="margin:0 0 8px;font-size:22px">Hast du alle vier Stichwörter genannt? Vergleiche Schritt für Schritt.</p><div class="le-pruef">' + "".join('<div class="pr-schritt" data-s="%d"><b>%d %s</b><span>%s</span></div>' % (i + 1, i + 1, a, t) for i, (a, t) in enumerate((
              ("Schaden", "Beim Kopieren entsteht ein Fehler."), ("Reparatur", "Die Zelle erkennt den Fehler und repariert ihn meistens."), ("Restfehler", "Bleibt ein Fehler, heißt das Mutation."), ("Folgen", "Meist folgt nichts. Selten schadet die Mutation.")))) +
          '</div><div class="pr-schritt pr-merk" data-s="5"><b>Urteil:</b> Die Aussage stimmt. Die Zelle kopiert sehr genau, aber nicht fehlerfrei.</div>', "", "data-aufbau data-einfach"),

    folie("Rückgabe", kopfzeile("Rückgabe", 10, "allein"), "Deine LEK 1",
          auftrag(1, "<b>Lies</b> Korrektur und Punkte in Ruhe.", "●○○ D") + auftrag(2, "<b>Markiere</b> mit Bleistift 2 Stellen, die du nicht verstanden hast.", "●●○ E") + '<p class="pr-tipp">Fragen stellst du nach der Stunde oder in der nächsten Stunde.</p>'),

    folie("Hausaufgabe", kopfzeile("Hausaufgabe", 5, "alle"), "Dein Kernbaustein",
          auftrag(1, "<b>Markiere</b> auf Seite 2 des Blattes deinen Kernbaustein.", "●○○ D") + auftrag(2, "<b>Löse</b> ihn ins Heft und <b>prüfe</b> dich mit den Stichwörtern.", "●●○ F") + auftrag(3, "<b>Wähle</b> einen zweiten Baustein oder V1 oder V2.", "●●● G") +
          auftrag(4, "<b>Schreibe</b> auf deiner LEK eine Aufgabe neu, in der du viele Punkte verloren hast.", "●●● G")),
]

R.zeige("lek-berichtigung", "LEK 1: Berichtigung (Bio 10)", "Präsentation Biologie Klasse 10: Kopiergenauigkeit der DNA beurteilen, sich selbst prüfen und die LEK berichtigen.", FOLIEN, STIL)
