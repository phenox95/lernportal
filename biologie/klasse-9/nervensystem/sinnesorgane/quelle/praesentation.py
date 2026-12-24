#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, „Sinnesorgane und Reizarten“. Schreibt ../praesentation/index.html"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, selbst, titel, folie, loesung, qr, bild  # noqa: E402

B = "../../bilder/"

B = "../../bilder/"

BOGEN = '<g class="do-klang" style="fill:none;stroke:var(--color-sonne);stroke-width:7;stroke-linecap:round"><path d="M%s"/><path d="M%s"/></g>'
DOSE = R.grafik("0 0 760 620", "Eigene 3D-Szene: Eine geschlossene Blechdose wackelt hin und her. Klang-Bögen zeigen: Darin klappert etwas.",
                '<ellipse cx="380" cy="518" rx="150" ry="18" style="fill:#000;opacity:.35"/><g class="do-dose">' + R.svgbild(B + "dose.webp", 560, 616, 100, -10) + '</g>' +
                BOGEN % ("596 230 q28 60 0 120 M640 196 q48 94 0 188", "164 230 q-28 60 0 120 M120 196 q-48 94 0 188"))

STIL = """<style>
/* Impulsfilm Dose, 3,6 s: wackelt dreimal, dazu Klang-Bögen. Grundzustand = ruhige Dose mit Bögen */
.do-dose { -webkit-transform-origin: 380px 520px; transform-origin: 380px 520px; }
.pr-film-an .do-dose { -webkit-animation: do-wackeln 3.6s ease-in-out both; animation: do-wackeln 3.6s ease-in-out both; }
.pr-film-an .do-klang { -webkit-animation: do-klang 3.6s linear both; animation: do-klang 3.6s linear both; }
@-webkit-keyframes do-wackeln { 0%, 8%, 30%, 38%, 60%, 68%, 90%, 100% { -webkit-transform: none; } 11%, 41%, 71% { -webkit-transform: rotate(-7deg); } 15%, 45%, 75% { -webkit-transform: rotate(7deg); } 19%, 49%, 79% { -webkit-transform: rotate(-5deg); } 23%, 53%, 83% { -webkit-transform: rotate(4deg); } }
@keyframes do-wackeln { 0%, 8%, 30%, 38%, 60%, 68%, 90%, 100% { transform: none; } 11%, 41%, 71% { transform: rotate(-7deg); } 15%, 45%, 75% { transform: rotate(7deg); } 19%, 49%, 79% { transform: rotate(-5deg); } 23%, 53%, 83% { transform: rotate(4deg); } }
@-webkit-keyframes do-klang { 0%, 8% { opacity: 0; } 12%, 24% { opacity: 1; } 30%, 38% { opacity: 0; } 42%, 54% { opacity: 1; } 60%, 68% { opacity: 0; } 72%, 100% { opacity: 1; } }
@keyframes do-klang { 0%, 8% { opacity: 0; } 12%, 24% { opacity: 1; } 30%, 38% { opacity: 0; } 42%, 54% { opacity: 1; } 60%, 68% { opacity: 0; } 72%, 100% { opacity: 1; } }
.do-raster { display: grid; grid-template-columns: 560px minmax(0, 1fr); grid-gap: 56px; -webkit-align-items: center; align-items: center; }
.sz-puls { -webkit-animation: sz-lauf 2.4s linear infinite; animation: sz-lauf 2.4s linear infinite; }
@-webkit-keyframes sz-lauf { from { -webkit-transform: none; } to { -webkit-transform: translateX(110px); } }
@keyframes sz-lauf { from { transform: none; } to { transform: translateX(110px); } }
.sinne-raster { display: grid; grid-template-columns: minmax(0, 1fr) 270px; grid-gap: 32px; -webkit-align-items: start; align-items: start; }
.sinne-raster .pr-foto img { height: 178px; object-fit: cover; }
.sinne-raster .pr-foto figcaption { font-size: 14px; margin-bottom: 10px; }
.hp-zelle { fill: #F3DFA6; stroke: #5B4A1E; stroke-width: 2; -webkit-transition: fill 200ms; transition: fill 200ms; }
.hp-an .hp-zelle { fill: #E8A317; }
.hp-puls { fill: #A8452E; opacity: 0; }
.hp-an .hp-puls { opacity: 1; -webkit-animation: hp-lauf .8s linear infinite; animation: hp-lauf .8s linear infinite; }
@-webkit-keyframes hp-lauf { from { -webkit-transform: none; } to { -webkit-transform: translateX(62px); } }
@keyframes hp-lauf { from { transform: none; } to { transform: translateX(62px); } }
@media (prefers-reduced-motion: reduce) { .do-dose, .do-klang, .sz-puls, .hp-puls { -webkit-animation: none !important; animation: none !important; } }
</style>
"""

# Sinneszelle: Licht trifft auf echte Lichtsinneszellen (Foto), Signal läuft über einen Nerv zum Gehirn
welle = "".join('<path d="M30 %d q14 -16 28 0 t28 0 t28 0 t28 0 l18 0 m-13 -9 l13 9 -13 9"/>' % y for y in (120, 170, 220))
huelle = "".join('<rect x="%d" y="150" width="92" height="42" rx="18" style="fill:#F4EACB;stroke:#8A7A4C;stroke-width:2.5"/>' % x for x in (530, 640, 750, 860))
SINNESZELLE = R.grafik("0 0 1280 380", "Licht trifft auf Lichtsinneszellen. Von dort läuft ein Nervensignal über einen Nerv zum Gehirn.",
                       '<g style="fill:none;stroke:#C98A0C;stroke-width:6;stroke-linecap:round;stroke-linejoin:round">' + welle + '</g>'
                       '<clipPath id="sz-foto"><rect x="215" y="10" width="280" height="314"/></clipPath><g clip-path="url(#sz-foto)">' + R.svgbild(B + "netzhaut-rem.webp", 280, 314, 215, 10) + '</g>'
                       '<path d="M495 171 H1010" style="stroke:#D98F5E;stroke-width:16"/>' + huelle +
                       '<g class="sz-puls" style="fill:#A8452E">' + "".join('<circle cx="%d" cy="171" r="11"/>' % x for x in (520, 630, 740, 850)) + '</g>'
                       '<svg x="985" y="30" width="290" height="290" viewBox="320 40 300 220">' + R.svgbild(B + "nervensystem.webp", 904, 1504) + '</svg>' +
                       "".join('<text class="%s" x="%d" y="%d" style="font-size:29px"%s>%s</text>' % t for t in (("fett", 30, 290, "", "Reiz: Licht"), ("fett", 355, 362, ' text-anchor="middle"', "Sinneszellen"),
                                                                                                             ("fett", 742, 112, ' text-anchor="middle"', "Nerv"), ("", 742, 252, ' text-anchor="middle"', "Nervensignal"), ("fett", 1140, 362, ' text-anchor="middle"', "Gehirn"))))

TABELLE = [("Auge", "Licht", "Lichtsinneszellen"), ("Ohr", "Schall", "Hörsinneszellen"), ("Gleichgewichtsorgan im Ohr", "Lage und Bewegung", "Gleichgewichtssinneszellen"), ("Nase", "Duftstoffe", "Riechsinneszellen"),
           ("Zunge", "Geschmacksstoffe", "Geschmackssinneszellen"), ("Haut", "Druck und Berührung", "Tastsinneszellen"), ("Haut", "Wärme und Kälte", "Temperatursinneszellen")]


def reihe(wer, bis, y):
    """Hörsinneszelle mit Härchen, Nerv mit Hülle, Gehirn"""
    haare = "".join('<path d="M%d 24 V%d" style="stroke:#5B4A1E;stroke-width:3.5;stroke-linecap:round"/>' % (128 + i * 7, 4 + i * 2.6) for i in range(6))
    furchen = '<path d="M436 38 q14 -10 22 4 q12 -12 24 0 M430 58 q16 -8 26 4 q12 -10 30 -2 M446 74 q14 -8 30 0" style="fill:none;stroke:#B9791C;stroke-width:2.5;stroke-linecap:round"/>'
    return ('<g class="hp-reihe" data-bis="%d" transform="translate(0 %d)"><text class="hp-wer" x="0" y="62" font-size="24">%s</text>%s<path class="hp-zelle" d="M124 24 H168 Q174 54 162 78 Q146 92 130 78 Q118 54 124 24Z"/><circle cx="146" cy="62" r="9" style="fill:#7B62A3"/>'
            '<path d="M160 78 Q176 60 200 56 H424" style="fill:none;stroke:#D98F5E;stroke-width:7"/>%s%s'
            '<path d="M424 52 q-2 -26 26 -30 q30 -8 46 14 q16 18 4 36 q-8 16 -30 14 q-26 6 -38 -10 q-10 -8 -8 -24Z" style="fill:#F5D88C;stroke:#B9791C;stroke-width:2.5"/>%s<text class="hp-text" x="524" y="62" font-size="22">hört</text></g>'
            % (bis, y, wer, haare, "".join('<rect x="%d" y="46" width="44" height="20" rx="9" style="fill:#F4EACB;stroke:#8A7A4C;stroke-width:1.5"/>' % x for x in (212, 264, 316, 368)), "".join('<circle class="hp-puls" cx="%d" cy="56" r="7"/>' % x for x in (206, 268, 330)), furchen))


SKRIPT = """<script>
/* Regler Hundepfeife: Eine Hörsinneszelle meldet nur Töne bis zu ihrer Grenze (data-bis in Hz) */
(function () {
  var box = document.querySelector("[data-hundepfeife]"); if (!box) return;
  var r = box.querySelector("#hp-hz"), aus = box.querySelector("#hp-aus"), reihen = [].slice.call(box.querySelectorAll(".hp-reihe")), bild = box.querySelector(".hp-bild");
  function tausend(x) { return String(x).replace(/\\B(?=(\\d{3})+(?!\\d))/g, "."); }
  function setzen() {
    var hz = r.value * 1000, teile = [];
    aus.textContent = tausend(hz) + " Hz";
    reihen.forEach(function (g) {
      var an = hz <= +g.getAttribute("data-bis");
      g.setAttribute("class", "hp-reihe" + (an ? " hp-an" : ""));
      g.querySelector(".hp-text").textContent = an ? "hört" : "hört nichts";
      teile.push(g.querySelector(".hp-wer").textContent + (an ? ": Sinneszelle meldet ein Signal" : ": kein Signal"));
    });
    bild.setAttribute("aria-label", "Modell bei " + tausend(hz) + " Hertz. " + teile.join(". ") + ".");
  }
  r.addEventListener("input", setzen); setzen();
})();
</script>
"""

FOLIEN = [
    titel(R.PHASE, "Sinnes&shy;organe und Reizarten", "Themenfeld 3.6", R.FOTOS.figur("netzhaut-rem", "Lichtsinneszellen, stark vergrößert: dünne gelbe Stäbchen und dicke rote Zapfen stehen dicht nebeneinander.", "Lichtsinneszellen im Auge, Elektronenmikroskop, Farben ergänzt.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Die Kette",
          auftrag(1, "<b>Ordne</b> die Begriffe zur richtigen Kette vom Reiz bis zur Reaktion.") + wort(["Mus-kel", "Reiz", "Ge-hirn", "Sin-nes-or-gan", "Re-ak-ti-on", "Nerv", "Nerv"]) + R.VORLESEN +
          loesung("Reiz → Sinnesorgan → Nerv → Gehirn → Nerv → Muskel → Reaktion")),

    folie("Impuls", kopfzeile("Impuls", 3, "eine Person probiert, alle beobachten still"), "Was ist in der Dose?",
          '<div class="do-raster"><div>' + DOSE + '</div><div><p class="pr-gross">Eine Person trägt eine Augenbinde. Sie bekommt eine geschlossene Dose.</p><p class="pr-gross pr-sonne"><b>„Finde heraus, was drin ist.“</b></p></div></div>', "pr-dunkel", "data-film"),

    fragenfeld(2, ["Wie hat sie es herausgefunden, ohne zu sehen?", "Was genau hat ihre Nase aufgenommen, was ihr Ohr?", "Was wollt ihr über unsere Sinne herausfinden?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 12, "zu zweit, Vorlesen im Tandem"), "Sieben Sinne",
          '<div class="pr-qr-raster"><div>' + auftrag(1, "<b>Lies</b> M1 auf dem Arbeitsblatt. Eine Person liest vor, die andere folgt mit dem Finger.") +
          auftrag(2, "<b>Ordne</b> danach jedem Sinnesorgan die Reizart zu. Fülle die Zeilen 1 bis 5.", "●○○") + auftrag(3, "<b>Ordne</b> alle sieben Sinne zu. Fülle auch die Spalte Sinneszellen.", "●●○") +
          '<p class="pr-hilfe">Ihr könnt auch im Portal zuordnen und selbst prüfen.</p></div>' + qr(R.ORDNER + "sinnesorgane/uebung/", "Übung im Portal") + '</div>'),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 8, "allein"), "Was macht eine Sinneszelle?",
          auftrag(1, "<b>Beschreibe</b> mit M2, was eine Sinneszelle mit dem Reiz macht. Zeichne ein Pfeildiagramm mit drei Kästchen.", "●●○") + SINNESZELLE +
          '<p class="pr-hilfe" style="font-size:23px;margin-top:6px">Die Sinneszellen im … nehmen … auf und wandeln den Reiz in ein … um.</p>'
          '<p class="pr-nachweis" style="bottom:28px">%s. Gehirn: OpenStax, CC BY 4.0. Nerv: eigene Zeichnung, vereinfacht.</p>' % R.FOTOS.nachweis("netzhaut-rem")),

    folie("Sicherung", kopfzeile("Sicherung", 7, "alle, ins Heft"), "Sinnesorgan, Reizart, Sinneszellen",
          '<div class="sinne-raster"><table class="pr-tab"><thead><tr><th>Sinnesorgan</th><th>Reizart</th><th>Sinneszellen</th></tr></thead><tbody>' +
          "".join('<tr class="pr-schritt" data-s="%d"><td>%s</td><td>%s</td><td>%s</td></tr>' % ((i + 1,) + z) for i, z in enumerate(TABELLE)) + '</tbody></table><div>' +
          R.FOTOS.figur("augenhintergrund", "Foto der Netzhaut: orangerote Fläche mit Adern und hellem Fleck.", "Netzhaut im Auge.") + R.FOTOS.figur("cochlea", "Hörschnecke einer Maus im Mikroskop, grün leuchtend, mit Reihen von Hörsinneszellen.", "Reihen von Hörsinneszellen in der Hörschnecke, leuchtend gefärbt.") +
          '</div></div><p class="pr-merk pr-schritt" data-s="8" style="max-width:830px;margin-top:-74px">Jede Sinneszelle meldet nur <b>ihre Reizart</b>. Sie wandelt den Reiz in ein <b>Nervensignal</b> um.</p>', "", "data-aufbau data-einfach"),

    folie("Transfer", kopfzeile("Transfer", 6, "allein, dann zu zweit"), "Die Hundepfeife",
          '<div class="pr-halb"><div><p class="pr-lead pr-klein-lead">Eine Hundepfeife pfeift. Der Hund reagiert. Wir hören nichts.</p>' + auftrag(1, "<b>Erkläre</b> das mit dem Begriff Sinneszelle.", "●●○", True) +
          auftrag(2, "<b>Erkläre</b>: Du reibst mit geschlossenen Augen vorsichtig über die Lider. Du siehst Lichtpunkte, obwohl kein Licht da ist.", "●●●", True) +
          '<p class="pr-hilfe" style="font-size:22px;margin-top:10px">Die Hörsinneszellen des Hundes …<br>Unsere Hörsinneszellen …<br>Die Lichtsinneszellen melden immer …</p></div>'
          '<div data-vermuten><p class="vm-frage"><b>Vermute</b>: Die Hundepfeife pfeift mit 30.000 Hz. Wessen Hörsinneszellen melden ein Signal?</p><div class="vm-wahl"><button type="button">nur Mensch</button><button type="button">nur Hund</button><button type="button">beide</button></div>'
          '<div class="vm-pruefen" data-hundepfeife><div class="rg-zeile"><label for="hp-hz" style="min-width:0">Tonhöhe</label><input type="range" id="hp-hz" min="1" max="50" value="5" step="1"><output for="hp-hz" id="hp-aus" style="min-width:140px">5.000 Hz</output></div>'
          '<svg class="rg-bild hp-bild" viewBox="0 0 640 224" role="img" aria-label="Modell: Hörsinneszelle von Mensch und Hund, je mit Nerv zum Gehirn."><g font-size="17"><text x="96" y="16">Hörsinneszelle</text><text x="294" y="16">Nerv</text><text x="432" y="16">Gehirn</text></g>'
          + reihe("Mensch", 20000, 22) + reihe("Hund", 45000, 124) + '</svg><p class="rg-hinweis">Modell, Werte gerundet: junge Menschen bis etwa 20.000 Hz, Hunde bis etwa 45.000 Hz.</p></div></div></div>'),

    folie("Reflexion", kopfzeile("Reflexion", 4, "allein, Zettel"), "Exit-Ticket",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' + auftrag(1, "<b>Nenne</b> zu drei Reizen das Sinnesorgan: Duft, Kälte, Ton.") +
          '<p class="pr-tipp">Neue Fragen kommen auf die Lernlandkarte.</p><p class="pr-tipp">Hausaufgabe, freiwillig: Beobachte eine Alltagssituation, zum Beispiel Kochen. Notiere, welche Reize du mit welchem Sinnesorgan aufnimmst.</p>'),
]

R.zeige("sinnesorgane", "Sinnesorgane und Reizarten (Bio 9)", "Präsentation Biologie Klasse 9: Sinnesorgane, Reizarten und Sinneszellen.", FOLIEN, stil=STIL, skript=SKRIPT, messen=True)
