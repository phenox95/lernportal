#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Einzeller. Schreibt ../praesentation/index.html
Schulbuchbilder (Die Zelle, S. 46 und 47) liegen in ../praesentation/ und bleiben mit Quelle am Bild."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

STIL = """
.ei-weg { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 18px; }
.ei-weg .pr-schritt { display: block; margin: 0; padding: 18px 24px; background: var(--color-paper-2); font-size: 23px; line-height: 1.35; }
.ei-weg b { display: block; font-size: 26px; }
.gl-zeilen { font-size: 20px; }
.gl-zeilen h3 { margin: 0 0 6px; font-size: 24px; }
.ei-bild { padding: 8px; background: #fff; text-align: center; }
.ei-bild img { display: inline-block; width: auto; height: 420px; }
.pr-tab.ei-tab { font-size: 22px; }
.ei-kopf img { display: block; width: 150px; height: 60px; margin-top: 4px; object-fit: cover; }
"""
KONTROLLE = (("Sich fortbewegen", "Muskeln und Knochen", "Scheinfüßchen", "Wimpern"), ("Nahrung aufnehmen", "Mund", "Zelle umfließt die Nahrung", "Zellmund"), ("Nahrung verdauen", "Magen und Darm", "Nahrungsbläschen", "Nahrungsbläschen"),
             ("Reste ausscheiden", "After", "Zellmembran", "Zellafter"), ("Wasser abgeben", "Nieren", "pulsierendes Bläschen", "pulsierende Bläschen"))
EBENEN = (("Zellbestandteil (z. B. Zellkern)", True, True), ("Zelle", True, True), ("Gewebe", True, False), ("Organ", True, False), ("Organismus", True, True))
TAFEL = (("Bauebenen", "Zelle · Gewebe · Organ · Organismus", "Zellbestandteil · Zelle = Organismus"), ("Aufgaben des Lebens", "Organe (Mund, Magen, Nieren …)", "Zellbestandteile (Nahrungsbläschen, pulsierendes Bläschen …)"), ("Beispiele", "Muskelzelle, Nervenzelle", "Amöbe (Scheinfüßchen), Pantoffeltierchen (Wimpern, Zellmund)"))
M1 = ("Die <b>Amöbe</b> (Wechseltierchen) lebt in Tümpeln. Sie besteht aus nur 1 Zelle und ist etwa 0,5 mm groß. Sie hat einen großen Zellkern.", "Sie hat keine feste Form. Sie stülpt Zellplasma aus. Das sind Scheinfüßchen. Damit kriecht sie.", "Sie umfließt Nahrung mit ihrer Zelle. Die Nahrung liegt dann in einem Nahrungsbläschen. Darin wird sie verdaut. Die Nährstoffe gehen ins Zellplasma. Unverdauliche Reste bleiben im Bläschen. Das Bläschen verschmilzt mit der Zellmembran. So gelangen die Reste nach außen.", "Ein pulsierendes Bläschen pumpt ständig Wasser aus der Zelle.")
M2 = ("Das <b>Pantoffeltierchen</b> lebt in faulem Wasser. Es besteht aus nur 1 Zelle und ist etwa 0,3 mm lang. Es hat eine feste Form. Es hat einen großen Zellkern.", "Die Zelle ist dicht mit Wimpern besetzt. Die Wimpern schlagen ständig. So schwimmt es schnell.", "Nahrung nimmt es nur am Zellmund auf. Wimpern am Mundfeld strudeln die Nahrung hinein. Am Ende entsteht ein Nahrungsbläschen. Darin wird die Nahrung verdaut. Unverdauliche Reste gibt es nur am Zellafter ab.", "Zwei pulsierende Bläschen pumpen Wasser aus der Zelle.")


def text(kopf, absaetze):
    return '<div class="gl-zeilen"><h3>%s</h3>%s</div>' % (kopf, "".join("<p>%s</p>" % a for a in absaetze))


FOLIEN = [
    titel(R.PHASE, "Einzeller", "Winzig und trotzdem lebendig", R.FOTOS.figur("pantoffeltier", "Ein Pantoffeltierchen unter dem Mikroskop", "Pantoffeltierchen.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Was weißt du noch?", auftrag(1, "<b>Nenne</b> zwei Teile der Euglena, die im Schema M2 gefehlt haben.", "●○○ D") + '<p class="pr-hilfe"><b>Satzbaustein:</b> In M2 fehlten zum Beispiel …</p>' + R.VORLESEN + R.kurz("Zum Beispiel: die <b>Geißel</b> und der <b>Augenfleck</b>. Auch das <b>pulsierende Bläschen</b> fehlte.", "Vorschlag zeigen")),

    folie("Impuls", kopfzeile("Impuls", 0, "alle"), "Schau genau hin", R.zwei('<div class="ze-foto"><img src="buch-amoebe-foto.webp" width="1000" height="722" alt="Mikroskopbild: ein durchsichtiges Lebewesen ohne feste Form, mit mehreren Ausstülpungen"></div>', auftrag(1, "<b>Beschreibe</b>, was du siehst.", "●○○ D") + '<p style="font-size:24px">Mikroskopbild eines Lebewesens aus einem Tümpel</p><p class="pr-nachweis ge-fest">Foto: Schulbuch Die Zelle, S. 46, Abb. 01</p>', "690px minmax(0,1fr)"), "ge-dicht pr-dunkel"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was muss dieses Lebewesen können?", "Welche Frage stellt sich euch?"]),

    folie("Dein Auftrag", kopfzeile("Erarbeitung, Auftrag", 1, "alle"), "Dein Auftrag", '<p style="margin:0 0 20px;font-size:24px">Du vergleichst den Menschen mit zwei Einzellern. So findest du heraus, wie eine einzige Zelle alles schafft, was bei uns Organe tun.</p><div class="ei-weg">' +
          "".join('<p class="pr-schritt" data-s="%d"><b>Schritt %d · %s</b>%s</p>' % (i + 1, i + 1, a, b) for i, (a, b) in enumerate((("Zuordnen", "So siehst du, welcher Teil der Zelle welche Aufgabe übernimmt."), ("Vernetzen", "So erkennst du, welche Bauebenen ein Einzeller hat und welche nicht."), ("Erklären", "So beantwortest du die Frage der Stunde mit eigenen Worten."), ("Sichern", "So hast du das Wichtigste für die nächste Stunde im Heft.")))) + '</div>', "ge-dicht", "data-aufbau data-einfach"),

    folie("Lesen", kopfzeile("Erarbeitung, Lesen", 4, "allein"), "M1 Amöbe, M2 Pantoffeltierchen", auftrag("L", "<b>Lies</b> M1 und M2. <b>Markiere</b> in jedem Absatz 1 bis 2 Schlüsselwörter.", "●○○ D") + R.zwei(text("M1", M1), text("M2", M2), "repeat(2,minmax(0,1fr))") + '<p class="pr-tipp">M1 und M2: eigene Texte nach dem Schulbuch Die Zelle, S. 46 und 47. Du darfst dir die Texte vorlesen lassen.</p>', "ge-dicht"),

    folie("Abbildungen", kopfzeile("Erarbeitung, Abbildungen", 1, "allein"), "Abbildungen zu M1 und M2", auftrag("L", "<b>Nutze</b> die Abbildungen für A1.", "●○○ D") + R.zwei('<div class="ei-bild"><img src="buch-amoebe-schema.webp" width="680" height="540" alt="Schema der Amöbe mit Namen: Nahrungsbläschen, Zellkern, Scheinfüßchen, pulsierendes Bläschen, Nahrung, Zellplasma"></div><p class="pr-nachweis ge-fest">M1 Amöbe. Schulbuch Die Zelle, S. 47, Abb. 02 A</p>',
          '<div class="ei-bild"><img src="buch-pantoffeltierchen-schema.webp" width="660" height="760" alt="Schema des Pantoffeltierchens mit Namen: Nahrungsbläschen, Zellmund, Mundfeld, Eiweißnadel, pulsierendes Bläschen, Zellplasma, Zellkern, Wimpern"></div><p class="pr-nachweis ge-fest">M2 Pantoffeltierchen. Schulbuch Die Zelle, S. 47, Abb. 03 B</p>', "minmax(0,1.3fr) minmax(0,1fr)"), "ge-dicht"),

    folie("Aufgaben", kopfzeile("Erarbeitung, Aufgaben", 14, "allein, dann zu zweit"), "Aufgaben", R.zwei(auftrag("A1", "<b>Ergänze</b> die Tabelle für die Amöbe und das Pantoffeltierchen. Nutze M1, M2 und die Abbildungen.", "●●○ E–F") + auftrag("A2", "<b>Ordne</b> zu, welche Bauebenen es beim Menschen und bei den Einzellern gibt. Kreuze an.", "●○○ E") + auftrag("A3", "<b>Erkläre</b>, wie ein Einzeller mit nur 1 Zelle alles schafft, was beim Menschen Organe tun. Nenne zwei Beispiele aus A1.", "●●○ E–F") + auftrag("A4", "<b>Ergänze</b> den Merksatz.", "●○○ E") + auftrag("Z", "<b>Beurteile</b> die Aussage: „Ein Einzeller ist einfacher gebaut als ein Mensch.“", "●●● F"),
          '<p class="pr-hilfe" style="margin-top:0"><b>Wortspeicher:</b> Schein-füß-chen · Wim-pern · Zell-mund · Zell-af-ter · Nah-rungs-bläs-chen · pul-sie-ren-des Bläs-chen · Zell-mem-bran</p><p class="pr-hilfe"><b>Satzbausteine A3</b><br>Beim Menschen übernimmt …<br>Bei der Amöbe übernimmt …<br>Das Pantoffeltierchen nutzt dafür …<br>Eine Zelle kann das, weil …</p>', "minmax(0,1fr) 430px"), "ge-dicht"),

    folie("Kontrolle A1", kopfzeile("Sicherung, Kontrolle A1", 3, "alle"), "Wer erledigt was?", auftrag("K1", "<b>Prüfe</b> deine Tabelle. Eine Person <b>nennt</b> eine Antwort, die Klasse <b>korrigiert</b>. Tippe ein Feld an, um die Antwort zu zeigen.", "●○○ E") + '<div data-aufdeck class="ub-voll"><table class="pr-tab ei-tab"><thead><tr><th>Aufgabe</th><th>Mensch</th><th class="ei-kopf">Amöbe%s</th><th class="ei-kopf">Pantoffeltierchen%s</th></tr></thead><tbody>' % (R.FOTOS.img("amoebe", "Amöbe"), R.FOTOS.img("pantoffeltier-quer", "Pantoffeltierchen")) +
          "".join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>' % (a, m, R.deck(x), R.deck(y)) for a, m, x, y in KONTROLLE) + '</tbody></table><div class="ub-knoepfe"><button type="button" class="knopf ub-alle">Lösung zeigen</button><button type="button" class="knopf ub-neu">Verdecken</button></div></div>' + R.nachweis("amoebe", "pantoffeltier-quer"), "ge-dicht"),

    folie("Kontrolle A2", kopfzeile("Sicherung, Kontrolle A2", 2, "alle"), "Welche Bauebenen gibt es?", auftrag("K2", "<b>Entscheide</b> für jede Bauebene: Gibt es sie?", "●○○ E") + R.janein(("Bauebene", "Mensch", "Einzeller"), EBENEN) + '<p class="pr-hilfe">Ein Einzeller ist ein ganzer Organismus. Er besteht aber nur aus 1 Zelle.</p>', "ge-dicht"),

    folie("Tafelbild", kopfzeile("Sicherung, Tafelbild", 3, "alle, eine Person am Board"), "Vielzeller und Einzeller vergleichen", auftrag("S1", "<b>Ergänze</b> am Board mit dem Stift (Taste P) die Spalte der Einzeller. Die Klasse <b>prüft</b> jede Eintragung.", "●●○ E") + '<div data-aufdeck class="ub-voll"><table class="pr-tab ei-tab"><thead><tr><th style="width:20%"></th><th>Vielzeller (Mensch)</th><th style="width:44%">Einzeller</th></tr></thead><tbody>' +
          "".join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % (a, b, R.deck(c).replace('class="ub-deck"', 'class="ub-deck" style="min-height:84px"')) for a, b, c in TAFEL) + '</tbody></table><div class="ub-knoepfe"><button type="button" class="knopf ub-alle">Vorschlag zeigen</button><button type="button" class="knopf ub-neu">Verdecken</button></div></div>', "ge-dicht"),

    R.merksatz(3, "alle, eine Person am Board", "Beim Menschen übernehmen {Organe} die Aufgaben des Lebens. Ein Einzeller besteht aus nur {1} Zelle. Seine Aufgaben übernehmen besondere {Zellbestandteile}, zum Beispiel das {Nahrungsbläschen}.", ("Nahrungsbläschen", "1", "Organe", "Zellbestandteile"), titel_="Unser Merksatz", vorn=R.FRAGE, aufgabe="<b>Ergänze</b> den Merksatz. Ziehe die Wörter in die Felder oder tippe sie an.", niveau="●○○ E").replace('<span class="pr-nr">1</span>', '<span class="pr-nr">S2</span>'),

    folie("Beurteilen", kopfzeile("Transfer, Beurteilen", 3, "zu zweit, dann am Board"), "Einfacher gebaut?", auftrag("Z", "<b>Beurteile</b> die Aussage: „Ein Einzeller ist einfacher gebaut als ein Mensch.“ Eine Person <b>schreibt</b> das Ergebnis am Board ins Feld.", "●●● F") + R.schreib("Urteil der Klasse", "Urteil der Klasse hier eintippen", 120) + R.kurz("<b>Satzbausteine:</b> Der Einzeller hat weniger … · Er muss aber alles in … Zelle leisten. · Deshalb …", "Hilfe zeigen") +
          R.prueft(("Es nennt, was ein Einzeller nicht hat (Gewebe, Organe).", "Es nennt, was die Zelle selbst leisten muss (z. B. verdauen).", "Es gibt ein klares Urteil, zum Beispiel „teils, teils“.", "Es nennt ein Beispiel aus A1."), "Prüft das Urteil"), "ge-dicht"),

    R.ich_kann(2, ("Ich kann <b>erklären</b>, wie ein Einzeller mit 1 Zelle alle Lebensvorgänge schafft.",)),
]

R.zeige("einzeller-vernetzung", "Einzeller (Bio 7)", "Präsentation Biologie Klasse 7: Wie Amöbe und Pantoffeltierchen mit einer einzigen Zelle leben.", FOLIEN, STIL)
