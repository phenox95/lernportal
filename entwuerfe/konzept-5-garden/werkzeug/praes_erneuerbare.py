#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 9, Ressourcen, Stunde 1 „Erneuerbare Energien“ (Doppelstunde).
Inhalt, Aufgaben, Zahlen und Modell kommen aus der echten Präsentation
(geografie/klasse-9/ressourcen/erneuerbare-energien/praesentation/). Neu: Fotos von Wikimedia Commons
(Nachweis in werkzeug/energie-bilder.json), Pumpspeicher als Schnitt zum Aufbauen, Leitfrage aus dem Fragenfeld.

    python3 entwuerfe/konzept-5-garden/werkzeug/praes_erneuerbare.py
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bauen import e, PORTAL  # noqa: E402
from praes_teile import kopfzeile, auftrag, wort, Bilder, seite  # noqa: E402

PFAD = "geografie/klasse-9/ressourcen/erneuerbare-energien/"
B = Bilder("bilder/energie", os.path.join(os.path.dirname(os.path.abspath(__file__)), "energie-bilder.json"))
FILM = "https://www.planet-schule.de/schwerpunkt/total-phaenomenal-energie/windenergie-und-wasserkraft-unterricht-100.html"
QUIZ = PORTAL + PFAD + "quiz/"

# ---------------------------------------------------------------- Modell „Ein Tag im Stromnetz“ (wie im Portal)
V = [45, 43, 42, 42, 43, 46, 52, 58, 62, 64, 65, 66, 66, 65, 64, 63, 64, 67, 70, 69, 65, 58, 52, 48, 45]


def sonne(h):
    return 55 * math.sin(math.pi * (h - 6) / 14) if 6 < h < 20 else 0


def wind(h):
    return 22 + 4 * math.sin(2 * math.pi * h / 24)


def verb(h):
    i = int(h)
    return V[24] if i >= 24 else V[i] + (V[i + 1] - V[i]) * (h - i)


def X(h):
    return 50 + h * 22.5


def Y(gw):
    return 262 - gw * 3.2


hs = [k / 4 for k in range(97)]
wind_fl = "M50 262 " + " ".join("L%.1f %.1f" % (X(h), Y(wind(h))) for h in hs) + " L590 262Z"
sonne_fl = ("M%.1f %.1f " % (X(0), Y(wind(0))) + " ".join("L%.1f %.1f" % (X(h), Y(wind(h) + sonne(h))) for h in hs)
            + " " + " ".join("L%.1f %.1f" % (X(h), Y(wind(h))) for h in reversed(hs)) + "Z")
verb_l = "M" + " L".join("%.1f %.1f" % (X(h), Y(verb(h))) for h in hs)
gitter = "".join('<line x1="50" y1="%.0f" x2="590" y2="%.0f" class="nz-gitter"/><text x="42" y="%.0f" class="nz-achse" text-anchor="end">%d</text>' % (Y(g), Y(g), Y(g) + 7, g) for g in (0, 20, 40, 60))
uhr = "".join('<text x="%.0f" y="290" class="nz-achse" text-anchor="middle">%d Uhr</text>' % (X(h), h) for h in (0, 6, 12, 18, 24))
NETZ_SVG = ('<svg class="nz-chart" viewBox="0 0 640 300" role="img" aria-label="Modell eines sonnigen, windigen Frühlingstags: Fläche für Strom aus Wind, darauf Strom aus Sonne, und eine Linie für den Verbrauch über 24 Stunden.">'
            + gitter + uhr + '<text x="8" y="40" class="nz-achse">GW</text>'
            '<path class="nz-wind" d="%s"/><path class="nz-sonne" d="%s"/><path class="nz-verb" d="%s"/>'
            '<line id="nz-cur" class="nz-cur" x1="320" y1="50" x2="320" y2="262"/></svg>') % (wind_fl, sonne_fl, verb_l)

# ---------------------------------------------------------------- Pumpspeicher als Schnitt (eigene Zeichnung)
PFEIL_HOCH = "".join('<path class="ps-pfeil-hoch" d="M%d %d l-12 16 h8 v20 h8 v-20 h8z"/>' % (x, y) for x, y in ((200, 137), (300, 204), (400, 270)))
PFEIL_RUNTER = "".join('<path class="ps-pfeil-runter" d="M%d %d l-12 -16 h8 v-20 h8 v20 h8z"/>' % (x, y) for x, y in ((250, 210), (350, 276), (450, 343)))
PUMP = ('<svg class="ps-schnitt" viewBox="0 0 720 430" role="img" aria-label="Eigene Zeichnung: Schnitt durch ein Pumpspeicherwerk. Oben auf dem Berg liegt das Oberbecken, unten im Tal das Unterbecken. Ein Rohr verbindet beide mit dem Maschinenhaus. Schritt für Schritt kommen Fotos, Pumpen und Strom erzeugen dazu.">'
        '<path class="ps-berg" d="M0 430 L0 128 L170 120 L520 352 L720 356 L720 430Z"/>'
        '<path class="ps-wasser" d="M20 126 Q22 104 30 104 L150 104 Q158 104 160 126Z"/>'
        '<path class="ps-rohr" d="M150 124 L470 336"/>'
        '<rect class="ps-haus" x="452" y="318" width="64" height="40"/>'
        '<text class="ps-text" x="484" y="390" text-anchor="middle">Pumpe und Turbine</text>'
        '<g class="pr-s pr-s1" data-s="1"><text class="ps-text ps-gross" x="20" y="90">Oberbecken</text>'
        + '<image href="%s" x="232" y="6" width="200" height="150" preserveAspectRatio="xMidYMid slice"/><rect class="ps-rahmen" x="232" y="6" width="200" height="150"/></g>' % B.src("pumpspeicher-oben") +
        '<g class="pr-s pr-s2" data-s="2"><path class="ps-wasser" d="M560 356 Q562 334 572 334 L700 334 Q710 334 712 356Z"/><text class="ps-text ps-gross" x="570" y="322">Unterbecken</text>'
        '<image href="%s" x="500" y="6" width="210" height="140" preserveAspectRatio="xMidYMid slice"/><rect class="ps-rahmen" x="500" y="6" width="210" height="140"/></g>' % B.src("pumpspeicher-unten") +
        '<g class="pr-s pr-s3" data-s="3">' + PFEIL_HOCH + '<text class="ps-text ps-hoch" x="470" y="215">zu viel Strom: pumpen</text></g>'
        '<g class="pr-s pr-s4" data-s="4">' + PFEIL_RUNTER + '<text class="ps-text ps-runter" x="470" y="250">zu wenig Strom:</text><text class="ps-text ps-runter" x="470" y="276">Turbine dreht</text></g>'
        '</svg>')

SCHRITTE = [("Wo wird das Wasser gespeichert?", "Oberbecken", "Ein großer See oben auf dem Berg. Foto oben links: Hornbergbecken bei Wehr."),
            ("Wohin fließt das Wasser?", "Unterbecken", "Ein See unten im Tal. Foto oben rechts: Niederwartha bei Dresden."),
            ("Was passiert, wenn viel Wind weht?", "Zu viel Strom", "Die Pumpe drückt Wasser nach oben. Der Strom ist jetzt als Wasser oben gespeichert."),
            ("Was passiert am Abend ohne Sonne?", "Zu wenig Strom", "Das Wasser fließt nach unten und dreht die Turbine. Sie erzeugt Strom. In Wehr: 600 m Höhenunterschied, über 100 Wechsel pro Tag.")]
schritte = "".join('<li class="pr-schritt" data-s="%d"><p class="pr-frage">%s</p><p class="pr-antwort"><b>%s:</b> %s</p></li>' % (i + 1, e(f), e(t), e(a)) for i, (f, t, a) in enumerate(SCHRITTE))

# ---------------------------------------------------------------- Zuordnen und Sicherung
AUSSAGEN = [("Gleichmäßig, mit Pumpspeichern speicherbar", "wasser"), ("Bei Flaute steht er still", "wind"),
            ("Viel Strom im Sommer, auch auf Dächern", "sonne"), ("Staudämme greifen in Natur und Dörfer ein", "wasser"),
            ("Nachts und im Winter wenig Strom", "sonne"), ("Viel Strom im Winter und auf See", "wind")]
ZIELE = [("wind", "Wind", "wind-land", "Windräder auf einem Feld"), ("sonne", "Sonne", "sonne-dach", "Solarmodule auf Dächern einer Stadt"),
         ("wasser", "Wasser", "wasser-lauf", "Wasserkraftwerk an einem Fluss")]
zo_karten = "".join('<button type="button" class="pr-zo-karte" data-ziel="%s" aria-pressed="false">%s</button>' % (z, e(t)) for t, z in [AUSSAGEN[i] for i in (1, 0, 4, 5, 3, 2)])
zo_ziele = "".join('<div class="pr-zo-ziel" data-name="%s"><button type="button" class="pr-zo-kopf">%s<span>%s</span></button><ul class="pr-zo-liste" aria-live="polite"></ul></div>'
                   % (k, B.img(b, alt), e(n)) for k, n, b, alt in ZIELE)

TABELLE = [("Wind", ("Viel Strom, besonders im Winter und auf See", "Bei Flaute steht er still", "Speicher und Stromnetz")),
           ("Sonne", ("Viel Strom im Sommer, auch auf Dächern", "Nachts und im Winter wenig", "Speicher und Stromnetz")),
           ("Wasser", ("Gleichmäßig, mit Pumpspeichern speicherbar", "Staudämme greifen in Natur und Dörfer ein", "Genau abwägen"))]
tabelle = ('<table class="pr-tabelle"><thead><tr><th></th>' + "".join('<th scope="col">%s</th>' % n for n, _ in TABELLE) + '</tr></thead><tbody>'
           + "".join('<tr><th scope="row">%s</th>%s</tr>' % (z, "".join('<td><button type="button" class="pr-deck" data-aufdecken aria-expanded="false"><span>%s</span></button></td>' % e(w[i]) for _, w in TABELLE))
                     for i, z in enumerate(("Stärke", "Schwäche", "Was hilft"))) + '</tbody></table>')


def luecke(w):
    return '<button type="button" class="pr-luecke" data-aufdecken aria-expanded="false"><span>%s</span></button>' % e(w)


QUELLEN = [("sonne-dach", "Sonne", "Strom und Wärme", "Solarmodule auf den Dächern einer Stadt"),
           ("wind-land", "Wind", "Strom, an Land und im Meer", "Windräder auf einem Getreidefeld"),
           ("wasser-lauf", "Wasser", "Strom, oft gleichmäßig", "Ein Wasserkraftwerk staut einen breiten Fluss"),
           ("biogas", "Biomasse", "Wärme und Strom aus Holz und Biogas", "Biogasanlage mit runden grünen Dächern neben einem Maisfeld"),
           ("erdwaerme", "Erdwärme", "Wärme aus dem Erdinneren", "Flaches Gebäude eines Geothermie-Kraftwerks")]
quellen = "".join('<li class="pr-quelle">%s<button type="button" class="pr-quelle-text" data-aufdecken aria-expanded="false"><b>%s</b><span>%s</span></button></li>'
                  % (B.img(b, alt), e(n), e(w)) for b, n, w, alt in QUELLEN)
quellen_nachweis = "Fotos von links: " + "; ".join(B.nachweis(b, kurz=True) for b, _, _, _ in QUELLEN) + ". Alle über Wikimedia Commons."

FILM_ANLAGEN = [("wind-see", "Offshore-Windpark", "Windpark Amrumbank West in der Nordsee"),
                ("wasser-lauf", "Laufwasserkraftwerk", "Wasserkraftwerk am Inn"),
                ("pumpspeicher-oben", "Pumpspeicherkraftwerk", "Oberbecken eines Pumpspeicherwerks"),
                ("belo-monte", "Belo Monte (Brasilien)", "Staudamm Belo Monte am Fluss Xingu")]
film_zeilen = "".join('<tr><th scope="row">%s<span>%s</span></th><td></td><td></td></tr>' % (B.img(b, alt), e(n)) for b, n, alt in FILM_ANLAGEN)
film_nachweis = "Fotos von oben: " + "; ".join(B.nachweis(b, kurz=True) for b, _, _ in FILM_ANLAGEN) + ". Alle über Wikimedia Commons."

SELBST = ["Ich kann <b>beschreiben</b>, wie ein Pumpspeicherkraftwerk arbeitet.",
          "Ich kann <b>erklären</b>, warum Wind und Sonne Speicher brauchen.",
          "Ich kann <b>beurteilen</b>, ob Wasserkraft immer sauber ist."]

FOLIEN = [
    '<section class="pr-folie pr-titelfolie pr-titel-bild" aria-label="Titel"><div><p class="pr-phase"><span>Geografie, Klasse 9, Ressourcen, Stunde 1</span></p><h1>Erneuerbare Energien</h1>'
    '<p class="pr-lead">Strom aus Wind, Sonne und Wasser. Doppelstunde.</p></div>'
    + B.figur("wind-land", "Drei Windräder hinter einem reifen Getreidefeld.", "", "pr-titel-foto") + '</section>',

    '<section class="pr-folie" aria-label="Do Now">' + kopfzeile("Do Now", 3, "allein, still, ins Heft") +
    '<h2>Erinnerst du dich?</h2>'
    + auftrag(1, "<b>Erkläre</b> in einem Satz: Warum steigt Deutschland aus der Kohle aus?")
    + auftrag(2, "<b>Entscheide</b> und <b>begründe</b>: Beim Verbrennen von Kohle entsteht CO₂. Richtig oder falsch?")
    + wort(["Koh-le-aus-stieg", "CO₂", "Treib-haus-gas", "Kli-ma-wan-del"]) +
    '<p class="pr-tipp">Du darfst dir die Aufgaben vorlesen lassen.</p>'
    '<details class="pr-loesung"><summary>Abgleich zeigen</summary><p>1: Kohle verursacht viel CO₂. CO₂ ist ein Treibhausgas und heizt das Klima auf. '
    '2: Richtig. Beim Verbrennen von Kohle entsteht CO₂.</p></details></section>',

    '<section class="pr-folie pr-impuls" aria-label="Impuls" data-film>' + kopfzeile("Impuls", 4, "alle, erst schätzen") +
    '<h2>Wie viel Prozent?</h2><div class="pr-schaetz-raster" data-schaetzen><div>'
    + auftrag(1, "<b>Schätze</b>: Wie viel Prozent unseres Stroms kamen 2025 aus Wind, Sonne, Wasser und Biomasse?") +
    '<div class="pr-stimmen">' + "".join('<button type="button" class="pr-stimme"><b>0</b><span>%s</span></button>' % t for t in ("unter 25 %", "25 bis 50 %", "50 bis 75 %", "über 75 %")) + '</div>'
    '<p class="pr-tipp">Tippt eure Schätzung an. Jede Stimme zählt.</p>'
    '<button type="button" class="knopf voll" data-aufloesen>Auflösen</button></div>'
    '<div class="pr-aufloesung"><p class="pr-riesig"><b data-zaehler data-bis="56">56</b> %</p><p class="pr-balken-gross"><i><b style="width:56%"></b></i></p>'
    '<p>Anteil erneuerbarer Energien am Stromverbrauch in Deutschland, 2025.</p><p class="pr-tipp">Quelle: BDEW und ZSW, Dezember 2025.</p></div></div></section>',

    '<section class="pr-folie" aria-label="Fragen entwickeln">' + kopfzeile("Fragen", 4, "alle") +
    '<h2>Welche Fragen stellen sich euch?</h2>'
    '<div class="pr-fragenfeld" data-fragenfeld><p class="pr-impulsfrage" data-impulse="Was überrascht euch?|Was wollt ihr herausfinden?|Warum nicht 100 Prozent?|Welche Frage stellt sich euch?">Was überrascht euch?</p>'
    '<button type="button" class="knopf" data-impuls-weiter>Nächster Impuls</button>'
    '<form class="pr-frage-neu" data-frage-form><label for="pr-frage-ein" class="vh">Frage eintippen</label><input id="pr-frage-ein" type="text" autocomplete="off" placeholder="Frage eintippen"><button type="submit" class="knopf voll">Dazu</button></form>'
    '<ol class="pr-fragen" data-fragen></ol><p class="pr-tipp">Fragestarter: Wie …? Warum …? Was passiert, wenn …? Tippe eine Frage an. Sie wird eure Frage für heute.</p></div></section>',

    '<section class="pr-folie" aria-label="Fünf Quellen">' + kopfzeile("Erarbeitung", 6, "alle") +
    '<h2>Fünf Quellen, die sich erneuern</h2><ul class="pr-quellen">' + quellen + '</ul>'
    '<p class="pr-merk"><b>Erneuerbar</b> heißt: Die Quelle wird beim Nutzen nicht aufgebraucht.</p>'
    + auftrag(1, "<b>Nenne</b> ein Beispiel, das du in Berlin schon gesehen hast.", klein=True) +
    '<p class="pr-nachweis">' + e(quellen_nachweis) + '</p></section>',

    '<section class="pr-folie" aria-label="Film mit Sehauftrag">' + kopfzeile("Film", 18, "allein: 3 Min. lesen, 15 Min. Film") +
    '<h2>Windenergie und Wasserkraft</h2><div class="pr-film-raster"><table class="pr-sehtabelle"><thead><tr><th scope="col">Anlage</th><th scope="col">Vorteil</th><th scope="col">Problem</th></tr></thead><tbody>'
    + film_zeilen + '</tbody></table><div>'
    + auftrag(1, "<b>Notiere</b> zu jeder Anlage einen Vorteil und ein Problem. Stichwörter reichen.", klein=True)
    + wort(["Off-shore", "Tur-bi-ne", "Pump-spei-cher", "Stau-see", "Flau-te"]) +
    '<p><a class="knopf voll" href="%s" target="_blank" rel="noopener">Film bei planet schule öffnen</a></p>'
    '<p class="pr-tipp">planet schule (SWR), 14:55 Min. Das Filmskript liegt zum Mitlesen bereit.</p></div></div>'
    '<p class="pr-nachweis pr-nachweis-links">%s</p></section>' % (FILM, e(film_nachweis)),

    '<section class="pr-folie" aria-label="Auswertung zum Film">' + kopfzeile("Auswertung", 8, "zu zweit, dann alle") +
    '<h2>Auswertung zum Film</h2><p class="pr-lead pr-klein-lead"><b>Vergleiche</b> zuerst deine Notizen mit deinem Partner oder deiner Partnerin.</p>'
    '<div class="pr-niveaus"><div><p class="pr-niv-kopf">●○○</p>'
    + auftrag(1, "<b>Ergänze</b>: Pumpspeicher werden gebraucht, weil Wind und Sonne nicht immer ______ liefern.", klein=True) +
    '</div><div><p class="pr-niv-kopf">●●○</p>'
    + auftrag(1, "<b>Erkläre</b>, warum Windräder und Solaranlagen Speicher brauchen.", klein=True)
    + auftrag(2, "<b>Beurteile</b>: Ist Wasserkraft immer „sauber“?", klein=True) +
    '</div><div class="pr-niv-bild"><p class="pr-niv-kopf">●●●</p>'
    + auftrag(1, "<b>Beurteile</b>, ob Brasilien statt Wasserkraft lieber Wind und Sonne ausbauen sollte. <b>Begründe</b> mit zwei Beispielen aus dem Film.", klein=True)
    + B.figur("belo-monte", "Großer Staudamm mit Kraftwerk am Fluss Xingu, davor eine Baustelle.", "Staudamm Belo Monte am Xingu.") + '</div></div></section>',

    '<section class="pr-folie pr-aufbau" aria-label="Pumpspeicher: die Batterie aus Wasser" data-aufbau data-stand="0">' + kopfzeile("Sicherung", 4, "alle, am Board") +
    '<h2>Die Batterie aus Wasser</h2><div class="pr-aufbau-raster ps-raster">' + PUMP + '<ol class="pr-schritte">' + schritte + '</ol></div>'
    '<p class="pr-nachweis">Zeichnung: eigene Darstellung. Fotos: ' + e(B.nachweis("pumpspeicher-oben", True)) + " (Hornbergbecken); " + e(B.nachweis("pumpspeicher-unten", True)) + ' (Niederwartha). Wikimedia Commons. Zahlen: planet schule.</p></section>',

    '<section class="pr-folie" aria-label="Ein Tag im Stromnetz" data-netz>' + kopfzeile("Modell", 6, "erst vermuten, dann am Board") +
    '<h2>Ein Tag im Stromnetz</h2>'
    + auftrag(1, "<b>Vermute</b>: Wann muss das Pumpspeicherwerk Strom liefern?", klein=True) +
    '<div class="nz-wahl" role="group" aria-label="Vermutung">' + "".join('<button type="button" aria-pressed="false">%s</button>' % t for t in ("morgens", "mittags", "abends", "nachts")) +
    '<span class="nz-status" aria-live="polite">Erst vermuten, dann prüfen.</span></div>'
    '<div class="nz-pruefen"><div class="nz-raster"><div>' + NETZ_SVG +
    '<p class="nz-legende"><span class="nz-l-wind"></span>Wind <span class="nz-l-sonne"></span>Sonne <span class="nz-l-verb"></span>Verbrauch</p></div>'
    '<div><label class="nz-uhr" for="nz-h">Uhrzeit <output id="nz-ho">12:00 Uhr</output></label><input type="range" id="nz-h" min="0" max="24" step="0.5" value="12">'
    '<p><button type="button" class="knopf" id="nz-play">Tag abspielen</button></p>'
    '<div class="nz-mitte"><p class="nz-wert" id="nz-wert" aria-live="polite"></p><svg class="nz-becken" viewBox="0 0 160 130" role="img" aria-label="Oberbecken mit Füllstand"><rect x="20" y="10" width="120" height="100" class="nz-becken-r"/><rect id="nz-wasser" x="22" y="60" width="116" height="48" class="nz-becken-w"/><text x="80" y="126" text-anchor="middle">Oberbecken</text></svg></div>'
    '<p class="nz-pumpe" id="nz-pumpe"></p></div></div>'
    + auftrag(2, "<b>Erkläre</b> mit dem Modell, warum Wind und Sonne Speicher brauchen.", klein=True) +
    '<p class="pr-nachweis">Modell: sonniger, windiger Frühlingstag in Deutschland. Gerundete Beispielwerte, kein Messwert.</p></div></section>',

    '<section class="pr-folie pr-dunkel" aria-label="Quiz">' + kopfzeile("Üben", 14, "in Teams") +
    '<h2>Quiz</h2><div class="pr-quiz-raster"><div>'
    + auftrag(1, "<b>Spiele</b> das Quiz in Teams. Erst besprechen, dann antworten.") +
    '<p class="pr-lead"><b>Joker:</b> Jedes Team darf einmal 50:50 nutzen.</p><p class="pr-lead"><b>Rätsel:</b> Je weniger Hinweise ihr braucht, desto mehr Punkte gibt es.</p>'
    '<p><a class="knopf voll" href="%s" target="_blank" rel="noopener">Quiz öffnen</a></p></div>'
    '<div class="pr-qr" data-qr="%s" role="img" aria-label="QR-Code zum Quiz"></div></div></section>' % (QUIZ, QUIZ),

    '<section class="pr-folie" aria-label="Zuordnen" data-zuordnen>' + kopfzeile("Üben", 4, "zu zweit") +
    '<h2>Welche Energiequelle passt?</h2>'
    + auftrag(1, "<b>Ordne</b> jede Aussage einer Energiequelle zu. Tippe erst die Aussage an, dann die Quelle.", klein=True) +
    '<div class="pr-zo-karten">' + zo_karten + '</div><div class="pr-zo-ziele">' + zo_ziele + '</div>'
    '<p class="pr-zo-knoepfe"><button type="button" class="knopf" data-zo-pruefen>Prüfen</button><span class="pr-zo-stand" aria-live="polite"></span></p></section>',

    '<section class="pr-folie" aria-label="Sicherung">' + kopfzeile("Sicherung", 6, "alle, dann allein ins Heft") +
    '<h2>Das nehmen wir mit</h2>' + tabelle +
    '<p class="pr-merk pr-merk-luecken"><b>Ergänze</b>: Wind und Sonne ' + luecke("schwanken") + '. Darum brauchen wir ' + luecke("Speicher") + ' und ein starkes ' + luecke("Stromnetz") + '.</p>'
    '<p class="pr-tipp">Tippe ein Feld an, dann erscheint die Lösung. Übertrage die Tabelle ins Heft.</p></section>',

    '<section class="pr-folie" aria-label="Strom ist nicht alles" data-film>' + kopfzeile("Transfer", 6, "allein, dann alle") +
    '<h2>Strom ist nicht alles</h2><div class="pr-vergleich">'
    '<div><p class="pr-riesig"><b data-zaehler data-bis="56">56</b> %</p><p class="pr-saeule"><i style="height:56%"></i></p><p><b>Strom</b> 2025</p></div>'
    '<div><p class="pr-riesig"><b data-zaehler data-bis="7">7</b> %</p><p class="pr-saeule"><i style="height:7%"></i></p><p><b>Verkehr</b> 2024</p></div>'
    '<div class="pr-vergleich-text">'
    + auftrag(1, "<b>Vermute</b>: Warum liegt der Verkehr so weit zurück?", klein=True)
    + auftrag(2, "<b>Formuliere</b> eine Frage zu Heizen, Verkehr oder Industrie. Wir klären sie nach den Ferien.", klein=True) +
    '<p class="pr-tipp">Blitzlicht: Eine Frage nehme ich mit in die Ferien.</p></div></div>'
    '<p class="pr-nachweis">Anteil erneuerbarer Energien in Prozent. Quellen: BDEW und ZSW 2025 (Strom), dpa 2025 (Verkehr, Daten 2024).</p></section>',

    '<section class="pr-folie" aria-label="Reflexion">' + kopfzeile("Reflexion", 3, "alle, dann allein") +
    '<h2>Zurück zu unserer Frage</h2><p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>'
    + auftrag(1, "<b>Beantworte</b> eure Frage mündlich in zwei Sätzen.") +
    '<div class="pr-selbst">' + "".join('<div class="pr-selbst-zeile"><p>%s</p><p class="pr-selbst-wahl" role="group" aria-label="Selbsteinschätzung">%s</p></div>'
                                        % (t, "".join('<button type="button" aria-pressed="false">%s</button>' % w for w in ("kann ich", "fast", "noch nicht"))) for t in SELBST) + '</div></section>',

    '<section class="pr-folie" aria-label="Zusatz: Was passt zu Berlin?">' + kopfzeile("Zusatz", 5, "allein, wenn Zeit bleibt") +
    '<h2>Was passt zu Berlin?</h2><div class="pr-bild-raster"><div>'
    + auftrag(1, "<b>Wähle</b> eine Energiequelle, die gut zu Berlin passt.", "F–G")
    + auftrag(2, "<b>Begründe</b> deine Wahl mit zwei Argumenten.", "F–G")
    + wort(["Sonne", "Wind", "Wasser", "Biomasse", "Erdwärme"]) +
    '<p class="pr-hilfe">Satzstarter: Ich wähle …, weil … Außerdem …</p></div>'
    + B.figur("sonne-dach", "Solarmodule auf den Dächern mehrerer Wohnhäuser in einer Stadt.", "Solarmodule auf Dächern in einer Stadt.") + '</div></section>',
]

seite("praesentation-erneuerbare-energien.html", "Präsentation: Erneuerbare Energien (Geo 9)",
      "Präsentation Geografie Klasse 9: Erneuerbare Energien, Speicher und Stromnetz. Entwurf im Garden-Stil.",
      FOLIEN, "stunde.html#g9-ressourcen-erneuerbare-energien", "garden-praes-erneuerbare", fach="geo", spiel_pfad="geografie/klasse-9/ressourcen/erneuerbare-energien/praesentation")
print("praesentation-erneuerbare-energien.html geschrieben, %d Folien, %d Minuten." % (len(FOLIEN), 3 + 4 + 4 + 6 + 18 + 8 + 4 + 6 + 14 + 4 + 6 + 6 + 3))
