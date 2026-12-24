#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 7, Risikoräume, Monsun in Indien, Doppelstunde. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
import monsun as M  # noqa: E402
from praes_garden import auftrag, folie, kopfzeile, titel  # noqa: E402

STIL = M.STIL + """
.ms-felder { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 16px; margin: 0 0 14px; }
.ms-felder h3 { margin: 0 0 6px; font-size: 24px; }
.ms-felder .ub-ziel { display: block; min-height: 128px; padding: 8px; }
.ms-felder .ub-ziel .ub-karte { display: block; width: 100%; margin: 0 0 6px; padding: 4px 12px; }
.ms-felder .ub-karte small, .ub-vorrat .ub-karte small { display: block; font-size: 17px; }
.ms-leg { margin: 6px 0 0; font-size: 18px; }
.ms-leg i { display: inline-block; width: 26px; height: 18px; margin: 0 8px 0 0; box-sizing: border-box; background: #2f6f9e; vertical-align: middle; }
.ms-leg i + i, .ms-leg i.zweit { margin-left: 18px; background: #fff; border: 3px dashed #2f6f9e; }
"""
MASSNAHMEN = (("A · Später säen", "kostet nichts"), ("B · Brunnen nutzen", "kostet Geld und Strom"), ("C · Wasser speichern", "Becken bauen dauert"), ("D · Hirse statt Reis", "braucht weniger Wasser"))
REIS = R.saeulen([500, 800, 500, 350], 1000, 200, "Säulendiagramm: Niederschlag von Juni bis September in einem normalen und in einem späten Jahr", 560, 330, R.MONATE[5:9], ["Juni", "Juli", "August", "Sept."], [100, 400, 500, 350], ("normales Jahr", "spätes Jahr"))

FOLIEN = [
    titel(R.PHASE, "Monsun in Indien", "Dasselbe Land, zwei Gesichter", R.FOTOS.figur("indien-reis", "Grüne Reisfelder vor Bergen in Westindien. Der Himmel ist voller Wolken.", "", "pr-titel-foto")),
    M.donow(), M.impuls(3), M.fragen(5), M.placemat(),
    M.text(8, "Erarbeitung 2", "<b>Lies</b> M1. <b>Markiere</b> je Absatz zwei Schlüsselwörter. (AB 1)", "<b>Vergleiche</b> Sommer- und Wintermonsun in der Tabelle (AB 2)."),
    M.schnitt(6, "Erarbeitung 3"), M.vergleich(6, "Sicherung 1", "auf dem AB"), M.merksatz(4, "Sicherung 2"),
    M.diagramm(10, "allein, zu zweit, dann alle", "<b>Fertig?</b> <b>Vergleiche</b> die Regenmenge im Juli in Mumbai mit Berlin (etwa 70 mm)."),

    folie("Neuer Fall", kopfzeile("Transfer 2, neuer Fall", 12, "allein, zu zweit, dann alle"), "Reisbauern warten auf den Regen", '<div data-saeulen>' + R.zwei(
        '<div class="ge-text"><h3>M1 Ein Dorf im Westen Indiens (erfundener Fall)</h3><p>Die Bauern pflanzen Reis. Reis braucht viel Wasser. Das Wasser kommt fast nur als Regen im Sommer.</p><p>Normal beginnt der Regen im Juni. Dann säen die Bauern. In diesem Jahr kommt der Regen erst im Juli.</p></div><div style="height:12px"></div>' +
        auftrag("a", "<b>Beschreibe</b>, wie sich Juni und Juli im späten Jahr vom normalen Jahr unterscheiden.", "●○○ D") + auftrag("b", "<b>Erkläre</b> mit dem Südwestmonsun, warum die Bauern im Juni nicht säen können.", "●●○ E") +
        auftrag("+", "<b>Fertig?</b> <b>Beurteile</b>, ob das späte Jahr „gerettet“ ist. <b>Vergleiche</b> dazu die Summen von Juni bis September.", "●●● F"),
        REIS + '<p class="ms-leg"><i></i>normales Jahr<i class="zweit"></i>Jahr mit spätem Regen</p><p class="pr-tipp"><b>Tippe</b> eine Säule an, dann steht ihr Wert dran. Erfundene Werte, eigene Zeichnung.</p>'
        '<p class="pr-hilfe"><b>Satzbausteine:</b> Im normalen Jahr fallen im Juni … Im späten Jahr nur … · Der Südwestmonsun bringt … Wenn er zu spät kommt, …</p>', "minmax(0,1fr) 560px") + '</div>', "ge-dicht"),

    folie("Maßnahmen", kopfzeile("Transfer 3, Beurteilen", 10, "Board, zu zweit, Blitzlicht"), "Was können die Bauern tun?", '<div data-ablegen>' + auftrag(1, "<b>Ordne</b> die Maßnahmen am Board in die Felder ein. Ziehe die Karte oder tippe sie an.", "●○○ D") +
          '<div class="ub-vorrat">' + "".join(R.karte("%s<small>%s</small>" % (t, k), t[0]) for t, k in MASSNAHMEN) + '</div><div class="ms-felder">' + "".join('<div><h3>%s</h3>%s</div>' % (f, R.ziel("-", "Feld: " + f, viele=True)) for f in ("hilft sofort", "hilft erst später", "hilft kaum")) + '</div>' +
          auftrag(2, "<b>Bewerte</b> A bis D mit den Kriterien Kosten, Wirkung und Zeit. <b>Beurteile</b>, welche am besten passt. <small>(Heft)</small>", "●●○ E") +
          auftrag(3, "<b>Beurteile</b> die Maßnahmen für eine arme Familie und für das ganze Dorf. <b>Entscheide</b> und <b>begründe</b>. <small>(Heft)</small>", "●●● F") + R.NEU + '</div>', "ge-dicht"),

    folie("Produkt", kopfzeile("Transfer 4, Produkt", 6, "Gruppen zu viert"), "Unsere Empfehlung für das Dorf", R.zwei(auftrag(1, "<b>Wählt</b> eine Maßnahme aus A bis D. <small>(1 Min.)</small>", "●○○ D") + auftrag(2, "<b>Empfehlt</b> sie dem Dorf in drei Sätzen. <b>Begründet</b> mit Kosten, Wirkung und Zeit. <small>(4 Min.)</small>", "●●○ E") +
          auftrag(3, "<b>Prüft</b>, ob eure Begründung zum späten Regen passt. <small>(1 Min.)</small>", "●●○ E") + R.schreib("Empfehlung", "Unsere Empfehlung", 110) +
          '<p class="pr-hilfe"><b>Satzbausteine:</b> Wir empfehlen … weil … · Der Vorteil ist … Der Nachteil ist … · Das passt zum späten Regen, weil …</p><div style="height:12px"></div>' + auftrag("+", "<b>Fertig?</b> <b>Beurteilt</b> eure Empfehlung für eine arme Familie und für das ganze Dorf.", "●●● F"),
          R.foto("indien-brunnen", "Aus einem Rohr strömt Wasser aus einem Bohrbrunnen auf ein Feld in Indien.") + '<p class="pr-tipp">Ein Bohrbrunnen bewässert ein Feld in Indien.</p>' + R.nachweis("indien-brunnen"), "minmax(0,1fr) 400px"), "ge-dicht"),

    folie("Abstimmung", kopfzeile("Sicherung, Abstimmung am Board", 5, "Board, alle"), "Was empfiehlt die Klasse?", auftrag(1, "<b>Tippt</b> am Board einen Strich für eure Maßnahme. <small>(1 Min.)</small>", "●○○ D") + auftrag(2, "<b>Begründet</b> eure Wahl vor der Klasse. <small>(2 Min.)</small>", "●●○ E") +
          auftrag(3, "<b>Nennt</b> ein Gegenargument zu einer anderen Maßnahme. <small>(2 Min.)</small>", "●●● F") + '<p class="pr-tipp">Unsere Empfehlungen (antippen = Strich):</p><div data-zaehlen="strich">' +
          "".join('<div class="ub-strich"><button type="button" class="ub-zahl"><span>%s</span><span class="ub-anz"></span></button><span class="ub-summe"></span><button type="button" class="ub-minus" title="Strich zurück" aria-label="Strich zurück">−</button></div>' % t for t, _ in MASSNAHMEN) + '</div>'
          '<p class="pr-hilfe"><b>Satzbausteine:</b> Ich stimme für …, weil … · Dagegen spricht, dass … · Ich finde …, weil …</p>', "ge-dicht"),

    M.schluss(auftrag("→", "<b>Schreibe</b> eine Frage auf, die für dich noch offen ist.", "●○○ D"), "Offene Frage"),
]

R.zeige("monsun-sicherung-transfer", "Monsun in Indien, Doppelstunde (Geo 7)", "Präsentation Geografie Klasse 7: Den Monsun erklären und Maßnahmen für Reisbauern bei spätem Regen beurteilen.", FOLIEN, STIL)
