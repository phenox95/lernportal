#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Stoffwechsel, Stunde 2 „Die Kamera im Bauch“ (Weg der Nahrung). Schreibt ../praesentation/index.html

Quellen: Dünndarm 3 bis 5 m, Dickdarm 1 bis 1,5 m, Magen einige Stunden: gesundheit.gv.at (Magen und Darm). Zeiten für Dünndarm (3,3 bis 7 Std.) und
Dickdarm (15,9 bis 28,9 Std.): Mittelwerte gesunder Menschen aus Studien mit Kapseln, Nandhra u. a. (2023), J. Clin. Med. 12, 5272."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, schritte, selbst, titel  # noqa: E402
from praes_uebung import FRAGE, aussagen, karte, knoepfe, schreib, ziel, zwei  # noqa: E402

F = R.FOTOS
ZEITEN = "Längen: gesundheit.gv.at · Zeiten: Nandhra u. a. (2023), Journal of Clinical Medicine 12, 5272"

STIL = """.kb-gross { display: grid; grid-template-columns: 720px minmax(0, 1fr); grid-gap: 40px; align-items: center; }
.kb-gross img { display: block; width: 720px; height: auto; max-height: 494px; object-fit: cover; object-position: 50% 100%; }
.kb-gross p { margin: 0 0 18px; font-size: 32px; line-height: 1.4; }
.kb-fotos { display: grid; grid-template-columns: repeat(3, 1fr); grid-gap: 14px; margin: 0 0 14px; }
.kb-fotos figure { margin: 0; }
.kb-fotos img { display: block; width: 100%; height: 190px; object-fit: cover; }
.kb-fotos figcaption { margin: 4px 0 0; padding: 0; border: 0; font-size: 24px; font-weight: 700; text-align: center; }
.kb-werte { width: 100%; border-collapse: collapse; margin: 0 0 16px; }
.kb-werte th, .kb-werte td { padding: 7px 10px 7px 0; border-bottom: 1px solid var(--color-rule); text-align: left; font-size: 24px; }
.kb-paare { margin: 0 0 14px; }
.kb-paare > div { display: grid; grid-template-columns: minmax(0, 1fr) 300px; grid-gap: 24px; align-items: center; padding: 4px 0; border-bottom: 1px solid var(--color-rule); }
.kb-paare p { margin: 0; font-size: 26px; line-height: 1.3; }
.kb-paare .ub-ziel { display: block; min-height: 56px; }
.kb-weg .pr-schritte li { padding: 5px 0; font-size: 22px; line-height: 1.25; }
.kb-weg .pr-schritte li p { font-size: 22px; }
.kb-iss { display: grid; grid-template-columns: 480px minmax(0, 1fr); grid-gap: 36px; }
.kb-iss img { display: block; width: 480px; height: 320px; object-fit: cover; }
.pr-titel-foto img { object-position: 50% 30%; }
html.lp-lesen-schmal .pr-folie .kb-gross, html.lp-lesen-schmal .pr-folie .kb-iss { grid-template-columns: 1fr; }
html.lp-lesen-schmal .pr-folie .kb-gross img, html.lp-lesen-schmal .pr-folie .kb-iss img { width: 100%; height: auto; }
html.lp-lesen-schmal .pr-folie .kb-fotos { grid-template-columns: repeat(3, 1fr) !important; grid-gap: 8px; }
html.lp-lesen-schmal .pr-folie .kb-fotos img { height: 100px !important; }
html.lp-lesen-schmal .pr-folie .kb-paare > div { grid-template-columns: 1fr; grid-gap: 8px; }
"""

FOTOS = (("A", "dickdarm-innen", "Rosa, glatte Wand mit vielen feinen roten Adern."),
         ("B", "magen-innen", "Rosa, glänzende Haut mit einer dunklen, runden Öffnung."),
         ("C", "duenndarm-innen", "Ein runder Gang. Die Wand ist mit vielen winzigen Zotten bedeckt."))

FOLIEN = [
    titel(R.PHASE, "Die Kamera im Bauch", "Stoffwechsel, Stunde 2", F.figur("wandtafel", "Alte Zeichnung von Magen und Darm in feinen grauen Linien auf gelbem Papier.", "Eine Wandtafel für den Unterricht, über 100 Jahre alt.", "pr-titel-foto").replace("Foto:", "Wandtafel:")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Was weißt du noch über den Magen?",
          auftrag("→", "<b>Entscheide</b>: richtig oder falsch? <b>Begründe</b> die falsche Aussage in einem Satz.", "●○○ D–E") +
          aussagen([("Die Muskeln im Magen mischen das Essen mit Magensaft.", True, "Die Muskelschicht knetet das Essen."),
                    ("Pepsin zerlegt Fett.", False, "Pepsin ist ein Enzym und zerlegt Eiweiße."),
                    ("Vom Magen fließt der Brei in den Dünndarm.", True, "Er fließt durch den Magenausgang.")]) +
          '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>', "ge-dicht"),

    folie("Impuls, Röntgenbild", kopfzeile("Impuls", 1, "alle, erst still schauen"), "Schaut genau hin",
          '<div class="kb-gross"><div>' + F.img("roentgen", "Röntgenbild von einem Bauch mit Wirbelsäule und Becken. Links leuchtet ein kleines, helles Ding.") +
          '</div><div class="pr-schritt" data-s="1"><p>Das ist der Bauch einer 18 Jahre alten Frau.</p></div></div>' + R.nachweis("roentgen"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    folie("Impuls, Kapsel", kopfzeile("Impuls", 1, "alle"), "Das helle Ding von nahem",
          '<div class="kb-gross"><div>' + F.img("kapsel", "Eine Kapsel wie eine große Tablette liegt an einem Lineal. Sie ist etwa 26 Millimeter lang. Ein Ende ist durchsichtig.") +
          '</div><div class="pr-schritt" data-s="1"><p>Die Kapsel ist eine <b>Kamera</b>.</p><p>Man schluckt sie mit Wasser.</p><p>Unterwegs macht sie viele Tausend Fotos.</p></div></div>' + R.nachweis("kapsel"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?"]),

    folie("Vermutung", kopfzeile("Vermutung", 3, "allein, dann zu zweit"), "Was vermutet ihr?", FRAGE + zwei(
        auftrag(1, "<b>Stelle</b> eine Vermutung <b>auf</b>: Durch welche Organe kommt die Kamera? Wie lang ist ihr Weg?", "●○○ E") + schreib("Unsere Vermutung", "Mund → … → …", 130) +
        '<div style="height:14px"></div>' + schreib("Unsere Schätzung", "Der Weg ist etwa … Meter lang.", 72),
        '<p class="pr-hilfe" style="margin-top:0"><b>Satzbausteine:</b><br>Zuerst kommt die Kamera in …<br>Danach kommt sie in …<br>Am Ende …</p>', "minmax(0,1fr) 340px"), "ge-dicht sw-gross"),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung", 9, "zu zweit"), "Wo hat die Kamera fotografiert?", FRAGE + zwei(
        auftrag(2, "<b>Ordne</b> den Zahlen in M1 die Organe <b>zu</b>. Fahre den Weg mit dem Finger nach.", "●○○ E") +
        auftrag(3, "<b>Ordne</b> die Fotos A, B und C einem Organ <b>zu</b>. <b>Begründe</b> mit M3.", "●●○ E") +
        '<div class="kb-fotos">' + "".join('<figure>%s<figcaption>%s</figcaption></figure>' % (F.img(n, a), b) for b, n, a in FOTOS) + '</div>' +
        '<p class="pr-hilfe" style="margin:0"><b>Satzbaustein:</b> Foto … zeigt …, weil man … sieht.</p>',
        R.verdauung(zahlen=True, breite="-190 -20 1500 1660"), "minmax(0,1fr) 450px") + R.nachweis("verdauung", "dickdarm-innen", "magen-innen", "duenndarm-innen"), "ge-dicht sw-gross"),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung", 8, "zu viert, dann zu zweit"), "Wie lang ist der Weg?", FRAGE + zwei(
        auftrag(4, "<b>Stellt</b> den Weg mit einer Schnur <b>dar</b>. Klebt nach jedem Organ ein Stück Klebeband auf die Schnur.", "●●○ E") +
        auftrag(5, "<b>Vergleicht</b> die Schnur mit eurer Körpergröße und mit eurer Schätzung.", "●●○ E") +
        auftrag(6, "<b>Erkläre</b> mit M2, warum der Dünndarm so lang ist.", "●●● F"),
        '<table class="kb-werte"><tr><th>Organ</th><th>Länge</th></tr><tr><td>Speiseröhre</td><td>etwa 25 cm</td></tr><tr><td>Magen</td><td>etwa 25 cm</td></tr><tr><td>Dünndarm</td><td>etwa 4 m</td></tr><tr><td>Dickdarm</td><td>etwa 1,5 m</td></tr></table>'
        '<p class="pr-hilfe"><b>Ihr braucht:</b> 6 m Schnur, Klebeband, Maßband</p><p class="pr-hilfe" style="margin-bottom:0"><b>Wortspeicher:</b> Zot-ten · Nähr-stof-fe · auf-neh-men</p>', "minmax(0,1fr) 420px") + R.nachweis(ZEITEN), "ge-dicht sw-gross"),

    folie("Übung", kopfzeile("Sicherung", 4, "alle, am Board"), "Was passiert wo?",
          '<div data-ablegen>' + auftrag("→", "<b>Ordne</b> jeder Aufgabe das passende Organ <b>zu</b>.", "●●○ E") + '<div class="kb-paare">' +
          "".join('<div><p>%s</p>%s</div>' % (t, ziel(w, "Feld: " + t)) for t, w in (
              ("zerkleinert das Essen und macht es feucht", "Mund"), ("drückt das Essen in Wellen nach unten", "Speiseröhre"), ("mischt das Essen mit Magensaft", "Magen"), ("nimmt Nährstoffe ins Blut auf", "Dünndarm"), ("nimmt vor allem Wasser auf", "Dickdarm"))) +
          '</div><div class="ub-vorrat">' + "".join(karte(w) for w in ("Dünndarm", "Mund", "Dickdarm", "Magen", "Speiseröhre")) + '</div>' + knoepfe(True) + '</div>', "ge-dicht"),

    folie("Sicherung", kopfzeile("Sicherung", 5, "alle, ins Heft"), "", '<h2>Der Weg der Nahrung</h2>' + FRAGE + zwei(R.verdauung(), '<ol class="pr-schritte">' + schritte((
        ("Was passiert im Mund?", "Mund", "Zähne zerkleinern das Essen. Speichel macht es feucht."),
        ("Was macht die Speiseröhre?", "Speiseröhre", "Muskeln drücken das Essen zum Magen."),
        ("Was macht der Magen?", "Magen", "Er mischt das Essen mit Magensaft."),
        ("Was macht der Dünndarm?", "Dünndarm", "Zotten nehmen Nährstoffe ins Blut auf."),
        ("Was macht der Dickdarm?", "Dickdarm", "Er nimmt Wasser auf. Der Rest verlässt den Körper durch den After."))) + '</ol>', "620px minmax(0,1fr)") + R.nachweis("verdauung"), "ge-dicht kb-weg", "data-aufbau"),

    folie("Transfer", kopfzeile("Transfer", 4, "zu zweit, dann alle"), "Essen ohne Schwerkraft",
          '<div class="kb-iss"><div>' + F.img("iss-essen", "Ein roter Tisch in der Raumstation. Essen in Tüten klebt mit Bändern am Tisch, damit es nicht wegfliegt.") + '</div><div>' +
          '<p class="pr-impuls" style="margin:0 0 20px;font-size:29px">In der Raumstation ISS schwebt alles. Das Essen ist am Tisch festgeklebt.</p>' +
          auftrag(7, "<b>Begründe</b>: Warum kommt das Essen dort trotzdem im Magen an?", "●●○ F") + schreib("Unsere Begründung", "Das Essen kommt im Magen an, weil …", 120) + '</div></div>' + R.nachweis("iss-essen"), "ge-dicht sw-gross"),

    folie("Reflexion", kopfzeile("Reflexion", 2, "allein"), "Ich kann …", FRAGE + selbst((
        "Ich kann den Weg der Nahrung durch den Körper <b>beschreiben</b>.",
        "Ich kann den Organen ihre Aufgaben <b>zuordnen</b>.",
        "Ich kann <b>erklären</b>, warum der Dünndarm so lang ist."))),
]

SPIEL = {"titel": "Der Weg der Nahrung", "geprueft": False, "paare": [
    ["Mund", "Zähne zerkleinern hier das Essen.", "Mund"],
    ["Speichel", "Flüssigkeit im Mund, macht das Essen feucht", "Spei-chel"],
    ["Speiseröhre", "Drückt das Essen mit Muskeln zum Magen", "Spei-se-röh-re"],
    ["Magen", "Mischt das Essen mit Magensaft", "Ma-gen"],
    ["Dünndarm", "Nimmt Nährstoffe ins Blut auf, etwa 4 Meter lang", "Dünn-darm"],
    ["Zotten", "Winzige Ausstülpungen in der Wand des Dünndarms", "Zot-ten"],
    ["Dickdarm", "Nimmt vor allem Wasser auf", "Dick-darm"],
    ["After", "Ausgang, hier verlässt der Rest den Körper", "Af-ter"]]}

if __name__ == "__main__":
    R.zeige("kamera-im-bauch", "Die Kamera im Bauch (Bio 7)", "Präsentation Biologie Klasse 7: Welchen Weg nimmt das Essen durch den Körper? Mit einer Kamera, die man schlucken kann.", FOLIEN, SPIEL, STIL)
