#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Von der Zelle zum Organismus. Schreibt ../praesentation/index.html
Die acht Bilder der Leitern (../praesentation/bilder/m1-*, m2-*) stammen aus dem Lehrbuch Klasse 7 und bleiben."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

STIL = """
.or-vier { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 16px; }
.or-vier div { position: relative; background: #fff; text-align: center; }
.or-vier img { display: inline-block; width: auto; height: 300px; }
.or-vier b { position: absolute; left: 10px; top: 6px; width: 38px; height: 38px; border-radius: 50%; background: #072311; color: #fff; font-size: 22px; line-height: 38px; }
.or-leiter { display: grid; grid-template-columns: 130px 150px 220px; grid-gap: 6px 14px; -webkit-align-items: center; align-items: center; }
.or-leiter i { font-style: normal; font-size: 18px; color: var(--color-muted); }
.or-leiter .ub-ziel { display: block; height: 82px; padding: 3px; text-align: center; }
.or-leiter .ub-ziel + .ub-ziel { height: 54px; }
.or-uebung .ub-karte img { display: block; width: auto; height: 64px; margin: 0 auto; pointer-events: none; }
.or-uebung .ub-ziel .ub-karte { margin: 0; }
.or-uebung .ub-karte { padding: 3px 12px; }
.or-tafel { display: grid; grid-template-columns: 170px repeat(2, minmax(0, 1fr)); grid-gap: 0 20px; }
.pr-folie[data-einfach] .or-tafel .pr-schritt { display: grid; grid-column: 1 / 4; grid-template-columns: 170px repeat(2, minmax(0, 1fr)); grid-gap: 0 20px; -webkit-align-items: center; align-items: center; max-width: none; margin: 0; padding: 4px 0; border-bottom: 2px solid var(--color-rule); }
.or-tafel .pr-schritt b { font-size: 24px; color: #1F6A19; }
.or-tafel span { display: -webkit-flex; display: flex; -webkit-align-items: center; align-items: center; font-size: 22px; }
.or-tafel span i { width: 110px; margin-right: 14px; background: #fff; text-align: center; }
.or-tafel img { display: inline-block; width: auto; height: 90px; vertical-align: middle; }
.or-teams { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); grid-gap: 12px; margin-top: 26px; }
.or-teams > div { position: relative; }
.or-teams .ub-zahl { display: block; width: 100%; min-height: 92px; padding: 6px; border: 0; background: var(--color-paper-2); font: inherit; font-size: 20px; color: var(--color-ink); cursor: pointer; }
.or-teams .ub-anz { display: block; min-height: 44px; font-size: 36px; font-weight: 700; line-height: 44px; color: #1F6A19; }
.or-teams .ub-anz:empty::after { content: "0"; }
.or-teams .ub-minus { position: absolute; right: 0; top: 0; width: 44px; height: 40px; border: 0; background: none; font: 700 26px/1 Andika, sans-serif; color: var(--color-ink); cursor: pointer; }
.or-ampel { grid-template-columns: repeat(3, 190px); }
.or-ampel .ub-zahl { min-height: 104px; border-top: 14px solid #C62828; }
.or-ampel div + div .ub-zahl { border-top-color: #F2B21B; }
.or-ampel div + div + div .ub-zahl { border-top-color: #2E7D32; }
.or-ampel .ub-minus { top: 14px; }
html.lp-lesen-schmal .pr-folie .or-leiter.or-leiter.or-leiter { grid-template-columns: 84px 100px minmax(0, 1fr) !important; }
html.lp-lesen-schmal .pr-folie .or-leiter i { font-size: 15px; }
html.lp-lesen-schmal .pr-folie .or-uebung .ub-karte img { width: auto !important; height: 64px !important; }
html.lp-lesen-schmal .pr-folie .or-tafel .pr-schritt.pr-schritt.pr-schritt { display: block; }
"""
STUFEN = ("Zelle", "Gewebe", "Organ", "Organismus")
# Bildnummer: Stufe (0 = Zelle … 3 = Organismus)
REIHE = {"m1": {1: 3, 2: 1, 3: 0, 4: 2}, "m2": {1: 3, 2: 0, 3: 2, 4: 1}}
NAMEN = {"m1": ("Drüsenzelle", "Magenschleimhaut", "Magen", "Mensch"), "m2": ("Schwammzelle", "Schwammgewebe", "Blatt", "Baum")}
BUCH = "Quelle: Lehrbuch Klasse 7, Kapitel „Die Zelle“ (Abbildungen ohne Beschriftung zugeschnitten)"


def b(reihe, n, alt=None):
    return '<img src="bilder/%s-%d.png" width="294" height="403" alt="%s">' % (reihe, n, alt or "Abbildung %d" % n)


def vier(reihe):
    return '<div class="or-vier ub-raster-2">' + "".join("<div><b>%d</b>%s</div>" % (n, b(reihe, n)) for n in REIHE[reihe]) + '</div>'


def leiter(reihe):
    bilder = {s: n for n, s in REIHE[reihe].items()}
    return ('<div data-ablegen class="or-uebung">' + R.zwei('<div class="or-leiter">' + "".join('<i>%s</i>%s%s' % ({3: "größte Stufe<br>besteht aus ▼", 0: "kleinste Stufe"}.get(s, "besteht aus ▼"), R.ziel("b%d" % bilder[s], "Bild für Stufe %d" % (s + 1)), R.ziel(STUFEN[s], "Fachbegriff für Stufe %d" % (s + 1))) for s in (3, 2, 1, 0)) + '</div>',
            '<p class="pr-tipp" style="margin:0 0 8px">Bilder und Fachbegriffe ziehen oder antippen</p><div class="ub-vorrat">' + "".join(R.karte("%d%s" % (n, b(reihe, n)), "b%d" % n) for n in REIHE[reihe]) + "".join(R.karte(w) for w in ("Organ", "Zelle", "Organismus", "Gewebe")) + '</div>' + R.knoepfe(True), "530px minmax(0,1fr)") + '</div>')


def teams():
    return '<div class="or-teams ub-raster-3" data-zaehlen="zahl">' + "".join('<div><button type="button" class="ub-zahl"><span class="ub-anz"></span>Team %d</button><button type="button" class="ub-minus" aria-label="Team %d: Punkt zurück">−</button></div>' % (i, i) for i in range(1, 7)) + '</div>'


def frage(nr, text, niveau, antwort, foto=None):
    inhalt = auftrag(nr, text, niveau) + '<p class="pr-tipp">Schreibt Stichworte auf das Schmierblatt. Sprecht euch dann kurz im Team ab.</p>' + R.kurz(antwort, "Lösung zeigen")
    if foto:
        inhalt = R.zwei(inhalt, foto, "minmax(0,1fr) 440px")
    return folie("Quizfrage %d" % nr, kopfzeile("Wiederholung, Quiz", 2, "im Team am Tisch"), "Frage %d von 4" % nr, inhalt)


FOLIEN = [
    titel(R.PHASE, "Von der Zelle zum Organismus", "Wie aus kleinen Bausteinen ein Lebewesen wird", R.FOTOS.figur("blattadern", "Ein grünes Blatt stark vergrößert, helle Adern teilen es in Felder", "Ein Blatt, 100-fach vergrößert.", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:66px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Stimmt das?", R.zwei(auftrag(1, "<b>Begründe</b>, ob die Aussage stimmt: „Zwiebelzellen haben Chloroplasten.“ Schreibe ein bis zwei Sätze.", "●●○ E") + '<p class="pr-hilfe"><b>Satzanfang:</b> Die Aussage stimmt (nicht), weil …</p>' + R.VORLESEN + R.kurz("<b>Falsch.</b> Chloroplasten kommen in grünen Pflanzenteilen vor, zum Beispiel in Blättern. Das Zwiebelhäutchen ist nicht grün und wächst unter der Erde. Im Bild sieht man keine grünen Körner.", "Lösung zeigen"),
          R.frei(bild(R.GARDEN + "zwiebelhaut-rot.webp", 1680, 1175, "Zellen der Haut einer roten Zwiebel unter dem Mikroskop: dicht an dicht, mit hellen Zellwänden"), "Haut einer roten Zwiebel") + R.nachweis(R.ZWIEBEL), "minmax(0,1fr) 500px"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 0, "alle"), "Was fällt euch auf?", R.reiter((("Bildreihe Magen", vier("m1")), ("Bildreihe Pflanze", vier("m2")))) + '<div style="height:14px"></div>' + auftrag(1, "<b>Beschreibe</b> die vier Bilder einer Reihe.", "●○○ D") + R.kurz("Etwa <b>30 Billionen</b> Zellen stecken im Körper eines Menschen.", "Zahl zeigen") + '<p class="pr-nachweis ge-fest">%s</p>' % BUCH, "ge-dicht pr-dunkel or-impuls"),

    fragenfeld(0, ["Was fällt euch auf?", "Was überrascht euch?", "Welche Frage stellt sich euch?"]),

    folie("Aufgaben 1 und 2", kopfzeile("Erarbeitung", 15, "allein, dann zu zweit"), "Aufgaben 1 und 2", auftrag(1, "<b>Ordne</b> die vier Bilder von M1 oder M2 vom Kleinsten zum Größten. Schreibe die Bildnummern in die Kästchen.", "●●○ E–F") + auftrag(2, "<b>Benenne</b> jede Stufe mit dem passenden Fachbegriff aus dem Wortspeicher.", "●●○ E") + R.reiter((("M1 Magen", leiter("m1")), ("M2 Pflanze", leiter("m2")))), "ge-dicht or-eng"),

    folie("Aufgabe 3", kopfzeile("Erarbeitung", 15, "allein, dann zu zweit"), "Aufgabe 3", R.zwei(R.FRAGE + auftrag(3, "<b>Erkläre</b>, warum ein Organ mehr leisten kann als eine einzelne Zelle. Nutze M1 oder M2 als Beispiel.", "●●○ F") + '<p class="pr-hilfe"><b>Wortspeicher:</b> Zel-le · Ge-we-be · Or-gan · Or-ga-nis-mus</p>' + R.kurz("Eine einzelne Zelle kann nur … · In einem Organ übernimmt jedes Gewebe … · Dadurch kann das Organ …", "Satzbausteine zeigen") + '<div style="height:22px"></div>' +
          auftrag(4, "Zusatz für Schnelle: <b>Beurteile</b>, ob die Leiter aus Aufgabe 1 und 2 auch für das Pantoffeltierchen passt. Es besteht nur aus einer Zelle.", "●●● F–G") + R.kurz("Das Pantoffeltierchen hat nur … · Es hat keine … · Die Leiter passt (nicht), weil …", "Satzbausteine zeigen"), R.foto("pantoffeltier", "Ein Pantoffeltierchen unter dem Mikroskop", "Pantoffeltierchen") + R.nachweis("pantoffeltier"), "minmax(0,1fr) 300px"), "ge-dicht"),

    folie("Tafelbild", kopfzeile("Sicherung, Tafelbild", 0, "alle"), "Von klein nach groß", '<div class="or-tafel"><p class="pr-tipp" style="margin:0"></p><p class="pr-tipp" style="margin:0"><b>Beispiel Magen (Mensch)</b></p><p class="pr-tipp" style="margin:0"><b>Beispiel Pflanze (Baum)</b></p>' +
          "".join('<div class="pr-schritt" data-s="%d"><b>%s</b>%s</div>' % (s + 1, STUFEN[s], "".join('<span><i>%s</i>%s</span>' % (b(r, [n for n, x in REIHE[r].items() if x == s][0], NAMEN[r][s]), NAMEN[r][s]) for r in ("m1", "m2"))) for s in (3, 2, 1, 0)) + '</div><p class="pr-nachweis ge-fest">%s</p>' % BUCH, "ge-dicht", "data-aufbau data-einfach"),

    R.merksatz(0, "allein, dann alle", "Zellen mit gleicher Aufgabe bilden ein {Gewebe}. Mehrere Gewebe bilden ein {Organ}. Zusammenarbeitende Organe bilden einen {Organismus}.", ("Organ", "Organismus", "Gewebe"), titel_="Unser Merksatz", vorn=R.FRAGE, aufgabe="<b>Ergänze</b> den Merksatz.", niveau="●○○ D–E"),

    folie("Tisch-Quiz", kopfzeile("Wiederholung, Quiz", 0, "im Team am Tisch"), "Tisch-Quiz: Wiederholung", auftrag(1, "<b>Lest</b> die Frage. <b>Notiert</b> Stichworte auf eurem Schmierblatt.") + auftrag(2, "<b>Vergleicht</b> kurz im Team. Alle nennen ihre Antwort.") + auftrag(3, "<b>Prüft</b> mit der Lösung. Gebt euch einen Punkt, wenn es passt.") + '<p class="pr-tipp">4 Fragen, etwa 7 Minuten. Ein Tipp auf das Team zählt einen Punkt dazu.</p>' + teams(), "ge-dicht"),

    frage(1, "<b>Erkläre</b>, warum Zellen unterschiedlich geformt sind.", "●●○ E", "Zellen sind unterschiedlich groß und unterschiedlich geformt, weil ihre Struktur zu ihrer Funktion passt. Beispiel: Eine Nervenzelle ist lang und hat Fortsätze, weil sie Signale weiterleitet."),
    frage(2, "<b>Nenne</b> vier Teile des Mikroskops.", "●○○ D", "Okular, Objektiv, Objekttisch, Tubus, Stativ, Grobtrieb, Feintrieb, Blende, Lichtquelle, Objektivrevolver (je nach Modell).", R.foto("mikroskop", "Ein Lichtmikroskop auf einem Tisch") + R.nachweis("mikroskop")),
    frage(3, "<b>Beschreibe</b> in drei Schritten, wie man ein Zwiebelpräparat herstellt.", "●●○ D–E", "1. Zwiebelhäutchen mit der Pinzette abziehen.<br>2. In einen Wassertropfen auf den Objektträger legen und glatt ausbreiten.<br>3. Deckglas schräg auflegen, ohne Luftblasen. (Mit den Schritten aus dem Heft abgleichen.)"),
    frage(4, "<b>Vergleiche</b> Pflanzenzelle und Tierzelle. Nenne zwei Gemeinsamkeiten und zwei Unterschiede.", "●●○ E", "Gemeinsam: Zellkern, Zellplasma, Zellmembran (auch Mitochondrien).<br>Unterschied: Nur die Pflanzenzelle hat Zellwand, große Vakuole und (in grünen Teilen) Chloroplasten."),

    folie("Reservefragen", kopfzeile("Wiederholung, Quiz", 0, "im Team am Tisch"), "Reservefragen", auftrag("R1", "<b>Nenne</b> drei Kennzeichen des Lebendigen.", "●○○ D") + R.kurz("Zum Beispiel: Wachstum, Fortpflanzung, Stoffwechsel, Reizbarkeit, Bewegung, Entwicklung. (Mit dem Hefteintrag abgleichen.)", "Lösung zeigen") + '<div style="height:26px"></div>' + auftrag("R2", "<b>Beschreibe</b>, wie die Zelle entdeckt wurde.", "●●○ D–E") + R.kurz("Robert Hooke betrachtete im 17. Jahrhundert (1665) dünne Korkscheiben mit einem Mikroskop. Er sah kleine Kammern und nannte sie „Zellen“.", "Lösung zeigen")),

    folie("Ampel", kopfzeile("Reflexion", 0, "allein, dann per Handzeichen"), "Ampel-Check", '<p class="pr-tipp" style="margin:0 0 12px">Kreuze die Ampel auf dem Arbeitsblatt an (Seite 2). Danach zählen wir die Handzeichen.</p>' + "".join(auftrag(i + 1, t) for i, t in enumerate(("Ich kann die vier Ebenen Zelle, Gewebe, Organ und Organismus <b>nennen</b>.", "Ich kann Bilder den Ebenen <b>zuordnen</b>.", "Ich kann <b>erklären</b>, warum ein Organ mehr leistet als eine Zelle.", "Ich kann Beispiele für Mensch und Pflanze <b>nennen</b>."))) +
          '<div class="or-teams or-ampel ub-raster-3" data-zaehlen="zahl">' + "".join('<div><button type="button" class="ub-zahl"><span class="ub-anz"></span>%s</button><button type="button" class="ub-minus" aria-label="%s: eins zurück">−</button></div>' % (a, a) for a in ("rot: üben", "gelb: wiederholen", "grün: kann ich")) + '</div><p class="pr-hilfe" style="margin-top:22px"><b>Hausaufgabe (freiwillig):</b> <b>Wiederhole</b> die roten und gelben Punkte mit M3 und deinem Heft.</p>', "ge-dicht"),
]

R.zeige("zelle-zum-organismus", "Von der Zelle zum Organismus (Bio 7)", "Präsentation Biologie Klasse 7: Zelle, Gewebe, Organ und Organismus am Beispiel Magen und Baum.", FOLIEN, STIL)
