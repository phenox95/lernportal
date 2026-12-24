#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, „Sinnesleistungen: Experimente mit Kontrolle“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, selbst, titel, folie, loesung, qr, bild  # noqa: E402

B = "../../bilder/"
G = R.GARDEN

STIL = """<style>
.st-fleck { position: relative; height: 330px; margin: 0 0 20px; background: #fff; }
.st-kreuz { position: absolute; left: 150px; top: 50%; width: 92px; height: 92px; margin-top: -46px; }
.st-punkt { position: absolute; right: 150px; top: 50%; width: 52px; height: 52px; margin-top: -26px; border-radius: 50%; background: #111; }
.st-drei { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 22px; margin-bottom: 18px; }
.st-drei > div { background: var(--color-paper-2); font-size: 20px; line-height: 1.35; }
.st-drei img, .st-drei svg { display: block; width: 100%; height: 150px; object-fit: cover; background: #fff; }
.st-drei h3 { margin: 12px 16px 4px; font-size: 27px; }
.st-drei p { margin: 0 16px 8px; }
.st-sammeln { display: grid; grid-template-columns: 330px minmax(0, 1fr); grid-gap: 36px; }
.st-sammeln .pr-qr-block { margin: 0 auto; }
</style>
"""

ZIRKEL = R.grafik("0 0 360 150", "Zwei Zirkelspitzen berühren die Haut eines Fingers.",
                  '<rect width="360" height="150" style="fill:#F7F3EA"/><path d="M0 104 Q90 88 180 92 Q290 96 360 86 V150 H0Z" style="fill:#E5AE8E;stroke:#9B6044;stroke-width:2"/>'
                  '<g style="fill:none;stroke:#C98A6A;stroke-width:1.6"><path d="M10 118 Q100 100 190 106 T360 100 M10 131 Q110 112 200 119 T360 113 M20 144 Q120 125 210 132 T360 127"/></g>'
                  '<g style="stroke:#54605C;stroke-width:1.5"><path d="M176 -10 L140 66 L146 91 L153 70 L190 -6Z" style="fill:#C9D0CC"/><path d="M190 -10 L224 66 L219 91 L211 70 L176 -6Z" style="fill:#AEB8B3"/><path d="M140 66 L146 91 L153 70Z M224 66 L219 91 L211 70Z" style="fill:#2E3936"/></g>')

FOLIEN = [
    titel(R.PHASE, "Sinnes&shy;leistungen", "Experimente mit Kontrolle, Pflichtexperiment", R.FOTOS.figur("augenhintergrund", "Foto der Netzhaut: orangerote Fläche mit Adern. Links ein heller Fleck, dort verlässt der Sehnerv das Auge.", "Blick auf die Netzhaut im Auge.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Sinnesorgan und Reizart",
          auftrag(1, "<b>Ergänze</b> die Tabelle in deinem Heft.") + '<table class="pr-tab" style="max-width:700px;font-size:24px"><thead><tr><th>Sinnesorgan</th><th>Reizart</th></tr></thead><tbody>'
          '<tr><td>Auge</td><td>…</td></tr><tr><td>…</td><td>Schall</td></tr><tr><td>Nase</td><td>…</td></tr><tr><td>…</td><td>Druck und Berührung</td></tr></tbody></table>' + R.VORLESEN +
          loesung("Auge: Licht. Ohr: Schall. Nase: Duftstoffe. Haut: Druck und Berührung.")),

    folie("Impuls", kopfzeile("Impuls", 3, "alle stehen auf"), "Probiert es aus",
          '<div class="st-fleck" role="img" aria-label="Großes Kreuz links, schwarzer Punkt rechts"><svg class="st-kreuz" viewBox="0 0 92 92" aria-hidden="true"><path d="M46 4 V88 M4 46 H88" stroke="#111" stroke-width="16"/></svg><span class="st-punkt"></span></div>'
          '<p class="pr-gross">Schließt das linke Auge. Schaut mit dem rechten Auge nur auf das Kreuz. Geht langsam näher an die Wand.</p>'),

    fragenfeld(2, ["Was ist passiert?", "Wer hat es auch erlebt?", "Warum merken wir das im Alltag nicht?", "Was wollt ihr über eure Sinne herausfinden?"]),

    folie("Überblick", kopfzeile("Überblick", 0, "alle"), "Drei Stationen",
          '<div class="st-drei"><div>' + R.FOTOS.img("augenhintergrund", "Netzhaut mit hellem Fleck") + '<h3>A Blinder Fleck</h3><p>Messung: Abstand Auge und Karte, bei dem der Punkt verschwindet.</p><p><b>Kontrolle:</b> beide Augen offen.</p></div>'
          '<div>' + ZIRKEL + '<h3>B Zwei Spitzen</h3><p>Messung: kleinster Abstand, bei dem du noch zwei Spitzen spürst.</p><p><b>Kontrolle:</b> manchmal nur eine Spitze.</p></div>'
          '<div>' + R.FOTOS.img("cochlea", "Hörschnecke im Mikroskop") + '<h3>C Hörbereich</h3><p>Messung: höchster Ton, den du sicher hörst.</p><p><b>Kontrolle:</b> manchmal kein Ton.</p></div></div>'
          '<div class="pr-halb"><p style="margin:0;font-size:23px"><b>Rollen:</b> Versuchsperson, Messperson, Protokoll. Wechselt nach jeder Versuchsperson.</p>'
          '<p style="margin:0;font-size:23px">Zufallsplan, Hörtest und Gruppenwert: <a href="../stationen/" target="_blank" rel="noopener">Sinnes-Stationen öffnen</a></p></div>'
          '<p class="pr-nachweis">A: %s. C: %s. B: eigene Zeichnung.</p>' % (R.FOTOS.nachweis("augenhintergrund"), R.FOTOS.nachweis("cochlea"))),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 10, "zu viert, Planungsbogen"), "Plant euer Experiment",
          '<div class="pr-qr-raster"><div>' + auftrag(1, "<b>Formuliere</b> eine Hypothese für eure Station. ●○○: Kreuze eine Vermutung an.", "●●○") + auftrag(2, "<b>Erkläre</b>, wozu die Kontrolle auf der Stationskarte dient.", "●●○") +
          auftrag(3, "<b>Beurteile</b>, ob die Kontrolle reicht, um Raten zu erkennen. Plane eine Verbesserung.", "●●●") + auftrag(4, "<b>Verteilt</b> die Rollen: Versuchsperson, Messperson, Protokoll.") +
          '<p class="pr-hilfe">Ich vermute: Je …, desto …<br>Die Kontrolle zeigt, ob …</p>' + wort(["Hy-po-the-se", "Kon-trol-le", "Mess-wert", "Ver-suchs-per-son"]) + '</div>' + qr(R.ORDNER + "sinnes-stationen/stationen/", "Sinnes-Stationen") + '</div>'),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 18, "zu viert"), "Messt mit Kontrolle",
          '<div class="pr-qr-raster"><div>' + auftrag(1, "<b>Führe</b> das Experiment mit 2 Versuchspersonen <b>durch</b>. Trage jeden Wert ein, auch die Kontrolle.", "●○○") + auftrag(2, "<b>Berechne</b> den Mittelwert eurer Gruppe.", "●●○") +
          '<p class="pr-hilfe"><b>Sicherheit:</b> Zirkelspitzen nur leicht aufsetzen, nie ins Gesicht. Hörtest immer leise beginnen. Bei Unwohlsein aufhören.</p></div>' + qr(R.ORDNER + "sinnes-stationen/stationen/", "Sinnes-Stationen") + '</div>'),

    folie("Sicherung", kopfzeile("Sicherung", 5, "Gruppe"), "Unsere Klassentabelle",
          '<div class="st-sammeln"><div>' + auftrag(1, "<b>Sende</b> euren Gruppenwert: Portalseite, Abschnitt „Gruppenwert senden“. Haltet den QR-Code vor die Kamera.", klein=True) + qr(R.ORDNER + "sinnes-stationen/stationen/#senden", "Gruppenwert senden") +
          '<p class="pr-tipp">Ohne Gerät: Ruft euren Wert.</p></div><div data-qr-sammeln data-key="lp-sinnes-stationen-tabelle" data-namen="A=Blinder Fleck|B=Zwei Spitzen|C=Hörbereich"></div></div>'),

    folie("Reflexion", kopfzeile("Reflexion", 4, "alle"), "Blitzlicht",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' + auftrag(1, "<b>Nenne</b> ein Ergebnis, das dich überrascht hat, und ein Problem beim Messen.") +
          '<p class="pr-tipp">Danach: Material aufräumen. Planungsbogen in die Gruppenmappe.</p><p class="pr-tipp">Hausaufgabe, freiwillig: Miss die Zweipunktschwelle an deinem Handrücken mit zwei Zahnstochern.</p>'),
]

R.zeige("sinnes-stationen", "Sinnesleistungen: Experimente mit Kontrolle (Bio 9)", "Präsentation Biologie Klasse 9: Drei Stationen zu Sehen, Tasten und Hören.", FOLIEN, stil=STIL, messen=True)
