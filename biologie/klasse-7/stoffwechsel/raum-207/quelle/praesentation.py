#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Stoffwechsel, Stunde 8 „Raum 207“ (Zellatmung). Schreibt ../praesentation/index.html

Methode: Mystery. 18 Karten, Wirkungsnetz auf großem Papier, danach „Die verdeckte Karte“ mit der Nachbargruppe.
Der Fall ist erfunden. Wärmeabgabe eines sitzenden Menschen (etwa 100 Watt): Universität Magdeburg, „Der Mensch als wärmetechnisches System“."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, titel  # noqa: E402
from praes_uebung import FRAGE, karte, knoepfe, kurz, schreib, ziel, zwei  # noqa: E402

F = R.FOTOS

STIL = """.rz-uhr { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 24px; margin: 0 0 18px; }
.rz-uhr p { margin: 0; padding: 0 0 12px; border-bottom: 1px solid var(--color-rule); font-size: 27px; line-height: 1.35; }
.rz-uhr b { display: block; }
.rz-uhr .rz-grad { font-size: 84px; line-height: 1.15; }
.rz-bild { display: block; width: 100%; height: auto; }
.rz-liste { margin: 0 0 14px; padding: 0 0 0 32px; font-size: 26px; line-height: 1.4; }
.rz-liste li { margin: 0 0 7px; }
.rz-drei { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 26px; margin: 0 0 14px; }
.rz-drei figure { margin: 0; }
.rz-drei .rz-rahmen { height: 300px; display: flex; align-items: center; justify-content: center; }
.rz-drei img { display: block; width: 100%; height: 300px; object-fit: cover; }
.rz-drei img.rz-frei { width: auto; height: 300px; object-fit: contain; }
.rz-drei figcaption { margin: 10px 0 0; font-size: 25px; line-height: 1.35; }
.rz-gleichung { display: grid; grid-template-columns: 1fr 40px 1fr 60px 1.25fr 40px 1fr; grid-gap: 10px; align-items: end; margin: 26px 0 22px; font-size: 38px; font-weight: 700; text-align: center; }
.rz-gleichung small { display: block; min-height: 58px; margin: 0 0 8px; font-size: 21px; font-weight: 400; line-height: 1.3; }
.rz-gleichung .ub-ziel, .rz-frei-energie .ub-ziel { display: block; min-height: 58px; font-size: 24px; font-weight: 400; }
.rz-gleichung > span { padding-bottom: 6px; }
.rz-frei-energie { margin: 0 0 20px; font-size: 32px; }
.rz-frei-energie .ub-ziel { display: inline-block !important; min-width: 220px !important; vertical-align: middle; }
html.lp-lesen-schmal .pr-folie .rz-drei, html.lp-lesen-schmal .pr-folie .rz-gleichung { grid-template-columns: 1fr; }
html.lp-lesen-schmal .pr-folie .rz-gleichung small { min-height: 0; }
html.lp-lesen-schmal .pr-folie .rz-gleichung { font-size: 26px; }
html.lp-lesen-schmal .pr-folie .rz-uhr .rz-grad { font-size: 48px; }
html.lp-lesen-schmal .pr-folie .rz-drei img.rz-frei { width: auto !important; height: 280px !important; }
html.lp-lesen-schmal .pr-folie p.rz-frei-energie .ub-ziel { display: inline-block !important; min-width: 130px !important; min-height: 44px !important; }
"""

FENSTER = '<img class="rz-bild" src="../../bilder/fenster-nass.webp" width="960" height="720" alt="Eine Fensterscheibe von innen. Sie ist voller kleiner Wassertropfen, einige Tropfen laufen nach unten.">'

FOLIEN = [
    titel(R.PHASE, "Raum 207", "Stoffwechsel, Stunde 8", F.figur("fenster-nass", "Eine Fensterscheibe von innen, voller kleiner Wassertropfen.", "Was ist hier passiert?", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Der Kreislauf aus dem Kopf",
          auftrag("→", "<b>Zeichne</b> den Weg des Blutes mit Pfeilen. Benutze diese 4 Wörter.", "●○○ E") +
          '<p class="rz-frei-energie"><b>rechte Herzhälfte · Lunge · linke Herzhälfte · Muskel</b></p>' +
          '<details class="pr-loesung"><summary>Lösung prüfen</summary><div class="rz-loesung">' + R.kreislauf().replace('class="sw-kreis"', 'class="sw-kreis" style="height:325px"', 1) + R.nachweis("herz-schnitt") + '</div></details>' +
          '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>', "ge-dicht sw-gross"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle, erst still lesen"), "Montag im Januar, die Heizung ist kaputt", zwei(
          '<div class="rz-uhr"><p><b>8:00 Uhr</b><b class="rz-grad">14 °C</b>Alle sitzen in ihrer Jacke da. Die Scheiben sind trocken.</p>'
          '<p class="pr-schritt" data-s="1"><b>8:45 Uhr</b><b class="rz-grad">19 °C</b>Mika zieht die Jacke aus. Die Scheiben sind nass.</p></div>'
          '<p class="pr-hilfe pr-schritt" data-s="1" style="margin-bottom:0"><b>Niemand hat geheizt.</b> Der Fall ist erfunden. So etwas passiert aber in vielen Räumen.</p>', FENSTER, "minmax(0,1fr) 470px") + R.nachweis("fenster-nass"), "ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?"]),

    folie("Vermutung", kopfzeile("Vermutung", 2, "allein, dann zu zweit"), "Woher kommt die Wärme?", FRAGE + zwei(
          auftrag(1, "<b>Stelle</b> eine Vermutung <b>auf</b>: Warum ist es in Raum 207 wärmer geworden?", "●○○ E") + schreib("Unsere Vermutung", "In Raum 207 ist es wärmer, weil …", 170),
          '<p class="pr-hilfe" style="margin:0"><b>Das wissen wir:</b><br>Die Heizung ist kaputt.<br>26 Personen sitzen im Raum.<br>Fenster und Tür sind zu.<br>8:00 Uhr: 14 °C<br>8:45 Uhr: 19 °C</p>', "minmax(0,1fr) 380px"), "ge-dicht sw-gross"),

    folie("Mystery", kopfzeile("Mystery", 14, "zu viert"), "18 Karten, ein Rätsel", FRAGE + zwei(
          auftrag(2, "<b>Ordnet</b> die Karten so, dass sie das Rätsel lösen. <b>Verbindet</b> sie mit Pfeilen.", "●●○ F") +
          '<ol class="rz-liste"><li>Verteilt die Karten. Jede Person liest ihre Karten laut vor.</li><li>Legt Karten weg, die nicht helfen.</li><li>Legt die anderen auf das große Papier.</li><li>Zeichnet Pfeile. Schreibt an jeden Pfeil ein Wort, zum Beispiel: <b>darum</b>, <b>bringt</b>, <b>braucht</b>.</li></ol>',
          '<p class="pr-hilfe" style="margin:0 0 12px"><b>Fertig seid ihr, wenn …</b><br>ein Weg vom Frühstück bis zur nassen Scheibe führt.</p>' +
          kurz("Beginnt mit der Karte vom Frühstück. Was passiert mit dem Zucker?", "Tipp 1, nach 4 Minuten") + kurz("Sucht die Karte mit dem Wort Zellatmung. Was geht hinein? Was kommt heraus?", "Tipp 2, nach 7 Minuten") + kurz("Von der Zellatmung gehen 2 Wege ab: einer zur Wärme und einer zur nassen Scheibe.", "Tipp 3, nach 10 Minuten"), "minmax(0,1fr) 420px"), "ge-dicht sw-gross"),

    folie("Die verdeckte Karte", kopfzeile("Auswertung", 5, "Gruppen tauschen die Plätze"), "Die verdeckte Karte", FRAGE +
          auftrag(3, "<b>Untersucht</b> das Netz der anderen Gruppe. <b>Begründet</b>, was auf der verdeckten Karte steht.", "●●○ F") + R.rollen((
              ("1. Verdecken", "Dreht in eurem Netz eine wichtige Karte um. Verratet nichts."),
              ("2. Tauschen", "Geht zum Netz der anderen Gruppe. Lest die Pfeile rund um die verdeckte Karte."),
              ("3. Aufdecken", "Sagt eure Lösung. Dreht dann die Karte um."))) +
          '<p class="pr-hilfe" style="margin-bottom:0"><b>So könnt ihr beginnen:</b><br>Vor der Karte steht … Danach kommt … Darum muss hier stehen, dass …</p>', "ge-dicht sw-gross"),

    folie("In der Zelle", kopfzeile("Erarbeitung", 3, "alle, M2 zu zweit"), "Wo die Wärme entsteht", FRAGE +
          '<div class="rz-drei"><figure><div class="rz-rahmen"><img class="rz-frei" src="../../bilder/muskel-modell.webp" width="120" height="730" alt="Ein Muskel mit Sehne"></div><figcaption><b>Muskel</b></figcaption></figure>'
          '<figure><img src="../../bilder/muskel-mikroskop.webp" width="720" height="720" alt="Muskel unter dem Mikroskop: lange, rosa gefärbte Zellen mit feinen Streifen"><figcaption><b>Muskelzellen</b> unter dem Mikroskop</figcaption></figure>'
          '<figure><img src="../../bilder/mitochondrien.webp" width="680" height="680" alt="Graues Bild: zwei runde Körper mit vielen Falten im Inneren"><figcaption><b>Mitochondrien</b>, sehr stark vergrößert (hier aus der Lunge)</figcaption></figure></div>'
          '<p class="pr-hilfe" style="margin-bottom:0"><b>Mitochondrien</b> sind in fast allen Körperzellen. In ihnen läuft der größte Teil der <b>Zellatmung</b> ab.</p>' + R.nachweis("muskel-modell", "muskel-mikroskop", "mitochondrien"), "ge-dicht"),

    folie("Sicherung", kopfzeile("Sicherung", 4, "alle, ins Heft"), "Die Zellatmung", FRAGE + '<div data-ablegen>' + auftrag(4, "<b>Ergänzt</b> die Wortgleichung. Zwei Wörter passen nicht.", "●●○ E") +
          '<div class="rz-gleichung">' + "<span>+</span>".join('<div><small>%s</small>%s</div>' % (t, ziel(w, t)) for t, w in (("aus dem Dünndarm", "Zucker"), ("aus der Lunge", "Sauerstoff"))) + '<span>→</span>' +
          "<span>+</span>".join('<div><small>%s</small>%s</div>' % (t, ziel(w, t)) for t, w in (("Gas, das wir ausatmen", "Kohlenstoffdioxid"), ("Flüssigkeit", "Wasser"))) + '</div>' +
          '<p class="rz-frei-energie">Dabei wird %s frei. Ein großer Teil davon ist Wärme.</p>' % ziel("Energie", "Dabei wird frei") +
          '<div class="ub-vorrat">' + "".join(karte(w) for w in ("Wasser", "Speichel", "Sauerstoff", "Energie", "Zucker", "Magensaft", "Kohlenstoffdioxid")) + '</div>' + knoepfe(True) + '</div>', "ge-dicht"),

    folie("Transfer", kopfzeile("Transfer", 5, "zu zweit"), "Warum zittern wir?", FRAGE + zwei(
          '<p class="pr-impuls" style="margin:0 0 20px;font-size:29px">Um 8:00 Uhr zittert Mika. Beim Zittern bewegen sich viele Muskeln sehr schnell.</p>' +
          auftrag(5, "<b>Erkläre</b>, warum Zittern gegen Kälte hilft.", "●●○ F") + schreib("Unsere Erklärung", "Beim Zittern arbeiten die … Darum läuft mehr …", 90) + '<div style="height:12px"></div>' +
          auftrag("+", "Fertig? <b>Vergleiche</b> die Zellatmung mit einer brennenden Kerze.", "●●● F–G") + kurz("Gleich: Beide brauchen Sauerstoff. Es entstehen Kohlenstoffdioxid, Wasser und Wärme. Verschieden: Die Kerze hat eine Flamme und verbrennt Wachs. In der Zelle gibt es keine Flamme, der Zucker wird in kleinen Schritten abgebaut."),
          '<p class="pr-hilfe" style="margin-top:0"><b>Wortspeicher:</b><br>die Muskeln · die Zellatmung · der Zucker · der Sauerstoff · die Wärme</p>', "minmax(0,1fr) 380px"), "ge-dicht sw-gross"),

    folie("Reflexion", kopfzeile("Reflexion", 2, "allein"), "Eine Nachricht an Mika", FRAGE +
          auftrag("→", "Mika schreibt dir: „Warum war es plötzlich warm? Die Heizung war doch kaputt!“ <b>Erkläre</b> es Mika in höchstens 20 Wörtern.", "●●○ F") +
          schreib("Deine Nachricht", "Hey Mika, das lag an …", 170), "ge-dicht sw-gross"),
]

SPIEL = {"titel": "Die Zellatmung", "geprueft": False, "paare": [
    ["Zellatmung", "Zucker und Sauerstoff reagieren in der Zelle, Energie wird frei.", "Zell-at-mung"],
    ["Mitochondrien", "Winzige Kraftwerke in der Zelle", "Mi-to-chon-dri-en"],
    ["Zucker", "Nährstoff, der aus der Stärke im Brot entsteht", "Zu-cker"],
    ["Sauerstoff", "Gas, das aus der Lunge in das Blut kommt", "Sau-er-stoff"],
    ["Kohlenstoffdioxid", "Gas, das bei der Zellatmung entsteht", "Koh-len-stoff-di-oxid"],
    ["Wärme", "Ein großer Teil der Energie wird dazu.", "Wär-me"],
    ["Energie", "Sie wird bei der Zellatmung frei.", "E-ner-gie"],
    ["Wasser", "Flüssigkeit, die bei der Zellatmung entsteht", "Was-ser"]]}

if __name__ == "__main__":
    R.zeige("raum-207", "Raum 207 (Bio 7)", "Präsentation Biologie Klasse 7: Warum wird es in einem Klassenraum ohne Heizung warm? Ein Mystery zur Zellatmung.", FOLIEN, SPIEL, STIL)
