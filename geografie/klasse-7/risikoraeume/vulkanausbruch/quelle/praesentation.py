#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 7, Risikoräume, Feuerwerk aus der Tiefe (Vulkanausbrüche). Schreibt ../index.html
Fotos: tools/geo-aeltere-bilder/fotos.py. vulkan-a bis vulkan-f.webp: Standbilder bei 0, 2, 4, 9, 12 und 14 s aus assets/garden/bilder/vulkan/aetna.mp4 (tools/vulkan-modell).
karte-asche.webp: tools/risikoraeume-bilder/karten.py. Höhenprofile: Terrain Tiles, Ost-West-Schnitt durch den Gipfel, ein Wert je Kilometer."""
import math
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import Bilder, auftrag, folie, fragenfeld, kopfzeile, selbst, titel, wort  # noqa: E402

F = Bilder("bilder", os.path.join(HIER, "bilder.json"))
MODELL = "Bild: eigene Rechnung am Beispiel Ätna, stark vereinfacht. Höhen: " + R.TERRAIN
STIL = """
.vu-bild img { display: block; width: 100%; height: auto; }
.vu-tafel { padding: 14px 20px 10px; background: #0b0f0d; color: #F5C542; font: 700 23px/1.2 Andika, sans-serif; }
.vu-tafel div { display: grid; grid-template-columns: 90px minmax(0, 1fr) 180px; padding: 7px 0; border-top: 1px solid #39423c; }
.vu-tafel div:first-child { grid-template-columns: minmax(0, 1fr) auto; border-top: 0; color: #fff; }
.vu-tafel i { position: relative; font-style: normal; color: #8fd694; }
.vu-tafel i b { position: absolute; left: 0; top: 0; bottom: -4px; width: 100%; background: #0b0f0d; color: #ff7a66; }
.vu-tafel small { font-size: 16px; font-weight: 400; color: #cfd6d1; }
.vu-gross { margin: 0 0 6px; font-size: 21px; line-height: 1.3; }
.vu-gross b { display: block; font: 700 44px/1.1 Andika, sans-serif; color: var(--color-sonne); }
.vu-modell { position: relative; }
.vu-modell > img { display: block; width: 100%; height: auto; }
.vu-modell > svg { position: absolute; left: 0; top: 0; width: 100%; height: 100%; }
.vu-modell path { fill: none; stroke: #111; stroke-width: 5; }
.vu-modell circle { fill: #111; stroke: #fff; stroke-width: 3; }
.vu-modell .ub-ziel { position: absolute; width: 190px; height: 48px; min-height: 0; box-sizing: border-box; margin: 0; background: var(--color-paper); text-align: center; }
.vu-modell .ub-ziel .ub-karte { width: 100%; height: 100%; min-height: 0; padding: 2px 4px; box-sizing: border-box; }
.vu-vorrat .ub-karte { display: block; margin: 0 0 8px; }
.vu-berge { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 14px; }
.vu-berge img { display: block; width: 100%; height: 150px; object-fit: cover; }
.vu-berge p { margin: 5px 0 0; font-size: 20px; }
.vu-profil { display: block; width: 100%; height: auto; margin-top: 8px; }
.vu-profil text { font: 700 19px Andika, sans-serif; fill: #1d2e28; }
.vu-tab { width: 100%; margin: 0; border-collapse: collapse; table-layout: fixed; }
.vu-dicht .ub-vorrat { margin: 6px 0; min-height: 0; }
.vu-dicht .ub-knoepfe { margin-top: 8px; }
.vu-tab th, .vu-tab td { padding: 2px 6px 2px 0; font-size: 21px; text-align: left; }
.vu-tab td:first-child, .vu-tab th:first-child { width: 22%; }
.vu-tab .ub-ziel { display: block; min-height: 44px; }
.vu-tab .ub-karte { width: 100%; }
.vu-dicht .ub-karte { font-size: 19px !important; }
.vu-karte { position: relative; }
.vu-karte > img { display: block; width: 100%; height: auto; }
.vu-karte > svg { position: absolute; left: 0; top: 0; width: 100%; height: 100%; }
.vu-karte text { font: 700 34px Andika, sans-serif; fill: #111; stroke: #f4f1e4; stroke-width: 7; paint-order: stroke; text-anchor: middle; }
.vu-tage button { min-height: 48px; margin: 0 8px 8px 0; padding: 2px 16px; border: 2px solid var(--color-ink); border-radius: 0; background: var(--color-paper); font: inherit; font-size: 20px; color: var(--color-ink); cursor: pointer; }
.vu-tage button[aria-pressed="true"] { background: var(--color-ink); color: var(--color-paper); }
.vu-projekt { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 28px; }
.vu-projekt img { display: block; width: 100%; height: 178px; object-fit: cover; }
.vu-projekt h3 { margin: 10px 0 6px; font-size: 27px; }
.vu-projekt ul { margin: 0; padding: 0; list-style: none; }
.vu-projekt li { padding: 6px 0; border-top: 1px solid var(--color-rule-2); font-size: 20px; line-height: 1.32; }
.vu-orte { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 0 20px; }
html.lp-lesen-schmal .pr-folie .vu-projekt { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .vu-tafel { padding: 10px; font-size: 16px; }
html.lp-lesen-schmal .pr-folie .vu-tafel div { grid-template-columns: 54px minmax(0, 1fr) 96px !important; }
html.lp-lesen-schmal .pr-folie .vu-modell .ub-ziel { width: 27%; height: 34px; }
html.lp-lesen-schmal .pr-folie .vu-modell .ub-karte { font-size: 13px !important; }
html.lp-lesen-schmal .pr-folie .vu-tab th, html.lp-lesen-schmal .pr-folie .vu-tab .ub-karte { font-size: 15px !important; }
"""

FLUEGE = (("07:10", "London"), ("07:45", "Oslo"), ("08:20", "Paris"), ("08:55", "Amsterdam"), ("09:30", "Kopenhagen"), ("10:05", "Rom"), ("10:40", "Stockholm"))
MODELLE = [R.bild("bilder/vulkan-%s.webp" % b, 1100, 688, t) for b, t in (("a", "Schnitt durch einen Schichtvulkan. Unter dem Berg liegt eine Kammer mit glühendem Magma."), ("b", "Nah: Das Magma steigt aus der Kammer nach oben."),
           ("c", "Nah: Das Magma steigt im Schlot bis kurz unter den Gipfel."), ("d", "Am Krater treten Lava und eine dunkle Aschewolke aus."), ("f", "Der Schnitt nach dem Ausbruch. Lava und Asche kühlen ab."))]
SCHICHT = [[22, 88, 6], [27, 80, 5], [15, 93, 5], [45, 82, 5], [52, 87, 5], [42, 92, 5], [31, 92, 5]]
# Wort, Feld (linke obere Ecke in %), Linie vom Feld zum Punkt (Bild 1440 × 900)
TEILE = (("Aschewolke", 70, 8, (1010, 110, 620, 150)), ("Krater", 3, 22, (320, 245, 575, 330)), ("Lava", 70, 28, (1010, 300, 722, 378)), ("Schicht", 3, 42, (320, 425, 400, 440)), ("Schlot", 70, 56, (1010, 555, 588, 590)), ("Magmakammer", 3, 80, (320, 770, 510, 768)))
SILBEN = ("A-sche-wol-ke", "Kra-ter", "La-va", "Schicht", "Schlot", "Mag-ma-kam-mer")
MERKMALE = (("Ausbruch", "explosiv, mit Asche", "ruhig, Lava fließt aus"), ("Lava", "zähflüssig", "dünnflüssig"), ("Form", "steiler Kegel", "flacher Schild"), ("Ausdehnung", "kleinere Fläche", "sehr große Fläche"))
KARTEN = ("flacher Schild", "zähflüssig", "sehr große Fläche", "explosiv, mit Asche", "dünnflüssig", "steiler Kegel", "ruhig, Lava fließt aus", "kleinere Fläche")
FUJI = [1571, 1881, 1729, 1396, 1168, 1073, 1026, 737, 351, 348, 248, 307, 571, 783, 905, 1139, 1321, 1271, 1221, 1024, 788, 731, 752, 762, 783, 810, 903, 997, 1099, 1231, 1380, 1569, 1839, 2181, 2716, 3359, 3687, 3304, 2766, 2354, 2057, 1825, 1596, 1415, 1365, 1269, 1112, 898, 921, 1051, 909, 740, 678, 635, 588, 533, 473, 482, 447, 345, 420, 437, 353, 361, 451, 547, 374, 266, 284, 224, 230]
MAUNA = [0, 0, 0, 0, 0, 46, 206, 323, 411, 569, 742, 887, 984, 1064, 1138, 1226, 1307, 1378, 1465, 1560, 1653, 1740, 1827, 1894, 1985, 2083, 2188, 2315, 2448, 2598, 2754, 2906, 3046, 3204, 3343, 3502, 3690, 3856, 4002, 4108, 4087, 3989, 4017, 4004, 3914, 3812, 3680, 3557, 3445, 3311, 3175, 3051, 2929, 2816, 2710, 2634, 2549, 2444, 2353, 2273, 2194, 2113, 2012, 1908, 1825, 1768, 1703, 1641, 1589, 1545, 1505, 1460, 1416, 1386, 1340, 1301, 1259, 1220, 1176, 1135, 1093, 1047, 1005, 953, 901, 845, 803, 765, 735, 712]


def profil():
    """Beide Berge im selben Maßstab, zweifach überhöht: 6 Einheiten je Kilometer"""
    def berg(werte, x, y, name, farbe):
        p = " ".join("L%.0f %.1f" % (x + i * 6, y - h / 1000 * 12) for i, h in enumerate(werte))
        return '<path d="M%d %d%s L%d %dZ" style="fill:%s;stroke:#1d2e28;stroke-width:2"/><text x="%d" y="%d">%s</text>' % (x, y, p, x + (len(werte) - 1) * 6, y, farbe, 4, y - 52, name)
    return ('<svg class="vu-profil" viewBox="0 0 560 178" role="img" aria-label="Höhenprofile im selben Maßstab. Der Fuji ist ein steiler, schmaler Kegel. Der Mauna Loa ist flach und sehr breit.">' + berg(FUJI, 60, 74, "Fuji", "#c9b79a") + berg(MAUNA, 20, 146, "Mauna Loa", "#b7a08a") +
            '<path d="M440 160h120M440 154v12M560 154v12" style="stroke:#1d2e28;stroke-width:3"/><text x="430" y="167" text-anchor="end" style="font-size:16px">20 km</text></svg>')


def modell():
    linien = "".join('<path d="M%d %dL%d %d"/><circle cx="%d" cy="%d" r="10"/>' % (*l, l[2], l[3]) for _, _, _, l in TEILE)
    return ('<div class="vu-modell">' + R.bild("bilder/vulkan-e.webp", 1100, 688, "Schnitt durch einen Schichtvulkan beim Ausbruch, ohne Beschriftung") + '<svg viewBox="0 0 1440 900" aria-hidden="true">' + linien + '</svg>' +
            "".join(R.ziel(w, "Feld %d" % (i + 1), "left:%s%%;top:%s%%" % (x, y)) for i, (w, x, y, _) in enumerate(TEILE)) + '</div>')


W, S, O, N, BW, BH = -27, 39.5, 31, 68.5, 1500, 1348
mercator = lambda b: math.asinh(math.tan(math.radians(b)))


def punkt(lon, lat):
    return (lon - W) / (O - W) * BW, (mercator(N) - mercator(lat)) / (mercator(N) - mercator(S)) * BH


def flaeche(orte):
    """Weiche geschlossene Linie durch die Orte (Catmull-Rom)"""
    p = [punkt(*q) for q in orte]
    n, s = len(p), "M%.0f %.0f" % p[0]
    for i in range(n):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % n], p[(i + 2) % n]
        s += "C%.0f %.0f %.0f %.0f %.0f %.0f" % (b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, c[0], c[1])
    return s + "Z"


ASCHE = (("ab 15.4.", "#3d3a38", ((-19.7, 63.8), (-12, 65), (-2, 64.8), (8, 64), (17, 63), (20, 59.5), (15, 56.3), (7, 55.8), (1, 53), (-5, 52.6), (-9.5, 56), (-14, 60.5))),
         ("ab 17.4.", "#6b4a2e", ((-6, 53.5), (2, 55.5), (9, 56), (17, 56.3), (24.5, 54), (24, 50), (15, 48.3), (7, 48.8), (0, 50.8))),
         ("ab 19.4.", "#8a2f1c", ((-4.5, 49), (2, 51), (8, 50), (14, 48), (14, 45.2), (10, 43.6), (4, 43), (-1.5, 44)))
         )
LAENDER = (("Island", -18.6, 65.9), ("Norwegen", 9.2, 61.2), ("Schweden", 16.2, 64.2), ("Großbritannien", -2.4, 53.4), ("Irland", -8.2, 51.0), ("Dänemark", 9.3, 56.1), ("Deutschland", 9.6, 49.9), ("Polen", 19.6, 51.6), ("Frankreich", 2.2, 46.4), ("Spanien", -4, 41.2), ("Italien", 12.2, 42.6))


def karte():
    s = ""
    for i, (tag, farbe, orte) in enumerate(ASCHE):
        s += '<path data-teil="%s" d="%s" style="fill:%s;fill-opacity:.42;stroke:%s;stroke-width:5;stroke-dasharray:%s"/>' % (tag, flaeche(orte), farbe, farbe, ("none", "18 10", "5 9")[i])
    for n, lon, lat in LAENDER:
        s += '<text x="%.0f" y="%.0f">%s</text>' % (*punkt(lon, lat), n)
    x, y = punkt(-19.6, 63.63)
    s += '<path d="M%.0f %.0fl16 30h-32z" style="fill:#c22;stroke:#fff;stroke-width:4"/>' % (x, y - 16)
    x, y = punkt(13.4, 52.52)
    s += '<circle cx="%.0f" cy="%.0f" r="12" style="fill:#111;stroke:#fff;stroke-width:4"/><text x="%.0f" y="%.0f">Berlin</text>' % (x, y, x + 6, y - 20)
    a, b = punkt(-25, 61.5), punkt(-17, 57)
    s += '<path d="M%.0f %.0fL%.0f %.0f" style="stroke:#111;stroke-width:10;fill:none"/><path d="M%.0f %.0fl-44 -8 l24 -36z" style="fill:#111"/><text x="%.0f" y="%.0f">Wind</text>' % (*a, *b, b[0] + 14, b[1] + 11, a[0] + 60, b[1] + 50)
    return '<div class="vu-karte">' + R.bild("bilder/karte-asche.webp", BW, BH, "Reliefkarte von Island bis Italien") + '<svg viewBox="0 0 %d %d" role="img" aria-label="Schematische Karte: Der Wind treibt die Aschewolke von Island nach Südosten, erst über Großbritannien und Skandinavien, dann über Deutschland und Polen, dann über Frankreich und Norditalien.">%s</svg></div>' % (BW, BH, s)


def liste(zeilen):
    return "<ul>" + "".join("<li>%s</li>" % z for z in zeilen) + "</ul>"


FOLIEN = [
    titel(R.PHASE, "Feuerwerk aus der Tiefe", "Vulkanausbrüche", F.figur("glut", "Ein Vulkan schleudert nachts rot glühende Lava und dunkle Asche in den Himmel.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein"), "Erinnerst du dich?",
          auftrag(1, "<b>Nenne</b> die drei Arten, wie sich Erdplatten gegeneinander bewegen können.", "●○○ D") + auftrag(2, "<b>Entscheide</b>, ob die Aussage richtig oder falsch ist. <b>Begründe</b> deine Entscheidung.", "●●○ E") +
          '<p class="pr-gross" style="margin:4px 0 14px 44px"><b>„Die Erdplatten liegen fest und bewegen sich nie.“</b></p><p class="pr-tipp">Du darfst dir die Aufgaben vorlesen lassen.</p>' +
          R.kurz("<b>1</b> Auseinander, aufeinander zu, aneinander vorbei.<br><b>2</b> Falsch. Die Platten bewegen sich langsam, einige Zentimeter pro Jahr.", "Lösung zeigen")),

    folie("Impuls", kopfzeile("Impuls", 2, "alle, erst still schauen"), "Ein Morgen in Berlin",
          R.zwei('<div class="vu-tafel" role="img" aria-label="Nachgestellte Abflugtafel Berlin, 16. April 2010: alle Flüge annulliert"><div><span>Berlin · Abflug</span><span>16.04.2010</span></div>' +
                 "".join('<div><span>%s</span><span>%s</span><i>planmäßig<b class="pr-schritt" data-s="1">annulliert</b></i></div>' % f for f in FLUEGE) + '<small>Nachgestellte Abflugtafel</small></div>',
                 '<div class="pr-schritt" data-s="2"><p class="vu-gross"><b>100.000</b>gestrichene Flüge in Europa in einer Woche</p><p class="vu-gross"><b>10 Mio.</b>Reisende sitzen fest</p></div>'
                 '<div class="pr-schritt vu-bild" data-s="3">' + F.img("asche", "Aus einem verschneiten Vulkan steigt eine riesige graue Aschewolke. Davor liegen Wiesen und ein Bauernhof.").replace("<img", '<img style="height:262px;object-fit:cover"', 1) + '<p style="margin:5px 0 0;font-size:18px">Eyjafjallajökull, Island, 17. April 2010</p></div>' +
                 '<p class="pr-nachweis ge-fest">%s</p>' % F.nachweis("asche"), "minmax(0,1fr) 520px"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was hat Island mit Berlin zu tun?", "Welche Frage stellt sich euch?"]),

    folie("Ausbruch", kopfzeile("Erarbeitung, Schritt für Schritt", 6, "am Board tippen, dann zu zweit"), "Wie bricht ein Schichtvulkan aus?",
          R.treffer(MODELLE, [
              dict(f="Wo sammelt sich das Magma? <b>Zeige</b> die Stelle.", n="Magmakammer", z=[[42.4, 77, 9]], t="① Magmakammer: Magma sammelt sich unter dem Vulkan. Der Druck steigt.", b=0, d=1, m=[50, 60]),
              dict(f="Durch welchen Kanal steigt das Magma nach oben? <b>Zeige</b> ihn.", n="Schlot", z=[[41.4, 53, 4.5], [41.4, 42, 4], [41.4, 64, 4.5]], t="② Schlot: Das Magma steigt durch den Schlot nach oben.", b=0, d=2, m=[42.5, 80]),
              dict(f="Wo tritt das Magma aus dem Vulkan aus? <b>Zeige</b> die Stelle.", n="Krater", z=[[42, 48, 6.5]], t="③ Ausbruch: Am Krater tritt das Magma aus. Jetzt heißt es Lava. Asche steigt als Aschewolke auf.", b=2, d=3, m=[33.7, 68]),
              dict(f="Woraus ist der Vulkan aufgebaut? <b>Zeige</b> eine Schicht.", n="Schicht aus Asche und Lava", z=SCHICHT, t="④ Neue Schicht: Lava und Asche kühlen ab. Sie bilden eine neue Schicht. So wächst der Schichtvulkan.", b=3, d=4, m=[28, 45])], breit=740,
              dazu='<div style="height:14px"></div>' + auftrag(1, "<b>Beschreibe</b> danach deinem Partner oder deiner Partnerin den Weg des Magmas. Nutze die Fachbegriffe.", "●●○ E") + R.nachweis(MODELL)), "ge-dicht"),

    folie("KV5", kopfzeile("Erarbeitung, KV5", 20, "allein, Buch S. 162–163"), "Feuerwerk aus der Tiefe: KV5",
          R.zwei('<p style="margin:0 0 14px;font-size:23px;line-height:1.35"><b>Lies</b> T1 und T2 im GL-Buch (S. 162–163). Du darfst dir den Text vorlesen lassen.</p>' +
                 auftrag(1, "<b>Beschreibe</b> die Vorgänge bei einem Vulkanausbruch in ganzen Sätzen. Nutze den Kasten mit Fachbegriffen.", "●●○ E–F") + auftrag(2, "<b>Ordne</b> den Zahlen und Buchstaben auf der Abbildung die richtigen Begriffe zu.", "●○○ D–E") +
                 auftrag(3, "<b>Vergleiche</b> Schichtvulkane und Schildvulkane in der Tabelle (M5, M6).", "●●● F") +
                 '<p class="pr-hilfe"><b>Fertig?</b> <b>Vergleiche</b> deine Ergebnisse mit deinem Partner oder deiner Partnerin und <b>verbessere</b> gegebenenfalls. Dann: Bearbeitet gemeinsam Aufgabe 5 im Buch, Seite 163.</p>',
                 '<div class="vu-bild">' + F.img("hof", "Bauernhof mit roten Dächern am Fuß des Eyjafjallajökull. Oben liegt Schnee.") + '</div><p style="margin:6px 0 0;font-size:19px">Der Eyjafjallajökull ohne Ausbruch</p><p class="pr-nachweis ge-fest">%s</p>' % F.nachweis("hof"), "minmax(0,1fr) 430px"), "ge-dicht"),

    folie("Beschriften", kopfzeile("Sicherung, am Board", 5, "alle, dann verbessern"), "Beschrifte den Vulkan",
          '<div data-ablegen>' + R.zwei(modell(), auftrag(1, "<b>Beschrifte</b> den Vulkan. <b>Verbessere</b> danach Aufgabe 2 deiner KV5.", "●○○ D–E") + '<div class="ub-vorrat vu-vorrat">' + "".join(R.karte(w) for w in ("Schlot", "Lava", "Magmakammer", "Schicht", "Aschewolke", "Krater")) + '</div>' + R.knoepfe(True) +
                                        '<p class="pr-hilfe"><b>Wortspeicher:</b> %s</p>' % " · ".join('<span style="white-space:nowrap">%s</span>' % s for s in SILBEN[:3] + SILBEN[5:]), "760px minmax(0,1fr)") + '</div>' + R.nachweis(MODELL), "ge-dicht"),

    folie("Vergleich", kopfzeile("Sicherung, Vergleich", 5, "allein, dann am Board"), "Vulkan ist nicht gleich Vulkan",
          '<div data-ablegen class="vu-dicht">' + R.zwei('<div class="vu-berge"><div>' + F.img("fuji", "Fuji: steiler Kegel mit Schnee am Gipfel") + '<p><b>Schichtvulkan</b><br>Fuji, Japan</p></div><div>' + F.img("mauna-loa", "Mauna Loa: langer, flacher Berg hinter einem Feld aus schwarzer Lava") + '<p><b>Schildvulkan</b><br>Mauna Loa, Hawaii</p></div></div>' + profil() +
                                      '<p class="pr-nachweis ge-fest">%s · %s · Profile: gleicher Maßstab, zweifach überhöht. Höhen: %s</p>' % (F.nachweis("fuji"), F.nachweis("mauna-loa"), R.TERRAIN),
                                      auftrag(1, "<b>Vergleiche</b> Schichtvulkan und Schildvulkan. Ordne die Merkmale zu.", "●●● F") + '<div class="ub-vorrat">' + "".join(R.karte(k) for k in KARTEN) + '</div><table class="vu-tab"><tr><td></td><th>Schichtvulkan</th><th>Schildvulkan</th></tr>' +
                                      "".join('<tr><th>%s</th><td>%s</td><td>%s</td></tr>' % (m, R.ziel(a, m + ", Schichtvulkan"), R.ziel(b, m + ", Schildvulkan")) for m, a, b in MERKMALE) + '</table>' + R.knoepfe(True), "480px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Aschewolke", kopfzeile("Transfer, Aschewolke", 5, "alle, Buch S. 163"), "Ausbreitung der Aschewolke 2010",
          '<div data-schalter>' + R.zwei(karte(), R.FRAGE + auftrag(1, "<b>Stelle</b> deine Lösung zu Aufgabe 5 (GL-Buch S. 163) <b>vor</b>.", "●●○ E") + auftrag(2, "<b>Erkläre</b> mit der Karte, warum am 16. April 2010 auch in Berlin kein Flugzeug starten durfte.", "●●● F") +
                                         '<p style="margin:0 0 6px;font-size:20px">Asche ein- und ausblenden:</p><p class="vu-tage" style="margin:0">' + "".join('<button type="button" data-k="%s">%s</button>' % (t, t) for t, _, _ in ASCHE) + '<button type="button" class="ub-alle">Alle</button></p>'
                                         '<p class="pr-hilfe"><b>Satzbausteine:</b> Der Vulkan auf Island … · Der Wind trieb … · Asche ist gefährlich für …</p>'
                                         '<p class="pr-nachweis ge-fest">Aschewolke: eigene schematische Skizze. Genaue Karte: GL-Buch S. 163. ' + R.RELIEF + '</p>', "570px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Selbsteinschätzung", kopfzeile("Reflexion", 3, "allein"), "Ich kann …", '<p class="pr-tipp">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' + selbst((
        "Ich kann die Vorgänge bei einem Vulkanausbruch <b>beschreiben</b>.", "Ich kann Schichtvulkan und Schildvulkan <b>unterscheiden</b>.", "Ich kann Vulkan- und Erdbebengebiete auf der Erde <b>nennen</b>.", "Ich kann <b>erläutern</b>, wie Europa von einem Vulkanausbruch betroffen sein kann.")), "ge-dicht"),

    folie("Kurzprojekt", kopfzeile("Kurzprojekt", 0, "Hausaufgabe, Projekt"), "Kurzprojekt: Vulkan oder Erdbeben",
          '<div class="vu-projekt"><div>' + F.img("glut", "Ausbruch des Eyjafjallajökull bei Nacht").replace("<img", '<img style="object-position:50% 80%"', 1) + '<h3>Vulkan</h3>' + liste((
              "<b>Lage</b> (Kontinent, Land)", "<b>Tektonik der Region</b> (Welche Platten bewegen sich wie?)", "<b>Aussehen</b> (Höhe, Vulkanart, …)", "<b>Letzter Ausbruch und Schäden</b> (Geschichte des Vulkans)", "<b>Aktueller Status</b> (aktiv, inaktiv, ruhend, …)")) +
          '</div><div>' + R.FOTOS.img("chile-strasse", "Beschädigte Häuser in Chile nach dem Erdbeben von 2010") + '<h3>Erdbeben</h3>' + liste((
              "<b>Lage</b> (Kontinent, Land)", "<b>Tektonik der Region</b> (Welche Plattenbewegungen verursachten das Beben?)", "<b>Stärke und Verlauf</b> (gegebenenfalls Tsunamis in der Folge)", "<b>Schäden und Opferzahlen</b>", "<b>Aktueller Status</b> (Kämpft der Ort noch mit den Folgen?)")) + '</div></div>' +
          '<p class="pr-nachweis ge-fest">%s · %s</p>' % (F.nachweis("glut"), R.FOTOS.nachweis("chile-strasse")), "ge-dicht"),

    folie("Beispiele", kopfzeile("Kurzprojekt", 0, "Auswahl"), "Kurzprojekt: Wähle ein Beispiel",
          '<div class="vu-projekt"><div>' + F.img("fuji", "Der Vulkan Fuji mit Schnee am Gipfel").replace("<img", '<img style="object-position:50% 30%"', 1) + '<h3>Vulkane</h3><div class="vu-orte">' + liste(("Ätna", "Eyjafjallajökull", "Hekla", "Stromboli", "Vesuv")) + liste(("Mauna Loa", "Llaima", "Mount St. Helens", "Anak Krakatau", "Sakurajima")) +
          '</div></div><div>' + R.FOTOS.img("chile-hochhaus", "Ein Hochhaus in Chile nach dem Erdbeben, es steht noch") + '<h3>Erdbeben</h3>' + liste(("Türkei und Syrien 2023", "Indischer Ozean 2004", "Tōhoku-Erdbeben 2011", "Karfreitagsbeben 1964", "Valdivia 1960", "Kamtschatka 1952")) + '</div></div>' +
          '<p class="pr-nachweis ge-fest">%s · %s</p>' % (F.nachweis("fuji"), R.FOTOS.nachweis("chile-hochhaus")), "ge-dicht"),
]

R.zeige("vulkanausbruch", "Feuerwerk aus der Tiefe: Vulkanausbrüche (Geo 7)", "Präsentation Geografie Klasse 7: Wie ein Schichtvulkan ausbricht, Schichtvulkan und Schildvulkan vergleichen, die Aschewolke von 2010 über Europa.", FOLIEN, STIL, direkt=True)
