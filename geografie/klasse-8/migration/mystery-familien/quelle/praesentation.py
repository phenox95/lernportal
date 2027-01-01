#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 8, Mystery Zwei Familien. Schreibt ../praesentation/index.html
Die beiden Familienbilder (../bild-land-1.webp, ../bild-land-2.webp) sind KI-generiert und zeigen erfundene Familien."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, loesung, qr, selbst, titel  # noqa: E402,F401
from praes_garden import bild  # noqa: E402

STIL = """
.my-paar h3 { margin: 10px 0 0; font-size: 30px; color: var(--color-tinte-kopf); }
.my-paar img { display: block; width: 100%; height: auto; }
.my-zeit { margin: 0 0 4px; font-size: 26px; color: var(--color-tinte-ink); }
.my-zahl { margin: 0; font: 700 46px/1.2 Andika, sans-serif; color: var(--color-sonne); }
.my-kinder { display: block; height: 104px; margin: 6px 0 16px; }
"""
KIND = '<circle cx="20" cy="13" r="11"/><path d="M8 28h24a5 5 0 0 1 5 5v24a4 4 0 0 1-8 0V38h-1v58a5 5 0 0 1-7 0V68h-2v28a5 5 0 0 1-7 0V38h-1v19a4 4 0 0 1-8 0V33a5 5 0 0 1 5-5z"/>'


def kinder(zahl, name):
    """Kinder je Frau als Figuren, die letzte nur zum Teil gefüllt"""
    n = int(zahl) + 1
    f = "".join('<g transform="translate(%d 2)" fill="none" stroke="#8fb58a" stroke-width="1.5">%s</g>' % (i * 52, KIND) for i in range(n))
    voll = "".join('<g transform="translate(%d 2)">%s</g>' % (i * 52, KIND) for i in range(n))
    breite = int(zahl) * 52 + (zahl - int(zahl)) * 38 + 1
    return ('<svg class="my-kinder" viewBox="0 0 %d 104" role="img" aria-label="%s Kinder je Frau"><defs><clipPath id="%s"><rect x="0" y="0" width="%.1f" height="104"/></clipPath></defs>%s<g fill="#E8A317" clip-path="url(#%s)">%s</g></svg>' % (n * 52, str(zahl).replace(".", ","), name, breite, f, name, voll))


FOLIEN = [
    titel(R.PHASE, "Mystery:<br>Zwei Familien", "Ein Fall für eure Gruppe", R.FOTOS.figur("lupe-akte", "Eine Lupe liegt auf einem Blatt mit einer Tabelle.", "", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:84px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Raten und Wachstum", auftrag(1, "<b>Berechne</b> das natürliche Wachstum. Geburtenrate 34 ‰, Sterberate 8 ‰.", "●○○ D") + auftrag(2, "<b>Erkläre</b> in einem Satz: Wächst das Land oder schrumpft es? Warum?", "●●○ E") +
          '<p class="pr-hilfe"><b>Tipp:</b> Geburtenrate minus Sterberate.</p>' + R.VORLESEN + loesung("34 − 8 = 26 ‰. Das Land wächst, weil mehr Menschen geboren werden, als sterben.", "Lösung zeigen")),

    folie("Impuls", kopfzeile("Impuls", 3, "alle"), "Zwei Familien", '<div class="pr-halb my-paar"><div>' + bild("../bild-land-1.webp", 1280, 720, "Land 1: eine Familie mit zwei Erwachsenen und fünf Kindern vor einem Backsteinhaus, dahinter Mais- und Hirsefelder") + '<h3>Land 1</h3></div><div>' +
          bild("../bild-land-2.webp", 1280, 720, "Land 2: eine Familie mit zwei Erwachsenen und einem Kind vor einem Wohnhaus in einer Stadtstraße im Herbst") + '<h3>Land 2</h3></div></div><p class="pr-nachweis ge-fest">Bilder: KI-generiert. Erfundene Familien, keine echten Personen.</p>', "pr-dunkel ge-dicht"),

    fragenfeld(2, R.IMPULSE),

    folie("Die Akte", kopfzeile("Erarbeitung 1, Mystery", 8, "Gruppe"), "Die Akte", '<div class="pr-qr-raster"><div>' + auftrag(1, "<b>Ordne</b> die 14 Hinweise in Gruppen. <b>Schreibe</b> zu jeder Gruppe eine Überschrift.", "●●○ E") +
          '<p class="ge-text" style="margin-top:20px">Öffnet das Mystery am Handy oder Tablet: Scannt den Code.<br>Oder: Portal, Geografie, Klasse 8, „Mystery: Zwei Familien“.</p><p class="pr-hilfe"><b>Tipp:</b> Lest die Hinweise laut vor. Lest zuerst das Beispiel zu den Überschriften.</p></div>' + qr("geografie/klasse-8/migration/mystery-familien/", "Mystery öffnen") + '</div>', "ge-dicht"),

    folie("Erklären", kopfzeile("Erarbeitung 2, Mystery", 5, "Gruppe"), "Warum haben die Familien verschieden viele Kinder?", R.zwei(auftrag(1, "<b>Erkläre</b> mit mindestens zwei Gruppen aus eurer Akte, warum Familie A mehr Kinder hat als Familie B.", "●●○ E") +
          '<p class="pr-hilfe"><b>Satzbausteine:</b> Familie A hat mehr Kinder, weil … · Das passt zusammen mit … · Dagegen gilt in Land 2: …</p><p class="pr-hilfe"><b>Wortspeicher:</b> Ge-burts-ra-te · Ster-be-ra-te · Kin-der-sterb-lich-keit · Al-ters-vor-sor-ge · Bil-dung</p>',
          bild("../bild-land-1.webp", 1280, 720, "Familie A in Land 1").replace("<img", '<img style="display:block;width:100%;height:auto"') + '<p class="pr-tipp" style="margin:4px 0 12px"><b>Familie A</b>, Land 1</p>' + bild("../bild-land-2.webp", 1280, 720, "Familie B in Land 2").replace("<img", '<img style="display:block;width:100%;height:auto"') +
          '<p class="pr-tipp" style="margin:4px 0 0"><b>Familie B</b>, Land 2</p><p class="pr-nachweis ge-fest" style="margin-top:4px">Bilder: KI-generiert. Erfundene Familien.</p>', "minmax(0,1fr) 370px"), "ge-dicht"),

    folie("Urteil", kopfzeile("Urteil", 2, "Gruppe"), "Der Fall wird abgeschlossen", auftrag(2, "<b>Beurteile</b>: Welche Gruppe erklärt die Kinderzahl am besten? <b>Wähle</b> eine Gruppe und <b>begründe</b> mit einem Hinweis.", "●●○ E") + '<p class="pr-hilfe" style="margin:0 0 28px"><b>Satzbaustein:</b> Ich wähle …, weil Hinweis … zeigt, dass …</p>' +
          auftrag(3, "<b>Schließt</b> den Fall am Gerät <b>ab</b>: Tippt auf „Fall abschließen“.", "●○○ D")),

    folie("Wendung", kopfzeile("Wendung", 3, "alle"), "Neue Akte aus dem Archiv", R.zwei(
        '<div class="pr-schritt" data-s="1"><p class="my-zeit">Deutschland um 1875</p></div><div class="pr-schritt" data-s="2"><p class="my-zahl">5,4 Kinder je Frau</p>' + kinder(5.4, "k1") + '</div><div class="pr-schritt" data-s="3"><p class="my-zeit">Deutschland heute (2025)</p></div><div class="pr-schritt" data-s="4"><p class="my-zahl">1,32 Kinder je Frau</p>' + kinder(1.32, "k2") +
        '</div><div class="pr-schritt" data-s="5">' + auftrag(4, "<b>Erkläre</b> in einem Satz: Was bedeutet das für die Frage vom Anfang?", "●●○ E") + '</div>',
        R.foto("alte-fotos", "Alte Schwarz-Weiß-Fotos und Schlüssel auf einem Holztisch.") + '<p class="pr-tipp">Alte Familienfotos (Symbolbild)</p>' + R.nachweis("alte-fotos") + '<p class="pr-nachweis ge-fest">Zahlen: Statista (Gesamtfertilitätsrate Deutschland 1800 bis 2020), Statistisches Bundesamt 2025. Gerundet.</p>', "minmax(0,1fr) 420px"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    R.merksatz(6, "alle, Heft", "Familien bekommen viele Kinder, wenn viele Kinder {sterben}, wenn Kinder {arbeiten} und im Alter {helfen} müssen und wenn Mütter wenig {Bildung} haben. Ändert sich das, sinkt die {Geburtenrate}.", ("sterben", "arbeiten", "helfen", "Bildung", "Geburtenrate", "Vulkane", "Strände"), loesen=False),

    folie("Ausblick", kopfzeile("Reflexion, Ausblick", 6, "allein"), "Neue Akte (offen)", '<p class="pr-gross">Und wenn ein Land sehr wenige Kinder hat? Was ändert sich dann für die Menschen dort?</p><p class="pr-tipp" style="margin:0 0 14px">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' +
          selbst(("Ich kann <b>erklären</b>, warum Familien verschieden viele Kinder haben.",)) + '<div style="height:18px"></div>' + auftrag(1, "<b>Formuliere</b> auf dem Exit-Ticket eine Frage für das neue Jahr. Sie kommt an die Fragenwand.", "●●○ E"), "ge-dicht"),
]

R.zeige("mystery-familien", "Mystery: Zwei Familien (Geo 8)", "Präsentation Geografie Klasse 8: Mit Hinweisen erklären, warum Familien verschieden viele Kinder haben.", FOLIEN, STIL)
