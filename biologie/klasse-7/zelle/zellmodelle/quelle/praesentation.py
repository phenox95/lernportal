#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Zellmodelle. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

STIL = """
.zm-drei { display: grid; grid-template-columns: 330px minmax(0, 1fr) 330px; grid-gap: 22px; }
.zm-drei .ze-foto img { height: 290px; object-fit: cover; }
.zm-drei svg { display: block; width: 100%; height: 290px; }
.zm-drei .weiss { background: #eef0e2; }
.zm-klein { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 18px; margin-bottom: 14px; }
.zm-klein img, .zm-klein svg { display: block; width: 100%; height: 96px; object-fit: cover; background: #eef0e2; }
.zm-klein p { font-size: 19px; }
.pr-tab.zm-tab { font-size: 19px; }
.pr-tab.zm-tab td { padding: 6px 10px; }
.zm-paare { display: grid; grid-template-columns: minmax(0, 1fr) 210px; grid-gap: 2px 14px; -webkit-align-items: center; align-items: center; font-size: 21px; }
.zm-paare p { margin: 0; }
"""
FOTO = R.FOTOS.img("wasserpest", "Mikroskopbild: Zellen der Wasserpest mit Zellwänden und vielen grünen Chloroplasten")
FABRIK = R.FOTOS.img("fabrik", "Eine Fabrik mit Schornsteinen, Hallen, Leitungen und Zaun")
WERKE = (("Die Steuerzentrale steuert alles.", "Zellkern"), ("Das Kraftwerk liefert Energie.", "Mitochondrium"), ("Das Lager speichert Vorräte.", "Vakuole"), ("Die Außenwand gibt Halt.", "Zellwand"), ("Das Tor lässt etwas herein oder nicht.", "Zellmembran"), ("Die Anlage stellt Zucker her.", "Chloroplast"))
LAGEN = (("Du willst wissen, wie eine Zelle wirklich aussieht.", "1, das ist A: Mikroskopbild"), ("Du willst alle Bestandteile mit ihren Namen lernen.", "2, das ist B: Schema"), ("Du willst dir merken, wozu der Zellkern da ist.", "3, das ist C: Fabrik"), ("Du willst wissen, wie schnell die Zelle wächst.", "Faust: Keine Darstellung zeigt das."))
TAB = (("Schema", "alle Bestandteile klar und beschriftet", "Größe, Farbe, Raum, Bewegung"), ("Mikroskopbild", "echte Form und Aufbau", "Aufgaben, viele Bestandteile schwer erkennbar, nur ein Schnitt"), ("Fabrik", "Aufgaben (Steuerung, Energie, Lager)", "Aussehen, Leben, Wachstum, Teilung"))
KLEIN = '<div class="zm-klein ub-raster-3">' + R.frei(FOTO, "A Mikroskopbild") + R.frei(bild("../../bilder/modell-pflanzenzelle.webp", 1600, 900, "Schema einer aufgeschnittenen Pflanzenzelle"), "B Schema") + R.frei(FABRIK, "C Fabrik") + '</div>'
QUELLEN = R.nachweis("wasserpest", "fabrik", R.MODELLBILD)

FOLIEN = [
    titel(R.PHASE, "Zellmodelle", "Drei Bilder, eine Zelle", R.FOTOS.figur("wasserpest", "Zellen der Wasserpest unter dem Mikroskop", "Wasserpest unter dem Mikroskop.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, auf dem Arbeitsblatt"), "Was weißt du noch?", auftrag(1, "<b>Entscheide</b> und <b>begründe</b>: Richtig oder falsch?", "●○○ D") + R.aussagen((("Tierzellen haben Chloroplasten.", False, "Chloroplasten gibt es nur in grünen Pflanzenzellen."),)) + '<div style="height:22px"></div>' +
          auftrag(2, "<b>Nenne</b> zwei Bestandteile, die Pflanzenzelle und Tierzelle gemeinsam haben.", "●○○ D") + R.kurz("Zum Beispiel: <b>Zellkern</b>, <b>Zellmembran</b>, <b>Zellplasma</b>, <b>Mitochondrium</b>.", "Vorschlag zeigen") + R.VORLESEN, "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 0, "alle"), "Dreimal eine Pflanzenzelle", '<div class="zm-drei">' + R.frei(FOTO, "Eine Pflanzenzelle") + '<div class="ze-foto"><div class="weiss">%s</div><p>Eine Pflanzenzelle</p></div>' % R.zellmodell(440) + R.frei(FABRIK, "„Die Zelle ist eine kleine Fabrik.“") + '</div><div style="height:22px"></div>' +
          auftrag(1, "<b>Beschreibe</b>, was du auf den drei Bildern siehst.", "●○○ D") + QUELLEN, "ge-dicht pr-dunkel"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Welches Bild zeigt die Zelle richtig?", "Welche Frage stellt sich euch?"]),

    folie("Vergleichen", kopfzeile("Erarbeitung, Vergleichen", 6, "allein, dann zu zweit"), "Drei Modelle vergleichen", KLEIN + auftrag("A1", "<b>Vergleiche</b> die drei Modelle. <b>Ergänze</b>: Was zeigt das Modell, was nicht?", "●●○ E") + '<div data-aufdeck class="ub-voll"><table class="pr-tab zm-tab"><thead><tr><th style="width:18%">Modell</th><th>zeigt</th><th>zeigt nicht</th></tr></thead><tbody>' +
          "".join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % (n, R.deck(a), R.deck(b)) for n, a, b in TAB) + '</tbody></table><div class="ub-knoepfe"><button type="button" class="knopf ub-alle">Lösung zeigen</button><button type="button" class="knopf ub-neu">Verdecken</button><span class="ub-stand">Feld antippen zeigt eine Antwort.</span></div></div>' + QUELLEN, "ge-dicht"),

    folie("Zuordnen", kopfzeile("Erarbeitung, Zuordnen", 5, "allein, dann zu zweit"), "Stationen der Fabrik", '<p class="pr-tipp" style="margin:0 0 8px">Nutzt auf dem Arbeitsblatt die Bilder B (Schema) und C (Fabrik).</p>' + auftrag("A2", "<b>Beschreibe</b> die Stationen 1 bis 6 in C. <b>Ordne</b> jeder Station einen Bestandteil aus B zu. <b>Begründe</b> zwei Zuordnungen.", "●○○ D") +
          R.zwei('<div data-ablegen><p class="pr-tipp" style="margin:0 0 8px">Prüft danach hier eure Zuordnung:</p><div class="zm-paare ub-voll">' + "".join("<p>%s</p>%s" % (t, R.ziel(z, "Feld: " + t)) for t, z in WERKE) + '</div><div class="ub-vorrat" style="margin-top:8px">' + "".join(R.karte(w) for w in ("Zellkern", "Zellmembran", "Zellwand", "Chloroplast", "Mitochondrium", "Vakuole")) + '</div>' + R.knoepfe(True) + '</div>', '<div style="background:#eef0e2">%s</div>' % R.zellmodell(400) + R.nachweis(R.MODELLBILD), "minmax(0,1fr) 400px"), "ge-dicht"),

    folie("Beurteilen", kopfzeile("Erarbeitung, Beurteilen", 4, "allein, dann zu zweit"), "Fabrik: gut und schlecht", R.zwei(auftrag("A3", "<b>Beurteile</b>: Was zeigt die Fabrik (C) gut, was eher schlecht? <b>Begründe</b> mit Beispielen.", "●●○ E") + '<p class="pr-hilfe"><b>Satzbausteine:</b> C zeigt gut, dass … · C zeigt schlecht, dass … · Das merke ich mir leichter, weil …</p>' +
          R.prueft(("Gut: Man versteht die Aufgaben der Bestandteile.", "Gut: Man kann sich die Stationen leichter merken.", "Schlecht: Die Fabrik lebt nicht, wächst nicht und teilt sich nicht.", "Schlecht: Die Zelle sieht ganz anders aus.")), R.frei(FABRIK) + R.nachweis("fabrik"), "minmax(0,1fr) 480px"), "ge-dicht"),

    folie("Standpunkt", kopfzeile("Sicherung, Standpunkt", 4, "alle, Finger zeigen"), "Welche Darstellung passt?", KLEIN + auftrag("S1", "<b>Entscheide</b>: Welche Darstellung passt? <b>Zeige</b> mit den Fingern 1 = A, 2 = B, 3 = C oder eine Faust = keine.", "●●○ E") + '<div data-aufdeck class="ub-voll"><table class="pr-tab zm-tab"><tbody>' + "".join('<tr><td style="width:56%%">%s</td><td>%s</td></tr>' % (a, R.deck(b)) for a, b in LAGEN) + '</tbody></table></div>' + QUELLEN, "ge-dicht"),

    folie("Merksatz", kopfzeile("Sicherung, Merksatz", 4, "zu zweit, dann alle"), "Unser Merksatz", R.FRAGE + auftrag("S2", "<b>Formuliere</b> einen Merksatz zu Modellen. <b>Lies</b> ihn deinem Partner oder deiner Partnerin vor.", "●●○ E–F") + R.schreib("Merksatz der Klasse", "Merksatz der Klasse hier eintippen", 110) + R.prueft(("Ein Modell zeigt nur einen Teil der Wirklichkeit.", "Schema, Mikroskopbild und Fabrik zeigen Verschiedenes.", "Wir wählen das Modell, das zur Frage passt."), "Prüft den Merksatz der Klasse") +
          R.kurz("Ein <b>Modell</b> zeigt nur einen Teil der Wirklichkeit. <b>Schema</b>, <b>Mikroskopbild</b> und <b>Analogie</b> zeigen Verschiedenes. Wir wählen das Modell, das zu unserer Frage passt.", "Vorschlag zeigen"), "ge-dicht"),

    folie("Entwerfen", kopfzeile("Transfer, Entwerfen", 6, "allein oder zu zweit"), "Unser eigenes Zellmodell", R.zwei(auftrag("A4", "<b>Entwirf</b> ein eigenes Zellmodell. <b>Zeichne</b> eine Skizze im Heft und <b>notiere</b> je Bestandteil ein Material.", "●●○ E") + '<p class="pr-hilfe"><b>Ideen:</b> Karton, Folie, Knete, Alufolie, Perlen, Beutel mit Wasser</p>' +
          R.prueft(("Alle Bestandteile kommen vor (Pflanzenzelle: sieben).", "Zu jedem Bestandteil steht ein passendes Material.", "Die Zellwand liegt außen, die Zellmembran innen.", "Die Vakuole ist groß."), "Prüft den Bauplan"), '<div style="background:#eef0e2">%s</div>' % R.zellmodell(500) + R.nachweis(R.MODELLBILD), "minmax(0,1fr) 500px"), "ge-dicht"),

    folie("Dein Modell", kopfzeile("Transfer, Erweiterung", 4, "allein oder zu zweit"), "Dein Modell und die Fabrik", R.zwei(auftrag("A5", "<b>Vergleiche</b> deinen Entwurf aus A4 mit der Fabrik C. <b>Nenne</b> einen Vorteil und eine Grenze.", "●●● F") + R.prueft(("Vorteil: Das eigene Modell lässt sich anfassen und bauen.", "Grenze: Es zeigt keine Vorgänge wie Zellatmung.", "Grenze: Es bleibt ein Ausschnitt der Wirklichkeit.")), R.frei(FABRIK) + R.nachweis("fabrik"), "minmax(0,1fr) 480px"), "ge-dicht"),

    folie("Exit-Ticket", kopfzeile("Reflexion", 4, "allein, auf einem Zettel"), "Exit-Ticket", R.FRAGE + auftrag("A6", "<b>Beantworte</b> unsere Frage von heute in zwei Sätzen.", "●●○ E") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Das Schema zeigt …, aber nicht … · Wir wählen das Modell, das …</p>'),
]

R.zeige("zellmodelle", "Zellmodelle (Bio 7)", "Präsentation Biologie Klasse 7: Mikroskopbild, Schema und Fabrik als Modelle der Zelle vergleichen.", FOLIEN, STIL)
