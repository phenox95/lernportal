#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 7, Risikoräume, Urlaub auf dem Vulkan (Tourismus am Ätna). Schreibt ../index.html
Fotos dieser Stunde: tools/geo-aeltere-bilder/fotos.py. Die alten Dateien in ../bilder/ nutzt noch die Lehrkraft-Ansicht."""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import Bilder, auftrag, e, folie, fragenfeld, kopfzeile, selbst, titel  # noqa: E402

F = Bilder("bilder", os.path.join(HIER, "bilder.json"))
STIL = """
.to-karte .ub-treffer { height: 480px; }
.to-karte .ub-treffer img { height: 480px; object-fit: cover; }
.to-schritt { font-size: 25px !important; }
.to-schritt small { display: block; font-size: 19px; color: var(--color-muted); }
.to-bild img { display: block; width: 100%; height: auto; }
.to-gruppen { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 16px; }
.to-gruppen img { display: block; width: 100%; height: 178px; object-fit: cover; }
.to-gruppen p { margin: 8px 0 0; font-size: 23px; line-height: 1.3; }
.to-spalten { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 36px; }
.to-spalten h3 { margin: 0 0 8px; font-size: 27px; }
.to-spalten .ub-punkte { min-height: 250px; }
.to-schafe { display: grid; grid-template-columns: repeat(3, 1fr); grid-gap: 10px; width: 720px; }
.to-schafe .ub-zahl { position: relative; display: block; width: 100%; }
.to-schafe img { display: block; width: 100%; height: 158px; object-fit: cover; }
.to-schafe .to-nr { position: absolute; left: 0; top: 0; width: 36px; height: 36px; background: #fff; color: var(--color-ink); font-size: 22px; font-weight: 700; line-height: 36px; text-align: center; }
.to-schafe .ub-anz { position: absolute; right: 6px; bottom: 6px; min-width: 44px; height: 44px; box-sizing: border-box; padding: 0 8px; border-radius: 22px; background: var(--color-accent); color: #fff; font-size: 26px; font-weight: 700; line-height: 44px; text-align: center; }
.to-schafe .ub-anz:empty { display: none; }
.to-nw { font-size: 12px !important; line-height: 1.3 !important; }
html.lp-lesen-schmal .pr-folie .to-schafe { width: auto; }
html.lp-lesen-schmal .pr-folie .to-schafe img { height: 96px; }
html.lp-lesen-schmal .pr-folie .to-spalten { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .to-spalten .ub-punkte { min-height: 60px; }
"""

CHANCEN = ["Hunderttausende Besucher, Einnahmen", "Arbeitsplätze in Hotels, Gaststätten, Reisebüros", "Orte rund um den Vulkan verdienen mit", "weniger Abhängigkeit von Landwirtschaft", "Angebote im Sommer und im Winter"]
RISIKEN = ["Ausbrüche, Explosionen, heiße Lava", "Ausbrüche werden stärker", "Wanderunfälle, Stürze", "giftige Gase", "Kälte und Wetter in der Höhe", "Hilfe kann zu spät kommen (2008)"]
SCHAFE = ("Ein Lamm schaut dich neugierig an.", "Ein dunkles Schaf mit weit offenen Augen.", "Ein Lamm schaut hinter einem Kasten hervor.", "Zwei Lämmer stehen neben einem umgefallenen Eimer.", "Ein Schaf mit Hörnern zeigt die Zähne.",
          "Ein schwarzes Schaf steht allein, die weißen stehen weit weg.", "Zwei Schafe lehnen die Köpfe aneinander.", "Eine ganze Herde schaut in die Kamera.", "Ein Lamm liegt müde im Gras.")


def foto(name, alt):
    return '<div class="to-bild">%s</div>' % F.img(name, alt)


def nachweis(*namen):
    return '<p class="pr-nachweis ge-fest">%s</p>' % " · ".join(dict.fromkeys((F if n in F.daten else R.FOTOS).nachweis(n) for n in namen))


def europa(lon, lat, r):
    x, y = R.lage("europa", lon, lat)
    return [x, round((y - 2.49) / .9502, 1), r]  # Karte in der Höhe auf das Format der Sizilienkarte beschnitten


def linie(name, alt=False):
    knopf = lambda k, t, p="": '<button type="button" class="knopf %s"%s>%s</button>' % (k, p, t)
    return ('<div data-linie="%s"%s><p class="ub-enden"><span>Risiko</span><span>Chance</span></p><div class="ub-linie" role="button" tabindex="0" aria-label="Positionslinie von Risiko bis Chance"></div><div class="ub-knoepfe">' % (name, ' data-alt="spontan"' if alt else "")
            + (knopf("ub-alt", "Anfang ein/aus", ' aria-pressed="true"') if alt else "") + knopf("ub-rueck", "Rückgängig") + knopf("ub-neu", "Kreuze löschen") + '<span class="ub-wieviel"></span></div></div>')


ITALIEN = [europa(*q) for q in ((16, 40.7, 2.8), (8.6, 45.2, 2.6), (11.2, 45.4, 3), (11.5, 43.2, 2.6), (13.6, 42, 2.6), (16.4, 39, 1.9), (14.1, 37.6, 2.8), (9.1, 40.1, 2.2), (12.7, 43, 2.6), (14.8, 41.2, 2.4), (11.5, 46.4, 1.7), (18, 40.3, 1.2))]
MEER = [europa(*q) for q in ((18.5, 36.2, 5), (5.5, 40, 4.6), (12, 39.6, 3), (1, 38, 3.2), (25.5, 34.8, 3), (31.5, 34.8, 3.4), (13, 35.6, 2.8), (6, 38, 2.6), (19, 38.5, 1.8), (21.5, 35.4, 3.6), (28.5, 34.7, 3))]

FOLIEN = [
    titel(R.PHASE, "Urlaub auf dem Vulkan", "Tourismus am Ätna", F.figur("krater", "Ein Krater am Hang des Ätna. Davor stehen Busse, viele Autos und Häuser.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein"), "Erinnerst du dich?",
          R.zwei('<p style="margin:0 0 6px;font-size:22px">Aussage aus der letzten Stunde:</p><p class="pr-gross" style="margin:0 0 18px"><b>„Am Ätna kann man keine Landwirtschaft betreiben. Die Lava zerstört alles.“</b></p>' +
                 auftrag(1, "<b>Erkläre</b>, warum die Aussage nicht ganz stimmt.", "●●○ E") + auftrag(2, "<b>Nenne</b> eine Chance und ein Risiko für die Landwirtschaft am Ätna.", "●○○ D") + '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>' +
                 R.kurz("<b>Chance:</b> Asche und Lava machen den Boden fruchtbar. Seit über 2 000 Jahren wird dort angebaut.<br><b>Risiko:</b> Ausbrüche können Felder und Häuser zerstören.", "Lösung zeigen"),
                 foto("katze", "Eine Katze gähnt mit weit offenem Maul.") + nachweis("katze"), "minmax(0,1fr) 330px"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 3, "alle"), "Zwei Fotos, ein Berg",
          '<div class="pr-halb"><div class="pr-schritt" data-s="1"><h3>Foto A</h3>' + foto("busse", "Viele Busse und Autos stehen auf einem Parkplatz am Ätna. Wolken hängen über dem Hang.") + '</div>'
          '<div class="pr-schritt" data-s="2"><h3>Foto B</h3>' + R.foto("aetna-haus", "Ein Haus steckt bis zum Dach in erstarrter Lava.", "max-height:360px;overflow:hidden") + '</div></div>'
          '<p class="pr-gross pr-schritt" data-s="3" style="margin:14px 0 0">Was fällt euch auf? Was überrascht euch?</p>' + nachweis("busse", "aetna-haus"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(4, ["Was fällt euch auf?", "Was passt für euch nicht zusammen?", "Was überrascht euch?", "Welche Frage stellt sich euch?"]),

    folie("Karte", kopfzeile("Erarbeitung", 3, "alle"), "Wo liegt der Ätna?",
          '<div class="to-karte">' + R.treffer([R.kartenbild("europa", "Reliefkarte von Europa mit Staatsgrenzen, ohne Namen"), R.kartenbild("sizilien", "Reliefkarte von Sizilien, ohne Namen")], [
              dict(f="<b>Lokalisiere</b> das Land, in dem der Ätna liegt. <span class=\"pr-niveau\">●○○ D–E</span>", n="Italien", z=ITALIEN, t="Land: Italien.", b=0),
              dict(f="<b>Lokalisiere</b> die Insel, auf der der Ätna liegt. <span class=\"pr-niveau\">●○○ D–E</span>", n="Sizilien", z=[europa(14.1, 37.6, 2.9)], t="Insel: Sizilien.", b=0),
              dict(f="<b>Lokalisiere</b> das Meer rund um die Insel. <span class=\"pr-niveau\">●○○ D–E</span>", n="Mittelmeer", z=MEER, t="Meer: Mittelmeer. Weiter zur Karte von Sizilien.", b=0),
              dict(f="<b>Lokalisiere</b> den Ätna auf der Insel. <b>Nenne</b> danach Land, Insel und Meer. <span class=\"pr-niveau\">●○○ D–E</span>", n="Ätna", z=[[75.5, 41.2, 5.6]], t="Genau: Der Ätna liegt in Italien, auf der Insel Sizilien, im Mittelmeer.", b=1)], weiter="Weiter", breit=709, dazu=R.nachweis(R.RELIEF)) + '</div>', "ge-dicht"),

    folie("Spontanurteil", kopfzeile("Erarbeitung, Spontanurteil", 3, "alle"), "Urlaub auf dem Vulkan?", R.FRAGE +
          R.zwei(auftrag(1, "<b>Beurteile</b> spontan: Würdet ihr hier Urlaub machen? Setzt ein Kreuz.", "●●○ E") + linie("spontan"),
                 R.foto("aetna-catania", "Blick über die Dächer von Catania am Abend. Im Hintergrund steht der Ätna.") + '<p style="margin:6px 0 0;font-size:19px">Der Ätna über einer Stadt in Sizilien</p>' + nachweis("aetna-catania"), "minmax(0,1fr) 470px")),

    folie("Partnerpuzzle", kopfzeile("Erarbeitung", 4, "alle"), "Partnerpuzzle", R.FRAGE +
          R.zwei('<div data-haken="eins">' + "".join('<button type="button" class="ub-haken to-schritt"><small>%d · %s</small>%s <span class="pr-niveau">%s</span></button>' % (i + 1, w, t, n) for i, (w, t, n) in enumerate((
              ("Allein", "<b>Entnimm</b> deinem Material 3–4 Stichpunkte.", "●○○ D–E"), ("Vierergruppe", "<b>Erkläre</b> deine Stichpunkte. <b>Ergänze</b> die andere Spalte.", "●●○ E"),
              ("Urteil", "<b>Beurteile</b> den Tourismus am Ätna. Kreuz auf der Linie und Begründung.", "●●● F")))) + '</div>',
                 '<div class="to-gruppen"><div>' + F.img("schnee", "Straße durch schwarze Lava, dahinter der verschneite Ätna") + '<p><b>Gruppe A</b><br>Chancen: M1–M4</p></div><div>' + F.img("schild", "Warnschild am Ätna mit Ausrufezeichen: cenere vulcanica, Vulkanasche") + '<p><b>Gruppe B</b><br>Risiken: M4–M7</p></div></div>' + nachweis("schnee", "schild") +
                 '<p class="pr-hilfe" style="margin-top:12px">Arbeitsblatt in drei Niveaus: ●○○ · ●●○ · ●●●. Nimm das Blatt, das zu dir passt.</p>', "minmax(0,1fr) 500px"), "ge-dicht"),

    folie("Einzelphase", kopfzeile("Erarbeitung", 12, "allein"), "Allein am Material",
          R.zwei(auftrag(1, "<b>Entnimm</b> deinem Material 3–4 Stichpunkte.", "●○○ D–E") + '<p style="margin:0 0 16px;font-size:24px;line-height:1.4"><b>Gruppe A:</b> Chancen (M1–M4)<br><b>Gruppe B:</b> Risiken (M4–M7)</p>'
                 '<p class="pr-hilfe"><b>Tipp:</b> Markiere pro Absatz 1–2 Schlüsselwörter. Du darfst dir den Text vorlesen lassen.</p><p class="pr-hilfe"><b>Fertig?</b> Sprinteraufgabe 4: <b>Entwickle</b> zwei Regeln für Touristen am Ätna. <span class="pr-niveau">●●● F</span></p>',
                 foto("seilbahn", "Bergstation der Seilbahn am Ätna, ringsum schwarze Lava und Nebel") + '<p style="margin:6px 0 0;font-size:19px">Oben am Ätna: die Bergstation der Seilbahn</p>' + nachweis("seilbahn"), "minmax(0,1fr) 520px"), "ge-dicht"),

    folie("Vierergruppe", kopfzeile("Erarbeitung", 12, "Vierergruppe"), "Erklärt euch eure Spalten",
          '<div data-haken="eins">' + "".join('<button type="button" class="ub-haken to-schritt">%s <span class="pr-niveau">%s</span></button>' % x for x in (
              ("Reihum: Jede Person <b>erklärt</b> ihre Stichpunkte.", "●●○ E"), ("<b>Ergänzt</b> die andere Spalte in eurer Tabelle.", "●○○ D"), ("<b>Vergleicht</b>: Welche zwei Punkte sind für euch am wichtigsten?", "●●○ E"))) + '</div>'
          '<p class="pr-hilfe" style="margin-top:22px"><b>Satzbausteine:</b> In meinem Material steht, dass … · Das ist eine Chance, weil … · Das ist ein Risiko, weil …</p>'),

    folie("Sicherung", kopfzeile("Sicherung", 10, "alle"), "Die große Tabelle", R.FRAGE + '<div class="to-spalten" data-sammeln>' + "".join(
        '<div class="ub-spalte" data-tipps="%s"><h3>%s</h3><div class="ub-punkte"></div><p class="ub-eingabe"><input type="text" aria-label="Stichpunkt zu %s" placeholder="Stichpunkt eintippen"><button type="button" class="ub-plus" aria-label="%s hinzufügen">+</button></p><button type="button" class="knopf ub-tipp">Lösungsvorschlag</button></div>'
        % (R.daten(t), h, h, n) for h, n, t in (("Chancen", "Chance", CHANCEN), ("Risiken", "Risiko", RISIKEN))) + '</div><p class="pr-tipp">Bleibt ihr bei eurer ersten Meinung?</p>', "ge-dicht"),

    folie("Urteil", kopfzeile("Transfer, Urteil", 10, "alle"), "Chance oder Risiko?", R.FRAGE +
          auftrag(1, "<b>Beurteile</b> den Tourismus am Ätna. Setze dein Kreuz neu und <b>begründe</b> mit zwei Punkten aus der Tabelle.", "●●● F") + linie("urteil", True) +
          '<p class="pr-hilfe"><b>Satzbausteine:</b> Ich sehe den Tourismus eher als Chance / Risiko, weil … · Ein wichtiger Punkt ist … · Dagegen spricht, dass …</p>', "ge-dicht"),

    folie("Hefteintrag", kopfzeile("Sicherung", 5, "allein"), "Das schreibe ich ins Heft",
          auftrag(1, "<b>Beschreibe</b> in zwei bis drei Sätzen den Tourismus am Ätna.", "●●○ E") +
          '<div class="pr-hilfe" style="margin-top:20px;padding:22px 28px;font-size:29px;line-height:1.75">Der Tourismus am Ätna ist eine <b>Chance</b>, weil …<br>Er ist aber auch ein <b>Risiko</b>, weil …<br>Ich beurteile ihn eher als …, weil …</div>'),

    folie("Selbsteinschätzung", kopfzeile("Reflexion", 2, "allein"), "Ich kann …", '<p class="pr-tipp">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' + selbst((
        "Ich kann die Lage des Ätna auf der Karte <b>beschreiben</b>.", "Ich kann Chancen und Risiken des Tourismus am Ätna <b>nennen</b>.", "Ich kann <b>beurteilen</b>, ob der Tourismus am Ätna eher Chance oder Risiko ist."))),

    folie("Abschlussrunde", kopfzeile("Reflexion", 5, "alle"), "Welches Schaf bist du?", '<div data-zaehlen="zahl">' + R.zwei(
        '<div class="to-schafe ub-raster-3">' + "".join('<div><button type="button" class="ub-zahl" aria-label="Bild %d wählen">%s<span class="to-nr">%d</span><span class="ub-anz"></span></button></div>' % (i + 1, R.FOTOS.img("schaf-%d" % (i + 1), t), i + 1) for i, t in enumerate(SCHAFE)) + '</div>',
        auftrag(1, "<b>Ordne</b> dich einem Bild zu und <b>begründe</b> deine Entscheidung.", "●○○ D") + auftrag(2, "<b>Wähle</b> einen Satzanfang und beende ihn.", "●○○ D") + '<p class="pr-hilfe">Heute habe ich gelernt, dass …<br>Schwer war für mich …<br>Ich frage mich noch …</p>'
        '<div class="ub-knoepfe"><button type="button" class="knopf ub-rueck">Rückgängig</button><button type="button" class="knopf ub-neu">Zähler leeren</button></div>' +
        '<p class="pr-nachweis ge-fest to-nw">%s</p>' % ("Fotos (Ausschnitte, CC BY 2.0, Flickr): " + ", ".join('%d <a href="%s" rel="noopener">%s</a>' % (i, R.FOTOS.daten["schaf-%d" % i]["seite"], e(R.FOTOS.daten["schaf-%d" % i]["urheber"])) for i in range(1, 10))), "720px minmax(0,1fr)") + '</div>', "ge-dicht"),
]

R.zeige("aetna-tourismus", "Urlaub auf dem Vulkan: Tourismus am Ätna (Geo 7)", "Präsentation Geografie Klasse 7: Den Ätna auf der Karte finden, Chancen und Risiken des Tourismus sammeln und beurteilen.", FOLIEN, STIL, direkt=True)
