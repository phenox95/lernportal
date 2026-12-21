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


def auftrag(nr, inhalt, niveau="", klein=False):
    n = ' <span class="pr-niveau">%s</span>' % niveau if niveau else ""
    return '<p class="pr-auftrag%s"><span class="pr-nr">%s</span><span>%s%s</span></p>' % (" pr-klein" if klein else "", nr, inhalt, n)


def wort(woerter):
    return '<p class="pr-wort">' + "".join('<span>%s</span>' % e(x) for x in woerter) + '</p>'


def luecke(w):
    return '<button type="button" class="pr-luecke" data-aufdecken aria-expanded="false"><span>%s</span></button>' % e(w)


def tombola():
    """Folie Tombola: Lose ziehen Lehrkraft oder SuS von Hand, das Glücksrad entscheidet, welches Getränk das Los gewinnt.
    Es werden keine Namen eingegeben oder gespeichert."""
    segmente = []
    farben = {"monster": "ed-seg-m", "mate": "ed-seg-c", "fritz": "ed-seg-f"}
    namen = {"monster": "Monster", "mate": "Club-Mate", "fritz": "fritz-kola"}
    reihe = ["monster", "mate", "fritz", "monster", "mate", "fritz"]
    import math
    for i, k in enumerate(reihe):
        a0 = math.radians(i * 60 - 90 - 30)
        a1 = math.radians(i * 60 - 90 + 30)
        x0, y0 = 200 + 190 * math.cos(a0), 200 + 190 * math.sin(a0)
        x1, y1 = 200 + 190 * math.cos(a1), 200 + 190 * math.sin(a1)
        am = math.radians(i * 60 - 90)
        tx, ty = 200 + 118 * math.cos(am), 200 + 118 * math.sin(am)
        segmente.append('<g class="ed-seg %s" data-getraenk="%s"><path d="M200 200 L%.1f %.1f A190 190 0 0 1 %.1f %.1f Z"/>'
                        '<text x="%.1f" y="%.1f" transform="rotate(%d %.1f %.1f)" text-anchor="middle" dominant-baseline="middle">%s</text></g>'
                        % (farben[k], k, x0, y0, x1, y1, tx, ty, i * 60, tx, ty, namen[k]))
    rad = ('<svg class="ed-rad-svg" viewBox="0 0 400 400" aria-hidden="true">' + "".join(segmente) +
           '<circle cx="200" cy="200" r="190" class="ed-rad-rand"/><circle cx="200" cy="200" r="34" class="ed-rad-mitte"/></svg>')
    karten = "".join(
        '<li class="ed-preis" data-preis="%s"><span class="ed-preis-bild ed-bild-%s" aria-hidden="true"></span><span class="ed-preis-text"><b>%s</b><small>noch im Topf</small></span></li>'
        % (k, k, namen[k]) for k in ("monster", "mate", "fritz"))
    return ('<section class="pr-folie" aria-label="Tombola" data-tombola>' + kopfzeile("Tombola", 4, "alle") +
            '<h2>Die große Koffein-Ziehung</h2><div class="ed-tb">'
            '<div class="ed-rad-feld"><span class="ed-zeiger" aria-hidden="true"></span><div class="ed-rad" data-rad>' + rad + '</div>'
            '<div class="ed-konfetti" data-konfetti aria-hidden="true"></div></div>'
            '<div class="ed-tb-rechts"><p class="ed-ansage" data-ansage aria-live="polite">Wer zieht das erste Los? Tippe auf <b>Ziehung starten</b>.</p>'
            '<p class="ed-knoepfe"><button type="button" class="ed-knopf" data-ziehen>Ziehung starten</button>'
            '<button type="button" class="ed-knopf-klein" data-neu>Von vorn</button></p>'
            '<ol class="ed-preise">' + karten + '</ol>'
            '<p class="ed-regel">So geht es: Trommelwirbel, ein Los aus der Trommel ziehen, Name vorlesen. Dann dreht das Rad und entscheidet das Getränk. '
            'Gezogene Lose bleiben draußen. Getrunken wird zu Hause, nicht in der Schule.</p></div></div></section>')


def folien(bild):
    """bild = Pfad zum Bild der drei Getränke (relativ zur Seite)."""
    TOMBOLA = tombola()
    BILD_ALT = "Drei Fotos nebeneinander: eine schwarze Dose Monster Energy mit grünem Krallen-Logo, eine braune Flasche Club-Mate mit gelbem Etikett und eine Flasche fritz-kola mit schwarzem Etikett."
    NACHWEIS = ("Fotos von links: Bxxiaolin, bearbeitet von Pittigrilli, CC BY-SA 4.0; Tetzemann, CC0; Leeturtle, CC BY-SA 4.0. "
                "Alle über Wikimedia Commons, zugeschnitten und zusammengesetzt (CC BY-SA 4.0). Die Dose links stammt aus China (330 ml).")

    def figur(cls, text=""):
        return ('<figure class="%s"><img src="%s" width="1200" height="800" alt="%s" decoding="async"><figcaption>%s%s</figcaption></figure>'
                % (cls, bild, e(BILD_ALT), (e(text) + " ") if text else "", e(NACHWEIS)))

    # Sicherung: Balken (eigene Zeichnung), 3 px je mg
    def balken(y, name, mg, s, ueber=False):
        w = mg * 3
        return ('<g class="pr-s" data-s="%d"><text class="ed-name" x="0" y="%d">%s</text>'
                '<rect class="ed-bk%s" x="190" y="%d" width="%.0f" height="44"/>'
                '<text class="ed-wert" x="%.0f" y="%d">%s mg%s</text></g>'
                % (s, y + 31, e(name), " ed-ueber" if ueber else "", y, w, 190 + w + 12, y + 31, ("%.1f" % mg).replace(".0", "").replace(".", ","), ", zu viel" if ueber else ""))
    SVG = ('<svg class="ed-diagramm" viewBox="0 0 900 300" role="img" aria-label="Balkendiagramm: Koffein pro Getränk. fritz-kola 82,5 mg, Club-Mate 100 mg, Monster Energy 160 mg. Eine gestrichelte Linie markiert den Richtwert von 150 mg. Nur Monster Energy liegt darüber.">'
           + balken(20, "Monster Energy", 160, 1, True) + balken(90, "Club-Mate", 100, 2) + balken(160, "fritz-kola", 82.5, 3) +
           '<g class="pr-s" data-s="4"><line class="ed-grenze" x1="640" y1="4" x2="640" y2="222"/><text class="ed-grenz-text" x="640" y="256" text-anchor="middle">Richtwert 150 mg</text></g></svg>')

    SCHRITTE = [("Wie viel Koffein hat die Dose Monster Energy?", "Monster Energy", "500 ml sind 5 × 100 ml. 5 × 32 mg = 160 mg."),
                ("Und die Flasche Club-Mate?", "Club-Mate", "5 × 20 mg = 100 mg."),
                ("Und die fritz-kola?", "fritz-kola", "330 ml sind 3,3 × 100 ml. 3,3 × 25 mg = 82,5 mg."),
                ("Welches Getränk liegt über dem Richtwert?", "Vergleich", "Nur Monster Energy: 160 mg sind mehr als 150 mg.")]
    schritte = "".join('<li class="pr-schritt" data-s="%d"><p class="pr-frage">%s</p><p class="pr-antwort"><b>%s:</b> %s</p></li>' % (i + 1, e(f), e(t), e(a))
                       for i, (f, t, a) in enumerate(SCHRITTE))

    M1 = ('<table class="pr-tabelle ed-m1"><thead><tr><th scope="col">Getränk</th><th scope="col">Menge</th><th scope="col">Koffein pro 100 ml</th></tr></thead><tbody>'
          '<tr><th scope="row">Monster Energy</th><td>500 ml</td><td>32 mg</td></tr>'
          '<tr><th scope="row">Club-Mate</th><td>500 ml</td><td>20 mg</td></tr>'
          '<tr><th scope="row">fritz-kola</th><td>330 ml</td><td>25 mg</td></tr></tbody></table>')

    stimmen = "".join('<button type="button" class="pr-stimme"><b>0</b><span>%s</span></button>' % t for t in ("½ Liter", "1 Liter", "2 Liter", "4 Liter"))
    strich = "".join('<div class="pr-strich-feld"><button type="button" class="pr-strich-plus"><b>0</b><span>%s</span></button>'
                     '<button type="button" class="pr-strich-minus" aria-label="Einen Strich zurück bei %s">−</button></div>' % (n, n)
                     for n in ("Monster Energy", "Club-Mate", "fritz-kola"))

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

        '<section class="pr-folie" aria-label="Fragen entwickeln">' + kopfzeile("Fragen", 3, "alle") +
        '<h2>Welche Fragen stellen sich euch?</h2>'
        '<div class="pr-fragenfeld" data-fragenfeld><p class="pr-impulsfrage" data-impulse="Was fällt euch auf?|Was wollt ihr über die drei Getränke wissen?|Was müsste man vergleichen?|Welche Frage stellt sich euch?">Was fällt euch auf?</p>'
        '<button type="button" class="knopf" data-impuls-weiter>Nächster Impuls</button>'
        '<form class="pr-frage-neu" data-frage-form><label for="pr-frage-ein" class="vh">Frage eintippen</label><input id="pr-frage-ein" type="text" autocomplete="off" placeholder="Frage eintippen"><button type="submit" class="knopf voll">Dazu</button></form>'
        '<ol class="pr-fragen" data-fragen></ol><p class="pr-tipp">Fragestarter: Wie viel …? Welches …? Ab wann …? Tippe eine Frage an. Sie wird eure Frage für heute.</p></div></section>',

        '<section class="pr-folie" aria-label="Erarbeitung">' + kopfzeile("Erarbeitung", 15, "allein, dann zu zweit") +
        '<h2>Wie viel Koffein steckt drin?</h2><div class="ed-arbeit"><div>'
        '<p class="ed-mk">M1 Das steht auf dem Etikett</p>' + M1 +
        '<p class="ed-quelle">Herstellerangaben, Stand Dezember 2026. Prüft auf euren Getränken nach.</p>'
        '<p class="ed-mk">M2 Der Richtwert</p><p class="ed-m2">Für Jugendliche gilt: Bis zu <b>3 mg Koffein pro kg Körpergewicht</b> am Tag sind unbedenklich. '
        'Eine Person wiegt 50 kg. Ihr <b>Richtwert</b> liegt bei <b>150 mg</b> am Tag.</p>'
        '<p class="ed-quelle">Nach BfR, Fragen und Antworten zu Koffein, und EFSA (2015).</p></div><div>'
        + auftrag(1, "<b>Berechne</b> das Koffein pro Getränk in mg.", "●○○ E", klein=True)
        + auftrag(2, "<b>Vergleiche</b> jedes Getränk mit 150 mg. <b>Ordne</b> die Getränke von wenig zu viel Koffein.", "●●○ F", klein=True)
        + auftrag(3, "<b>Entscheide</b>, welches Getränk du einer Person mit 50 kg am ehesten empfiehlst. <b>Begründe</b> mit deinen Zahlen.", "●●○ F", klein=True) +
        '<p class="pr-hilfe ed-hilfe">M1 und M2 werden vorgelesen. Rechenweg: 500 ml sind 5 × 100 ml, also 5 × 32 mg.<br>Satzbausteine: Ich empfehle …, weil es nur … mg hat. · … liegt über dem Richtwert.</p>'
        '</div></div></section>',

        '<section class="pr-folie pr-aufbau" aria-label="Sicherung: Koffein pro Getränk" data-aufbau data-stand="0">' + kopfzeile("Sicherung", 4, "alle, am Board") +
        '<h2>Schritt für Schritt</h2><div class="pr-aufbau-raster ed-aufbau">' + SVG + '<ol class="pr-schritte">' + schritte + '</ol></div>'
        '<p class="pr-nachweis">Eigene Darstellung nach den Herstellerangaben in M1. Richtwert für eine Person mit 50 kg.</p></section>',

        '<section class="pr-folie" aria-label="Sicherung: Was empfehlt ihr?">' + kopfzeile("Sicherung", 3, "alle") +
        '<h2>Was empfehlt ihr?</h2>'
        + auftrag(1, "<b>Nenne</b> deine Empfehlung für die Person mit 50 kg. Die Klasse zählt mit.", klein=True) +
        '<div class="pr-strich" data-strich>' + strich + '</div>'
        '<p class="pr-merk pr-merk-luecken"><b>Achtung</b>: Pro 100 ml hat die Kola ' + luecke("mehr") + ' Koffein als die Mate. '
        'Die Flasche ist aber ' + luecke("kleiner") + '. Entscheidend ist die ' + luecke("Gesamtmenge") + '.</p>'
        '<p class="pr-tipp">Tippe ein Feld an, dann erscheint das Wort. <b>Prüfe</b> deine Rechnung im Heft.</p></section>',

        '<section class="pr-folie" aria-label="Exit-Ticket und Tombola">' + kopfzeile("Exit-Ticket", 4, "allein") +
        '<h2>Zurück zu unserer Frage</h2><p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>'
        '<div class="ed-exit"><div>'
        + auftrag(1, "<b>Vervollständige</b> den Satz auf deinem Los. Schreibe deinen Namen dazu.", "●●○ F") +
        '<div class="ed-los"><p>Ich empfehle für 50 kg am ehesten <i></i>,</p><p>weil <i class="lang"></i>.</p><p>Name: <i></i></p></div></div>'
        '<div class="pr-hilfe ed-tombola"><p><b>So läuft die Tombola</b></p><p>Jedes vollständige Los kommt in die Lostrommel. Auf der nächsten Folie ziehen wir 3 Lose. '
        'Es zählt, dass du mitmachst, nicht, was du empfiehlst.</p><p>Die Gewinner nehmen ihr Getränk mit nach Hause. In der Schule wird es nicht getrunken.</p></div></div></section>',

        TOMBOLA,

        '<section class="pr-folie pr-titelfolie pr-titel-bild" aria-label="Schluss"><div><p class="pr-phase"><span>Abschluss</span></p>'
        '<h1>Schöne Ferien</h1><p class="pr-lead">Koffein steckt auch in Kaffee, Cola, Eistee und Schokolade. Alles zählt zum Richtwert dazu.</p></div>'
        + figur("pr-titel-foto") + '</section>',
    ]


STIL = """<style>
/* Nur für diese Stunde. Farben aus garden.css. */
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
.ed-exit{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);grid-gap:40px;align-items:start;margin-top:10px}
.ed-los{border:2px dashed var(--color-ink);padding:14px 20px;font-size:24px;line-height:1.5;margin-top:10px}
.ed-los p{margin:0 0 8px}
.ed-los i{display:inline-block;min-width:200px;border-bottom:2px solid var(--color-muted)}
.ed-los i.lang{min-width:420px}
.ed-tombola{font-size:21px;margin-top:0}
.ed-tombola p{margin:0 0 8px}
.ed-tb{display:grid;grid-template-columns:440px minmax(0,1fr);grid-gap:44px;align-items:start;margin-top:6px}
.ed-rad-feld{position:relative;width:440px;height:440px}
.ed-rad{width:440px;height:440px;-webkit-transform:rotate(0deg);transform:rotate(0deg)}
.ed-rad.dreht{-webkit-transition:-webkit-transform 4.2s cubic-bezier(.15,.7,.2,1);transition:transform 4.2s cubic-bezier(.15,.7,.2,1)}
.ed-rad-svg{width:440px;height:440px;display:block}
.ed-seg path{stroke:#F3F5E9;stroke-width:3}
.ed-seg text{font-family:var(--font-body);font-size:24px;font-weight:700}
.ed-seg-m path{fill:#14201A}.ed-seg-m text{fill:#7CD957}
.ed-seg-c path{fill:#E8B33A}.ed-seg-c text{fill:#3A2A08}
.ed-seg-f path{fill:#FFFFFF}.ed-seg-f text{fill:#111111}
.ed-seg.weg path{fill:#C9CCBF}.ed-seg.weg text{fill:#6A7066;text-decoration:line-through}
.ed-rad-rand{fill:none;stroke:#072311;stroke-width:6}
.ed-rad-mitte{fill:#072311}
.ed-zeiger{position:absolute;left:50%;top:-14px;margin-left:-20px;width:0;height:0;border-left:20px solid transparent;border-right:20px solid transparent;border-top:42px solid #B2182B;z-index:2}
.ed-ansage{font-family:var(--font-display);font-size:34px;line-height:1.25;min-height:130px;margin:0 0 14px;color:var(--color-ink)}
.ed-ansage.gewinn{-webkit-animation:ed-pop .6s ease-out;animation:ed-pop .6s ease-out}
.ed-ansage.trommel{-webkit-animation:ed-wackel .25s linear infinite;animation:ed-wackel .25s linear infinite}
.ed-knoepfe{margin:0 0 18px}
.ed-knopf{font:inherit;font-size:26px;font-weight:700;padding:14px 28px;border:0;background:#1F6A19;color:#FFFFFF;cursor:pointer;touch-action:manipulation;-webkit-user-select:none;user-select:none}
.ed-knopf[disabled]{background:#8A9584;cursor:default}
.ed-knopf-klein{font:inherit;font-size:18px;padding:12px 16px;margin-left:12px;border:2px solid #4D5D4C;background:transparent;color:#4D5D4C;cursor:pointer;touch-action:manipulation}
.ed-preise{list-style:none;margin:0 0 14px;padding:0;display:grid;grid-template-columns:repeat(3,1fr);grid-gap:14px}
.ed-preis{display:flex;align-items:center;border:2px solid #BFC6B0;padding:8px;background:#FFFFFF}
.ed-preis-bild{flex:0 0 46px;width:46px;height:92px;background-image:url(../bilder/getraenke.webp);background-size:138px 92px;background-repeat:no-repeat;margin-right:10px}
.ed-bild-monster{background-position:0 0}.ed-bild-mate{background-position:50% 0}.ed-bild-fritz{background-position:100% 0}
.ed-preis-text{display:flex;flex-direction:column;font-size:19px;line-height:1.25}
.ed-preis-text small{font-size:16px;color:#4D5D4C}
.ed-preis.gewonnen{border-color:#072311;background:#E4EBD2}
.ed-preis.gewonnen small{color:#072311;font-weight:700}
.ed-regel{font-size:18px;color:#4D5D4C;margin:0;max-width:36em}
.ed-konfetti{position:absolute;left:0;top:0;width:440px;height:440px;pointer-events:none;overflow:visible}
.ed-konfetti i{position:absolute;left:210px;top:200px;width:12px;height:18px;opacity:1;-webkit-transition:-webkit-transform 1.5s ease-out,opacity 1.5s ease-in;transition:transform 1.5s ease-out,opacity 1.5s ease-in}
@-webkit-keyframes ed-pop{0%{-webkit-transform:scale(.6)}70%{-webkit-transform:scale(1.08)}100%{-webkit-transform:scale(1)}}
@keyframes ed-pop{0%{transform:scale(.6)}70%{transform:scale(1.08)}100%{transform:scale(1)}}
@-webkit-keyframes ed-wackel{0%,100%{-webkit-transform:translateX(0)}50%{-webkit-transform:translateX(3px)}}
@keyframes ed-wackel{0%,100%{transform:translateX(0)}50%{transform:translateX(3px)}}
@media (prefers-reduced-motion: reduce){.ed-rad.dreht{-webkit-transition:none;transition:none}.ed-ansage.trommel,.ed-ansage.gewinn{-webkit-animation:none;animation:none}.ed-konfetti{display:none}}
</style>
<script>
/* Tombola: kein Speichern, keine Namen. ES5 für ältere Board-Browser. */
document.addEventListener("DOMContentLoaded", function () {
  var f = document.querySelector("[data-tombola]"); if (!f) return;
  var rad = f.querySelector("[data-rad]"), ansage = f.querySelector("[data-ansage]"), knopf = f.querySelector("[data-ziehen]");
  var konf = f.querySelector("[data-konfetti]"), segs = f.querySelectorAll(".ed-seg");
  var ruhig = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var NAMEN = { monster: "Monster Energy", mate: "Club-Mate", fritz: "fritz-kola" };
  var SPRUCH = {
    monster: "Denk an den Richtwert: lieber teilen als allein austrinken.",
    mate: "Eine Flasche liegt unter dem Richtwert, zwei nicht mehr.",
    fritz: "Die kleinste Flasche, aber pro 100 ml mehr Koffein als die Mate."
  };
  var winkel = 0, gezogen = [], laeuft = false, ton = null;
  function sag(t, k) { ansage.className = "ed-ansage" + (k ? " " + k : ""); ansage.innerHTML = t; }
  function trommel(ms) {
    try {
      var AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
      ton = ton || new AC(); if (ton.resume) ton.resume();
      var t0 = ton.currentTime, n = Math.floor(ms / 70);
      for (var i = 0; i < n; i++) {
        var o = ton.createOscillator(), g = ton.createGain();
        o.type = "triangle"; o.frequency.value = 90 + Math.random() * 30;
        var t = t0 + i * 0.07, v = 0.15 + 0.25 * (i / n);
        g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(0.001, t + 0.06);
        o.connect(g); g.connect(ton.destination); o.start(t); o.stop(t + 0.07);
      }
      var b = ton.createOscillator(), bg = ton.createGain(), te = t0 + ms / 1000;
      b.type = "sine"; b.frequency.value = 70; bg.gain.setValueAtTime(0.6, te); bg.gain.exponentialRampToValueAtTime(0.001, te + 0.5);
      b.connect(bg); bg.connect(ton.destination); b.start(te); b.stop(te + 0.5);
    } catch (e) {}
  }
  function fanfare() {
    try {
      if (!ton) return; var t0 = ton.currentTime, nt = [523, 659, 784, 1047];
      for (var i = 0; i < nt.length; i++) {
        var o = ton.createOscillator(), g = ton.createGain(), t = t0 + i * 0.12;
        o.type = "square"; o.frequency.value = nt[i]; g.gain.setValueAtTime(0.08, t); g.gain.exponentialRampToValueAtTime(0.001, t + (i === 3 ? 0.6 : 0.15));
        o.connect(g); g.connect(ton.destination); o.start(t); o.stop(t + 0.7);
      }
    } catch (e) {}
  }
  function konfetti() {
    if (ruhig) return; konf.innerHTML = "";
    var farben = ["#7CD957", "#E8B33A", "#B2182B", "#1F6A19", "#2166AC", "#072311"];
    for (var i = 0; i < 46; i++) {
      var s = document.createElement("i"), a = Math.random() * Math.PI * 2, r = 160 + Math.random() * 220;
      s.style.background = farben[i % farben.length];
      s.setAttribute("data-z", "translate(" + Math.round(Math.cos(a) * r) + "px," + Math.round(Math.sin(a) * r - 60) + "px) rotate(" + Math.round(360 + Math.random() * 360) + "deg)");
      konf.appendChild(s);
    }
    void konf.offsetWidth;
    var st = konf.querySelectorAll("i");
    for (i = 0; i < st.length; i++) { st[i].style.transform = st[i].style.webkitTransform = st[i].getAttribute("data-z"); st[i].style.opacity = "0"; }
    setTimeout(function () { konf.innerHTML = ""; }, 2200);
  }
  function frei() {
    var l = [];
    for (var i = 0; i < segs.length; i++) if (gezogen.indexOf(segs[i].getAttribute("data-getraenk")) < 0) l.push(i);
    return l;
  }
  function drehen() {
    var l = frei(), idx = l[Math.floor(Math.random() * l.length)], g = segs[idx].getAttribute("data-getraenk");
    /* Segment idx liegt bei idx*60 Grad; damit es oben unter dem Zeiger steht: Rad um -idx*60 drehen (plus Zufall im Segment). */
    var ziel = (360 - idx * 60 + (Math.random() * 36 - 18)) % 360;
    var aktuell = ((winkel % 360) + 360) % 360, plus = ziel - aktuell; if (plus < 0) plus += 360;
    winkel += 5 * 360 + plus;
    sag("Das Rad dreht sich …", "trommel");
    var fertig = false;
    function ende() {
      if (fertig) return; fertig = true;
      gezogen.push(g);
      for (var i = 0; i < segs.length; i++) if (segs[i].getAttribute("data-getraenk") === g) segs[i].setAttribute("class", segs[i].getAttribute("class") + " weg");
      var k = f.querySelector('[data-preis="' + g + '"]'); k.className += " gewonnen"; k.querySelector("small").textContent = "Gewinn " + gezogen.length;
      fanfare(); konfetti();
      sag("Gewinn " + gezogen.length + ": <b>" + NAMEN[g] + "</b>! " + SPRUCH[g], "gewinn");
      laeuft = false;
      if (gezogen.length < 3) { knopf.disabled = false; knopf.textContent = "Nächste Ziehung"; }
      else { knopf.textContent = "Alles verlost"; }
    }
    if (ruhig) { rad.style.transform = rad.style.webkitTransform = "rotate(" + winkel + "deg)"; ende(); return; }
    rad.className = "ed-rad dreht";
    rad.style.transform = rad.style.webkitTransform = "rotate(" + winkel + "deg)";
    rad.addEventListener("transitionend", ende); rad.addEventListener("webkitTransitionEnd", ende);
    setTimeout(ende, 4600);
  }
  knopf.addEventListener("click", function () {
    if (laeuft || gezogen.length >= 3) return; laeuft = true; knopf.disabled = true;
    var nr = gezogen.length + 1;
    sag("Ziehung " + nr + ": Zieh jetzt ein Los aus der Trommel und lies den Namen laut vor!", "trommel");
    var ms = ruhig ? 400 : 2800; trommel(ms);
    setTimeout(drehen, ms);
  });
  f.querySelector("[data-neu]").addEventListener("click", function () {
    if (laeuft) return; gezogen = []; winkel = 0;
    rad.className = "ed-rad"; rad.style.transform = rad.style.webkitTransform = "rotate(0deg)";
    for (var i = 0; i < segs.length; i++) segs[i].setAttribute("class", segs[i].getAttribute("class").replace(/ weg/g, ""));
    var k = f.querySelectorAll(".ed-preis");
    for (i = 0; i < k.length; i++) { k[i].className = "ed-preis"; k[i].querySelector("small").textContent = "noch im Topf"; }
    knopf.disabled = false; knopf.textContent = "Ziehung starten";
    sag("Wer zieht das erste Los? Tippe auf <b>Ziehung starten</b>.");
  });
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
  ["Gesamtmenge", "Wie viel Koffein in der ganzen Flasche oder Dose steckt", "Ge-samt-men-ge"]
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
