#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Stoffwechsel, Stunde 1 „Der Mann mit dem Loch im Magen“. Schreibt ../praesentation/index.html

Quelle: William Beaumont (1833), Experiments and Observations on the Gastric Juice and the Physiology of Digestion, S. 125-129.
Versuch 1 (1.8.1825, 12 Uhr, Seidenfaden): nach 1 Std. Kohl und Brot etwa halb verdaut, Fleisch unverändert. Nach 2 Std. Kohl, Brot, Speck und
gekochtes Rindfleisch weg, rohes und geschmortes Rindfleisch kaum verändert (geschmortes hier weggelassen).
Versuch 2 (7.8.1825, 11 Uhr, Glas, 100 °F): nach 40 Min. Beginn, 13 Uhr lose Fasern, 15 Uhr Fasern halbiert, 17 Uhr fast alles, 21 Uhr alles verdaut.
Versuch 3 (gleichzeitig, am Faden im Magen): 12 Uhr wie im Glas, 13 Uhr weg."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, schritte, selbst, titel  # noqa: E402
from praes_uebung import FRAGE, aussagen, karte, knoepfe, schreib, ziel, zwei  # noqa: E402

QUELLE = "Nach William Beaumont (1833), Experiments and Observations on the Gastric Juice, S. 125–129"
F = R.FOTOS
ESSEN = (("kohl", "Kohl, dünne Streifen", "weg"), ("brot", "Brot", "weg"), ("speck", "Speck", "weg"), ("rind-gekocht", "Rindfleisch, gekocht", "weg"), ("rind-roh", "Rindfleisch, roh", "fast wie vorher"))

STIL = """.lm-bild { display: grid; grid-template-columns: 360px minmax(0, 1fr); grid-gap: 40px; }
.lm-bild img { display: block; }
.lm-bild > div:first-child img { width: 360px; height: 502px; }
.lm-lupe img { width: 440px; height: auto; border: 4px solid currentColor; box-sizing: border-box; }
.lm-bild p { margin: 0 0 18px; font-size: 30px; line-height: 1.4; }
.lm-uhr { margin: 0 0 4px; font-size: 27px; font-weight: 700; }
.lm-faden { position: relative; display: grid; grid-template-columns: repeat(5, 1fr); grid-gap: 18px; margin: 0 0 8px; padding: 0; list-style: none; text-align: center; }
.lm-faden::before { content: ""; position: absolute; left: 0; right: 0; top: 74px; border-top: 4px solid #d9c9a0; }
.lm-faden li { position: relative; font-size: 23px; line-height: 1.25; }
.lm-faden img, .lm-faden i { display: block; box-sizing: border-box; width: 148px; height: 148px; margin: 0 auto 6px; border-radius: 50%; }
.lm-faden img { border: 4px solid #d9c9a0; }
.lm-faden i { border: 4px dashed currentColor; background: var(--color-inverse, #04251a); }
.lm-werte { width: 100%; border-collapse: collapse; }
.lm-paare { margin: 0 0 14px; }
.lm-paare > div { display: grid; grid-template-columns: minmax(0, 1fr) 300px; grid-gap: 24px; align-items: center; padding: 4px 0; border-bottom: 1px solid var(--color-rule); }
.lm-paare p { margin: 0; font-size: 26px; line-height: 1.3; }
.lm-paare .ub-ziel { display: block; min-height: 56px; }
.lm-magen .pr-schritte li { padding: 10px 0; font-size: 23px; line-height: 1.3; }
.lm-magen .pr-schritte li p { font-size: 23px; }
.lm-innen { display: grid; grid-template-columns: 190px minmax(0, 1fr); grid-gap: 18px; align-items: center; margin-top: 6px; }
.lm-innen img { display: block; width: 190px; height: 134px; object-fit: cover; }
.lm-innen p { margin: 0; font-size: 22px; line-height: 1.35; }
.lm-kauen { display: grid; grid-template-columns: 300px minmax(0, 1fr); grid-gap: 36px; }
.lm-kauen img { display: block; width: 300px; height: 300px; }
html.lp-lesen-schmal .pr-folie .lm-bild, html.lp-lesen-schmal .pr-folie .lm-kauen { grid-template-columns: 1fr; }
html.lp-lesen-schmal .pr-folie .lm-bild img, html.lp-lesen-schmal .pr-folie .lm-kauen img { width: 100%; height: auto; }
html.lp-lesen-schmal .pr-folie .lm-faden { grid-template-columns: repeat(2, 1fr); }
html.lp-lesen-schmal .pr-folie .lm-faden::before { display: none; }
html.lp-lesen-schmal .pr-folie .lm-paare > div { grid-template-columns: 1fr; grid-gap: 8px; }
"""


def faden(nachher):
    return '<ul class="lm-faden">' + "".join('<li>%s%s</li>' % (
        '<i></i>' if nachher and e == "weg" else F.img(n, ""), "<b>%s</b>" % e if nachher else t) for n, t, e in ESSEN) + '</ul>'


FOLIEN = [
    titel(R.PHASE, "Der Fall St. Martin", "Stoffwechsel, Stunde 1", F.figur("fort", "Alte Postkarte: Eine weiße Festung steht auf einem grünen Hügel, davor blühen Blumen.", "Fort Mackinac in den USA, hier beginnt die Geschichte.", "pr-titel-foto").replace("Foto:", "Postkarte:")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Was weißt du noch über Zellen und Energie?",
          auftrag("→", "<b>Entscheide</b>: richtig oder falsch? <b>Begründe</b> die falsche Aussage in einem Satz.", "●○○ D–E") +
          aussagen([("Pflanzen stellen Traubenzucker selbst her.", True, "Das passiert bei der Fotosynthese in den grünen Blättern."),
                    ("Menschen stellen Traubenzucker mit Licht her.", False, "Menschen haben keine Chloroplasten. Sie müssen essen."),
                    ("Viele Zellen zusammen bilden ein Gewebe. Mehrere Gewebe bilden ein Organ.", True, "Ein Beispiel für ein Organ ist der Magen.")]) +
          '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>', "ge-dicht"),

    folie("Impuls, Bild", kopfzeile("Impuls", 1, "alle, erst still schauen"), "Schaut genau hin",
          '<div class="lm-bild"><div>' + F.img("st-martin", "Altes Bild eines Mannes mit freiem Oberkörper. Unter der linken Brust ist ein rundes Loch.") +
          '</div><div class="lm-lupe pr-schritt" data-s="1">' + F.img("st-martin-loch", "Vergrößerter Ausschnitt: das runde Loch in der Haut.") +
          '<p style="margin-top:18px">Alexis St. Martin wurde 1822 angeschossen.<br>Die Wunde heilte. Das Loch blieb offen.<br>Es führte direkt in seinen Magen.</p></div></div>' + R.nachweis("st-martin"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    folie("Impuls, Faden", kopfzeile("Impuls", 1, "alle"), "Essen am Seidenfaden",
          '<p class="lm-uhr">1. August 1825, 12 Uhr: Ein Arzt hängt Essen durch das Loch in den Magen.</p>' + faden(False) +
          '<div class="pr-schritt" data-s="1"><p class="lm-uhr">14 Uhr: Er zieht den Faden wieder heraus.</p>' + faden(True) + '</div>' + R.nachweis(*[n for n, _, _ in ESSEN]), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?"]),

    folie("Akte 1", kopfzeile("Fallakte, Teil 1", 8, "zu viert"), "Akte 1: Essen am Seidenfaden", FRAGE + R.rollen((
        ("Vorlesen", "Du liest die Akte laut vor."), ("Schreiben", "Du schreibst das Ergebnis der Gruppe auf."), ("Zeit", "Du achtest auf die Uhr. Jede Person kommt dran."), ("Zweifeln", "Du fragst immer: Woher wissen wir das?"))) + zwei(
        auftrag(1, "<b>Stelle</b> eine Vermutung <b>auf</b>.", "●○○ E") +
        auftrag(2, "<b>Beschreibe</b> mit M1, was nach 1 Stunde und nach 2 Stunden passiert ist.", "●○○ E") +
        auftrag(3, "Im Magen ist eine klare Flüssigkeit: der <b>Magensaft</b>. <b>Plane</b> einen Versuch: Löst der Magensaft allein das Fleisch auf?", "●●○ F"),
        '<p class="pr-hilfe" style="margin:0"><b>Das hat der Arzt:</b><br>ein Glas mit Korken<br>warmes Wasser<br>gekochtes Fleisch<br>Magensaft<br>eine Uhr</p>', "minmax(0,1fr) 340px"), "ge-dicht sw-gross"),

    folie("Akte 2", kopfzeile("Fallakte, Teil 2", 5, "zu viert"), "Akte 2: Das Fleisch im Glas", FRAGE + zwei(
        '<p class="pr-impuls" style="margin:0 0 20px;font-size:29px">Der Arzt hat den Versuch wirklich gemacht. Dreht jetzt das Blatt um. Lest M2.</p>' +
        auftrag(4, "<b>Vergleiche</b> das Fleisch im Glas und im Magen.", "●●○ E") + schreib("Unser Vergleich", "Gleich ist … Anders ist …", 110),
        '<p class="pr-hilfe" style="margin-top:0"><b>Wechselt die Rollen.</b></p><p class="pr-hilfe" style="margin:0"><b>Satzbausteine:</b><br>Im Glas dauert es …<br>Im Magen dauert es …</p>', "minmax(0,1fr) 380px") + R.nachweis(QUELLE), "ge-dicht sw-gross"),

    folie("Akte 3", kopfzeile("Fallakte, Teil 3", 7, "zu viert"), "Akte 3: Ein Blick in den Magen", FRAGE + zwei(
        auftrag(5, "<b>Erkläre</b> mit M3, warum sich das Fleisch im Magen schneller auflöst als im Glas.", "●●● F") +
        '<p class="pr-hilfe"><b>So lest ihr M3:</b><br>Eine Person liest 2 Sätze vor. Die nächste Person sagt in einem Satz, worum es geht. Dann wechselt ihr.</p>' +
        '<p class="pr-hilfe" style="margin-bottom:0"><b>Zweifeln:</b> Zeigt in der Akte die Stelle, die eure Erklärung beweist.</p>',
        '<p class="pr-hilfe" style="margin:0"><b>Wortspeicher:</b><br>Ma-gen-saft<br>Salz-säu-re<br>Pep-sin<br>En-zym<br>Ei-weiß<br>ver-dau-en</p>', "minmax(0,1fr) 380px") + R.nachweis(QUELLE), "ge-dicht sw-gross"),

    folie("Beweis", kopfzeile("Sicherung", 4, "alle, im Stehen"), "Aufstehen oder sitzen bleiben?",
          auftrag("→", "<b>Entscheide</b>: Stimmt der Satz? Dann steh auf. <b>Begründe</b> mit der Akte.", "●●○ E") +
          aussagen([("Magensaft löst Fleisch auch ohne den Magen auf.", True, "Akte 2: Im Glas war das Fleisch nach 10 Stunden ganz aufgelöst."),
                    ("Im Glas geht es genauso schnell wie im Magen.", False, "Akte 2: Im Magen dauert es 2 Stunden, im Glas 10 Stunden."),
                    ("Die Magenwand verdaut sich nicht selbst, weil Schleim sie schützt.", True, "Akte 3: Schleim schützt die Magenwand vor der Säure."),
                    ("Die Salzsäure zerlegt das Eiweiß in kleine Teile.", False, "Akte 3: Das macht das Enzym Pepsin.")]), "ge-dicht"),

    folie("Sicherung", kopfzeile("Sicherung", 5, "alle, ins Heft"), "", '<h2>Das passiert im Magen</h2>' + FRAGE + zwei(R.magen() + '<div class="lm-innen">' + F.img("magen-innen", "Foto aus dem Inneren eines Magens: rosa, glatte Haut mit einer dunklen Öffnung.") + '<p>Foto aus einem echten Magen: Die dunkle Öffnung ist der Magenausgang.</p></div>', '<ol class="pr-schritte">' + schritte((
        ("Was macht die Muskelschicht?", "Kneten", "Die Muskeln mischen das Essen mit Magensaft."),
        ("Was macht die Salzsäure?", "Säure", "Sie tötet viele Keime ab. Pepsin braucht die Säure, um zu wirken."),
        ("Was macht das Pepsin?", "Enzym", "Pepsin zerlegt Eiweiße in kleinere Teile."),
        ("Wohin geht der Brei?", "Dünndarm", "Dort geht die Verdauung weiter."))) + '</ol>', "minmax(0,1fr) 480px") + R.nachweis("magen-schnitt", "magen-innen"), "ge-dicht lm-magen", "data-aufbau"),

    folie("Transfer", kopfzeile("Transfer", 4, "zu zweit, dann alle"), "Warum war der Kohl so schnell weg?",
          '<div class="lm-kauen"><div>' + F.img("kohl", "Roher Kohl in sehr dünnen Streifen.") + '</div><div>' +
          '<p class="pr-impuls" style="margin:0 0 20px;font-size:29px">Der Arzt schrieb: Der Kohl war in kleine, sehr dünne Stücke geschnitten. Der Magensaft kam von allen Seiten heran.</p>' +
          auftrag(6, "<b>Begründe</b> mit dem Kohl: Warum ist gutes Kauen wichtig für die Verdauung?", "●●○ F") + schreib("Unsere Begründung", "Gutes Kauen ist wichtig, weil …", 120) + '</div></div>' + R.nachweis("kohl", "Sinngemäß nach Beaumont (1833), S. 126"), "ge-dicht sw-gross"),

    folie("Reflexion", kopfzeile("Reflexion", 2, "allein"), "Ich kann …", FRAGE + selbst((
        "Ich kann <b>beschreiben</b>, was mit dem Essen im Magen passiert.",
        "Ich kann einen Versuch zum Magensaft <b>planen</b>.",
        "Ich kann <b>erklären</b>, was Muskeln, Säure und Pepsin tun."))),
]

SPIEL = {"titel": "Der Magen", "geprueft": False, "paare": [
    ["Magensaft", "Klare, saure Flüssigkeit im Magen", "Ma-gen-saft"],
    ["Salzsäure", "Säure im Magen, tötet viele Keime ab", "Salz-säu-re"],
    ["Pepsin", "Enzym im Magen, das Eiweiße zerlegt", "Pep-sin"],
    ["Enzym", "Stoff, der andere Stoffe im Körper schneller zerlegt oder umbaut", "En-zym"],
    ["Verdauung", "Der Körper zerlegt Nahrung in kleine Teile.", "Ver-dau-ung"],
    ["Muskelschicht", "Knetet das Essen im Magen durch", "Mus-kel-schicht"],
    ["Magenausgang", "Öffnung vom Magen in den Dünndarm", "Ma-gen-aus-gang"],
    ["Schleim", "Er schützt die Magenwand vor der Säure.", "Schleim"]]}

if __name__ == "__main__":
    R.zeige("loch-im-magen", "Der Fall St. Martin (Bio 7)", "Präsentation Biologie Klasse 7: Was passiert mit dem Essen im Magen? Mit den Versuchen von William Beaumont aus dem Jahr 1825.", FOLIEN, SPIEL, STIL)
