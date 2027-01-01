#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Mikroskopische Zeichnung und Pflanzenzelle. Schreibt ../index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

NUMMERN = {"Zellwand": 1, "Zellmembran": 2, "Zellplasma": 3, "Vakuole": 4, "Zellkern": 5, "Chloroplast": 6, "Mitochondrium": 7}
WOERTER = ("Zellkern", "Vakuole", "Zellwand", "Mitochondrium", "Zellplasma", "Chloroplast", "Zellmembran")
STIL = """
.zn-zwei { display: grid; grid-template-columns: 330px 440px; grid-gap: 24px; }
.zn-zwei div { background: #fff; }
.zn-zwei img { display: block; width: auto; height: 292px; margin: 0 auto; }
.zn-zwei p { margin: 0; padding: 5px 12px; background: var(--color-paper-2); font-size: 21px; font-weight: 700; }
.zn-gv { margin: 18px 0; padding: 16px 20px; background: var(--color-paper-2); }
.zn-gv p { margin: 0 0 10px; font-size: 22px; }
.zn-gv p:last-child { margin: 0; }
.zn-gv input { width: 84px; height: 48px; box-sizing: border-box; border: 2px solid var(--color-ink); border-radius: 0; background: #fff; font: 700 24px/1 Andika, sans-serif; text-align: center; color: var(--color-ink); }
.zn-gv output { font-size: 28px; font-weight: 700; }
.zn-alge .ub-schritt { min-height: 0; padding: 0; background: #fff; text-align: center; font-size: 22px; font-weight: 700; }
.zn-alge .ub-schritt img { display: block; width: 100%; height: auto; }
.zn-alge .ub-platz { left: 8px; top: 8px; border: 2px solid #072311; }
.zn-tab { width: 100%; }
.zn-tab td { padding: 3px 8px; font-size: 21px; }
table.zn-tab td { padding: 3px 8px; }
.zn-tab .ub-ziel { display: block; height: 44px; }
.zn-tab .ub-ziel .ub-karte { width: 100%; min-height: 0; height: 100%; padding: 0 12px; }
.zn-m2 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 14px; }
.zn-m2 > div { padding: 12px 14px; background: var(--color-paper-2); }
.zn-m2 p { min-height: 108px; margin: 0 0 8px; font-size: 18px; line-height: 1.33; }
.zn-m2 .ub-ziel { display: block; height: 46px; }
.zn-m2 .ub-ziel .ub-karte { width: 100%; min-height: 0; height: 100%; padding: 0 8px; text-align: center; }
.pr-folie[data-einfach] .zn-merk .pr-schritt { max-width: none; margin: 0 0 16px; font-size: 27px; line-height: 1.35; }
.zn-paar { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 14px; }
html.lp-lesen-schmal .pr-folie .zn-zwei img { width: 100% !important; height: auto !important; }
html.lp-lesen-schmal .pr-folie .zn-m2 p { min-height: 0; }
html.lp-lesen-schmal .pr-folie .zn-alge .ub-folge.ub-folge { grid-template-columns: 1fr 1fr !important; }
"""
SKRIPT = """<script>
(function () {
  "use strict";
  [].forEach.call(document.querySelectorAll(".zn-gv"), function (r) {
    var e = r.querySelectorAll("input"), a = r.querySelector("output");
    function rechne() { var n = +e[0].value * +e[1].value; a.textContent = n ? n + "-fach" : ""; }
    e[0].addEventListener("input", rechne); e[1].addEventListener("input", rechne);
  });
})();
</script>
"""


def zeichnung(n, w, h, alt):
    return bild("bilder/%s.webp" % n, w, h, alt)


def alge(n, alt="Schraubenalge"):
    return zeichnung("alge-" + n.lower(), 900, 900, "Bild %s: %s" % (n, alt))


def weg(name, zeichen, *absaetze):
    return '<div><p class="pr-niveau">%s</p><h3>%s</h3>%s</div>' % (zeichen, name, "".join("<p>%s</p>" % a for a in absaetze))


SVG, PUNKTE = R.zellpunkte("pflanze", NUMMERN)

FOLIEN = [
    titel(R.PHASE, "Mikroskopische Zeichnung und Pflanzenzelle", "Stunde 6 der Reihe Die Zelle", R.FOTOS.figur("schraubenalge-100", "Fäden der Schraubenalge unter dem Mikroskop, darin grüne Spiralen", "Schraubenalge, Objektiv 10×.", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:56px">'),

    folie("Do Now", kopfzeile("Do Now", 4, "allein, ins Heft"), "Zwei Zeichnungen, dieselbe Alge", R.zwei('<div class="zn-zwei"><div>%s<p>Zeichnung A</p></div><div>%s<p>Zeichnung B</p></div></div>' % (zeichnung("zeichnung-a", 900, 900, "Zeichnung A: viele kleine Kreise und Punkte, nichts beschriftet"), zeichnung("zeichnung-b", 932, 621, "Zeichnung B: wenige große Zellen mit Zellwand, Zellkern und Chloroplast, beschriftet")),
          '<div class="ge-text"><h3>Regel 1</h3><p>„Zeichnet nur, was ihr wirklich seht.“</p><p>Beide haben sich daran gehalten.</p></div>', "794px minmax(0,1fr)") + '<div style="height:18px"></div>' + auftrag("a", "<b>Vergleiche</b> Zeichnung A und Zeichnung B.", "●●○ E") + auftrag("b", "<b>Beschreibe</b> zwei Unterschiede. Schreibe in dein Heft.", "●○○ D"), "ge-dicht"),

    fragenfeld(4, ["Was ist bei A und B unterschiedlich?", "Beide haben gezeichnet, was im Mikroskop zu sehen war. Warum ist A trotzdem nicht gut?", "Was hätte bei A anders gemacht werden müssen?", "Welche Frage stellt sich euch dazu?"]).replace("<h2>Welche Fragen stellen sich euch?</h2>", "<h2>Nur B bekommt volle Punktzahl. Wie kann das sein?</h2>"),

    folie("Zoom", kopfzeile("Erarbeitung I", 8, "alle"), "Was passiert beim Zoomen?", R.zwei(R.lupe(((R.FOTOS.img("haus", "Ein ganzes Haus aus Backstein"), "36% 58%"), (R.FOTOS.img("ziegelwand", "Ausschnitt: eine Wand aus Backsteinen"), "50% 45%"), (R.FOTOS.img("ziegel-nah", "Ausschnitt: wenige Steine mit Rissen und Fugen"), "35% 50%")),
          ("Das ganze Haus, aber keine Details", "Nur die Wand: Die Steine sind gut zu sehen", "Nur wenige Steine: Sogar die Oberfläche ist zu sehen"), "Zoom", "width:573px;height:430px"),
          auftrag(1, "<b>Beschreibe</b>, was sich beim Zoomen verändert: Wie groß ist der Ausschnitt? Wie viele Einzelheiten siehst du?", "●●○ E") + '<div class="zn-gv"><p><b>Gesamtvergrößerung = Objektiv × Okular</b></p><p><input type="number" min="1" value="40" aria-label="Objektiv"> × <input type="number" min="1" value="10" aria-label="Okular"> = <output>400-fach</output></p></div><p class="pr-tipp">Achtung: mal rechnen, nicht plus!</p>' + R.nachweis("haus", "ziegelwand", "ziegel-nah"), "600px minmax(0,1fr)"), "ge-dicht"),

    folie("Mikroskop-Trainer", kopfzeile("Erarbeitung I", 0, "freiwillig, zu zweit"), "Mikroskop-Trainer", R.trainer(auftrag("+", "<b>Stelle</b> das Zwiebelhäutchen scharf. Beginne mit dem kleinsten Objektiv. <b>Beschreibe</b>, wie sich das Bild bei stärkerer Vergrößerung verändert.", "●●○ E")), "ge-dicht"),

    folie("M1 Eine Alge", kopfzeile("Erarbeitung I", 3, "zu zweit"), "M1 Eine Alge, vier Vergrößerungen", '<div class="zn-alge">' + auftrag("A", "<b>Ordne</b> die Bilder W, X, Y und Z. Beginne mit der schwächsten Vergrößerung.", "●●○ E") + R.folge([(p, alge(n) + n) for p, n in ((3, "W"), (1, "X"), (4, "Y"), (2, "Z"))], "grid-template-columns:repeat(4,minmax(0,1fr))", True) + '</div><p class="pr-tipp">Alle Bilder zeigen die Schraubenalge (Spirogyra). Tippe die Bilder der Reihe nach an.</p>', "ge-dicht"),

    folie("Merksatz", kopfzeile("Sicherung, Merksatz", 3, "alle"), "Genau hinsehen lohnt sich", R.zwei('<div class="zn-merk"><p class="pr-schritt pr-hilfe" data-s="1"><b>Je stärker die Vergrößerung, desto kleiner ist der Ausschnitt.</b></p><p class="pr-schritt pr-hilfe" data-s="2"><b>Aber: Desto mehr Einzelheiten der Zelle kann man erkennen.</b></p><p class="pr-schritt" data-s="3">Zellwand, Zellkern, Chloroplast: Das haben wir bei der Alge erkannt.</p><p class="pr-schritt" data-s="4"><b>Sind das schon alle Bestandteile einer Pflanzenzelle?</b></p></div>',
          '<div class="zn-paar">%s%s</div>' % (R.foto("schraubenalge-100", "Mehrere lange Fäden der Schraubenalge, klein", "100-fach"), R.foto("schraubenalge-400", "Wenige Zellen der Schraubenalge, groß: Zellwand und grüne Spirale", "400-fach")) + R.nachweis("schraubenalge-100") + '<div class="zn-paar" style="margin-top:14px"><div class="ze-foto" style="width:165px">%s<p>Bild W, 400-fach</p></div></div>' % alge("W"), "minmax(0,1fr) 560px"), "ge-dicht", "data-aufbau data-einfach"),

    folie("Die Pflanzenzelle", kopfzeile("Erarbeitung II", 15, "allein, Arbeitsblatt 06"), "Die Pflanzenzelle", '<div data-ablegen>' + R.zwei(R.zellziffern("pflanze", NUMMERN, "Modell einer Pflanzenzelle, oben aufgeschnitten, mit den Ziffern 1 bis 7") + R.vorrat(*WOERTER) + R.knoepfe(True), auftrag("1a", "<b>Trage</b> die Namen der Zellbestandteile in die Tabelle <b>ein</b>.", "●○○ D") + '<table class="pr-tab zn-tab"><thead><tr><th style="width:60px">Nr.</th><th>Zellbestandteil</th></tr></thead><tbody>' + "".join('<tr><td><b>%d</b></td><td>%s</td></tr>' % (n, R.ziel(t, "Zellbestandteil %d" % n)) for t, n in NUMMERN.items()) + '</tbody></table><p class="pr-nachweis ge-fest">%s</p>' % R.MODELLBILD, "590px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Wähle deinen Weg", kopfzeile("Erarbeitung II", 0, "allein, Arbeitsblatt 06"), "Wähle deinen Weg", '<div class="ze-karten ub-raster-1" style="grid-template-columns:repeat(3,minmax(0,1fr))">' + weg("Basis", "●○○ D", "Du bekommst das <b>Arbeitsblatt mit Starthilfe</b>: Zwei Felder sind schon ausgefüllt.", "Nutze den <b>Wortspeicher</b> und die <b>Funktionskarten M2</b>.", "Beginne mit den Bestandteilen, die du von der Alge kennst.") +
          weg("Regel", "●●○ E", "Du bekommst das <b>Arbeitsblatt ohne Starthilfe</b>.", "Nutze den <b>Wortspeicher</b>.", "Nutze die <b>Funktionskarten M2</b> erst, wenn du bei Aufgabe b nicht weiterkommst.") + weg("Erweiterung", "●●● F", "Du bekommst das <b>Arbeitsblatt ohne Starthilfe</b>.", "Aufgabe b ohne M2: Nutze dein Biologiebuch. M2 nur zur Kontrolle.", "<b>Zusatz: Erkläre</b>, warum man bei der Alge (Bild W) nicht alle sieben Bestandteile erkennen kann.") + '</div>'),

    folie("M2 Funktionen", kopfzeile("Erarbeitung II, Hilfe", 0, "allein, Arbeitsblatt 06"), "M2 Was machen die Zellbestandteile?", '<div data-ablegen>' + auftrag("1b", "<b>Ordne</b> jeder Aufgabe den passenden Zellbestandteil zu.", "●○○ D") + R.vorrat(*WOERTER) + '<div class="zn-m2 ub-raster-1">' + "".join('<div><p><b>%s</b> %s</p>%s</div>' % ("ABCDEFG"[i], t, R.ziel(w, "Feld " + "ABCDEFG"[i])) for i, (w, t) in enumerate((
        ("Chloroplast", "Hier wird mit Licht Traubenzucker hergestellt (Fotosynthese). Enthält den grünen Farbstoff."), ("Zellwand", "Gibt der Zelle ihre feste Form und schützt sie."), ("Mitochondrium", "Gewinnt Energie aus Traubenzucker für die Zelle. „Kraftwerk der Zelle“."), ("Zellplasma", "Flüssigkeit, die die Zelle ausfüllt. Hier laufen viele Vorgänge der Zelle ab."),
        ("Zellkern", "Enthält die Erbsubstanz und steuert die Prozesse in der Zelle."), ("Zellmembran", "Dünne Haut um das Zellplasma. Bestimmt, welche Stoffe hinein- und hinausgelangen."), ("Vakuole", "Großer Speicher für Wasser und gelöste Stoffe. Drückt von innen und macht die Zelle fest.")))) + '<div style="background:none;padding:0">' + R.knoepfe(True) + '</div></div></div>', "ge-dicht"),

    folie("Lösung", kopfzeile("Sicherung, Vergleich", 6, "alle, Arbeitsblatt 06"), "Die Pflanzenzelle: Lösung zum Antippen", R.entdecker((("Pflanzenzelle", "0 0 1600 900", SVG, PUNKTE),), "Tippe eine Ziffer an", "Dann erscheinen der Name und die Aufgabe.", '<p class="pr-auftrag"><span><b>Vergleiche</b> mit deiner Lösung auf dem Arbeitsblatt.</span></p><p class="pr-nachweis ge-fest">%s</p>' % R.MODELLBILD, "820px minmax(0,1fr)"), "ge-dicht"),

    folie("Blitzlicht", kopfzeile("Reflexion, Blitzlicht", 2, "alle"), "Was bleibt hängen?", R.FRAGE + R.zwei(auftrag(1, "<b>Nenne</b> einen Zellbestandteil und seine Aufgabe, ohne auf dein Arbeitsblatt zu schauen.", "●○○ D") + '<p class="pr-hilfe"><b>Ausblick:</b> Das Do Now in der nächsten Stunde fragt die sieben Bestandteile der Pflanzenzelle ab.</p>', '<div class="ge-text"><h3>Hausaufgabe (freiwillig)</h3><p><b>Nenne</b> zu Hause ohne Hilfe die sieben Bestandteile der Pflanzenzelle und ihre Aufgaben.</p><p><b>Überprüfe</b> dich dann mit deinem Arbeitsblatt.</p></div>', "minmax(0,1fr) 440px")),

    R.ich_kann(2, ("Ich kann die Bestandteile einer Pflanzenzelle <b>benennen</b>.", "Ich kann die Aufgaben der Zellbestandteile <b>beschreiben</b>.", "Ich kann die Gesamtvergrößerung eines Mikroskops <b>berechnen</b>.")),
]

R.zeige("mikroskopische-zeichnung", "Mikroskopische Zeichnung und Pflanzenzelle (Bio 7)", "Präsentation Biologie Klasse 7: Vergrößerung, mikroskopische Zeichnung und die sieben Bestandteile der Pflanzenzelle.", FOLIEN, STIL, SKRIPT, direkt=True)
