#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, „Bau der Nervenzelle“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, selbst, titel, folie, loesung, qr, bild  # noqa: E402

B = "../../bilder/"
G = R.GARDEN

# Bein (Gray 1918) liegend: Hüfte links, Fuß rechts. Eine einzige Faser läuft im gelben Ischiasnerv bis zum Fuß.
FASER = "M112 78 L140 77 L200 82 L260 85 L300 81 L360 66 L420 60 L470 56 L520 54 L580 57 L640 60 L700 56 L750 53 L780 46 L820 41 L860 35 L900 29 L945 18"
BEIN = R.grafik("40 -132 930 206", "Ein Bein liegend, mit gelb gezeichneten Nerven. Eine rote Linie wächst von der Hüfte bis zum Fuß: eine einzige Nervenzelle, länger als 1 Meter.",
                '<rect x="40" y="-132" width="930" height="206" style="fill:#fff"/><svg x="40" y="-130" width="930" height="132" viewBox="40 -130 930 132"><g transform="rotate(-90)">' + R.svgbild(B + "beinnerv.webp", 208, 1000) + '</g></svg>'
                '<g transform="matrix(1 0 0 -1 0 0)"><path class="nz-faser" d="%s"/></g><circle class="nz-kern" cx="112" cy="-78" r="9"/>'
                '<g class="nz-mass"><path d="M112 26 H945 M112 14 V38 M945 14 V38" style="fill:none;stroke:#111;stroke-width:3"/><text x="528" y="62" class="fett" text-anchor="middle" style="font-size:32px">über 1 m</text></g>' % FASER)

STIL = """<style>
/* Film Nervenzelle, 4,2 s: Die Faser wächst von der Hüfte bis zum Fuß. Grundzustand = ganze Faser */
.nz-faser { fill: none; stroke: #C2331C; stroke-width: 5; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 900; stroke-dashoffset: 0; }
.nz-kern { fill: #C2331C; stroke: #fff; stroke-width: 2; }
.pr-film-an .nz-faser { -webkit-animation: nz-wachsen 4.2s both; animation: nz-wachsen 4.2s both; }
.pr-film-an .nz-mass { -webkit-animation: nz-auf 4.2s both; animation: nz-auf 4.2s both; }
@-webkit-keyframes nz-wachsen { 0%, 14% { stroke-dashoffset: 900; } 84%, 100% { stroke-dashoffset: 0; } }
@keyframes nz-wachsen { 0%, 14% { stroke-dashoffset: 900; } 84%, 100% { stroke-dashoffset: 0; } }
@-webkit-keyframes nz-auf { 0%, 84% { opacity: 0; } 100% { opacity: 1; } }
@keyframes nz-auf { 0%, 84% { opacity: 0; } 100% { opacity: 1; } }
.nz-sicher { display: grid; grid-template-columns: 540px minmax(0, 1fr); grid-gap: 28px; }
.nz-nerv { display: grid; grid-template-columns: 170px minmax(0, 1fr); grid-gap: 20px; -webkit-align-items: center; align-items: center; margin-top: 16px; font-size: 22px; line-height: 1.35; }
.nz-nerv p { margin: 0; font-size: 22px; line-height: 1.35; }
@media (prefers-reduced-motion: reduce) { .nz-faser, .nz-mass { -webkit-animation: none !important; animation: none !important; } }
</style>
"""

TEILE = [("Dendriten", "kurz, stark verzweigt", "nehmen Signale von anderen Zellen auf", (250, 190, 425, 185)), ("Zellkörper", "rund, mit Zellkern", "sammelt die Signale, hält die Zelle am Leben", (190, 850, 350, 590)),
         ("Axon", "lang und dünn, bis über 1 m", "leitet das Signal über weite Strecken", (690, 800, 632, 566)), ("Myelin&shy;scheide", "Hülle um das Axon", "isoliert das Axon, das Signal läuft schneller", (980, 300, 960, 530)),
         ("End&shy;knöpfchen", "verdickte Enden", "geben das Signal an die nächste Zelle weiter", (1680, 860, 1800, 590))]
MODELL = R.grafik("0 80 1920 860", R.ZELLE_ALT, R.ZELLE + "".join('<g class="pr-s" data-s="%d">%s</g>' % (i + 1, R.nummer(x, y, i + 1, zx, zy, 50)) for i, (a, b, c, (x, y, zx, zy)) in enumerate(TEILE)) +
                  '<g class="pr-s" data-s="6"><path d="M560 190 H1500 m-40 -30 l44 30 -44 30" style="fill:none;stroke:#A8452E;stroke-width:14;stroke-linecap:round;stroke-linejoin:round"/><text x="1030" y="160" text-anchor="middle" class="fett" style="font-size:66px">Signalrichtung</text></g>')


def nerv():
    """Querschnitt durch einen Nerv: Bündel mit vielen Axonen, jedes mit Hülle"""
    t = '<circle cx="100" cy="100" r="96" style="fill:#E9D3B4;stroke:#8A6A3C;stroke-width:4"/>'
    for cx, cy, r in ((66, 66, 42), (134, 62, 36), (100, 138, 46), (42, 118, 18), (160, 118, 24)):
        t += '<circle cx="%d" cy="%d" r="%d" style="fill:#F6E6C8;stroke:#A98448;stroke-width:2.5"/>' % (cx, cy, r)
        for i in range(-5, 6):
            for j in range(-5, 6):
                x, y = i * 11 + (j % 2) * 5.5, j * 9.5
                if (x * x + y * y) ** .5 < r - 6:
                    t += '<circle cx="%.1f" cy="%.1f" r="4.4" style="fill:#fff;stroke:#9B8A5A;stroke-width:1"/><circle cx="%.1f" cy="%.1f" r="1.9" style="fill:#C2331C"/>' % (cx + x, cy + y, cx + x, cy + y)
    return R.grafik("0 0 200 200", "Querschnitt durch einen Nerv: mehrere Bündel mit vielen Axonen, jedes mit heller Hülle.", t)


FOLIEN = [
    titel(R.PHASE, "Bau der Nerven&shy;zelle", "Themenfeld 3.6, Nr. 6, Teil 1", '<figure class="pr-titel-foto">%s<figcaption>%s</figcaption></figure>' % (bild(G + "nervenzelle/ganz.webp", 1920, 1080, R.ZELLE_ALT), R.MODELL_HINWEIS)),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Richtig oder falsch?",
          '<p class="pr-satz">„Die Fingerkuppe ist empfindlicher als der Nacken, weil die Haut dort dünner ist.“</p>' + auftrag(1, "<b>Entscheide</b>: richtig oder falsch? <b>Begründe</b> mit einem Satz.") + wort(["Tast-sin-nes-zel-len", "dicht", "Zwei-punkt-schwel-le"]) + R.VORLESEN +
          loesung("Falsch. In der Fingerkuppe liegen viel mehr Tastsinneszellen dicht beieinander. Deshalb ist die Zweipunktschwelle dort klein.")),

    folie("Impuls", kopfzeile("Impuls", 3, "alle, erst still schauen"), "Eine einzige Zelle",
          '<div style="padding:10px;background:#fff">' + BEIN + '</div><p class="pr-gross" style="margin-top:20px">Das ist <b>eine einzige Zelle</b>. Länge: über 1 m.<br><span class="pr-sonne">Zum Vergleich: Eine Hautzelle ist etwa 0,03 mm groß.</span></p>'
          '<p class="pr-nachweis">%s, gedreht, rote Linie ergänzt</p>' % R.FOTOS.nachweis("beinnerv").replace("Foto:", "Zeichnung:"), "pr-dunkel", "data-film"),

    fragenfeld(2, ["Was überrascht euch?", "Was ist anders als bei den Zellen aus Klasse 7?", "Warum könnte diese Zelle so lang sein?", "Was wollt ihr über diese Zelle wissen?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 14, "allein, Vorlesen-Knopf"), "Die Nervenzelle erkunden",
          '<div class="pr-qr-raster"><div>' + auftrag(1, "<b>Erkunde</b> die Nervenzelle im Portal (M1). Tippe jedes Bauteil an und lies den Text.") + auftrag(2, "<b>Beschreibe</b> drei Bauteile in eigenen Worten (Aufgabe 1).", "●○○") +
          auftrag(3, "<b>Ordne</b> jedem Bauteil seine Aufgabe zu und prüfe selbst (Aufgabe 2).", "●●○") + auftrag(4, "<b>Vergleiche</b> die Nervenzelle mit Muskel- und Hautzelle (M3, Aufgabe 4).", "●●●") +
          '<p class="pr-hilfe">Lege im Heft eine Tabelle an: <b>Bauteil</b> | <b>Form</b> | <b>Aufgabe</b>.<br>Ohne Gerät: Ein Tandem liest die Texte vor.</p></div>' + qr(R.ORDNER + "nervenzelle/", "Lernmodul im Portal") + '</div>'),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 8, "zu zweit, Interview"), "Form und Aufgabe",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Erkläre</b> deiner Partnerin oder deinem Partner zu zwei Bauteilen, warum die Form zur Aufgabe passt. Dann wechselt ihr.", "●●○") + auftrag(2, "<b>Prüfe</b> die Erklärung deines Partners mit deiner Tabelle. Ergänze, was fehlt.") +
          '<p class="pr-hilfe">Das <b>…</b> ist <b>…</b> (Form). Deshalb kann es <b>…</b> (Aufgabe).</p>' + wort(["Den-dri-ten", "Zell-kör-per", "A-xon", "My-e-lin-schei-de", "End-knöpf-chen"]) +
          '</div><figure class="pr-foto">' + bild(G + "nervenzelle/ganz.webp", 1920, 1080, R.ZELLE_ALT) + '<figcaption>Beispiele für die Form: kurz und verzweigt, lang und dünn, mit Hülle, verdickt. Eigenes 3D-Modell.</figcaption></figure></div>'),

    folie("Sicherung", kopfzeile("Sicherung", 7, "alle, ins Heft"), "Bau der Nervenzelle",
          '<div class="nz-sicher"><div>' + MODELL + '<p class="pr-tipp" style="margin-top:6px;font-size:16px">' + R.MODELL_HINWEIS + '</p><div class="nz-nerv pr-schritt" data-s="7" style="display:grid">' + nerv() +
          '<p>Ein <b>Nerv</b> ist keine einzelne Zelle. Ein Nerv ist ein <b>Bündel aus vielen Axonen</b>, wie ein Kabelstrang.</p></div></div>'
          '<table class="pr-tab"><thead><tr><th>Bauteil</th><th>Form</th><th>Aufgabe</th></tr></thead><tbody>' + "".join('<tr class="pr-schritt" data-s="%d"><td>%d %s</td><td>%s</td><td>%s</td></tr>' % (i + 1, i + 1, t[0], t[1], t[2]) for i, t in enumerate(TEILE)) +
          '</tbody></table></div>', "", "data-aufbau data-einfach"),

    folie("Transfer", kopfzeile("Transfer", 5, "allein, dann zu zweit"), "Wenn die Hülle fehlt",
          '<div class="pr-halb"><div><p class="pr-gross" style="font-size:25px"><b>M3 Multiple Sklerose (MS)</b><br>Bei MS greift das eigene Abwehrsystem die Myelinscheiden an. An manchen Stellen geht die Hülle um das Axon kaputt. '
          'Menschen mit MS haben dann zum Beispiel Probleme beim Gehen oder beim Sehen.</p>' + auftrag(1, "<b>Beschreibe</b>, welches Bauteil bei MS geschädigt ist.", "●○○", True) + auftrag(2, "<b>Erkläre</b> mit deiner Tabelle, warum Signale bei MS langsamer oder gar nicht ankommen.", "●●○", True) +
          '<p class="pr-hilfe" style="font-size:23px">Die Myelinscheide … Wenn sie fehlt, …</p></div><div><figure class="pr-foto">' + bild(G + "nervenzelle/nah.webp", 1600, 700, "Axon mit heiler, heller Myelinscheide, ein Abschnitt aufgeschnitten.") +
          '<figcaption><b>gesund</b></figcaption></figure><figure class="pr-foto" style="margin-top:12px">' + bild(G + "nervenzelle/krank.webp", 1600, 700, "Axon mit zerstörter Myelinscheide: Stücke der Hülle sind abgebrochen.") + '<figcaption><b>bei MS</b>. Eigene 3D-Modelle, vereinfacht.</figcaption></figure></div></div>'),

    folie("Reflexion", kopfzeile("Reflexion", 3, "allein"), "Unsere Frage und ich",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' +
          selbst(("Ich kann die Bauteile der Nervenzelle <b>benennen</b>.", "Ich kann <b>erklären</b>, wie die Form eines Bauteils zu seiner Aufgabe passt.", "Ich kann den Weg des Signals durch die Nervenzelle <b>beschreiben</b>.")) +
          '<p class="pr-tipp">Das ist nur für dich.</p><p class="pr-tipp">Hausaufgabe, freiwillig: Zeichne eine Nervenzelle aus dem Gedächtnis und beschrifte sie. Prüfe danach mit dem Heft.</p>'),
]

R.zeige("nervenzelle-stunde", "Bau der Nervenzelle (Bio 9)", "Präsentation Biologie Klasse 9: Bauteile der Nervenzelle, ihre Form und Aufgabe.", FOLIEN, stil=STIL)
