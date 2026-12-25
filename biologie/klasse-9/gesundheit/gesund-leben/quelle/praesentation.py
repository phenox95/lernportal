#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Gesund leben. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

STIL = """
.gl-foto img { height: 400px; object-fit: cover; }
.gl-tafel { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 18px; }
.gl-tafel .pr-schritt { list-style: none; }
.gl-tafel .ze-foto img { height: 190px; object-fit: cover; }
.gl-tafel .ze-foto p { font-size: 21px; }
.gl-text { margin: 0; padding: 0 12px 12px; background: var(--color-paper-2); font-size: 20px; line-height: 1.35; }
.gl-fazit { margin-top: 16px; padding: 12px 18px; background: #072311; font-size: 23px; line-height: 1.35; }
.gl-fazit p { margin: 0; color: #fff; }
"""


def spalte(nr, foto, alt, kopf, text):
    return '<div class="pr-schritt" data-s="%d">%s<p class="gl-text">%s</p></div>' % (nr, R.foto(foto, alt, kopf), text)


FOLIEN = [
    titel(R.PHASE, "Gesund leben", "Stunde 6", R.FOTOS.figur("gemuese", "Frisches Gemüse in einem Korb", "Frisches Gemüse.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Allergie", auftrag(1, "<b>Erkläre</b> in zwei bis drei Sätzen, warum das Immunsystem bei einer Allergie „überreagiert“.", "●●○ F") + '<p class="pr-hilfe"><b>Wortspeicher:</b> Al-ler-gen · Mast-zel-le · His-ta-min</p><p class="pr-tipp">Du arbeitest allein und leise. Du darfst dir die Aufgabe vorlesen lassen.</p>' +
          R.kurz("Bei einer Allergie hält das Immunsystem einen harmlosen Stoff für gefährlich. Beim zweiten Kontakt schüttet die Mastzelle Histamin aus. Das löst die Beschwerden aus, obwohl kein Erreger da ist.", "Beispiel zeigen"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Zwei Aussagen", '<div class="gs-zitate"><div>' + R.foto("taschentuecher", "Box mit Taschentüchern") + '<p class="gs-zitat"><small>Aussage A</small>„Ob ich krank werde, ist reiner Zufall. Ich kann nichts dagegen tun.“</p></div><div>' + R.foto("laufen", "Zwei Personen joggen im Winter, von hinten") + '<p class="gs-zitat"><small>Aussage B</small>„Ich lebe gesund. Mich erwischt keine Krankheit.“</p></div></div>' + R.nachweis("taschentuecher", "laufen"), "ge-dicht pr-dunkel"),

    fragenfeld(3, ["Was fällt euch auf?", "Was ist bei den beiden Aussagen anders?", "Was überrascht euch?", "Welche Frage stellt sich euch?"]),

    folie("M1 und M2", kopfzeile("Erarbeitung 1, M1 und M2", 12, "allein, dann zu zweit"), "Was schützt uns?", R.zwei(auftrag(1, "<b>Lies</b> M1 auf dem Arbeitsblatt. <b>Markiere</b> in jedem Absatz ein Schlüsselwort.", "●○○ E") + auftrag(2, "<b>Begründe</b> (A1), welche drei Maßnahmen aus M2 am wichtigsten sind, um sich vor Infektionen zu schützen.", "●●● F–G") + auftrag(3, "<b>Vergleiche</b> deine Auswahl mit deinem Partner oder deiner Partnerin (3 Min.).", "●●○ F") +
          '<p class="pr-hilfe">Du darfst dir M1 vorlesen lassen. <b>Hilfen:</b> Wortspeicher und Satzbausteine auf dem Blatt.</p>', '<div class="gl-foto">' + R.foto("haendewaschen", "Eine Person wäscht sich die Hände unter einem Wasserhahn, man sieht nur die Hände") + '</div>' + R.nachweis("haendewaschen"), "minmax(0,1fr) 440px"), "ge-dicht"),

    folie("Aussagen", kopfzeile("Erarbeitung 2", 10, "allein, dann zu zweit"), "Wer hat welchen Teil der Wahrheit?", auftrag(1, "<b>Beurteile</b> die Aussagen A und B (A2). <b>Nutze</b> die drei Kriterien. <b>Schließe</b> mit einem Satz ab.", "●●● G") + '<p class="pr-hilfe"><b>Kriterien:</b> Beeinflussbarkeit · Wirksamkeit · Grenzen</p><p class="pr-hilfe"><b>Aussage A:</b> „Ob ich krank werde, ist reiner Zufall. Ich kann nichts dagegen tun.“<br><b>Aussage B:</b> „Ich lebe gesund. Mich erwischt keine Krankheit.“</p>'
          '<p class="pr-tipp">Danach: 3 Minuten Abgleich zu zweit. Wer zuerst fertig ist, bearbeitet die Zusatzaufgabe.</p>', "ge-dicht"),

    folie("Tafelbild", kopfzeile("Sicherung", 7, "alle"), "Was können wir selbst tun?", auftrag(1, "<b>Vergleiche</b> deine Beurteilung mit dem Tafelbild. <b>Ergänze</b> sie im Heft.", "●●○ F") + '<div class="gl-tafel">' +
          spalte(1, "haendewaschen", "Hände unter einem Wasserhahn", "1 Verhalten: kann ich ändern", "Hände waschen, impfen, schlafen, bewegen, ausgewogen essen, nicht rauchen, Stress abbauen, zur Vorsorge gehen.") +
          spalte(2, "balkone", "Balkone an zwei Wohnhäusern in Kreuzberg", "2 Umwelt: nur teilweise", "Saubere Luft, Trinkwasser, Wohnung.") + spalte(3, "taschentuecher", "Box mit Taschentüchern", "3 Anlagen und Zufall: nicht", "Erbanlagen, Alter, Ansteckung trotz Vorsicht.") +
          '</div><div class="pr-schritt gl-fazit" data-s="4"><p><b>Fazit:</b> Gesund leben senkt das Risiko, schützt aber nicht vollständig. Aussage A und B sind nur teilweise richtig.</p></div>' + R.nachweis("haendewaschen", "balkone", "taschentuecher"), "ge-dicht", "data-aufbau data-einfach"),

    folie("Zurück zur Frage", kopfzeile("Reflexion", 4, "alle"), "Zurück zu unserer Frage", R.FRAGE + auftrag(1, "<b>Erkläre</b> mündlich: Gesund leben senkt das Risiko, weil … Es schützt aber nicht vollständig, weil …", "●●○ F") + auftrag(2, "<b>Nenne</b> auf einem Zettel eine Gewohnheit, die du ändern würdest, und <b>begründe</b> sie.", "●●○ E–F") + '<p class="pr-tipp">Hausaufgabe (freiwillig): Zusatzaufgabe auf dem Arbeitsblatt.</p>', "ge-dicht"),

    R.ich_kann(2, ["Ich kann <b>begründen</b>, welche Maßnahmen vor Infektionen schützen.", "Ich kann Aussagen zur Gesundheit mit Kriterien <b>beurteilen</b>.", "Ich kann <b>erklären</b>, warum gesund leben das Risiko senkt, aber nicht ganz schützt."]),
]

R.zeige("gesund-leben", "Gesund leben (Bio 9)", "Präsentation Biologie Klasse 9: Was wir selbst für unsere Gesundheit tun können und was nicht.", FOLIEN, STIL)
