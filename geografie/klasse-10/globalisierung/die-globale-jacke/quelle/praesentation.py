#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 10, Die globale Jacke. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, selbst, titel  # noqa: E402

STIL = """
.gj-etikett { width: 440px; box-sizing: border-box; margin: 6px 0 24px; padding: 22px 28px 20px; border: 3px solid #cfc9b4; background: #fffdf5; color: #1d2e28; font-size: 28px; line-height: 1.45; -webkit-transform: rotate(-2deg); transform: rotate(-2deg); }
.gj-etikett::before { content: ""; display: block; width: 22px; height: 22px; margin: -8px auto 6px; border: 3px solid #cfc9b4; border-radius: 50%; background: var(--color-tinte); }
.gj-etikett b { display: block; font-size: 36px; line-height: 1.25; }
.gj-etikett small { font-size: 16px; }
.gj-m2 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 14px 16px; }
.gj-m2 > div { background: var(--color-paper-2); }
.gj-m2 img { display: block; width: 100%; height: 118px; object-fit: cover; }
.gj-m2 p { margin: 0; padding: 7px 12px 10px; font-size: 19px; line-height: 1.32; }
.gj-m2 b { margin-right: 6px; font-size: 24px; }
.gj-karte { width: 960px; margin: -6px auto 0; }
.gj-karte svg { display: block; width: 100%; height: auto; }
.gj-karte .pr-s { opacity: 0; }
.gj-karte .pr-s.an { opacity: 1; }
.gj-karte path { fill: none; stroke: #8a1f10; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 1; stroke-dashoffset: 1; }
.gj-karte .pr-s.an path { stroke-dashoffset: 0; -webkit-transition: stroke-dashoffset 1.2s; transition: stroke-dashoffset 1.2s; }
.gj-karte .pr-s.an .lang { -webkit-transition-duration: 3.5s; transition-duration: 3.5s; }
.gj-karte circle { fill: #8a1f10; stroke: #fff; stroke-width: 5; }
.gj-karte text { font: 700 38px Andika, sans-serif; fill: #fff; }
.gj-karte .ort { fill: #1d2e28; stroke: #fff; stroke-width: 8; paint-order: stroke; }
.gj-schritte { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 6px 12px; margin-top: 10px; }
.gj-schritte p { max-width: none; margin: 0; padding: 4px 10px; height: 100%; box-sizing: border-box; background: var(--color-paper-2); font-size: 18px; line-height: 1.3; }
.gj-schritte i { font-style: normal; font-weight: 700; color: #1F6A19; }
.gj-geld .ub-zahl { min-height: 74px; }
.gj-geld .ub-minus { top: auto; bottom: 0; }
.gj-geld .ub-zahl { padding-right: 46px; }
.gj-geld .ub-anz { float: left; min-width: 54px; }
.gj-geld .ub-zahl > span:last-child { display: block; padding-top: 14px; }
.gj-geld img { display: block; width: 100%; height: 92px; object-fit: cover; }
"""
M2 = (("A", 6, "Die Jacke wird getragen, in Berlin, oft viele Monate lang."), ("B", 1, "Aus Garn wird Stoff gewebt. Das passiert zum Beispiel in China."), ("C", 4, "Ein Container-Schiff bringt die Jacken von Chittagong nach Hamburg."), ("D", 2, "Der Stoff wird gefärbt, zum Beispiel in China."),
      ("E", 0, "Baumwolle wächst auf Feldern, zum Beispiel in Indien."), ("F", 3, "Näherinnen nähen die Jacke zusammen, in Bangladesch."), ("G", 5, "Die Jacke hängt in einem Geschäft in Berlin. Käufer sind Menschen in Europa."), ("H", 7, "Die alte Jacke kommt in einen Altkleider-Container."))
SCHRITTE = (("Baumwolle anbauen", "Indien", ""), ("Garn spinnen, Stoff weben", "China", ""), ("Stoff färben", "China", ""), ("Jacke nähen", "Bangladesch", "Konzern bestellt"), ("Transport per Schiff", "Chittagong → Hamburg", "Container"), ("Verkauf im Geschäft", "Berlin", "Käufer in der Triade"), ("Tragen", "Berlin", ""), ("Altkleider", "Berlin, dann ?", ""))


def bild(i):
    return R.FOTOS.img(R.STATIONEN[i][1], R.STATIONEN[i][2])


def punkt(o):
    """Länge und Breite in Kartenpunkte. Ausschnitt der Karte: 14° West bis 128° Ost, 57° bis 5° Nord"""
    return (o[0] + 14) / 142 * 2240, (57 - o[1]) / 52 * 820


def weg(orte, lang=False):
    return '<path%s pathLength="1" d="M%s"/>' % (' class="lang"' if lang else "", "L".join("%.0f %.0f" % punkt(o) for o in orte))


def bogen(a, b, hoch=90):
    (x, y), (u, v) = punkt(a), punkt(b)
    return '<path pathLength="1" d="M%.0f %.0fQ%.0f %.0f %.0f %.0f"/>' % (x, y, (x + u) / 2, min(y, v) - hoch, u, v)


def marke(nr, o, ort="", dx=0, dy=-46, anker="middle"):
    x, y = punkt(o)
    return '<circle cx="%.0f" cy="%.0f" r="30"/><text x="%.0f" y="%.0f" text-anchor="middle">%s</text>' % (x, y, x, y + 13, nr) + ('<text class="ort" x="%.0f" y="%.0f" text-anchor="%s">%s</text>' % (x + dx, y + dy, anker, ort) if ort else "")


INDIEN, WEBEN, FAERBEN, DHAKA, HAFEN, HAMBURG, BERLIN = (74, 21.5), (119.5, 31), (112, 24.5), (90, 24.6), (91.8, 21.6), (9.2, 54), (15, 51.3)
SEEWEG = (HAFEN, (90, 15), (82.5, 6.6), (79.5, 6), (72, 8.5), (52, 13), (45, 12), (43.2, 12.8), (41, 16.5), (37.5, 22), (34, 27.5), (32.5, 30.2), (32.3, 31.6), (25, 33.8), (15, 35.6), (11, 37.6), (4, 37.6), (-3, 36), (-6.5, 36), (-10, 37.5), (-10, 43.5), (-6, 48.5), (-1, 50), (1.8, 51.2), (4, 53), (7.5, 54.2), HAMBURG)


def g(s, html):
    return '<g class="pr-s" data-s="%d">%s</g>' % (s, html)


KARTE = ('<div class="gj-karte"><svg viewBox="0 40 2240 780" role="img" aria-label="Karte: Der Weg der Jacke von Indien über China und Bangladesch, mit dem Schiff durch den Suezkanal nach Hamburg und Berlin"><image href="../../bilder/weg-der-jacke.webp" width="2240" height="820"/>' +
         g(1, marke(1, INDIEN, "Indien", 0, 74)) + g(2, bogen(INDIEN, WEBEN, 130) + marke(1, INDIEN) + marke(2, WEBEN, "China", 0)) + g(3, bogen(WEBEN, FAERBEN, 0) + marke(2, WEBEN) + marke(3, FAERBEN)) + g(4, bogen(FAERBEN, DHAKA, 60) + marke(3, FAERBEN) + marke(4, DHAKA, "Bangladesch", 6)) +
         g(5, weg(SEEWEG, True) + marke(5, (62, 10.6), "Container-Schiff", 0) + marke(4, DHAKA) + '<text class="ort" x="%.0f" y="%.0f" text-anchor="end">Hamburg</text>' % (punkt(HAMBURG)[0] - 22, punkt(HAMBURG)[1] + 52)) + g(6, weg((HAMBURG, BERLIN)) + marke(6, BERLIN, "Berlin", 44, 14, "start")) + '</svg></div>')

FOLIEN = [
    titel(R.PHASE, "Die globale Jacke", "Woher kommt, was wir tragen?", R.FOTOS.figur("schiff", "Containerschiff von oben auf dem Meer", "Containerschiff auf dem Weg.", "pr-titel-foto")).replace("Woher kommt, was wir tragen?", "Von der Baumwolle bis zum Altkleider-Container"),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Stimmt das?", auftrag(1, "<b>Entscheide</b> bei jeder Aussage: Stimmt sie oder nicht?", "●●○ D–E") + R.aussagen((
        ("Zur Triade gehören Nordamerika, Europa und Ostasien.", True, ""), ("Der Container hat den Transport von Waren teurer gemacht.", False, ""), ("Ein Smartphone entsteht in einem einzigen Land.", False, ""), ("Auf einer Klimakonferenz entscheidet ein Staat allein für alle.", False, ""))) + R.STILL, "ge-dicht"),

    folie("Landkarte", kopfzeile("Rückblick", 9, "zu zweit, dann alle"), "Unsere Landkarte der Globalisierung", R.landkarte(1, "<b>Ordne</b> jede Karte einem Feld zu und <b>begründe</b> deine Entscheidung.", "●●○ E–F", ("Triade", "Container", "Konzerne", "Netz am Smartphone", "Klimakonferenz COP31")) +
          '<div style="height:12px"></div>' + auftrag(2, "<b>Beschreibe</b>, was dir an der Verteilung der Karten auffällt.", "●●○ E"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Eine Jacke im Laden", R.zwei('<div class="gb-foto" style="width:262px;margin-left:70px">%s</div>' % R.FOTOS.img("jacke", "Dunkelgrüne Baumwolljacke mit braunem Kragen"),
          '<div class="gj-etikett"><b>Made in Bangladesch</b>100 % Baumwolle<br>Preis: 49,99 €<br><small>Beispiel-Etikett, gestaltet für diese Stunde</small></div>' + auftrag(1, "<b>Beschreibe</b>, was du siehst. Sammle Beobachtungen.", "●○○ D") + R.nachweis("jacke"), "440px minmax(0,1fr)"), "pr-dunkel ge-dicht"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Wie passt die Jacke zu unserer Landkarte?", "Welche Frage stellt sich euch?"]),

    folie("M2", kopfzeile("Erarbeitung, Material", 2, "lesen"), "M2: Acht Stationen einer Jacke", '<div class="gj-m2">' + "".join('<div>%s<p><b>%s</b>%s</p></div>' % (bild(i), b, t) for b, i, t in M2) + '</div><p class="pr-tipp" style="font-size:16px">Beispielkette, gestaltet für die Stunde. Echte Wege sind verschieden und oft unbekannt. Länder und Fotos sind Beispiele. Ein Etikett nennt nur das Land der letzten Produktionsstation.</p>' + R.nachweis(*(s[1] for s in R.STATIONEN)), "ge-dicht"),

    folie("Aufträge", kopfzeile("Erarbeitung", 15, "zu zweit, Arbeitsblatt"), "Die Produktionskette der Jacke", R.zwei(auftrag(1, "<b>Ordne</b> die Stationen A bis H in der richtigen Reihenfolge (Aufgabe 2).", "●●○ D–E") + auftrag(2, "<b>Beschreibe</b> zu jeder Station in einem Satz, was dort passiert (Aufgabe 3).", "●●○ E") +
          auftrag(3, "<b>Verknüpfe</b> die Kette mit unserer Landkarte: Markiere, wo du Container, Konzern und Triade wiederfindest (Aufgabe 4).", "●●● F–G") + '<p class="pr-tipp" style="margin-top:18px;font-size:20px"><b>Tipp:</b> Lies zuerst die Etikett-Angabe in M1. Beginne mit dem Rohstoff. Du darfst dir M2 vorlesen lassen.</p>',
          '<p class="pr-hilfe"><b>Wortspeicher</b><br>Pro-duk-ti-ons-ket-te · Roh-stoff · Sta-ti-on · Näh-be-trieb · Con-tai-ner · Kon-zern</p><p class="pr-hilfe"><b>Satzbausteine</b><br>Zuerst … · Danach … · Am Ende … · Hier erkenne ich … wieder, weil …</p>', "minmax(0,1fr) 470px"), "ge-dicht"),

    folie("Weg der Jacke", kopfzeile("Sicherung, Tafelbild", 3, "alle"), "So entsteht die Jacke", KARTE + '<div class="gj-schritte ub-raster-2">' + "".join('<div class="pr-schritt" data-s="%d"><p><i>%d</i> <b>%s</b><br>%s%s</p></div>' % (i + 1, i + 1, n, o, " · <i>%s</i>" % z if z else "") for i, (n, o, z) in enumerate(SCHRITTE)) + '</div>', "ge-dicht gj-tafel", "data-aufbau data-einfach"),

    R.merksatz(3, "allein", "Eine Jacke entsteht in mehreren {Ländern}. Alle Stationen zusammen heißen {Produktionskette}. Das Etikett nennt nur das Land der {letzten Station}.", ("letzten Station", "Ländern", "Klimazonen", "Produktionskette", "ersten Station"), vorn=R.FRAGE),

    folie("Vermutung", kopfzeile("Reflexion, Vermutung", 2, "allein"), "Wo bleibt das Geld?", auftrag(1, "Die Jacke kostet 49,99 €. <b>Stelle</b> eine Vermutung <b>auf</b>: An welcher Station bleibt das meiste Geld? Tippe an.", "●●● G") + '<div class="gj-geld">' +
          R.stimmen(("Baumwolle anbauen", "Spinnen, Weben, Färben", "Nähen", "Transport", "Marke und Geschäft", "Altkleider"), 3, [bild(i) for i in (0, 1, 3, 4, 5, 7)]) + '</div><p class="pr-hilfe"><b>Schreibe</b> eine Begründung ins Heft. Wir prüfen eure Vermutungen in der nächsten Stunde.</p>' + R.nachweis("feld", "weben", "naehen", "schiff", "laden", "altkleider"), "ge-dicht"),

    folie("Ich kann", kopfzeile("Reflexion", 1, "allein"), "Was kann ich schon?", '<p class="pr-tipp" style="margin:0 0 14px">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' + selbst(("Ich kann <b>beschreiben</b>, welche Stationen eine Jacke durchläuft.", "Ich kann <b>verknüpfen</b>, wo Container, Konzern und Triade in der Kette vorkommen.")), "ge-dicht"),
]

R.zeige("die-globale-jacke", "Die globale Jacke (Geo 10)", "Präsentation Geografie Klasse 10: Die Produktionskette einer Jacke ordnen und mit der Globalisierung verknüpfen.", FOLIEN, STIL)
