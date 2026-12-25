#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 7, Risikoräume, Hochwasser am Jangtse (Doppelstunde oder zwei Stunden). Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, selbst, titel  # noqa: E402

STIL = """
.ja-kette { margin: 0 0 16px; font-size: 30px; line-height: 1.75; color: var(--color-ink); }
.ja-karte text { font: 700 34px Andika, sans-serif; fill: #14201c; paint-order: stroke; stroke: #fff; stroke-width: 9px; stroke-linejoin: round; }
.ja-karte .fluss { font-style: italic; fill: #14508c; }
.ja-karte .land { font-size: 60px; letter-spacing: 34px; }
.ja-karte circle { fill: #9a3b1e; stroke: #fff; stroke-width: 5; }
.ja-stufen .ub-ziel { display: block; min-height: 48px; }
.ja-stufen .ub-karte { min-height: 44px; padding: 5px 14px; font-size: 20px; }
.ja-stufen .ub-ziel .ub-karte { width: 100%; }
.ja-stufen .ja-platz { display: grid; grid-template-columns: 34px minmax(0, 1fr); -webkit-align-items: center; align-items: center; margin: 0 0 22px; }
.ja-stufen .ja-platz b { font: 600 28px/1 var(--font-display, serif); color: var(--color-accent); }
.ja-stufen .ja-platz + .ja-platz { position: relative; }
.ja-stufen .ja-platz + .ja-platz::before { content: "↓"; position: absolute; left: 50%; top: -25px; font-size: 24px; line-height: 1; }
.ja-stufen .ub-vorrat { display: block; margin: 0; }
.ja-stufen .ub-vorrat .ub-karte { display: block; margin: 0 0 10px; }
.ja-stimmen .ri-foto img { height: 290px; object-fit: cover; object-position: 50% 100%; }
.ri-tab .pr-tab { table-layout: fixed; }
.ja-zitat { margin: 0; padding: 22px 26px; background: rgba(255, 255, 255, .09); font: 500 32px/1.3 var(--font-display, serif); color: var(--color-tinte-kopf); }
.ja-strasse img { height: 450px; object-fit: cover; object-position: 50% 40%; }
.ja-wirkung { margin: 0 0 22px; padding: 0; list-style: none; }
.ja-wirkung .pr-schritt { margin: 0 0 30px !important; }
.ja-wirkung .pr-schritt > div { position: relative; padding: 14px 20px; background: var(--color-paper-2); font-size: 25px; line-height: 1.3; }
.ja-wirkung .pr-schritt + .pr-schritt > div::before { content: "↓"; position: absolute; left: 24px; top: -32px; font-size: 28px; line-height: 1; color: var(--color-accent); }
.ja-pegel { display: grid; grid-template-columns: repeat(6, 1fr); grid-gap: 0; border-bottom: 5px solid var(--color-ink); }
.ja-pegel .ub-zahl { display: block; width: 100%; border-left: 2px solid var(--color-rule); }
.ja-pegel div:last-child .ub-zahl { border-right: 2px solid var(--color-rule); }
.ja-pegel .ub-anz { display: -webkit-flex; display: flex; -webkit-flex-wrap: wrap; flex-wrap: wrap; -webkit-align-content: flex-end; align-content: flex-end; -webkit-justify-content: center; justify-content: center; height: 232px; overflow: hidden; background: var(--color-druck-papier); }
.ja-pegel .ub-anz i { width: 34px; font-size: 40px; font-style: normal; font-weight: 700; line-height: 32px; text-align: center; color: var(--color-accent); }
.ja-pegel .ub-anz s { display: none; }
.ja-pegel .ja-nr { display: block; padding: 8px 0; background: var(--color-ink); color: var(--color-paper); font-size: 32px; font-weight: 700; text-align: center; }
.lp-lesen-schmal .ja-pegel .ub-anz i { width: 18px; font-size: 26px; line-height: 24px; }
.ja-enden { display: -webkit-flex; display: flex; -webkit-justify-content: space-between; justify-content: space-between; margin: 8px 0 0; font-size: 24px; font-weight: 700; }
"""

ORTE = {"Chongqing": (106.55, 29.56, "end", -20, 54), "Drei-Schluchten-Damm": (111.0, 30.82, "end", 50, -28), "Wuhan": (114.3, 30.6, "start", -8, -26), "Nanjing": (118.8, 32.06, "end", -20, -18), "Shanghai": (121.47, 31.23, "start", 22, 14), "Nanchang": (115.88, 28.68, "start", 22, 26), "Changsha": (112.94, 28.23, "end", -20, 30)}


def buchbild(datei, w, h, alt, cls=""):
    """Diercke-Abbildungen der Stunde, von Felix für das Portal freigegeben"""
    return '<div class="ri-foto %s">%s</div>' % (cls, R.bild("../bilder/%s.jpg" % datei, w, h, alt))


def kartennamen():
    w, h = 1800, 967
    s = '<svg class="ja-karte" viewBox="0 0 %d %d" aria-hidden="true"><text class="land" x="760" y="330">CHINA</text>' % (w, h)
    s = s.replace("CHINA", "China")
    for n, (lon, lat, anker, dx, dy) in ORTE.items():
        x, y = R.lage("jangtse", lon, lat)
        x, y = x * w / 100, y * h / 100
        s += '<circle cx="%.0f" cy="%.0f" r="11"/><text x="%.0f" y="%.0f" text-anchor="%s">%s</text>' % (x, y, x + dx, y + dy, anker, n)
    return s + '<text class="fluss" x="430" y="250">Jangtse</text><text x="230" y="205" text-anchor="middle">Hochland von Tibet</text><text class="fluss" x="1640" y="640" text-anchor="middle">Pazifischer</text><text class="fluss" x="1640" y="682" text-anchor="middle">Ozean</text></svg>'


def ort(name, f, r):
    x, y = R.lage("jangtse", *ORTE[name][:2])
    return dict(f="<b>Tippe</b> auf %s." % f, n=name, z=[[x, y, r]], t="Richtig.")


QUIZ = [ort("Chongqing", "Chongqing", 5), ort("Drei-Schluchten-Damm", "den Drei-Schluchten-Damm", 4.5), ort("Wuhan", "Wuhan", 4.5), ort("Shanghai", "Shanghai", 5),
        dict(f="<b>Tippe</b> auf den Pazifischen Ozean.", n="Pazifischer Ozean", z=[[92, 62, 9], [90, 40, 6], [94, 30, 6], [85, 82, 6], [75, 95, 6]], t="Richtig.")]
ABFLUSS = R.saeulen([33, 37, 48, 60, 100], 120, 20, "Säulendiagramm: Von 100 Litern Regen fließen bei dichtem Wald 33 Liter direkt ab, bei Dauerwiese 37, bei Weide 48, bei Ödland 60, bei versiegelten Flächen 100.", 640, 380,
                    ["Wald (dicht)", "Dauerwiese", "Weide", "Ödland", "versiegelte Flächen"], ["Wald", "Dauerwiese", "Weide", "Ödland", "versiegelt"], einheit="Liter von 100 Litern Regen, die direkt abfließen")
KARTEN = (("pegel", "Viel Wasser fließt in den Jangtse. Der Pegel steigt."), ("falsch", "Der Pegel sinkt."), ("regen", "Der Sommermonsun bringt viel Regen in das Einzugsgebiet."), ("ufer", "Der Fluss tritt über die Ufer. Es gibt eine Überschwemmung."), ("schnee", "Im Frühjahr schmilzt der Schnee."))
stufe = lambda i: '<div><button type="button" class="ub-zahl" aria-label="Stufe %d%s"><span class="ub-anz"></span><span class="ja-nr">%d</span></button></div>' % (i, {0: ", Ich bleibe am Fluss", 5: ", Ich ziehe weg"}.get(i, ""), i)
felder = lambda namen, zeilen: '<div class="ri-tab ub-voll"><table class="pr-tab"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % ("".join("<th>%s</th>" % n for n in namen), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % R.schreib("%s %d" % (n, z + 1)) for n in namen) for z in range(zeilen)))


def skala():
    s = '<svg viewBox="0 0 560 150" width="560" height="150" role="img" aria-label="Skala von 0, Ich bleibe am Fluss, bis 5, Ich ziehe weg"><path d="M30 60H530" stroke="#1d2e28" stroke-width="5"/>'
    for i in range(6):
        s += '<circle cx="%d" cy="60" r="24" fill="#fffef8" stroke="#1d2e28" stroke-width="4"/><text x="%d" y="69" text-anchor="middle" style="font:700 26px Andika,sans-serif;fill:#1d2e28">%d</text>' % (30 + i * 100, 30 + i * 100, i)
    return s + '<text x="4" y="124" style="font:700 22px Andika,sans-serif;fill:#1d2e28">Ich bleibe am Fluss</text><text x="556" y="124" text-anchor="end" style="font:700 22px Andika,sans-serif;fill:#1d2e28">Ich ziehe weg</text></svg>'


FOLIEN = [
    titel(R.PHASE, "Hochwasser am Jangtse", "Teil 1 und Teil 2", R.FOTOS.figur("china-schiff", "Ein Frachtschiff voller Lastwagen fährt auf dem braunen Jangtse.", "", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:78px">'),

    folie("Do Now", kopfzeile("Teil 1, Do Now", 3, "allein, schriftlich"), "Kette aus der letzten Stunde", auftrag("a", "<b>Ergänze</b> die Kette aus der Monsun-Stunde. Schreibe die Wörter in die Lücken.", "●○○ D") +
          '<p class="ja-kette">Sommer → Südwestmonsun → feuchte Luft vom %s → steigt am %s auf → %s</p>' % tuple(R.luecke("Lücke %d" % i, 190) for i in (1, 2, 3)) + '<p class="pr-hilfe"><b>Wortspeicher:</b> Meer · Gebirge · Regen</p>' +
          R.kurz("Sommer → Südwestmonsun → feuchte Luft vom <b>Meer</b> → steigt am <b>Gebirge</b> auf → <b>Regen</b>", "Lösung zeigen")),

    folie("Impuls", kopfzeile("Teil 1, Impuls", 2, "alle"), "Eine Straße in China", R.zwei('<div class="pr-schritt" data-s="1">' + buchbild("hochwasser-strasse", 1045, 1100, "Eine überflutete Straße in Südwestchina. Das braune Wasser steht hoch, kleine Boote fahren zwischen den Häusern.", "ja-strasse") + R.nachweis("Südwestchina. Foto: Diercke Geographie 7/8, S. 32, M1 (Ausschnitt), Westermann") + '</div>',
          '<div class="ri-meldung pr-schritt" data-s="2"><p class="ri-ort">China · Juni 2010</p><p class="ri-zahl">mehr als 10 Millionen</p><p>Menschen sind von einem Hochwasser betroffen. Viele Flüsse treten über die Ufer.</p><small>Nach Spiegel, 20.06.2010 (Schulbuch Diercke, S. 33).</small></div>', "600px minmax(0,1fr)"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(3, R.IMPULSE),

    folie("Karte", kopfzeile("Teil 1, Orientierung", 6, "zu zweit"), "Wo liegt der Jangtse?", auftrag(1, "<b>Lokalisiere</b> die Orte in der Karte. <b>Tippe</b> auf die Stelle, die gefragt ist.", "●○○ D") +
          R.treffer([R.kartenbild("jangtse", "Reliefkarte von China mit dem Jangtse vom Hochland von Tibet bis zum Pazifischen Ozean")], QUIZ, True, kartennamen(), R.nachweis(R.RELIEF) + R.buch("Karte im Buch", R.bild("../bilder/karte-jangtse.jpg", 1100, 845, "Buchabbildung: Karte vom Jangtse mit Städten und Drei-Schluchten-Damm"), "Karte: Diercke Geographie 7/8, S. 32, M2, Westermann"), "Nächste Frage", breit=750), "ge-dicht"),

    folie("Diagramm", kopfzeile("Teil 1, Erarbeitung 1, Diagramm", 4, "allein"), "Wohin fließt der Regen?", '<div data-saeulen>' + R.zwei(ABFLUSS + '<p class="pr-tipp">Direkter Abfluss von 100 Litern Regenwasser in Bäche und Flüsse. Tippe eine Säule an, dann steht ihr Wert dran. Eigene Darstellung, Werte aus dem Schulbuch (Diercke, S. 33, M6) abgelesen und gerundet.</p>',
          auftrag(3, "<b>Vergleiche</b>, wie viel Regenwasser bei dichtem Wald und bei versiegelten Flächen direkt abfließt.", "●●○ E") + R.schreib("Antwort", "Antwort", 150) +
          '<p class="pr-hilfe"><b>Satzbausteine:</b> Bei Wald fließen … Liter ab. · Bei versiegelten Flächen … · Deshalb …</p>', "640px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Ursachen", kopfzeile("Teil 1, Erarbeitung 2, Text auswerten", 9, "allein, dann zu zweit"), "Woher kommt das Wasser?", R.zwei(
          '<div class="ge-text"><h3>M3 Ursachen</h3><p>Der Jangtse entspringt im Hochland von Tibet. Dann fließt er durch die chinesische Tiefebene.</p><p>Im Frühjahr schmilzt dort der Schnee. Im Sommer bringt der Monsun sehr viel Regen. Beides bestimmt, wie viel Wasser der Fluss führt.</p>'
          '<p>Der Mensch verstärkt das Problem. Er hat Wälder gerodet, Seen trockengelegt und den Fluss begradigt. Deiche engen den Fluss ein. Das Flussbett wird höher, und das Wasser tritt leichter über die Ufer.</p></div><p class="pr-tipp">Nach Schulbuch Diercke, S. 32, vereinfacht. Du darfst dir M3 vorlesen lassen.</p>',
          auftrag(4, "<b>Lies</b> M3 und <b>nenne</b> vier Ursachen. <b>Ordne</b> sie in die Tabelle.", "●●○ E") + auftrag(5, "<b>Erkläre</b> mit „weil“ und „deshalb“, warum der Jangtse im Sommer über die Ufer tritt.", "●●○ E") + felder(("Natur", "Mensch"), 2) +
          '<p class="pr-hilfe"><b>Wortspeicher:</b> Ein-zugs-ge-biet · Pe-gel · Som-mer-mon-sun · Schnee-schmel-ze · ver-sie-gelt</p>', "minmax(0,1fr) 540px"), "ge-dicht"),

    folie("Ursachenkette", kopfzeile("Teil 1, Sicherung", 7, "alle, an der Tafel"), "Unsere Ursachenkette", '<div data-ablegen class="ja-stufen">' + auftrag(1, "<b>Verknüpfe</b> die Ursachen zu einer Kette. <b>Ziehe</b> die Karten an die richtige Stelle. Eine Karte passt nicht.", "●●○ E") + '<div style="height:10px"></div>' +
          R.zwei("".join('<div class="ja-platz"><b>%d</b>%s</div>' % (i + 1, R.ziel(ok, "Platz %d" % (i + 1))) for i, ok in enumerate(("regen|schnee", "regen|schnee", "pegel", "ufer"))),
                 '<div class="ub-vorrat">' + "".join(R.karte(t, w) for w, t in KARTEN) + '</div>', "minmax(0,1fr) minmax(0,1fr)") + R.knoepfe(True) +
          '<p class="pr-hilfe"><b>Verstärker durch den Menschen:</b> Wälder gerodet, Seen trockengelegt, Fluss begradigt, Deiche gebaut.</p></div>', "ge-dicht"),

    folie("Exit-Ticket", kopfzeile("Teil 1, Exit-Ticket", 5, "allein"), "Was kann ich jetzt?", selbst(("Ich kann den Jangtse in der Karte <b>lokalisieren</b>.", "Ich kann den Pegel im Diagramm <b>beschreiben</b>.", "Ich kann <b>erklären</b>, warum der Jangtse im Sommer über die Ufer tritt.")) +
          '<div style="height:18px"></div>' + auftrag("→", "<b>Formuliere</b> eine Frage dazu, was nach der Überschwemmung passiert.", "●●○ E") + R.schreib("Exit-Ticket", "Hier schreiben", 90), "ge-dicht"),

    folie("Do Now Teil 2", kopfzeile("Teil 2, Do Now", 3, "allein, schriftlich"), "Ursachenkette", auftrag("a", "<b>Ergänze</b> die Ursachenkette aus der letzten Stunde.", "●○○ D") +
          '<p class="ja-kette">Sommermonsun → viel %s im Einzugsgebiet → der %s steigt → der Fluss tritt über die %s</p>' % tuple(R.luecke("Lücke %d" % i, 190) for i in (1, 2, 3)) + '<p class="pr-hilfe"><b>Wortspeicher:</b> Regen · Pegel · Ufer</p>' +
          R.kurz("Sommermonsun → viel <b>Regen</b> im Einzugsgebiet → der <b>Pegel</b> steigt → der Fluss tritt über die <b>Ufer</b>", "Lösung zeigen")),

    folie("Impuls Teil 2", kopfzeile("Teil 2, Impuls", 2, "alle"), "Zwei Stimmen", '<div class="pr-halb ja-stimmen">' + "".join('<div class="pr-schritt" data-s="%d">%s<div class="ja-zitat">%s<p class="pr-tipp" style="margin:10px 0 0">%s</p></div></div>' % (i, R.foto(f, alt), z, w) for i, f, alt, z, w in (
          (1, "china-schlucht", "Felder und Häuser an einem grünen Hang über dem braunen Jangtse.", "„Der Fluss gibt uns Wasser und fruchtbaren Boden.“", "Bäuerin am Jangtse"), (2, "china-bach", "Hochwasser in China: Braunes Wasser reicht bis an eine Brücke zwischen Häusern.", "„Der Fluss bedroht uns jedes Jahr.“", "Stadtbewohner am Jangtse"))) + '</div>'
          '<p class="pr-nachweis">Erfundene Aussagen zur Veranschaulichung. Links: am Jangtse, %s · Rechts: Hochwasser in Lanxi, China, 2014, %s</p>' % (R.FOTOS.nachweis("china-schlucht"), R.FOTOS.nachweis("china-bach")), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(3, R.IMPULSE).replace("pr-frage-ein", "pr-frage-ein-2"),

    folie("Folgen", kopfzeile("Teil 2, Erarbeitung 1, Text auswerten", 10, "allein, dann zu zweit"), "Was richtet das Hochwasser an?", R.zwei(
          '<div class="ge-text"><h3>M4 Folgen</h3><p>Im Juni 2010 regnet es in China tagelang sehr stark. Dutzende Flüsse treten über die Ufer. Staudämme brechen. Es gibt Erdrutsche. Straßen werden beschädigt und der Strom fällt aus. Tausende Häuser werden zerstört.</p>'
          '<p>Mehr als 10 Millionen Menschen sind betroffen. Über 500 000 Hektar Ackerland werden zerstört. Der Schaden beträgt mehr als 14 Milliarden Yuan (1,65 Milliarden Euro).</p></div><p class="pr-tipp">Nach Spiegel, 20.06.2010 (Schulbuch Diercke, S. 33, M5), vereinfacht. Du darfst dir M4 vorlesen lassen.</p>' + R.buch("Foto im Buch", R.bild("../bilder/zerstoerte-haeuser.jpg", 1100, 1033, "Zerstörte Häuser an einem Flussufer, vor den Häusern liegen Steine und Geröll."), "Foto: Diercke Geographie 7/8, S. 33, M3, Westermann"),
          auftrag(6, "<b>Lies</b> M4 und <b>nenne</b> je zwei Folgen für Menschen, Landwirtschaft und Stadt.", "●○○ D") + felder(("Menschen", "Landwirtschaft", "Stadt"), 2) + '<p class="pr-hilfe"><b>Wortspeicher:</b> Ern-te-aus-fall · Not-un-ter-kunft · Über-schwem-mung</p>', "minmax(0,1fr) 600px"), "ge-dicht"),

    folie("Wirkungskette", kopfzeile("Teil 2, Erarbeitung 2, Wirkungskette", 10, "zu zweit"), "Von der Ursache zur Folge", '<div class="ja-wirkung">' + "".join('<div class="pr-schritt" data-s="%d"><div><b>%d</b> &nbsp;%s</div></div>' % (i + 1, i + 1, t) for i, t in enumerate(
          ("Frühjahr Schneeschmelze, Sommer Monsunregen.", "Der Pegel steigt. Der Fluss tritt über die Ufer.", "Felder, Straßen und Häuser stehen unter Wasser.", "Die Ernte fällt aus. Menschen verlassen ihre Häuser."))) + '</div>' +
          auftrag(7, "<b>Verknüpfe</b> Ursachen und Folgen zu einer Wirkungskette. <b>Prüfe</b> die Kette deines Partners.", "●●○ E"), "ge-dicht", "data-aufbau data-einfach"),

    folie("Entscheiden", kopfzeile("Teil 2, Transfer, Pegel-Barometer", 7, "allein"), "Wer bleibt am Fluss?", R.zwei(auftrag(8, "<b>Entscheide</b> für dich: Würdest du am Jangtse wohnen bleiben oder wegziehen? Wähle eine Zahl von 0 bis 5.", "●○○ D") +
          auftrag(9, "<b>Begründe</b> deine Entscheidung mit weil oder deshalb. Nutze die Wirkungskette.", "●●○ E") + '<div style="height:16px"></div>' + skala() +
          '<p class="pr-hilfe"><b>Satzbausteine:</b> Ich bleibe, weil … · Ich ziehe weg, weil … · Deshalb setze ich mein Kreuz bei …<br><b>Wortspeicher:</b> Über-schwem-mung · Ern-te-aus-fall · Ein-zugs-ge-biet · Pe-gel</p>',
          R.foto("china-damm", "Der Drei-Schluchten-Damm am Jangtse. Rote Kräne stehen auf der langen Staumauer.") + '<p class="pr-tipp">Der Drei-Schluchten-Damm staut den Jangtse.</p>' + R.nachweis("china-damm"), "minmax(0,1fr) 460px"), "ge-dicht"),

    folie("Pegelmesser", kopfzeile("Teil 2, Transfer, Pegel-Barometer", 5, "alle"), "Pegelmesser der Klasse", auftrag(10, "<b>Setze</b> dein Kreuz auf den Pegelmesser. <b>Nenne</b> danach deine Begründung mit weil oder deshalb.", "●●○ E") + '<div data-zaehlen="kreuz"><div class="ja-pegel ub-raster-6">' +
          "".join(stufe(i) for i in range(6)) + '</div><p class="ja-enden"><span>Ich bleibe am Fluss</span><span>Ich ziehe weg</span></p><div class="ub-knoepfe"><button type="button" class="knopf ub-rueck">Zurück</button><button type="button" class="knopf ub-neu">Leeren</button><span class="pr-tipp" style="margin:0">Tippe auf eine Zahl, um ein Kreuz zu setzen.</span></div></div>', "ge-dicht"),

    folie("Auswertung", kopfzeile("Teil 2, Reflexion, Pegel-Barometer", 5, "alle, dann allein"), "Was fällt euch auf?", '<div class="ge-text" style="font-size:24px"><p>Wo stehen die meisten Kreuze? Was überrascht dich?</p><p>Wer steht ganz links oder ganz rechts? Warum dort?</p><p>Wer würde sein Kreuz verschieben? Welche Information fehlt?</p></div><div style="height:18px"></div>' +
          auftrag(11, "<b>Entwickle</b> eine Idee: Was müsste passieren, damit die Kreuze nach links wandern? <b>Schreibe</b> sie ins Heft.", "●●○ E") + R.schreib("Meine Idee", "Meine Idee", 100) + '<p class="pr-hilfe"><b>Satzbausteine:</b> Es müsste …, damit … · Wenn …, dann …</p><p class="pr-tipp">Einige Ideen lesen wir vor. In der nächsten Stunde geht es um Hochwasserschutz.</p>', "ge-dicht"),
]

R.zeige("jangtse-hochwasser", "Hochwasser am Jangtse (Geo 7)", "Präsentation Geografie Klasse 7: Ursachen und Folgen des Hochwassers am Jangtse erklären und entscheiden, ob man am Fluss bleibt.", FOLIEN, STIL)
