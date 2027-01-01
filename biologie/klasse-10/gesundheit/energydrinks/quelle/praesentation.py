#!/usr/bin/env python3
"""Präsentation „Energydrinks: Wie viel Koffein ist okay?“ (Bio 10) im Garden-Stil.

Schreibt ../praesentation/index.html (Portal, Werkzeuge aus assets/garden/).
Mit --entwurf ZIEL zusätzlich eine Fassung für entwuerfe/konzept-5-garden/ (Pfade dort relativ zum Entwurfsordner).

    python3 biologie/klasse-10/gesundheit/energydrinks/quelle/praesentation.py
"""
import html
import json
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
STUNDE = os.path.dirname(HIER)


def e(t):
    return html.escape(t, quote=True)


def kopfzeile(phase, minuten, form):
    return ('<p class="pr-phase"><span>%s</span><button type="button" class="pr-zeit" data-min="%d" aria-label="%d Minuten. Antippen startet die Uhr.">%d Min.</button><span class="pr-form">%s</span></p>'
            % (e(phase), minuten, minuten, minuten, e(form)))


def kopf_ohne_zeit(phase, form):
    return '<p class="pr-phase"><span>%s</span><span class="pr-form">%s</span></p>' % (e(phase), e(form))


def auftrag(nr, inhalt, niveau="", klein=False):
    n = ' <span class="pr-niveau">%s</span>' % niveau if niveau else ""
    return '<p class="pr-auftrag%s"><span class="pr-nr">%s</span><span>%s%s</span></p>' % (" pr-klein" if klein else "", nr, inhalt, n)


def wort(woerter):
    return '<p class="pr-wort">' + "".join('<span>%s</span>' % e(x) for x in woerter) + '</p>'


def luecke(w):
    return '<button type="button" class="pr-luecke" data-aufdecken aria-expanded="false"><span>%s</span></button>' % e(w)


# Drei Schätzfragen für die Tombola, eine Runde je Getränk. Werte: EFSA-Übersicht zu Koffein bzw. Herstellerangabe.
TOMBOLA_FRAGEN = [
    {"kurz": "Kaffee", "frage": "Wie viel Koffein steckt in einer Tasse Filterkaffee (200 ml)?", "antwort": 90, "max": 200,
     "zonen": [60, 40, 25, 15, 10, 5, 2, 0], "erkl": "Fast so viel wie eine Flasche fritz-kola (EFSA)."},
    {"kurz": "Cola", "frage": "Wie viel Koffein steckt in einer 330-ml-Dose Coca-Cola?", "antwort": 33, "max": 100,
     "zonen": [30, 20, 12, 8, 5, 2, 1, 0], "erkl": "Nur ein Fünftel einer Monster-Dose (Hersteller)."},
    {"kurz": "Schokolade", "frage": "Wie viel Koffein steckt in einer halben Tafel Zartbitterschokolade (50 g)?", "antwort": 25, "max": 100,
     "zonen": [30, 20, 12, 8, 5, 2, 1, 0], "erkl": "Auch Schokolade zählt zum Richtwert (EFSA)."},
]


def tombola():
    """Folie Tombola für die ganze Klasse, 3 Runden (je Frage ein Getränk) oder eine gewählte Frage.
    Wer mitmacht, schreibt die Schätzungen aufs Los und steht auf. Der grüne Bereich wird enger, wer draußen liegt, setzt sich.
    Bei Gleichstand zieht die Mini-Lostrommel (Animation). Keine Namen auf der Folie, nichts wird gespeichert."""
    reiter = "".join('<button type="button" class="ed-reiter" data-runde="%d" aria-pressed="%s">Frage %d: %s</button>'
                     % (i, "true" if i == 0 else "false", i + 1, e(f["kurz"])) for i, f in enumerate(TOMBOLA_FRAGEN))
    lose = "".join('<rect class="ed-zettel" x="%d" y="%d" width="22" height="14" transform="rotate(%d %d %d)"/>' % (x, y, r, x + 11, y + 7)
                   for x, y, r in ((34, 40, 20), (58, 52, -15), (44, 66, 40), (66, 34, -35), (30, 58, -60), (54, 72, 10), (72, 60, 65)))
    trommel_svg = ('<svg class="ed-tr-svg" viewBox="0 0 120 120" aria-hidden="true"><rect x="52" y="100" width="16" height="16" class="ed-tr-fuss"/>'
                   '<g class="ed-tr-rad"><circle cx="60" cy="60" r="46" class="ed-tr-kreis"/>' + lose +
                   '<line x1="60" y1="14" x2="60" y2="106" class="ed-tr-speiche"/><line x1="14" y1="60" x2="106" y2="60" class="ed-tr-speiche"/></g>'
                   '<circle cx="60" cy="60" r="6" class="ed-tr-achse"/></svg>')
    daten = json.dumps(TOMBOLA_FRAGEN, ensure_ascii=False)
    return ('<section class="pr-folie" aria-label="Tombola: Steh auf, wenn du nah dran bist" data-klasse>'
            + kopfzeile("Tombola", 4, "alle, freiwillig") +
            '<h2>Steh auf, wenn du nah dran bist!</h2>'
            '<p class="ed-reiter-zeile">' + reiter + '</p>'
            '<p class="ed-frage" data-frage></p>'
            '<p class="ed-schritt" data-schritt aria-live="polite"></p>'
            '<div class="ed-skala" aria-hidden="true"><span class="ed-band" data-band></span><span class="ed-linie"></span><span data-ticks></span>'
            '<span class="ed-mark" data-mark></span></div>'
            '<p class="ed-ansage" data-ansage aria-live="polite"></p>'
            '<p class="ed-knoepfe" data-knoepfe><button type="button" class="ed-knopf" data-enger>Los geht’s</button>'
            '<button type="button" class="ed-knopf-klein" data-weiter disabled>Bereich wieder weiter</button>'
            '<button type="button" class="ed-knopf ed-knopf-2" data-aufloesen>Auflösen</button>'
            '<button type="button" class="ed-knopf-klein" data-neu>Runde neu</button></p>'
            '<div class="ed-trommel" data-trommel hidden><div class="ed-tr-bild" data-tr-bild>' + trommel_svg + '</div><div class="ed-tr-rechts">'
            '<p><b>Gleichstand? Mini-Lostrommel.</b> Wer noch steht, zählt sich ab: 1, 2, 3 …</p>'
            '<p class="ed-trommel-zeile">Es stehen <button type="button" class="ed-knopf-klein" data-n="-1" aria-label="eins weniger">−</button>'
            '<b data-anzahl>4</b><button type="button" class="ed-knopf-klein" data-n="1" aria-label="eins mehr">+</button>, '
            'Preise: <button type="button" class="ed-knopf-klein" data-k="-1" aria-label="ein Preis weniger">−</button>'
            '<b data-preise>3</b><button type="button" class="ed-knopf-klein" data-k="1" aria-label="ein Preis mehr">+</button>'
            '<button type="button" class="ed-knopf" data-ziehen>Trommel drehen</button></p>'
            '<p class="ed-gezogen" data-gezogen aria-live="polite"></p></div></div>'
            '<p class="ed-regel" data-regel>Eine Runde: Die 3, die am nächsten dran sind, gewinnen. Mehr Zeit? Dann eine Runde je Getränk. Die Gewinner zeigen ihr Los. Getrunken wird zu Hause, nicht in der Schule.</p>'
            '<script type="application/json" data-fragen>' + daten + '</script></section>')

def folien(bild):
    """bild = Pfad zum Bild der drei Getränke (relativ zur Seite)."""
    TOMBOLA = tombola()
    BILD_ALT = "Drei Fotos nebeneinander: eine schwarze Dose Monster Energy mit grünem Krallen-Logo, eine braune Flasche Club-Mate mit gelbem Etikett und eine Flasche fritz-kola mit schwarzem Etikett."
    NACHWEIS = ("Fotos von links: Bxxiaolin, bearbeitet von Pittigrilli, CC BY-SA 4.0; Tetzemann, CC0; Leeturtle, CC BY-SA 4.0. "
                "Alle über Wikimedia Commons, zugeschnitten und zusammengesetzt (CC BY-SA 4.0). Die Dose links stammt aus China (330 ml).")

    def figur(cls, text=""):
        return ('<figure class="%s"><img src="%s" width="1200" height="800" alt="%s" decoding="async"><figcaption>%s%s</figcaption></figure>'
                % (cls, bild, e(BILD_ALT), (e(text) + " ") if text else "", e(NACHWEIS)))

    # Sicherung 1: Balken (eigene Zeichnung), 3 px je mg
    def balken(y, name, mg, s):
        w = mg * 3
        return ('<g class="pr-s" data-s="%d"><text class="ed-name" x="0" y="%d">%s</text>'
                '<rect class="ed-bk" x="190" y="%d" width="%.0f" height="44"/>'
                '<text class="ed-wert" x="%.0f" y="%d">%s mg</text></g>'
                % (s, y + 31, e(name), y, w, 190 + w + 12, y + 31, ("%.1f" % mg).replace(".0", "").replace(".", ",")))
    SVG = ('<svg class="ed-diagramm" viewBox="0 0 900 240" role="img" aria-label="Balkendiagramm: Koffein pro Getränk. Monster Energy 160 mg, Club-Mate 100 mg, fritz-kola 82,5 mg.">'
           + balken(20, "Monster Energy", 160, 1) + balken(90, "Club-Mate", 100, 2) + balken(160, "fritz-kola", 82.5, 3) + '</svg>')

    # Sicherung 3: getrunken gegen Höchstmenge, 1,6 px je mg
    def fall(y, name, getrunken, grenze, s):
        return ('<g class="pr-s" data-s="%d"><text class="ed-name" x="0" y="%d">%s</text>'
                '<rect class="ed-bk ed-ueber" x="190" y="%d" width="%.0f" height="44"/>'
                '<text class="ed-wert" x="%.0f" y="%d">%d mg</text>'
                '<line class="ed-grenze ed-grenze-rot" x1="%.0f" y1="%d" x2="%.0f" y2="%d"/>'
                '<text class="ed-grenz-text" x="%.0f" y="%d" text-anchor="middle">Höchstmenge %d mg</text></g>'
                % (s, y + 31, e(name), y, getrunken * 1.6, 190 + getrunken * 1.6 + 12, y + 31, getrunken,
                   190 + grenze * 1.6, y - 8, 190 + grenze * 1.6, y + 52, 190 + grenze * 1.6, y + 76, grenze))
    SVG3 = ('<svg class="ed-diagramm" viewBox="0 0 900 260" role="img" aria-label="Balkendiagramm: Fall A trinkt 160 mg, Höchstmenge 135 mg. Fall B trinkt 320 mg, Höchstmenge 210 mg. Beide liegen darüber.">'
            + fall(30, "Fall A, 45 kg", 160, 135, 1) + fall(150, "Fall B, 70 kg", 320, 210, 2) + '</svg>')

    def schritte(liste, start=1):
        return "".join('<li class="pr-schritt" data-s="%d"><p class="pr-frage">%s</p><p class="pr-antwort"><b>%s:</b> %s</p></li>' % (i + start, e(f), e(t), e(a))
                       for i, (f, t, a) in enumerate(liste))

    S1 = schritte([("Wie viel Koffein hat die Dose Monster Energy?", "Monster Energy", "32 mg × 500 ml ÷ 100 = 160 mg."),
                   ("Und die Flasche Club-Mate?", "Club-Mate", "20 mg × 500 ml ÷ 100 = 100 mg."),
                   ("Und die fritz-kola?", "fritz-kola", "25 mg × 330 ml ÷ 100 = 82,5 mg."),
                   ("Pro 100 ml hat die Kola mehr Koffein als die Mate. Warum hat die Mate trotzdem mehr?", "Gesamtmenge", "Die Mate-Flasche ist größer. Entscheidend ist, wie viel man insgesamt trinkt.")])
    S2 = schritte([("Wie viel Koffein ist für Fall A (45 kg) am Tag höchstens okay?", "Fall A", "3 mg × 45 = 135 mg am Tag."),
                   ("Und für Fall B (70 kg)?", "Fall B", "3 mg × 70 = 210 mg am Tag."),
                   ("Warum ist die Höchstmenge nicht für alle gleich?", "Körpergewicht", "Der Richtwert gilt pro kg. Wer mehr wiegt, hat eine höhere Höchstmenge.")])
    S3 = schritte([("Fall A trinkt 1 Dose Monster Energy. Liegt das über der Höchstmenge?", "Fall A", "Ja. 160 mg sind 25 mg mehr als 135 mg."),
                   ("Fall B trinkt 2 Dosen. Wie sieht es da aus?", "Fall B", "2 × 160 mg = 320 mg. Das sind 110 mg mehr als 210 mg."),
                   ("Was macht Fall B noch riskanter?", "Uhrzeit", "Fall B lernt bis 23 Uhr. Koffein am Abend kann den Schlaf stören (M3).")])
    S45 = schritte([("Welche Kriterien helfen bei der Entscheidung?", "Zum Beispiel", "Koffein pro Dose oder Flasche, Abstand zur eigenen Höchstmenge, Uhrzeit, weiteres Koffein am selben Tag."),
                    ("In welcher Reihenfolge liegen die Getränke, nach Koffein pro Getränk?", "Reihenfolge", "fritz-kola (82,5 mg), Club-Mate (100 mg), Monster Energy (160 mg)."),
                    ("Was empfehlt ihr Fall A?", "Zum Beispiel", "fritz-kola oder Club-Mate: Beide liegen unter 135 mg. Wichtig ist eure Begründung mit Kriterien."),
                    ("Warum reicht der Richtwert allein nicht?", "Zum Beispiel", "Kaffee, Cola und Schokolade zählen mit. Koffein wirkt nicht bei allen gleich. Am Abend stört es den Schlaf, auch unter dem Richtwert.")])

    M1 = ('<table class="pr-tabelle ed-m1"><thead><tr><th scope="col">Getränk</th><th scope="col">Menge</th><th scope="col">Koffein pro 100 ml</th></tr></thead><tbody>'
          '<tr><th scope="row">Monster Energy</th><td>500 ml</td><td>32 mg</td></tr>'
          '<tr><th scope="row">Club-Mate</th><td>500 ml</td><td>20 mg</td></tr>'
          '<tr><th scope="row">fritz-kola</th><td>330 ml</td><td>25 mg</td></tr></tbody></table>')

    stimmen = "".join('<button type="button" class="pr-stimme"><b>0</b><span>%s</span></button>' % t for t in ("½ Liter", "1 Liter", "2 Liter", "4 Liter"))
    return [
        '<section class="pr-folie pr-titelfolie pr-titel-bild" aria-label="Titel"><div><p class="pr-phase"><span>Biologie, Klasse 10, Gesundheit</span></p>'
        '<h1 class="ed-h1">Energydrinks</h1><p class="pr-lead">Wie viel Koffein ist okay? Letzte Stunde vor den Ferien.</p></div>'
        + figur("pr-titel-foto") + '</section>',

        '<section class="pr-folie" aria-label="Do Now">' + kopfzeile("Do Now", 3, "allein, still, ins Heft") +
        '<h2>Erinnerst du dich?</h2>'
        + auftrag(1, "<b>Erkläre</b> in einem Satz: Herr J. bekommt nach vielen Sonnenbränden Hautkrebs. Warum erben seine Kinder den Hautkrebs nicht?")
        + wort(["Kör-per-zel-le", "Keim-zel-le", "ver-er-ben"]) +
        '<p class="pr-hilfe">Satzanfang: Der Hautkrebs entsteht in einer …, deshalb …</p>'
        '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>'
        '<details class="pr-loesung"><summary>Abgleich zeigen</summary><p>Die Mutation liegt in einer Körperzelle der Haut. Nur Mutationen in Keimzellen (Eizelle, Spermium) werden vererbt.</p></details></section>',

        '<section class="pr-folie pr-impuls" aria-label="Impuls" data-film>' + kopfzeile("Impuls", 1, "alle, erst still schauen") +
        '<h2>Drei davon werden heute verlost</h2><div class="ed-impuls">' + figur("pr-foto ed-impuls-bild") +
        '<p class="pr-lead ed-impuls-text">Ein Energydrink, eine Mate, eine Kola. Am Ende der Stunde gehen drei davon mit nach Hause.</p></div></section>',

        '<section class="pr-folie" aria-label="Schätzen">' + kopfzeile("Impuls", 2, "alle, erst schätzen") +
        '<h2>Was schätzt ihr?</h2><div class="pr-schaetz-raster" data-schaetzen><div>'
        + auftrag(1, "<b>Schätze</b>: Wie viel Energydrink trinken manche Jugendliche an einem einzigen Tag?") +
        '<div class="pr-stimmen">' + stimmen + '</div>'
        '<p class="pr-tipp">Tippt eure Schätzung an. Jede Stimme zählt.</p>'
        '<button type="button" class="knopf voll" data-aufloesen>Auflösen</button></div>'
        '<div class="pr-aufloesung"><p class="pr-riesig">bis zu <b data-zaehler data-bis="4">4</b> Liter</p>'
        '<p>Das ergaben Befragungen von Jugendlichen. Murmelt 1 Minute: Was fällt euch auf?</p>'
        '<p class="pr-tipp">Quelle: Bundesinstitut für Risikobewertung (BfR), Stellungnahme 037/2026.</p></div></div></section>',

        '<section class="pr-folie" aria-label="Fragen entwickeln">' + kopfzeile("Fragen", 2, "alle") +
        '<h2>Welche Fragen stellen sich euch?</h2>'
        '<div class="pr-fragenfeld" data-fragenfeld><p class="pr-impulsfrage" data-impulse="Was fällt euch auf?|Was wollt ihr über die drei Getränke wissen?|Was müsste man vergleichen?|Welche Frage stellt sich euch?">Was fällt euch auf?</p>'
        '<button type="button" class="knopf" data-impuls-weiter>Nächster Impuls</button>'
        '<form class="pr-frage-neu" data-frage-form><label for="pr-frage-ein" class="vh">Frage eintippen</label><input id="pr-frage-ein" type="text" autocomplete="off" placeholder="Frage eintippen"><button type="submit" class="knopf voll">Dazu</button></form>'
        '<ol class="pr-fragen" data-fragen></ol><p class="pr-tipp">Fragestarter: Wie viel …? Welches …? Ab wann …? Tippe eine Frage an. Sie wird eure Frage für heute.</p></div></section>',

        '<section class="pr-folie" aria-label="Material M1 und M2">' + kopf_ohne_zeit("Material", "alle, wird vorgelesen") +
        '<h2>Wie viel Koffein steckt drin?</h2><div class="ed-zwei"><div>'
        '<p class="ed-mk">M1 Das steht auf dem Etikett</p>' + M1 +
        '<p class="ed-quelle">Herstellerangaben, Stand Dezember 2026. Prüft auf euren Getränken nach.</p>'
        '<p class="ed-m2">Zum Vergleich: Eine typische Dose Energydrink mit 250 ml enthält etwa 80 mg Koffein.</p>'
        '<p class="ed-quelle">Quelle: BfR, Fragen und Antworten zu Koffein.</p></div><div>'
        '<p class="ed-mk">M2 Der Richtwert</p><p class="ed-m2">Für Jugendliche gilt: Bis zu <b>3 mg Koffein pro kg Körpergewicht</b> am Tag sind unbedenklich. '
        'Das ist der <b>Richtwert</b>.</p><p class="ed-m2 ed-formel">Höchstmenge pro Tag = 3 mg × Körpergewicht in kg</p>'
        '<p class="ed-m2">Auch Kaffee, Cola, Eistee und Schokolade enthalten Koffein. Sie zählen mit.</p>'
        '<p class="ed-quelle">Nach BfR, Fragen und Antworten zu Koffein, und EFSA (2015).</p></div></div></section>',

        '<section class="pr-folie" aria-label="Material M3 und Fälle">' + kopf_ohne_zeit("Material", "alle, wird vorgelesen") +
        '<h2>Was passiert im Körper?</h2><div class="ed-zwei"><div>'
        '<p class="ed-mk">M3 Was Jugendliche berichten</p>'
        '<p class="ed-m2">Wer viele Energydrinks trinkt, berichtet oft von Herzklopfen, schlechtem Schlaf, Kopfschmerzen und Engegefühl in der Brust.</p>'
        '<p class="ed-m2">Eine Studie der Charité fand bei Jugendlichen mit hohem Konsum zunächst keine Schäden am Herzen.</p>'
        '<p class="ed-m2">Koffein wirkt nicht bei allen Menschen gleich stark. Schon etwa 100 mg kurz vor dem Schlafen können den Schlaf stören.</p>'
        '<p class="ed-quelle">Nach BfR, Presseinformation zur EDKAR-Studie, und EFSA (2015).</p></div><div>'
        '<div class="ed-fall"><p class="ed-mk">Fall A</p><p class="ed-m2">Eine Person wiegt <b>45 kg</b>. Sie trinkt am Nachmittag <b>1 Dose</b> Monster Energy (500 ml).</p></div>'
        '<div class="ed-fall"><p class="ed-mk">Fall B</p><p class="ed-m2">Eine Person wiegt <b>70 kg</b>. Sie trinkt <b>2 Dosen</b> Monster Energy (je 500 ml) und lernt bis <b>23 Uhr</b>.</p></div>'
        '</div></div></section>',

        '<section class="pr-folie" aria-label="Aufgaben">' + kopfzeile("Erarbeitung", 20, "allein, dann zu zweit") +
        '<h2>Eure Aufgaben</h2><div class="ed-aufgaben">'
        + auftrag(1, "<b>Berechne</b> das Koffein pro Getränk in mg (M1).", "●○○ F", klein=True)
        + auftrag(2, "<b>Berechne</b> die Höchstmenge pro Tag für Fall A und Fall B (M2).", "●○○ F", klein=True)
        + auftrag(3, "<b>Beurteile</b> beide Fälle mit deinen Zahlen aus Aufgabe 1 und 2.", "●●○ F–G", klein=True)
        + auftrag(4, "a) <b>Entwickle</b> drei Kriterien für eine Empfehlung. b) <b>Ordne</b> die Getränke. c) <b>Entscheide</b>, was du Fall A empfiehlst.", "●●○ G", klein=True)
        + auftrag(5, "<b>Erläutere</b>, warum der Richtwert allein nicht reicht (M3).", "●●○ G", klein=True)
        + auftrag("+", "Bonus: <b>Entwickle</b> eine Regel für den Schulkiosk. Berücksichtige Eltern, Schule und Hersteller.", "●●● H", klein=True) +
        '<p class="pr-hilfe ed-hilfe">Rechenweg: mg pro Getränk = mg pro 100 ml × ml ÷ 100. · Satzbausteine: Fall … liegt mit … mg über/unter der Höchstmenge. · Ich empfehle …, weil …</p>'
        '</div></section>',

        '<section class="pr-folie pr-aufbau" aria-label="Sicherung Aufgabe 1" data-aufbau data-stand="0">' + kopfzeile("Sicherung", 2, "alle, am Board") +
        '<h2>Aufgabe 1: Koffein pro Getränk</h2><div class="pr-aufbau-raster ed-aufbau">' + SVG + '<ol class="pr-schritte">' + S1 + '</ol></div>'
        '<p class="pr-nachweis">Eigene Darstellung nach den Herstellerangaben in M1.</p></section>',

        '<section class="pr-folie pr-aufbau" aria-label="Sicherung Aufgabe 2" data-aufbau data-stand="0">' + kopfzeile("Sicherung", 2, "alle") +
        '<h2>Aufgabe 2: Höchstmenge pro Tag</h2><p class="ed-m2 ed-formel">Höchstmenge = 3 mg × Körpergewicht in kg</p>'
        '<ol class="pr-schritte ed-schritte-breit">' + S2 + '</ol></section>',

        '<section class="pr-folie pr-aufbau" aria-label="Sicherung Aufgabe 3" data-aufbau data-stand="0">' + kopfzeile("Sicherung", 2, "alle") +
        '<h2>Aufgabe 3: Wie sind die Fälle zu beurteilen?</h2><div class="pr-aufbau-raster ed-aufbau">' + SVG3 + '<ol class="pr-schritte">' + S3 + '</ol></div>'
        '<p class="pr-nachweis">Eigene Darstellung nach M1 und M2.</p></section>',

        '<section class="pr-folie pr-aufbau" aria-label="Sicherung Aufgabe 4 und 5" data-aufbau data-stand="0">' + kopfzeile("Sicherung", 2, "alle") +
        '<h2>Aufgabe 4 und 5: Kriterien und Grenzen</h2>'
        '<ol class="pr-schritte ed-schritte-breit">' + S45 + '</ol>'
        '<p class="pr-tipp">Mehrere Antworten sind möglich. <b>Prüfe</b> deine Begründung im Heft.</p></section>',

        '<section class="pr-folie" aria-label="Exit-Ticket und Tombola">' + kopfzeile("Exit-Ticket", 2, "allein") +
        '<h2>Zurück zu unserer Frage</h2><p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>'
        '<div class="ed-exit"><div>'
        + auftrag(1, "<b>Vervollständige</b> den Satz auf deinem Los. Schreibe deinen Namen dazu.", "●●○ F–G") +
        '<div class="ed-los"><p>Für Fall A empfehle ich am ehesten <i></i>,</p><p>weil <i class="lang"></i>.</p><p>Name: <i></i></p><p>Tombola: 1) <i class="kurz"></i> mg 2) <i class="kurz"></i> mg 3) <i class="kurz"></i> mg</p></div></div>'
        '<div class="pr-hilfe ed-tombola"><p><b>Tombola</b> (freiwillig): <b>Schätze</b> und schreibe die Zahlen auf dein Los.</p><ol class="ed-tfragen">'
        + "".join('<li>' + e(t["frage"]) + '</li>' for t in TOMBOLA_FRAGEN) +
        '</ol><p>Behalte dein Los in der Hand. Getrunken wird zu Hause, nicht in der Schule.</p></div></div></section>',

        TOMBOLA,

        '<section class="pr-folie pr-titelfolie pr-titel-bild" aria-label="Schluss"><div><p class="pr-phase"><span>Abschluss</span></p>'
        '<h1>Schöne Ferien</h1><p class="pr-lead">Koffein steckt auch in Kaffee, Cola, Eistee und Schokolade. Alles zählt zum Richtwert dazu.</p></div>'
        + figur("pr-titel-foto") + '</section>',
    ]


STIL = """<style>
/* Nur für diese Stunde. Farben aus garden.css. */
.ed-zwei{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-gap:44px;align-items:start}
.ed-zwei .ed-m2{margin:0 0 10px}
.ed-formel{display:inline-block;border:2px solid var(--color-ink);padding:6px 14px;font-weight:700;margin:4px 0 12px}
.ed-fall{border-left:6px solid var(--color-accent);padding:4px 0 4px 16px;margin:0 0 22px}
.ed-aufgaben .pr-auftrag{margin-bottom:10px}
.ed-aufgaben .pr-niveau{display:inline;margin-left:10px;white-space:nowrap}
.ed-schritte-breit{max-width:1000px}
.ed-schritte-breit .pr-schritt{font-size:24px}
.ed-arbeit{display:grid;grid-template-columns:560px minmax(0,1fr);grid-gap:40px;align-items:start}
.ed-mk{margin:0 0 6px;font-family:var(--font-display);font-size:24px;color:var(--fach)}
.ed-m1{font-size:22px;margin:0}
.ed-m1 td{text-align:right}
.ed-m2{margin:0;font-size:22px;line-height:1.4}
.ed-quelle{margin:4px 0 14px;font-size:15px;color:var(--color-muted)}
.ed-hilfe{font-size:20px;padding:10px 16px;margin-top:10px}
.ed-impuls{display:grid;grid-template-columns:660px minmax(0,1fr);grid-gap:40px;align-items:center}
.ed-impuls-bild{margin:0}
.ed-impuls-bild img{width:660px;height:440px;object-fit:cover;display:block}
.ed-impuls-text{font-size:30px}
.pr-titelfolie h1.ed-h1{font-size:84px}
.ed-aufbau{grid-template-columns:600px minmax(0,1fr)}
.ed-diagramm{width:600px;height:auto}
.ed-name,.ed-wert,.ed-grenz-text{font-family:var(--font-body);font-size:24px;fill:var(--color-ink)}
.ed-bk{fill:var(--color-accent)}
.ed-bk.ed-ueber{fill:var(--color-ink)}
.ed-grenze{stroke:var(--color-ink);stroke-width:3;stroke-dasharray:10 7}
.ed-grenze-rot{stroke:#B2182B;stroke-width:5;stroke-dasharray:none}
.ed-exit{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);grid-gap:40px;align-items:start;margin-top:10px}
.ed-los{border:2px dashed var(--color-ink);padding:14px 20px;font-size:24px;line-height:1.5;margin-top:10px}
.ed-los p{margin:0 0 8px}
.ed-los i{display:inline-block;min-width:200px;border-bottom:2px solid var(--color-muted)}
.ed-los i.lang{min-width:420px}
.ed-los i.kurz{min-width:60px}
.ed-tombola{font-size:21px;margin-top:0}
.ed-tombola p{margin:0 0 8px}
.ed-tfragen{margin:0 0 8px;padding-left:26px}
.ed-tfragen li{margin:0 0 4px}
.ed-frage{font-family:var(--font-display);font-size:36px;line-height:1.2;margin:0 0 10px}
.ed-schritt{font-size:24px;line-height:1.3;margin:0 0 6px;padding:8px 14px;background:#E4EBD2;border-left:6px solid #1F6A19;}
.ed-skala{position:relative;height:112px;margin:0 40px}
.ed-linie{position:absolute;left:0;right:0;top:50px;height:4px;background:#4D5D4C}
.ed-tick{position:absolute;top:44px;width:2px;height:16px;margin-left:-1px;background:#4D5D4C}
.ed-tick b{position:absolute;top:20px;left:-30px;width:60px;text-align:center;font-size:18px;font-weight:400;color:#4D5D4C}
.ed-band{position:absolute;top:30px;height:44px;left:0;width:100%;background:#7CD957;border:3px solid #1F6A19;opacity:0;-webkit-transition:left 1.2s ease-in-out,width 1.2s ease-in-out,opacity .4s;transition:left 1.2s ease-in-out,width 1.2s ease-in-out,opacity .4s}
.ed-band.zeig{opacity:.85}
.ed-mark{position:absolute;top:0;left:45%;margin-left:-60px;width:120px;height:34px;line-height:34px;text-align:center;font-weight:700;font-size:20px;color:#FFFFFF;background:#B2182B;opacity:0;-webkit-transition:opacity .4s;transition:opacity .4s}
.ed-mark:after{content:"";position:absolute;left:50%;bottom:-12px;margin-left:-9px;border-left:9px solid transparent;border-right:9px solid transparent;border-top:12px solid #B2182B}
.ed-mark.zeig{opacity:1}
.ed-ansage{font-family:var(--font-display);font-size:25px;line-height:1.25;min-height:36px;margin:0 0 10px;color:var(--color-ink)}
.ed-ansage.gewinn{-webkit-animation:ed-pop .6s ease-out;animation:ed-pop .6s ease-out}
.ed-ansage.trommel{-webkit-animation:ed-wackel .25s linear infinite;animation:ed-wackel .25s linear infinite}
.ed-knoepfe{margin:0 0 10px}
.ed-knopf{font:inherit;font-size:24px;font-weight:700;padding:12px 24px;border:0;background:#1F6A19;color:#FFFFFF;cursor:pointer;touch-action:manipulation;-webkit-user-select:none;user-select:none}
.ed-knopf-2{background:#B2182B;margin-left:12px}
.ed-knopf[disabled]{background:#8A9584;cursor:default}
.ed-knopf-klein{font:inherit;font-size:18px;padding:10px 14px;margin-left:12px;border:2px solid #4D5D4C;background:transparent;color:#4D5D4C;cursor:pointer;touch-action:manipulation}
.ed-knopf-klein[disabled]{opacity:.4;cursor:default}
.ed-trommel{font-size:21px;border:2px dashed #072311;padding:8px 14px;margin:0 0 8px}
.ed-trommel[hidden]{display:none}
.ed-trommel p{margin:0 0 6px}
.ed-trommel-zeile b{display:inline-block;min-width:34px;text-align:center;font-size:26px}
.ed-trommel-zeile .ed-knopf-klein{margin-left:4px;padding:4px 12px;font-size:22px}
.ed-trommel-zeile .ed-knopf{margin-left:18px;font-size:20px;padding:8px 18px}
.ed-gezogen{font-family:var(--font-display);font-size:30px;min-height:38px;margin:0}
.ed-regel{font-size:17px;color:#4D5D4C;margin:0}
.ed-konfetti{position:fixed;left:50%;top:45%;width:0;height:0;pointer-events:none;z-index:50}
.ed-konfetti i{position:absolute;left:0;top:0;width:12px;height:18px;opacity:1;-webkit-transition:-webkit-transform 1.5s ease-out,opacity 1.5s ease-in;transition:transform 1.5s ease-out,opacity 1.5s ease-in}
@-webkit-keyframes ed-pop{0%{-webkit-transform:scale(.6)}70%{-webkit-transform:scale(1.08)}100%{-webkit-transform:scale(1)}}
@keyframes ed-pop{0%{transform:scale(.6)}70%{transform:scale(1.08)}100%{transform:scale(1)}}
@-webkit-keyframes ed-wackel{0%,100%{-webkit-transform:translateX(0)}50%{-webkit-transform:translateX(3px)}}
@keyframes ed-wackel{0%,100%{transform:translateX(0)}50%{transform:translateX(3px)}}
@media (prefers-reduced-motion: reduce){.ed-band,.ed-mark{-webkit-transition:none;transition:none}.ed-ansage.trommel,.ed-ansage.gewinn{-webkit-animation:none;animation:none}.ed-konfetti{display:none}}
.ed-reiter-zeile{margin:0 0 6px}
.ed-reiter{font:inherit;font-size:18px;padding:6px 14px;margin-right:8px;border:2px solid #4D5D4C;background:transparent;color:#4D5D4C;cursor:pointer;touch-action:manipulation}
.ed-reiter[aria-pressed="true"]{background:#072311;border-color:#072311;color:#FFFFFF;font-weight:700}
.ed-trommel{display:flex;align-items:center;padding:6px 14px}
.ed-tr-bild{flex:0 0 96px;width:96px;height:96px;margin-right:16px}
.ed-tr-svg{width:96px;height:96px;display:block}
.ed-tr-kreis{fill:#E4EBD2;stroke:#072311;stroke-width:4}
.ed-tr-speiche{stroke:#072311;stroke-width:2}
.ed-tr-achse{fill:#072311}
.ed-tr-fuss{fill:#4D5D4C}
.ed-zettel{fill:#FFFFFF;stroke:#B2182B;stroke-width:1.5}
.ed-tr-rad{-webkit-transform-origin:60px 60px;transform-origin:60px 60px}
.ed-tr-bild.dreht .ed-tr-rad{-webkit-animation:ed-drehen .5s linear infinite;animation:ed-drehen .5s linear infinite}
.ed-tr-bild.dreht .ed-zettel{-webkit-animation:ed-wirbel .25s ease-in-out infinite alternate;animation:ed-wirbel .25s ease-in-out infinite alternate}
.ed-tr-rechts{flex:1 1 auto}
.ed-gezogen-text{margin-right:12px}
.ed-los-zettel{display:inline-block;min-width:56px;padding:2px 10px;margin-right:10px;background:#FFFFFF;border:3px solid #B2182B;text-align:center;font-weight:700;font-size:30px;line-height:1.2;-webkit-transform:rotate(-4deg);transform:rotate(-4deg);-webkit-transition:-webkit-transform .6s cubic-bezier(.3,1.6,.5,1),opacity .3s;transition:transform .6s cubic-bezier(.3,1.6,.5,1),opacity .3s}
.ed-los-zettel.raus{-webkit-animation:ed-raus .7s cubic-bezier(.3,1.5,.5,1) both;animation:ed-raus .7s cubic-bezier(.3,1.5,.5,1) both}
@-webkit-keyframes ed-drehen{from{-webkit-transform:rotate(0deg)}to{-webkit-transform:rotate(360deg)}}
@keyframes ed-drehen{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}
@-webkit-keyframes ed-wirbel{from{-webkit-transform:translate(-3px,2px)}to{-webkit-transform:translate(3px,-2px)}}
@keyframes ed-wirbel{from{transform:translate(-3px,2px)}to{transform:translate(3px,-2px)}}
@-webkit-keyframes ed-raus{0%{-webkit-transform:translate(-140px,10px) scale(.2) rotate(-90deg);opacity:0}60%{opacity:1}100%{-webkit-transform:translate(0,0) scale(1) rotate(-4deg);opacity:1}}
@keyframes ed-raus{0%{transform:translate(-140px,10px) scale(.2) rotate(-90deg);opacity:0}60%{opacity:1}100%{transform:translate(0,0) scale(1) rotate(-4deg);opacity:1}}
@media (prefers-reduced-motion: reduce){.ed-tr-bild.dreht .ed-tr-rad,.ed-tr-bild.dreht .ed-zettel,.ed-los-zettel.raus{-webkit-animation:none;animation:none}}
</style>
<script>
/* Tombola für die ganze Klasse, 3 Runden. Keine Namen, kein Speichern. ES5 für ältere Board-Browser. */
document.addEventListener("DOMContentLoaded", function () {
  var f = document.querySelector("[data-klasse]"); if (!f) return;
  var q = function (s) { return f.querySelector(s); };
  var FR = JSON.parse(q("[data-fragen]").textContent), R = 0;
  var band = q("[data-band]"), mark = q("[data-mark]"), schritt = q("[data-schritt]"), ansage = q("[data-ansage]");
  var enger = q("[data-enger]"), weiter = q("[data-weiter]"), auf = q("[data-aufloesen]"), trommelBox = q("[data-trommel]");
  var anzahl = q("[data-anzahl]"), preise = q("[data-preise]"), gezogen = q("[data-gezogen]"), ziehen = q("[data-ziehen]");
  var trBild = q("[data-tr-bild]"), reiter = f.querySelectorAll("[data-runde]");
  var ruhig = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var stufe = -1, belegt = false, ton = null, konf = null, n = 4, k = 3;
  var START = "<b>Alle, die mitmachen: Steht auf</b> und haltet euer Los in der Hand. Wer nicht mitmacht, schaut zu.";
  function sag(t, c) { ansage.className = "ed-ansage" + (c ? " " + c : ""); ansage.innerHTML = t; }
  function audio() { try { var AC = window.AudioContext || window.webkitAudioContext; if (!AC) return null; ton = ton || new AC(); if (ton.resume) ton.resume(); return ton; } catch (e) { return null; } }
  function trommel(ms) {
    var c = audio(); if (!c) return;
    try {
      var t0 = c.currentTime, m = Math.floor(ms / 70);
      for (var i = 0; i < m; i++) {
        var o = c.createOscillator(), g = c.createGain(), t = t0 + i * 0.07, v = 0.12 + 0.25 * (i / m);
        o.type = "triangle"; o.frequency.value = 90 + Math.random() * 30;
        g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(0.001, t + 0.06);
        o.connect(g); g.connect(c.destination); o.start(t); o.stop(t + 0.07);
      }
    } catch (e) {}
  }
  function fanfare() {
    var c = audio(); if (!c) return;
    try {
      var t0 = c.currentTime, nt = [523, 659, 784, 1047];
      for (var i = 0; i < nt.length; i++) {
        var o = c.createOscillator(), g = c.createGain(), t = t0 + i * 0.12;
        o.type = "square"; o.frequency.value = nt[i]; g.gain.setValueAtTime(0.08, t); g.gain.exponentialRampToValueAtTime(0.001, t + (i === 3 ? 0.6 : 0.15));
        o.connect(g); g.connect(c.destination); o.start(t); o.stop(t + 0.7);
      }
    } catch (e) {}
  }
  function konfetti() {
    if (ruhig) return;
    if (!konf) { konf = document.createElement("div"); konf.className = "ed-konfetti"; konf.setAttribute("aria-hidden", "true"); document.body.appendChild(konf); }
    konf.innerHTML = "";
    var farben = ["#7CD957", "#E8B33A", "#B2182B", "#1F6A19", "#2166AC", "#072311"], i;
    for (i = 0; i < 60; i++) {
      var s = document.createElement("i"), a = Math.random() * Math.PI * 2, r = 180 + Math.random() * 320;
      s.style.background = farben[i % farben.length];
      s.setAttribute("data-z", "translate(" + Math.round(Math.cos(a) * r) + "px," + Math.round(Math.sin(a) * r - 80) + "px) rotate(" + Math.round(360 + Math.random() * 360) + "deg)");
      konf.appendChild(s);
    }
    void konf.offsetWidth;
    var st = konf.querySelectorAll("i");
    for (i = 0; i < st.length; i++) { st[i].style.transform = st[i].style.webkitTransform = st[i].getAttribute("data-z"); st[i].style.opacity = "0"; }
    setTimeout(function () { konf.innerHTML = ""; }, 2000);
  }
  function runde(i) {
    R = i; var F = FR[R];
    for (var j = 0; j < reiter.length; j++) reiter[j].setAttribute("aria-pressed", j === R ? "true" : "false");
    q("[data-frage]").textContent = F.frage;
    var t = "", schr = F.max / 4;
    for (j = 0; j <= 4; j++) t += '<span class="ed-tick" style="left:' + (j * 25) + '%"><b>' + Math.round(j * schr) + '</b></span>';
    q("[data-ticks]").innerHTML = t;
    stufe = -1; belegt = false; band.className = "ed-band"; mark.className = "ed-mark";
    schritt.innerHTML = START + (R > 0 ? " Wer schon gewonnen hat, schaut zu." : ""); sag("");
    enger.textContent = "Los geht’s"; enger.disabled = false; weiter.disabled = true; auf.disabled = false;
    trommelBox.hidden = true; gezogen.innerHTML = ""; q("[data-knoepfe]").style.display = ""; q("[data-regel]").style.display = "";
  }
  function zeigeStufe() {
    var F = FR[R], d = F.zonen[stufe], lo = Math.max(0, F.antwort - d), hi = F.antwort + d, breite = Math.max(hi - lo, F.max / 160);
    band.style.left = (lo / F.max * 100) + "%"; band.style.width = (breite / F.max * 100) + "%";
    band.className = "ed-band zeig";
    if (d === 0) schritt.innerHTML = "<b>Letzte Stufe:</b> Stehen bleibt nur, wer <b>genau</b> richtig liegt. Alle anderen setzen sich.";
    else schritt.innerHTML = "<b>Stehen bleibt, wer zwischen " + lo + " und " + hi + " mg geschätzt hat.</b> Alle anderen setzen sich.";
    sag("Stehen noch viele? Tippt <b>Enger</b>. Stehen nur noch wenige? Tippt <b>Auflösen</b>.");
    enger.textContent = "Enger"; enger.disabled = stufe >= F.zonen.length - 1; weiter.disabled = stufe <= 0;
  }
  enger.addEventListener("click", function () {
    if (belegt || stufe >= FR[R].zonen.length - 1) return; belegt = true; enger.disabled = true;
    sag("Der grüne Bereich wird enger …", "trommel"); trommel(ruhig ? 200 : 1200);
    setTimeout(function () { stufe++; zeigeStufe(); belegt = false; }, ruhig ? 200 : 1200);
  });
  weiter.addEventListener("click", function () {
    if (belegt || stufe <= 0) return; stufe--; zeigeStufe();
    schritt.innerHTML += " <b>Wer sich gerade gesetzt hat, steht wieder auf.</b>";
  });
  auf.addEventListener("click", function () {
    if (belegt) return; belegt = true; auf.disabled = enger.disabled = weiter.disabled = true;
    var F = FR[R];
    sag("Und die richtige Antwort ist …", "trommel"); trommel(ruhig ? 300 : 2000);
    setTimeout(function () {
      mark.style.left = (F.antwort / F.max * 100) + "%"; mark.textContent = F.antwort + " mg"; mark.className = "ed-mark zeig";
      fanfare(); konfetti();
      sag("<b>Richtig: " + F.antwort + " mg.</b> " + F.erkl, "gewinn");
      schritt.innerHTML = "<b>Wer noch steht, zeigt sein Los.</b> Wer am nächsten dran ist, gewinnt.";
      trommelBox.hidden = false; q("[data-knoepfe]").style.display = "none"; q("[data-regel]").style.display = "none"; belegt = false;
    }, ruhig ? 300 : 2100);
  });
  function zaehler() { anzahl.textContent = n; preise.textContent = k; }
  var pm = f.querySelectorAll("[data-n],[data-k]");
  for (var i = 0; i < pm.length; i++) pm[i].addEventListener("click", function () {
    if (this.hasAttribute("data-n")) n = Math.max(2, Math.min(40, n + Number(this.getAttribute("data-n"))));
    else k = Math.max(1, Math.min(3, k + Number(this.getAttribute("data-k"))));
    zaehler();
  });
  function losZeigen(nr, idx) {
    var z = document.createElement("span"); z.className = "ed-los-zettel"; z.textContent = nr;
    gezogen.appendChild(z);
    if (!ruhig) { void z.offsetWidth; z.className = "ed-los-zettel raus"; }
  }
  ziehen.addEventListener("click", function () {
    if (belegt) return; belegt = true; ziehen.disabled = true; gezogen.innerHTML = "";
    var topf = [], j; for (j = 1; j <= n; j++) topf.push(j);
    var wahl = [], m = Math.min(k, n);
    for (j = 0; j < m; j++) wahl.push(topf.splice(Math.floor(Math.random() * topf.length), 1)[0]);
    var dauer = ruhig ? 0 : 1800, abstand = ruhig ? 0 : 900;
    if (!ruhig) { trBild.className = "ed-tr-bild dreht"; trommel(dauer); }
    setTimeout(function () {
      trBild.className = "ed-tr-bild";
      var lbl = document.createElement("span"); lbl.className = "ed-gezogen-text"; lbl.textContent = wahl.length === 1 ? "Gewonnen hat Nummer" : "Gezogen, der Reihe nach:";
      gezogen.appendChild(lbl);
      for (var x = 0; x < wahl.length; x++) (function (x) { setTimeout(function () { losZeigen(wahl[x], x); if (x === wahl.length - 1) { fanfare(); konfetti(); ziehen.disabled = false; belegt = false; } }, x * abstand); })(x);
    }, dauer);
  });
  var neuK = f.querySelectorAll("[data-neu]");
  for (var nk = 0; nk < neuK.length; nk++) neuK[nk].addEventListener("click", function () { runde(R); });
  for (var r = 0; r < reiter.length; r++) reiter[r].addEventListener("click", function () { runde(Number(this.getAttribute("data-runde"))); });
  zaehler(); runde(0);
});
</script>
"""


def spiel_daten():
    return """<script type="application/json" id="lp-spiel-daten">
{
 "titel": "Energydrinks und Koffein",
 "paare": [
  ["Koffein", "Wachmacher in Kaffee, Cola, Mate und Energydrinks", "Kof-fe-in"],
  ["Richtwert", "Menge, die als unbedenklich gilt, bei Koffein 3 mg pro kg Körpergewicht", "Richt-wert"],
  ["Milligramm", "Ein Tausendstel Gramm, Abkürzung mg", "Mil-li-gramm"],
  ["Körpergewicht", "Gewicht eines Menschen in kg, danach richtet sich der Richtwert", "Kör-per-ge-wicht"],
  ["Energydrink", "Getränk mit viel Koffein und oft viel Zucker", "E-ner-gy-drink"],
  ["Etikett", "Aufdruck auf dem Getränk, dort steht der Koffeingehalt", "E-ti-kett"],
  ["Gesamtmenge", "Wie viel Koffein in der ganzen Flasche oder Dose steckt", "Ge-samt-men-ge"],
  ["Herzklopfen", "Wer viele Energydrinks trinkt, berichtet oft davon.", "Herz-klop-fen"]
 ],
 "spiele": ["memory", "quiz"]
}
</script>
"""


PFEIL_ZUR = '<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg>'
PFEIL_VOR = '<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>'


def seite(g, schrift_andika, qr, bild, zurueck, root):
    """g = Ordner mit garden.css und den Präsentations-Skripten (mit / am Ende)."""
    return """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Energydrinks: Wie viel Koffein ist okay?</title>
<meta name="description" content="Präsentation Biologie Klasse 10: Koffein pro Getränk berechnen, mit dem Richtwert vergleichen und eine begründete Empfehlung geben.">
<meta name="robots" content="noindex">
<link rel="preload" href="%(andika)sandika-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="%(g)sschrift/vollkorn-600-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="%(g)sgarden.css">
<link rel="stylesheet" href="%(g)spraes-werkzeuge.css">
<script src="%(g)sgarden.js"></script>
%(stil)s</head>
<body class="pr-body pr-bio" data-speicher="praes-b10-energydrinks" data-root="%(root)s">
<main class="pr-buehne" id="pr-buehne">
<div class="pr-stage" id="pr-stage">
%(folien)s
</div>
<nav class="pr-leiste" aria-label="Folien">
  <a class="pr-zurueck-link" href="%(zurueck)s">Zur Stundenseite</a>
  <p class="pr-nummer" id="pr-nummer"></p>
  <button type="button" class="pr-pfeil" id="pr-zur" aria-label="Zurück">%(zur)s</button>
  <button type="button" class="pr-pfeil" id="pr-vor" aria-label="Weiter">%(vor)s</button>
  <span class="pr-fortschritt" aria-hidden="true"><i id="pr-fortschritt"></i></span>
</nav>
</main>
<script src="%(qr)s" defer></script>
<script src="%(g)spraes.js" defer></script>
%(spiel)s<script src="%(g)spraes-werkzeuge.js" defer></script>
<script src="%(g)spraes-extra.js" defer></script>
</body>
</html>
""" % {"g": g, "andika": schrift_andika, "qr": qr, "stil": STIL, "folien": "\n".join(folien(bild)), "zurueck": zurueck, "root": root,
       "zur": PFEIL_ZUR, "vor": PFEIL_VOR, "spiel": spiel_daten()}


if __name__ == "__main__":
    A = "../../../../../assets/"
    ziel = os.path.join(STUNDE, "praesentation", "index.html")
    open(ziel, "w", encoding="utf-8").write(seite(A + "garden/", A + "fonts/", A + "js/qrcode.js", "../bilder/getraenke.webp", "../", "../../../../../"))
    print("geschrieben:", ziel)
    if "--entwurf" in sys.argv:
        d = sys.argv[sys.argv.index("--entwurf") + 1]
        open(os.path.join(d, "praesentation-energydrinks.html"), "w", encoding="utf-8").write(
            seite("", "schrift/", "qrcode.js", "bilder/energydrinks/getraenke.webp", "stunde.html#b10-gesundheit-energydrinks", "./"))
        print("geschrieben: Entwurf", d)
