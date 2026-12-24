#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, „Kurzsichtigkeit“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, selbst, titel, folie, loesung, qr, bild  # noqa: E402

B = "../../bilder/"
G = R.GARDEN
AUGE = G + "auge/schnitt.webp"


def auge(lang, brille, alt):
    """Schnitt durch das Auge mit Strahlengang. lang = hinterer Teil gestreckt (zu langes Auge), brille = Zerstreuungslinse davor"""
    netz = 815 + (106 if lang else 0)
    hinten = '<svg x="420" y="0" width="%d" height="1000" viewBox="420 0 740 1000" preserveAspectRatio="none">%s</svg>' % (740 * (1.268 if lang else 1), R.svgbild(AUGE, 1160, 1000))
    vorn = '<svg x="0" y="0" width="421" height="1000" viewBox="0 0 421 1000" preserveAspectRatio="none">%s</svg>' % R.svgbild(AUGE, 1160, 1000)
    if brille:
        oben = [(-420, 418), (-190, 418), (50, 396), (265, 424), (netz, 500)]
    else:
        oben = [(-420, 408), (50, 408), (265, 432), (815, 500)]
    if lang and not brille:
        oben.append((netz, 513))
    unten = [(x, 1000 - y) for x, y in oben]
    p = lambda l: " ".join("%d,%d" % q for q in l)
    licht = ('<polygon points="%s %s" style="fill:#F7C948;opacity:.34"/><polyline points="%s" class="ku-strahl"/><polyline points="%s" class="ku-strahl"/>' % (p(oben), p(unten[::-1]), p(oben), p(unten)))
    glas = ('<path d="M-236 300 H-144 Q-196 500 -144 700 H-236 Q-184 500 -236 300Z" style="fill:#CFE7EE;fill-opacity:.85;stroke:#2F6F7E;stroke-width:9"/>' if brille else "")
    punkt = netz if brille or not lang else 815
    return R.grafik("-420 60 1760 880", alt, vorn + hinten + glas + licht + '<circle cx="%d" cy="500" r="24" style="fill:#A8452E;stroke:#fff;stroke-width:7"/>' % punkt)


STIL = """<style>
.pr-titel-foto img { object-fit: contain !important; background: #fff; }
.ku-strahl { fill: none; stroke: #B7770A; stroke-width: 10; stroke-linejoin: round; }
.ku-drei { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 22px; margin-bottom: 18px; }
.ku-drei figure { margin: 0; padding: 14px 14px 10px; background: #fff; }
.ku-drei figcaption { margin-top: 8px; font-size: 22px; font-weight: 700; color: var(--color-ink); text-align: center; }
.ku-klasse { position: relative; width: 800px; }
.ku-klasse img { display: block; width: 100%; height: auto; }
.ku-raster { display: grid; grid-template-columns: 800px minmax(0, 1fr); grid-gap: 32px; -webkit-align-items: center; align-items: center; }
.ku-paar { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 20px; }
</style>
"""


def linse(d, name):
    return ('<figure style="margin:0;background:#fff;padding:12px;text-align:center"><svg class="pr-grafik" viewBox="0 0 260 210" role="img" aria-label="%s">'
            '<path d="%s" style="fill:#CFE7EE;stroke:#2F6F7E;stroke-width:4"/></svg><figcaption style="font-size:20px;color:var(--color-ink)">%s</figcaption></figure>' % (name, d, name))


FOLIEN = [
    titel(R.PHASE, "Kurz&shy;sichtigkeit", "Themenfeld 3.6, Nr. 4", R.FOTOS.figur("brille", "Eine schwarze Brille mit klaren Gläsern.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Der Weg des Lichts",
          auftrag(1, "<b>Ordne</b> die Teile in der Reihenfolge, in der das Licht sie erreicht.") + wort(["Netz-haut", "Lin-se", "Horn-haut", "Pu-pil-le", "Glas-kör-per"]) +
          auftrag(2, "<b>Beschreibe</b> das Bild auf der Netzhaut mit zwei Merkmalen.") + R.VORLESEN + loesung("1 Hornhaut → Pupille → Linse → Glaskörper → Netzhaut. 2 klein und auf dem Kopf.")),

    folie("Impuls", kopfzeile("Impuls", 3, "alle, erst still schauen"), "So sieht Mia ohne Brille",
          '<div class="ku-raster"><div class="ku-klasse">' + R.FOTOS.img("klasse", "Blick aus der letzten Reihe: Das Buch auf dem Tisch ist scharf. Die Tafel vorn ist so unscharf, dass man nichts lesen kann.") +
          '</div><div><p class="pr-gross" style="font-size:30px">Mia sitzt in der letzten Reihe.</p><p class="pr-gross pr-sonne" style="font-size:30px">Ihr Handy und ihr Buch liest sie ohne Probleme. <b>Ganz scharf.</b></p><p class="pr-nachweis" style="position:static;margin-top:14px">' + R.FOTOS.nachweis("klasse") + '</p></div></div>', "pr-dunkel"),

    fragenfeld(2, ["Was fällt euch auf?", "Was ist bei Mia anders als bei anderen?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 15, "zu zweit, ein Gerät"), "Wo treffen sich die Strahlen?",
          '<div class="pr-qr-raster"><div>' + auftrag(1, "<b>Beschreibe</b> den Strahlengang im Normalauge (Aufgabe 1).", "●○○") + auftrag(2, "<b>Untersuche</b>: Verändere immer nur einen Regler. Wo liegt der Bündelpunkt (Aufgabe 2)?", "●○○") +
          auftrag(3, "<b>Erkläre</b> zwei Ursachen für Kurzsichtigkeit (Aufgabe 3).", "●●○") + auftrag(4, "<b>Vergleiche</b>, wie ein kurzsichtiges Auge nahe und ferne Dinge sieht (Aufgabe 6).", "●●●") +
          '<p class="pr-hilfe">Der <b>Bündelpunkt</b> ist der Punkt, an dem sich die Lichtstrahlen treffen.</p></div>' + qr(R.ORDNER + "kurzsichtigkeit/", "Simulation im Portal") + '</div>'),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 7, "zu zweit"), "Welche Brille hilft?",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Teste</b> beide Brillen am zu langen Auge (Aufgabe 4).", "●○○") + auftrag(2, "<b>Begründe</b>, warum diese Brille hilft (Aufgabe 5).", "●●○") +
          '<p class="pr-hilfe">Die Brille lenkt die Lichtstrahlen …<br>Dadurch rückt der Bündelpunkt nach …<br>Er liegt dann auf …</p>' + wort(["Zer-streu-ungs-lin-se", "Sam-mel-lin-se", "Di-op-trie", "Bün-del-punkt"]) +
          '</div><div class="ku-paar">' + linse("M92 14 H168 Q118 105 168 196 H92 Q142 105 92 14Z", "Zerstreuungslinse: in der Mitte dünn") + linse("M130 14 Q186 105 130 196 Q74 105 130 14Z", "Sammellinse: in der Mitte dick") + '</div></div>'),

    folie("Sicherung", kopfzeile("Sicherung", 8, "alle, ins Heft"), "Kurzsichtigkeit und Brille",
          '<div class="ku-drei"><figure>' + auge(False, False, "Normalauge: Die Lichtstrahlen treffen sich genau auf der Netzhaut.") + '<figcaption>Normalauge</figcaption></figure><figure class="pr-schritt" data-s="1">' +
          auge(True, False, "Zu langes Auge: Die Lichtstrahlen treffen sich vor der Netzhaut.") + '<figcaption>kurzsichtig: Auge zu lang</figcaption></figure><figure class="pr-schritt" data-s="3">' +
          auge(True, True, "Zu langes Auge mit Zerstreuungslinse: Die Lichtstrahlen treffen sich auf der Netzhaut.") + '<figcaption>mit Zerstreuungslinse</figcaption></figure></div>'
          '<p class="pr-schritt pr-merk" data-s="2" style="margin-bottom:14px">Kurzsichtig: Der Bündelpunkt liegt <b>vor</b> der Netzhaut. Ferne Dinge sind unscharf.</p>'
          '<p class="pr-schritt pr-merk" data-s="4">Eine <b>Zerstreuungslinse</b> (minus) lenkt das Licht auseinander. Der Bündelpunkt rückt nach hinten auf die Netzhaut.</p>'
          '<p class="pr-nachweis">Eigene Zeichnung, vereinfacht. Roter Punkt = Bündelpunkt.</p>', "", "data-aufbau data-einfach"),

    folie("Transfer", kopfzeile("Transfer", 4, "allein, dann zu zweit"), "Wie gut ist unser Modell?",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Vergleiche</b> die Simulation mit einem echten Auge. Nenne einen Unterschied.", "●●○") + auftrag(2, "<b>Erläutere</b>, warum das Modell trotzdem hilft, Kurzsichtigkeit zu erklären.", "●●●") +
          '<p class="pr-hilfe">Lies die Quellenzeile unter M1 in der Simulation.</p></div><figure class="pr-foto">' + bild(G + "auge/modell.webp", 1920, 1080, "Räumliches Modell eines Auges mit Muskeln, Adern und Sehnerv.") + '<figcaption>So viel steckt im echten Auge. Eigenes 3D-Modell.</figcaption></figure></div>'),

    folie("Reflexion", kopfzeile("Reflexion", 3, "allein, Zettel"), "Exit-Ticket",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' + auftrag(1, "<b>Erkläre</b> Mia in zwei Sätzen, warum sie die Tafel unscharf sieht.") + '<p class="pr-tipp">Neue Fragen kommen auf die Lernlandkarte.</p>'),
]

R.zeige("kurzsichtigkeit-stunde", "Kurzsichtigkeit (Bio 9)", "Präsentation Biologie Klasse 9: Wie Kurzsichtigkeit entsteht und welche Brille hilft.", FOLIEN, stil=STIL)
