#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 10, Weltklimakonferenz COP31. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, selbst, titel  # noqa: E402
from praes_uebung import ziel  # noqa: E402

EBENEN = ("Politik", "Kultur", "Wirtschaft", "Verkehr")
BEISPIELE = (("Container-Schiff", "Verkehr"), ("UNO-Konferenz", "Politik"), ("Karneval", "Kultur"), ("Börse", "Wirtschaft"))
STIL = R.NEUN.ENTWURF + """.we-reihe { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 16px; margin: 10px 0 6px; }
.we-reihe p { margin: 0 0 6px; font-size: 24px; font-weight: 700; }
.we-reihe .ub-ziel { display: block; min-height: 66px; padding: 6px; }
.we-reihe .ub-karte { width: 100%; text-align: center; }
.we-tab td { height: 74px; }
.we-tab .pr-tab td:first-child { width: 70px; font-size: 26px; }
.we-tab td[contenteditable] { background: #fff; border-left: 8px solid var(--color-paper); }
.we-these { margin: 6px 0 18px; font: 600 42px/1.3 var(--font-display); color: var(--color-ink); }
.we-linie .ub-linie { height: 120px; margin: 8px 0 14px; }
.we-linie .ub-linie::before { top: 58px; }
.we-linie .ub-linie::after { top: 41px; }
.we-linie .ub-kreuz { top: 40px; }
.we-linie .ub-enden { font-size: 24px; }
.we-stand { min-height: 250px; font-size: 24px; line-height: 1.5; }
"""


def zeile(b):
    return '<tr><td><b>%s</b></td><td contenteditable="true" role="textbox" aria-label="Stimme %s: Was sagt oder fordert sie?"></td><td contenteditable="true" role="textbox" aria-label="Stimme %s: Interesse"></td></tr>' % (b, b, b)


FOLIEN = [
    titel(R.PHASE, "Welt\u00adklima\u00adkonferenz", "COP31 in Antalya", R.FOTOS9.figur("kemer", "Küste mit Leuchtturm, Felsen und Meer bei Kemer", "Küste bei Kemer, Region Antalya, Türkei.", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:80px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein"), "Welche Ebene passt?", '<div data-ablegen>' + auftrag(1, "<b>Ordne</b> jedes Beispiel einer Ebene der Globalisierung zu.", "●●○ E") + '<div class="we-reihe">' + "".join('<div><p>%s</p>%s</div>' % (b, ziel(k, "Ebene für " + b)) for b, k in BEISPIELE) +
          '</div><div class="ub-vorrat">' + "".join(R.karte(x) for x in EBENEN) + '</div>' + R.knoepfe(True) + '</div><p class="pr-tipp" style="margin-top:16px">Karte ziehen oder antippen, dann das Feld antippen. Du darfst dir die Aufgabe vorlesen lassen.</p>', "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 5, "alle, dann allein"), "COP31 in Antalya: zwei Entwürfe", R.NEUN.entwuerfe("den Ausstieg") + '<div style="height:18px"></div>' + auftrag(1, "<b>Vergleiche</b> die Entwürfe. Nenne zwei Unterschiede (Aufgabe 1).", "●●○ E–F") +
          '<p class="pr-tipp">Rot: Hier steht etwas zum Ausstieg aus Kohle, Öl und Gas.</p><p class="pr-nachweis ge-fest">Quellen: Reuters, 16.11.2026; ORF.at, 19.11.2026. Beide Texte sind Entwürfe, kein Beschluss. Blätter: Schema, eigene Zeichnung.</p>', "pr-dunkel ge-dicht"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Welche Frage stellt sich euch?"]),

    folie("M2 auswerten", kopfzeile("Erarbeitung", 12, "zu zweit"), "Wer will was, und warum?", auftrag(1, "<b>Lest</b> M2 zu zweit. Eine Person liest vor, die andere markiert Schlüsselwörter. (3 Min.)", "●●○ E") + auftrag(2, "<b>Erkläre</b> mit M2: Was sagt jede Stimme? Welches Interesse steckt dahinter? Aufgabe 2. (6 Min.)", "●●● F") +
          auftrag(3, "<b>Verknüpfe</b> M1 und M2: Stelle eine begründete Vermutung auf, warum der neue Entwurf kürzer ist. Aufgabe 3. (3 Min.)", "●●● F–G") + '<p class="pr-hilfe" style="font-size:24px"><b>Satzbausteine:</b> Wer … verkauft, will …, weil … · Wer … fordert, will …, weil … · Die Verhandlungsleitung will …, weil …</p>'),

    folie("Ergebnisse", kopfzeile("Sicherung", 6, "alle"), "Wir sammeln die Ergebnisse", '<div class="we-tab ub-voll"><table class="pr-tab"><thead><tr><th>Wer?</th><th>Was sagt oder fordert sie?</th><th>Welches Interesse steckt dahinter?</th></tr></thead><tbody>' + "".join(zeile(b) for b in "ABCD") +
          '</tbody></table></div><p class="pr-hilfe" style="margin-top:20px"><b>Aufgabe 3:</b> Welche Vermutungen habt ihr, warum der neue Entwurf kürzer ist?</p>', "ge-dicht"),

    folie("These", kopfzeile("Transfer, Urteil", 9, "allein, dann alle"), "Beurteile die These", '<p class="we-these">„Ein schwacher Beschluss ist besser als gar keiner.“</p><div class="we-linie" data-linie="these"><p class="ub-enden"><span>Ich stimme nicht zu</span><span>Ich stimme zu</span></p><div class="ub-linie"></div></div>' +
          auftrag(1, "<b>Beurteile</b> allein: Kreuze an und nenne ein Argument (Aufgabe 4a). (3 Min.)", "●●● G–H") + auftrag(2, "<b>Stellt</b> euch auf der Linie auf. <b>Begründet</b> abwechselnd von links und von rechts. (5 Min.)", "●●● G–H") + auftrag(3, "<b>Nenne</b> ein Gegenargument, das du ernst nehmen musst (Aufgabe 4b). (1 Min.)", "●●● G–H") +
          '<p class="pr-tipp">Jede begründete Position gilt. Auch Skepsis ist ein Argument.</p>', "ge-dicht"),

    R.merksatz(4, "allein", "Auf einer Klimakonferenz müssen {alle} Staaten zustimmen. Deshalb werden Beschlüsse oft {schwächer}, wenn Interessen sich {widersprechen}.", ("widersprechen", "die meisten", "schwächer", "alle", "strenger"),
               aufgabe="<b>Schreibe</b> zuerst deine Idee ins Heft. <b>Ergänze</b> dann den Merksatz. Zwei Karten passen nicht."),

    folie("Ich kann", kopfzeile("Reflexion", 2, "allein"), "Was kann ich schon?", '<p class="pr-tipp" style="margin:0 0 14px">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' + selbst(("Ich kann <b>erklären</b>, welche Interessen hinter den Stimmen in M2 stecken.", "Ich kann <b>erklären</b>, warum Beschlüsse auf Klimakonferenzen oft schwach ausfallen.", "Ich kann die These „Ein schwacher Beschluss ist besser als gar keiner“ <b>beurteilen</b>.")), "ge-dicht"),

    folie("Stand in Antalya", kopfzeile("Ausblick", 6, "alle, dann allein"), "Wie geht es in Antalya weiter?", '<div class="ub-schreib we-stand" contenteditable="true" role="textbox" aria-multiline="true" aria-label="Stand der COP31, zum Ändern antippen"><b>Stand:</b> Fr 20.11.2026, __:__ Uhr (eintragen)<br>Die Konferenz endet laut Plan am 20. November.<br><b>Letzter geprüfter Stand (19.11.):</b> gekürzter Entwurf mit 9 Seiten, fossile Brennstoffe nicht mehr erwähnt, noch kein Beschluss.<br><b>Quellen:</b> Reuters, ORF.at, Earth Negotiations Bulletin</div>'
          '<p class="pr-tipp" style="margin-bottom:20px">Der Text lässt sich antippen und ändern.</p>' + auftrag(1, "<b>Schreibe</b> ins Exit-Ticket: Eine Sache, die mich heute überrascht hat.", "●●○ E"), "ge-dicht"),
]

R.zeige("weltklimakonferenz-cop31", "Weltklimakonferenz COP31 (Geo 10)", "Präsentation Geografie Klasse 10: Zwei Entwürfe der COP31 vergleichen, Interessen erklären, eine These beurteilen.", FOLIEN, STIL)
