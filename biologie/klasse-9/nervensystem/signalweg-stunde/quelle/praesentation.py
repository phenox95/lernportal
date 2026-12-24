#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, „Vom Reiz zur Reaktion“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, selbst, titel, folie, loesung, qr, bild  # noqa: E402

B = "../../bilder/"

HERD = R.grafik("0 0 964 660", "Foto: ein Herd mit runden Kochplatten. Am Schalter leuchtet die rote Lampe, die Platte ist an.",
                '<defs><radialGradient id="hd-rot"><stop offset="0" stop-color="#ff5a1f" stop-opacity=".62"/><stop offset=".72" stop-color="#ff3a10" stop-opacity=".4"/><stop offset="1" stop-color="#ff3a10" stop-opacity="0"/></radialGradient></defs>'
                '<g class="hd-bild">' + R.svgbild(B + "herd.webp", 964, 660) + '<ellipse class="hd-glut" cx="262" cy="168" rx="246" ry="54" style="fill:url(#hd-rot)"/></g>')

STIL = """<style>
/* Film Herdplatte, 7 s: Lampe am Schalter, Fahrt zur Platte, sie glüht; Text: Hand zuckt, erst danach der Schmerz. Grundzustand = Endbild */
.hd-bild { -webkit-transform-origin: 0 0; transform-origin: 0 0; }
.pr-film-an .hd-bild { -webkit-animation: hd-bild 7s ease-in-out both; animation: hd-bild 7s ease-in-out both; }
.pr-film-an .hd-glut { -webkit-animation: hd-glut 7s both; animation: hd-glut 7s both; }
.pr-film-an .hd-t1 { -webkit-animation: hd-t1 7s both; animation: hd-t1 7s both; }
.pr-film-an .hd-t2 { -webkit-animation: hd-t2 7s both; animation: hd-t2 7s both; }
@-webkit-keyframes hd-bild { 0%, 14% { -webkit-transform: translate(-120px, -910px) scale(2.8); } 44%, 58% { -webkit-transform: translate(-60px, -40px) scale(1.7); } 100% { -webkit-transform: translate(0, 0) scale(1); } }
@keyframes hd-bild { 0%, 14% { transform: translate(-120px, -910px) scale(2.8); } 44%, 58% { transform: translate(-60px, -40px) scale(1.7); } 100% { transform: translate(0, 0) scale(1); } }
@-webkit-keyframes hd-glut { 0%, 18% { opacity: 0; } 46%, 100% { opacity: 1; } }
@keyframes hd-glut { 0%, 18% { opacity: 0; } 46%, 100% { opacity: 1; } }
@-webkit-keyframes hd-t1 { 0%, 48% { opacity: 0; } 52%, 100% { opacity: 1; } }
@keyframes hd-t1 { 0%, 48% { opacity: 0; } 52%, 100% { opacity: 1; } }
@-webkit-keyframes hd-t2 { 0%, 78% { opacity: 0; } 84%, 100% { opacity: 1; } }
@keyframes hd-t2 { 0%, 78% { opacity: 0; } 84%, 100% { opacity: 1; } }
.hd-raster { display: grid; grid-template-columns: 760px minmax(0, 1fr); grid-gap: 36px; -webkit-align-items: center; align-items: center; }
.sw-raster { display: grid; grid-template-columns: 286px minmax(0, 1fr); grid-gap: 32px; }
.sw-raster .pr-tab td { padding: 6px 12px; }
.sw-hin, .sw-zurueck, .sw-hoch { fill: none; stroke-width: 15; stroke-linecap: round; stroke-linejoin: round; }
.sw-hin { stroke: #1F6FA8; }
.sw-zurueck { stroke: #C2331C; }
.sw-hoch { stroke: #6B4A9E; stroke-dasharray: 4 24; }
.sw-farbe { display: inline-block; width: 26px; height: 9px; margin-right: 8px; vertical-align: middle; }
@media (prefers-reduced-motion: reduce) { .hd-bild, .hd-glut, .hd-t1, .hd-t2 { -webkit-animation: none !important; animation: none !important; } }
</style>
"""

WEG = R.koerper('<g class="pr-s" data-s="1"><circle cx="82" cy="1300" r="40" style="fill:#E8A317;opacity:.55"/></g><g class="pr-s" data-s="2"><circle cx="82" cy="1300" r="19" style="fill:#1F6FA8;stroke:#fff;stroke-width:5"/></g>'
                '<g class="pr-s" data-s="3"><path class="sw-hin" d="M86 1282 L112 1150 L150 960 L172 830 L206 650 L262 480 L330 400 L446 376"/></g><g class="pr-s" data-s="4"><circle cx="454" cy="382" r="24" style="fill:#fff;stroke:#111;stroke-width:8"/></g>'
                '<g class="pr-s" data-s="5"><path class="sw-zurueck" d="M446 398 L346 424 L286 498 L246 606"/></g><g class="pr-s" data-s="6"><path d="M250 560 Q286 630 250 740 Q206 690 214 610 Q222 572 250 560Z" style="fill:#C2331C;opacity:.6;stroke:#7E1D0E;stroke-width:4"/></g>'
                '<g class="pr-s" data-s="7"><path d="M40 1250 V1110 m-26 34 l26 -36 26 36" style="fill:none;stroke:#111;stroke-width:12;stroke-linecap:round;stroke-linejoin:round"/></g><g class="pr-s" data-s="8"><path class="sw-hoch" d="M456 350 V190"/><circle cx="446" cy="120" r="30" style="fill:#6B4A9E;opacity:.8"/></g>',
                box="0 0 860 1400", alt="Körper mit Nervensystem. Ein blauer Weg führt von der Hand zum Rückenmark, ein roter Weg vom Rückenmark zum Muskel im Oberarm, ein violetter Weg vom Rückenmark zum Gehirn.")
SCHEMA = [("Reiz", "Hitze", ""), ("Sinneszellen", "in der Haut", ""), ('<span class="sw-farbe" style="background:#1F6FA8"></span>sensorischer Nerv', "von der Haut zum Rückenmark", "PNS"), ("Rückenmark", "schaltet um", "ZNS"),
          ('<span class="sw-farbe" style="background:#C2331C"></span>motorischer Nerv', "vom Rückenmark zum Muskel", "PNS"), ("Muskel", "im Arm", ""), ("Reaktion", "Hand zuckt", "")]

FOLIEN = [
    titel(R.PHASE, "Vom Reiz zur Reaktion", "Themenfeld 3.6, Nr. 9", '<figure class="pr-titel-foto">' + R.koerper(box="0 0 904 730") + '<figcaption>%s, bearbeitet</figcaption></figure>' % R.FOTOS.nachweis("nervensystem").replace("Foto:", "Grafik:")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Die Synapse",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Erkläre</b>, warum das Signal an der Synapse nur in eine Richtung läuft.") + wort(["Bläs-chen", "Re-zep-tor", "End-knöpf-chen"]) + R.VORLESEN +
          loesung("Die Bläschen mit Transmittern liegen nur im Endknöpfchen. Die Rezeptoren liegen nur an der nächsten Zelle. Deshalb geht es nur in eine Richtung.") + '</div><figure class="pr-foto">' +
          bild(R.GARDEN + "synapse/modell.webp", 1920, 1080, "Modell einer Synapse: Endknöpfchen mit Bläschen, Spalt und nächste Zelle mit Rezeptoren.") + '<figcaption>Eigenes 3D-Modell einer Synapse</figcaption></figure></div>'),

    folie("Impuls", kopfzeile("Impuls", 3, "alle, erst still schauen"), "Die heiße Herdplatte",
          '<div class="hd-raster"><div>' + HERD + '</div><div><p class="pr-gross" style="font-size:29px">Lena kocht Nudeln. Sie fasst aus Versehen auf die heiße Herdplatte.</p><p class="pr-gross hd-t1" style="font-size:29px">Ihre Hand zuckt <b>sofort</b> zurück.</p>'
          '<p class="pr-gross pr-sonne hd-t2" style="font-size:29px"><b>Erst danach spürt sie den Schmerz.</b></p><button type="button" class="knopf" data-film-neu>Noch einmal</button><p class="pr-nachweis" style="position:static;margin-top:14px">' + R.FOTOS.nachweis("herd") + ', Glut ergänzt</p></div></div>', "pr-dunkel", "data-film"),

    fragenfeld(2, ["Was überrascht euch?", "Was passiert zuerst, was danach?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 12, "allein, Vorlesen-Knopf"), "Der Weg des Signals",
          '<div class="pr-qr-raster"><div>' + auftrag(1, "<b>Lies</b> M1. Markiere pro Absatz höchstens zwei Schlüsselwörter.") + auftrag(2, "<b>Ordne</b> die Karten vom Reiz bis zur Reaktion (Aufgabe 1).", "●○○") +
          auftrag(3, "<b>Ordne</b> zu: Gehört der Teil zum ZNS oder zum PNS (Aufgabe 2)?", "●●○") + wort(["sen-so-ri-scher Nerv", "mo-to-ri-scher Nerv", "ZNS", "PNS", "Rü-cken-mark"]) + '</div>' + qr(R.ORDNER + "signalweg/", "Lernmodul im Portal") + '</div>'),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 10, "zu zweit"), "Zwei Wege",
          '<div class="pr-qr-raster"><div>' + auftrag(1, "<b>Vergleiche</b> den Reflex mit der willkürlichen Bewegung. Starte beide Wege in M2. Entscheide in jeder Zeile: ja oder nein (Aufgabe 3).", "●○○") + auftrag(2, "<b>Erkläre</b>, warum Lenas Hand zurückzuckt, bevor sie den Schmerz spürt (Aufgabe 4).", "●●○") +
          '<p class="pr-hilfe">Beim Reflex läuft das Signal nur bis zum …<br>Der Weg zum Gehirn ist …<br>Deshalb spürt Lena den Schmerz erst …</p></div>' + qr(R.ORDNER + "signalweg/", "Lernmodul im Portal") + '</div>'),

    folie("Sicherung", kopfzeile("Sicherung", 8, "alle, ins Heft"), "Reiz-Reaktions-Schema",
          '<div class="sw-raster"><div>' + WEG + '<p class="pr-tipp" style="margin-top:4px;font-size:15px">%s, Wege ergänzt</p></div><div><table class="pr-tab"><tbody>' % R.FOTOS.nachweis("nervensystem").replace("Foto:", "Grafik:") +
          "".join('<tr class="pr-schritt" data-s="%d"><td>%d %s</td><td>%s</td><td><b>%s</b></td></tr>' % (i + 1, i + 1, a, b, c) for i, (a, b, c) in enumerate(SCHEMA)) + '</tbody></table>'
          '<p class="pr-merk pr-schritt" data-s="8" style="margin-top:14px;font-size:22px">Beim <b>Reflex</b> schaltet das Rückenmark das Signal direkt um. Das ist der kurze Weg. Gleichzeitig läuft ein Signal zum Gehirn <span class="sw-farbe" style="background:#6B4A9E"></span>. Dort entsteht der Schmerz, etwas später.</p>'
          '<p class="pr-schritt" data-s="9" style="margin-top:10px;font-size:22px"><b>ZNS</b> = Gehirn und Rückenmark. <b>PNS</b> = alle Nerven außerhalb davon.</p></div></div>', "", "data-aufbau data-einfach"),

    folie("Transfer", kopfzeile("Transfer", 4, "allein, dann zu zweit"), "Tom sagt …",
          '<p class="pr-satz">„Beim Reflex braucht man das Gehirn gar nicht.“</p>' + auftrag(1, "<b>Beurteile</b> die Aussage von Tom. Begründe mit M2 (Aufgabe 5).", "●●●") + '<p class="pr-tipp">Zum Üben, freiwillig: Reflexbogen beschriften im Portal.</p>'),

    folie("Reflexion", kopfzeile("Reflexion", 3, "allein, Zettel"), "Exit-Ticket",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' + auftrag(1, "<b>Erkläre</b> in zwei Sätzen den Unterschied zwischen Reflex und willkürlicher Bewegung.") + '<p class="pr-tipp">Neue Fragen kommen auf die Lernlandkarte.</p>'),
]

R.zeige("signalweg-stunde", "Vom Reiz zur Reaktion (Bio 9)", "Präsentation Biologie Klasse 9: Reflex, willkürliche Bewegung und Reiz-Reaktions-Schema.", FOLIEN, stil=STIL)
