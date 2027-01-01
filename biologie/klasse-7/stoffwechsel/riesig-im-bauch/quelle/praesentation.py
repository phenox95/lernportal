#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Stoffwechsel, Stunde 5 „Riesig im Bauch“ (Dünndarm, große Oberfläche). Schreibt ../praesentation/index.html

Quellen: innere Fläche 30 bis 40 m², etwa ein halbes Badmintonfeld: Helander und Fändriks (2014), Scand. J. Gastroenterol. 49, 681.
Glattes Rohr: eigene Rechnung, 4 m lang, 2,5 cm Durchmesser, etwa 0,3 m² (5 Blätter A4). Zöliakie: MSD Manual."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, schritte, selbst, titel  # noqa: E402
from praes_uebung import FRAGE, folge, schreib, zwei  # noqa: E402

F = R.FOTOS
AMYLASE = ((2, "Die Stärke passt genau in die Amylase."), (3, "Die Amylase schneidet ein Stück Zucker ab."), (1, "Die Stärke kommt zur Amylase."))
FLAECHE = "Fläche: Helander und Fändriks (2014) · Glattes Rohr: eigene Rechnung"

STIL = """.rb-folge .ub-schritt { padding: 12px; font-size: 23px; }
.rb-folge .ub-schritt img { display: block; width: 100%; height: auto; margin: 0 0 8px; }
.rb-folge .ub-platz { z-index: 1; background: #fff; }
.rb-regeln p { margin: 0 0 6px; font-size: 26px; }
.rb-regeln ul { margin: 0 0 14px; padding: 0 0 0 30px; font-size: 26px; line-height: 1.4; }
.rb-gross { display: grid; grid-template-columns: 600px minmax(0, 1fr); grid-gap: 48px; align-items: center; }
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

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Was passiert auf diesen Bildern?",
          auftrag("→", "<b>Ordne</b> die Bilder und <b>beschreibe</b> eines davon in einem Satz.", "●○○ D–E") +
          '<div class="rb-folge">' + folge([(n, bild("../../bilder/amylase-%d.webp" % n, 820, 604, "Bild aus dem Film: ein graues Enzym und eine orange Stärkekette.") + t) for n, t in AMYLASE], "grid-template-columns:repeat(3,minmax(0,1fr))", True) + '</div>' +
          '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>', "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle, erst still schauen"), "Schaut genau hin",
          '<div class="rb-gross"><div>' + F.img("badminton", "Eine Sporthalle mit einem grünen Badmintonfeld.") + '</div><div><p>Das ist ein Badmintonfeld.</p>'
          '<p class="pr-schritt" data-s="1">In deinem Bauch steckt eine Fläche. Sie ist fast so groß wie <b>die Hälfte</b> von diesem Feld.</p></div></div>' + R.nachweis("badminton", "Fläche: Helander und Fändriks (2014)"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?"]),

    folie("Vermutung", kopfzeile("Vermutung", 3, "allein, dann zu zweit"), "Wie passt das in den Bauch?", FRAGE +
          '<p class="pr-hilfe" style="margin:0 0 16px">Die große Fläche ist die Innenseite vom <b>Dünndarm</b>. Er ist etwa 4 m lang und so dick wie ein Daumen.</p>'
          '<div class="rb-zahlen"><p><b>5 Blätter A4</b>So groß wäre die Innenseite, wenn der Dünndarm ein glattes Rohr wäre.</p><p><b>480 Blätter A4</b>So groß ist die Innenseite wirklich, etwa 30 m².</p></div>' +
          auftrag(1, "<b>Stelle</b> eine Vermutung <b>auf</b>: Wie passt die große Fläche in den Dünndarm?", "●○○ E") + schreib("Unsere Vermutung", "Die Fläche passt hinein, weil …", 84) + R.nachweis(FLAECHE), "ge-dicht sw-gross"),

    folie("Rekord", kopfzeile("Erarbeitung", 11, "zu viert"), "Der Papier-Rekord", FRAGE + zwei(
        auftrag(2, "<b>Stellt</b> die Darmwand mit Papier <b>dar</b>. Bringt so viel Papier wie möglich auf 10 cm unter.", "●●○ E") +
        '<div class="rb-regeln"><p><b>Die Regeln:</b></p><ul><li>Eure Linie ist genau 10 cm lang.</li><li>Das Papier ist 3 cm breit.</li><li>Nichts ragt höher als 3 cm.</li><li>Das Papier steht auf der Linie und hält allein.</li><li>Nach 7 Minuten ist Schluss. Dann zieht ihr das Papier auseinander und messt.</li></ul></div>',
        auftrag(3, "<b>Vergleicht</b>: Wie viel Mal so lang wie die Linie ist euer Papier?", "●●○ E") +
        '<p class="pr-hilfe"><b>Rechenhilfe:</b><br>Länge vom Papier : 10 cm</p><p class="pr-hilfe"><b>Ihr braucht:</b> Papier, Pappe, Schere, Klebeband, Lineal</p><p class="pr-hilfe" style="margin-bottom:0"><b>Am Ende:</b> Schreibt euren Rekord an die Tafel.</p>', "minmax(0,1fr) 420px"), "ge-dicht sw-gross"),

    folie("Zotten", kopfzeile("Erarbeitung", 9, "zu zweit"), "So sieht die Darmwand wirklich aus", FRAGE + zwei(
        auftrag(4, "<b>Beschreibe</b> die Innenseite vom Dünndarm.", "●○○ E") +
        auftrag(5, "<b>Erkläre</b> mit M2, wozu die Zotten gut sind.", "●●○ F") +
        auftrag(6, "<b>Beurteile</b> euer Modell: Was zeigt das Papier gut? Was zeigt es nicht?", "●●● G") +
        '<p class="pr-hilfe" style="margin-bottom:0"><b>Wortspeicher:</b> Zot-te · Nähr-stof-fe · auf-neh-men · Ober-flä-che</p>',
        '<div class="rb-schnitt" style="display:grid;grid-template-columns:270px minmax(0,1fr);grid-gap:16px"><div>' + F.img("zotten-ratte", "Runder Blick durch das Mikroskop: Von der Wand ragen viele lange, rosa Zotten in die Mitte.") + '<p>Dünndarm einer Ratte, quer durchgeschnitten</p></div><div>' + R.zotten() + '<p>Zotten, stark vergrößert</p></div></div>', "minmax(0,1fr) 720px") + R.nachweis("zotten-ratte", "zotten-zeichnung"), "ge-dicht sw-gross"),

    folie("Sicherung", kopfzeile("Sicherung", 4, "alle, ins Heft"), "", '<h2>Der Dünndarm hat eine große Oberfläche</h2>' + FRAGE + zwei('<ol class="pr-schritte">' + schritte((
        ("Was ist an der Innenseite?", "Falten und Zotten", "Die Wand hat Falten. Darauf sitzen viele kleine Zotten."),
        ("Was bringt das?", "Große Oberfläche", "Viel Fläche passt auf wenig Platz."),
        ("Wozu ist das gut?", "Aufnahme", "Viele Nährstoffe kommen gleichzeitig durch die dünne Wand."),
        ("Wohin gehen sie?", "Transport", "Das Blut bringt die Nährstoffe in den ganzen Körper."))) + '</ol>', R.zotten(), "minmax(0,1fr) 480px") + R.nachweis("zotten-zeichnung"), "ge-dicht rb-satz", "data-aufbau"),

    folie("Sprechstunde, Bilder", kopfzeile("Transfer", 3, "zu dritt"), "Ein Fall für die Arztpraxis",
          '<div class="rb-zwei"><div>' + F.img("zotten-gesund", "Darmwand unter dem Mikroskop, lila gefärbt. Lange Zotten ragen nach oben.") + '<p><b>A</b> gesunder Dünndarm</p></div><div>' +
          F.img("zotten-zoeliakie", "Darmwand unter dem Mikroskop, rosa gefärbt. Die Zotten sind kurz und breit.") + '<p><b>B</b> Dünndarm bei Zöliakie</p></div></div>' +
          '<p class="pr-hilfe" style="margin:0"><b>Der Fall:</b> Kim ist 13 Jahre alt und oft müde. Kim isst genug, aber im Blut fehlen Nährstoffe. Bild B zeigt Kims Dünndarm. Kim hat <b>Zöliakie</b> (sprich: Zö-li-a-kie). Gluten aus Weizen schadet dabei den Zotten. Ohne Gluten erholen sie sich meist.</p>' + R.nachweis("zotten-gesund", "zotten-zoeliakie", "Fall: ausgedacht · Text nach MSD Manual"), "ge-dicht sw-gross"),

    folie("Sprechstunde", kopfzeile("Transfer", 5, "zu dritt, Rollen tauschen"), "Die Sprechstunde", FRAGE + auftrag(7, "<b>Erkläre</b> Kim mit A und B, warum Nährstoffe fehlen.", "●●○ F") + R.rollen((
        ("Kim", "Du fragst: Ich esse doch genug! Warum fehlt mir etwas? Was ist in meinem Darm anders? Wird das wieder gut?"),
        ("Praxis", "Du erklärst es Kim. Du zeigst dabei auf die Bilder A und B."),
        ("Beobachten", "Du hakst ab, welche Wörter du hörst: Zotten, Oberfläche, Nährstoffe, Blut."))) +
        '<p class="pr-hilfe" style="margin-bottom:0"><b>Satzbausteine für die Praxis:</b><br>Auf Bild A siehst du … Auf Bild B sind die Zotten …<br>Darum ist die Oberfläche … Deshalb kommen …</p>', "ge-dicht sw-gross"),

    folie("Reflexion", kopfzeile("Reflexion", 1, "allein"), "Ich kann …", FRAGE + selbst((
        "Ich kann die Innenseite vom Dünndarm <b>beschreiben</b>.",
        "Ich kann mit Papier zeigen und <b>erklären</b>, wie viel Fläche auf wenig Platz passt.",
        "Ich kann einer anderen Person <b>erklären</b>, wozu die Zotten gut sind."))),
]

SPIEL = {"titel": "Der Dünndarm", "geprueft": False, "paare": [
    ["Dünndarm", "Nimmt Nährstoffe ins Blut auf, etwa 4 Meter lang", "Dünn-darm"],
    ["Zotten", "Winzige Finger an der Innenseite vom Dünndarm", "Zot-ten"],
    ["Oberfläche", "Außenseite oder Innenseite von etwas, als Fläche gemessen", "Ober-flä-che"],
    ["Blutgefäße", "Feine Röhren, in denen das Blut fließt", "Blut-ge-fä-ße"],
    ["aufnehmen", "Nährstoffe kommen durch die Darmwand in das Blut.", "auf-neh-men"],
    ["Zöliakie", "Krankheit, bei der Gluten den Zotten schadet", "Zö-li-a-kie"],
    ["Falten", "Die Wand vom Dünndarm hat sie. Darauf sitzen die Zotten.", "Fal-ten"],
    ["Gluten", "Stoff aus Weizen, der bei Zöliakie den Zotten schadet", "Glu-ten"]]}

if __name__ == "__main__":
    R.zeige("riesig-im-bauch", "Riesig im Bauch (Bio 7)", "Präsentation Biologie Klasse 7: Wie passt eine riesige Fläche in den Dünndarm? Mit einem Modell aus Papier und Fotos aus dem Mikroskop.", FOLIEN, SPIEL, STIL)
