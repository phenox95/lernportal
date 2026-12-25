#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Umwelt-AG, Vorschlag Escape Climate Change (Klasse 9/10). Schreibt ../index.html
Fotos: tools/geo-aeltere-bilder/fotos.py. Weltkarte: tools/weltkarte-relief.py"""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 5, "tools"))
from praes_garden import Bilder, folie, fragenfeld, kopfzeile, seite, titel  # noqa: E402
from praes_uebung import DICHT, SATZ, silben, zwei  # noqa: E402

F = Bilder("bilder", os.path.join(HIER, "bilder.json"))
WELT = "../../../../assets/garden/bilder/weltkarte-relief.jpg"
STIL = "<style>\n" + DICHT + SATZ + """
.ec-drei { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 22px; }
.ec-drei > div { padding: 18px 22px; background: var(--color-paper-2); }
.ec-drei h3, .ec-liste h3 { margin: 0 0 6px; font-size: 28px; }
.ec-drei p { margin: 0; font-size: 23px; line-height: 1.38; }
.ec-drei .zahl { font: 700 58px/1.15 Andika, sans-serif; color: var(--color-accent); }
.ec-drei .weg { font-size: 21px; font-weight: 700; color: var(--color-accent); }
.ec-satz { margin: 24px 0 0; font-size: 26px; line-height: 1.4; }
.ec-foto img { display: block; width: 100%; height: auto; }
.ec-stufen { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 14px 18px; margin: 0; padding: 0; list-style: none; }
.ec-stufen li { margin: 0; padding: 0; background: var(--color-paper-2); }
.ec-stufen img { display: block; width: 100%; height: 104px; object-fit: cover; }
.ec-stufen .ohne { display: block; height: 104px; padding: 12px 18px; box-sizing: border-box; background: var(--color-tinte); color: var(--color-tinte-kopf); }
.ec-stufen .ohne b { display: block; font: 700 34px/1.2 Andika, sans-serif; }
.ec-stufen .ohne span { font-size: 21px; }
.ec-stufen div { padding: 8px 16px 12px; }
.ec-stufen h3 { margin: 0; font-size: 24px; }
.ec-stufen p { margin: 2px 0 0; font-size: 20px; line-height: 1.32; }
.ec-stufen small { font-size: 18px; font-weight: 700; color: var(--color-accent); }
.ec-liste ul { margin: 0; padding: 0 0 0 26px; }
.ec-liste li { margin: 0 0 10px; font-size: 25px; line-height: 1.35; }
.ec-material { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 14px; margin: 0 0 16px; }
.ec-material img { display: block; width: 100%; height: 190px; object-fit: cover; }
.ec-dateien { margin: 0; font-size: 24px; line-height: 1.35; }
.ec-dateien b { display: block; font: 700 64px/1.1 Andika, sans-serif; color: var(--color-accent); }
html.lp-lesen-schmal .pr-folie .ec-drei, html.lp-lesen-schmal .pr-folie .ec-stufen { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .ec-stufen img { height: 104px !important; }
html.lp-lesen-schmal .pr-folie .ec-material img { height: 130px !important; }
html.lp-lesen-schmal .pr-folie .ec-material { grid-template-columns: 1fr 1fr !important; }
</style>
"""


def drei(*felder):
    return '<div class="ec-drei">%s</div>' % "".join('<div><p class="%s">%s</p><h3>%s</h3><p>%s</p></div>' % f for f in felder)


def stufe(nr, name, text, bild="", ohne=""):
    return '<li>%s<div><small>Level %d</small><h3>%s</h3><p>%s</p></div></li>' % (bild or '<span class="ohne">%s</span>' % ohne, nr, name, text)


def liste(kopf, *punkte):
    return '<div class="ec-liste"><h3>%s</h3><ul>%s</ul></div>' % (kopf, "".join("<li>%s</li>" % p for p in punkte))


def nachweis(*namen, davor=""):
    return '<p class="pr-nachweis ge-fest">%s%s</p>' % (davor, " · ".join(F.nachweis(n) for n in namen))


FOLIEN = [
    titel("Umwelt-AG, ein Vorschlag", "Escape Climate Change", "Ein Klima-Escape-Spiel zum Selberbauen. Wollen wir das machen?", F.figur("schloss", "Vorhängeschloss mit vier Zahlenrädern", "", "pr-titel-foto")),

    folie("Das Spiel", kopfzeile("Das Spiel", None, "alle"), "Eine Box, ein Tresor, 60 Minuten", drei(
        ("zahl", "60 Min.", "Spielzeit", "ab dem Öffnen des ersten Schlosses"), ("zahl", "10–30", "Personen", "empfohlen sind 15 bis 20"), ("zahl", "5 Teams", "Teamarbeit", "zeitweise arbeitet die Gruppe in 5 Teams"))
          + '<p class="ec-satz"><b>Kein Wettkampf:</b> Alle Teams arbeiten zusammen und lösen gemeinsam einen Geheimcode.</p>'),

    folie("Der Anfang", kopfzeile("Das Spiel", None, "alle"), "Ein Brief aus der Zukunft liegt auf der Box", zwei(
        '<div class="ec-foto">%s</div>' % F.img("brief", "Rückseite eines alten, vergilbten Briefumschlags"),
        '<p class="ec-satz" style="margin-top:0">Die Gruppe knackt gemeinsam einen Geheimcode und öffnet den Tresor.</p><p class="ec-satz">Im Tresor liegen Projektkärtchen mit Unterrichtsmodulen zum Klimaschutz. Die Klasse wählt eines aus und setzt es um.</p>',
        "minmax(0,1fr) 480px") + nachweis("brief"), "pr-dunkel ge-dicht"),

    folie("Sechs Stufen", kopfzeile("Das Spiel", None, "alle"), "Sechs Stufen bis zum Tresor", '<ol class="ec-stufen">' + "".join([
        stufe(0, "Start", "Treibhausgase pro Kopf auf der Weltkarte ordnen", '<img src="%s" alt="Weltkarte mit Relief" width="1024" height="512">' % WELT),
        stufe(1, "Treibhausgase", "Puzzleteile lösen, mit Infoheftchen pro Team", ohne="<b>CO₂ · CH₄ · N₂O</b><span>wichtige Treibhausgase</span>"),
        stufe(2, "Klimabilanzen", "CO₂ von Personen berechnen, Länder mit Faden verbinden", ohne="<b>? t CO₂</b><span>pro Person und Jahr</span>"),
        stufe(3, "Folgen", "Zeitungsartikel aus dem Jahr 2100 lesen und zuordnen", ohne="<b>2100</b><span>Nachrichten aus der Zukunft</span>"),
        stufe(4, "Alternativen", "Holzklötze ordnen, sinnvolle Handlungsalternativen wählen", F.img("holz", "Bunte Holzklötze in einer runden Dose")),
        stufe(5, "Finale", "Tresor öffnen und ein Projekt aussuchen", F.img("tresor", "Alte Tresortür mit Drehschloss"))]) + '</ol>' + nachweis("holz", "tresor", davor="Karte: eigene Karte, Höhen Mapzen (SRTM, GMTED2010, ETOPO1), Küsten Natural Earth · "), "ge-dicht"),

    folie("Themen", kopfzeile("Das Spiel", None, "alle"), "Fachlich ist viel drin", zwei(
        liste("Themen", "Treibhauseffekt und CO₂-Äquivalente", "Klimagerechtigkeit: Wer verursacht, wer leidet?", "Folgen des Klimawandels", "Handlungsalternativen"),
        liste("Fächer", "Geografie (Schwerpunkt)", "Physik und Chemie", "Englisch, Deutsch, Kunst", "Mathe: Rechnen mit Emissionen"), "1fr 1fr")),

    folie("Material", kopfzeile("Bauen", None, "alle"), "Was wir zum Bauen brauchen",
          '<div class="ec-material">' + F.img("kisten", "Gestapelte Umzugskartons in einem Zimmer") + F.img("schloss", "Vorhängeschloss mit vier Zahlenrädern") + F.img("tresor", "Alte Tresortür mit Drehschloss") + F.img("holz", "Bunte Holzklötze in einer runden Dose") + '</div>' + zwei(
        '<div class="ec-liste"><ul>' + "".join("<li>%s</li>" % t for t in ("4 Kartons in verschiedenen Größen", "Kette (3 m) und Vorhängeschloss", "Tresor mit vierstelligem Zahlenschloss", "30 Holzklötze, 30 Saugnäpfe, 5 Papiertüten", "Umschläge, Fäden, Whiteboard-Stifte", "Drucker für A1 bis A7")) + '</ul></div>',
        '<p class="ec-dateien"><b>45</b> Dateien, kostenlos zum Download: 44 PDFs und eine Übersichtstabelle</p><p class="pr-tipp">Die Bauanleitung empfiehlt: Das Spiel baut nicht die Gruppe, die es später spielt. Gedacht ist es für Jugendliche ab 14 Jahren.</p>', "minmax(0,1fr) 500px")
          + nachweis("kisten", "schloss", "tresor", "holz"), "ge-dicht"),

    folie("Drei Wege", kopfzeile("Unsere AG", None, "alle"), "Drei Wege für die AG", drei(
        ("weg", "Weg A", "Selbst spielen", "Wir spielen das fertige Spiel. Dafür müsste es jemand anderes bauen, sonst kennen wir schon die Lösungen."),
        ("weg", "Weg B", "Bauen und weitergeben", "Wir bauen die Box und leiten andere Klassen an. Die Älteren aus der AG übernehmen die Spielleitung."),
        ("weg", "Weg C", "Eigene Version", "Wir nehmen die Idee und erfinden ein eigenes Escape-Spiel, zum Beispiel über unser Schulgelände."))
          + '<p class="pr-tipp" style="margin-top:22px">Das sind nur Ideen zum Diskutieren. Es ist noch nichts entschieden.</p>'),

    fragenfeld(10, ["Was findet ihr spannend, was eher nicht?", "Für wen sollten wir es bauen oder spielen?", "Was würdet ihr anders machen?", "Wer hätte Lust mitzubauen?"]).replace("Welche Fragen stellen sich euch?", "Was meint ihr?").replace("<span>Fragen</span>", "<span>Gespräch</span>").replace("Frage eintippen", "Idee eintippen").replace("Tippe eine Frage an. Sie wird eure Frage für heute.", "Tippt eure Ideen ein. So sehen alle, was schon da ist."),

    folie("Quelle", kopfzeile("Quelle", None, "alle"), "Woher das Material kommt", '<div class="ec-liste"><ul><li>Download-Seite: escape-climate-change.de (Bereich ECC DIY)</li><li>Herausgeber: ECOMOVE International e.V. und GEO°BOUND UG, © 2020</li><li>Die Seite nennt keine Lizenz. Vor einem Einsatz außerhalb der AG fragen wir nach.</li><li>Weitere Varianten: ECC Remote, Level Extensions, ECC Kleingruppen</li></ul></div>'
          '<p class="ec-satz"><a href="https://www.escape-climate-change.de/download-diy-dateiliste.html" rel="noopener">escape-climate-change.de: Download ECC DIY</a></p>'),
]

seite("geografie/klasse-9/klimawandel/escape-climate-change", "Escape Climate Change: Vorschlag für die Umwelt-AG", "Präsentation Umwelt-AG, Klasse 9/10: ein Klima-Escape-Spiel zum Selberbauen, mit Ablauf, Material und drei Wegen für die AG.", [silben(f) for f in FOLIEN], "praes-ag-escape-climate-change", fach="geo", stil=STIL, ueben=True, direkt=True, spiel=False, zurueck="../../../", zurueck_text="Zu Geografie")
