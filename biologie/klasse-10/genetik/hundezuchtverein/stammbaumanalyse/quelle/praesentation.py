#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 10, Genetik, Hundezuchtverein Stunde 5 „Stammbaumanalyse“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, fragenfeld, loesung, titel, folie  # noqa: E402

STIL = """
.pr-titelfolie h1 { font-size: 72px; }
.sa-leg { display: grid; grid-template-columns: 74px minmax(0, 1fr); grid-gap: 6px 16px; -webkit-align-items: center; align-items: center; margin: 0; font-size: 22px; line-height: 1.25; }
.sa-leg svg { display: block; width: 74px; height: 50px; }
.sa-leg dd { margin: 0; }
.sa-text { margin: 0 0 18px; padding: 14px 22px; list-style: none; background: var(--color-paper-2); }
.sa-text li { display: -webkit-flex; display: flex; font-size: 25px; line-height: 1.45; }
.sa-text i { width: 40px; font-style: normal; font-size: 18px; line-height: 2; color: var(--color-muted); }
.sa-merk p { margin: 0 0 18px; font-size: 28px; line-height: 1.5; }
.sa-weg { margin: 0; padding: 0; list-style: none; counter-reset: w; }
.sa-weg li { position: relative; padding: 12px 0 12px 56px; border-top: 2px solid var(--color-rule); font-size: 25px; line-height: 1.35; counter-increment: w; }
.sa-weg li::before { position: absolute; left: 0; top: 8px; content: counter(w); font: 500 34px var(--font-display, serif); color: var(--color-accent); }
"""


def zeichen(was):
    s = 'fill="none" stroke="#0B2A17" stroke-width="3"'
    q = lambda x, y, a=30, f="": '<rect x="%d" y="%d" width="%d" height="%d" %s%s/>' % (x, y, a, a, s.replace('fill="none"', 'fill="#1F6B1C"') if f else s, "")
    k = lambda x, y, r=15: '<circle cx="%d" cy="%d" r="%d" %s/>' % (x, y, r, s)
    t = lambda x, y, w, g=19: '<text x="%d" y="%d" font-size="%d" text-anchor="middle" fill="#0B2A17" font-family="Andika, sans-serif">%s</text>' % (x, y, g, w)
    linie = '<path d="M%s" ' + s + "/>"
    teil = {"mann": q(22, 10), "frau": k(37, 25), "voll": q(5, 10, 30, "x") + '<circle cx="55" cy="25" r="15" fill="#1F6B1C" stroke="#0B2A17" stroke-width="3"/>',
            "paar": q(2, 13, 24) + k(60, 25, 12) + linie % "26 25H48", "kind": q(2, 3, 18) + k(63, 12, 9) + linie % "20 12H54M37 12V30M15 30H59M15 30V36M59 30V36" + '<rect x="8" y="36" width="13" height="12" %s/><circle cx="59" cy="42" r="6" %s/>' % (s, s),
            "name": q(26, 3, 22) + t(37, 44, "Anna", 17).replace("Anna", "Jonas"), "gen": t(16, 20, "I", 22) + t(16, 46, "II", 22) + linie % "32 12H70M32 38H70"}[was]
    return '<svg viewBox="0 0 74 50" aria-hidden="true">%s</svg>' % teil


LEGENDE = '<dl class="sa-leg">' + "".join("<dt>%s</dt><dd>%s</dd>" % (zeichen(z), t) for z, t in (
    ("mann", "Quadrat = Mann"), ("frau", "Kreis = Frau"), ("voll", "ausgefüllt = <b>Merkmalsträger</b>"), ("paar", "Linie = Elternpaar"),
    ("kind", "nach unten = Kinder"), ("name", "Name der Person"), ("gen", "I, II = Generationen"))) + "</dl>"


def baum(schluessel, unter, breit=520):
    return R.stammbaum(schluessel, breit) + ('<p class="pr-tipp" style="margin-top:6px">%s</p>' % unter if unter else "")


FOLIEN = [
    titel(R.PHASE, "Stammbaum&shy;analyse", "Der Hundezuchtverein, Stunde 5", R.FOTOS.figur("babyfuss", "Der Fuß eines Babys liegt in der Hand eines Erwachsenen.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Logbuch"), "Warum kann aa entstehen?",
          auftrag(1, "<b>Erkläre</b>, warum bei Aa × Aa auch Kinder mit aa entstehen können.<br>A = dominantes Allel, a = rezessives Allel.", "●●○ F") + R.VORLESEN +
          loesung("Beide Eltern können a weitergeben. Von vier Kombinationen ist eine aa, die Wahrscheinlichkeit ist 25 %. Die 25 % gelten für jedes Kind neu, wie bei jedem Münzwurf. Von vier Kindern können also auch zwei oder keins aa haben.", "Abgleich")),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Familie Weber",
          R.zwei(R.stammbaum("A", 600) + '<p class="pr-tipp" style="font-size:22px;color:var(--color-tinte-ink)">Ausgefüllt = kann den Daumen im Winkel von 90° zurückbiegen.</p>',
                 R.FOTOS.img("daumen", "Ein Daumen ist fast im rechten Winkel nach hinten gebogen.").replace("<img", '<img style="display:block;width:100%;height:auto"') + R.nachweis("daumen") + '<p class="pr-impuls" style="margin-top:22px">Was fällt euch auf?</p>', "600px minmax(0,1fr)"), "pr-dunkel ge-dicht"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch an dieser Familie?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung, Buch S. 130", 3, "zu zweit, Arbeitsblatt Aufgabe 1"), "So liest man einen Stammbaum",
          R.zwei('<div class="ge-text">' + LEGENDE + '</div>', baum("A", "", 480) + '<div style="height:12px"></div>' +
                 auftrag(2, "<b>Gib an</b>, wie viele Kinder Thomas und Sabine haben und wer den Daumen zurückbiegen kann.", "●○○ D") +
                 R.wahl([("3 Kinder: Laura", False, "Noch nicht. Zähle noch einmal alle Symbole unter Thomas und Sabine."), ("4 Kinder: Laura und Marie", True, ""), ("4 Kinder: Jonas und Ben", False, "Noch nicht. Ausgefüllt heißt: Die Person hat das Merkmal.")]),
                 "400px minmax(0,1fr)"), "ge-dicht"),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung", 7, "zu zweit, Arbeitsblatt Aufgabe 2"), "M2: Wie kann das sein?",
          R.zwei(baum("A", "Familie Weber. Ausgefüllt = Daumen 90° zurück", 500) + '<div class="ge-text" style="margin-top:12px"><p><b>Aus der Do Now:</b> Aa × Aa kann ein Kind mit aa ergeben. Die Eltern zeigen das rezessive Merkmal nicht.</p></div>',
                 auftrag(3, "<b>Erkläre</b> mit der Do Now, wie Laura und Marie das Merkmal haben können, obwohl Thomas und Sabine es nicht zeigen.", "●○○ E") +
                 auftrag(4, "<b>Begründe</b>, warum das Merkmal nicht dominant sein kann.", "●●○ F") +
                 '<p class="pr-hilfe"><b>Satzbausteine:</b> Thomas und Sabine haben den Genotyp …, weil …<br>Wäre das Merkmal dominant, dann müsste …</p>' +
                 R.kurz("<b>Regel 1: Zwei Eltern ohne Merkmal, Kind mit Merkmal → rezessiv.</b><br>Thomas und Sabine sind beide Aa. Jeder gibt ein a weiter, Laura und Marie sind aa. Wäre das Merkmal dominant, müsste ein Elternteil das dominante Allel tragen und das Merkmal selbst zeigen."), "500px minmax(0,1fr)"), "ge-dicht"),

    folie("Erarbeitung 3", kopfzeile("Erarbeitung, Buch S. 134", 5, "zu zweit, Arbeitsblatt Aufgabe 3"), "M3: Und umgekehrt?",
          R.zwei(baum("B", "Familie Kern. Ausgefüllt = rhesuspositiv (Rh+), leer = rhesusnegativ (Rh−)", 500),
                 auftrag(5, "<b>Leite</b> aus M3 eine zweite Regel <b>ab</b>. Begründe sie mit einem Kreuzungsquadrat für Karl und Elke.", "●●● F–G") +
                 '<p class="pr-hilfe"><b>Hilfe:</b> Rh+ = D, Rh− = d. Lisa ist dd. Von wem hat sie die beiden d?</p>' +
                 R.kurz("<b>Regel 2: Zwei Eltern mit Merkmal, Kind ohne Merkmal → dominant.</b><br>Karl und Elke sind beide Dd, Lisa ist dd. Ein rezessiver Erbgang scheidet aus: Eltern mit einem rezessiven Merkmal hätten dd und könnten nur d weitergeben. Dann hätten alle Kinder das Merkmal."), "500px minmax(0,1fr)"), "ge-dicht"),

    folie("Üben 1", kopfzeile("Üben", 6, "zu zweit, Arbeitsblatt Aufgabe 4"), "M4: Dominant oder rezessiv?",
          '<div class="ub-stammbox">' + R.zwei(R.stammbaum("C", 520, True) + '<p class="pr-tipp" style="margin-top:6px">Familie Hartmann. Ausgefüllt = rote Haare. Jens hat eingeheiratet.</p>'
                 '<div class="ub-sb"><div class="ub-knoepfe"><button type="button" class="knopf voll ub-sb-pruefen">Genotypen prüfen</button><button type="button" class="knopf ub-sb-neu">Neu</button></div><p class="ub-stand" role="status"></p></div>',
                 auftrag(6, "<b>Bestimme</b>, ob rote Haare dominant oder rezessiv vererbt werden. <b>Begründe</b> in einem Satz.", "●●○ F") +
                 R.wahl([("dominant", False, "Noch nicht. Suche ein Elternpaar ohne Merkmal mit einem Kind mit Merkmal."), ("rezessiv", True, "")]) +
                 R.schreib("Begründung zu M4", "Rote Haare werden … vererbt, weil …") + '<div style="height:12px"></div>' +
                 auftrag(7, "<b>Ermittle</b> die Genotypen. Tippe die Symbole an. Ute bleibt offen.", "●●● G") +
                 auftrag(8, "<b>Berechne</b>, mit welcher Wahrscheinlichkeit ein weiteres Kind von Mia und Jens rote Haare hat.", "●●● G–H") +
                 R.kurz("Mia Aa × Jens aa: Aa, Aa, aa, aa. Die Wahrscheinlichkeit ist 2 von 4 = 50 %.", "Lösung"), "520px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Üben 2", kopfzeile("Üben", 4, "zu zweit, Arbeitsblatt Aufgabe 5"), "M5: Dominant oder rezessiv?",
          R.zwei(baum("F", "Familie Brandt. Ausgefüllt = rhesuspositiv (Rh+). Uta hat eingeheiratet."),
                 auftrag(9, "<b>Bestimme</b>, ob rhesuspositiv dominant oder rezessiv vererbt wird. <b>Begründe</b> in einem Satz.", "●●○ F") +
                 R.wahl([("dominant", True, ""), ("rezessiv", False, "Noch nicht. Suche ein Elternpaar mit Merkmal mit einem Kind ohne Merkmal.")]) +
                 R.schreib("Begründung zu M5", "Rhesuspositiv wird … vererbt, weil …") + '<div style="height:12px"></div>' +
                 auftrag(10, "<b>Begründe</b>, warum Kurt und Pia allein noch keine Entscheidung erlauben.", "●●● G") +
                 R.kurz("Bei Kurt und Pia greift keine Regel: Ein Elternteil hat das Merkmal, der andere nicht. Das passt zu dominant und zu rezessiv. Erst Sven und Uta (beide Rh+) mit Udo (Rh−) entscheiden: dominant.", "Lösung"), "520px minmax(0,1fr)"), "ge-dicht"),

    folie("Erweiterung", kopfzeile("Erweiterung, Buch S. 130", None, "wenn Zeit ist, Arbeitsblatt Aufgabe 6"), "M6: Autosom oder X-Chromosom?",
          R.zwei(baum("E", "Ausgefüllt = Rot-Grün-Sehschwäche", 480) + '<p class="pr-hilfe" style="font-size:18px">Frauen, die das Allel weitergeben, ohne das Merkmal zu zeigen, heißen <b>Konduktorinnen</b>. Auch Frauen können rot-grün-sehschwach sein, aber nur mit zwei betroffenen X-Chromosomen. Das ist selten.</p>',
                 auftrag(11, "<b>Beurteile</b>, welcher Erbgang in M6 am wahrscheinlichsten ist.", "●●● G–H") +
                 R.wahl([("autosomal-dominant", False, "Ausgeschlossen: Arno und Berta haben das Merkmal nicht, ihr Sohn Carl schon."),
                         ("autosomal-rezessiv", False, "Möglich, aber unwahrscheinlicher: Dann müsste auch Franz zufällig Aa sein. Und es sind nur Männer betroffen."),
                         ("X-chromosomal-rezessiv", True, "Am wahrscheinlichsten: Nur Männer haben das Merkmal. Sie haben es von Müttern ohne Merkmal.")]) + '<div style="height:12px"></div>' +
                 auftrag(12, "<b>Gib an</b>, welche Frauen sicher Konduktorinnen sind und welche es nur sein können.", "●●● G–H") +
                 R.kurz("Sicher: Berta und Elsa, denn sie haben Söhne mit Merkmal. Möglich (je 50 %): Dora und Hanna.", "Lösung"), "480px minmax(0,1fr)"), "ge-dicht"),

    folie("Transfer", kopfzeile("Transfer", 3, "allein, oder als Hausaufgabe"), "Warum Stammbäume beim Menschen?",
          '<p class="pr-tipp" style="margin:0 0 6px"><b>M1</b> Lest den Text zu zweit laut. Eine Person liest, die andere zeigt mit.</p><ul class="sa-text">' + "".join("<li><i>%d</i>%s</li>" % (i + 1, t) for i, t in enumerate((
              "Bei Pflanzen und Hunden kann man gezielt kreuzen.", "Beim Menschen ist das verboten. Es wäre ethisch falsch.", "Menschen haben außerdem wenige Kinder.",
              "Bis Kinder selbst Kinder haben, dauert es etwa 30 Jahre.", "Deshalb sammelt man Daten über ein Merkmal in einer Familie.", "Man zeichnet sie als Stammbaum über mehrere Generationen."))) + '</ul>' +
          auftrag(13, "<b>Erkläre</b> mit M1, warum man beim Menschen Stammbäume auswertet und keine Kreuzungsversuche macht.", "●○○ E") + R.schreib("Erklärung zu M1", "Beim Menschen …, weil …", 76), "ge-dicht"),

    folie("Merksatz", kopfzeile("Merksatz", 3, "alle, ins Logbuch"), "Zwei Regeln für jeden Stammbaum",
          '<div class="sa-merk"><p>Zwei Eltern <b>ohne</b> Merkmal, Kind <b>mit</b> Merkmal: Das Merkmal ist ' + R.luecke("Merksatz Lücke 1") + '.</p><p>Zwei Eltern <b>mit</b> Merkmal, Kind <b>ohne</b> Merkmal: Das Merkmal ist ' + R.luecke("Merksatz Lücke 2") +
          '.</p><p>Greift keine der beiden Regeln, kann man den Erbgang mit diesem Stammbaum ' + R.luecke("Merksatz Lücke 3", 240) + ' bestimmen.</p></div>' +
          auftrag("→", "<b>Schreibe</b> den Merksatz ins Logbuch.") + loesung("1 rezessiv · 2 dominant · 3 nicht sicher", "Abgleich")),

    folie("Abschluss", kopfzeile("Abschluss", 2, "alle"), "So gehst du vor", R.FRAGE +
          '<ol class="sa-weg"><li>Lies den Stammbaum: Wer hat das Merkmal?</li><li>Suche zwei Eltern ohne Merkmal mit einem Kind mit Merkmal: <b>rezessiv</b>.</li><li>Suche zwei Eltern mit Merkmal mit einem Kind ohne Merkmal: <b>dominant</b>.</li>'
          '<li>Greift keine Regel? Dann ist der Erbgang <b>nicht sicher bestimmbar</b>.</li><li>Fast nur Männer betroffen, über Mütter ohne Merkmal? Dann ist <b>X-chromosomal-rezessiv</b> wahrscheinlich.</li></ol>'
          '<p class="pr-tipp">Zum Üben (freiwillig): Buch S. 131, Material A, A1 und A2.</p>', "ge-dicht"),

    folie("Exit-Ticket", kopfzeile("Exit-Ticket", 3, "allein, Arbeitsblatt Aufgabe 7"), "M7: Familie Wolf",
          R.zwei(baum("G", "Ausgefüllt = Merkmal. Jan hat eingeheiratet.", 540),
                 auftrag(14, "<b>Bestimme</b> den Erbgang in M7. <b>Begründe</b> in einem Satz mit den Namen der Personen.", "●●○ F") + R.schreib("Exit-Ticket", "Das Merkmal ist …, weil …", 120) + '<p class="pr-tipp">Tipp: Prüfe jedes Elternpaar einzeln.</p>', "540px minmax(0,1fr)"), "ge-dicht"),
]

R.zeige("hundezuchtverein/stammbaumanalyse", "Stammbaumanalyse (Bio 10)", "Präsentation Biologie Klasse 10: Stammbäume lesen, zwei Regeln für dominante und rezessive Erbgänge, Genotypen antippen und prüfen.", FOLIEN, STIL, stammbaeume=True)
