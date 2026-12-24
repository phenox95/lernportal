#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, „Reiz und Reaktion“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, selbst, titel, folie, loesung, qr, bild  # noqa: E402

B = "../../bilder/"
G = R.GARDEN

# Lineal: 30 cm, 27,8 Einheiten je cm wie im Bild der Hand (1000 breit). Gefangen bei 18 cm: Daumen auf y 540.
CM, X, DAUMEN = 27.8, 262, 540
unten = DAUMEN + 18 * CM
striche = "".join('<path d="M%d %.1f h%d"/>' % (X, unten - c * CM / 2, 34 if c % 10 == 0 else 26 if c % 2 == 0 else 16) for c in range(61))
LINEAL = ('<g class="li-fall"><rect x="%d" y="%.1f" width="84" height="%.1f" rx="5" style="fill:#F0C96E;stroke:#8A5F1C;stroke-width:3"/>'
          '<path d="M%d %.1f v%.1f M%d %.1f v%.1f M%d %.1f v%.1f" style="fill:none;stroke:#D9AC4C;stroke-width:3"/>'
          '<g style="fill:none;stroke:#3b2508;stroke-width:2.2">%s</g>%s</g>'
          % (X, unten - 30.4 * CM, 30.8 * CM, X + 50, unten - 30 * CM, 30 * CM, X + 62, unten - 30 * CM, 30 * CM, X + 74, unten - 30 * CM, 30 * CM, striche,
             "".join('<text x="%d" y="%.1f" class="fett" style="font-size:25px">%d</text>' % (X + 40, unten - c * CM + 9, c) for c in range(0, 31, 5))))
HAND = R.grafik("60 90 940 800", "Eigene 3D-Szene in Zeitlupe: Ein Lineal fällt senkrecht zwischen Daumen und Fingern einer Hand. Die Hand greift zu und hält es bei 18 Zentimetern fest.",
                R.svgbild(B + "hand.webp", 1000, 620, 0, 262) + LINEAL + '<g class="li-daumen">' + R.svgbild(B + "daumen.webp", 1000, 620, 0, 262) + '</g>'
                '<g class="li-marke"><path d="M170 372 L%d %d" class="strich-hell"/><text x="66" y="356" class="hell fett" style="font-size:44px">18 cm</text></g>' % (X - 2, DAUMEN), stil="max-height:560px")

STIL = """<style>
/* Film Lineal, 3,2 s: Grundzustand = gefangen */
.li-daumen { -webkit-transform-origin: 590px 575px; transform-origin: 590px 575px; }
.pr-film-an .li-fall { -webkit-animation: li-fall 3.2s both; animation: li-fall 3.2s both; }
.pr-film-an .li-daumen { -webkit-animation: li-daumen 3.2s both; animation: li-daumen 3.2s both; }
.pr-film-an .li-marke, .pr-film-an .li-text { -webkit-animation: li-auf 3.2s both; animation: li-auf 3.2s both; }
@-webkit-keyframes li-fall { 0%, 15% { -webkit-transform: translateY(-500px); -webkit-animation-timing-function: cubic-bezier(.33, 0, .67, .33); } 75%, 100% { -webkit-transform: none; } }
@keyframes li-fall { 0%, 15% { transform: translateY(-500px); animation-timing-function: cubic-bezier(.33, 0, .67, .33); } 75%, 100% { transform: none; } }
@-webkit-keyframes li-daumen { 0%, 66% { -webkit-transform: rotate(24deg); } 75%, 100% { -webkit-transform: none; } }
@keyframes li-daumen { 0%, 66% { transform: rotate(24deg); } 75%, 100% { transform: none; } }
@-webkit-keyframes li-auf { 0%, 76% { opacity: 0; } 86%, 100% { opacity: 1; } }
@keyframes li-auf { 0%, 76% { opacity: 0; } 86%, 100% { opacity: 1; } }
.li-raster { display: grid; grid-template-columns: 640px minmax(0, 1fr); grid-gap: 48px; -webkit-align-items: center; align-items: center; }
.drei-auftraege { display: grid; grid-template-columns: 1fr 1fr 1.3fr; grid-gap: 24px; }
.drei-auftraege .pr-auftrag { font-size: 22px; margin-bottom: 10px; }
.reiz-tab td, .reiz-tab th { padding: 9px 14px; }
@media (prefers-reduced-motion: reduce) { .li-fall, .li-daumen, .li-marke, .li-text { -webkit-animation: none !important; animation: none !important; } }
</style>
"""


def ausschnitt(box, alt, mehr=""):
    return R.koerper(mehr, box, alt)


WEG = 'style="fill:none;stroke:#A8452E;stroke-width:14;stroke-linecap:round;stroke-linejoin:round"'
KETTE = [("Reiz", "Das Lineal fällt.", R.grafik("200 330 300 200", "Lineal", LINEAL.replace("li-fall", "")), ""),
         ("Sinnes&shy;organ", "Das Auge sieht die Bewegung.", bild(G + "auge/modell.webp", 1920, 1080, "Modell eines Auges"), ""),
         ("Nerv", "Er leitet das Signal zum Gehirn.", bild(G + "nervenzelle/nah.webp", 1600, 700, "Faser eines Nervs mit heller Hülle"), ""),
         ("Gehirn", "Es verarbeitet das Signal und entscheidet.", ausschnitt("310 30 310 210", "Gehirn im Kopf"), "zns"),
         ("Nerv", "Er leitet das Signal zum Muskel.", ausschnitt("70 560 330 560", "Nerven im Arm"), ""),
         ("Muskel", "Die Muskeln der Hand ziehen sich zusammen.", ausschnitt("0 1080 220 290", "Nerven in der Hand"), ""),
         ("Reaktion", "Die Hand greift zu.", R.grafik("120 420 460 260", "Die Hand hält das Lineal", R.svgbild(B + "hand.webp", 1000, 620, 0, 262) + LINEAL.replace("li-fall", "") + R.svgbild(B + "daumen.webp", 1000, 620, 0, 262)), "")]

AUTO = """<svg class="rg-bild rw-bild" viewBox="0 0 640 150" role="img" aria-label="Straße von oben mit Meter-Skala von 0 bis 30 Metern, Zebrastreifen bei 12 Metern.">
<defs><linearGradient id="rw-asphalt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5c6260"/><stop offset=".5" stop-color="#6d7371"/><stop offset="1" stop-color="#5c6260"/></linearGradient></defs>
<rect x="0" y="16" width="640" height="88" fill="#8DB59E"/><rect x="0" y="22" width="640" height="76" fill="#C9CCC4"/><rect x="0" y="28" width="640" height="64" fill="url(#rw-asphalt)"/>
<path d="M0 60 H640" stroke="#fff" stroke-width="2.5" stroke-dasharray="22 16"/>
<g fill="#fff"><rect x="246" y="30" width="28" height="7"/><rect x="246" y="42" width="28" height="7"/><rect x="246" y="54" width="28" height="7"/><rect x="246" y="66" width="28" height="7"/><rect x="246" y="78" width="28" height="7"/></g>
<rect class="rw-weg" x="20" y="73" width="600" height="7" fill="#E8A317"/>
<g class="rw-auto"><g transform="translate(20 76)"><ellipse cx="-44" cy="2" rx="46" ry="14" fill="#000" opacity=".28"/>
<g fill="#1a1a1a"><rect x="-76" y="-15" width="14" height="4" rx="1"/><rect x="-28" y="-15" width="14" height="4" rx="1"/><rect x="-76" y="11" width="14" height="4" rx="1"/><rect x="-28" y="11" width="14" height="4" rx="1"/></g>
<path d="M-88 -8 Q-89 -13 -80 -13.5 H-14 Q-2 -12 0 -5 V5 Q-2 12 -14 13.5 H-80 Q-89 13 -88 8Z" fill="#A8452E" stroke="#5f2215" stroke-width="1.2"/>
<path d="M-32 -11 Q-24 -9 -23 0 Q-24 9 -32 11 L-40 8.5 V-8.5Z" fill="#22343c"/><path d="M-76 -8 L-68 -9.5 V9.5 L-76 8 Q-78 0 -76 -8Z" fill="#22343c"/><rect x="-66" y="-9" width="25" height="18" rx="4" fill="#c25a41"/>
<path d="M-64 -11.8 H-42 L-40 -9.8 H-66Z M-64 11.8 H-42 L-40 9.8 H-66Z" fill="#22343c"/><path d="M-4 -9.5 q3 1.5 3 4 M-4 9.5 q3 -1.5 3 -4" stroke="#fff3c4" stroke-width="2.4" fill="none"/><path d="M-86.500 -10 v5 M-86.500 10 v-5" stroke="#ff5a3c" stroke-width="2.4"/></g></g>
<g stroke="var(--color-ink)" stroke-width="2"><path d="M20 112 H620"/><path d="M20 112 v8 M120 112 v8 M220 112 v8 M320 112 v8 M420 112 v8 M520 112 v8 M620 112 v8"/></g>
<g font-size="18" text-anchor="middle"><text x="20" y="142">0</text><text x="120" y="142">5</text><text x="220" y="142">10</text><text x="320" y="142">15</text><text x="420" y="142">20</text><text x="520" y="142">25</text><text x="608" y="142">30 m</text><text x="260" y="13">Zebrastreifen</text></g></svg>"""

SKRIPT = """<script>
/* Regler Reaktionsweg bei 50 km/h: Weg = Geschwindigkeit · Reaktionszeit, Zebrastreifen bei 12 m, Skala 20 Einheiten je Meter */
(function () {
  var box = document.querySelector("[data-reaktionsweg]"); if (!box) return;
  var t = box.querySelector("#rw-t"), aus = box.querySelector("#rw-t-aus"), erg = box.querySelector("#rw-erg"), los = box.querySelector("#rw-los");
  var auto = box.querySelector(".rw-auto"), weg = box.querySelector(".rw-weg"), lauf = null;
  var ruhig = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function k(x) { return x.toFixed(1).replace(".", ","); }
  function stelle(m) { var px = Math.min(m, 30) * 20; auto.setAttribute("transform", "translate(" + px + " 0)"); weg.setAttribute("width", px); }
  function setzen(fahrt) {
    var s = t.value / 10, m = 50 / 3.6 * s, t0 = null;
    if (lauf) cancelAnimationFrame(lauf);
    aus.textContent = k(s) + " s"; erg.textContent = "Weg bis zum Bremsen: " + k(m) + " m";
    box.querySelector(".rw-bild").setAttribute("aria-label", "Straße mit Meter-Skala. Das Auto fährt " + k(m) + " Meter, bis die Fahrerin bremst. Der Bremsbeginn liegt " + (m < 12 ? "vor" : "hinter") + " dem Zebrastreifen bei 12 Metern.");
    if (!fahrt || ruhig) { stelle(m); return; }
    lauf = requestAnimationFrame(function zug(z) { if (t0 === null) t0 = z; var p = Math.min(1, (z - t0) / (s * 1000)); stelle(m * p); lauf = p < 1 ? requestAnimationFrame(zug) : null; });
  }
  t.addEventListener("input", function () { setzen(false); });
  los.addEventListener("click", function () { setzen(true); });
  if (ruhig) los.hidden = true;
  setzen(false);
})();
</script>
"""

UMRECHNUNG = [("5 cm", "0,10 s"), ("10 cm", "0,14 s"), ("15 cm", "0,17 s"), ("20 cm", "0,20 s"), ("25 cm", "0,23 s"), ("30 cm", "0,25 s")]
KEY = 'data-key="lp-reiz-reaktion-klasse"'

FOLIEN = [
    titel(R.PHASE, "Reiz und Reaktion", "Themenfeld 3.6",
          '<figure class="pr-titel-foto">%s<figcaption>Eigene 3D-Szene</figcaption></figure>' % bild(B + "tor-sprung.webp", 1040, 840, "Ein Torwart springt zum Ball in der oberen Ecke des Tors.")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Der Torwart",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Nenne</b> drei Leistungen des Nervensystems, die wir beim Torwart gesammelt haben.") + wort(["se-hen", "ent-schei-den", "sprin-gen", "Gleich-ge-wicht"]) + R.VORLESEN +
          '<p class="pr-tipp">Danach vergleichen wir mit der Lernlandkarte.</p></div><figure class="pr-foto">%s<figcaption>Eigene 3D-Szene</figcaption></figure></div>' % bild(B + "tor-sprung.webp", 1040, 840, "Ein Torwart springt zum Ball in der oberen Ecke des Tors.")),

    folie("Impuls", kopfzeile("Impuls", 3, "nacheinander am Board"), "Wie schnell bist du?",
          '<div data-boardtest %s data-ziel="0.4" data-ja="schneller als der Ball" data-nein="langsamer als der Ball"></div>'
          '<p class="pr-tipp">Der Ball beim Elfmeter brauchte 0,40 s. Drei bis vier Personen tippen nacheinander.</p>' % KEY),

    fragenfeld(2, ["Was fällt euch auf?", "Warum tippt niemand sofort?", "Was muss alles passieren, bevor der Finger tippt?", "Welche Frage stellt sich euch?"]),

    folie("So geht der Test", kopfzeile("Erarbeitung I", 1, "alle schauen zu"), "Fang das Lineal",
          '<div class="li-raster"><div>' + HAND + '</div><div><p class="pr-tipp">Zeitlupe: 10-mal langsamer</p><p class="pr-gross li-text">Gefangen bei <b>18 cm</b></p>'
          '<p class="pr-gross pr-sonne pr-schritt" data-s="1">18 cm = <b>0,19 Sekunden</b></p><button type="button" class="knopf" data-film-neu>Noch einmal</button>'
          '<p class="pr-tipp">Weiter zeigt die Umrechnung. Gleich messt ihr zu zweit.</p></div></div>', "pr-dunkel", 'data-film data-aufbau data-einfach'),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 9, "zu zweit"), "Miss deine Reaktionszeit",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Miss</b> fünfmal deine Reaktionszeit mit dem Lineal. <b>Trage</b> die cm-Werte in die Tabelle ein.", "●○○") +
          auftrag(2, "<b>Lies</b> die Zeit in der Umrechnung ab.", "●●○") + auftrag(3, "<b>Berechne</b> den Mittelwert deiner 5 Messungen.", "●●●") +
          '<p class="pr-hilfe" style="font-size:23px"><b>Fallregel:</b> Halte das Lineal mit zwei Fingern. Warte jedes Mal unterschiedlich lang. Die fangende Hand ist offen. Die 0 ist auf Höhe der Finger.</p></div>'
          '<div><table class="pr-tab reiz-tab" aria-label="Umrechnung von Zentimetern in Sekunden"><thead><tr><th scope="col">gefangen bei</th><th scope="col">Zeit</th></tr></thead><tbody>'
          + "".join("<tr><td>%s</td><td>%s</td></tr>" % z for z in UMRECHNUNG) + '</tbody></table><p class="pr-tipp">Berechnet aus dem freien Fall des Lineals.</p></div></div>'),

    folie("Zwischensicherung", kopfzeile("Zwischensicherung", 3, "alle"), "Unsere Klasse misst",
          '<div class="drei-auftraege">' + auftrag(1, "<b>Nenne</b> deinen Mittelwert in cm.", "●○○", True) + auftrag(2, "<b>Erkläre</b>, warum die Werte streuen.", "●●○", True) +
          auftrag(3, "<b>Erkläre</b>, warum die Zeiten am Board (Ringe) meist länger sind.", "●●●", True) + '</div><div data-klassenmessung data-max="50" %s></div>' % KEY),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 8, "allein, dann zu zweit"), "Was passiert zwischen Fallen und Fangen?",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Beschreibe</b> in einer Kette, was zwischen Fallen und Fangen in deinem Körper passiert.", "●●○") +
          auftrag(2, "<b>Vergleiche</b> deine Kette mit deinem Partner oder deiner Partnerin. <b>Ergänze</b>, was fehlt.") + wort(["Reiz", "Re-ak-ti-on", "Sin-nes-or-gan", "Nerv", "Ge-hirn", "Mus-kel"]) +
          '<p class="pr-hilfe" style="font-size:23px">Zuerst nimmt … den Reiz auf. Dann leitet … das Signal zum … Danach …<br>●○○ Lege die Bildkarten in die richtige Reihenfolge.</p></div>'
          '<figure class="pr-foto">' + R.koerper(box="0 0 904 990") + '<figcaption>%s, Beschriftung entfernt</figcaption></figure></div>' % R.FOTOS.nachweis("nervensystem").replace("Foto:", "Grafik:")),

    folie("Sicherung", kopfzeile("Sicherung", 7, "alle, ins Heft"), "Vom Reiz zur Reaktion",
          auftrag(1, "<b>Vergleiche</b> die Kette Schritt für Schritt mit deiner Kette. <b>Ergänze</b> sie in deinem Heft.", klein=True) +
          '<ol class="pr-kette">' + "".join('<li class="pr-schritt %s" data-s="%d">%s<b>%s</b><p>%s</p></li>' % (z.replace("zns", ""), i + 1, b, t, x) for i, (t, x, b, z) in enumerate(KETTE)) + '</ol>'
          '<p class="pr-merk pr-schritt" data-s="8">Reaktionszeit: Zeit zwischen Reiz und Reaktion, hier etwa <b>0,2 Sekunden</b>.</p><p class="pr-tipp">Neue Fragen kommen auf die Lernlandkarte.</p>'
          '<p class="pr-nachweis">Eigene 3D-Bilder. Gehirn und Nerven: OpenStax, CC BY 4.0, Ausschnitte.</p>', "", "data-aufbau data-einfach"),

    folie("Transfer", kopfzeile("Transfer", 5, "allein, dann zu zweit"), "Reaktionszeit im Straßenverkehr",
          '<div class="pr-halb"><div><p class="pr-lead pr-klein-lead">Ein Auto fährt 50 km/h. Das sind 14 Meter pro Sekunde.</p>' +
          auftrag(1, "<b>Berechne</b>, wie weit das Auto fährt, bevor eine Fahrerin mit 0,2 Sekunden Reaktionszeit bremst.", "●●○", True) + auftrag(2, "<b>Erläutere</b>, was ein Blick aufs Handy daran ändert.", "●●●", True) +
          '<p class="pr-hilfe" style="font-size:23px">Weg = Meter pro Sekunde · Sekunden</p></div>'
          '<div data-vermuten><p class="vm-frage"><b>Vermute</b>: Die Fahrerin schaut 1 Sekunde aufs Handy. Wie weit fährt das Auto, bevor sie bremst?</p>'
          '<div class="vm-wahl"><button type="button">etwa 3 m</button><button type="button">etwa 14 m</button><button type="button">etwa 40 m</button></div><div class="vm-pruefen" data-reaktionsweg>' + AUTO +
          '<div class="rg-zeile"><label for="rw-t" style="min-width:0">Reaktionszeit</label><input type="range" id="rw-t" min="2" max="20" value="2" step="1"><output for="rw-t" id="rw-t-aus" style="min-width:80px">0,2 s</output></div>'
          '<div class="rg-zeile"><button type="button" class="b" id="rw-los">Fahrt zeigen</button><p class="rg-erg" id="rw-erg" aria-live="polite" style="flex:1;margin:0">Weg bis zum Bremsen: 2,8 m</p></div></div></div></div>'),

    folie("Vertiefung", kopfzeile("Vertiefung, bei Zeit", 5, "nacheinander am Board"), "Tippen oder nicht tippen?",
          '<div class="drei-auftraege">' + auftrag(1, "<b>Miss</b> je drei Personen in Runde 1 und in Runde 2.", "●○○", True) + auftrag(2, "<b>Vergleiche</b> die Mittelwerte der beiden Runden.", "●●○", True) +
          auftrag(3, "<b>Erkläre</b> den Unterschied mit der Kette vom Reiz zur Reaktion.", "●●●", True) + '</div><div data-boardtest data-wahl %s></div>' % KEY),

    folie("Reflexion", kopfzeile("Reflexion", 4, "allein, Zettel"), "Exit-Ticket",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' + auftrag(1, "<b>Notiere</b> eine Station der Kette, die du noch nicht verstehst, als Frage.") +
          '<p class="pr-tipp">Auf einen Zettel oder per Rückkanal. Die Frage kommt auf unsere Lernlandkarte.</p>'
          '<p class="pr-tipp">Hausaufgabe, freiwillig: Teste eine Person zweimal, einmal in Ruhe und einmal, während sie spricht. Notiere beide Werte.</p>'),
]

R.zeige("reiz-reaktion", "Reiz und Reaktion (Bio 9)", "Präsentation Biologie Klasse 9: Reaktionszeit messen und die Kette vom Reiz zur Reaktion.", FOLIEN, stil=STIL, skript=SKRIPT, messen=True)
