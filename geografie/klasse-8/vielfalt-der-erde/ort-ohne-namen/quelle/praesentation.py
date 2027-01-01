#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 8, Vielfalt der Erde, Stunde 1 (Geo-Detektive). Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, loesung, titel  # noqa: E402

STIL = """.gd-vier { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 18px; }
.gd-fotos { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 14px; }
.gd-fotos > div { position: relative; }
.gd-fotos b { position: absolute; left: 0; top: 0; padding: 2px 16px; font: 700 32px/1.3 Andika, sans-serif; background: #ffd54a; color: #111; }
.gd-akte { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); grid-gap: 16px; -webkit-align-items: center; align-items: center; }
.gd-liste { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 8px; margin: 10px 0; }
.gd-liste .ub-ziel { display: -webkit-flex; display: flex; -webkit-align-items: center; align-items: center; min-height: 52px; padding: 4px 8px; font-size: 19px; }
.gd-liste .ub-ziel .ub-karte { margin: 0 0 0 8px; padding: 4px 12px; min-height: 42px; }
.gd-orte .ub-vorrat { min-height: 56px; }
.gd-orte .ub-vorrat .ub-karte { padding: 4px 10px; min-height: 44px; font-size: 19px; }
.gd-zonen td, .gd-zonen th { padding: 6px 8px; vertical-align: middle; }
.gd-zonen .ub-ziel { display: block; min-height: 48px; padding: 3px; }
.gd-zonen .ub-karte { min-height: 40px; padding: 3px 10px; margin: 1px; font-size: 17px; line-height: 1.2; text-align: left; }
.gd-farbe { display: inline-block; width: 18px; height: 18px; margin-right: 8px; vertical-align: -3px; }
html.lp-lesen-schmal .pr-folie .gd-vier.gd-vier { grid-template-columns: 1fr 1fr !important; }
html.lp-lesen-schmal .pr-folie .gd-akte.gd-akte { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .gd-liste.gd-liste { grid-template-columns: 1fr 1fr !important; }
html.lp-lesen-schmal .pr-folie .gd-zonen .ub-ziel.ub-ziel { min-width: 0 !important; }
"""
FOTO = {"a": "Trockene Landschaft aus Sand und Geröll. Hinten steht ein steiler Felsberg.", "b": "Ein riesiger Baum mit breiten Wurzeln steht in einem dichten grünen Wald.",
        "c": "Eine weite Fläche aus Eis und Schnee. Dahinter stehen weiße Berge.", "d": "Hügel mit trockenem Gras, Büschen und niedrigen Bäumen unter blauem Himmel."}
KLIMA = {"a": "tamanrasset", "b": "cayenne", "c": "spitzbergen", "d": "malaga"}
HOEHE = {"a": "1.362 m", "b": "9 m", "c": "28 m", "d": "7 m"}
# Nummern auf der Karte von Westen nach Osten, wie auf dem Arbeitsblatt
ORTE = (("newyork", "New York"), ("cayenne", "Cayenne"), ("malaga", "Málaga"), ("tamanrasset", "Tamanrasset"), ("spitzbergen", "Spitzbergen"), ("jakutsk", "Jakutsk"), ("perth", "Perth"), ("darwin", "Darwin"))
PUNKTE = [(str(i + 1),) + tuple(R.ORTE[o]["lage"][:2]) for i, (o, _) in enumerate(ORTE)]
NR = {k: str([o for o, _ in ORTE].index(v) + 1) for k, v in KLIMA.items()}
KONTINENTE = [("1", 48, -103), ("2", -12, -56), ("3", 50, 22), ("4", 5, 22), ("5", 48, 92), ("6", -25, 134)]
F = R.FOTOS
KARTE = "NASA, Blue Marble, gemeinfrei, Linien ergänzt"


def dia(k, **a):
    return R.klimadiagramm(KLIMA[k], "Klimadiagramm Akte %s" % k.upper(), **a)


def akte(k):
    return '<div class="gd-akte">%s<div>%s</div></div><p class="pr-tipp">Höhe des Ortes: %s über dem Meer</p>' % (R.foto("akte-" + k, FOTO[k]), dia(k, w=440, h=470 if k == "b" else 400, oben=100 if k == "b" else 50, schrift=19), HOEHE[k])


def spur(frage, antwort):
    return '<tr><td>%s</td><td>%s</td></tr>' % (frage, R.deck(antwort))


def zone(i, orte, klima):
    n, a, b, f = R.ZONEN[i]
    return '<tr><td><i class="gd-farbe" style="background:%s"></i><b>%s</b></td><td>%s</td><td>%s</td></tr>' % (f, n, R.ziel(orte, "Orte in der Zone " + n, viele=True), R.ziel(klima, "Klima in der Zone " + n, viele=True))


KL = {"p": "Winter sehr kalt, Sommer kühl", "g": "Sommer warm, Winter kühl bis kalt", "s": "Sommer heiß und trocken, Winter mild", "t": "im Tiefland das ganze Jahr warm"}

FOLIEN = [
    titel(R.PHASE, "Ort ohne Namen", "Ein Fall für Geo-Detektive", F.figur("titel-berge", "Rote Felsberge hinter trockenem Gras und Büschen.", "MacDonnell-Berge, Australien.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Was weißt du noch?", R.zwei(
        R.weltkarte(KONTINENTE, linien=False, schrift=34, alt="Weltkarte mit den Zahlen 1 bis 6 auf den Kontinenten", frei='<path d="M0 236H1000" stroke="#ffd54a" stroke-width="5"/><text x="12" y="224" font-weight="700" font-size="34" fill="#ffd54a" stroke="#14302a" stroke-width="6" paint-order="stroke">L</text>') + '<p class="pr-nachweis ge-fest">Karte: %s</p>' % KARTE,
        auftrag("a", "<b>Nenne</b> die Kontinente 1 bis 6.", "●○○ D") + auftrag("b", "<b>Nenne</b> den Namen der gelben Linie L.", "●○○ D") + auftrag("c", "<b>Beschreibe</b> in 1 Satz: Wo auf der Erde ist es heiß, wo ist es kalt?", "●●○ E") + R.VORLESEN +
        loesung("1 Nordamerika, 2 Südamerika, 3 Europa, 4 Afrika, 5 Asien, 6 Australien. L ist der Äquator. Am Äquator ist es heiß, an den Polen ist es kalt.", "Lösung zeigen"), "720px minmax(0,1fr)"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Vier Orte. Die Namen fehlen.", R.zwei('<div class="gd-fotos">' + "".join("<div>%s<b>%s</b></div>" % (R.foto("akte-" + k, FOTO[k]), k.upper()) for k in "abcd") + '</div>',
          '<p class="pr-gross">Alle vier Fotos sind echt.</p><p class="pr-gross">Schaut 20 Sekunden still hin.</p>' + R.nachweis("akte-a", "akte-b", "akte-c", "akte-d"), "800px minmax(0,1fr)"), "pr-dunkel ge-dicht"),

    fragenfeld(3, R.IMPULSE),

    folie("Spuren lesen", kopfzeile("Spuren lesen", 5, "alle"), "Ein Klimadiagramm verrät viel", R.zwei(
        R.klimadiagramm("berlin", "Klimadiagramm von Berlin", w=640, h=430, schrift=19) + '<p class="pr-tipp">Berlin. Rote Linie: Temperatur in °C. Blaue Säulen: Niederschlag in mm.</p><p class="pr-nachweis ge-fest">%s</p>' % R.NOAA,
        auftrag(1, "<b>Lies</b> die Werte aus dem Diagramm <b>ab</b>. Tippt dann das Feld an.", "●○○ D") +
        '<div data-aufdeck><table class="pr-tab"><tbody>' + spur("Wärmster Monat?", "Juli, 19,5 °C") + spur("Kältester Monat?", "Januar, 0,9 °C") + spur("Am meisten Niederschlag?", "Juli, 77 mm") +
        spur("Säule über der Linie?", "Der Monat ist <b>feucht</b>.") + spur("Säule unter der Linie?", "Der Monat ist <b>trocken</b>.") + '</tbody></table></div>', "640px minmax(0,1fr)"), "ge-dicht"),

    folie("Akten", kopfzeile("Erarbeitung 1, Akten auswerten", 9, "Gruppen zu viert"), "Jede Person bekommt eine Akte", R.zwei(
        auftrag(2, "<b>Beschreibe</b> das Foto deiner Akte. <b>Werte</b> das Klimadiagramm <b>aus</b>. Schreibe auf dein Blatt. (5 Minuten)", "●●○ E") +
        auftrag("", "<b>Berichte</b> deiner Gruppe von deinem Ort. Die anderen ergänzen ihre Tabelle. (4 Minuten)", "●●○ E") +
        '<p class="pr-hilfe"><b>Satzbausteine:</b> Auf dem Foto sehe ich … · Der wärmste Monat ist … · Trocken ist es von … bis … · Ich vermute, der Ort liegt …</p>'
        '<p class="pr-hilfe"><b>Wortspeicher:</b> Nie-der-schlag · Tem-pe-ra-tur · tro-cken · feucht · Pflan-zen · Bo-den</p>',
        R.reiter([("Akte " + k.upper(), akte(k)) for k in "abcd"]) + '<p class="pr-nachweis ge-fest">%s. Fotos: siehe Folie 3</p>' % R.NOAA, "440px minmax(0,1fr)"), "ge-dicht"),

    folie("Orte finden", kopfzeile("Erarbeitung 2, Orte finden", 7, "Gruppen zu viert"), "Acht Orte. Vier sind falsch.", R.zwei(
        R.weltkarte(PUNKTE, schrift=24, alt="Weltkarte mit acht nummerierten Orten") + '<p class="pr-nachweis ge-fest">Karte: %s</p>' % KARTE,
        auftrag(3, "<b>Ordnet</b> jeder Akte einen Ort auf der Karte <b>zu</b>. <b>Begründet</b> mit mindestens 2 Spuren.", "●●○ F") +
        '<p class="pr-hilfe"><b>Spurenhilfe</b><br>Am Äquator ist es das ganze Jahr etwa gleich warm.<br>In der Nähe der Pole ist der Sommer kühl.<br>Nördlich vom Äquator ist der Juli warm.<br>Südlich vom Äquator ist der Januar warm.<br>Am Mittelmeer ist der Sommer trocken.</p>' +
        auftrag("+", "Fertig? <b>Untersucht</b> Akte E: Sie hat kein Foto.", "●●● F"), "760px minmax(0,1fr)"), "ge-dicht"),

    folie("Auflösung", kopfzeile("Auflösung", 4, "alle"), "Welche Nummer hat welcher Ort?", '<div data-ablegen class="gd-orte">' + R.zwei(
        R.weltkarte(PUNKTE, schrift=24, alt="Weltkarte mit acht nummerierten Orten") + '<p class="pr-nachweis ge-fest">Karte: %s</p>' % KARTE + R.kurz("".join("%d %s<br>" % (i + 1, n) if i % 2 else "%d %s · " % (i + 1, n) for i, (_, n) in enumerate(ORTE)), "Namen zeigen"),
        auftrag("", "Eine Gruppe legt eine Akte ab und <b>begründet</b>. Die anderen <b>prüfen</b>.", "●●○ F") + '<div class="ub-vorrat">' + "".join(R.karte("Akte " + k.upper(), k) for k in "abcd") + '</div><div class="gd-liste" style="grid-template-columns:repeat(2,minmax(0,1fr))">' +
        "".join(R.ziel(next((k for k in NR if NR[k] == str(i)), "-"), "Ort %d" % i, viele=True, vorn="<b>%d</b>" % i) for i in range(1, 9)) + '</div>' + R.knoepfe(), "720px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Klimazonen", kopfzeile("Sicherung, Klimazonen", 6, "alle, dann allein"), "Jeder Ort liegt in einer Klimazone", R.FRAGE + '<div data-ablegen>' + R.zwei(
        R.weltkarte([(k.upper(),) + tuple(R.ORTE[v]["lage"][:2]) for k, v in KLIMA.items()] + [("Be",) + tuple(R.ORTE["berlin"]["lage"][:2])], zonen=True, schrift=26, alt="Weltkarte mit vier Klimazonen als Farbbänder") + '<p class="pr-nachweis ge-fest">Karte: %s. Zonen vereinfacht nach Breitenkreisen</p>' % KARTE +
        '<div class="ub-vorrat gd-zonen" style="margin-top:10px">' + "".join(R.karte(t, w) for t, w in (("Akte A", "tro"), ("Akte D", "sub"), (KL["g"], "g"), ("Berlin", "gem"), (KL["t"], "t"), ("Akte C", "pol"), (KL["s"], "s"), ("Akte B", "tro"), (KL["p"], "p"))) + '</div>',
        auftrag(4, "<b>Ordne</b> Orte und Klima den Zonen <b>zu</b>. <b>Übertrage</b> das Ergebnis auf dein Blatt.", "●●○ E") +
        '<table class="pr-tab gd-zonen"><thead><tr><th style="width:30%">Klimazone</th><th style="width:25%">Orte</th><th>Klima</th></tr></thead><tbody>' + zone(0, "pol", "p") + zone(1, "gem", "g") + zone(2, "sub", "s") + zone(3, "tro", "t") + '</tbody></table>' + R.knoepfe(), "520px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Rätsel", kopfzeile("Transfer, ein Rätsel bleibt", 2, "zu zweit"), "Gleiche Zone, ganz anderes Bild", R.zwei(R.foto("akte-a", FOTO["a"]) + '<p class="pr-tipp"><b>Akte A, Tamanrasset:</b> 51 mm Niederschlag im Jahr</p>', R.foto("akte-b", FOTO["b"]) + '<p class="pr-tipp"><b>Akte B, Cayenne:</b> 3.432 mm Niederschlag im Jahr. Das Foto zeigt den Wald weiter im Land.</p>', "440px 440px") + R.nachweis("akte-a", "akte-b") + '<div style="height:12px"></div>' +
          auftrag(5, "Beide Orte liegen in den Tropen. <b>Stelle</b> eine Vermutung <b>auf</b>: Warum sehen sie so verschieden aus?", "●●● F") + '<p class="pr-hilfe"><b>Satzbaustein:</b> Ich vermute, dass … , weil …</p>', "ge-dicht"),

    folie("Reflexion", kopfzeile("Reflexion, die beste Spur", 2, "allein, dann alle"), "Welche Spur hat dir am meisten geholfen?", auftrag("→", "<b>Entscheide</b> dich für 1 Spur. Geh in die passende Ecke.", "●○○ E") +
          '<div class="gd-vier" style="margin:22px 0">' + "".join('<div class="ge-text" style="min-height:120px"><h3>Ecke %d</h3><p>%s</p></div>' % (i + 1, t) for i, t in enumerate(("Pflanzen und Boden auf dem Foto", "Temperatur im Klimadiagramm", "Niederschlag im Klimadiagramm", "Lage auf der Weltkarte"))) + '</div>' +
          auftrag("", "<b>Begründe</b> deine Wahl in 1 Satz. Eine Person pro Ecke spricht laut.", "●●○ E"), "ge-dicht"),
]

SPIEL = {"titel": "Klimazonen", "geprueft": False, "paare": [
    ["Klimadiagramm", "Zeigt Temperatur und Niederschlag für alle 12 Monate"], ["Niederschlag", "Regen, Schnee und Hagel, gemessen in Millimetern"], ["Klimazone", "Gebiet auf der Erde mit ähnlichem Klima"],
    ["Tropen", "Zone zwischen den beiden Wendekreisen"], ["Subtropen", "Zone zwischen Tropen und gemäßigter Zone"], ["Gemäßigte Zone", "Zone, in der Deutschland liegt"], ["Polarzone", "Kalte Zone rund um die Pole"], ["Äquator", "Linie, die die Erde in Nordhalbkugel und Südhalbkugel teilt"]]}

if __name__ == "__main__":
    ziel = os.path.join(R.REPO, R.ORDNER, "ort-ohne-namen/praesentation/index.html")
    R.zeige("ort-ohne-namen", "Ort ohne Namen (Geo 8, Vielfalt der Erde)", "Präsentation Geografie Klasse 8: Vier Orte ohne Namen. Mit Foto und Klimadiagramm den Ort auf der Weltkarte und seine Klimazone finden.", FOLIEN, STIL, True if os.path.exists(ziel) else SPIEL)
