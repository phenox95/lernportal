#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Stoffwechsel, Stunde 3 „Der schwarze Apfel“ (Nährstoffe nachweisen). Schreibt ../praesentation/index.html

Quellen: Iod-Stärke-Test am Apfel (dunkel = Stärke, der Abbau beginnt am Kerngehäuse): DLR Rheinland-Pfalz, Reifetest Kernobst.
Nährwerte: Bosch BKK, Nährwert-ABC, auf 100 g umgerechnet und gerundet."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, schritte, selbst, titel  # noqa: E402
from praes_uebung import FRAGE, aussagen, karte, knoepfe, schreib, ziel, zwei  # noqa: E402

F = R.FOTOS
ESSEN = (("kartoffel", "Kartoffel"), ("brot", "Brot"), ("kaese", "Käse"), ("chips", "Chips"), ("gurke", "Gurke"))
WERTE = (("Kartoffel", 18, 0, 3), ("Brot", 44, 1, 7), ("Käse", 0, 22, 25), ("Chips", 40, 37, 6), ("Gurke", 2, 0, 1))
DLR = "Nach DLR Rheinland-Pfalz, Reifetest Kernobst"

STIL = """.sa-paar { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 40px; }
.sa-paar > div { text-align: center; }
.sa-paar img { display: block; width: auto; height: 380px; max-width: 100%; margin: 0 auto; background: #fff; }
.sa-paar p { margin: 12px 0 0; font-size: 27px; line-height: 1.3; }
.sa-essen { display: grid; grid-template-columns: repeat(5, 1fr); grid-gap: 16px; margin: 0 0 18px; padding: 0; list-style: none; text-align: center; }
.sa-essen li { font-size: 24px; font-weight: 700; }
.sa-essen img { display: block; width: 150px; height: 150px; margin: 0 auto 4px; border-radius: 50%; object-fit: cover; }
.sa-test { margin: 0 0 14px; }
.sa-test b.t { display: block; margin: 0 0 4px; font-size: 27px; }
.sa-test ol { margin: 0; padding: 0 0 0 30px; font-size: 24px; line-height: 1.35; }
.sa-test li { margin: 0 0 4px; }
.sa-werte { width: 100%; border-collapse: collapse; margin: 0 0 14px; }
.sa-werte th, .sa-werte td { padding: 7px 8px 7px 0; border-bottom: 1px solid var(--color-rule); text-align: left; font-size: 23px; }
.sa-paare { margin: 0 0 14px; }
.sa-paare > div { display: grid; grid-template-columns: 300px minmax(0, 1fr); grid-gap: 24px; align-items: center; padding: 6px 0; border-bottom: 1px solid var(--color-rule); }
.sa-paare p { margin: 0; font-size: 26px; line-height: 1.3; }
.sa-paare .ub-ziel { display: block; min-height: 66px; }
.sa-apfel { display: grid; grid-template-columns: 330px minmax(0, 1fr); grid-gap: 36px; }
.sa-apfel img { display: block; width: 330px; height: 330px; background: #fff; }
.sa-satz .pr-schritte li { padding: 9px 0; font-size: 25px; line-height: 1.35; }
.sa-satz .pr-schritte li p { font-size: 25px; }
html.lp-lesen-schmal .pr-folie .sa-paar, html.lp-lesen-schmal .pr-folie .sa-apfel, html.lp-lesen-schmal .pr-folie .sa-paare > div { grid-template-columns: 1fr; }
html.lp-lesen-schmal .pr-folie .sa-paar img { height: auto; width: 100%; }
html.lp-lesen-schmal .pr-folie .sa-apfel img { width: 100%; height: auto; }
html.lp-lesen-schmal .pr-folie .sa-essen { grid-template-columns: repeat(3, 1fr) !important; grid-gap: 10px; }
html.lp-lesen-schmal .pr-folie .sa-essen img { width: 90px !important; height: 90px !important; }
"""

FOLIEN = [
    titel(R.PHASE, "Der schwarze Apfel", "Stoffwechsel, Stunde 3", F.figur("chips", "Viele goldgelbe Kartoffelchips.", "Was steckt eigentlich in Chips?", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Was weißt du noch über den Weg der Nahrung?",
          auftrag("→", "<b>Entscheide</b>: richtig oder falsch? <b>Begründe</b> die falsche Aussage in einem Satz.", "●○○ D–E") +
          aussagen([("Muskeln drücken das Essen durch die Speiseröhre.", True, "Darum kommt das Essen auch ohne Schwerkraft im Magen an."),
                    ("Der Dickdarm nimmt die meisten Nährstoffe auf.", False, "Das macht der Dünndarm. Der Dickdarm nimmt vor allem Wasser auf."),
                    ("Der Dünndarm ist länger als der Dickdarm.", True, "Der Dünndarm ist etwa 4 Meter lang.")]) +
          '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>', "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle, erst still schauen"), "Schaut genau hin",
          '<div class="sa-paar"><div>' + F.img("apfel-frisch", "Ein roter Apfel, längs durchgeschnitten. Das Fruchtfleisch ist weiß.") + '<p>So sieht ein Apfel innen aus.</p></div>'
          '<div class="pr-schritt" data-s="1">' + F.img("apfel-iod", "Ein quer durchgeschnittener Apfel. Außen ist das Fruchtfleisch fast schwarz. In der Mitte ist ein heller Stern.") +
          '<p>Eine Obstbäuerin tropft eine braune Flüssigkeit auf einen Apfel. Nach wenigen Minuten sieht er so aus.</p></div></div>' + R.nachweis("apfel-frisch", "apfel-iod"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?"]),

    folie("Vermutung", kopfzeile("Vermutung", 3, "allein, dann zu zweit"), "Was steckt in diesem Essen?", FRAGE +
          '<ul class="sa-essen">' + "".join('<li>%s%s</li>' % (F.img(n, ""), t) for n, t in ESSEN) + '</ul>' + zwei(
        auftrag(1, "<b>Stelle</b> Vermutungen <b>auf</b>: Welches Essen enthält Stärke? Welches Essen enthält Fett? Kreuze in M1 an.", "●○○ E"),
        '<p class="pr-hilfe" style="margin-top:0"><b>Das ist neu:</b><br>Die braune Flüssigkeit heißt <b>Iodlösung</b>. Sie färbt Stärke blau-schwarz.</p>', "minmax(0,1fr) 440px") + R.nachweis(*[n for n, _ in ESSEN]), "ge-dicht sw-gross"),

    folie("Versuch", kopfzeile("Erarbeitung", 14, "zu viert"), "Zwei Versuche, fünf Lebensmittel", FRAGE + auftrag(2, "<b>Untersucht</b> jedes Lebensmittel auf Fett und auf Stärke. <b>Notiert</b> eure Beobachtungen in M1.", "●●○ E") + zwei(
        '<div class="sa-test"><b class="t">A Fettprobe</b><ol><li>Reibt jedes Lebensmittel auf Papier.</li><li>Tropft daneben einen Tropfen Wasser.</li><li>Lasst das Papier 5 Minuten trocknen.</li><li>Haltet es gegen das Licht: Bleibt ein Fleck?</li></ol></div>',
        '<div class="sa-test"><b class="t">B Stärkeprobe</b><ol><li>Legt von jedem Lebensmittel ein neues Stück auf den Teller.</li><li>Gebt 1 Tropfen Iodlösung darauf.</li><li>Wartet 1 Minute.</li><li>Welche Farbe seht ihr?</li></ol></div>', "1fr 1fr") +
        '<p class="pr-hilfe" style="margin-bottom:0"><b>Sicherheit:</b> Schutzbrille auf. Nichts essen. Iodlösung macht Flecken. Danach Hände waschen.</p>', "ge-dicht sw-gross"),

    folie("Auswertung", kopfzeile("Auswertung", 6, "zu zweit"), "Was sagen eure Ergebnisse?", FRAGE + zwei(
        auftrag(3, "<b>Beschreibe</b>, welches Essen Stärke enthält und welches Essen Fett enthält.", "●○○ E") +
        auftrag(4, "<b>Vergleiche</b> eure Ergebnisse mit M2. Wo passen sie, wo nicht?", "●●○ E") +
        auftrag(5, "<b>Erkläre</b>, warum ihr bei der Fettprobe auch Wasser auf das Papier tropft.", "●●● F"),
        '<table class="sa-werte"><tr><th>in 100 g</th><th>Kohlenhydrate</th><th>Fett</th><th>Eiweiß</th></tr>' + "".join('<tr><td>%s</td><td>%d g</td><td>%d g</td><td>%d g</td></tr>' % w for w in WERTE) + '</table>'
        '<p class="pr-hilfe" style="margin:0">Stärke gehört zu den <b>Kohlenhydraten</b>.</p>', "minmax(0,1fr) 540px") + R.nachweis("Werte gerundet nach Bosch BKK, Nährwert-ABC"), "ge-dicht sw-gross"),

    folie("Übung", kopfzeile("Sicherung", 3, "alle, am Board"), "Was steckt wo drin?",
          '<div data-ablegen>' + auftrag("→", "<b>Ordne</b> jedes Lebensmittel <b>zu</b>.", "●●○ E") + '<div class="sa-paare">' +
          "".join('<div><p>%s</p>%s</div>' % (t, ziel(w, "Feld: " + t, viele=True)) for t, w in (
              ("viel Stärke, kaum Fett", "staerke"), ("viel Fett, keine Stärke", "fett"), ("viel Stärke und viel Fett", "beides"), ("kaum Stärke und kaum Fett", "keins"))) +
          '</div><div class="ub-vorrat">' + "".join(karte(t, w) for t, w in (("Käse", "fett"), ("Kartoffel", "staerke"), ("Gurke", "keins"), ("Chips", "beides"), ("Brot", "staerke"))) + '</div>' + knoepfe(True) + '</div>', "ge-dicht"),

    folie("Sicherung", kopfzeile("Sicherung", 5, "alle, ins Heft"), "", '<h2>Die drei Nährstoffe</h2>' + FRAGE + '<ol class="pr-schritte">' + schritte((
        ("Wozu brauchen wir Kohlenhydrate?", "Kohlenhydrate", "Sie liefern schnell Energie. Beispiele sind Stärke und Zucker."),
        ("Wozu brauchen wir Fette?", "Fette", "Sie liefern sehr viel Energie. Der Körper kann sie speichern."),
        ("Wozu brauchen wir Eiweiße?", "Eiweiße", "Der Körper baut daraus zum Beispiel Muskeln."),
        ("Wie weisen wir Stärke nach?", "Stärkeprobe", "Iodlösung wird mit Stärke blau-schwarz."),
        ("Wie weisen wir Fett nach?", "Fettprobe", "Fett macht einen Fleck, der nicht trocknet."))) + '</ol>', "ge-dicht sa-satz", "data-aufbau"),

    folie("Transfer", kopfzeile("Transfer", 3, "zu zweit, dann alle"), "Das Rätsel vom schwarzen Apfel",
          '<div class="sa-apfel"><div>' + F.img("apfel-iod", "Der Apfel mit Iodlösung: außen dunkel, in der Mitte ein heller Stern.") + '</div><div>' +
          '<p class="pr-impuls" style="margin:0 0 20px;font-size:29px">Ein Apfel reift. Dabei wird aus Stärke Zucker. Das beginnt in der Mitte.</p>' +
          auftrag(6, "<b>Erkläre</b>: Warum ist der Apfel außen schwarz und in der Mitte hell?", "●●○ F") + schreib("Unsere Erklärung", "Außen ist noch … In der Mitte …", 110) + '</div></div>' + R.nachweis("apfel-iod", DLR), "ge-dicht sw-gross"),

    folie("Reflexion", kopfzeile("Reflexion", 1, "allein"), "Ich kann …", FRAGE + selbst((
        "Ich kann Stärke und Fett in Lebensmitteln <b>untersuchen</b>.",
        "Ich kann meine Beobachtungen mit einer Tabelle <b>vergleichen</b>.",
        "Ich kann <b>erklären</b>, warum der Apfel schwarz wird."))),
]

SPIEL = {"titel": "Nährstoffe", "geprueft": False, "paare": [
    ["Nährstoffe", "Kohlenhydrate, Fette und Eiweiße im Essen", "Nähr-stof-fe"],
    ["Kohlenhydrate", "Liefern schnell Energie, zum Beispiel Stärke und Zucker", "Koh-len-hy-dra-te"],
    ["Fette", "Liefern sehr viel Energie, der Körper kann sie speichern", "Fet-te"],
    ["Eiweiße", "Baustoff zum Beispiel für Muskeln", "Ei-wei-ße"],
    ["Stärke", "Kohlenhydrat in Kartoffeln und Brot", "Stär-ke"],
    ["Iodlösung", "Braune Flüssigkeit, färbt Stärke blau-schwarz", "Iod-lö-sung"],
    ["Fettprobe", "Ein Fleck auf Papier bleibt nach dem Trocknen.", "Fett-pro-be"]]}

if __name__ == "__main__":
    R.zeige("schwarzer-apfel", "Der schwarze Apfel (Bio 7)", "Präsentation Biologie Klasse 7: Welche Nährstoffe stecken im Essen? Mit zwei Versuchen zum Nachweis von Stärke und Fett.", FOLIEN, SPIEL, STIL)
