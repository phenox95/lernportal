#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Stoffwechsel, Stunde 9 „Süße Rechnung“ (Zucker im Alltag). Schreibt ../praesentation/index.html

Methode: Positionslinie vor und nach einem Fishbowl mit 5 Rollen und 1 freien Stuhl.
Steuer: Bundesrat 18.12.2026, ab 1.1.2028 (datev.de, verbraucherzentrale.de). Zucker je 100 ml: hannover.de „Zuckerliste“. 1 Würfel = 3 g."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, titel  # noqa: E402
from praes_uebung import FRAGE, karte, knoepfe, kurz, schreib, ziel, zwei  # noqa: E402

F = R.FOTOS
THESE = '<p class="sr-these">„Die Steuer auf süße Getränke ist eine gute Idee.“</p>'

STIL = """.sr-these { margin: 0 0 14px; font-size: 36px; font-weight: 700; line-height: 1.3; }
.sr-bild { display: block; width: 100%; height: auto; }
.sr-antworten { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 18px; margin: 20px 0; }
.sr-antworten p { margin: 0; padding: 26px 12px; border: 1px solid var(--color-rule); font-size: 34px; font-weight: 700; text-align: center; }
.sr-gross { margin: 0 0 14px; font-size: 32px; line-height: 1.4; }
.sr-tab { width: 100%; margin: 0 0 14px; border-collapse: collapse; font-size: 26px; }
.sr-tab th, .sr-tab td { padding: 5px 12px; border-bottom: 1px solid var(--color-rule); text-align: left; vertical-align: middle; }
.sr-tab .ub-ziel { display: inline-block !important; min-width: 130px; min-height: 42px; vertical-align: middle; }
.sr-liste { margin: 0 0 14px; padding: 0 0 0 32px; font-size: 25px; line-height: 1.4; }
.sr-liste li { margin: 0 0 7px; }
.sr-plan { display: block; width: 100%; height: auto; }
.sr-kette { margin: 6px 0 20px; font-size: 32px; font-weight: 700; line-height: 1.6; }
html.lp-lesen-schmal .pr-folie .sr-antworten { grid-template-columns: 1fr; }
html.lp-lesen-schmal .pr-folie .sr-antworten p { padding: 12px; font-size: 24px; }
html.lp-lesen-schmal .pr-folie .sr-these { font-size: 25px; }
html.lp-lesen-schmal .pr-folie .sr-tab { font-size: 16px; }
html.lp-lesen-schmal .pr-folie .sr-tab th, html.lp-lesen-schmal .pr-folie .sr-tab td { padding: 6px 4px; }
html.lp-lesen-schmal .pr-folie .sr-tab .ub-ziel { min-width: 62px !important; min-height: 40px !important; }
html.lp-lesen-schmal .pr-folie .sr-tab .ub-karte { padding: 4px 8px; font-size: 16px; }
html.lp-lesen-schmal .pr-folie .ub-enden { display: flex !important; flex-direction: row !important; justify-content: space-between; font-size: 17px !important; }
html.lp-lesen-schmal .pr-folie .sr-kette { font-size: 24px; }
"""


def linie(name, alt=False):
    """Positionslinie zum Antippen. alt: Kreuze vom Anfang dazu zeigen"""
    knopf = lambda k, t, p="": '<button type="button" class="knopf %s"%s>%s</button>' % (k, p, t)
    return ('<div data-linie="%s"%s><p class="ub-enden"><span>Ich stimme nicht zu</span><span>Ich stimme zu</span></p><div class="ub-linie" role="button" tabindex="0" aria-label="Positionslinie von „Ich stimme nicht zu“ bis „Ich stimme zu“"></div><div class="ub-knoepfe">' % (name, ' data-alt="anfang"' if alt else "")
            + (knopf("ub-alt", "Anfang ein/aus", ' aria-pressed="true"') if alt else "") + knopf("ub-rueck", "Rückgängig") + knopf("ub-neu", "Kreuze löschen") + '<span class="ub-wieviel"></span></div></div>')


def fishbowl():
    """Sitzplan von oben: 6 Stühle innen, davon 1 frei, außen der große Kreis"""
    s = '<svg class="sr-plan" viewBox="0 0 560 500" role="img" aria-label="Sitzplan von oben. In der Mitte stehen 6 Stühle im Kreis: Arztpraxis, Getränkefirma, Familie, Jugendliche, Krankenkasse und ein freier Stuhl. Außen sitzt der große Kreis.">'
    for i in range(20):
        w = 2 * math.pi * i / 20
        s += '<circle cx="%.0f" cy="%.0f" r="15" fill="none" stroke="currentColor" stroke-width="3"/>' % (280 + 255 * math.sin(w), 250 - 228 * math.cos(w))
    for i, t in enumerate(("Arztpraxis", "Firma", "Familie", "frei", "Jugend", "Kasse")):
        w = 2 * math.pi * i / 6
        x, y = 280 + 138 * math.sin(w), 250 - 148 * math.cos(w)
        s += '<rect x="%.0f" y="%.0f" width="136" height="54" rx="8" fill="%s" stroke="currentColor" stroke-width="3"%s/><text x="%.0f" y="%.0f" text-anchor="middle" font-size="22" font-weight="700" fill="currentColor">%s</text>' % (x - 68, y - 27, "none" if t == "frei" else "#cfe3b8", ' stroke-dasharray="9 7"' if t == "frei" else "", x, y + 8, t)
    return s + "</svg>"


FOLIEN = [
    titel(R.PHASE, "Süße Rechnung", "Stoffwechsel, Stunde 9", F.figur("zuckerwuerfel", "Viele weiße Stücke Würfelzucker auf schwarzem Grund.", "Wo steckt so viel Zucker drin?", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Die Antwort ist da, die Frage fehlt",
          auftrag("→", "<b>Formuliere</b> zu jeder Antwort eine passende Frage.", "●○○ E") +
          '<div class="sr-antworten"><p>Zellatmung</p><p>Kohlenstoffdioxid</p><p>Wärme</p></div>' +
          kurz("<b>Zellatmung:</b> Wie heißt es, wenn Zucker in der Zelle mit Sauerstoff reagiert? <b>Kohlenstoffdioxid:</b> Welches Gas entsteht dabei? <b>Wärme:</b> Was wird aus einem großen Teil der Energie?", "Beispiele zeigen") +
          '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>', "ge-dicht sw-gross"),

    folie("Impuls", kopfzeile("Impuls", 3, "erst schätzen, dann schauen"), "1 Flasche Cola, 0,5 Liter", zwei(
          '<p class="sr-gross">Wie viele Stücke Würfelzucker stecken darin? Schreibe deine Zahl auf. Halte sie hoch.</p>'
          '<div class="pr-schritt" data-s="2"><p class="pr-hilfe" style="margin:0;font-size:26px"><b>Nachricht vom 18. Dezember 2026:</b><br>Der Bundesrat hat zugestimmt. Ab 2028 gibt es eine Steuer auf süße Getränke. Für diese Flasche sind das etwa <b>18 Cent</b>.</p></div>',
          '<div class="pr-schritt" data-s="1"><img class="sr-bild" src="../../bilder/zucker-18.webp" width="1320" height="660" alt="18 Stücke Würfelzucker in 3 Reihen"><p class="sr-gross" style="margin:12px 0 0"><b>18 Stück</b>, zusammen 53 Gramm</p></div>', "minmax(0,1fr) 560px") + R.nachweis("zucker-18"), "ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(2, ["Was überrascht euch?", "Wer findet die Steuer gut, wer nicht?", "Was wollt ihr klären?"]),

    folie("Positionslinie", kopfzeile("Positionslinie", 3, "alle, im Stehen"), "Wo stehst du?", FRAGE + THESE +
          auftrag(1, "<b>Stelle</b> dich auf die Linie im Raum. <b>Begründe</b> deinen Platz einer Person neben dir.", "●○○ E") + linie("anfang") +
          '<p class="pr-hilfe" style="margin:12px 0 0">Es gibt kein Richtig und kein Falsch. Tippt an, wo die meisten stehen.</p>', "ge-dicht"),

    folie("Rechnung", kopfzeile("Erarbeitung", 5, "zu zweit"), "Wie viel Zucker steckt drin?", FRAGE + '<div data-ablegen>' +
          auftrag(2, "<b>Berechnet</b> für jedes Getränk die Zahl der Würfel in 0,5 Litern. 1 Würfel wiegt 3 Gramm.", "●●○ E") +
          '<table class="sr-tab"><thead><tr><th>Getränk</th><th>Zucker in 100 ml</th><th>Würfel in 0,5 Liter</th><th>Steuer ab 2028</th></tr></thead><tbody>' +
          "".join("<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>" % (g, z, w if g == "Cola" else ziel(w, g), c) for g, z, w, c in (
              ("Cola", "10,6 g", "18", "18 Cent"), ("Orangenlimo", "7,6 g", "13", "15 Cent"), ("Eistee", "6,1 g", "10", "13 Cent"), ("Wasser", "0 g", "0", "keine"))) +
          '</tbody></table><div class="ub-vorrat">' + "".join(karte(w) for w in ("10", "0", "26", "13")) + '</div>' + knoepfe(True) + '</div>' +
          '<p class="pr-hilfe" style="margin:12px 0 0"><b>Zum Vergleich:</b> Empfohlen sind höchstens etwa 50 Gramm zugesetzter Zucker am Tag (WHO, bei 2.000 Kilokalorien).</p>', "ge-dicht"),

    folie("Rollen", kopfzeile("Vorbereitung", 6, "5 Gruppen"), "5 Stimmen zur Steuer", FRAGE + auftrag(3, "<b>Entwickelt</b> 2 starke Argumente für eure Rolle. Lest eure Rollenkarte und M2.", "●●○ F") + R.rollen((
          ("Arztpraxis", "Ihr seht jeden Tag kranke Zähne."), ("Getränkefirma", "Ihr verkauft Limo und Cola."), ("Familie", "Ihr habt wenig Geld."))) + R.rollen((
          ("Jugendliche", "Ihr wollt selbst entscheiden."), ("Krankenkasse", "Ihr bezahlt Behandlungen."))) + zwei(
          '<p class="pr-hilfe" style="margin:0"><b>So wird ein Argument stark:</b><br>Wir finden … Denn … Zum Beispiel …</p>',
          '<p class="pr-hilfe" style="margin:0"><b>Wählt 1 Person</b> für den Stuhl in der Mitte. Sie spricht für die Rolle, nicht für sich.</p>', "1fr 1fr"), "ge-dicht sw-gross"),

    folie("Fishbowl", kopfzeile("Fishbowl", 11, "6 Stühle innen, alle anderen außen"), "Die Diskussion", FRAGE + zwei(
          auftrag(4, "<b>Diskutiert</b> in der Mitte. <b>Notiert</b> außen 1 Argument dafür und 1 Argument dagegen.", "●●○ F") +
          '<ol class="sr-liste"><li>Jede Rolle sagt zuerst 1 Satz.</li><li>Dann sprecht ihr miteinander. Antwortet auf das, was die Person vor euch sagt.</li><li><b>Freier Stuhl:</b> Wer außen sitzt, darf sich kurz dazusetzen, 1 Argument sagen und wieder gehen.</li><li>Nach 5 Minuten wechseln die Personen in der Mitte.</li></ol>'
          '<p class="pr-hilfe" style="margin-bottom:0"><b>So könnt ihr antworten:</b><br>Ich verstehe, dass … Trotzdem …<br>Da stimme ich zu, weil …</p>', fishbowl(), "minmax(0,1fr) 480px"), "ge-dicht sw-gross"),

    folie("Positionslinie 2", kopfzeile("Positionslinie", 3, "alle, im Stehen"), "Wo stehst du jetzt?", FRAGE + THESE +
          auftrag("→", "<b>Stelle</b> dich noch einmal auf. <b>Nenne</b> das Argument, das dich bewegt oder bestärkt hat.", "●●○ E") + linie("ende", True), "ge-dicht"),

    folie("Urteil", kopfzeile("Sicherung", 5, "allein, ins Heft"), "Dein Urteil", FRAGE + zwei(
          auftrag(5, "<b>Beurteile</b>: Ist die Steuer auf süße Getränke eine gute Idee? Benutze mindestens 2 Kriterien.", "●●○ F") +
          schreib("Mein Urteil", "Ich finde die Steuer …, weil … Dagegen spricht, dass … Wichtiger ist für mich …", 170) + '<div style="height:12px"></div>' +
          auftrag("+", "Fertig? <b>Entwickle</b> einen eigenen Vorschlag: Wie trinken Jugendliche weniger Zucker, ohne Steuer?", "●●● F–G"),
          '<p class="pr-hilfe" style="margin-top:0"><b>Kriterien:</b><br>Gesundheit: Hilft es dem Körper?<br>Geld: Wer bezahlt?<br>Freiheit: Wer entscheidet?<br>Wirkung: Klappt es wirklich?</p>', "minmax(0,1fr) 400px"), "ge-dicht sw-gross"),

    folie("Reflexion", kopfzeile("Reflexion", 2, "alle, reihum"), "Die Reise vom Brot bis zur Bewegung", FRAGE +
          auftrag("→", "<b>Beschreibt</b> die Reise als Satzkette. Jede Person sagt 1 Satz. So endet unsere Reihe.", "●●○ F") +
          '<p class="sr-kette">Mund → Magen → Dünndarm → Blut → Herz → Zelle → Energie</p>'
          '<p class="pr-hilfe"><b>So kann es anfangen:</b><br>Im Mund macht der Speichel aus Stärke Zucker. Danach …</p>', "ge-dicht sw-gross"),
]

SPIEL = {"titel": "Zucker im Alltag", "geprueft": False, "paare": [
    ["Würfelzucker", "1 Stück wiegt etwa 3 Gramm.", "Wür-fel-zu-cker"],
    ["Insulin", "Hormon, das Zucker aus dem Blut in die Zellen bringt", "In-su-lin"],
    ["Karies", "Krankheit, die Löcher in die Zähne macht", "Ka-ri-es"],
    ["Steuer", "Geld, das der Staat bekommt", "Steu-er"],
    ["Argument", "Begründung für eine Meinung", "Ar-gu-ment"],
    ["Kriterium", "Maßstab, nach dem du etwas beurteilst", "Kri-te-ri-um"],
    ["Urteil", "Deine Entscheidung, die du mit Kriterien begründest", "Ur-teil"],
    ["Positionslinie", "Linie im Raum, auf der du deine Meinung mit deinem Platz zeigst", "Po-si-ti-ons-li-nie"]]}

if __name__ == "__main__":
    R.zeige("suesse-rechnung", "Süße Rechnung (Bio 7)", "Präsentation Biologie Klasse 7: Ist eine Steuer auf süße Getränke eine gute Idee? Mit Positionslinie und Fishbowl.", FOLIEN, SPIEL, STIL)
