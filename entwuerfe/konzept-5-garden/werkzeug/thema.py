#!/usr/bin/env python3
"""Baut eine Themenseite als Beispiel: Klimawandel (klimawandel.html), Geografie 9/10.

Schema zum Treibhauseffekt von Hand (SVG), Stunden aus projects.json, Schülertexte hier geschrieben.

    python3 entwuerfe/konzept-5-garden/werkzeug/bauen.py
    python3 entwuerfe/konzept-5-garden/werkzeug/thema.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import e, projekt, titel, PORTAL, FUSS, ENTWURF  # noqa: E402

bauen.NAV[1] = ("biologie.html", "Biologie", "bio")
bauen.NAV[2] = ("geografie.html", "Geografie", "geo")

MATERIAL = [
    ("geografie/klasse-9/klimawandel/klima-info/", "Was sagt die Forschung? Du prüfst 5 Mythen und lernst Tipps für ruhige Gespräche."),
    ("geografie/klasse-9/klimawandel/quellen-pruefen/", "Du prüfst eine Behauptung mit 5 Fragen und schreibst eine ruhige Antwort."),
    ("geografie/klasse-9/klimawandel/mini-cop31/", "Du vertrittst einen Staat auf der Klimakonferenz und verhandelst. Doppelstunde."),
    ("geografie/klasse-9/klimawandel/escape-climate-change/", "Du lernst ein frei verfügbares Escape-Spiel zum Klima kennen und baust es nach."),
]
zeilen = ""
for pfad, text in MATERIAL:
    p = projekt(pfad)
    zeilen += ('<li><a class="zeile" href="%s%s"><span><span class="zeile-titel">%s</span><span class="zeile-text">%s</span></span>'
               '<span class="zeile-info">%s, <span class="fach">Geografie</span>, %s</span></a></li>'
               % (PORTAL, pfad, e(titel(p["title"])), e(text), e(p["type"]), e(p["grade"])))

PUNKTE = [(1, 70, 90, "Sonnenlicht"), (2, 330, 215, "Wärmestrahlung der Erde"), (3, 372, 160, "Gase in der Luft nehmen Wärme auf"), (4, 175, 195, "Wärme geht zur Erde zurück")]
LEGENDE = "".join("<li><b>%d</b> %s</li>" % (n, e(t)) for n, x, y, t in PUNKTE)
MARKEN = "".join('<circle class="m-nr" cx="%d" cy="%d" r="8.5"/><text class="m-nrt" x="%d" y="%d">%d</text>' % (x, y, x, y, n) for n, x, y, t in PUNKTE)
MOL_POS = [(40, 124), (110, 130), (190, 120), (250, 130), (340, 122), (75, 112), (150, 134), (225, 112), (290, 118), (365, 136), (20, 134), (205, 138)]
MOLEKUELE = "".join('<g class="gas %s" data-x="%d" data-y="%d"><circle cx="%d" cy="%d" r="5"/><circle class="o" cx="%d" cy="%d" r="3.2"/><circle class="o" cx="%d" cy="%d" r="3.2"/></g>'
                    % ("wenig" if i < 5 else "mehr", x, y, x, y, x - 8, y, x + 8, y)
                    for i, (x, y) in enumerate(MOL_POS))
LANDSCHAFT = ('<path class="t-meer" d="M205 248 Q300 241 400 250 L400 262 L205 262 Z"/>'
              '<path class="t-welle" d="M235 252 q6 -4 12 0 t12 0 M300 255 q6 -4 12 0 t12 0 M350 252 q6 -4 12 0 t12 0"/>'
              '<path class="t-huegel" d="M0 252 Q70 232 140 248 Q175 255 215 250 L215 262 L0 262 Z"/>'
              '<path class="t-gras" d="M0 252 Q70 232 140 248 Q175 255 215 250"/>'
              '<path class="t-haus" d="M96 241 L96 230 L108 221 L120 230 L120 243 Z M103 243 L103 234 L110 234 L110 243"/>'
              '<path class="t-baum" d="M40 246 L48 230 L56 246 Z M62 248 L69 234 L76 248 Z M150 250 L157 237 L164 250 Z"/>'
              '<path class="t-boden" d="M20 270 L70 270 M110 280 L180 280 M250 272 L310 272"/>'
              '<text class="m-lbl" x="392" y="12" text-anchor="end">Weltall</text>'
              '<text class="m-lbl" x="392" y="114" text-anchor="end">Luft mit Treibhausgasen</text>'
              '<text class="m-lbl hell" x="392" y="294" text-anchor="end">Erdoberfläche</text>'
              '<text class="m-lbl" x="8" y="12">Sonne</text>')
SEITE = bauen.kopf("Klimawandel und Klimaschutz: Lernportal (Entwurf 5)", "Klimawandel und Klimaschutz, Geografie Klasse 9 und 10: Treibhauseffekt als Schema und die Materialien zum Thema.", "geo")
SEITE += """<main id="inhalt" class="fach-geo">
<section class="titel rahmen" aria-labelledby="h-thema">
  <div class="titel-text">
    <div>
      <p class="pfad klein neben"><a href="geografie.html">Geografie</a>, Themenfeld 3.6, Klasse 9 und 10</p>
      <h1 id="h-thema">Klimawandel und Klimaschutz</h1>
      <p class="lead" style="margin-top:1.25rem">Was ist gesichert, was wird nur behauptet, und wie einigen sich Staaten?</p>
    </div>
    <p class="neben mass">Erst das Schema zum Treibhauseffekt, dann die Materialien.</p>
  </div>
</section>

<section class="abschnitt rahmen" aria-labelledby="h-treib">
  <div class="abschnitt-kopf">
    <h2 id="h-treib">Warum wird es wärmer?</h2>
    <p class="mass">Wechsle zwischen „Früher“ und „Mehr Treibhausgase“ und achte auf die Pfeile.</p>
  </div>
  <div class="treib" id="treib">
    <figure class="treib-bild">
      <svg id="treib-svg" class="wenig-modus" viewBox="0 0 400 300" width="400" height="300" role="img" aria-labelledby="treib-titel">
        <title id="treib-titel">Schema zum Treibhauseffekt: Sonnenlicht erreicht die Erde, die Erde strahlt Wärme ab, Gase in der Luft halten einen Teil davon zurück.</title>
        <defs>
          <marker id="spitze" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></marker>
        </defs>
        <rect class="t-himmel" width="400" height="300"/>
        <rect class="t-luft" x="0" y="100" width="400" height="48"/>
        <g class="t-strahl"><path d="M48 8 L48 14 M48 66 L48 72 M16 40 L22 40 M74 40 L80 40 M25 17 L29 21 M67 59 L71 63 M71 17 L67 21 M29 59 L25 63"/></g>
        <circle class="t-sonne" cx="48" cy="40" r="22"/>
        <path class="t-erde" d="M0 250 Q200 232 400 250 L400 300 L0 300 Z"/>
        @@LANDSCHAFT@@
        @@MOLEKUELE@@
        <g id="treib-teilchen"></g>
        <g id="treib-statisch">
        <line class="pfeil-sonne fliess" x1="80" y1="52" x2="168" y2="236" marker-end="url(#spitze)"/>
        <line class="pfeil-warm fliess aus" x1="290" y1="238" x2="290" y2="156" marker-end="url(#spitze)"/>
        <line class="pfeil-warm raus fliess" x1="290" y1="96" x2="290" y2="22" marker-end="url(#spitze)"/>
        <line class="pfeil-rueck fliess" x1="210" y1="152" x2="210" y2="232" marker-end="url(#spitze)"/>
        @@MARKEN@@
        </g>
      </svg>
      <p class="zaehler klein" id="treib-zaehler" hidden><span>Ins Weltall: <b id="z-raus">0</b></span><span>Zurück zur Erde: <b id="z-rueck">0</b></span><span id="z-text"></span></p>
      <figcaption class="klein neben" id="treib-bildtext">Stark vereinfachtes Schema, nicht maßstäblich. Je dicker der Pfeil, desto mehr Wärme. Quelle: eigene Darstellung.</figcaption>
    </figure>
    <div class="treib-text">
      <div class="wahl-modus" role="group" aria-label="Modus wählen">
        <button class="phase aktiv" type="button" data-modus="wenig" aria-pressed="true">Früher</button>
        <button class="phase" type="button" data-modus="mehr" aria-pressed="false">Mehr Treibhausgase</button>
      </div>
      <p class="modus-text" data-modus="wenig"><b>Früher.</b> Das Sonnenlicht erwärmt die Erde. Die Erde strahlt Wärme ab. Ein Teil geht ins Weltall, ein Teil wird von Gasen wie CO₂ aufgenommen und zur Erde zurückgeschickt. So bleibt es im Mittel etwa 15 °C warm. Ohne diesen natürlichen Treibhauseffekt wäre es auf der Erde viel kälter.</p>
      <p class="modus-text" data-modus="mehr" hidden><b>Mehr Treibhausgase.</b> Verbrennen wir Kohle, Öl und Gas, gelangt mehr CO₂ in die Luft. Die Luft nimmt mehr Wärme auf und schickt mehr zur Erde zurück. Weniger Wärme gelangt ins Weltall. Die Erde wird wärmer.</p>
      <ol class="schritte" id="treib-schritte">
        <li data-s="1"><b>Sonnenlicht</b> kommt durch die Luft und erwärmt die Erde.</li>
        <li data-s="2">Die warme Erde gibt <b>Wärme</b> nach oben ab.</li>
        <li data-s="3"><b>Treibhausgase</b> fangen Wärme auf. Sie schicken etwa die Hälfte zur Erde zurück. Mehr Gase fangen mehr Wärme auf.</li>
      </ol>
      <ul class="beschr treib-liste" id="leg-stat">@@LEGENDE@@</ul>
      <ul class="beschr treib-liste" id="leg-sim" hidden>
        <li><span class="p-sonne" aria-hidden="true"></span>Sonnenlicht</li>
        <li><span class="p-warm" aria-hidden="true"></span>Wärmestrahlung</li>
        <li><span class="p-gas" aria-hidden="true"></span>Treibhausgas-Molekül, zum Beispiel CO₂</li>
      </ul>
      <div class="steuerung" id="treib-steuer" hidden><button class="knopf" type="button" id="treib-pause">Pause</button></div>
    </div>
  </div>
  <div class="aufgabe">
    <p><b>Aufgabe</b> <span class="niveau" title="Niveau: Regel">●●○</span></p>
    <p><b>Erkläre</b>, warum es wärmer wird, wenn die Luft mehr CO₂ enthält. Nutze die Wörter Sonnenlicht, Wärmestrahlung und zurück.</p>
    <details class="loesung"><summary>Lösung zeigen</summary>
      <p>Das Sonnenlicht erwärmt die Erde. Die Erde gibt Wärmestrahlung ab. Gase wie CO₂ nehmen einen Teil der Wärmestrahlung auf und strahlen sie auch zur Erde zurück. Ist mehr CO₂ in der Luft, geht mehr Wärme zurück zur Erde und weniger ins Weltall. Die Erde erwärmt sich.</p>
    </details>
  </div>
</section>

<section class="band" aria-labelledby="h-mat">
  <div class="rahmen">
    <div class="abschnitt-kopf">
      <h2 id="h-mat">Materialien zum Thema</h2>
      <p class="mass">In dieser Reihenfolge ergibt sich ein Weg vom Prüfen der Aussagen bis zum Verhandeln.</p>
    </div>
    <ul class="zeilen">@@ZEILEN@@</ul>
    <p class="lies-so">Die Daten zur Erwärmung findest du als Streifen auf der Seite <a href="geografie.html">Geografie</a>.</p>
  </div>
</section>
</main>
<script src="thema.js" defer></script>
"""
for k, v in {"LANDSCHAFT": LANDSCHAFT, "MOLEKUELE": MOLEKUELE, "MARKEN": MARKEN, "LEGENDE": LEGENDE, "ZEILEN": zeilen}.items():
    SEITE = SEITE.replace("@@%s@@" % k, v)
SEITE += FUSS
open(os.path.join(ENTWURF, "klimawandel.html"), "w", encoding="utf-8").write(SEITE)
print("klimawandel.html geschrieben.")
