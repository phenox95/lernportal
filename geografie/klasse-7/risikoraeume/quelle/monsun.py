"""Folien, die in mehreren Monsun-Präsentationen vorkommen (monsun-indien, Doppelstunde, 45 Minuten)."""
import reihe as R
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, selbst

STIL = """
.mo-m1 { font-size: 19px !important; line-height: 1.36 !important; }
.mo-placemat text { font: 600 26px Andika, sans-serif; fill: #1d2e28; }
.mo-karten { display: grid; grid-template-columns: 372px 372px minmax(0, 1fr); grid-gap: 20px; }
.mo-karten img { display: block; width: 100%; height: auto; }
.mo-karten h3 { margin: 0 0 6px; font-size: 24px; }
.mo-leg { margin: 0; padding: 0; list-style: none; font-size: 20px; }
.mo-leg li { display: -webkit-flex; display: flex; -webkit-align-items: center; align-items: center; margin: 0 0 8px; }
.mo-leg i { width: 44px; height: 30px; margin-right: 12px; border: 1px solid var(--color-ink); }
.mo-zu .ub-ziel { display: block; min-height: 46px; }
.mo-zu .ub-vorrat { min-height: 54px; margin: 6px 0; }
.mo-zu .ub-karte { min-height: 42px; margin-right: 8px; padding: 3px 12px; font-size: 19px; }
.mo-zu .pr-tab td, .mo-zu .pr-tab th { padding: 4px 10px; }
.mo-zu .ub-ziel .ub-karte { width: 100%; }
.lp-lesen-schmal .mo-zu .pr-tab th { padding: 4px; font-size: 17px; }
.mo-satz { margin: 0 0 14px; font-size: 27px; line-height: 1.65; color: var(--color-ink); }
.ub-dann { margin: 8px 0 0; font-size: 19px; line-height: 1.32; }
.mo-pruef img { height: 270px; object-fit: cover; }
.mo-wetter .ri-foto { height: 270px; overflow: hidden; }
.mo-wetter .ri-foto img { height: 270px; object-fit: cover; }
"""
UEBUNG = [40, 30, 35, 45, 60, 80, 100, 90, 60, 50, 50, 45]
MUMBAI = [3, 2, 1, 2, 12, 520, 830, 520, 340, 85, 15, 3]
# Mittel aus GHCN-Daily (NOAA), Station Cherrapunji IN014020800, 1902 bis 2026, 63 bis 66 Jahre je Monat, auf 10 mm gerundet
CHERRAPUNJI = [20, 50, 190, 640, 1380, 2820, 2420, 1760, 1090, 450, 60, 10]
# Kalkutta (Alipore) IN024140300, ebenfalls GHCN-Daily, gerundet. Temperatur: Tagesmittel der letzten 10 Jahre
KALKUTTA_T, KALKUTTA_N = [19, 23, 28, 30, 31, 30, 30, 29, 29, 28, 25, 21], [10, 30, 30, 50, 120, 290, 320, 330, 280, 130, 20, 0]
GHCN = '<a href="https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily">GHCN-Daily</a>, NOAA'


def buchbild(knopf, datei, w, h, alt, seite, dazu=""):
    """Diercke-Abbildungen der Stunde Monsun in Indien, von Felix für das Portal freigegeben (01.12.2026)"""
    return R.buch(knopf, bild("bilder/diercke-%s.webp" % datei, w, h, alt), "Bild: Diercke Geographie 7/8, %s, Westermann" % seite, dazu)


def klimadiagramm():
    """Aufbau eines Klimadiagramms am Beispiel Kalkutta: Zeichnung mit Nummern, daneben die Erklärung."""
    li, re, un, b = 92, 520, 372, 428 / 12
    yn = lambda n: un - (n * 2 if n <= 100 else 200 + (n - 100) * .24)
    yt = lambda t: un - t * 4
    s = ['<svg class="ub-diagramm" viewBox="0 0 640 430" role="img" aria-label="Klimadiagramm von Kalkutta mit Temperaturkurve und Niederschlagssäulen, neun Teile sind nummeriert">'
         '<text x="92" y="28" style="font-weight:700;font-size:22px">Kalkutta (Indien), 6 m</text><text x="92" y="54">22° N, 88° O</text>']
    for t in range(0, 51, 10):
        s.append('<path class="sa-gitter" d="M%d %dH%d"/><text x="%d" y="%d" text-anchor="end" style="fill:#a02818">%d</text>' % (li, yt(t), re, li - 8, yt(t) + 6, t))
    for n in (0, 20, 40, 60, 80, 100, 200, 300):
        s.append('<text x="%d" y="%.0f" style="fill:#205680">%d</text>' % (re + 8, yn(n) + 6, n))
    s.append('<text x="30" y="%d" style="fill:#a02818">°C</text><text x="%d" y="%d" style="fill:#205680">mm</text>' % (yn(300), re + 60, yn(300) + 6))
    for i, n in enumerate(KALKUTTA_N):
        s.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#2f6f9e"/><text x="%.1f" y="394" text-anchor="middle">%s</text>' % (li + i * b + 4, yn(n), b - 8, un - yn(n), li + (i + .5) * b, R.MONATE[i][0]))
    s.append('<path d="M%s" fill="none" stroke="#c0341d" stroke-width="4" stroke-linejoin="round"/><path d="M%d %dH%d" stroke="#1d2e28" stroke-width="2.5"/>' % (" L".join("%.1f %.1f" % (li + (i + .5) * b, yt(t)) for i, t in enumerate(KALKUTTA_T)), li, un, re))
    for nr, x, y in ((1, 70, 22), (2, 70, 48), (3, 118, 240), (4, 432, 345), (5, 26, 172), (6, 604, 172), (7, 556, 390), (8, 70, 396)):
        s.append('<circle cx="%d" cy="%d" r="14" fill="#1d2e28"/><text x="%d" y="%d" text-anchor="middle" style="fill:#fff;font-weight:700">%d</text>' % (x, y, x, y + 6, nr))
    return "".join(s) + '</svg>'


KLIMATIPP = R.zwei(klimadiagramm(), '<ol style="margin:0;padding-left:30px;font-size:20px;line-height:1.4"><li><b>Name und Höhe</b> der Station über dem Meer</li><li><b>Lage</b> im Gradnetz</li><li><b>Temperaturkurve</b> in Rot</li><li><b>Niederschlagssäulen</b> in Blau</li>'
                   '<li><b>Skala links:</b> Temperatur in °C</li><li><b>Skala rechts:</b> Niederschlag in mm. Über 100 mm ist sie gestaucht.</li><li><b>Monate</b> von Januar bis Dezember</li><li><b>Null-Linie:</b> 0 °C und 0 mm</li></ol>'
                   + R.nachweis("Eigene Zeichnung, Werte gerundet. Daten: " + GHCN) +
                   buchbild("Abbildung im Buch", "s26-m1-klimadiagramm-lesen", 1500, 765, "Buchabbildung: Aufbau eines Klimadiagramms am Beispiel Kalkutta mit Temperaturkurve, Niederschlagssäulen und zwei Skalen", "S. 26, M1"), "600px minmax(0,1fr)")


def tafel(aufgaben, svg, unter, rechts, fragen=None, worte=None):
    return '<div data-saeulen%s>%s</div>' % ((' data-fragen="%s" data-worte="%s"' % (R.daten(fragen), R.daten(worte))) if fragen else "", R.zwei(svg + unter, aufgaben + rechts, "600px minmax(0,1fr)"))


def donow(tipp=False):
    svg = R.saeulen(UEBUNG, 120, 20, "Säulendiagramm mit dem Niederschlag in zwölf Monaten. Säulen antippen.", 600, 310 if tipp else 380)
    fragen = [dict(t="<b>Tippe</b> den Monat mit dem meisten Niederschlag an.", ok=[6]), dict(t="<b>Tippe</b> den Monat mit dem wenigsten Niederschlag an.", ok=[1]), dict(t="<b>Tippe</b> einen Monat an, in dem mehr als 60 mm fallen.", ok=[5, 6, 7])]
    inhalt = tafel(auftrag("a", "<b>Nenne</b> den Monat mit dem meisten Niederschlag.", "●○○ D") + auftrag("b", "<b>Beschreibe</b>, wie sich der Niederschlag über das Jahr verändert.", "●●○ E") + R.schreib("Antwort", "Antwort", 60),
                   svg, '<p class="pr-tipp">Übungsdiagramm, eigene Zeichnung, die Werte sind erfunden.</p>' + R.kurz("a) Juli (100 mm). b) Im Winter fällt wenig Niederschlag. Ab Mai steigt er, im Juli ist er am höchsten, danach sinkt er wieder.", "Lösung zeigen"),
                   '<div class="ge-text" style="margin-top:14px"><h3>Detektiv: Abgleich am Board</h3><p class="ub-frage" style="font-size:22px"></p><span class="ub-stand" role="status"></span><div class="ub-knoepfe"><button type="button" class="knopf voll ub-weiter">Weiter</button><button type="button" class="knopf ub-verlauf">Verlauf</button><button type="button" class="knopf ub-neu">Neu</button></div></div>', fragen, [["wenig", 145, 170 if tipp else 225], ["steigt", 262, 125 if tipp else 145], ["am meisten", 368, 44], ["sinkt", 515, 130 if tipp else 150]])
    return folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Diagramm lesen", R.reiter((("Diagramm", inhalt), ("Tipp: Klimadiagramm lesen", KLIMATIPP))) if tipp else inhalt, "ge-dicht")


def impuls(minuten, buch=False):
    k = lambda s, f, alt, ort, zahl, t, q: '<div class="pr-schritt mo-wetter" data-s="%d">%s<div class="ri-meldung"><p class="ri-ort">%s</p><p class="ri-zahl">%s</p><p>%s</p><small>%s</small></div></div>' % (s, f if "<" in f else R.foto(f, alt), ort, zahl, t, q)
    if buch:
        b = lambda datei, w, h, alt: '<div class="ri-foto">%s</div>' % bild("bilder/diercke-%s.webp" % datei, w, h, alt)
        return folie("Impuls", kopfzeile("Impuls", minuten, "alle"), "Dasselbe Land, zwei Gesichter", '<div class="pr-halb">' +
                     k(1, b("s28-m1", 1400, 976, "Eine Marktstraße in Indien steht unter Wasser. Menschen waten durch das Wasser."), "", "Mumbai, Indien · Juli", "mehr als 600 mm", "Regen in einem Monat. Straßen stehen unter Wasser.", "Mittelwerte, gerundet. Zum Vergleich: In Berlin fallen im Juli etwa 70 mm.") +
                     k(2, b("s28-m3-trocken", 1400, 665, "Eine Landschaft in Indien in der Trockenzeit. Der Boden ist braun und trocken."), "", "Mumbai, Indien · Januar", "weniger als 5 mm", "Regen in einem Monat. Der Boden ist trocken.", "Mittelwerte, gerundet.") + '</div>' +
                     R.nachweis("Links: Regenzeit in Indien. Rechts: Trockenzeit in Indien. Bilder: Diercke Geographie 7/8, S. 28, M1 und M3 (Ausschnitt), Westermann"), "pr-dunkel ge-dicht", "data-aufbau data-einfach")
    return folie("Impuls", kopfzeile("Impuls", minuten, "alle"), "Dasselbe Land, zwei Gesichter", '<div class="pr-halb">' +
                 k(1, "indien-strasse", "Eine Straße in Neu-Delhi steht unter Wasser. Autos stehen im braunen Wasser.", "Mumbai, Indien · Juli", "mehr als 600 mm", "Regen in einem Monat. Straßen stehen unter Wasser.", "Mittelwerte, gerundet. Zum Vergleich: In Berlin fallen im Juli etwa 70 mm.") +
                 k(2, "indien-trocken", "Trockene Felder in Indien. Das Gras ist gelb, der Boden ist rissig und rot.", "Mumbai, Indien · Januar", "weniger als 5 mm", "Regen in einem Monat. Der Boden ist trocken.", "Mittelwerte, gerundet.") + '</div>' +
                 R.nachweis("Links: Straße in Neu-Delhi nach Monsunregen. " + R.FOTOS.nachweis("indien-strasse"), "Rechts: trockene Felder in Indien. " + R.FOTOS.nachweis("indien-trocken")), "pr-dunkel ge-dicht", "data-aufbau data-einfach")


def fragen(minuten):
    return fragenfeld(minuten, R.IMPULSE).replace('<span class="pr-form">alle</span>', '<span class="pr-form">zu zweit, dann alle</span>', 1)


def placemat():
    svg = ('<svg class="mo-placemat" viewBox="0 0 460 420" width="460" height="420" role="img" aria-label="Placemat: vier Felder am Rand, in der Mitte ein Kasten für die gemeinsame Antwort"><rect x="3" y="3" width="454" height="414" fill="#fffef8" stroke="#1d2e28" stroke-width="4"/>'
           '<path d="M3 3L140 130M457 3L320 130M3 417L140 290M457 417L320 290" stroke="#1d2e28" stroke-width="3"/><rect x="140" y="130" width="180" height="160" fill="#dbe3cf" stroke="#1d2e28" stroke-width="4"/>'
           '<text x="230" y="75" text-anchor="middle">Feld 2</text><text x="230" y="362" text-anchor="middle">Feld 4</text><text x="70" y="219" text-anchor="middle">Feld 1</text><text x="390" y="219" text-anchor="middle">Feld 3</text><text x="230" y="202" text-anchor="middle">Unsere</text><text x="230" y="236" text-anchor="middle">Antwort</text></svg>')
    return folie("Placemat", kopfzeile("Erarbeitung 1, Vermuten", 8, "Gruppen zu viert"), "Placemat zu unserer Frage", R.FRAGE + R.zwei(
        auftrag(1, "<b>Notiere</b> in deinem Feld, was dir zur Frage einfällt. Du darfst zeichnen. <small>(3 Min., still)</small>", "●○○ D") + auftrag(2, "<b>Lies</b> die anderen Felder. <b>Kommentiere</b> die Ideen schriftlich. <small>(2 Min., still)</small>", "●●○ E") +
        auftrag(3, "<b>Einigt</b> euch auf eine Antwort. <b>Schreibt</b> sie in die Mitte und hängt sie an die Tafel. <small>(3 Min., Gespräch)</small>", "●●○ E"), svg, "minmax(0,1fr) 460px"), "ge-dicht mo-gross")


M1 = ('<div class="ge-text mo-m1"><h3>M1 Der Monsun</h3><p>Der Monsun ist ein Wind. Er wechselt im Jahr seine Richtung.</p><p><b>Im Sommer</b> heizt die Sonne das Land stark auf. Die Luft über dem Land steigt auf. Dort entsteht ein Tief. Vom Indischen Ozean strömt feuchte Luft zum Land. '
      'Das ist der Südwestmonsun. An den Gebirgen steigt die Luft auf und kühlt ab. Es bilden sich Wolken. Es regnet stark.</p><p><b>Im Winter</b> ist das Land kühler als das Meer. Über dem Land liegt ein Hoch. Die Luft strömt vom Land zum Meer. Das ist der Nordostmonsun. Die Luft ist trocken. Es regnet kaum.</p></div>')


def karten():
    k = lambda n, t, alt: '<div><h3>%s</h3>%s</div>' % (t, bild(R.B + "regen-%s.webp" % n, 990, 1125, alt))
    return ('<div class="mo-karten">' + k("winter", "Winter (Dezember bis Februar)", "Karte von Indien im Winter: Fast überall fallen nur 0 bis 60 mm. Die Pfeile zeigen vom Land zum Meer.") +
            k("sommer", "Sommer (Juni bis August)", "Karte von Indien im Sommer: Große Teile sind dunkelblau mit über 600 mm. Die Pfeile zeigen vom Meer zum Land.") +
            '<div><h3>Regen in 3 Monaten</h3><ul class="mo-leg">' + "".join('<li><i style="background:%s"></i>%s</li>' % x for x in (("#deeef0", "0 bis 60 mm"), ("#9ecde2", "60 bis 200 mm"), ("#4a92c2", "200 bis 600 mm"), ("#164686", "über 600 mm"))) +
            '<li><svg width="56" height="30" viewBox="0 0 56 30" aria-hidden="true"><path d="M2 15H40M34 5L52 15L34 25Z" fill="#bc4a1e" stroke="#bc4a1e" stroke-width="5"/></svg>&nbsp;&nbsp;Wind</li></ul>' + R.nachweis(R.ERA5) +
            buchbild("M2 im Buch", "s28-m2-niederschlag", 1384, 575, "Buchabbildung: zwei Karten von Indien. Im Winter fallen fast überall nur 0 bis 60 mm, die Pfeile zeigen vom Land zum Meer. Im Sommer fallen in großen Teilen über 600 mm, die Pfeile zeigen vom Meer zum Land.", "S. 28, M2") + '</div></div>')


def text(minuten, phase, eins, zwei_, mit_karten=False):
    zeile = lambda n: '<tr><th>%s</th><td>%s</td><td>%s</td></tr>' % (n, R.schreib(n + " Sommer"), R.schreib(n + " Winter"))
    rechts = (auftrag(1, eins, "●○○ D") + auftrag(2, zwei_, "●●○ E") + '<div class="ri-tab ub-voll"><table class="pr-tab"><thead><tr><th></th><th>Sommermonsun</th><th>Wintermonsun</th></tr></thead><tbody>' + "".join(map(zeile, ("Richtung", "Niederschlag", "Folge"))) +
              '</tbody></table></div>')
    inhalt = R.zwei(M1 + '<p class="pr-tipp">Du darfst dir M1 vorlesen lassen.</p><p class="pr-hilfe"><b>Wortspeicher:</b> Süd-west-mon-sun · Nord-ost-mon-sun · Tief · Hoch</p>', rechts, "minmax(0,1fr) 560px")
    return folie("Text auswerten", kopfzeile(phase + ", Text auswerten", minuten, "allein"), "Zwei Winde im Vergleich", R.reiter((("M1 und Tabelle", inhalt), ("M2 Karten: Niederschlag im Winter und im Sommer", karten()))) if mit_karten else inhalt, "ge-dicht")


def schnitt(minuten, phase):
    b = lambda n, alt: bild(R.B + "schnitt-%s.webp" % n, 1440, 810, alt)
    dann = "".join('<p class="ub-dann" data-nr="%d">%s</p>' % (i, t) for i, t in enumerate(("<b>1 Land:</b> Die Sonne heizt das Land auf. Die Luft steigt auf. Es entsteht ein Tief.", "<b>2 Südwestmonsun:</b> Feuchte Luft strömt vom Meer zum Land.",
        "<b>3 Gebirge:</b> Die Luft steigt auf und kühlt ab. Wolken entstehen. Es regnet.", "<b>4 Winter:</b> Die Richtung dreht sich um. Trockene Luft strömt zum Meer.")))
    return folie("Modell", kopfzeile(phase + ", Modell erklären", minuten, "zu zweit, am Board tippen"), "Wie entsteht der Regen?", R.treffer(
        [b("trocken", "Modell von Indien mit Meer, Land und Gebirge in der Trockenzeit"), b("wind", "Im Sommer: heißes Land, Wind weht vom Meer zum Land"), b("regen", "Im Sommer: Wolken und Regen am Gebirge"), b("pfeile", "Modell mit zwei Pfeilen: A vom Meer zum Land, B vom Land zum Meer"), b("winter", "Im Winter: kühles Land, Wind weht vom Land zum Meer")],
        [dict(f="Was heizt sich im Sommer stark auf? <b>Tippe</b> die Stelle an.", n="heißes Land", z=[[43, 40, 11], [33, 30, 7], [55, 34, 6]], t="Richtig.", b=0, d=1, m=[42, 35]),
         dict(f="Wo strömt die feuchte Luft entlang? <b>Tippe</b> den Weg an.", n="feuchte Luft", z=[[27, 58, 11], [62, 57, 11], [24, 45, 6], [22, 72, 9], [57, 74, 7]], t="Richtig.", b=1),
         dict(f="Wo regnet es besonders stark? <b>Tippe</b> die Stelle an.", n="Regen am Gebirge", z=[[41, 62, 6], [38, 53, 5], [44, 70, 5], [45, 19, 6], [53, 22, 6], [61, 25, 7], [70, 26, 7]], t="Richtig. Es regnet stark an den Westghats und am Himalaya.", b=1, d=2, m=[49, 52]),
         dict(f="Welcher Pfeil gehört zum Winter? <b>Tippe</b> ihn an.", n="Wind im Winter", z=[[64, 45, 6], [69, 37, 7], [58, 54, 6]], t="Richtig.", b=3, d=4, m=[72, 66])], dazu=dann, breit=690) +
        '<div style="height:12px"></div>' + auftrag(3, "<b>Erkläre</b> deinem Partner mit dem Bild, warum der Südwestmonsun Regen bringt und der Nordostmonsun nicht.", "●●○ E") + auftrag("+", "<b>Fertig?</b> <b>Erkläre</b>, warum es am Gebirgsrand besonders viel regnet.", "●●● F") + R.nachweis(R.MONSUNBILD), "ge-dicht")


def vergleich(minuten, phase, tabelle, schnitt_=False):
    paare = (("Richtung", "vom Meer zum Land", "vom Land zum Meer"), ("Luft", "feucht", "trocken"), ("Luftdruck über dem Land", "Tief", "Hoch"), ("Niederschlag", "viel Regen", "kaum Regen"))
    inhalt = ('<div data-ablegen class="mo-zu">' + auftrag(1, "<b>Ordne</b> die Aussagen zu. <b>Verbessere</b> danach deine Tabelle %s." % tabelle, "●●○ E") + '<div class="ub-vorrat">' +
              "".join(R.karte(t) for t in ("Tief", "vom Meer zum Land", "kaum Regen", "feucht", "Hoch", "vom Land zum Meer", "viel Regen", "trocken")) + '</div><table class="pr-tab"><thead><tr><th style="width:280px"></th><th>Sommermonsun</th><th>Wintermonsun</th></tr></thead><tbody>' +
              "".join('<tr><th>%s</th><td>%s</td><td>%s</td></tr>' % (n, R.ziel(a, n + " Sommermonsun"), R.ziel(b, n + " Wintermonsun")) for n, a, b in paare) + '</tbody></table>' + R.knoepfe(True) + '</div>')
    bilder = ('<div class="pr-halb">' + "".join('<div><h3 style="margin:0 0 8px;font-size:24px">%s</h3><div class="ri-foto mo-pruef">%s</div><p class="pr-tipp">%s</p></div>' % (t, bild(R.B + "schnitt-%s.webp" % n, 1440, 810, alt), u) for n, t, alt, u in (
        ("regen", "Juni bis September", "Wind weht vom Meer zum Land, Wolken und Regen am Gebirge", "Der Wind weht vom Meer zum Land. Am Gebirge regnet es."),
        ("winter", "November bis Februar", "Wind weht vom Land zum Meer, fast keine Wolken", "Der Wind weht vom Land zum Meer. Es gibt kaum Wolken."))) + '</div>' +
        auftrag(2, "<b>Überprüfe</b> deine Zuordnung mit den Bildern. Achte auf die Pfeile und die Wolken.", "●●○ E") + R.nachweis(R.MONSUNBILD) +
        buchbild("Schnitt aus dem Buch", "s29-m4-schnitt", 1400, 766, "Buchabbildung: Schnitt durch Indien vom Indischen Ozean bis zum Himalaya. Oben Juni bis Oktober mit Pfeilen vom Meer zum Land, Wolken und Regen. Unten die Zeit des Wintermonsuns mit Pfeilen vom Land zum Meer.", "S. 29, M4",
                 auftrag(2, "<b>Überprüfe</b> deine Zuordnung mit dem Schnitt. Achte auf die Pfeile und die Wolken.", "●●○ E")))
    return folie("Vergleich", kopfzeile(phase + ", Vergleich", minuten, "zu zweit, selbst prüfen"), "Sommer- und Wintermonsun", R.reiter((("Zuordnen", inhalt), ("Bilder zum Prüfen", bilder))) if schnitt_ else inhalt, "ge-dicht")


def merksatz(minuten, phase, frage=R.FRAGE):
    return folie("Merksatz", kopfzeile(phase + ", Merksatz", minuten, "allein, dann zu zweit"), "Unsere Frage beantworten", frage + auftrag("→", "<b>Ergänze</b> den Merksatz. <b>Beantworte</b> danach mit ihm unsere Frage.", "●●○ E") +
                 '<p class="mo-satz">Der Monsun ist ein %s, der im Jahr seine %s wechselt. Im Sommer weht er vom %s zum Land und bringt %s. Im Winter weht er vom Land zum Meer. Dann ist es %s.</p>' % tuple(R.luecke("Lücke %d" % (i + 1), 170) for i in range(5)) +
                 R.kurz("Der Monsun ist ein <b>Wind</b>, der im Jahr seine <b>Richtung</b> wechselt. Im Sommer weht er vom <b>Meer</b> zum Land und bringt <b>Regen</b>. Im Winter weht er vom Land zum Meer. Dann ist es <b>trocken</b>.", "Merksatz zeigen"), "ge-dicht mo-gross")


BAUER = "<b>Fertig?</b> <b>Beurteile</b>, was ein Bauer in Indien tun kann, wenn der Regen in einem Jahr zu spät kommt."


def diagramm(minuten, form, fertig=BAUER, extra=False):
    svg = R.saeulen(MUMBAI, 900, 100, "Säulendiagramm Mumbai: Niederschlag je Monat, von Juni bis September fällt fast der ganze Regen.", 600, 400)
    inhalt = tafel(auftrag("a", "<b>Beschreibe</b>, in welchen Monaten es in Mumbai regnet.", "●●○ E") + auftrag("b", "<b>Erkläre</b> mit dem Monsun, warum es dann so viel regnet.", "●●○ E") + R.schreib("Antwort", "Antwort", 96), svg,
                   '<p class="pr-tipp">Mumbai, Niederschlag je Monat. Tippe eine Säule an, dann steht ihr Wert dran. Eigene Zeichnung nach gerundeten Näherungswerten.</p>',
                   '<p class="pr-hilfe"><b>Satzbausteine:</b> Es regnet von … bis … · Im Sommer weht der … · Deshalb …</p><div style="height:12px"></div>' + auftrag("+", fertig, "●●● F"))
    if extra:
        cherra = R.saeulen(CHERRAPUNJI, 3000, 500, "Säulendiagramm Cherrapunji: Von Mai bis September fallen jeden Monat über 1000 mm, im Juni und Juli über 2000 mm.", 600, 400)
        inhalt = R.reiter((("Mumbai", inhalt), ("M3 Cherrapunji", tafel(auftrag("c", "<b>Vergleiche</b> Cherrapunji mit Mumbai. <b>Erkläre</b> den Unterschied mit der Lage am Gebirge (Karte M2).", "●●● F") +
            '<p class="ge-text">Cherrapunji liegt in Indien, 1313 m über dem Meer. Im Jahr fallen dort fast 11&nbsp;000&nbsp;mm Niederschlag.</p><p class="pr-tipp">Achte auf die Skala: Sie geht bis 3000 mm, in Mumbai nur bis 900 mm.</p>' +
            buchbild("M3 im Buch", "s29-m5-cherrapunji", 447, 640, "Buchabbildung: Klimadiagramm Cherrapunji, Indien, 1313 m über dem Meer. Jahresniederschlag fast 11 000 mm.", "S. 29, M5"), cherra, R.nachweis("Eigene Zeichnung, Mittelwerte auf 10 mm gerundet. Daten: " + GHCN), "")), ("Tipp: Klimadiagramm lesen", KLIMATIPP)))
    return folie("Diagramm", kopfzeile("Transfer, Klimadiagramm Mumbai", minuten, form), "Der Monsun im Diagramm", inhalt, "ge-dicht")


def schluss(auftrag_, feld):
    return folie("Exit-Ticket", kopfzeile("Reflexion, Exit-Ticket", 4, "allein"), "Was kann ich jetzt?", selbst(("Ich kann <b>beschreiben</b>, wie der Monsun im Sommer und im Winter weht.", "Ich kann <b>erklären</b>, warum der Südwestmonsun Regen bringt.", "Ich kann ein Klimadiagramm <b>auswerten</b> und die Regenzeit <b>erkennen</b>.")) +
                 '<div style="height:18px"></div>' + auftrag_ + R.schreib(feld, "Hier schreiben", 90), "ge-dicht")


VERMUTE = auftrag("→", "Der Regenbringer kommt in diesem Jahr viel zu spät. <b>Vermute</b>, was in Indien passiert.", "●●○ E")
