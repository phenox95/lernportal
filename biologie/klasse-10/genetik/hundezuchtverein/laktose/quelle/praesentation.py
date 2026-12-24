#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 10, Genetik, Hundezuchtverein Stunde 7 „Milch für alle?“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, fragenfeld, loesung, titel, folie  # noqa: E402

STIL = """
.la-schaetz .ub-wahl { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 18px; margin: 20px 0 16px; }
.la-schaetz .ub-wahl button { display: -webkit-flex; display: flex; -webkit-align-items: center; align-items: center; margin: 0; padding: 12px 22px; font-size: 28px; text-align: left; }
.la-schaetz .ub-wahl button b { width: 58px; font-size: 44px; line-height: 1.2; }
.la-schaetz .ub-stand { font-size: 26px; min-height: 36px; }
.la-land { margin: 0 0 14px; font-size: 24px; line-height: 1.3; }
.la-land b.z { font: 500 46px/1 var(--font-display, serif); color: var(--color-tinte-kopf); }
.la-land svg { display: block; width: 100%; height: auto; margin-top: 6px; }
.la-karte { position: relative; margin: 0 -24px 12px 0; }
.la-karte img { display: block; width: 100%; height: auto; }
.la-leg { display: -webkit-flex; display: flex; margin: 6px 0 0; padding: 0; list-style: none; font-size: 19px; }
.la-leg li { display: -webkit-flex; display: flex; -webkit-align-items: center; align-items: center; margin-right: 26px; white-space: nowrap; }
.la-leg i { width: 34px; height: 22px; margin-right: 8px; border: 1px solid var(--color-ink); }
.la-m p { margin: 0 0 7px; }
.la-m { font-size: 20px; line-height: 1.36; padding: 12px 18px; }
.la-reihe { display: grid; grid-template-columns: repeat(5, 1fr); grid-gap: 14px; }
.la-reihe .ub-ziel { display: block; min-height: 158px; padding: 36px 8px 8px; }
.la-reihe .ub-ziel > b { position: absolute; left: 12px; top: 2px; font: 500 30px var(--font-display, serif); color: var(--color-accent); }
.la-reihe .ub-karte { width: 100%; font-size: 19px; padding: 6px 10px; }
.la-ueb .ub-vorrat { display: grid; grid-template-columns: repeat(3, 1fr); grid-gap: 10px 14px; min-height: 142px; }
.la-ueb .ub-vorrat .ub-karte { margin: 0; font-size: 20px; }
.la-kette { display: grid; grid-template-columns: repeat(5, 1fr); grid-gap: 22px; margin: 0 0 18px; padding: 0; list-style: none; }
.la-kette li { position: relative; }
.pr-folie[data-einfach] .la-kette .pr-schritt { font-size: 22px; }
.la-kette div { min-height: 170px; padding: 14px 14px; box-sizing: border-box; background: var(--color-paper-2); font-size: 22px; line-height: 1.35; color: var(--color-ink); }
.la-kette li + li .pr-schritt::before { content: ""; position: absolute; left: -19px; top: 54px; border: 10px solid transparent; border-left: 15px solid var(--color-accent); border-right: 0; }
.la-tab td { vertical-align: middle; }
.la-tab td:first-child img { display: block; width: 104px; height: 62px; object-fit: cover; }
.la-tab .z { text-align: right; font: 500 30px/1 var(--font-display, serif); white-space: nowrap; }
.la-tab thead th { font-size: 20px; }
.la-b i { display: block; height: 14px; background: var(--color-accent); }
.la-b { width: 120px; }
"""
KARTE_ALT = ("Weltkarte der Laktoseintoleranz: selten (0 bis 15 Prozent) in Skandinavien, Großbritannien und Irland. 15 bis 30 Prozent im übrigen Europa, in Russland, Nordamerika und Australien. "
             "30 bis 60 Prozent in Spanien, Portugal, Italien und Griechenland. 60 bis 80 Prozent in Nordafrika, Arabien, Westasien, Südasien, Mexiko und im südlichen Afrika. "
             "80 bis 100 Prozent in Ost- und Südostasien, im übrigen Afrika, in Mittel- und Südamerika und in Grönland.")
FARBEN = (("#B0E0C8", "0–15 %"), ("#3A9E8A", "15–30 %"), ("#3474B0", "30–60 %"), ("#6260B2", "60–80 %"), ("#2F2460", "80–100 %"))


def punkte(voll):
    """100 Personen als Punkte, 25 je Reihe"""
    return ('<svg viewBox="0 0 500 82" role="img" aria-label="%d von 100 Punkten sind ausgefüllt">' % voll +
            "".join('<circle cx="%d" cy="%d" r="7.5" %s/>' % (10 + i % 25 * 20, 11 + i // 25 * 20, 'fill="#F2EFE2"' if i < voll else 'fill="none" stroke="#F2EFE2" stroke-width="1.6" opacity=".6"') for i in range(100)) + "</svg>")


def land(name, zahl, start, dauer):
    return ('<div class="la-land">Erwachsene in <b>%s</b>: von 100 vertragen Milch <b class="z"><span data-zaehler data-bis="%d" data-stellen="0" data-start="%d" data-dauer="%d">%d</span></b>%s</div>' % (name, zahl, start, dauer, zahl, punkte(zahl)))


def zeile(foto, alt, gruppe, leben, wert, breite):
    return '<tr><td>%s</td><td><b>%s</b></td><td>%s</td><td class="z">%s</td><td class="la-b"><i style="width:%d%%"></i></td></tr>' % (R.FOTOS.img(foto, alt) if foto else "", gruppe, leben, wert, breite)


KARTEN = (("3", "A · Träger überleben häufiger und bekommen mehr Kinder."), ("1", "B · Eine zufällige Mutation: Die Laktase bleibt an."), ("5", "C · Das Allel wird über viele Generationen häufiger."),
          ("2", "D · Bei Hunger ist Milch Nahrung. Träger bekommen keinen Durchfall."), ("4", "E · Die Kinder erben das Allel."))

FOLIEN = [
    titel(R.PHASE, "Milch für alle?", "Der Hundezuchtverein, Stunde 7", R.FOTOS.figur("milch", "Ein Glas Milch steht neben einem Stück Kuchen.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, auf den Zettel"), "Richtig oder falsch?",
          auftrag("→", "<b>Entscheide</b>, ob die Aussage richtig oder falsch ist. <b>Begründe</b> in einem Satz.", "●○○ E") +
          '<p class="pr-impuls" style="font-size:32px">„Ein rot-grün-blinder Junge hat das Allel für Rot-Grün-Sehschwäche von seinem Vater geerbt.“</p>'
          '<p class="pr-tipp">Schreibe auf deinen <b>Zettel</b>. Oben stehen Name und Datum. Tipp: Denk an X und Y.</p>' +
          loesung("<b>Falsch.</b> Der Vater gibt seinem Sohn das Y-Chromosom. Das X-Chromosom mit dem Allel kommt von der Mutter.", "Abgleich")),

    folie("Impuls 1", kopfzeile("Impuls", 1, "alle"), "Schätzt mit den Fingern",
          '<p class="pr-impuls" style="font-size:34px">Wie viele Erwachsene auf der Welt können Milch nicht gut verdauen?</p><div class="la-schaetz">' + R.wahl([
              ("<b>1</b>weniger als 1 von 10", False, "Nein, viel mehr. Weiter geht es mit einem Hund."), ("<b>2</b>etwa 1 von 4", False, "Nein, viel mehr. Weiter geht es mit einem Hund."),
              ("<b>3</b>etwa die Hälfte", False, "Nah dran, aber es sind noch mehr. Weiter geht es mit einem Hund."), ("<b>4</b>mehr als die Hälfte", True, "Etwa 2 von 3 Erwachsenen weltweit vertragen Milch schlecht.")]) + '</div>'
          '<p class="pr-tipp">Zeigt 1, 2, 3 oder 4 Finger. Danach wird die Antwort der Mehrheit angetippt.</p><p class="pr-nachweis ge-fest">Schätzung: Evershed u. a. (2022), Nature 608 (rund ein Drittel der Erwachsenen verträgt Milch). Das Schulbuch (S. 139) nennt 75 von 100.</p>', "pr-dunkel"),

    folie("Impuls 2", kopfzeile("Impuls", 1, "alle"), "Milch vertragen",
          R.zwei(R.FOTOS.img("hund-saeugt", "Eine Labradorhündin säugt ihre Welpen.").replace("<img", '<img style="display:block;width:100%;height:auto"') + R.nachweis("hund-saeugt"),
                 '<p class="pr-gross" style="margin-top:0;font-size:26px">Ein Welpe trinkt Milch von seiner Mutter. Viele <b>erwachsene Hunde</b> bekommen von Milch Durchfall.</p>' + land("Irland", 95, 600, 1600) + land("China", 5, 1600, 900), "500px minmax(0,1fr)") +
          '<p class="pr-impuls" style="margin:14px 0 0;font-size:28px">Murmelt 1 Minute mit eurem Nachbarn: Was überrascht euch?</p>' +
          R.nachweis("Werte gerundet nach Itan u. a. (2010), BMC Evolutionary Biology 10:36, CC BY 2.0; Misselwitz u. a. (2019), Gut 68"), "pr-dunkel ge-dicht", "data-film"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was ist hier der Normalfall?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 9, "zu zweit, dann allein"), "Wo vertragen Erwachsene Milch?",
          R.zwei('<div class="la-karte" style="margin:0"><img src="' + R.B + 'karte-laktose.webp" alt="' + KARTE_ALT + '" width="1800" height="703">'
                 '<p style="margin:10px 0 0;font-size:19px"><b>Laktoseintoleranz</b>: So viele Erwachsene vertragen Milch schlecht.</p><ul class="la-leg">' + "".join('<li><i style="background:%s"></i>%s</li>' % f for f in FARBEN) + '</ul></div>' +
                 R.nachweis("Schematisch, eigene Karte nach Schulbuch, S. 139, Material A. Umrisse und Relief: Natural Earth (gemeinfrei)"),
                 auftrag("P", "<b>Zeige</b> deinem Partner: A drei Regionen, in denen Laktoseintoleranz selten ist. B drei Regionen, in denen sie häufig ist.", "●○○ D") +
                 auftrag(1, "<b>Beschreibe</b> die Verteilung (Arbeitsblatt, Aufgabe 1).", "●○○ E") +
                 auftrag(2, "<b>Übertrage</b> die Werte aus M1 in ein Säulendiagramm (Arbeitsblatt, Aufgabe 2). 1 Kästchen = 10.", "●○○ E"), "800px minmax(0,1fr)") +
          '<p class="pr-tipp">Blitzlicht nach 2 Minuten: ein Satz pro Paar. Alle Antworten auf den <b>Zettel</b>, Aufgabennummer davor. Fertig? <b>Vergleiche</b> dein Diagramm mit deinem Nachbarn.</p>', "ge-dicht"),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 1, "allein"), "Erst vermuten",
          auftrag("V", "<b>Stelle</b> eine Vermutung <b>auf</b>: Warum vertragen gerade in Nordeuropa fast alle Erwachsenen Milch?", "●○○ E") +
          '<p class="pr-tipp">Schreibe einen Satz auf deinen Zettel. Nach dem Lesen prüfst du: Haken oder Kreuz dahinter.</p>'),

    folie("Erarbeitung 3", kopfzeile("Erarbeitung II", 10, "zu zweit, dann allein"), "Vorlese-Tandem",
          '<div class="ge-zwei" style="grid-template-columns:1fr 1fr;grid-gap:20px"><div class="ge-text la-m"><h3>M2 Laktase: an oder aus?</h3><p>Milchzucker heißt <b>Laktose</b>. Der Darm kann Laktose nur aufnehmen, wenn ein Enzym sie vorher spaltet. Das Enzym heißt <b>Laktase</b>.</p>'
          '<p>Alle Säugetiere bilden als Baby Laktase. Nach der Stillzeit schaltet der Körper die Laktase fast ganz ab. Das ist der Normalfall.</p><p>Vor mehr als 5000 Jahren entstand bei einem Menschen in Europa oder Westasien zufällig eine <b>Mutation</b>. Mit diesem neuen <b>Allel</b> bleibt die Laktase ein Leben lang an.</p></div>'
          '<div class="ge-text la-m"><h3>M3 Hunger, Milch und Kinder</h3><p>Schon vor 9000 Jahren nutzten Bauern in Europa Milch, lange bevor das neue Allel häufig war.</p><p>Bei Hunger und Krankheit war Milch wichtige Nahrung. Ohne Laktase bekam man davon Durchfall. Das kann bei Hunger tödlich sein.</p>'
          '<p>Menschen mit dem Allel überlebten häufiger und bekamen mehr Kinder. Die Kinder erbten das Allel. So wurde es immer häufiger.</p></div></div>'
          '<p class="pr-nachweis ge-fest" style="margin:4px 0 8px">Eigene Texte nach Evershed u. a. (2022), Nature 608; Misselwitz u. a. (2019), Gut 68. Mit Zeilennummern auf dem Arbeitsblatt.</p><div class="la-auf">' +
          auftrag("L", "A liest M2 vor, B liest M3 vor. <b>Markiert</b> pro Absatz höchstens zwei Schlüsselwörter. Danach <b>prüfst</b> du deine Vermutung.") +
          auftrag("3a", "<b>Übertrage</b> die Wirkungskette (Arbeitsblatt) auf den Zettel und <b>ergänze</b> sie.", "●○○ F") +
          auftrag("3b", "<b>Begründe</b> die Aussage aus dem Buch (S. 139, A1): „Genmutationen müssen sich nicht zwangsläufig negativ auf den Organismus auswirken.“", "●●○ G") + '</div>', "ge-dicht la-lesen"),

    folie("Tipps", kopfzeile("Tipps zu Aufgabe 3a", None, "bei Bedarf"), "Die Wirkungskette ergänzen",
          loesung("Lies M3, Absatz 2 und 3. Was passiert bei Hunger? Wer bekommt mehr Kinder?", "Tipp 1") +
          loesung("Wähle drei Bausteine und ordne sie. <b>Einer passt nicht.</b> Begründe, warum.<br>A Sie überleben häufiger und bekommen mehr Kinder. Die Kinder erben das Allel.<br>B Die Menschen gewöhnen sich an die Milch. Deshalb ändern sich ihre Gene.<br>"
                  "C Träger können als Erwachsene Milch ohne Durchfall verdauen.<br>D Bei Hunger und Krankheit ist Milch eine wichtige Nahrung.", "Tipp 2")),

    folie("Sicherung 1", kopfzeile("Sicherung", 3, "zu zweit, dann am Board"), "Die Wirkungskette ordnen",
          auftrag("→", "<b>Ordnet</b> die Karten in die richtige Reihenfolge. Schreibt die Buchstaben auf und haltet sie auf ein Zeichen hoch. Dann <b>ordnet</b> eine Person am Board.", "●○○ F") +
          '<div data-ablegen class="la-ueb"><div class="ub-vorrat">' + "".join(R.karte(t, n) for n, t in KARTEN) + '</div><div class="la-reihe">' + "".join(R.ziel(str(i), "Platz %d" % i, vorn="<b>%d</b>" % i) for i in range(1, 6)) + '</div>' + R.knoepfe() + '</div>' +
          R.kurz("Am Anfang steht die zufällige Mutation. Vererben kann nur, wer Kinder bekommt. Am Ende steht, was über viele Generationen passiert.", "Tipp"), "ge-dicht"),

    folie("Sicherung 2", kopfzeile("Sicherung", 2, "alle, auf den Zettel"), "Unser Merksatz", R.FRAGE +
          '<ol class="la-kette"><li><div>Zufällige Mutation: Laktase bleibt an</div></li>' + "".join('<li><div class="pr-schritt" data-s="%d">%s</div></li>' % (i + 1, t) for i, t in enumerate((
              "Vorteil nur dort, wo es Milch gibt (Hunger, Krankheit)", "Träger überleben häufiger, bekommen mehr Kinder", "Kinder erben das Allel", "Allel wird über viele Generationen häufiger"))) + '</ol>'
          '<div class="pr-schritt pr-merk" data-s="5"><b>Merksatz:</b> Mutationen entstehen zufällig. Ob eine Mutation schadet, nützt oder nichts bewirkt, hängt von der Umwelt ab. Ein nützliches Allel wird durch Vererbung über viele Generationen häufiger. Das nennt man natürliche Auslese (<b>Selektion</b>).</div>'
          '<div class="pr-schritt" data-s="6" style="margin-top:16px">' + auftrag("→", "<b>Übertrage</b> den Merksatz auf deinen Zettel.") + '</div>', "ge-dicht", "data-aufbau data-einfach"),

    folie("Daumen", kopfzeile("Sicherung", 2, "alle"), "Daumen hoch oder runter",
          '<p class="pr-tipp" style="margin:0 0 10px;font-size:22px">Daumen hoch heißt richtig, Daumen runter heißt falsch. Wer anders abstimmt als die Mehrheit, <b>begründet</b>. Dann wird angetippt.</p>' + R.aussagen([
              ("Laktoseintoleranz ist eine Krankheit.", False, ""), ("Die Mutation entstand, weil die Menschen viel Milch tranken.", False, ""), ("Ohne Milchtiere hätte das Allel keinen Vorteil gebracht.", True, "")])),

    folie("Transfer", kopfzeile("Transfer", 7, "allein, zu zweit, alle"), "Warum ist die Welt so verschieden?",
          '<table class="pr-tab la-tab"><thead><tr><th></th><th>Gruppe (Land)</th><th>Traditionelle Lebensweise</th><th colspan="2">Laktoseintoleranz von 100</th></tr></thead><tbody>' +
          zeile("kuh", "Rind auf einer Weide", "Iren und Finnen", "Rinder, seit Jahrtausenden viel Milch", "5–15", 10) + zeile("kamele", "Kamele in der Wüste", "Beduinen (Saudi-Arabien)", "Hirten mit Kamelen und Ziegen", "20", 20) +
          zeile("", "", "Beni Amer (Sudan)", "Hirten mit Rindern und Kamelen", "10", 10) + zeile("", "", "Yoruba (Nigeria)", "Ackerbau, kaum Milchtiere", "85", 85) + zeile("reis", "Reisfelder", "Han (China)", "Ackerbau mit Reis, kaum Milchtiere", "95", 95) + '</tbody></table>' +
          R.nachweis("kuh", "kamele", "reis", "M4, Werte gerundet nach Itan u. a. (2010), CC BY 2.0; Misselwitz u. a. (2019). Bei Beduinen und Beni Amer wirken andere Mutationen.") + '<div style="height:10px"></div>' +
          auftrag("4a", "<b>Stelle</b> eine Vermutung <b>auf</b>, die die unterschiedliche Verteilung erklären kann (Buch S. 139, A3).", "●●○ F") + auftrag("4b", "<b>Begründe</b> sie mit zwei Beispielen aus M4.", "●●○ G") +
          '<p class="pr-tipp" style="margin-top:0">3 Min. allein · 2 Min. zu zweit: einigt euch auf die beste Vermutung · 2 Min. alle: zwei Paare stellen vor. Schnell fertig? Arbeitsblatt Aufgabe 5 (●●● H).</p>', "ge-dicht"),

    folie("Vertiefung", kopfzeile("Vertiefung", 3, "zu zweit"), "Zwei Erklärungen für den Vorteil",
          '<div class="ge-zwei" style="grid-template-columns:1fr 1fr;margin-bottom:18px"><div class="ge-text" style="font-size:25px"><h3>Schulbuch, S. 139</h3><p>„Die Säuglinge, die diese Mutation besaßen, konnten nach dem Abstillen mit Kuhmilch ernährt werden.“</p></div>'
          '<div class="ge-text" style="font-size:25px"><h3>Forschung 2022 (M3)</h3><p>Erwachsene mit dem Allel konnten Milch bei Hunger und Krankheit nutzen, ohne Durchfall zu bekommen.</p></div></div>' +
          auftrag("Z", "<b>Vergleiche</b> die beiden Erklärungen. Was haben sie gemeinsam?", "●●● H") +
          loesung("Gemeinsam: Wer das Allel hat, kann Milch nutzen, überlebt häufiger und vererbt das Allel. Unterschied: Das Buch nennt Säuglinge nach dem Abstillen, die Forschung 2022 Erwachsene in Notzeiten.", "Abgleich") +
          R.nachweis("Links: Zitat aus dem Schulbuch, S. 139, Material A. Rechts: nach Evershed u. a. (2022), Nature 608.")),

    folie("Reflexion", kopfzeile("Reflexion", 3, "allein, auf den Zettel"), "Zurück zu unserer Frage", R.FRAGE +
          auftrag("E", "<b>Vervollständige</b> den Satz auf deinem Zettel:", "●●○ F") + '<p class="pr-impuls">Ob eine Mutation schadet oder nützt, hängt davon ab, …</p><p class="pr-tipp">Gib deinen Zettel ab.</p>'),
]

R.zeige("hundezuchtverein/laktose", "Milch für alle? (Bio 10)", "Präsentation Biologie Klasse 10: Laktoseintoleranz auf der Weltkarte, Mutation und Selektion, Wirkungskette zum Ordnen.", FOLIEN, STIL)
