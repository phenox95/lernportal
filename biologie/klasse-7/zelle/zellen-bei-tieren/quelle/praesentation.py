#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Zellen bei Tieren. Schreibt ../index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

A = R.zellziffern("tier", {"Zellkern": 1, "Zellmembran": 2, "Zellplasma": 3}, "Zelle A mit den Ziffern 1, 2 und 3")
B = R.zellziffern("pflanze", {"Zellkern": 1, "Zellwand": 4, "Chloroplast": 5}, "Zelle B mit den Ziffern 1, 4 und 5")
QUELLE = '<p class="pr-nachweis ge-fest">%s · Pflanzenzelle: eigene Berechnung</p>' % R.TIERMODELL
TIERTEILE = ("Zellkern", "Zellmembran", "Zellplasma", "Mitochondrium")
PFLANZENTEILE = ("Zellkern", "Zellmembran", "Zellplasma", "Mitochondrium", "Zellwand", "Chloroplast")
STIL = """
.zt-ab { display: grid; grid-gap: 10px; }
.zt-ab > div { position: relative; }
.zt-ab b.zt-b { position: absolute; left: 0; top: 0; width: 50px; height: 46px; background: #072311; font-size: 28px; line-height: 46px; text-align: center; color: #fff; }
.zt-tab table.pr-tab td { padding: 3px 8px; }
.zt-tab .ub-ziel { display: block; height: 38px; }
.zt-tab .ub-ziel .ub-karte { width: 100%; min-height: 0; height: 100%; padding: 0 12px; }
.zt-zwei { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 28px; }
.zt-zwei img { display: block; width: 100%; height: 350px; object-fit: cover; }
.zt-zwei p { margin: 12px 0 0; font-size: 26px; }
.zt-frage { margin-top: 20px; font-size: 27px; }
html.lp-lesen-schmal .pr-folie .zt-zwei img { height: 150px !important; }
"""


def ab(hoch=False):
    return '<div class="zt-ab"%s><div>%s<b class="zt-b">A</b></div><div>%s<b class="zt-b">B</b></div></div>' % (' style="width:%s"' % hoch if hoch else "", A, B)


T, TP = R.zellpunkte("tier", TIERTEILE)
P, PP = R.zellpunkte("pflanze", PFLANZENTEILE)

FOLIEN = [
    titel(R.PHASE, "Zellen bei Tieren", "Stunde 7 der Reihe Die Zelle", R.FOTOS.figur("haut", "Ein Marienkäfer läuft über einen Handrücken", "Käfer auf Haut.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 5, "allein, ins Heft"), "Erinnerst du dich an die Pflanzenzelle?", R.zwei(auftrag("a", "<b>Nenne</b> vier Bestandteile einer Pflanzenzelle.", "●○○ D") + auftrag("b", "<b>Unterstreiche</b> den Bestandteil, der der Zelle ihre feste Form gibt.", "●○○ D") + R.VORLESEN + R.schreib("Antwort", "Hier könnt ihr sammeln", 150), R.foto("wasserpest", "Zellen der Wasserpest mit grünen Chloroplasten", "Zellen der Wasserpest") + R.nachweis("wasserpest"), "minmax(0,1fr) 400px"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 3, "zu zweit, Papier"), "Probiert es aus!", '<div class="zt-zwei"><div>%s<p><b>Papier: Zerreißt</b> euren Papierstreifen.</p></div><div>%s<p><b>Haut: Zieht</b> vorsichtig an der Haut auf eurem Handrücken. Lasst dann los.</p></div></div><p class="zt-frage"><b>Vergleicht</b> zu zweit: Was ist bei Papier und Haut anders?</p>' % (R.FOTOS.img("papier", "Zerknittertes Papier"), R.FOTOS.img("haut", "Haut auf einem Handrücken, ein Marienkäfer läuft darüber")) + R.nachweis("papier", "haut"), "ge-dicht pr-dunkel"),

    fragenfeld(3, ["Haut besteht aus Zellen. Papier besteht aus Pflanzenteilen. Was fällt euch auf?", "Was überrascht euch?", "Welche Frage stellt sich euch?"]),

    folie("Lesen", kopfzeile("Erarbeitung 1", 4, "allein, Arbeitsblatt 07"), "Lies den Text auf deinem Arbeitsblatt", R.FRAGE + R.zwei(auftrag(1, "<b>Lies</b> den Text und M1.") + auftrag(2, "<b>Markiere</b> pro Absatz höchstens zwei Schlüsselwörter.") + auftrag(3, "<b>Setze</b> ein ? an Stellen, die du nicht verstehst."), '<div class="ge-text"><h3>Lesestrategie</h3><p>Lies zuerst die Überschrift und das Bild.</p><p>Danach liest du den Text Absatz für Absatz.</p></div><p class="pr-hilfe"><b>Hilfe:</b> Du darfst dir den Text und die Aufgaben vorlesen lassen.</p>', "minmax(0,1fr) 420px")),

    folie("Aufgabe 2", kopfzeile("Erarbeitung 2", 5, "allein, Arbeitsblatt 07"), "Aufgabe 2: Zellbestandteile benennen", '<div data-ablegen class="zt-tab">' + R.zwei(ab() + QUELLE, auftrag(2, "<b>Benenne</b> die in M2 mit Ziffern gekennzeichneten Zellbestandteile. Beginne mit dieser Aufgabe.", "●○○ D") + '<table class="pr-tab"><thead><tr><th style="width:80px">Ziffer</th><th>Zellbestandteil</th></tr></thead><tbody>' + "".join('<tr><td><b>%d</b></td><td>%s</td></tr>' % (i + 1, R.ziel(w, "Ziffer %d" % (i + 1))) for i, w in enumerate(("Zellkern", "Zellmembran", "Zellplasma", "Zellwand", "Chloroplast"))) + '</tbody></table>' + R.vorrat("Zellkern", "Chloroplast", "Zellmembran", "Zellwand", "Zellplasma") + R.knoepfe(True), "400px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Aufgabe 1", kopfzeile("Erarbeitung 2", 5, "allein, dann zu zweit, Arbeitsblatt 07"), "Aufgabe 1: Nährstoffe", auftrag(1, "<b>Erkläre</b>, aus welchen Gründen Tierzellen ihre Nährstoffe nicht selbst herstellen können.", "●●○ E") + '<p class="pr-hilfe"><b>Tipp:</b> Welcher Zellbestandteil fehlt der Tierzelle? Schau auf deine Tabelle zu Aufgabe 2. Hilfen findest du auf der nächsten Folie.</p><div style="height:20px"></div>' + R.schreib("Antwort", "Hier eintippen", 170)),

    folie("Hilfen", kopfzeile("Erarbeitung 2, Hilfen", 0, "allein, Arbeitsblatt 07"), "Wähle deine Hilfe", '<div class="ze-karten ub-raster-1" style="grid-template-columns:repeat(3,minmax(0,1fr))">' + "".join('<div><p class="pr-niveau">%s</p><h3>%s</h3>%s</div>' % x for x in (
        ("●○○ D", "Wortspeicher und Lückensatz", "<p>Zell-kern · Zell-wand<br>Zell-plas-ma<br>Zell-mem-bran<br>Chlo-ro-plast<br>Mi-to-chon-dri-en</p><p>Tierzellen haben keine ________, deshalb können sie keine ________ betreiben.</p>"), ("●●○ E", "Satzbausteine", "<p>Tierzellen haben keine …</p><p>Deshalb können sie …</p><p>Sie müssen Nährstoffe …</p>"),
        ("●●● F", "Zusatzaufgabe", "<p><b>Erkläre</b>, wozu Pflanzenzellen Chloroplasten und Mitochondrien brauchen.</p>"))) + '</div>'),

    folie("Aufgabe 3", kopfzeile("Erarbeitung 3", 8, "zu zweit, Arbeitsblatt 07"), "Aufgabe 3: Tier oder Pflanze?", '<div data-ablegen class="zt-tab">' + R.zwei(ab() + QUELLE, auftrag(3, "<b>Ordne</b> die Zellen in M2 den Pflanzen oder den Tieren zu. <b>Begründe</b> deine Zuordnung.", "●●○ E") + '<table class="pr-tab"><thead><tr><th style="width:80px">Zelle</th><th>Zuordnung</th></tr></thead><tbody><tr><td><b>A</b></td><td>%s</td></tr><tr><td><b>B</b></td><td>%s</td></tr></tbody></table>' % (R.ziel("Tierzelle", "Zelle A"), R.ziel("Pflanzenzelle", "Zelle B")) + R.vorrat("Pflanzenzelle", "Tierzelle") + R.knoepfe(True) + '<p class="pr-hilfe"><b>Satzbausteine:</b><br>Zelle A ist eine …, weil …<br>Zelle B ist eine …, weil …<br>Ich erkenne das an …</p>', "400px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Zellen erkunden", kopfzeile("Erarbeitung 3", 4, "zu zweit"), "Was hat die Tierzelle, was fehlt ihr?", R.entdecker((("Pflanzenzelle", "0 0 1600 900", P, PP), ("Tierzelle", "0 0 1600 900", T, TP)), "Tippe eine Ziffer an", "Wähle oben Pflanzenzelle oder Tierzelle.", '<p class="pr-auftrag"><span><b>Vergleiche</b> die beiden Zellen: Welche Teile findest du nur in einer Zelle?<span class="pr-niveau">●●○ E</span></span></p>' + QUELLE, "760px minmax(0,1fr)"), "ge-dicht"),

    folie("Vergleich", kopfzeile("Sicherung 2, Vergleich", 5, "alle"), "Tierzelle und Pflanzenzelle im Vergleich", auftrag(4, "<b>Vergleiche</b> Tierzelle und Pflanzenzelle: ja oder nein?", "●●○ E") + R.zwei(R.janein(("Bestandteil", "Tierzelle", "Pflanzenzelle"), (("Zellmembran", True, True), ("Zellplasma", True, True), ("Zellkern", True, True), ("Mitochondrien", True, True), ("Zellwand", False, True), ("Chloroplasten", False, True))), R.kurz("Tierzellen haben Zellmembran, Zellplasma, Zellkern und Mitochondrien. Sie haben <b>keine Zellwand</b> und <b>keine Chloroplasten</b>.", "Merksatz zeigen"), "minmax(0,1fr) 420px"), "ge-dicht"),

    folie("Zurück zum Anfang", kopfzeile("Reflexion", 4, "alle, dann allein"), "Zurück zum Anfang", R.FRAGE + R.zwei(auftrag(1, "Papier wird aus Holz gemacht. <b>Erkläre</b>, welchen Zellbestandteil du beim Zerreißen von Papier zerstörst.", "●●○ E") + R.schreib("Antwort", "Hier eintippen", 100) + '<p class="pr-hilfe" style="margin-top:20px"><b>Exit-Ticket: Nenne</b> einen Unterschied zwischen Tierzelle und Pflanzenzelle. Schreib auf den Zettel und gib ihn ab.</p>', R.foto("papier", "Zerknittertes Papier", "Papier") + R.nachweis("papier"), "minmax(0,1fr) 400px"), "ge-dicht"),

    folie("Papier und Wald", kopfzeile("Vertiefung, Geografie und Nachhaltigkeit", 5, "zu zweit"), "Papier aus Zellwänden, und der Wald?", R.zwei('<div class="ge-text"><p>Papier besteht aus Fasern aus Holz. Das sind vor allem die Zellwände von Pflanzenzellen.</p><p>Die Fasern von Altpapier lassen sich mehrfach nutzen. So wird weniger Holz gebraucht.</p></div><div style="height:14px"></div>' + auftrag(1, "<b>Nenne</b> je ein Argument dafür und dagegen, dass eure Schule Recyclingpapier benutzt.", "●●○ E") + auftrag(2, "<b>Beurteile</b> dann und <b>begründe</b> deine Meinung.", "●●● F") + R.schreib("Antwort", "Hier eintippen", 120),
          '<div class="ge-text"><h3>Wortspeicher</h3><p>Holz · Wald · Zell-wand<br>Alt-pa-pier · Fa-sern</p><h3>Satzbausteine</h3><p>Dafür spricht, dass …</p><p>Dagegen spricht, dass …</p><p>Ich finde …, weil …</p></div>', "minmax(0,1fr) 380px"), "ge-dicht"),

    R.ich_kann(2, ("Ich kann den Bau einer Tierzelle <b>beschreiben</b>.", "Ich kann Tierzelle und Pflanzenzelle <b>vergleichen</b>.", "Ich kann <b>erklären</b>, warum Tierzellen keine Fotosynthese betreiben können.", "Ich kann <b>beurteilen</b>, ob Recyclingpapier sinnvoll ist, und mein Urteil <b>begründen</b>.")),
]

R.zeige("zellen-bei-tieren", "Zellen bei Tieren (Bio 7)", "Präsentation Biologie Klasse 7: Bau der Tierzelle und Vergleich mit der Pflanzenzelle.", FOLIEN, STIL, direkt=True)
