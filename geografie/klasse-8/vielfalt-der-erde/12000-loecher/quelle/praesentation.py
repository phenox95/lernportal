#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 8, Vielfalt der Erde, Stunde 7 (Pflanzgruben im Sahel, Versuch selbst planen). Schreibt ../praesentation/index.html
Ernten und Regen: Somyaga, Burkina Faso, 2016 bis 2018, Belemviré und andere, UNCCD. Auf den Flächen mit Gruben lagen zusätzlich 5 t organischer Dünger je Hektar.
Gruben: 12.000 bis 25.000 je Hektar, 20 bis 40 cm breit, 10 bis 20 cm tief (Weltbank). Arbeitszeit etwa 3 Monate je Hektar bei 4 Stunden am Tag (WEF 2023)."""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"), os.path.dirname(os.path.abspath(__file__))]
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, titel  # noqa: E402
from sahel import ernte, feld, versuch  # noqa: E402

STIL = """.bo { display: block; width: 100%; height: auto; }
.lo-paar { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 22px; max-width: 1040px; margin: 14px 0; }
.lo-drei { display: grid; grid-template-columns: repeat(3, 1fr); grid-gap: 14px; margin-top: 14px; }
.lo-drei p { margin: 0; padding: 10px 14px; background: #fff; color: #14302a; font: 400 22px/1.35 Andika, sans-serif; }
.pr-dunkel .lo-drei p { color: #14302a; }
.lo-drei b { display: block; font-size: 26px; }
.lo-kasten { border: 3px solid var(--color-accent); background: #fff; padding: 10px 16px; margin: 0 0 14px; font: 400 21px/1.4 Andika, sans-serif; }
.lo-plan td, .lo-plan th { vertical-align: middle; padding: 7px 10px; }
.lo-plan .ub-schreib { min-height: 44px; }
.lo-schritte { margin: 0 0 14px; padding-left: 30px; font: 400 22px/1.38 Andika, sans-serif; }
.lo-schritte li { margin: 0 0 7px; }
html.lp-lesen-schmal .pr-folie .lo-paar.lo-paar, html.lp-lesen-schmal .pr-folie .lo-drei.lo-drei { grid-template-columns: 1fr !important; }
"""
F = R.FOTOS
ERNTEN = 'Ernte und Regen: <a href="https://www.unccd.int/sites/default/files/library/105_looseleaf_1-4-Belemvire.pdf">Somyaga, Burkina Faso, 2016 bis 2018, UNCCD</a>'
GRUBEN = 'Gruben: <a href="https://openknowledge.worldbank.org/bitstreams/106892fa-04a5-5357-b70d-847ef7cdfd2f/download">Weltbank</a>'
ARBEIT = 'Arbeitszeit: <a href="https://www.weforum.org/stories/2023/08/zai-technique-sahel-farmers-adapt-climate-change/">Weltwirtschaftsforum 2023</a>'
SAHEL = '<rect x="452.8" y="186.1" width="152.8" height="16.7" fill="#ffd54a" fill-opacity=".45" stroke="#111" stroke-width="2.5"/>'


def frei(k, t, h=120):
    return R.ziel(k, t, viele=True, vorn="<b>%s</b>" % t, stil="display:block;min-height:%dpx;padding:12px" % h)


FOLIEN = [
    titel(R.PHASE, "12.000 Löcher", "Ein Versuch, den ihr selbst plant", F.figur("grubenfeld", "Trockenes, rotbraunes Feld mit vielen Löchern. Dahinter stehen einzelne Bäume, weit weg arbeiten Menschen.", "Ein Feld bei Batodi, Niger, Juni 2012.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Der Kreis der Rodung", '<div data-ablegen>' + auftrag("a", "<b>Ordne</b> die 4 Karten zu einem Kreis. Beginne mit der Rodung. Schreibe die Reihenfolge ins Heft.", "●○○ E") +
          '<div class="ub-vorrat">' + "".join(R.karte(t, w) for t, w in (("Das Gras wächst schlecht", "3"), ("Regen wäscht den Boden aus", "2"), ("Menschen roden neuen Wald", "4"), ("Wald wird gerodet", "1"))) + '</div><div class="lo-paar">' + frei("1", "1. Anfang", 84) + frei("2", "2. Danach", 84) + frei("3", "3. Danach", 84) + frei("4", "4. Dann wieder von vorn", 84) + '</div>' + R.knoepfe() + '</div><div style="height:14px"></div>' +
          auftrag("b", "<b>Erkläre</b> in 1 Satz, warum das ein Kreis ist.", "●●○ F") + R.VORLESEN + R.kurz("b: Am Ende wird wieder Wald gerodet. Dann beginnt alles von vorn.", "Lösung b zeigen"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Niger, am Ende der Trockenzeit", '<div class="lo-paar" style="margin-top:0"><div>%s</div><div>%s</div></div>' % (
        R.foto("grubenfeld", "Trockenes Feld mit vielen Löchern im Boden."), R.foto("hirsefeld", "Hohe grüne Hirse mit Körnern vor blauem Himmel.")) +
        '<div class="lo-drei"><p><b>Der Boden</b>Er ist hart wie Beton.</p><p><b>Die Löcher</b>Oft 12.000 oder mehr auf 1 Hektar. Alle mit der Hacke.</p><p><b>Die Arbeit</b>1 Person gräbt etwa 3 Monate lang.</p></div><p class="pr-tipp">Links: Niger, Juni 2012. Rechts: ein anderes Feld, Burkina Faso, September 2024. Dort wächst Hirse.</p>' + R.nachweis("grubenfeld", "hirsefeld", GRUBEN, ARBEIT), "pr-dunkel ge-dicht"),

    fragenfeld(3, R.IMPULSE),

    folie("Ort", kopfzeile("Ort und Problem", 2, "alle"), "Der Sahel", R.zwei(
        R.weltkarte((("N", 14.5, 5.2), ("B", 52.5, 13.4)), schrift=30, linien=False, alt="Weltkarte mit dem Sahel als gelbem Streifen quer durch Afrika südlich der Wüste Sahara. N: Niger. B: Berlin.", frei=SAHEL) + '<p class="pr-tipp">Gelber Streifen: Sahel. N = Niger, B = Berlin</p>' + R.nachweis("Karte: NASA Blue Marble, bearbeitet", ERNTEN, R.NOAA.replace(", eigene Zeichnung", "")),
        '<table class="pr-tab"><thead><tr><th>Regen im Jahr</th><th>Menge</th></tr></thead><tbody><tr><td>Berlin, Mittelwert</td><td><b>584 mm</b></td></tr><tr><td>Somyaga im Sahel, 2017</td><td><b>625 mm</b></td></tr></tbody></table>'
        '<p class="lo-kasten" style="margin-top:14px"><b>Aber:</b> Im Sahel fällt fast der ganze Regen in etwa 4 Monaten. Oft sind es kurze, starke Schauer.</p>' +
        auftrag("→", "<b>Vermute</b>: Was passiert mit starkem Regen auf einem Boden, der hart wie Beton ist?", "●○○ E"), "640px minmax(0,1fr)"), "ge-dicht"),

    folie("Planen", kopfzeile("Erarbeitung 1, Versuch planen", 6, "Gruppen zu viert"), "Euer Versuch, euer Plan", R.zwei(
        R.reiter([("Glatter Boden", versuch("glatt")), ("Boden mit Gruben", versuch("gruben"))]) + '<p class="pr-tipp">Ton = harter Boden im Sahel. Die Platte liegt hinten 2 cm höher.</p>',
        auftrag(1, "<b>Plant</b> einen Versuch: Was ändern Gruben, wenn es regnet? Füllt den Plan auf dem Blatt aus.", "●●○ F") + '<p class="lo-kasten"><b>1.</b> Was vermutet ihr?<br><b>2.</b> Welche 1 Sache ändert ihr?<br><b>3.</b> Was bleibt immer gleich?<br><b>4.</b> Was messt ihr? Wie oft?</p>'
        '<p class="pr-hilfe"><b>Material:</b> Ton, Brett, Radiergummi, Flasche mit Löchern im Deckel, Schale, Messbecher, Tuch</p>'
        '<p class="pr-hilfe"><b>Hilfe:</b> Holt euch eine Tippkarte, wenn ihr 2 Minuten nicht weiterkommt.</p>' + R.kurz("Ändern: Gruben ja oder nein. Gleich: Ton, Schräge, 50 ml Wasser, Höhe der Flasche. Messen: abgeflossenes Wasser in ml, je 3-mal.", "Einen möglichen Plan zeigen"), "600px minmax(0,1fr)"), "ge-dicht"),

    folie("Versuch", kopfzeile("Erarbeitung 2, Versuch durchführen", 11, "Gruppen zu viert"), "Regen auf hartem Boden", R.zwei(
        R.methodenkarte("versuch"),
        auftrag(2, "<b>Führt</b> euren Versuch <b>durch</b>. <b>Protokolliert</b> jeden Wert sofort.", "●●○ F") + '<ol class="lo-schritte"><li>Baut auf wie im Bild. Streicht den Ton glatt.</li><li>Messt zuerst den glatten Boden.</li><li>Drückt dann mit dem Daumen 10 Gruben in <b>denselben</b> Ton.</li><li>Leert vor jedem neuen Regen die Gruben und die Schale.</li></ol>'
        '<p class="pr-hilfe"><b>Rollen:</b> Regen machen · Wasser messen · Ablauf prüfen · Protokoll schreiben</p><p class="pr-hilfe"><b>Achtung:</b> Kein Ton in den Ausguss. Wischt Wasser auf dem Boden sofort weg.</p>', "560px minmax(0,1fr)"), "ge-dicht"),

    folie("Auswertung", kopfzeile("Auswertung", 4, "Gruppen, dann alle"), "Wie viel Wasser bleibt?", R.zwei(
        '<table class="pr-tab lo-plan"><thead><tr><th>Abgeflossen in ml</th><th>glatt</th><th>mit Gruben</th></tr></thead><tbody>' + "".join('<tr><td>%d. Regen</td><td>%s</td><td>%s</td></tr>' % (i, R.schreib("glatt, %d. Regen" % i, "ml", 44), R.schreib("mit Gruben, %d. Regen" % i, "ml", 44)) for i in (1, 2, 3)) + '<tr><td><b>Mittelwert</b></td><td>%s</td><td>%s</td></tr>' % (R.schreib("glatt, Mittelwert", "ml", 44), R.schreib("mit Gruben, Mittelwert", "ml", 44)) + '</tbody></table><p class="pr-tipp"><b>Mittelwert:</b> Alle 3 Werte addieren, dann durch 3 teilen.</p>',
        auftrag(3, "<b>Wertet</b> eure Zahlen <b>aus</b>: Wo fließt mehr Wasser ab? Wie groß ist der Unterschied?", "●●○ F") + auftrag("", "<b>Überprüft</b> eure Vermutung.", "●●○ E") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Vom glatten Boden fließen … ml ab. · Mit Gruben sind es … ml. · Daran sehen wir, dass …</p>' +
        R.kurz("Auf der glatten Fläche fließt fast das ganze Wasser ab. Die Gruben halten einen Teil fest.", "Erklärung zeigen"), "600px minmax(0,1fr)"), "ge-dicht"),

    folie("Übertragen", kopfzeile("Erarbeitung 3, vom Ton zum Feld", 4, "zu zweit"), "Was passiert auf dem Feld?", R.zwei(
        R.reiter([(n, feld(k)) for n, k in (("1 Ohne Gruben", "ohne"), ("2 Graben", "grube"), ("3 Regen", "regen"), ("4 Ernte", "ernte"))]) + R.nachweis("Eigene Zeichnung, vereinfacht", GRUBEN, ARBEIT),
        auftrag(4, "<b>Erläutere</b> Schritt für Schritt, wie eine Pflanzgrube wirkt. Nutze M2 und euren Versuch.", "●●○ F") + '<p class="lo-kasten"><b>Pflanzgrube</b> (Zaï): etwa 20 bis 40 cm breit und 10 bis 20 cm tief. Unten liegt Mist. Er lockt <b>Termiten</b> an. Ihre Gänge leiten Wasser in die Tiefe.</p>'
        '<p class="pr-hilfe"><b>Satzbausteine:</b> Zuerst … · Wenn es regnet, … · Der Mist … · Deshalb …</p><p class="pr-hilfe"><b>Termiten:</b> kleine Insekten, die in großen Gruppen im Boden leben</p>', "640px minmax(0,1fr)"), "ge-dicht"),

    folie("Ernte", kopfzeile("Erarbeitung 4, Daten prüfen", 4, "zu zweit, dann alle"), "Lohnt sich das Graben?", R.zwei(
        ernte() + '<p class="pr-tipp">Ernte von Hirse auf 1 Hektar in Somyaga, Burkina Faso</p>' + R.nachweis(ERNTEN),
        auftrag(5, "<b>Werte</b> das Diagramm <b>aus</b>: Vergleiche 1 Jahr ohne und mit Gruben.", "●●○ F") + auftrag("", "<b>Überprüfe</b>: Wurde in diesem Versuch nur 1 Sache geändert?", "●●○ F") +
        R.kurz("Nein. Auf den Feldern mit Gruben lag auch Mist, 5 Tonnen auf 1 Hektar. Wir wissen also nicht, wie viel die Gruben allein bewirken.", "Lösung zeigen") +
        auftrag("+", "Fertig? <b>Entwickle</b> einen besseren Versuch mit 4 Feldern.", "●●● G"), "640px minmax(0,1fr)"), "ge-dicht"),

    R.merksatz(3, "alle, Heft", "Im Sahel regnet es nur in wenigen {Monaten}. Der Boden hat oft eine harte {Kruste}.<br>Darum {fließt} viel Regen ab. In Pflanzgruben {sammelt} sich das Wasser.<br>Der {Mist} bringt Nährstoffe. So wächst dort mehr {Hirse}.<br>Das Graben ist aber schwere {Arbeit}.",
               ("Arbeit", "fließt", "gefriert", "Hirse", "Kruste", "Mist", "Monaten", "sammelt", "Wolken")).replace('<span class="pr-nr">1</span>', '<span class="pr-nr">→</span>', 1),

    folie("Reflexion", kopfzeile("Reflexion", 3, "zu viert, dann alle"), "Wie gut war euer Plan?", '<div data-ablegen>' + auftrag("→", "<b>Entscheidet</b>: Was macht einen Versuch fair, was nicht? Legt die Karten ab.", "●○○ E") +
          '<div class="ub-vorrat">' + "".join(R.karte(t, w) for t, w in (("Nur 1 Sache ist anders", "g"), ("Beim 2. Mal mehr Wasser nehmen", "s"), ("Mehrmals messen", "g"), ("Nur den besten Wert aufschreiben", "s"))) + '</div><div class="lo-paar">' + frei("g", "Fair") + frei("s", "Nicht fair") + '</div>' + R.knoepfe() + '</div><div style="height:14px"></div>' +
          auftrag("", "<b>Beurteilt</b> euren Plan: Was war gut? Was ändert ihr beim nächsten Versuch?", "●●○ F"), "ge-dicht"),
]

SPIEL = {"titel": "Pflanzgruben im Sahel", "geprueft": False, "paare": [
    ["Sahel", "Trockener Streifen südlich der Wüste Sahara"], ["Trockenzeit", "Monate, in denen es fast nie regnet"], ["Kruste", "Harte Schicht oben auf dem Boden"], ["Pflanzgrube", "Kleines Loch mit Mist, in dem Hirse wächst"],
    ["Termiten", "Insekten, die Gänge in den Boden graben"], ["Mittelwert", "Alle Werte addieren, dann durch die Anzahl teilen"]]}

if __name__ == "__main__":
    da = os.path.exists(os.path.join(R.REPO, R.ORDNER, "12000-loecher/praesentation/index.html"))
    R.zeige("12000-loecher", "12.000 Löcher (Geo 8, Vielfalt der Erde)", "Präsentation Geografie Klasse 8: Wie wächst im Sahel Hirse auf hartem Boden? Die Klasse plant einen Versuch zu Pflanzgruben selbst.", FOLIEN, STIL, True if da else SPIEL)
