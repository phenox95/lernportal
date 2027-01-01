#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Stoffwechsel, Stunde 7 „Fünf Liter“ (Herz und Blut). Schreibt ../praesentation/index.html

Methode: begehbarer Blutkreislauf. Die SuS gehen als Tropfen Blut durch den Raum und tauschen an fünf Stationen Karten.
Zahlen (5 Liter in Ruhe, bis 20 Liter bei Anstrengung): planet-wissen.de, Puls- und Blutdruckmessung."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, loesung, titel  # noqa: E402
from praes_uebung import FRAGE, karte, knoepfe, kurz, schreib, ziel, zwei  # noqa: E402

F = R.FOTOS
HERZ = "../../../../../assets/garden/bilder/herz/"
MODELLE = R.nachweis("herz-schnitt")

STIL = """.fl-liste { margin: 0 0 16px; padding: 0 0 0 32px; font-size: 26px; line-height: 1.4; }
.fl-liste li { margin: 0 0 6px; }
.fl-woerter { margin: 0 0 22px; font-size: 38px; font-weight: 700; line-height: 1.4; }
.fl-organe { display: grid; grid-template-columns: 300px 100px; grid-gap: 8px 40px; justify-items: center; align-items: center; }
.fl-organe p { margin: 0; font-size: 28px; }
.fl-organe img { display: block; width: 100%; height: auto; }
.fl-organe img:last-child { width: 58px; }
.fl-film video { display: block; width: 100%; height: auto; }
.fl-tab { width: 100%; margin: 0 0 14px; border-collapse: collapse; font-size: 26px; }
.fl-tab th, .fl-tab td { padding: 9px 12px; border-bottom: 1px solid var(--color-rule); text-align: left; vertical-align: middle; }
.fl-tab .ub-ziel { display: inline-block !important; min-width: 230px; min-height: 48px; vertical-align: middle; }
.fl-tab.fl-namen td:first-child { width: 60px; font-size: 32px; font-weight: 700; }
.fl-tab.fl-namen .ub-ziel { min-width: 280px; min-height: 42px; }
.fl-tab.fl-namen td { padding: 3px 12px; }
.fl-bild { display: block; width: 100%; height: auto; }
.fl-plan .sw-kreis { height: 460px; }
html.lp-lesen-schmal .pr-folie .fl-tab { font-size: 18px; }
html.lp-lesen-schmal .pr-folie .fl-tab th, html.lp-lesen-schmal .pr-folie .fl-tab td { padding: 6px 4px; }
html.lp-lesen-schmal .pr-folie .fl-tab .ub-ziel { min-width: 104px !important; min-height: 40px !important; font-size: 15px; }
html.lp-lesen-schmal .pr-folie .fl-tab.fl-namen .ub-ziel { min-width: 210px !important; }
html.lp-lesen-schmal .pr-folie .fl-organe { display: none; }
html.lp-lesen-schmal .pr-folie .fl-tab:not(.fl-namen) { font-size: 15px; }
html.lp-lesen-schmal .pr-folie .fl-tab:not(.fl-namen) .ub-karte { padding: 4px 5px; font-size: 13px; }
html.lp-lesen-schmal .pr-folie .fl-plan .sw-kreis { height: auto; }
html.lp-lesen-schmal .pr-folie .fl-woerter { font-size: 28px; }
"""


def tausch(zeilen):
    """Tabelle Station, gibt ab, nimmt auf. {Wort} wird zum Feld"""
    def feld(text, name):
        vorn, wort, hinten = text.replace("}", "{").split("{")
        return vorn + ziel(wort, name) + hinten
    return ('<table class="fl-tab"><thead><tr><th>Station</th><th>Das Blut gibt ab</th><th>Das Blut nimmt auf</th></tr></thead><tbody>' +
            "".join("<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>" % (s, feld(a, s + ", gibt ab"), feld(b, s + ", nimmt auf")) for s, a, b in zeilen) + "</tbody></table>")


FOLIEN = [
    titel(R.PHASE, "Fünf Liter", "Stoffwechsel, Stunde 7", F.figur("blutzellen", "Stark vergrößertes graues Bild. Viele runde Scheiben mit einer Delle liegen übereinander, dazwischen raue Kugeln.", "Was siehst du hier?", "pr-titel-foto").replace("Foto:", "Mikroskop-Bild:")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Drei Wörter, ein Satz", zwei(
          auftrag("→", "<b>Erkläre</b> in einem Satz, wie Luft in die Lunge kommt. Benutze alle 3 Wörter.", "●○○ E") +
          '<p class="fl-woerter">Zwerchfell<br>Platz<br>Lunge</p>' +
          loesung("Zum Beispiel: Das <b>Zwerchfell</b> geht nach unten, darum ist im Brustkorb mehr <b>Platz</b>, die <b>Lunge</b> wird größer und Luft strömt hinein.") +
          '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>', R.mrt(), "minmax(0,1fr) 600px") + R.nachweis("mrt-aus"), "ge-dicht sw-gross"),

    folie("Impuls", kopfzeile("Impuls", 3, "allein, alle gleichzeitig"), "20 Kniebeugen", zwei(
          auftrag(1, "<b>Miss</b> deinen Puls vor und nach 20 Kniebeugen. <b>Vergleiche</b> die Werte.", "●○○ D") +
          '<ol class="fl-liste"><li>Lege 2 Finger auf dein Handgelenk, unter den Daumen.</li><li>Zähle die Schläge 15 Sekunden lang. Rechne mal 4.</li><li>Mache 20 Kniebeugen.</li><li>Zähle sofort noch einmal. Rechne mal 4.</li></ol>',
          '<img class="fl-bild" src="../../bilder/puls-fuehlen.webp" width="920" height="740" alt="Zwei Finger liegen auf der Innenseite eines Handgelenks.">', "minmax(0,1fr) 460px") +
          '<p class="pr-hilfe"><b>Ohne Kniebeugen?</b> Du stoppst die Zeit für alle. <b>Dein Puls gehört dir:</b> Du musst deine Zahl nicht sagen.</p>' + R.nachweis("puls-fuehlen"), "ge-dicht sw-gross"),

    fragenfeld(2, ["Was habt ihr bemerkt?", "Was macht der Körper da?", "Was wollt ihr herausfinden?"]),

    folie("Vermutung", kopfzeile("Vermutung", 2, "allein, dann zu zweit"), "Von der Lunge zum Bein", FRAGE + zwei(
          '<p class="pr-impuls" style="margin:0 0 20px;font-size:29px">Deine Beine brauchen bei Kniebeugen viel Sauerstoff. Der Sauerstoff kommt aus der Lunge.</p>' +
          auftrag(2, "<b>Stelle</b> eine Vermutung <b>auf</b>: Wie kommt der Sauerstoff zu den Muskeln im Bein?", "●○○ E") + schreib("Unsere Vermutung", "Der Sauerstoff kommt zum Bein, weil …", 130),
          '<p class="pr-hilfe" style="margin-top:0"><b>Wortspeicher:</b><br>die Lunge · das Herz · das Blut · der Muskel · pumpen</p>', "minmax(0,1fr) 380px"), "ge-dicht sw-gross"),

    folie("Herzfilm", kopfzeile("Erarbeitung", 3, "alle, dann zu zweit"), "Ein Blick in das Herz", FRAGE + zwei(
          '<div class="fl-film"><video src="' + HERZ + 'film-herz.mp4" poster="' + HERZ + 'film-start.webp" width="1440" height="810" muted loop playsinline controls preload="metadata" aria-label="Film ohne Ton: Ein Herz wird aufgeschnitten gezeigt. Es schlägt. Links im Bild fließen blaue Blutzellen, rechts im Bild rote."></video></div>',
          auftrag(3, "<b>Beschreibe</b>, wie das Herz innen aufgebaut ist.", "●○○ E") +
          '<p class="pr-hilfe"><b>Achte darauf:</b><br>Wie viele Hälften hat das Herz?<br>Mischt sich das Blut?</p>'
          '<p class="pr-hilfe" style="margin-bottom:0"><b>Wichtig:</b> Blut ist nie blau. <b>Blau</b> bedeutet hier: wenig Sauerstoff. <b>Rot</b> bedeutet: viel Sauerstoff.</p>', "minmax(0,1fr) 400px") + MODELLE, "ge-dicht sw-gross"),

    folie("Rundgang", kopfzeile("Rundgang", 14, "zu zweit, durch den Raum"), "Ihr seid ein Tropfen Blut", FRAGE + zwei(
          auftrag(4, "<b>Untersucht</b> den Weg: Geht 2 Runden. <b>Notiert</b>, was das Blut abgibt und aufnimmt.", "●●○ E") +
          '<ol class="fl-liste"><li>Start: <b>rechte Herzhälfte</b>, mit 1 Karte Kohlenstoffdioxid.</li><li>Lest an jeder Station die Karte vor. Tauscht. Geht weiter.</li><li><b>Runde 1, Ruhe:</b> Das Herz klopft langsam. Ihr geht zum <b>Dünndarm</b>.</li><li><b>Runde 2, Sport:</b> Das Herz klopft schnell. Ihr geht zum <b>Muskel</b>.</li></ol>'
          '<p class="pr-hilfe" style="margin-bottom:0"><b>5 Personen leiten die Stationen.</b> Nach Runde 1 wird gewechselt.</p>',
          '<div class="fl-plan">' + R.kreislauf() + MODELLE + '</div>', "minmax(0,1fr) 540px"), "ge-dicht sw-gross"),

    folie("Auswertung", kopfzeile("Auswertung", 3, "zu zweit, dann alle"), "Was wird wo getauscht?", FRAGE + '<div data-ablegen>' +
          auftrag(4, "<b>Vergleicht</b> eure Laufzettel und <b>ergänzt</b> die Tabelle.", "●●○ E") +
          tausch((("Lunge", "{Kohlenstoffdioxid}", "{Sauerstoff}"), ("Dünndarm", "{Sauerstoff}", "Kohlenstoffdioxid und {Zucker}"), ("Muskel", "{Sauerstoff} und Zucker", "{Kohlenstoffdioxid}"))) +
          '<div class="ub-vorrat">' + "".join(karte(w) for w in ("Sauerstoff", "Kohlenstoffdioxid", "Sauerstoff", "Zucker", "Kohlenstoffdioxid", "Sauerstoff")) + '</div>' + knoepfe(True) + '</div>', "ge-dicht sw-gross"),

    folie("Erklärung", kopfzeile("Auswertung", 3, "zu zweit, dann alle"), "Genau umgekehrt", FRAGE + zwei(
          auftrag(5, "<b>Erklärt</b>: Warum tauscht die Lunge genau umgekehrt wie der Muskel? Lest M2.", "●●○ F") +
          R.saetze(("Der Muskel braucht …", "Dabei entsteht …", "In der Lunge …")) +
          kurz("Der Muskel braucht Sauerstoff und gibt Kohlenstoffdioxid ab. In der Lunge nimmt das Blut neuen Sauerstoff aus der Luft auf. Das Kohlenstoffdioxid atmen wir aus."),
          '<div class="fl-organe"><p><b>Lunge</b></p><p><b>Muskel</b></p><img src="../../bilder/lunge-modell.webp" width="620" height="579" alt="Lunge"><img src="../../bilder/muskel-modell.webp" width="120" height="730" alt="Muskel mit Sehne"></div>', "minmax(0,1fr) 440px") + MODELLE, "ge-dicht sw-gross"),

    folie("Sicherung", kopfzeile("Sicherung", 4, "zu zweit, dann ins Heft"), "Der Weg des Blutes", FRAGE + zwei(
          '<div data-ablegen>' + auftrag(6, "<b>Ordnet</b> den Zahlen die Namen <b>zu</b>. <b>Beschreibt</b> den Weg mit dem Finger auf M1.", "●●○ E") +
          '<table class="fl-tab fl-namen"><tbody>' + "".join("<tr><td>%d</td><td>%s</td></tr>" % (k[0], ziel(k[1], "Zahl %d" % k[0])) for k in R.KREISLAUF) + '</tbody></table><div class="ub-vorrat">' +
          "".join(karte(w) for w in ("Muskel", "linke Herzhälfte", "Dünndarm", "rechte Herzhälfte", "Lunge")) + '</div>' + knoepfe(True) + '</div>',
          '<div class="fl-plan">' + R.kreislauf(True) + MODELLE + '</div>', "minmax(0,1fr) 540px"), "ge-dicht"),

    folie("Transfer", kopfzeile("Transfer", 5, "zu zweit"), "Zurück zu deinem Puls", FRAGE + zwei(
          '<p class="pr-impuls" style="margin:0 0 20px;font-size:29px">In Ruhe pumpt das Herz etwa <b>5 Liter</b> Blut in 1 Minute. Beim Sport sind es bis zu <b>20 Liter</b>.</p>' +
          auftrag(7, "<b>Erkläre</b>, warum dein Herz nach den Kniebeugen schneller schlägt.", "●●○ F") + schreib("Unsere Erklärung", "Die Muskeln brauchen beim Sport mehr … Darum …", 100) + '<div style="height:12px"></div>' +
          auftrag("+", "Fertig? <b>Berechne</b>: Wie viel Liter pumpt das Herz in Ruhe an einem Tag?", "●●● F") + kurz("5 Liter × 60 Minuten = 300 Liter in 1 Stunde. 300 Liter × 24 Stunden = 7.200 Liter am Tag."),
          '<p class="pr-hilfe" style="margin-top:0"><b>Wortspeicher:</b><br>der Sauerstoff · der Zucker · das Kohlenstoffdioxid · das Blut · pumpen</p><p class="pr-hilfe"><b>Denkt an Runde 2:</b><br>Was hat sich beim Rundgang geändert?</p>', "minmax(0,1fr) 380px"), "ge-dicht sw-gross"),

    folie("Reflexion", kopfzeile("Reflexion", 2, "allein"), "Deine Vermutung, neue Fassung", FRAGE +
          auftrag("→", "<b>Überprüfe</b> deine Vermutung vom Anfang. <b>Verbessere</b> sie mit einem anderen Stift.", "●●○ E") +
          R.saetze(("Richtig war schon, dass …", "Neu ist für mich, dass …", "Ich frage mich noch, …")), "ge-dicht sw-gross"),
]

SPIEL = {"titel": "Herz und Blut", "geprueft": False, "paare": [
    ["Herz", "Muskel, der das Blut durch den Körper pumpt", "Herz"],
    ["Puls", "Herzschläge, die man am Handgelenk fühlt", "Puls"],
    ["Lunge", "Hier nimmt das Blut Sauerstoff auf.", "Lun-ge"],
    ["Sauerstoff", "Gas aus der Luft, das die Muskeln brauchen", "Sau-er-stoff"],
    ["Kohlenstoffdioxid", "Gas, das wir ausatmen", "Koh-len-stoff-di-oxid"],
    ["Blutkreislauf", "Weg des Blutes vom Herzen durch den Körper und zurück", "Blut-kreis-lauf"],
    ["Herzhälfte", "Das Herz hat 2 davon, eine rechte und eine linke.", "Herz-hälf-te"],
    ["Muskel", "Er braucht Sauerstoff und gibt Kohlenstoffdioxid ab.", "Mus-kel"]]}

if __name__ == "__main__":
    R.zeige("fuenf-liter", "Fünf Liter (Bio 7)", "Präsentation Biologie Klasse 7: Wie kommt der Sauerstoff zu den Muskeln? Mit Pulsmessung, Herzfilm und einem Blutkreislauf zum Durchlaufen.", FOLIEN, SPIEL, STIL)
