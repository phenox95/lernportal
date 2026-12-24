#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Fotosynthese und Zellatmung. Schreibt ../praesentation/index.html"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

STIL = """
.fz-bild { position: relative; height: 480px; overflow: hidden; }
.fz-bild img { display: block; width: 100%; height: 480px; object-fit: cover; object-position: 42% 50%; }
.fz-wege { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 18px 24px; margin: 12px 0; }
.fz-wege > div { padding: 12px 18px; background: var(--color-paper-2); }
.fz-wege p { margin: 0; font-size: 20px; }
.fz-wege .ze-gl { margin: 6px 0 0; }
.fz-wege .ub-ziel { min-width: 215px; background: #fff; }
.fz-tn { width: 100%; border-collapse: collapse; margin: 8px 0 12px; }
.fz-tn th, .fz-tn td { padding: 8px 10px; border-bottom: 2px solid var(--color-line, #c9d0bf); font-size: 20px; text-align: left; }
.fz-tn td b { display: block; font-size: 18px; font-weight: 400; }
.fz-kl { display: inline-block; margin-right: 10px; padding: 1px 10px; background: #072311; color: #fff; font-size: 16px; font-weight: 700; }
.fz-satz { margin: 8px 0; font-size: 21px; line-height: 2.5; }
.fz-satz .ub-ziel { display: inline-block; min-width: 130px; height: 44px; margin: 0 4px; vertical-align: middle; line-height: 1.2; }
.fz-satz .ub-ziel .ub-karte { width: 100%; min-height: 40px; padding: 2px 8px; text-align: center; font-weight: 700; }
html.lp-lesen-schmal .pr-folie .fz-bild, html.lp-lesen-schmal .pr-folie .fz-bild img { height: 320px !important; }
.fz-foto img { width: 100%; height: 430px; object-fit: cover; }
"""


def kl(*w):
    """Kennzeichnung der Lerngruppe"""
    return "".join('<span class="fz-kl">%s</span>' % x for x in w)


def diagramm():
    """M3: Umsatz von Fotosynthese und Zellatmung über 24 Stunden, Modelldaten"""
    x, y = lambda h: 60 + h * 26, lambda v: 340 - v * 270
    kurve = " L".join("%.1f %.1f" % (x(6 + i / 4), y(math.sin(math.pi * i / 48))) for i in range(49))
    return ('<svg viewBox="0 0 710 420" role="img" aria-label="Diagramm: Die Fotosynthese steigt ab 6 Uhr, erreicht um 12 Uhr den höchsten Wert und fällt bis 18 Uhr auf null. Die Zellatmung bleibt den ganzen Tag gleich hoch. Nachts läuft nur die Zellatmung."><g font-family="Andika, sans-serif" font-size="20" fill="#1b241d">'
            '<rect x="60" y="40" width="156" height="300" fill="#22384A"/><rect x="528" y="40" width="156" height="300" fill="#22384A"/><rect x="216" y="40" width="312" height="300" fill="#FFF6D6"/>'
            + "".join('<text x="%d" y="70" text-anchor="middle" fill="#fff">dunkel</text>' % a for a in (138, 606)) + '<text x="248" y="70" text-anchor="middle" fill="#8A5A00">hell</text>'
            + '<path d="M%s Z" fill="#1F6A19" opacity=".16"/><path d="M60 340 H216 L%s L684 340" fill="none" stroke="#1F6A19" stroke-width="6" stroke-linejoin="round"/>' % (kurve, kurve)
            + '<path d="M60 %.1f H684" stroke="#fff" stroke-width="8"/><path d="M60 %.1f H684" stroke="#C0451C" stroke-width="5" stroke-dasharray="14 9"/>' % (y(.3), y(.3))
            + '<path d="M60 24 V340 H700" fill="none" stroke="#1b241d" stroke-width="3"/><path d="M54 32 L60 18 L66 32Z M692 334 L706 340 L692 346Z"/>'
            + "".join('<path d="M%d 340 v8" stroke="#1b241d" stroke-width="2"/><text x="%d" y="370" text-anchor="middle">%d</text>' % (x(h), x(h), h) for h in (0, 6, 12, 18, 24))
            + '<text x="372" y="402" text-anchor="middle" font-weight="700">Uhrzeit (Stunden)</text><text x="76" y="24" font-size="18">Umsatz (Modelldaten, ohne Einheit)</text><text x="372" y="170" text-anchor="middle" font-weight="700" font-size="23" fill="#1F6A19">Fotosynthese</text><text x="372" y="%.0f" text-anchor="middle" font-weight="700" font-size="21" fill="#9A3412">Zellatmung (gestrichelt)</text></g></svg>' % (y(.3) + 34))


DIA = R.weiss(diagramm(), "M3: Vereinfachte Modelldaten, eigene Darstellung")
punkt = lambda x, y, tx, ty, n, w: '<path d="M%d %d L%d %d" stroke="#fff" stroke-width="13"/><path d="M%d %d L%d %d" stroke="#1b241d" stroke-width="6"/><circle cx="%d" cy="%d" r="12" fill="#1b241d" stroke="#fff" stroke-width="4"/><text x="%d" y="%d" text-anchor="%s" font-family="Andika, sans-serif" font-size="58" font-weight="700" fill="#1b241d">%s</text>' % ((x, y, tx, ty) * 2 + (x, y, tx + (14 if w == "start" else -14), ty + 18, w, n))  # noqa: E731
ZELLE = R.zellschema("Pflanzenzelle, oben aufgeschnitten, mit Chloroplast und Mitochondrium", punkt(200, 540, 20, 640, "Chloroplast", "end") + punkt(1368, 598, 1590, 690, "Mitochondrium", "start"), 500)


def saetze(html, *woerter):
    n = [0]
    import re

    def feld(m):
        n[0] += 1
        return R.ziel(m.group(1), "Lücke %d" % n[0])
    return '<p class="fz-satz">%s</p>%s%s' % (re.sub(r"\{(.+?)\}", feld, html), R.vorrat(*woerter), R.knoepfe(True))


def prueft(*w):
    return R.prueft(w, "Prüft die Antwort")


FOLIEN = [
    titel(R.PHASE, "Fotosynthese und Zellatmung", "Zwei Vorgänge, ein Kreislauf", R.FOTOS.figur("moosglas", "Verschiedene Moose in einem runden Glas auf einer Fensterbank", "Moose im Glas.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, im Heft"), "Die Wortgleichung der Zellatmung", '<div data-ablegen>' + auftrag(1, "<b>Ergänze</b> die Wortgleichung der Zellatmung.", "●●○ E") + R.gleichung(("Traubenzucker", "+", "{Sauerstoff}", "→", "{Kohlenstoffdioxid}", "+", "Wasser", "+", "{Energie}")) + '<div style="height:8px"></div>' + R.vorrat("Energie", "Sauerstoff", "Kohlenstoffdioxid") + R.knoepfe(True) + '</div>', "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle, wir sehen genau hin"), "Ein Garten in der Flasche", R.zwei('<div class="fz-bild">' + bild("flaschengarten.jpg", 1408, 768, "Große verschlossene Glasflasche auf einer Fensterbank, darin wachsen grüne Pflanzen") + '</div><p class="pr-nachweis ge-fest">Bild: KI-generiert (Gemini)</p>',
          '<p style="font-size:27px">Das Glas ist fest verschlossen.</p><p style="font-size:27px">Zuletzt gegossen: <b>1972</b>.</p><p style="font-size:27px">Licht kommt hinein. Luft kommt nicht hinein.</p>', "760px minmax(0,1fr)"), "ge-dicht pr-dunkel"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]),

    folie("M1", kopfzeile("Erarbeitung, M1", 5, "allein, dann zu zweit"), "Zwei Vorgänge in der Pflanzenzelle", '<div data-ablegen>' + auftrag("A1", "<b>Ordne</b> den Wegen je zwei Stoffe <b>zu</b>.", "●●○ E") + '<div style="width:640px;margin:0 auto">' + ZELLE + '</div><div class="fz-wege"><div><p><b>Weg 1:</b> Chloroplast → Mitochondrium</p>' + R.gleichung(("{Traubenzucker|Sauerstoff}", "+", "{Traubenzucker|Sauerstoff}")) + '</div><div><p><b>Weg 2:</b> Mitochondrium → Chloroplast</p>' + R.gleichung(("{Kohlenstoffdioxid|Wasser}", "+", "{Kohlenstoffdioxid|Wasser}")) + '</div></div>' +
          R.vorrat("Wasser", "Sauerstoff", "Traubenzucker", "Kohlenstoffdioxid") + R.knoepfe(True) + '</div>', "ge-dicht"),

    folie("M2 und M3", kopfzeile("Erarbeitung, nur 7s", 6, "allein, oder das Tandem liest vor"), "Tag und Nacht", R.zwei(R.lesetext(("Ein Glas ist fest verschlossen. Darin wächst eine Pflanze. Das Glas steht am Fenster. Licht kommt hinein. Luft nicht.", "Mit Licht bildet die Pflanze <b>Traubenzucker</b> und <b>Sauerstoff</b>. Die Zellen brauchen beides für die <b>Zellatmung</b>.", "Bei der Zellatmung entstehen <b>Kohlenstoffdioxid</b> und <b>Wasser</b>. Die <b>Fotosynthese</b> braucht Kohlenstoffdioxid und Wasser."), "M2"),
          kl("7s") + auftrag("A2", "<b>Entscheide</b>: Was läuft am Tag, was in der Nacht?", "●○○ D") + R.janein(("", "Fotosynthese", "Zellatmung"), (("Am Tag (mit Licht)", True, True), ("In der Nacht (dunkel)", False, True)), "minmax(0,1fr) 165px 165px"), "520px minmax(0,1fr)"), "ge-dicht"),

    folie("Vergleich", kopfzeile("Erarbeitung, Vergleichen", 6, "allein, dann zu zweit"), "Fotosynthese und Zellatmung vergleichen", kl("7s A3", "7g A2") + auftrag("A", "<b>Vergleiche</b> Fotosynthese und Zellatmung. <b>Ergänze</b> die Tabelle. Dann tippt auf die Felder.", "●●○ E") +
          R.tabelle(("Merkmal", "Fotosynthese", "Zellatmung"), (("Ort in der Zelle", "Chloroplast", "Mitochondrium"), ("Braucht", "Kohlenstoffdioxid, Wasser (und Licht)", "Traubenzucker, Sauerstoff"), ("Es entsteht", "Traubenzucker, Sauerstoff", "Kohlenstoffdioxid, Wasser, Energie"), ("Braucht Licht?", "ja", "nein")), spalten=("230px",)), "ge-dicht"),

    folie("Diagramm 1", kopfzeile("Erarbeitung, M3, nur 7g", 4, "allein, dann zu zweit"), "Tag und Nacht in der Flasche", '<div data-ablegen>' + R.zwei(DIA, kl("7g") + auftrag("B1", "<b>Beschreibe</b> M3: <b>Ergänze</b> die Sätze.", "●●○ F") + saetze("Die Fotosynthese beginnt um {6} Uhr. Ihr höchster Wert liegt um {12} Uhr. Die Zellatmung läuft {den ganzen Tag}.", "12", "nur am Tag", "6", "den ganzen Tag", "18"), "690px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Diagramm 2", kopfzeile("Erarbeitung, M3, nur 7g", 5, "allein, dann zu zweit"), "Was passiert mit dem Sauerstoff?", '<div data-ablegen>' + R.zwei(DIA, kl("7g") + auftrag("B2", "<b>Erkläre</b> mit M3: <b>Ergänze</b> die Sätze.", "●●● F–G") + saetze("Am Tag ist die Fotosynthese {stärker} als die Zellatmung. Darum: Sauerstoff in der Flasche {nimmt zu}. In der Nacht läuft nur die {Zellatmung}. Darum: Sauerstoff {nimmt ab}.", "nimmt ab", "stärker", "Zellatmung", "nimmt zu", "schwächer", "Fotosynthese"), "600px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Merksatz", kopfzeile("Sicherung, Merksatz", 8, "allein, dann alle"), "Unser Merksatz", R.FRAGE + auftrag("S1", "<b>Formuliere</b> einen Merksatz zum Stoffkreislauf. <b>Lies</b> ihn deinem Partner vor.", "●●○ E–F") + R.schreib("Merksatz der Klasse", "Merksatz der Klasse", 84) + R.prueft(("Die Fotosynthese bildet Traubenzucker und Sauerstoff.", "Die Zellatmung braucht beides.", "Die Zellatmung bildet Kohlenstoffdioxid und Wasser.", "Die Stoffe kreisen."), "Prüft den Merksatz der Klasse") +
          R.kurz("Die Fotosynthese bildet <b>Traubenzucker</b> und <b>Sauerstoff</b>. Die Zellatmung braucht beides und bildet <b>Kohlenstoffdioxid</b> und <b>Wasser</b>. Die <b>Stoffe kreisen</b>. Die Energie kreist nicht.", "Vorschlag zeigen"), "ge-dicht"),

    folie("Das Glas", kopfzeile("Transfer, Erklären", 6, "allein oder zu zweit"), "Das Glas ohne Luft von außen", R.zwei(kl("7s A4", "7g A3") + auftrag("A", "<b>Erkläre</b>, warum die Pflanze im Glas ohne Luft von außen lange lebt.", "●●○ E") + prueft("Die Fotosynthese bildet Traubenzucker und Sauerstoff.", "Die Zellatmung braucht beides und bildet Kohlenstoffdioxid und Wasser.", "Das braucht die Fotosynthese wieder: Es ist ein Kreislauf.", "Von außen kommt nur Licht."),
          '<div class="fz-foto">' + R.FOTOS.img("moosglas", "Moose in einem runden Glas") + '</div>' + R.nachweis("moosglas"), "minmax(0,1fr) 440px"), "ge-dicht"),

    folie("Schlafzimmer", kopfzeile("Transfer, Beurteilen", 6, "allein oder zu zweit"), "Pflanzen im Schlafzimmer", auftrag("A5", "<b>Beurteile</b> die Aussage: „Pflanzen im Schlafzimmer nehmen nachts den Sauerstoff weg.“", "●●● F–G") + prueft("Auch Pflanzen betreiben nachts Zellatmung. Sie verbrauchen dabei Sauerstoff.", "Ein Mensch braucht viel mehr Sauerstoff.", "Urteil: Die Aussage stimmt nur zum Teil."), "ge-dicht"),

    folie("Stoffe und Energie", kopfzeile("Transfer, nur 7g", 6, "allein oder zu zweit"), "Stoffe kreisen, Energie nicht", kl("7g") + auftrag("B3", "<b>Erläutere</b>, warum die Stoffe in der Flasche kreisen, die Energie aber nicht. <b>Nutze</b> M1.", "●●● G") + prueft("Stoffe: Fotosynthese und Zellatmung nutzen dieselben Stoffe immer wieder.", "Energie: Licht kommt hinein, Wärme geht hinaus.", "Die Energie wird nicht wieder zu Licht."), "ge-dicht"),

    folie("Exit-Ticket", kopfzeile("Reflexion", 4, "allein, auf einem Zettel"), "Exit-Ticket", R.FRAGE + auftrag("A6", "<b>Beantworte</b> unsere Frage von heute in zwei Sätzen.", "●●○ E") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Die Fotosynthese bildet … und … Die Zellatmung braucht … und bildet …</p>', "ge-dicht"),
]

R.zeige("fotosynthese-zellatmung", "Fotosynthese und Zellatmung (Bio 7)", "Präsentation Biologie Klasse 7: Wie Fotosynthese und Zellatmung zusammenhängen, am Beispiel eines verschlossenen Glases.", FOLIEN, STIL)
