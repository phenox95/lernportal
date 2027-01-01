#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Zelldifferenzierung. Schreibt ../index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

NERV = bild(R.GARDEN + "nervenzelle/ganz.webp", 1600, 900, "Eine Nervenzelle: Zellkörper mit vielen Ästen und eine lange Faser")
ZELLTYPEN = (("Muskelzelle", R.FOTOS.img("muskelgewebe", "Muskelgewebe unter dem Mikroskop: lange Fasern nebeneinander, dunkle Zellkerne"), "lang gestreckt, sehr viele Mitochondrien", "zieht sich zusammen und setzt viel Energie um"),
             ("Nervenzelle", NERV, "lange, dünne Fortsätze (bis 1 m)", "leitet Informationen weiter"), ("rote Blutzelle", R.FOTOS.img("blutzelle-rem", "Eine rote Blutzelle, rund und in der Mitte eingedellt"), "winzig, scheibenförmig, ohne Zellkern, sehr verformbar", "transportiert Sauerstoff"),
             ("Hautzelle", R.FOTOS.img("haut", "Haut auf einem Handrücken, ein Marienkäfer läuft darüber"), "flach, dicht gepackt, fest verbunden", "schützt die Körperoberfläche wie ein Dach"))
MINI = {"Zellkern": ("Enthält die Erbsubstanz und steuert die Zelle.",), "Zellmembran": ("Umgibt die Zelle und regelt, was hinein und hinaus gelangt.",), "Mitochondrium": ("Stellt durch die Zellatmung Energie für die Zelle bereit.",)}
TIER = R.zellnamen("tier", (("Zellkern", 330, -12), ("Mitochondrium", 850, -12), ("Zellmembran", 1380, -12)), "Eine Tierzelle, in der Mitte aufgeschnitten, mit Zellkern, Mitochondrium und Zellmembran beschriftet")

STIL = """
.zd-bild img { display: block; width: 100%; height: 300px; object-fit: cover; }
.zd-drei { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.5fr) minmax(0, 1fr); grid-gap: 18px; }
.zd-drei > div { position: relative; }
.zd-drei img { display: block; width: 100%; height: 330px; object-fit: cover; }
.zd-drei div + div img { object-position: left; }
.zd-drei div + div + div img { object-position: center; }
.zd-drei b { position: absolute; left: 12px; top: 12px; width: 50px; height: 50px; border-radius: 50%; background: var(--color-tinte-kopf); font-size: 28px; line-height: 50px; text-align: center; color: #072311; }
.zd-vier { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 14px; }
.zd-vier .ze-foto img { height: 164px; object-fit: cover; }
.zd-an { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 10px 14px; }
.zd-an > div { padding: 8px 16px 10px; background: var(--color-paper-2); }
.zd-an p { min-height: 74px; margin: 0 0 6px; font-size: 19px; line-height: 1.32; }
.zd-an .ub-ziel { display: block; height: 42px; }
.zd-an .ub-ziel .ub-karte, .zd-leiter .ub-ziel .ub-karte { width: 100%; min-height: 0; height: 100%; padding: 0 10px; text-align: center; font-weight: 700; }
.zd-tab td img { display: block; width: 150px; height: 84px; object-fit: cover; }
.zd-tab table td { padding: 5px 10px; }
.zd-leiter { display: grid; grid-template-columns: minmax(0, 1fr) 40px minmax(0, 1fr) 40px minmax(0, 1fr) 40px minmax(0, 1fr); -webkit-align-items: center; align-items: center; margin: 24px 0; text-align: center; }
.zd-leiter b { padding-bottom: 10px; font-size: 27px; color: #1F6A19; }
.zd-leiter i { font-style: normal; font-size: 30px; }
.zd-leiter .ub-ziel { display: block; height: 62px; }
.zd-hoch .ze-foto img { height: 190px; object-fit: cover; }
.zd-paar { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 24px; }
.zd-paar h3 { margin: 0 0 8px; font-size: 24px; }
html.lp-lesen-schmal .pr-folie .zd-drei img, html.lp-lesen-schmal .pr-folie .zd-bild img { height: 180px !important; }
html.lp-lesen-schmal .pr-folie .zd-vier .ze-foto img { height: 110px !important; }
html.lp-lesen-schmal .pr-folie .zd-an p { min-height: 0; }
html.lp-lesen-schmal .pr-folie .zd-tab td img { width: 44px !important; height: 44px !important; }
html.lp-lesen-schmal .pr-folie .zd-tab th { width: auto !important; padding: 4px 2px; }
html.lp-lesen-schmal .pr-folie .zd-tab table td { padding: 4px 2px; }
html.lp-lesen-schmal .pr-folie .zd-tab .ub-deck { padding: 2px; font-size: 13px; }
html.lp-lesen-schmal .pr-folie .zd-leiter.zd-leiter { grid-template-columns: minmax(0, 1fr) 14px minmax(0, 1fr) 14px minmax(0, 1fr) 14px minmax(0, 1fr) !important; }
html.lp-lesen-schmal .pr-folie .zd-leiter b { font-size: 13px !important; }
html.lp-lesen-schmal .pr-folie .zd-leiter .ub-ziel.ub-ziel { min-width: 0 !important; }
html.lp-lesen-schmal .pr-folie .zd-leiter .ub-ziel .ub-karte { padding: 0; font-size: 10px; }
"""


def quiz(nr, minuten, frage, antworten, dazu=""):
    return folie("Frage %d" % nr, kopfzeile("Exit, Blitzabstimmung", minuten, "alle"), "Frage %d von 3" % nr, '<p style="font-size:29px;line-height:1.35;margin:0 0 24px">%s</p>' % frage + R.wahl([("<b>%s</b> %s" % ("ABC"[i], t), r, fb) for i, (t, r, fb) in enumerate(antworten)]) + dazu)


FOLIEN = [
    titel(R.PHASE, "Zelldifferenzierung", "Stunde 8 der Reihe Die Zelle", R.FOTOS.figur("muskelgewebe", "Muskelgewebe unter dem Mikroskop: lange rosa Fasern mit dunklen Zellkernen", "Muskelgewebe, gefärbt.", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:56px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein"), "Aufgaben in der Tierzelle", R.zwei(auftrag(1, "<b>Beschreibe</b> die Aufgabe von Zellkern, Zellmembran und Mitochondrium in je einem Satz.", "●●○ E") + R.VORLESEN + R.schreib("Antwort", "Hier könnt ihr sammeln", 190), TIER + '<p class="pr-nachweis ge-fest">%s</p>' % R.TIERMODELL, "minmax(0,1fr) 620px"), "ge-dicht"),

    folie("Abgleich", kopfzeile("Do Now, Abgleich", 1, "alle"), "Lösung: Aufgaben in der Tierzelle", R.tabelle(("Zellbestandteil", "Aufgabe"), [(k,) + v for k, v in MINI.items()], "Alle zeigen", ("260px",)) + '<p class="pr-tipp">Tippe ein Feld an, um die Lösung zu sehen.</p>'),

    folie("Impuls Kette", kopfzeile("Impuls", 2, "alle"), "Beobachte.", '<div class="ge-zwei" style="grid-template-columns:1fr 1fr"><p style="margin:0;font-size:21px"><b>Freiwillige:</b> Bildet eine Kette: Hand in Hand, Arme seitlich ausgestreckt. Beim Signal winkeln alle gleichzeitig die Arme an.</p><p style="margin:0;font-size:21px"><b>Alle anderen:</b> <b>Beschreibe</b>, was du bei der Kette beobachtest.</p></div><div style="height:12px"></div>' + R.kette(), "ge-dicht pr-dunkel"),

    folie("Impuls Zellen", kopfzeile("Impuls", 1, "alle"), "Was fällt dir auf?", '<div class="zd-drei ub-raster-1">' + "".join('<div>%s<b>%s</b></div>' % (z[1], "ABC"[i]) for i, z in enumerate(ZELLTYPEN[:3])) + '</div>' + '<details class="pr-loesung ub-kurz"><summary>Weiter</summary><p><b>Alle drei stammen von einer einzigen Zelle ab: der befruchteten Eizelle.</b></p></details>' + R.nachweis("muskelgewebe", "blutzelle-rem", R.NERVENZELLE), "ge-dicht pr-dunkel"),

    fragenfeld(3, ["Was fällt euch bei der Kette auf?", "Was fällt euch an den drei Zellen auf?", "Was passt für euch nicht zusammen?", "Welche Frage stellt sich euch dabei?"]),

    folie("Rollenkarten", kopfzeile("Rollenkarten", 1, "in der Gruppe"), "Nimm die Karte mit deinem Zeichen.", '<div class="ze-karten ub-raster-1" style="grid-template-columns:repeat(3,minmax(0,1fr))">' + "".join('<div><p class="pr-niveau" style="font-size:30px">%s</p><h3>%s</h3>%s</div>' % x for x in (
        ("●○○", "Basis", "<p>Rollenkarte mit Bau und Funktion in 3 Kurzsätzen.</p><p>Satzbausteine helfen beim Begründen.</p>"), ("●●○", "Regel", "<p>Rollenkarte mit Bau, Vorkommen und Besonderheit.</p><p>Du erschließt die Funktion selbst. Begründe mit Satzanfängen.</p>"),
        ("●●●", "Erweiterung", "<p>Rollenkarte nur mit Bau und Vorkommen: <b>Erkläre</b>, welche Funktion zu diesem Bau passt.</p><p>Zusatz: Buch S. 25, M1, Aufgabe 5.</p>"))) + '</div>'),

    folie("Vorstellungsrunde", kopfzeile("Erarbeitung 1", 6, "in der Gruppe, Rollenkarte"), "Gewebe-Team: Stelle deine Zelle vor", R.zwei(auftrag(1, "<b>Beschreibe</b> deinem Team Bau und Funktion deiner Zelle.", "●●○ E") + '<p class="pr-hilfe">Ein Team hat 4 Personen und 4 Rollenkarten. Jede Person hat einen anderen Zelltyp.</p>', '<div class="zd-vier">' + "".join('<div class="ze-foto">%s<p>%d %s</p></div>' % (z[1], i + 1, z[0]) for i, z in enumerate(ZELLTYPEN)) + '</div>' + R.nachweis("muskelgewebe", "blutzelle-rem", "haut", R.NERVENZELLE), "minmax(0,1fr) 640px"), "ge-dicht"),

    folie("Stellenbörse", kopfzeile("Erarbeitung 2", 6, "in der Gruppe, Stellenanzeigen"), "Wer passt auf welche Stelle?", '<div data-ablegen>' + auftrag(2, "<b>Ordne</b> jede Anzeige dem passenden Zelltyp zu. <b>Begründe</b> mit dem Bau der Zelle.", "●●○ E") + R.vorrat("Hautzelle", "rote Blutzelle", "Muskelzelle", "Nervenzelle") + '<div class="zd-an ub-raster-1">' + "".join('<div><p><b>Anzeige %d:</b> %s</p>%s</div>' % (i + 1, t, R.ziel(w, "Anzeige %d" % (i + 1))) for i, (w, t) in enumerate((
        ("rote Blutzelle", "Gesucht: Transportzellen für sehr enge Gefäße. Sie müssen winzig sein und innen viel Platz für ihre Fracht lassen."), ("Nervenzelle", "Gesucht: Zellen für eine Fernverbindung. Sie sollen Informationen vom Rückenmark bis zum großen Zeh übermitteln."),
        ("Muskelzelle", "Gesucht: Zellen für den Oberarm. Sie müssen sich verkürzen können und dabei viel Energie umsetzen."), ("Hautzelle", "Gesucht: Zellen für die Außenseite des Körpers. Sie sollen wie ein Dach dicht zusammenschließen.")))) + '</div>' + R.knoepfe(True) + '<p class="pr-hilfe"><b>Satzbausteine:</b> Die Anzeige passt zu …, weil die Zelle … ist. / … hat.</p></div>', "ge-dicht"),

    folie("Steckbriefe", kopfzeile("Sicherung, Steckbriefe", 4, "alle"), "Vier Zelltypen im Überblick", '<div class="zd-tab"><p class="pr-tipp" style="margin:0 0 8px">Tippe ein Feld an, um Bau und Funktion zu sehen.</p>' + R.tabelle(("Bild", "Zelltyp", "Bau", "Funktion"), [(z[1], z[0], z[2], z[3]) for z in ZELLTYPEN], "Alle zeigen", ("180px", "190px")).replace('<td><b><img', '<td><b><img') + '</div>' + R.nachweis("muskelgewebe", "blutzelle-rem", "haut", R.NERVENZELLE), "ge-dicht"),

    folie("Spezialisten", kopfzeile("Erarbeitung 3", 5, "in der Gruppe, Arbeitsblatt"), "Alleskönner oder Spezialisten?", R.zwei(auftrag(3, "<b>Erkläre</b>, warum der Körper Spezialisten braucht und nicht lauter gleiche Zellen, die alles können.", "●●○ E–F") + '<p class="pr-tipp">Schreibt 1 bis 2 Sätze. Ein Teammitglied trägt sie vor.</p>' + R.schreib("Unsere Sätze", "Hier eintippen", 210),
          '<div class="ge-text"><h3>Wortspeicher</h3><p>Ar-beits-tei-lung<br>Auf-ga-be<br>Bau<br>Ge-we-be<br>spe-zi-a-li-siert</p><p><b>Satzanfang:</b> Spezialisierte Zellen …, weil …</p></div><p class="pr-hilfe"><b>Zusatz ●●●:</b> Buch S. 25, M1, Aufgabe 5</p>', "minmax(0,1fr) 380px"), "ge-dicht"),

    folie("Ebenenleiter", kopfzeile("Sicherung, Ebenenleiter", 5, "alle, Tafel"), "Von der Zelle zum Organismus", '<div data-ablegen>' + auftrag(4, "<b>Ordne</b> die Begriffe den Ebenen zu. Beispiel: Muskel.", "●○○ D") + '<div class="zd-leiter"><b>Zelle</b><i>→</i><b>Gewebe</b><i>→</i><b>Organ</b><i>→</i><b>Organismus</b>' + "<span></span>".join(R.ziel(w, "Feld unter " + n) for w, n in (("Muskelzelle", "Zelle"), ("Muskelgewebe", "Gewebe"), ("Oberarmmuskel", "Organ"), ("Mensch", "Organismus"))) + '</div>' + R.vorrat("Oberarmmuskel", "Mensch", "Muskelzelle", "Muskelgewebe") + R.knoepfe(True) + '<p class="pr-tipp">Jedes Wort passt zu genau einer Ebene.</p></div>', "ge-dicht"),

    R.merksatz(4, "alle, ins Heft", "Bei der Entwicklung bekommen Zellen unterschiedliche Aufgaben und bilden dazu passende Strukturen aus. Das nennt man {Differenzierung}. Zellen mit gleicher Aufgabe bilden ein {Gewebe}, mehrere {Gewebe} bilden ein Organ und mehrere Organe einen {Organismus}.",
               ("Differenzierung", "Gewebe", "Gewebe", "Organismus"), titel_="Merksatz", vorn=R.FRAGE, aufgabe="<b>Ergänze</b> den Merksatz. Schreibe ihn danach ins Heft."),

    folie("Modellkritik", kopfzeile("Sicherung, Modellkritik", 3, "alle, Blitzlicht"), "Ist die Kette ein gutes Modell?", R.zwei(auftrag(5, "<b>Vergleiche</b> die Gewebekette vom Anfang mit einem echten Muskelgewebe. <b>Nenne</b>, was das Modell richtig zeigt und was nicht.", "●●● F") + '<div class="zd-paar" style="margin-top:20px"><div><h3>Das Modell zeigt richtig …</h3>%s</div><div><h3>Das Modell zeigt nicht …</h3>%s</div></div>' % (R.schreib("Zeigt richtig", "", 220), R.schreib("Zeigt nicht", "", 220)), R.foto("muskelgewebe", "Muskelgewebe unter dem Mikroskop", "Echtes Muskelgewebe") + R.nachweis("muskelgewebe"), "minmax(0,1fr) 420px"), "ge-dicht"),

    quiz(1, 5, "Eine Zelle in der Darmwand hat eine stark gefaltete Oberfläche. Welche Aufgabe passt am besten zu ihr?", (("Signale weiterleiten", False, "Nein. Zellen, die Signale weiterleiten, haben lange, dünne Fortsätze."), ("Nährstoffe aufnehmen", True, "Richtig. Eine große Oberfläche bietet viel Platz zur Aufnahme von Stoffen."), ("Sich zusammenziehen", False, "Nein. Zellen, die sich zusammenziehen, sind lang gestreckt und haben viele Mitochondrien."))),
    quiz(2, 0, "Wie nennt man viele Zellen mit gleicher Aufgabe, die zusammenarbeiten?", (("Organ", False, "Nein. Ein Organ besteht aus mehreren Geweben."), ("Gewebe", True, "Richtig. Viele Zellen mit gleicher Aufgabe bilden ein Gewebe."), ("Organismus", False, "Nein. Der Organismus ist das ganze Lebewesen."))),
    quiz(3, 0, "Welche Aussage stimmt?", (("Alle Körperzellen eines Menschen haben verschiedene Erbsubstanz.", False, "Nein. Alle Körperzellen enthalten dieselbe Erbsubstanz."), ("Bei spezialisierten Zellen passt der Bau zur Aufgabe.", True, "Richtig. Der Bau der Zelle passt zu ihrer Aufgabe."), ("Ein Organ besteht nur aus einer einzigen Zelle.", False, "Nein. Organe bestehen aus mehreren Geweben."))),

    folie("Leben in der Höhe", kopfzeile("Vertiefung, Geografie", 5, "zu zweit"), "Leben in der Höhe", R.zwei(R.foto("himalaya", "Ein Ort mit bunten Dächern an einem steilen Hang im Himalaya", "Ein Ort im Himalaya, Nepal") + R.nachweis("himalaya") + '<div class="ge-text" style="margin-top:12px"><p>Im Himalaya oder in den Anden ist die Luft dünn. Mit jedem Atemzug nimmt der Körper weniger Sauerstoff auf.</p><p>Wer längere Zeit in großer Höhe ist, bildet nach einiger Zeit mehr rote Blutzellen. Deshalb trainieren manche Sportlerinnen und Sportler im Hochgebirge.</p></div>',
          auftrag(1, "<b>Erkläre</b>, warum mehr rote Blutzellen in großer Höhe helfen.", "●●○ E") + auftrag(2, "<b>Nenne</b> zwei Schwierigkeiten, die das Leben im Hochgebirge für Menschen mit sich bringt.", "●○○ D") + '<p class="pr-hilfe"><b>Wortspeicher:</b> ro-te Blut-zel-le · Sau-er-stoff · Hoch-ge-bir-ge · Hö-he</p>' + R.schreib("Antwort", "Hier eintippen", 170), "480px minmax(0,1fr)"), "ge-dicht zd-hoch"),

    R.ich_kann(2, ("Ich kann <b>beschreiben</b>, wie der Bau einer Zelle zu ihrer Aufgabe passt.", "Ich kann <b>erklären</b>, warum der Körper spezialisierte Zellen braucht.", "Ich kann die Ebenen von der Zelle bis zum Organismus <b>ordnen</b>.", "Ich kann <b>erklären</b>, warum mehr rote Blutzellen in großer Höhe helfen.")),
]

R.zeige("zelldifferenzierung", "Zelldifferenzierung (Bio 7)", "Präsentation Biologie Klasse 7: Vier spezialisierte Zellen, Bau und Funktion, von der Zelle zum Organismus.", FOLIEN, STIL, direkt=True)
