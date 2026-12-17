# Entwurf 5 „Garden“: Startseite

Prototyp im Hallmark-Theme **Garden**, getrennt vom echten Portal. Es sind nur die Startseite und die Dateien dazu neu. Nichts Bestehendes ist geändert.

Ansehen: Ordner mit `python3 -m http.server` öffnen (Schriften laden über `file://` nicht). Neu bauen: `python3 entwuerfe/konzept-5-garden/werkzeug/bauen.py` (liest `projects.json`, `themenfelder.json`, `werkzeug/gistemp.csv`).

## Warum Garden

Felix' Briefing wünscht eine Serifenschrift für Überschriften, echte Fotos und Haarlinien statt Kartenraster. Das Theme Garden (Hallmark) bringt das mit: Vollkorn 600, Blattgrün, Haarlinien, Fotos bei Tageslicht. Gewählt aus einer Durchsicht aller 50 Themes, siehe `lernportal-umbau/tool-designs/`.

## Abweichungen von Garden (bewusst)

| Garden | Hier | Grund |
|---|---|---|
| Hanken Grotesk für Fließtext | Andika | LRS und DaZ, Andika ist die Schrift des Portals |
| Papier „Hafer“ (Creme) | Papier #F3F5E9, Grünstich | Creme gilt als KI-Look (Frontend Design, Impeccable) |
| Zahlen in Mediäval-Ziffern | Versalziffern | Mediäval-Ziffern lesen sich wie „I46“ für „146“ (LRS) |
| Nur Blattgrün und Ton | zusätzlich Gewässerblau für Geografie | Zwei Fächer brauchen zwei Orientierungsfarben |
| oklch()-Farben | Hex | Ältere Boards kennen oklch nicht |
| Keine Bewegung | keine Bewegung | gleich |

## Werkzeuge und Ergebnis (Startseite)

| Werkzeug | Ergebnis |
|---|---|
| Hallmark `sloplint` statisch | 0 FAIL, 0 WARN |
| Hallmark `sloplint --render` | 0 FAIL, 3 REFLEX (Nachrichtentitel umbrechen bei 320 px, ganze Sätze), Schrift beim Rendern über `file://` nicht geladen |
| Impeccable (`detect`, laufende Seite) | keine Befunde |
| unslop-anything `detect.js` | keine Befunde (nur statisch) |

Nicht gemessen: Handy und alte Boards auf echten Geräten.

## Symbole

Die Symbole der Themenfelder stammen aus dem Portal selbst (`assets/js/app.js`, Inline-SVG), hier als einfarbige Linien ohne Kachel, 22 px, in der Fachfarbe. Geprüft gegen Lucide 1.2.100 (ISC): Die Formen sind nicht identisch, also keine Kopie. Sie wirken wie eigene Zeichnungen im Stil von Lucide. Wer sie gezeichnet hat, ist im Portal nicht vermerkt. Vor einer Übernahme klären; Alternative: Lucide direkt (ISC, frei nutzbar, Namensnennung im Lizenztext).

## Offen

- Nur die Startseite. Fachseiten, Lernmodul und Themenübersicht folgen nach Felix' Urteil.
- Die Fotos aus Entwurf 1 sind kopiert, aber noch nicht eingebaut.
- Nachrichten-Texte sind aus Entwurf 4 übernommen (Stand 16.12.2026).
