#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Stoffwechsel, Stunde 5 „Riesig im Bauch“ (Dünndarm, große Oberfläche). Schreibt ../praesentation/index.html

Quellen: innere Fläche 30 bis 40 m², etwa ein halbes Badmintonfeld: Helander und Fändriks (2014), Scand. J. Gastroenterol. 49, 681.
Glattes Rohr: eigene Rechnung, 4 m lang, 2,5 cm Durchmesser, etwa 0,3 m² (5 Blätter A4). Zöliakie: MSD Manual."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, schritte, selbst, titel  # noqa: E402
from praes_uebung import FRAGE, aussagen, karte, knoepfe, schreib, ziel, zwei  # noqa: E402

F = R.FOTOS
FLAECHE = "Fläche: Helander und Fändriks (2014) · Glattes Rohr: eigene Rechnung"

STIL = """.rb-gross { display: grid; grid-template-columns: 600px minmax(0, 1fr); grid-gap: 48px; align-items: center; }
.rb-gross img { display: block; width: 600px; height: 450px; object-fit: cover; }
.rb-gross p { margin: 0 0 20px; font-size: 34px; line-height: 1.4; }
.rb-zahlen { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 20px; margin: 0 0 18px; }
.rb-zahlen p { margin: 0; padding: 14px 18px; border: 1px solid var(--color-rule); font-size: 24px; line-height: 1.35; }
.rb-zahlen b { display: block; font-size: 40px; line-height: 1.2; }
.rb-test { margin: 0 0 14px; padding: 0 0 0 32px; font-size: 26px; line-height: 1.35; }
.rb-test li { margin: 0 0 8px; }
.sw-zotten { display: block; width: 100%; height: auto; }
.rb-schnitt img { display: block; width: 100%; height: auto; }
.rb-schnitt p { margin: 6px 0 0; font-size: 22px; line-height: 1.3; }
.rb-paare { margin: 0 0 14px; }
.rb-paare > div { display: grid; grid-template-columns: minmax(0, 1fr) 420px; grid-gap: 24px; align-items: center; padding: 6px 0; border-bottom: 1px solid var(--color-rule); }
.rb-paare p { margin: 0; font-size: 26px; line-height: 1.3; }
.rb-paare .ub-ziel { display: block; min-height: 60px; }
.rb-satz .pr-schritte li { padding: 9px 0; font-size: 25px; line-height: 1.35; }
.rb-satz .pr-schritte li p { font-size: 25px; }
.rb-zwei { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 28px; margin: 0 0 14px; }
.rb-zwei img { display: block; width: 100%; height: 300px; object-fit: cover; object-position: 50% 30%; }
.rb-zwei p { margin: 6px 0 0; font-size: 25px; }
html.lp-lesen-schmal .pr-folie .rb-gross, html.lp-lesen-schmal .pr-folie .rb-zahlen, html.lp-lesen-schmal .pr-folie .rb-zwei, html.lp-lesen-schmal .pr-folie .rb-paare > div { grid-template-columns: 1fr; }
html.lp-lesen-schmal .pr-folie .rb-gross img { width: 100%; height: auto; }
"""

FOLIEN = [
    titel(R.PHASE, "Riesig im Bauch", "Stoffwechsel, Stunde 5", F.figur("badminton", "Eine Sporthalle mit einem grünen Badmintonfeld.", "Was hat dieses Feld mit dir zu tun?", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Was weißt du noch über den Speichel?",
          auftrag("→", "<b>Entscheide</b>: richtig oder falsch? <b>Begründe</b> die falsche Aussage in einem Satz.", "●○○ D–E") +
          aussagen([("Die Amylase zerlegt Stärke in Zucker.", True, "Darum schmeckt Brot nach langem Kauen süß."),
                    ("Ein Enzym wird bei der Arbeit verbraucht.", False, "Das Enzym bleibt gleich und arbeitet sofort weiter."),
                    ("Stärke passt genau in die Amylase.", True, "Das ist wie bei Schlüssel und Schloss.")]) +
          '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>', "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle, erst still schauen"), "Schaut genau hin",
          '<div class="rb-gross"><div>' + F.img("badminton", "Eine Sporthalle mit einem grünen Badmintonfeld.") + '</div><div><p>Das ist ein Badmintonfeld.</p>'
          '<p class="pr-schritt" data-s="1">In deinem Bauch steckt eine Fläche. Sie ist fast so groß wie <b>die Hälfte</b> von diesem Feld.</p></div></div>' + R.nachweis("badminton", "Fläche: Helander und Fändriks (2014)"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?"]),

    folie("Vermutung", kopfzeile("Vermutung", 3, "allein, dann zu zweit"), "Wie passt das in den Bauch?", FRAGE +
          '<p class="pr-hilfe" style="margin:0 0 16px">Die große Fläche ist die Innenseite vom <b>Dünndarm</b>. Er ist etwa 4 m lang und so dick wie ein Daumen.</p>'
          '<div class="rb-zahlen"><p><b>5 Blätter A4</b>So groß wäre die Innenseite, wenn der Dünndarm ein glattes Rohr wäre.</p><p><b>480 Blätter A4</b>So groß ist die Innenseite wirklich, etwa 30 m².</p></div>' +
          auftrag(1, "<b>Stelle</b> eine Vermutung <b>auf</b>: Wie passt die große Fläche in den Dünndarm?", "●○○ E") + schreib("Unsere Vermutung", "Die Fläche passt hinein, weil …", 84) + R.nachweis(FLAECHE), "ge-dicht sw-gross"),

    folie("Modell", kopfzeile("Erarbeitung", 11, "zu viert"), "Wie viel Papier passt auf 10 cm?", FRAGE + zwei(
        auftrag(2, "<b>Stellt</b> die Darmwand mit Papier <b>dar</b>. Bringt so viel Papier wie möglich auf 10 cm unter.", "●●○ E") +
        '<ol class="rb-test"><li>Zeichnet auf Pappe eine Linie: 10 cm.</li><li>Schneidet Papier in Streifen: 3 cm breit.</li><li>Faltet die Streifen im Zickzack. Eine Falte ist höchstens 3 cm hoch.</li><li>Stellt die Falten dicht an dicht auf die Linie.</li><li>Zieht das Papier auseinander und messt die Länge.</li></ol>',
        auftrag(3, "<b>Vergleicht</b>: Wie viel Mal so lang wie die Linie ist euer Papier?", "●●○ E") +
        '<p class="pr-hilfe"><b>Rechenhilfe:</b><br>Länge vom Papier : 10 cm</p><p class="pr-hilfe" style="margin-bottom:0"><b>Ihr braucht:</b> Papier, Pappe, Schere, Klebeband, Lineal</p>', "minmax(0,1fr) 420px"), "ge-dicht sw-gross"),

    folie("Zotten", kopfzeile("Erarbeitung", 9, "zu zweit"), "So sieht die Darmwand wirklich aus", FRAGE + zwei(
        auftrag(4, "<b>Beschreibe</b> die Innenseite vom Dünndarm.", "●○○ E") +
        auftrag(5, "<b>Erkläre</b> mit M2, wozu die Zotten gut sind.", "●●○ F") +
        auftrag(6, "<b>Beurteile</b> euer Modell: Was zeigt das Papier gut? Was zeigt es nicht?", "●●● G") +
        '<p class="pr-hilfe" style="margin-bottom:0"><b>Wortspeicher:</b> Zot-te · Nähr-stof-fe · auf-neh-men · Ober-flä-che</p>',
        '<div class="rb-schnitt" style="display:grid;grid-template-columns:270px minmax(0,1fr);grid-gap:16px"><div>' + F.img("zotten-ratte", "Runder Blick durch das Mikroskop: Von der Wand ragen viele lange, rosa Zotten in die Mitte.") + '<p>Dünndarm einer Ratte, quer durchgeschnitten</p></div><div>' + R.zotten() + '<p>Zotten, stark vergrößert</p></div></div>', "minmax(0,1fr) 720px") + R.nachweis("zotten-ratte", "zotten-zeichnung"), "ge-dicht sw-gross"),

    folie("Übung", kopfzeile("Sicherung", 3, "alle, am Board"), "Was gehört zusammen?",
          '<div data-ablegen>' + auftrag("→", "<b>Ordne</b> jedem Teil vom Modell das passende Teil vom Körper <b>zu</b>.", "●●○ E") + '<div class="rb-paare">' +
          "".join('<div><p>%s</p>%s</div>' % (t, ziel(w, "Feld: " + t)) for t, w in (
              ("das Papier", "Wand vom Dünndarm"), ("eine Falte im Papier", "eine Zotte"), ("die Linie mit 10 cm", "ein Stück Dünndarm"), ("die ganze Länge vom Papier", "die große Oberfläche"))) +
          '</div><div class="ub-vorrat">' + "".join(karte(w) for w in ("eine Zotte", "die große Oberfläche", "Wand vom Dünndarm", "ein Stück Dünndarm")) + '</div>' + knoepfe(True) + '</div>', "ge-dicht"),

    folie("Sicherung", kopfzeile("Sicherung", 4, "alle, ins Heft"), "", '<h2>Der Dünndarm hat eine große Oberfläche</h2>' + FRAGE + zwei('<ol class="pr-schritte">' + schritte((
        ("Was ist an der Innenseite?", "Falten und Zotten", "Die Wand hat Falten. Darauf sitzen viele kleine Zotten."),
        ("Was bringt das?", "Große Oberfläche", "Viel Fläche passt auf wenig Platz."),
        ("Wozu ist das gut?", "Aufnahme", "Viele Nährstoffe kommen gleichzeitig durch die dünne Wand."),
        ("Wohin gehen sie?", "Transport", "Das Blut bringt die Nährstoffe in den ganzen Körper."))) + '</ol>', R.zotten(), "minmax(0,1fr) 480px") + R.nachweis("zotten-zeichnung"), "ge-dicht rb-satz", "data-aufbau"),

    folie("Transfer", kopfzeile("Transfer", 4, "zu zweit, dann alle"), "Wenn die Zotten schrumpfen",
          '<div class="rb-zwei"><div>' + F.img("zotten-gesund", "Darmwand unter dem Mikroskop, lila gefärbt. Lange Zotten ragen nach oben.") + '<p><b>A</b> gesunder Dünndarm</p></div><div>' +
          F.img("zotten-zoeliakie", "Darmwand unter dem Mikroskop, rosa gefärbt. Die Zotten sind kurz und breit.") + '<p><b>B</b> Dünndarm bei Zöliakie</p></div></div>' + zwei(
          auftrag(7, "<b>Erkläre</b> mit A und B: Warum fehlen Menschen mit Zöliakie oft Nährstoffe, obwohl sie genug essen?", "●●○ F"),
          '<p class="pr-hilfe" style="margin:0"><b>Zöliakie</b> (sprich: Zö-li-a-kie) ist eine Krankheit. Gluten aus Weizen schadet dabei den Zotten. Ohne Gluten erholen sie sich meist.</p>', "minmax(0,1fr) 520px") + R.nachweis("zotten-gesund", "zotten-zoeliakie", "Text nach MSD Manual"), "ge-dicht sw-gross"),

    folie("Reflexion", kopfzeile("Reflexion", 1, "allein"), "Ich kann …", FRAGE + selbst((
        "Ich kann die Innenseite vom Dünndarm <b>beschreiben</b>.",
        "Ich kann mit Papier zeigen und <b>erklären</b>, wie viel Fläche auf wenig Platz passt.",
        "Ich kann <b>erklären</b>, wozu die Zotten gut sind."))),
]

SPIEL = {"titel": "Der Dünndarm", "geprueft": False, "paare": [
    ["Dünndarm", "Nimmt Nährstoffe ins Blut auf, etwa 4 Meter lang", "Dünn-darm"],
    ["Zotten", "Winzige Finger an der Innenseite vom Dünndarm", "Zot-ten"],
    ["Oberfläche", "Außenseite oder Innenseite von etwas, als Fläche gemessen", "Ober-flä-che"],
    ["Blutgefäße", "Feine Röhren, in denen das Blut fließt", "Blut-ge-fä-ße"],
    ["aufnehmen", "Nährstoffe kommen durch die Darmwand in das Blut.", "auf-neh-men"],
    ["Zöliakie", "Krankheit, bei der Gluten den Zotten schadet", "Zö-li-a-kie"]]}

if __name__ == "__main__":
    R.zeige("riesig-im-bauch", "Riesig im Bauch (Bio 7)", "Präsentation Biologie Klasse 7: Wie passt eine riesige Fläche in den Dünndarm? Mit einem Modell aus Papier und Fotos aus dem Mikroskop.", FOLIEN, SPIEL, STIL)
