#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Stoffwechsel, Stunde 6 „Luft ohne Pumpe“ (Atmung). Schreibt ../praesentation/index.html

Methode: Tüftelauftrag (Egg Race) ohne Bauanleitung, danach stumme Vorführung mit Live-Kommentar.
Film: Real-time MRI Thorax, Biomedizinische NMR Forschungs GmbH, CC BY-SA 3.0, Ausschnitt 5,6 bis 11,8 s."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, loesung, titel  # noqa: E402
from praes_uebung import FRAGE, karte, knoepfe, kurz, schreib, ziel, zwei  # noqa: E402

F = R.FOTOS

STIL = """.lp-gross { display: grid; grid-template-columns: 490px minmax(0, 1fr); grid-gap: 48px; align-items: center; }
.lp-gross video { display: block; width: 490px; height: 490px; }
.lp-gross p { margin: 0 0 20px; font-size: 34px; line-height: 1.4; }
.lp-reihe { margin: 0 0 18px; padding: 0; list-style: none; }
.lp-reihe li { padding: 16px 0; border-bottom: 1px solid var(--color-rule); font-size: 32px; }
.lp-regeln { margin: 0 0 14px; padding: 0 0 0 30px; font-size: 26px; line-height: 1.4; }
.lp-hilfen { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 16px; }
.lp-hilfen details { margin: 0; }
.lp-paare { margin: 0 0 12px; }
.lp-paare > div { display: grid; grid-template-columns: 170px minmax(0, 1fr); grid-gap: 16px; align-items: center; padding: 3px 0; border-bottom: 1px solid var(--color-rule); }
.lp-paare p { margin: 0; font-size: 25px; }
.lp-paare .ub-ziel { display: block; min-height: 50px; }
.lp-satz { margin: 18px 0; font-size: 31px; line-height: 2; }
.lp-satz .ub-ziel { display: inline-block !important; min-width: 190px !important; min-height: 48px !important; vertical-align: middle; line-height: 1.3; }
html.lp-lesen-schmal .pr-folie .lp-gross, html.lp-lesen-schmal .pr-folie .lp-hilfen, html.lp-lesen-schmal .pr-folie .lp-paare > div { grid-template-columns: 1fr; }
html.lp-lesen-schmal .pr-folie .lp-gross video { width: 100%; height: auto; }
"""

FOLIEN = [
    titel(R.PHASE, "Luft ohne Pumpe", "Stoffwechsel, Stunde 6", F.figur("mrt-aus", "Graues Bild vom Inneren eines Körpers. Zwei große schwarze Flächen, dazwischen ein heller Fleck.", "Was siehst du hier?", "pr-titel-foto").replace("Foto:", "MRT-Film:")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Welches Wort passt nicht?",
          auftrag("→", "<b>Entscheide</b>: Welches Wort passt nicht in die Reihe? <b>Begründe</b> in einem Satz.", "●○○ D–E") +
          '<ul class="lp-reihe"><li><b>A</b> Zotten · Falten · Salzsäure · Blutgefäße</li><li><b>B</b> Oberfläche · Nährstoffe · Blut · Zähne</li></ul>' +
          loesung("<b>A</b> Salzsäure: Sie ist im Magen. Die anderen Teile gehören zum Dünndarm. <b>B</b> Zähne: Sie zerkleinern das Essen im Mund. Der Dünndarm bringt mit seiner großen Oberfläche Nährstoffe in das Blut.") +
          '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>', "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle, erst still schauen"), "Schaut genau hin",
          '<div class="lp-gross"><div><video src="../../bilder/atmung-mrt.mp4" poster="../../bilder/mrt-aus.webp" width="720" height="720" muted loop playsinline controls preload="metadata" aria-label="Film ohne Ton: Blick in einen Brustkorb. Das Herz schlägt. Zwei schwarze Flächen werden größer und wieder kleiner."></video></div><div><p>Das ist ein Mensch von innen. Der Film ist echt.</p>'
          '<p class="pr-schritt" data-s="1">Die schwarzen Flächen sind die <b>Lunge</b>. Sie ist voll Luft.</p></div></div>' + R.nachweis("mrt-aus"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(3, ["Was bewegt sich?", "Was überrascht euch?", "Was wollt ihr herausfinden?"]),

    folie("Vermutung", kopfzeile("Vermutung", 2, "allein, dann zu zweit"), "Atme einmal tief ein und aus", FRAGE + zwei(
        '<p class="pr-impuls" style="margin:0 0 20px;font-size:29px">Lege eine Hand auf den Bauch und eine Hand auf die Rippen.</p>' +
        auftrag(1, "<b>Stelle</b> eine Vermutung <b>auf</b>: Wie kommt die Luft in die Lunge?", "●○○ E") + schreib("Unsere Vermutung", "Die Luft kommt in die Lunge, weil …", 130),
        '<p class="pr-hilfe" style="margin-top:0"><b>Achte darauf:</b><br>Welche Hand bewegt sich?<br>Bewegt sie sich beim Einatmen nach außen oder nach innen?</p>', "minmax(0,1fr) 380px"), "ge-dicht sw-gross"),

    folie("Tüfteln", kopfzeile("Tüftelauftrag", 12, "zu viert"), "Füllt den Ballon, ohne zu pusten", FRAGE + zwei(
        auftrag(2, "<b>Entwickelt</b> ein Gerät: Ein Ballon hängt in der Flasche. Er füllt sich mit Luft. Niemand pustet.", "●●○ F") +
        '<ol class="lp-regeln"><li>Benutzt nur die Sachen aus eurer Tüte.</li><li>Ihr braucht nicht alles.</li><li>Fertig seid ihr, wenn es <b>3-mal hintereinander</b> klappt.</li></ol>' +
        auftrag(3, "<b>Zeichnet</b> euer Gerät und beschriftet es.", "●○○ E"),
        '<p class="pr-hilfe" style="margin:0"><b>In der Tüte:</b><br>1 Flasche ohne Boden<br>2 Ballons<br>1 Schere<br>Klebeband<br>1 Strohhalm<br>1 Stück Schnur<br>1 Gummiring</p>', "minmax(0,1fr) 340px") +
        '<div class="lp-hilfen">' + kurz("Hängt einen Ballon in den Flaschenhals. Stülpt seinen Rand über die Öffnung.", "Tipp 1, nach 3 Minuten") + kurz("Der Boden der Flasche muss dicht sein. Aber er muss sich bewegen können.", "Tipp 2, nach 6 Minuten") + kurz("Schneidet den zweiten Ballon auf. Spannt ihn unten über die Flasche und klebt ihn fest. Zieht daran.", "Tipp 3, nach 8 Minuten") + '</div>', "ge-dicht sw-gross"),

    folie("Vergleich", kopfzeile("Erarbeitung", 6, "zu zweit"), "Was ist was in deinem Körper?", FRAGE + zwei(
        '<div data-ablegen>' + auftrag(4, "<b>Ordne</b> jedem Teil vom Gerät ein Teil vom Körper <b>zu</b>. Lies M2.", "●●○ E") + '<div class="lp-paare">' +
        "".join('<div><p>%s</p>%s</div>' % (t, ziel(w, "Feld: " + t)) for t, w in (("Flasche", "Brustkorb"), ("Öffnung", "Luftröhre"), ("Ballon", "Lunge"), ("Ballonhaut", "Zwerchfell"))) +
        '</div><div class="ub-vorrat">' + "".join(karte(w) for w in ("Lunge", "Zwerchfell", "Brustkorb", "Luftröhre")) + '</div>' + knoepfe(True) + '</div>', R.mrt(), "minmax(0,1fr) 640px") + R.nachweis("mrt-aus"), "ge-dicht sw-gross"),

    folie("Live-Kommentar", kopfzeile("Vorstellung", 6, "2 Gruppen vorn, dann alle"), "Der Live-Kommentar", FRAGE + auftrag(5, "<b>Erklärt</b> als Live-Kommentar, was beim Einatmen und beim Ausatmen passiert.", "●●○ F") + R.rollen((
        ("Gruppe 1", "Ihr führt euer Gerät vor. Ihr sagt kein Wort."),
        ("Gruppe 2", "Ihr sprecht dazu, wie beim Fußball. Ihr sprecht über den Körper, nicht über die Flasche."),
        ("Alle anderen", "Ihr achtet auf die 4 Wörter: Zwerchfell, Brustkorb, Lunge, Luft."))) + zwei(
        '<p class="pr-hilfe" style="margin:0"><b>So kann es klingen:</b><br>Und da geht das Zwerchfell nach …<br>Im Brustkorb ist jetzt … Platz!<br>Die Lunge wird … und die Luft strömt …</p>',
        '<p class="pr-hilfe" style="margin:0"><b>Danach:</b> Alle üben den Kommentar zu zweit. Eine Person atmet, die andere Person spricht.</p>', "1fr 1fr"), "ge-dicht sw-gross"),

    folie("Sicherung", kopfzeile("Sicherung", 4, "alle, ins Heft"), "So kommt die Luft in die Lunge", FRAGE + '<div data-ablegen>' + auftrag(6, "<b>Ergänzt</b> den Merksatz. Zwei Wörter passen nicht.", "●●○ E") +
          '<p class="lp-satz mi-satz">Beim Einatmen zieht sich das %s zusammen und geht nach %s. Im Brustkorb ist mehr %s. Die Lunge wird %s. Darum strömt %s hinein.</p>' % tuple(ziel(w, "Lücke %d" % (i + 1)) for i, w in enumerate(("Zwerchfell", "unten", "Platz", "größer", "Luft"))) +
          '<div class="ub-vorrat">' + "".join(karte(w) for w in ("größer", "Herz", "Luft", "unten", "Zwerchfell", "kleiner", "Platz")) + '</div>' + knoepfe(True) + '</div>', "ge-dicht"),

    folie("Transfer", kopfzeile("Transfer", 4, "zu viert"), "Was passiert bei einem Loch?", FRAGE + zwei(
          '<p class="pr-impuls" style="margin:0 0 20px;font-size:29px">Bei einem Unfall bekommt der Brustkorb ein Loch. Die verletzte Person bekommt sehr schlecht Luft.</p>' +
          auftrag(7, "<b>Prüft</b> es mit eurem Gerät: Löst das Klebeband an einer Stelle. Zieht wieder an der Ballonhaut. <b>Erklärt</b>, was ihr seht.", "●●○ F") + schreib("Unsere Erklärung", "Der Ballon füllt sich nicht, weil …", 100) +
          '<p class="pr-hilfe" style="margin-bottom:0"><b>Wichtig:</b> Bei so einem Unfall sofort 112 rufen.</p>', R.flasche(False), "minmax(0,1fr) 460px"), "ge-dicht sw-gross"),

    folie("Reflexion", kopfzeile("Reflexion", 1, "allein, dann zu zweit"), "Modell und Mensch", FRAGE +
          auftrag("→", "<b>Vervollständige</b> beide Sätze. Lies sie einer anderen Person vor.", "●●○ F") +
          schreib("Satz 1", "Unser Gerät zeigt gut, dass …", 110) + '<div style="height:18px"></div>' + schreib("Satz 2", "Unser Gerät zeigt nicht, dass …", 110), "ge-dicht sw-gross"),
]

SPIEL = {"titel": "Die Atmung", "geprueft": False, "paare": [
    ["Lunge", "Organ im Brustkorb, das sich beim Einatmen mit Luft füllt", "Lun-ge"],
    ["Zwerchfell", "Flacher Muskel unter der Lunge", "Zwerch-fell"],
    ["Brustkorb", "Raum aus Rippen, in dem Lunge und Herz liegen", "Brust-korb"],
    ["Luftröhre", "Rohr, durch das die Luft in die Lunge kommt", "Luft-röh-re"],
    ["einatmen", "Die Lunge wird größer und Luft strömt hinein.", "ein-at-men"],
    ["ausatmen", "Die Lunge wird kleiner und Luft strömt hinaus.", "aus-at-men"],
    ["Rippen", "Knochen am Brustkorb, du kannst sie mit der Hand fühlen.", "Rip-pen"],
    ["Modell", "Nachbau, hier eine Flasche mit Ballons für die Atmung", "Mo-dell"]]}

if __name__ == "__main__":
    R.zeige("luft-ohne-pumpe", "Luft ohne Pumpe (Bio 7)", "Präsentation Biologie Klasse 7: Wie kommt die Luft in die Lunge? Mit einem echten MRT-Film und einem Gerät zum Tüfteln.", FOLIEN, SPIEL, STIL)
