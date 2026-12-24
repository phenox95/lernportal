#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, „Kniesehnenreflex und Reaktionszeit“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, selbst, titel, folie, loesung, qr, bild  # noqa: E402

STIL = """<style>
.pr-titel-foto img { object-position: 92% 50%; }
.rf-raster { display: grid; grid-template-columns: 480px minmax(0, 1fr); grid-gap: 48px; -webkit-align-items: center; align-items: center; }
.rf-raster img { display: block; width: 100%; height: auto; background: #fff; }
.rf-balken { margin: 0 0 22px; }
.rf-balken div { height: 46px; margin: 4px 0 14px; background: var(--color-accent); }
.rf-balken .kurz { width: 15%; background: #A8452E; }
.rf-balken span { font-size: 24px; }
.rf-balken b { font-size: 28px; }
</style>
"""
GOWERS = bild("bilder/kniesehnenreflex-gowers-1886.webp", 800, 737, "Zeichnung von 1886: Ein Mann sitzt mit übergeschlagenem Bein. Ein Arzt klopft unter seine Kniescheibe. Eine gepunktete Linie zeigt, wie der Unterschenkel nach vorn schnellt.")
VERLETZT = R.koerper('<path d="M404 548 L508 520 M404 584 L508 556" style="stroke:#C2331C;stroke-width:16;stroke-linecap:round"/>' + R.name(700, 330, "Verletzung", 510, 540, "middle", 58, ab=(690, 346)), box="60 0 800 1180",
                     alt="Umriss eines Menschen mit Nervensystem. Zwei rote Striche zeigen eine Verletzung des Rückenmarks in Höhe der Brust.")
TABELLE = [("Weg", "im Rückenmark umgeschaltet, ohne Gehirn", "bis ins Gehirn und zurück"), ("Dauer", "etwa 0,03 Sekunden", "etwa 0,2 Sekunden"), ("beeinflussbar?", "nein, immer gleich", "ja, durch Übung oder Ablenkung")]

FOLIEN = [
    titel(R.PHASE, "Reflex und Reaktion", "Themenfeld 3.6", R.FOTOS.figur("reflexhammer", "Ein Reflexhammer mit rotem, dreieckigem Kopf.", "Reflexhammer.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Die heiße Herdplatte",
          auftrag(1, "<b>Ordne</b> die Stationen beim Reflex an der heißen Herdplatte. Schreibe sie in der richtigen Reihenfolge ins Heft.") + wort(["Mus-kel", "Rü-cken-mark", "sen-so-ri-scher Nerv", "Sin-nes-zel-len in der Haut", "mo-to-ri-scher Nerv"]) + R.VORLESEN +
          loesung("Sinneszellen in der Haut → sensorischer Nerv → Rückenmark → motorischer Nerv → Muskel")),

    folie("Impuls", kopfzeile("Impuls", 3, "alle, erst still schauen"), "Beim Arzt",
          '<div class="rf-raster"><div>' + GOWERS + '</div><div><p class="pr-gross">Der Arzt klopft unter die Kniescheibe von Herrn K.</p><p class="pr-gross pr-sonne"><b>Das Bein zuckt nicht.</b></p><p class="pr-gross">Herr K. kann sein Bein aber ganz normal strecken.</p>'
          '<p class="pr-tipp">Die gepunktete Linie zeigt, was sonst passiert.</p></div></div><p class="pr-nachweis">Zeichnung: W. R. Gowers, Lehrbuch für Ärzte, 1886. Gemeinfrei, Wikimedia Commons.</p>', "pr-dunkel"),

    fragenfeld(2, ["Was überrascht euch?", "Was wollt ihr über Herrn K. herausfinden?"]),

    folie("Erarbeitung", kopfzeile("Erarbeitung", 15, "zu zweit"), "Der Weg des Signals beim Klopfen",
          '<p class="pr-unsere">Unsere Frage: <b data-leitfrage></b></p><div class="pr-qr-raster"><div>' + auftrag(1, "<b>Führt</b> den Kniesehnenreflex zu zweit durch.", "●○○") + auftrag(2, "<b>Ordne</b> die Stationen im Lernmodul (Aufgabe 1).", "●○○") +
          auftrag(3, "<b>Erkläre</b>, warum man das Bein kaum festhalten kann.", "●●○") + auftrag(4, "<b>Erkläre</b>, was bei Herrn K. gestört sein kann.", "●●●") + '</div>' + qr(R.ORDNER + "kniereflex/", "Lernmodul im Portal") + '</div>'),

    folie("Vergleich", kopfzeile("Vergleich", 8, "zu dritt, ins Heft"), "Zwei Zeiten",
          '<div class="rf-balken"><span>Linealfangen (Nr. 1): <b>etwa 0,2 Sekunden</b></span><div></div><span>Kniesehnenreflex: <b>etwa 0,03 Sekunden</b></span><div class="kurz"></div></div>' + auftrag(1, "<b>Berechne</b>, wie viel Mal schneller der Reflex ist.", "●○○") +
          auftrag(2, "<b>Erkläre</b> den Unterschied mit dem Weg des Signals.", "●●○") + auftrag(3, "<b>Beurteile</b>: „Beim Linealfangen entscheide ich, ob ich zugreife.“", "●●●") + '<p class="pr-hilfe">Beim Reflex wird das Signal im … umgeschaltet.</p>'),

    folie("Sicherung", kopfzeile("Sicherung", 5, "alle, ins Heft"), "Reflex und Reaktion",
          '<table class="pr-tab" style="font-size:27px"><thead><tr><th style="width:22%"></th><th>Reflex</th><th>Reaktion</th></tr></thead><tbody>' +
          "".join('<tr><td>%s</td><td><span class="pr-s" data-s="%d">%s</span></td><td><span class="pr-s" data-s="%d">%s</span></td></tr>' % (a, 2 * i + 1, b, 2 * i + 2, c) for i, (a, b, c) in enumerate(TABELLE)) + '</tbody></table>', "", "data-aufbau data-einfach"),

    folie("Reflexion", kopfzeile("Reflexion", 4, "allein, Zettel"), "Exit-Ticket",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "Frau M. ist das Rückenmark in Höhe der Brust verletzt. Sie kann ihre Beine nicht mehr bewegen. Beim Klopfen zuckt ihr Bein trotzdem. <b>Erkläre</b>, warum.", "●●○") +
          auftrag(2, "<b>Notiere</b>: Was könnte deine Reaktionszeit beim Linealfangen länger machen?", "●○○") + '</div><figure class="pr-foto" style="width:340px;margin-left:auto">' + VERLETZT + '<figcaption>%s, Verletzung ergänzt</figcaption></figure></div>' % R.FOTOS.nachweis("nervensystem").replace("Foto:", "Grafik:")),
]

R.zeige("reflex-stunde", "Reflex und Reaktion (Bio 9)", "Präsentation Biologie Klasse 9: Kniesehnenreflex und Reaktionszeit im Vergleich.", FOLIEN, stil=STIL)
