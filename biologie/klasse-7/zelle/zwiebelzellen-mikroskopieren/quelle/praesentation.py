#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Zwiebelzellen unter dem Mikroskop. Schreibt ../index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

ZWIEBELFOTO = bild(R.GARDEN + "zwiebelhaut-rot.webp", 1680, 1175, "Zellen der Haut einer roten Zwiebel unter dem Mikroskop: dicht an dicht, mit hellen Zellwänden")
STIL = """
.zw-strich { display: grid; grid-gap: 12px; }
.zw-strich > div { position: relative; }
.zw-strich .ub-zahl { display: grid; grid-template-columns: 230px minmax(0, 1fr); width: 100%; min-height: 78px; padding: 10px 60px 10px 16px; -webkit-align-items: center; align-items: center; background: rgba(255, 255, 255, .1); font-size: 23px; color: var(--color-tinte-kopf); }
.zw-strich .ub-minus { position: absolute; right: 4px; top: 16px; width: 48px; height: 46px; border: 0; background: none; font: 700 28px/1 Andika, sans-serif; color: var(--color-tinte-kopf); cursor: pointer; }
.zw-gross img { display: block; width: 100%; height: auto; }
.pr-folie[data-einfach] .zw-fragen .pr-schritt { max-width: none; margin: 0 0 18px; padding: 0 0 18px; border-bottom: 2px solid rgba(255, 255, 255, .3); font-size: 28px; }
.zw-schritte svg, .zw-zelle svg { display: block; width: 100%; height: auto; background: #fff; }
.zw-folge .ub-schritt { min-height: 84px; }
"""


def niveau(zeichen, *aufgaben):
    return '<div><p class="pr-niveau">%s</p>%s</div>' % (zeichen, "".join('<p style="font-size:24px">%s</p>' % a for a in aufgaben))


FOLIEN = [
    titel(R.PHASE, "Zwiebelzellen unter dem Mikroskop", "Stunde 5 der Reihe Die Zelle", R.FOTOS.figur("zwiebeln-rot", "Rote Zwiebeln in einem Korb", "", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:62px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, Arbeitsblatt S. 1"), "Regeln am Mikroskop", R.zwei('<div class="ze-karten">' + niveau("●○○ D–E", "<b>Nenne</b> zwei Regeln, die du beim Arbeiten mit dem Mikroskop beachten musst.") + niveau("●●○ E–F", "<b>Erkläre</b>, warum man beim Mikroskopieren immer mit der kleinsten Vergrößerung beginnt.") + '</div><p class="pr-tipp">Du hast 3 Minuten. Schreibe leise auf dein Arbeitsblatt. Du darfst dir die Aufgabe vorlesen lassen.</p>', R.foto("mikroskop", "Ein Lichtmikroskop auf einem Tisch") + R.nachweis("mikroskop"), "minmax(0,1fr) 440px")),

    folie("Impuls Schätzen", kopfzeile("Impuls", 2, "allein, Arbeitsblatt S. 1"), "Schätze!", R.zwei('<p style="margin:0 0 6px;font-size:25px">Stell dir ein Zwiebelhäutchen vor, so groß wie ein Fingernagel. <b>Schätze:</b> Wie viele Bausteine stecken darin?</p><p class="pr-tipp" style="margin:0 0 10px">Jede Meldung ist ein Strich. Tippe auf das Feld.</p><div class="zw-strich" data-zaehlen="strich">' + "".join('<div><button type="button" class="ub-zahl"><span>%s</span><span class="ub-anz"></span></button><button type="button" class="ub-minus" aria-label="%s: Strich zurück">−</button></div>' % (x, x) for x in ("etwa 10", "etwa 100", "mehrere Tausend")) + '</div><div style="height:18px"></div>' +
          auftrag(1, "<b>Stelle</b> eine Vermutung <b>auf</b>: Was wirst du im Zwiebelhäutchen unter dem Mikroskop sehen? Zeichne deine Vermutung in den kleinen Kreis."), R.foto("zwiebel", "Eine geschälte weiße Zwiebel") + R.nachweis("zwiebel"), "minmax(0,1fr) 440px"), "ge-dicht pr-dunkel"),

    folie("Impuls Bild", kopfzeile("Impuls", 3, "alle"), "Schau genau hin!", R.zwei('<div class="zw-gross">%s</div>' % ZWIEBELFOTO, '<div class="zw-fragen">' + "".join('<p class="pr-schritt" data-s="%d">%s</p>' % x for x in ((1, "Was fällt euch auf?"), (2, "Was überrascht euch daran?"), (3, "Welche Frage stellt sich euch dabei?"))) + '</div><p class="pr-nachweis ge-fest">Haut einer roten Zwiebel. %s</p>' % R.ZWIEBEL, "740px minmax(0,1fr)"), "ge-dicht pr-dunkel", "data-aufbau data-einfach"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch daran?", "Welche Frage stellt sich euch dabei?"]),

    folie("Mikroskop-Trainer", kopfzeile("Erarbeitung I, Üben", 0, "freiwillig, zu zweit"), "Mikroskop-Trainer", R.trainer(auftrag("+", "<b>Stelle</b> das Zwiebelhäutchen scharf. Beginne mit dem kleinsten Objektiv. <b>Beschreibe</b>, wie sich das Bild bei stärkerer Vergrößerung verändert.", "●●○ E")), "ge-dicht"),

    folie("Die vier Schritte", kopfzeile("Erarbeitung I, Präparat", 0, "zu zweit"), "Wie stellt man ein Präparat her?", '<div class="zw-folge">' + auftrag(1, "<b>Bringe</b> die vier Schritte in die richtige Reihenfolge. Tippe sie der Reihe nach an.", "●●○ E") + R.folge(((2, "Ziehe mit der Pinzette ein kleines Stück Häutchen von der Innenseite einer Zwiebelschuppe ab."), (4, "Setze das Deckglas schräg auf und lasse es langsam sinken. Sauge zu viel Wasser mit Filterpapier ab."), (1, "Gib mit der Pipette einen Tropfen Wasser auf den Objektträger."), (3, "Lege das Häutchen in den Wassertropfen. Es darf sich nicht falten.")), loesen=True) +
          '</div><div class="pr-hilfe" style="margin-top:22px"><b>Sicherheit:</b><br>Das Messer benutzt nur die Lehrkraft.<br>Deckgläser sind aus Glas und gehen leicht kaputt.<br>Trage das Mikroskop immer mit zwei Händen.</div>', "ge-dicht"),

    folie("Präparat herstellen", kopfzeile("Erarbeitung I, Präparat", 12, "zu zweit, Arbeitsblatt S. 2"), "Aufgabe 2: Präparat herstellen", R.zwei('<div class="zw-schritte">%s</div>' % R.svg(__file__, "schritte"), auftrag("A2", "<b>Führe</b> die Untersuchung <b>durch</b>: Stelle ein Feuchtpräparat vom Zwiebelhäutchen her. Gehe nach den Schritten 1 bis 4 vor.", "●●○ E") + '<p class="pr-hilfe"><b>Achtung:</b> Das Messer benutzt nur die Lehrkraft. Deckgläser gehen leicht kaputt.</p>', "800px minmax(0,1fr)"), "ge-dicht"),

    folie("Beobachten und zeichnen", kopfzeile("Erarbeitung II, Zeichnung", 12, "allein, Arbeitsblatt S. 2–3"), "Beobachten und zeichnen", R.FRAGE + auftrag("A3", "<b>Beschreibe</b>, was du bei kleiner Vergrößerung siehst. Schreibe nur auf, was du wirklich siehst.", "●○○ D") + '<div style="height:16px"></div>' + auftrag("A4", "<b>Stelle</b> drei Zellen, die sich berühren, in einer mikroskopischen Zeichnung <b>dar</b>. Kennzeichne die Bestandteile, die du erkennen kannst, mit Beschriftungslinien.", "●●○ E")),

    folie("Zeichenregeln", kopfzeile("Erarbeitung II, Zeichnung", 0, "zu zweit, Arbeitsblatt S. 3"), "Zeichenregeln: Prüfe deine Zeichnung", auftrag("+", "<b>Prüfe</b> deine Zeichnung mit deiner Partnerin oder deinem Partner. Tippe an, was erfüllt ist.") + R.haken(("Zeichne mit einem spitzen Bleistift.", "Zeichne einen Kreis. Er ist dein Sichtfeld.", "Zeichne nur, was du wirklich siehst.", "Zeichne klare, einfache Linien. Kein Schatten, kein Ausmalen.", "Zeichne Beschriftungslinien mit dem Lineal. Sie kreuzen sich nicht.", "Schreibe unter die Zeichnung: Objekt und Vergrößerung.")), "ge-dicht"),

    folie("Vergleich mit dem Schema", kopfzeile("Sicherung, Vergleich", 8, "zu zweit, Arbeitsblatt S. 4"), "Vergleich mit dem Schema", R.zwei('<div class="zw-zelle">%s</div><p class="pr-nachweis ge-fest">Schema: eigene Zeichnung</p>' % R.svg(__file__, "zelle"), auftrag("A5", "<b>Beschreibe</b>, was an deiner Vermutung (Aufgabe 1) richtig war und was nicht.", "●●○ E") + R.schreib("Antwort", "Hier eintippen", 220), "700px minmax(0,1fr)"), "ge-dicht"),

    folie("Zusatz", kopfzeile("Sicherung, Zusatz", 0, "für Schnelle"), "Zusatz für Schnelle", '<div class="ze-karten ub-raster-1" style="grid-template-columns:1fr 1fr">' + niveau("●●○ E", "<b>Z</b> <b>Vergleiche</b> deine Zeichnung mit der Zeichnung deiner Partnerin oder deines Partners. <b>Nenne</b> zwei Gemeinsamkeiten und einen Unterschied.") + niveau("●●● F", "<b>Z1</b> <b>Vergleiche</b> deine Zeichnung mit dem Schema einer Pflanzenzelle in deinem Buch. <b>Nenne</b> zwei Bestandteile, die du im Mikroskop nicht gesehen hast.", "<b>Z2</b> <b>Erkläre</b>, warum das Zwiebelhäutchen keine Chloroplasten hat, obwohl es eine Pflanzenzelle ist.") + '</div>'),

    R.merksatz(5, "allein, Arbeitsblatt S. 4", "Die Zwiebelhaut besteht aus vielen {Zellen}. Sie liegen wie {Ziegelsteine} nebeneinander. Jede Zelle hat eine {Zellwand}, {Zellplasma}, einen {Zellkern} und eine große {Vakuole}.",
               ("Vakuole", "Zellkern", "Ziegelsteine", "Chloroplasten", "Zellwand", "Zellen", "Zellplasma"), titel_="Merksatz und Exit-Ticket", kopf="Abschluss, Merksatz", aufgabe="<b>Beschreibe</b> den Bau einer Zwiebelzelle in zwei Sätzen. <b>Vergleiche</b> dann mit dem Merksatz. Ein Wort passt nicht.").replace('class="pr-nr">1<', 'class="pr-nr">A6<').replace("</section>", '<p class="pr-hilfe" style="margin-top:20px"><b>Exit-Ticket: Nenne</b> eine Sache, die dich heute überrascht hat.</p></section>'),

    folie("Mehr Präparate", kopfzeile("Vertiefung", 0, "freiwillig"), "Mehr Präparate erkunden", R.zwei(R.praeparate(), R.foto("seerose-querschnitt", "Querschnitt durch ein Seerosenblatt unter dem Mikroskop", "Seerose, Querschnitt") + R.nachweis("seerose-querschnitt"), "minmax(0,1fr) 460px")),

    R.ich_kann(2, ("Ich kann ein Feuchtpräparat <b>herstellen</b>.", "Ich kann mit dem Mikroskop <b>scharf stellen</b>, beginnend mit dem kleinsten Objektiv.", "Ich kann eine mikroskopische Zeichnung <b>anfertigen</b> und <b>beschriften</b>.")),
]

R.zeige("zwiebelzellen-mikroskopieren", "Zwiebelzellen unter dem Mikroskop (Bio 7)", "Präsentation Biologie Klasse 7: Feuchtpräparat vom Zwiebelhäutchen herstellen, mikroskopieren und zeichnen.", FOLIEN, STIL, direkt=True)
