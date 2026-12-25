#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 10, Rohstoff Baumwolle. Schreibt ../praesentation/index.html
Satellitenbilder des Aralsees: Landsat (USGS/NASA), tools/satellitenpaare.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, selbst, titel  # noqa: E402

STIL = """
.ba-kette { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 14px 16px; margin-bottom: 18px; }
.ba-kette img { display: block; width: 100%; height: 150px; object-fit: cover; }
.ba-kette p { margin: 0; padding: 6px 12px; background: var(--color-paper-2); font-size: 21px; font-weight: 700; }
.ba-kette .hier { outline: 6px solid #E8A317; }
.ba-kette .hier p { background: #E8A317; color: #072311; }
.ba-liter { margin: 0; font: 700 92px/1.1 Andika, sans-serif; color: var(--color-sonne); }
.ba-buch h3 { font-size: 26px; }
.ba-buch p { font-size: 21px; }
.ba-see .gl-zeilen { font-size: 21px; }
.gl-zeilen { padding: 14px 20px 14px 12px; background: var(--color-paper-2); line-height: 1.4; }
.gl-zeilen p { display: grid; grid-template-columns: 30px minmax(0, 1fr); max-width: none; margin: 0 0 6px; }
.gl-zeilen i { font-style: normal; font-size: 17px; color: var(--color-muted); }
html.lp-lesen-schmal .pr-folie .gl-zeilen p { grid-template-columns: 30px minmax(0, 1fr) !important; }
.ba-folge { margin: 0; padding: 0; list-style: none; }
.pr-folie[data-einfach] .ba-folge li { position: relative; max-width: none; margin: 0 0 22px; padding: 9px 16px; background: var(--color-paper-2); font-size: 21px; line-height: 1.3; }
.pr-folie .ba-folge li::before { display: none; }
.pr-folie .ba-folge li + li::after { content: "↓"; position: absolute; left: 24px; top: -26px; font-size: 22px; font-weight: 700; color: #1F6A19; }
html.lp-lesen .pr-folie[data-einfach] .ba-folge li { margin-bottom: 22px; }
.gb-felder .ub-ziel { min-height: 210px; }
"""
AS = "../../../../../assets/garden/bilder/vergleich/aralsee-"
SEE = R.schieber(bild(AS + "alt.webp", 1400, 1050, "Satellitenbild 1989: Ein großer blauer See füllt die Bildmitte, darin eine helle Insel."), bild(AS + "neu.webp", 1400, 1050, "Satellitenbild 2021: Fast der ganze See ist trocken und hell. Links ist noch ein schmaler Streifen Wasser."), "1989", "2021", "Regler: Aralsee 1989 und 2021 vergleichen")
LANDSAT = '<p class="pr-nachweis ge-fest" style="margin-top:0">Satellitenbilder: Landsat 5 und 8, USGS/NASA, gemeinfrei, eigene Zusammenstellung</p>'
SEETEXT = ("1960 war der Aralsee mit 68.000 km² der viertgrößte See der Erde.", "Ab 1960 leitete man Wasser aus den Zuflüssen in Kanäle.", "Damit bewässerte man vor allem Baumwollfelder in Usbekistan.", "Der See bekam weniger Wasser und schrumpfte. Heute ist nur etwa 12 % der Fläche übrig.", "Auf dem Seeboden liegt die neue Wüste Aralkum.", "Salzstaub weht in die Dörfer. Die Fischerei ist zusammengebrochen.")
FOLGE = (("Baumwollanbau wird stark ausgeweitet", "Usbekistan, ab 1960"), ("Kanäle leiten Flusswasser auf die Felder", "Amudarja, Syrdarja"), ("Weniger Wasser erreicht den See", ""), ("Der See schrumpft", "68.000 km², heute etwa 12 %"), ("Neue Wüste Aralkum entsteht", ""), ("Salzstaub, Fischerei weg", "Folgen für Menschen"))

FOLIEN = [
    titel(R.PHASE, "Rohstoff Baumwolle", "Station 1 unserer Jacke", R.FOTOS.figur("feld", "Reife, weiße Baumwolle aus der Nähe auf einem Feld", "Reife Baumwolle.", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:84px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Stimmt das?", auftrag(1, "<b>Entscheide</b> bei jeder Aussage zur Jacke der letzten Stunde: Stimmt sie oder nicht?", "●●○ D–E") + R.aussagen((
        ("Das Etikett nennt alle Länder der Produktionskette.", False, ""), ("In unserem Beispiel wird die Jacke in Bangladesch genäht.", True, ""), ("In unserem Beispiel wächst die Baumwolle in Indien.", True, ""), ("In unserem Beispiel wird der Stoff in Berlin gewebt.", False, ""))) + R.STILL, "ge-dicht"),

    folie("Rückblick", kopfzeile("Rückblick", 2, "alle"), "Wo stehen wir in der Kette?", '<div class="ba-kette ub-raster-2">' + "".join('<div%s>%s<p>%d %s</p></div>' % (' class="hier"' if not i else "", R.FOTOS.img(f, a), i + 1, n) for i, (n, f, a) in enumerate(R.STATIONEN)) + '</div>' +
          auftrag(1, "<b>Beschreibe</b>, was auf der Landkarte der Globalisierung noch fast leer war und was zu Station 1 passen könnte.", "●●○ E") + R.nachweis(*(s[1] for s in R.STATIONEN)), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Eine Jeans aus Baumwolle", R.zwei('<div class="gb-foto" style="width:300px;margin-left:30px">%s</div>' % R.FOTOS.img("jeans", "Eine getragene Jeans"),
          '<p class="ba-liter">20.000 Liter</p><p class="pr-gross" style="margin:0 0 18px;font-size:30px">Wasser, so heißt es, für die Baumwolle einer Jeans.</p><div class="ge-zwei" style="grid-template-columns:300px minmax(0,1fr);grid-gap:20px"><div class="gb-foto">%s</div><p style="margin:0;font-size:24px">Eine Badewanne fasst etwa 180 Liter.</p></div><div style="height:16px"></div>' % R.FOTOS.img("wanne", "Eine weiße Badewanne") +
          auftrag(1, "<b>Beschreibe</b>, was du siehst. Sammle Beobachtungen.", "●○○ D") + '<p class="pr-nachweis ge-fest">Nach Angaben aus dem Diercke-Buch (S. 98), umgerechnet.</p>' + R.nachweis("jeans", "wanne"), "370px minmax(0,1fr)"), "pr-dunkel ge-dicht"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Wie passt das zu Station 1 unserer Jacke?", "Welche Frage stellt sich euch?"]),

    folie("Buch", kopfzeile("Erarbeitung, Material im Buch", 6, "lesen, Stichworte auf dein Blatt"), "Diercke Seite 98 und 99", '<div class="ge-zwei ba-buch" style="grid-template-columns:repeat(2,minmax(0,1fr));margin-bottom:18px"><div class="ge-text"><h3>Seite 98</h3><p><b>M2</b> Anbaugebiete der Baumwolle (Karte)</p><p><b>M3</b> Fakten über Baumwolle (Text mit Stichpunkten)</p><p><b>Info</b> Gentechnisch veränderte Baumwolle</p></div>'
          '<div class="ge-text"><h3>Seite 99</h3><p><b>M6</b> Interview mit einem Experten: Probleme des Anbaus</p><p><b>M7</b> Die bedeutendsten Anbauländer (Tabelle)</p><p><b>M4, M5</b> Subventionen, Baumwollpreis (Zusatz)</p></div></div>' +
          auftrag(1, "<b>Lies</b> M3 auf Seite 98. <b>Notiere</b> pro Stichpunkt ein bis zwei Schlüsselwörter auf deinem Blatt.", "●●○ D–E") + auftrag(2, "<b>Lies</b> danach M6 auf Seite 99. <b>Notiere</b> drei Probleme des Baumwollanbaus auf deinem Blatt.", "●●○ E–F") + '<p class="pr-hilfe">Das Buch bleibt sauber: nichts markieren oder hineinschreiben. Du darfst dir die Texte von deiner Nachbarin oder deinem Nachbarn vorlesen lassen.</p>', "ge-dicht"),

    folie("Aralsee", kopfzeile("Erarbeitung, Zusatz", 2, "lesen"), "Der Aralsee (nicht im Buch)", R.zwei('<div class="gl-zeilen">%s</div><p class="pr-tipp">Schiebe den Regler: links 1989, rechts 2021.</p><p class="pr-nachweis ge-fest">Quellen: Lernhelfer; Breckle, Universität Hamburg; SRF; UNCCD. Vereinfacht, Zahlen gerundet. Das Buch erwähnt den Aralsee nur kurz in M6 (S. 99).</p>' % "".join("<p><i>%d</i><span>%s</span></p>" % (i + 1, z) for i, z in enumerate(SEETEXT)),
          SEE + LANDSAT, "minmax(0,1fr) 570px"), "ge-dicht ba-see"),

    folie("Aufträge", kopfzeile("Erarbeitung", 15, "zu zweit, Antworten auf eigenes Blatt"), "Station 1: Baumwolle anbauen", R.zwei(auftrag(1, "<b>Beschreibe</b> mit M2 und M7: Nenne die drei Anbauländer mit der größten Fläche.", "●○○ D") + auftrag(2, "<b>Erkläre</b> mit M3: Warum ist Baumwolle „sehr anspruchsvoll“? Nenne drei Bedingungen.", "●●○ E") + auftrag(3, "<b>Analysiere</b> M3: Rechne den Wasserbedarf einer Jeans aus und vergleiche mit Badewannen.", "●●○ E–F") +
          auftrag(4, "<b>Ordne</b> die Karten A bis F zur Wirkungskette Aralsee.", "●●○ E") + auftrag(5, "<b>Verknüpfe</b> M6 mit unserer Landkarte: Welche Probleme gehören zu „Folgen für Menschen und Umwelt“?", "●●● F–G") + auftrag(6, "<b>Beurteile</b>: „Baumwolle ist schlecht für die Umwelt.“ Nutze M3, M6 und den Aralsee.", "●●● G–H"),
          '<p class="pr-hilfe" style="margin-top:0"><b>So schreibst du</b><br>Eigenes Blatt: Name und Frage der Stunde oben. Nummeriere wie die Aufgaben. Zeichne bei Aufgabe 5 eine Tabelle mit 3 Spalten.</p><p class="pr-hilfe"><b>Wortspeicher</b><br>Be-wäs-se-rung · Re-gen-feld-bau · Wir-kungs-ket-te · Pes-ti-zid · A-ral-see</p><p class="pr-hilfe"><b>Satzbausteine</b><br>Weil … · Dadurch … · Deshalb … · Das hängt davon ab, ob … · Ich beurteile, dass …, weil …</p>', "minmax(0,1fr) 420px"), "ge-dicht"),

    folie("Wirkungskette", kopfzeile("Sicherung, Tafelbild", 4, "alle"), "So schrumpft der Aralsee", R.zwei('<ol class="ba-folge">' + "".join('<li class="pr-schritt" data-s="%d"><b>%d %s</b>%s</li>' % (i + 1, i + 1, a, " · " + b if b else "") for i, (a, b) in enumerate(FOLGE)) + '</ol>', SEE + LANDSAT, "minmax(0,1fr) 570px"), "ge-dicht", "data-aufbau data-einfach"),

    R.merksatz(3, "allein", "Für den Anbau von Baumwolle wird viel {Wasser} gebraucht. Wird dafür Flusswasser {abgezweigt}, kann ein See {schrumpfen}. Die Folgen tragen {Menschen} und {Umwelt}.", ("schrumpfen", "Menschen", "Salz", "abgezweigt", "Umwelt", "Wasser", "wachsen"), vorn=R.FRAGE).replace('data-ok="Menschen"', 'data-ok="Menschen|Umwelt"').replace('data-ok="Umwelt"', 'data-ok="Umwelt|Menschen"'),

    folie("Landkarte", kopfzeile("Reflexion, Landkarte", 3, "zu zweit, dann alle"), "Unsere Landkarte wächst", R.landkarte(1, "<b>Ordne</b> die neuen Karten den Feldern zu und <b>begründe</b>.", "●●● F", ("Baumwolle aus Indien", "Wasserbedarf des Anbaus", "Aralsee schrumpft", "Salzstaub in den Dörfern")), "ge-dicht"),

    folie("Ich kann", kopfzeile("Reflexion", 1, "allein"), "Was kann ich schon?", '<p class="pr-tipp" style="margin:0 0 14px">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' + selbst(("Ich kann <b>erklären</b>, warum der Wasserbedarf von Baumwolle verschieden ist.", "Ich kann eine <b>Wirkungskette</b> vom Baumwollanbau bis zu den Folgen für Menschen <b>ordnen</b>.")) + '<p class="pr-hilfe" style="margin-top:26px"><b>Nächste Stunde:</b> Station 4, die Näherei. Wir prüfen eure Vermutung zum Geld.</p>', "ge-dicht"),
]

R.zeige("rohstoff-baumwolle", "Rohstoff Baumwolle (Geo 10)", "Präsentation Geografie Klasse 10: Wasserbedarf der Baumwolle und die Folgen für den Aralsee.", FOLIEN, STIL)
