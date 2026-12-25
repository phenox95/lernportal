#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 10, Evolution, Stunde 1 „Die Elefanten von Gorongosa“ (Selektion). Schreibt ../praesentation/index.html

Zahlen: Campbell-Staton u. a. (2021), Ivory poaching and the rapid evolution of tusklessness in African elephants, Science 374, S. 483-487.
Kühe ohne Stoßzähne: 18,5 % (vor dem Krieg), 50,9 % (Überlebende), 33 % (nach dem Krieg geboren). Bestand 2542 (1972) und 242 (2000)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, schritte, selbst, titel  # noqa: E402
from praes_uebung import FRAGE, aussagen, folge, schreib, zwei  # noqa: E402

QUELLE = "Zahlen gerundet nach Campbell-Staton u. a. (2021), Science 374"
F = R.FOTOS

STIL = """.ev-paar { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 24px; }
.ev-paar img { display: block; width: 100%; height: 385px; object-fit: cover; }
.ev-zahlen { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 40px; max-width: 900px; margin: 0 0 14px; }
.ev-zahlen.drei { grid-template-columns: repeat(3, 1fr); max-width: 1000px; }
.ev-zahlen h3 { margin: 0 0 10px; font-size: 26px; }
.ev-zahlen p { margin: 10px 0 0; font-size: 25px; line-height: 1.3; }
.ev-verm { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 16px; margin-top: 18px; }
.ev-satz { margin: 0 0 20px; padding: 18px 24px; border-left: 6px solid var(--color-accent); background: var(--color-paper-2); font-size: 29px; line-height: 1.4; }
.pr-titelfolie h1 { font-size: 72px; }
.pr-dunkel .ev-zahlen h3 { color: inherit; font-size: 32px; }
.pr-dunkel .ev-hundert { max-width: 310px; }
.ev-gross .pr-auftrag { font-size: 27px; margin-bottom: 16px; }
.ev-gross .pr-hilfe { margin-bottom: 16px; font-size: 22px; line-height: 1.45; }
.ev-gross .ub-schritt { min-height: 92px; font-size: 25px; }
.ev-gross .pr-schritte li { padding: 18px 24px; font-size: 26px; line-height: 1.35; }
.ev-gross .pr-schritte li p { font-size: 26px; }
.ev-legende { margin: 0 0 10px; font-size: 24px; }
.ev-legende i { display: inline-block; box-sizing: border-box; width: 20px; height: 20px; margin: 0 8px 0 0; border: 3px solid currentColor; border-radius: 50%; vertical-align: -2px; }
.ev-legende i.v { background: currentColor; }
.ev-legende span { margin-right: 28px; }
html.lp-lesen-schmal .pr-folie .ev-paar, html.lp-lesen-schmal .pr-folie .ev-verm { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .ev-paar img { height: auto; }
html.lp-lesen-schmal .pr-folie .ev-zahlen { grid-gap: 16px; }
"""


def punkte(kopf, zahl, unter=""):
    return '<div><h3>%s</h3>%s<p><b>%d von 100 Kühen</b> haben keine Stoßzähne%s</p></div>' % (kopf, R.hundert(zahl, "%d von 100 Punkten sind ausgefüllt" % zahl), zahl, unter)


FOLIEN = [
    titel(R.PHASE, "Die Elefanten von Gorongosa", "Evolution, Stunde 1", F.figur("herde", "Eine Herde Elefanten mit Jungtieren steht dicht zusammen vor grünen Hügeln.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Was weißt du noch über Mutationen?",
          auftrag("→", "<b>Entscheide</b>: richtig oder falsch? <b>Begründe</b> die falsche Aussage in einem Satz.", "●○○ E") +
          aussagen([("Eine Mutation entsteht zufällig.", True, "Mutationen passieren ohne Ziel, zum Beispiel beim Kopieren der DNA."),
                    ("Eine Mutation entsteht, weil ein Lebewesen sie gerade braucht.", False, "Eine Mutation richtet sich nicht danach, was ein Lebewesen braucht."),
                    ("Nur Mutationen in Keimzellen werden vererbt.", True, "Aus Eizelle und Spermium entsteht das Kind.")]) +
          '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>', "ge-dicht"),

    folie("Impuls, Fotos", kopfzeile("Impuls", 1, "alle, erst still schauen"), "Schaut genau hin",
          '<div class="ev-paar">' + F.img("mit", "Eine Elefantenkuh mit zwei langen Stoßzähnen läuft durch hohes Gras.") + F.img("ohne", "Eine Elefantenkuh ohne Stoßzähne steht neben ihrem Kalb.") + '</div>' + R.nachweis("mit", "ohne"), "pr-dunkel ge-dicht"),

    folie("Impuls, Zahlen", kopfzeile("Impuls", 1, "alle"), "Gorongosa-Nationalpark, Mosambik",
          '<div class="ev-zahlen"><div class="pr-schritt" data-s="1">' + punkte("1972", 19) + '</div><div class="pr-schritt" data-s="2">' + punkte("2000", 51) + '</div></div><p class="ev-legende"><span><i class="v"></i>keine Stoßzähne</span><span><i></i>Stoßzähne</span><span>Kuh = weiblicher Elefant</span></p>' +
          R.nachweis(QUELLE), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?"]),

    folie("Vermutungen", kopfzeile("Vermutung", 3, "allein, dann alle"), "Was vermutet ihr?", FRAGE +
          auftrag(1, "<b>Stelle</b> eine Vermutung <b>auf</b>. Schreibe sie auf dein Arbeitsblatt.", "●○○ E") +
          '<p class="pr-impuls" style="margin:0;font-size:27px">Ich vermute, dass …, weil …</p><div class="ev-verm">' + "".join(schreib("Vermutung %d" % i, "Vermutung %d" % i, 92) for i in (1, 2, 3, 4)) + '</div>'
          '<p class="pr-tipp">Wir prüfen eure Vermutungen am Ende.</p>', "ge-dicht ev-gross"),

    folie("Erarbeitung", kopfzeile("Erarbeitung", 14, "zu zweit"), "Was ist im Park passiert?", FRAGE + zwei(
        '<p class="pr-hilfe" style="margin-top:0"><b>So lest ihr M1 und M3:</b><br>Eine Person liest einen Absatz vor. Die andere Person sagt in einem Satz, worum es geht. Dann wechselt ihr.</p>' +
        auftrag(2, "<b>Beschreibe</b> mit M2, wie sich der Anteil der Kühe ohne Stoßzähne verändert hat.", "●○○ E") +
        auftrag(3, "<b>Erkläre</b> mit M1 und M3, warum der Anteil gestiegen ist. Nutze das Pfeildiagramm.", "●●○ F") +
        auftrag(4, "<b>Beurteile</b> die Aussage: „Die Elefanten haben ihre Stoßzähne verloren, um sich vor Wilderern zu schützen.“", "●●● G"),
        '<p class="pr-hilfe" style="margin-top:0"><b>Wortspeicher:</b> El-fen-bein · Wil-de-rei · Al-lel · ver-er-ben · über-le-ben · An-teil</p><p class="pr-hilfe"><b>Satzbausteine:</b><br>Schon vor dem Krieg gab es …<br>Im Krieg überlebten mehr …, weil …<br>Ihre Töchter …<br>Deshalb …</p>', "minmax(0,1fr) 380px"), "ge-dicht ev-gross"),

    folie("Übung", kopfzeile("Sicherung", 4, "alle, am Board"), "Bringt die Schritte in die richtige Reihenfolge",
          auftrag("→", "<b>Ordne</b> die Schritte. Tippe sie der Reihe nach an.", "●●○ F") +
          folge(((3, "Kühe ohne Stoßzähne überleben häufiger und bekommen Kälber."), (1, "In der Herde gibt es Kühe mit und Kühe ohne Stoßzähne."), (5, "In der Herde gibt es jetzt mehr Kühe ohne Stoßzähne."), (2, "Wilderer töten vor allem Elefanten mit Stoßzähnen."), (4, "Viele Töchter erben das Allel für „keine Stoßzähne“.")), loesen=True), "ge-dicht ev-gross"),

    folie("Sicherung", kopfzeile("Sicherung", 5, "alle, ins Heft"), "", '<h2>Das nennt man Selektion</h2>' + FRAGE + '<ol class="pr-schritte">' + schritte((
        ("Wie sah die Herde vor dem Krieg aus?", "Variabilität", "Die Tiere sind verschieden. Einige Kühe haben durch eine Mutation keine Stoßzähne."),
        ("Wer hat im Krieg eher überlebt?", "Selektion", "Kühe ohne Stoßzähne überlebten etwa 5-mal so oft wie Kühe mit Stoßzähnen."),
        ("Was bekamen die Töchter mit?", "Vererbung", "Viele Töchter erbten das Allel für „keine Stoßzähne“."),
        ("Was hat sich verändert?", "Evolution", "Die Merkmale der Gruppe ändern sich über Generationen. Das einzelne Tier ändert sich nicht."))) + '</ol>' + R.nachweis(QUELLE), "ge-dicht ev-gross", "data-aufbau"),

    folie("Aussage", kopfzeile("Vertiefung", 4, "zu zweit, dann alle"), "Stimmt das so?",
          '<p class="ev-satz">„Die Elefanten haben ihre Stoßzähne verloren, um sich vor Wilderern zu schützen.“</p>' +
          auftrag(4, "<b>Beurteile</b> die Aussage. Nutze die Wörter <b>zufällig</b>, <b>überleben</b> und <b>vererben</b>.", "●●● G") +
          auftrag("→", "<b>Formuliere</b> die Aussage so um, dass sie stimmt.", "●●○ F") + schreib("Eure neue Aussage", "Unsere Aussage: …", 100) +
          '<p class="pr-tipp">Schaut auch auf eure Vermutungen vom Anfang: Welche stimmt? Welche müsst ihr ändern?</p>', "ge-dicht ev-gross"),

    folie("Transfer", kopfzeile("Transfer", 4, "zu zweit, dann alle"), "Und nach dem Krieg?",
          '<div class="ev-zahlen drei">' + punkte("1972", 19) + punkte("2000", 51, ", sie überlebten den Krieg") + punkte("nach dem Krieg geboren", 33) + '</div>' +
          auftrag(5, "<b>Stelle</b> eine Vermutung <b>auf</b>: Wie verändert sich der Anteil in den nächsten 100 Jahren, wenn niemand mehr wildert?", "●●○ G") +
          '<p class="pr-tipp">Tipp: Mit den Stoßzähnen graben Elefanten nach Wasser und schälen Rinde von Bäumen.</p>' + R.nachweis(QUELLE), "ge-dicht"),

    folie("Reflexion", kopfzeile("Reflexion", 2, "allein"), "Ich kann …", FRAGE + selbst((
        "Ich kann <b>beschreiben</b>, wie sich die Herde in Gorongosa verändert hat.",
        "Ich kann <b>erklären</b>, was Selektion ist.",
        "Ich kann <b>beurteilen</b>, ob sich Tiere mit Absicht anpassen."))),
]

SPIEL = {"titel": "Selektion", "geprueft": False, "paare": [
    ["Selektion", "Tiere mit einem günstigen Merkmal überleben häufiger und bekommen mehr Nachkommen.", "Se-lek-ti-on"],
    ["Variabilität", "Die Tiere einer Art sind nicht alle gleich.", "Va-ri-a-bi-li-tät"],
    ["Mutation", "Zufällige Veränderung der DNA", "Mu-ta-ti-on"],
    ["Evolution", "Die Merkmale einer Gruppe verändern sich über viele Generationen.", "E-vo-lu-ti-on"],
    ["Allel", "Variante eines Gens", "Al-lel"],
    ["Generation", "Alle Tiere, die etwa zur gleichen Zeit geboren sind", "Ge-ne-ra-ti-on"],
    ["Wilderei", "Verbotene Jagd auf wilde Tiere", "Wil-de-rei"],
    ["Elfenbein", "Das Material der Stoßzähne", "El-fen-bein"]]}

if __name__ == "__main__":
    R.zeige("elefanten", "Die Elefanten von Gorongosa (Bio 10)", "Präsentation Biologie Klasse 10: Selektion am Beispiel der Elefanten ohne Stoßzähne in Mosambik.", FOLIEN, SPIEL, STIL)
