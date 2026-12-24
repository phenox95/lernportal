#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Fotosynthese 4, das Laubblatt. Schreibt ../praesentation/index.html
Blattquerschnitt und Seerose: tools/zelle-bilder/blattschnitt.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

STIL = """
.f4-anf { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 14px 24px; margin-bottom: 14px; }
.f4-anf > div { padding: 12px 18px 14px; background: var(--color-paper-2); }
.f4-anf p { margin: 0 0 8px; font-size: 21px; line-height: 1.3; }
.f4-anf .ub-ziel { display: block; min-height: 50px; background: #fff; }
.f4-num text, .f4-num tspan { font-family: Andika, sans-serif; }
.f4-licht { position: relative; }
.f4-licht > img { display: block; width: 100%; height: auto; }
.f4-licht i { position: absolute; left: 0; height: 15%; width: 0; background: rgba(242, 178, 27, .82); -webkit-transition: width .9s ease; transition: width .9s ease; }
.f4-licht.an i { width: var(--w); }
.f4-licht b { position: absolute; left: 10px; padding: 1px 8px; background: rgba(255, 255, 255, .9); font-size: 18px; }
.f4-ort { fill: transparent; cursor: pointer; }
.f4-ort.gut { fill: rgba(31, 106, 25, .3); }
.f4-tafel .pr-schritt { font-size: 21px; }
.f4-tafel .pr-schritte { margin: 0; }
.pr-folie .f4-tafel .pr-schritt .pr-antwort { padding: 7px 14px; }
.pr-folie .f4-tafel .pr-schritt { margin: 0 0 6px; padding: 0; line-height: 1.28; }
.pr-folie .f4-tafel .pr-schritt p { margin: 0; font-size: 20px; line-height: 1.26; }
@-webkit-keyframes f4strahl { to { stroke-dashoffset: -26; } }
@keyframes f4strahl { to { stroke-dashoffset: -26; } }
.f4-strahl { stroke-dasharray: 16 10; -webkit-animation: f4strahl 1s linear infinite; animation: f4strahl 1s linear infinite; }
.f4-see svg { display: block; width: 100%; height: auto; }
.f4-see [data-teil] { display: none; }
.f4-see [data-teil].an { display: block; }
.f4-fotos img { height: 170px !important; object-fit: cover; }
.pr-dunkel .ub-lupe img:nth-child(3) { object-position: 50% 6%; }
.f4-text { min-height: 56px; margin: 8px 0 0; font-size: 21px; font-weight: 700; line-height: 1.3; }
.f4-see .knopf[disabled] { opacity: .45; cursor: default; }
@media (prefers-reduced-motion: reduce) { .f4-strahl { -webkit-animation: none; animation: none; } }
"""
SCHRIFT = 'font-family="Andika, sans-serif" font-size="22" font-weight="700" fill="#1b241d"'
SCHICHTEN = (("Kutikula", 742, 36, 20), ("obere Epidermis", 742, 62, 74), ("Palisadengewebe", 742, 150, 150), ("Schwammgewebe", 286, 224, 210), ("Leitbündel", 336, 270, 280), ("untere Epidermis", 742, 352, 356), ("Spaltöffnung", 560, 368, 412))


def schnitt(name, namen="", drauf=""):
    """Blattquerschnitt mit Linien. namen: "" nur Linien, "num" Nummern, "text" Namen"""
    aus = ""
    for i, (n, x, y, ey) in enumerate(SCHICHTEN):
        rechts = x > 600
        ex = 776 if rechts else 224
        weg = "M%d %d V%d H%d" % (x, y, ey, ex) if n == "Spaltöffnung" else "M%d %d L%d %d" % (x, y, ex, ey)
        aus += '<path d="%s" fill="none" stroke="#fff" stroke-width="5" opacity=".8"/><path d="%s" fill="none" stroke="#1b241d" stroke-width="2.4"/><circle cx="%d" cy="%d" r="4.5" fill="#1b241d" stroke="#fff" stroke-width="1.5"/>' % (weg, weg, x, y)
        if namen == "num":
            aus += '<circle cx="%d" cy="%d" r="19" fill="#fff" stroke="#1b241d" stroke-width="2.4"/><text x="%d" y="%d" text-anchor="middle" %s>%d</text>' % (ex + (19 if rechts else -19), ey, ex + (19 if rechts else -19), ey + 8, SCHRIFT, i + 1)
        elif namen == "text":
            aus += '<text x="%d" y="%d" text-anchor="%s" %s>%s</text>' % (ex + (8 if rechts else -8), ey + 8, "start" if rechts else "end", SCHRIFT, n)
    return '<svg viewBox="0 0 1000 440" role="img" aria-label="%s"><image href="bilder/blattschnitt.webp" x="250" y="32" width="500" height="342"/>%s%s</svg>' % (name, aus, drauf)


def wandern(form, wege, dauer):
    """Teilchen laufen auf Wegen. form: SVG um 0,0"""
    return "".join('<g>%s<animateMotion dur="%ss" begin="-%.2fs" repeatCount="indefinite" path="%s"/></g>' % (form, dauer, i * dauer / len(wege), w) for i, w in enumerate(wege))


CO2 = '<rect x="-8" y="-8" width="16" height="16" fill="#F2B21B" stroke="#1b241d" stroke-width="2"/>'
O2 = '<circle r="9" fill="#fff" stroke="#1b241d" stroke-width="2.4"/>'
H2O = '<path d="M0 -12 C6 -4 8 1 8 4 A8 8 0 0 1 -8 4 C-8 1 -6 -4 0 -12Z" fill="#2F80ED" stroke="#fff" stroke-width="2"/>'
ZUCKER = '<path d="M-9 -5 L0 -10 L9 -5 V5 L0 10 L-9 5Z" fill="#D9541E" stroke="#fff" stroke-width="2"/>'
STRAHL = "".join('<path class="f4-strahl" d="M%d 0 L%d 138" stroke="#F4B400" stroke-width="8"/><path d="M-13 -7 L13 -7 L0 16Z" fill="#F4B400" transform="translate(%d 142) rotate(9)"/>' % (x, x - 22, x - 23) for x in (330, 430, 530, 630, 725))
ORTE = "".join('<%s class="f4-ort" data-ort="%s" %s/>' % (f, n, a) for f, n, a in (
    ("rect", "Kutikula", 'x="250" y="4" width="500" height="38"'), ("rect", "obere Epidermis", 'x="250" y="42" width="500" height="38"'), ("rect", "Palisadengewebe", 'x="250" y="80" width="500" height="126"'), ("rect", "Schwammgewebe", 'x="250" y="206" width="500" height="129"'),
    ("rect", "untere Epidermis", 'x="250" y="335" width="500" height="40"'), ("circle", "Leitbündel", 'cx="372" cy="268" r="48"'), ("rect", "Spaltöffnung", 'x="522" y="326" width="76" height="60"')))
TAFEL = schnitt("Tafelbild: Blattquerschnitt mit Namen und den Wegen von Licht, Kohlenstoffdioxid, Sauerstoff, Wasser und Zucker", "text",
                "".join('<g class="pr-s" data-s="%d">%s</g>' % (i + 1, g) for i, g in enumerate((
                    STRAHL, wandern(CO2, ("M540 436 L558 380 L560 330 C560 280 540 240 500 190", "M580 436 L562 380 L560 330 C580 280 640 250 660 190", "M560 438 L560 380 L560 330 C540 290 470 270 460 190", "M560 438 L560 330 C566 280 590 240 590 190"), 4),
                    wandern(O2, ("M640 180 C640 250 580 280 560 330 L560 380 L590 436", "M480 180 C480 250 540 280 560 330 L560 380 L530 436", "M560 180 C566 250 556 280 560 330 L560 436", "M700 180 C690 260 590 280 560 330 L562 380 L600 436"), 4),
                    wandern(H2O, ("M364 250 C340 220 322 200 312 150", "M372 248 C376 210 392 190 392 140", "M380 250 C420 220 460 200 470 150"), 3), wandern(ZUCKER, ("M312 140 C320 200 350 230 366 284", "M412 140 C410 200 390 230 378 284", "M490 140 C470 220 410 240 384 284"), 3),
                    '<rect x="246" y="28" width="508" height="15" rx="5" fill="none" stroke="#C97B00" stroke-width="6"/>'))) + ORTE)
DONOW = ('<svg viewBox="0 0 900 400" role="img" aria-label="Schema: drei Pfeile führen zu einer Pflanze, zwei Pfeile führen heraus, nummeriert 1 bis 5"><image href="../../bilder/minze.webp" x="318" y="30" width="264" height="327"/>'
         + "".join('<path d="M%d %d L%d %d" stroke="#1b241d" stroke-width="5"/><path d="M-20 -11 L0 0 L-20 11Z" fill="#1b241d" transform="translate(%d %d) rotate(%d)"/><circle cx="%d" cy="%d" r="18" fill="#fff" stroke="#1b241d" stroke-width="2.5"/><text x="%d" y="%d" text-anchor="middle" %s>%d</text>'
                   % (x1, y1, x2 - (x2 > x1) * 10, y2, x2, y2, w, (x1 + x2) // 2, (y1 + y2) // 2, (x1 + x2) // 2, (y1 + y2) // 2 + 8, SCHRIFT, i + 1) for i, (x1, y1, x2, y2, w) in enumerate(((234, 60, 366, 100, 17), (234, 180, 330, 180, 0), (234, 330, 350, 290, -19), (530, 100, 662, 60, -17), (560, 290, 662, 330, 21))))
         + '<text x="450" y="392" text-anchor="middle" %s>Fotosynthese in den Blättern</text></svg>' % SCHRIFT)


def seerose(kz, name, unten, wege, dauer, hinweis=""):
    """Schwimmblatt im Querschnitt zwischen Luft und Wasser"""
    sx, sy = (670, 178) if not unten else (670, 366)
    return ('<svg viewBox="0 0 880 500" role="img" aria-label="%s"><defs><linearGradient id="f4l%s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#CFE6F0"/><stop offset="1" stop-color="#F2F8F8"/></linearGradient><linearGradient id="f4w%s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#5FA3B0"/><stop offset="1" stop-color="#1F5A68"/></linearGradient></defs>'
            '<rect width="880" height="360" fill="url(#f4l%s)"/><rect y="352" width="880" height="148" fill="url(#f4w%s)"/><path d="M0 352 H60 M820 352 H880" stroke="#fff" stroke-width="3"/><image href="bilder/seerose-%s.webp" x="60" y="150" width="760" height="230"/>%s'
            '<g font-family="Andika, sans-serif" font-size="26" font-weight="700"><text x="24" y="%d" fill="#1b241d">Luft</text><text x="24" y="462" fill="#fff">Wasser</text><path d="M620 %d L%d %d" stroke="%s" stroke-width="3"/><text x="%d" y="%d" fill="%s">Spaltöffnung</text>%s</g></svg>'
            % ((name,) + (kz,) * 4 + ("unten" if unten else "oben", wandern(CO2, wege, dauer) if wege else "", 116 if kz == "b" else 44, sy - 30 if not unten else sy + 18, sx + 10, 96 if not unten else 424, "#1b241d" if not unten else "#fff", sx + 14, 92 if not unten else 442, "#1b241d" if not unten else "#fff", hinweis)))


FOLIEN = [
    titel(R.PHASE, "Das Laubblatt", "Fotosynthese, Teil 4: Bau und Funktion", R.FOTOS.figur("blatt", "Ein großes grünes Blatt mit Blattadern", "Ein Laubblatt.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, im Heft"), "Was geht hinein, was kommt heraus?", '<div data-ablegen>' + R.zwei(R.ueber(DONOW, (("Licht|Kohlenstoffdioxid|Wasser", 1, 15, 24.5), ("Licht|Kohlenstoffdioxid|Wasser", 1, 45, 24.5), ("Licht|Kohlenstoffdioxid|Wasser", 1, 82.5, 24.5), ("Sauerstoff|Traubenzucker", 74, 15, 24.5), ("Sauerstoff|Traubenzucker", 74, 82.5, 24.5))),
          auftrag(1, "<b>Beschrifte</b> die Pfeile 1 bis 5 im Heft.", "●○○ D") + '<p class="pr-tipp">Danach prüfen wir hier gemeinsam.</p>' + R.vorrat("Sauerstoff", "Wasser", "Licht", "Traubenzucker", "Kohlenstoffdioxid") + R.knoepfe(True), "800px minmax(0,1fr)") + '</div>' + R.nachweis("minze"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle, wir sehen genau hin"), "Ein Blatt, ganz nah", R.zwei(R.lupe(((R.FOTOS.img("blatt", "Ein großes grünes Blatt"), "52% 52%"), (R.FOTOS.img("blattadern", "Blattadern unter dem Mikroskop"), "50% 50%"), (R.FOTOS.img("blattquerschnitt", "Querschnitt durch ein Blatt unter dem Mikroskop: durchsichtige und grüne Schichten übereinander"), "50% 50%")),
          ("Ein Laubblatt", "Blattadern, von oben", "Das Blatt durchgeschnitten, stark vergrößert"), "Vergrößerung", "height:425px"), '<p style="font-size:28px">Ein Laubblatt ist nur etwa <b>0,2 mm</b> dick.</p><p class="pr-tipp">Zieh den Regler langsam nach rechts.</p>', "760px minmax(0,1fr)") + R.nachweis("blatt", "blattadern", "blattquerschnitt"), "ge-dicht pr-dunkel"),

    fragenfeld(0, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]),

    folie("M1 und M2", kopfzeile("Erarbeitung 1, M1 und M2", 10, "allein, Arbeitsblatt Seite 1"), "Der Aufbau des Laubblatts", R.zwei(R.lesetext(("Ein Laubblatt ist sehr dünn. Trotzdem besteht es aus mehreren Schichten. Ganz oben liegt die <b>Kutikula</b> (1). Sie ist eine Wachsschicht und hält Wasser im Blatt. Darunter liegt die <b>obere Epidermis</b> (2). Sie ist durchsichtig.",
          "Dann folgt das <b>Palisadengewebe</b> (3). Seine Zellen sind lang und stehen dicht nebeneinander. Sie enthalten sehr viele Chloroplasten. Darunter liegt das <b>Schwammgewebe</b> (4). Zwischen seinen Zellen sind viele Hohlräume mit Luft. Das <b>Leitbündel</b> (5) durchzieht das Blatt. Es transportiert Wasser und Zucker.",
          "Unten liegt die <b>untere Epidermis</b> (6). In ihr sitzen die <b>Spaltöffnungen</b> (7). Sie sind kleine Öffnungen."), "M1", "Eigener Text nach gängigen Sachdarstellungen."),
          R.weiss(schnitt("M2: Blattquerschnitt mit den Nummern 1 bis 7", "num")) + '<div style="height:10px"></div>' + auftrag("A1", "<b>Markiere</b> in jedem Absatz von M1 ein bis zwei Schlüsselwörter.", "●○○ D") + auftrag("A2", "<b>Beschrifte</b> den Blattquerschnitt in M2. Schreibe zu jeder Nummer den passenden Namen.", "●○○ D") + '<p class="pr-hilfe"><b>Wortspeicher:</b> Ku-ti-ku-la · o-be-re Epi-der-mis · Pa-li-sa-den-ge-we-be · Schwamm-ge-we-be · Leit-bün-del · un-te-re Epi-der-mis · Spalt-öff-nung</p>', "minmax(0,1fr) 590px"), "ge-dicht"),

    folie("Bau und Aufgabe", kopfzeile("Erarbeitung 2", 7, "zu zweit, Arbeitsblatt Seite 2"), "Welche Schicht löst welche Aufgabe?", '<div data-ablegen>' + auftrag("A3", "<b>Ordne</b> jeder Anforderung die passende Schicht zu. Schreibe den Namen der Schicht auf die Linie.", "●●○ E") + '<p class="pr-tipp" style="margin:0 0 10px">Manchmal passen zwei Schichten. Erst auf dem Arbeitsblatt arbeiten, dann hier prüfen.</p><div class="f4-anf">' +
          "".join('<div><p><b>%s)</b> %s</p>%s</div>' % (b, t, R.ziel(ok, "Schicht zu " + b)) for b, t, ok in (("a", "Das Licht muss zu den Chloroplasten kommen.", "Palisadengewebe|obere Epidermis"), ("b", "Kohlenstoffdioxid muss ins Blatt gelangen. Sauerstoff muss hinaus.", "Spaltöffnung|Schwammgewebe"), ("c", "Wasser und Zucker müssen transportiert werden.", "Leitbündel"), ("d", "Das Blatt darf nicht austrocknen.", "Kutikula|obere Epidermis|untere Epidermis"))) +
          '</div>' + R.vorrat("Leitbündel", "Kutikula", "Spaltöffnung", "Palisadengewebe", "untere Epidermis", "Schwammgewebe", "obere Epidermis") + R.knoepfe(True) + '</div>', "ge-dicht"),

    folie("Begründen", kopfzeile("Erarbeitung 2", 5, "zu zweit, Arbeitsblatt Seite 2"), "Warum liegt das Palisadengewebe oben?", R.zwei(auftrag("A4", "<b>Begründe</b>, warum das Palisadengewebe oben im Blatt liegt.", "●●○ E") + '<p class="pr-hilfe"><b>Satzanfang:</b> Das Palisadengewebe liegt oben, weil …</p><p class="pr-hilfe" style="margin-top:12px"><b>Denk an:</b> Woher kommt das Licht? Wo sind die meisten Chloroplasten?</p>' + R.kurz("Das Palisadengewebe liegt oben, weil dort am meisten Licht ankommt. Seine Zellen haben sehr viele Chloroplasten. So nutzt das Blatt viel Licht für die Fotosynthese.", "Lösung A4 zeigen"),
          '<p style="margin:0 0 8px;font-size:21px"><b>Hilfe:</b> Wie viel Licht kommt in jeder Schicht an?</p><div class="f4-licht" id="f4li"><img src="bilder/blattschnitt.webp" width="1500" height="1026" alt="Blattquerschnitt: oben die Epidermis, dann Palisadengewebe, Schwammgewebe und untere Epidermis">' + "".join('<i style="top:%s%%;height:%s%%;--w:%d%%"></i><b style="top:%s%%">%s</b>' % (o, h, w, m, n) for n, o, h, w, m in (("obere Epidermis", 2.5, 11, 96, 4.5), ("Palisadengewebe", 15, 34, 70, 29), ("Schwammgewebe", 51, 37, 24, 66), ("untere Epidermis", 89.5, 9.5, 8, 90.5))) +
          '</div><div class="ub-knoepfe" style="margin-top:10px"><button type="button" class="knopf" id="f4lz" aria-pressed="false">Licht zeigen</button></div><p class="pr-tipp" style="margin:4px 0 0">Modell, keine Messwerte: Licht wird auf dem Weg nach unten weniger.</p>', "minmax(0,1fr) 560px"), "ge-dicht"),

    folie("Prüfe dich", kopfzeile("Sicherung", 2, "alle"), "Beschrifte den Blattquerschnitt", '<div data-ablegen>' + auftrag(1, "<b>Beschrifte</b> die Schichten des Blattes.", "●○○ D") + R.zwei(R.ueber(schnitt("Blattquerschnitt ohne Namen"), tuple((n, 78.2 if x > 600 else 0.4, ey / 4.4, 21.4) for n, x, y, ey in SCHICHTEN)), R.vorrat("Schwammgewebe", "Spaltöffnung", "Kutikula", "Leitbündel", "obere Epidermis", "Palisadengewebe", "untere Epidermis") + R.knoepfe(True), "850px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Tafelbild", kopfzeile("Sicherung, Tafelbild", 4, "am Board tippen, Hefteintrag"), "Was passiert wo im Blatt?", '<div class="f4-tafel">' + R.zwei(R.weiss(TAFEL) + '<p class="ub-stand" id="f4st" role="status" style="min-height:30px;margin:8px 0 0"></p><p class="pr-tipp" style="margin:4px 0 0">Erst die Frage, dann tippt jemand die Stelle an. Kreis: Sauerstoff. Quadrat: Kohlenstoffdioxid. Tropfen: Wasser. Sechseck: Zucker.</p>',
          '<ol class="pr-schritte">' + "".join('<li class="pr-schritt" data-s="%d" data-ok="%s"><p class="pr-frage">%s</p><p class="pr-antwort">%s</p></li>' % (i + 1, ok, f, a) for i, (f, ok, a) in enumerate((
              ("Wo trifft das Licht auf die meisten Chloroplasten?", "Palisadengewebe", "<b>Licht</b> geht durch die durchsichtige obere Epidermis. Es trifft auf das <b>Palisadengewebe</b> mit vielen Chloroplasten."), ("Wo kommt das Kohlenstoffdioxid ins Blatt?", "Spaltöffnung", "<b>Kohlenstoffdioxid</b> kommt durch die <b>Spaltöffnung</b>. Es verteilt sich in den Hohlräumen des Schwammgewebes."),
              ("Wo geht der Sauerstoff aus dem Blatt hinaus?", "Spaltöffnung", "<b>Sauerstoff</b> entsteht bei der Fotosynthese. Er geht durch die <b>Spaltöffnung</b> hinaus."), ("Wo kommt das Wasser ins Blatt?", "Leitbündel", "<b>Wasser</b> kommt durch das <b>Leitbündel</b> ins Blatt."),
              ("Wo entsteht der meiste Zucker?", "Palisadengewebe", "<b>Zucker</b> entsteht im Palisadengewebe. Das <b>Leitbündel</b> transportiert ihn weg."), ("Welche Schicht hält das Wasser im Blatt?", "Kutikula", "Die <b>Kutikula</b> ist aus Wachs. Sie hält das Wasser im Blatt.")))) + '</ol>', "650px minmax(0,1fr)") + '</div>', "ge-dicht", "data-aufbau"),

    R.merksatz(3, "allein, dann prüfen", "Das Laubblatt ist ein {Organ} aus mehreren Geweben. Das {Palisadengewebe} enthält viele Chloroplasten und liegt oben, weil dort das {Licht} ankommt. Durch die {Spaltöffnungen} gelangt Kohlenstoffdioxid ins Blatt. <b>Der Bau passt zur</b> {Funktion}.", ("Funktion", "Licht", "Organ", "Spaltöffnungen", "Palisadengewebe"), titel_="Unser Merksatz", vorn='<p class="pr-tipp" style="margin:0 0 8px">Erinnerst du dich? Auch bei den Zellen galt: Die Form passt zur Aufgabe.</p>', aufgabe="A5: <b>Ergänze</b> den Merksatz. Schreibe ihn auf das Arbeitsblatt.", niveau="●○○ D–E"),

    folie("Seerose", kopfzeile("Transfer, M3", 4, "zu zweit, Arbeitsblatt Seite 2"), "Das Schwimmblatt der Seerose", '<div class="f4-see" id="f4se">' + R.zwei('<div data-teil="bild" class="an">' + R.zwei(R.foto("seerose", "Weiße Seerose zwischen Schwimmblättern"), R.foto("seerose-querschnitt", "Querschnitt durch ein Schwimmblatt unter dem Mikroskop: oben dichte Zellen, darunter große Hohlräume"), "216px 354px").replace('ge-zwei', 'ge-zwei f4-fotos', 1) + '<div style="height:8px"></div>' +
          seerose("b", "Schwimmblatt der Seerose im Querschnitt: oben Luft, unten Wasser, Spaltöffnungen oben", False, (), 3).replace('viewBox="0 0 880 500"', 'viewBox="0 64 880 410"') + '</div><div data-teil="oben">' + seerose("o", "Modell: Spaltöffnungen oben. Kohlenstoffdioxid gelangt aus der Luft ins Blatt", False, ("M160 20 Q230 90 250 150 L250 190 L262 280", "M700 30 Q640 90 620 150 L620 190 L600 290", "M420 14 Q300 70 250 150 L250 190 L236 270", "M480 20 Q600 80 620 150 L620 190 L640 280"), 3.4) +
          '</div><div data-teil="unten">' + seerose("u", "Modell: Spaltöffnungen unten. Kohlenstoffdioxid aus der Luft gelangt nicht ins Blatt", True, ("M160 30 L230 140 L170 30", "M700 40 L640 140 L700 40", "M430 24 L430 140 L430 24"), 3.2, '<text x="180" y="462" fill="#fff" font-size="22">Hier ist kein Kohlenstoffdioxid aus der Luft.</text>') + '</div><p class="f4-text" id="f4tx" role="status"></p>',
          auftrag("A6", "<b>Stelle</b> eine Hypothese <b>auf</b>, warum die Seerose Spaltöffnungen nur auf der Blattoberseite hat. Ihre Blattunterseite liegt im Wasser.", "●●● F") + '<p class="pr-hilfe"><b>Satzanfang:</b> Ich vermute, dass …, weil …</p><div data-haken id="f4ha" style="margin-top:10px"><button type="button" class="ub-haken" aria-pressed="false" style="font-size:20px">Unsere Hypothese steht auf dem Blatt.</button></div><p style="margin:14px 0 4px;font-size:20px"><b>Prüft</b> eure Hypothese am Modell:</p>'
          '<div class="ub-knoepfe" style="display:block"><button type="button" class="knopf" id="f4o" disabled>Spaltöffnungen oben</button><br><button type="button" class="knopf" id="f4u" disabled style="text-align:left">Was wäre, wenn sie unten wären?</button></div><p class="pr-tipp">Modell, vereinfacht. Quadrat: Kohlenstoffdioxid.</p>', "720px minmax(0,1fr)") + '</div>' + R.nachweis("seerose", "seerose-querschnitt"), "ge-dicht"),

    folie("Exit-Ticket", kopfzeile("Reflexion", 3, "allein, Arbeitsblatt Seite 2"), "Exit-Ticket", R.FRAGE + auftrag("A7", "<b>Erkläre</b> in einem Satz an einem Beispiel, warum beim Blatt der Bau zur Funktion passt.", "●●○ E") + '<p class="pr-hilfe"><b>Satzbausteine:</b><br>Das/Die … hat/ist …, <b>weil</b> …<br>Das/Die … hat/ist …, <b>damit</b> …</p><p class="pr-tipp" style="margin:16px 0 0">Erst nach deinem Satz öffnen:</p>' +
          R.kurz("Die Spaltöffnungen sind Öffnungen, <b>weil</b> Kohlenstoffdioxid ins Blatt gelangen muss.", "Beispiel 1") + R.kurz("Das Palisadengewebe hat viele Chloroplasten und liegt oben, <b>damit</b> es viel Licht nutzen kann.", "Beispiel 2"), "ge-dicht"),

    R.ich_kann(1, ["Ich kann die Schichten des Laubblatts <b>benennen</b> und im Querschnitt <b>beschriften</b>.", "Ich kann <b>erklären</b>, welche Schicht welche Aufgabe bei der Fotosynthese hat.", "Ich kann an einem Beispiel <b>erklären</b>, warum der Bau zur Funktion passt."]),
]
SKRIPT = """<script>
(function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) [].forEach.call(document.querySelectorAll("svg"), function (s) { if (s.pauseAnimations) s.pauseAnimations(); });
  $("f4lz").onclick = function () { var ja = this.getAttribute("aria-pressed") !== "true"; this.setAttribute("aria-pressed", ja ? "true" : "false"); this.textContent = ja ? "Licht ausblenden" : "Licht zeigen"; $("f4li").className = "f4-licht" + (ja ? " an" : ""); };

  /* Tafelbild: Die richtige Stelle zeigt die Antwort, wie ein Tipp auf den Pfeil */
  var tafel = document.querySelector(".f4-tafel"), stand = $("f4st");
  [].forEach.call(tafel.querySelectorAll(".f4-ort"), function (o) {
    o.addEventListener("click", function (e) {
      e.stopPropagation();
      var f = tafel.querySelector(".pr-schritt.frage"), n = o.getAttribute("data-ort");
      if (!f) { stand.className = "ub-stand"; stand.textContent = n; return; }
      var ok = f.getAttribute("data-ok") === n;
      stand.className = "ub-stand " + (ok ? "richtig" : "falsch"); stand.textContent = ok ? n + " stimmt." : "Das ist: " + n + ". Probiere eine andere Stelle.";
      if (ok) { o.setAttribute("class", "f4-ort gut"); setTimeout(function () { o.setAttribute("class", "f4-ort"); }, 900); $("pr-vor").click(); }
    });
  });

  /* Seerose: Modell erst nach der Hypothese */
  var see = $("f4se"), haken = $("f4ha").querySelector("button"), TX = { oben: "Die Spaltöffnungen liegen oben in der Luft. Kohlenstoffdioxid aus der Luft gelangt ins Blatt.", unten: "Die Spaltöffnungen lägen im Wasser. Das Kohlenstoffdioxid aus der Luft käme nicht hinein." };
  function modus(m) { [].forEach.call(see.querySelectorAll("[data-teil]"), function (t) { t.className = t.getAttribute("data-teil") === m ? "an" : ""; }); $("f4tx").textContent = TX[m] || ""; }
  haken.addEventListener("click", function () { setTimeout(function () { var ja = haken.getAttribute("aria-pressed") === "true"; $("f4o").disabled = $("f4u").disabled = !ja; if (!ja) modus("bild"); }, 0); });
  $("f4o").onclick = function () { modus("oben"); };
  $("f4u").onclick = function () { modus("unten"); };
})();
</script>
"""

R.zeige("fotosynthese-4", "Fotosynthese 4: Das Laubblatt (Bio 7)", "Präsentation Biologie Klasse 7: Die Schichten des Laubblatts, ihre Aufgaben und das Schwimmblatt der Seerose.", FOLIEN, STIL, SKRIPT)
