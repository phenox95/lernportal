# Entwurf 1: Scientific Editorial

Prototyp für die Neugestaltung des Lernportals. Leitbild: ein hochwertiges Wissenschaftsmagazin. Große Serifentitel, echte Fotografien mit vollständiger Bildzeile, asymmetrische Raster, Haarlinien statt Kästen, viel Weißraum.

**Dieser Ordner ist vom Portal getrennt.** Er ändert keine bestehende Datei, steht nicht in `projects.json` und ist für Suchmaschinen gesperrt (`noindex`). Links zu einzelnen Materialien führen ins bestehende Portal.

## Seiten

| Datei | Seitentyp | Dramaturgie |
|---|---|---|
| `index.html` | Startseite | Titelblatt: Leitfrage in großer Serife, Titelfoto läuft asymmetrisch nach rechts aus, Bildzeile links daneben. Fächer, drei aktuelle Themen, Lernmodule, Nachhaltigkeitsziele als Balkengrafik, Nachrichten |
| `biologie.html` | Fachübersicht | Ressort: Themenfelder in wechselnden Formaten (großes Bild links, Text rechts; reine Textseite mit Kennzahl; Bildpaar). Bildzeilen mit Vergrößerung |
| `geografie.html` | Fachübersicht | Bild über die volle Breite, Risikoräume als Register von Orten mit Koordinaten, 9/10 nach Maßstab (lokal, global, weltweit verflochten) |
| `klimawandel.html` | Themenübersicht | Dossier: Inhaltsverzeichnis neben dem Titel, zwei wissenschaftliche Abbildungen mit Lesehilfe, fünf Unterthemen mit Material, Interaktives, Begriffe, Meldungen |
| `materialien.html` | Materialübersicht | Register: Filter (Fach, Klasse, Format) und Suche, gruppiert nach Themenfeld. Liest `../../projects.json` |
| `lernmodul.html` | Lernmodul | Werkbank: schmale Kopfleiste, Schrittleiste, Aufgabe und Modell nebeneinander (Handy: Modell oben), feste Leiste für Zurück und Weiter |

## Designsystem

Alle Grundwerte stehen in **`css/system.css`** (Farben, Schriften, Größen, Abstände, Linien, Lesemodus). Wer das Konzept ins Portal überträgt, beginnt mit dieser Datei. Komponenten stehen in `css/editorial.css`, die Seitentypen in `css/seiten.css`, das Lernmodul in `css/lernmodul.css`.

- **Farben:** Papier `#F3F0E8`, Graphit `#252923`. Je Fach genau eine Farbe: Biologie Salbei `#78836B` (Text `#4C5641`), Geografie Terrakotta `#B56F4C` (Text `#8A4628`), fächerübergreifende Themen Blaugrau `#8498A0` (Text `#43606B`). Alle Textfarben haben auf Papier mindestens 5,9:1 Kontrast. Die hellen Fachfarben nur für Linien und Flächen (3,5:1).
- **Schrift:** Überschriften in **Newsreader** (Serife mit optischer Größe), Text und Bedienung in **Andika** (wie im Portal). Im Lesemodus zusätzlich **Atkinson Hyperlegible Next** oder „Nur eine Schrift“.
- **Maße:** Fließtext 18 px, Zeilenhöhe 1,6, höchstens 62 Zeichen pro Zeile, Bildzeilen nie kleiner als 15 px, alle Bedienelemente mindestens 44 px.
- **Kanten:** keine Schatten, keine runden Flächen. Gliederung über 1-px-Haarlinien und 2-px-Linien.

## Lesemodus

Knopf „Lesemodus“ in der Kopfleiste jeder Seite, auch im Lernmodul. Einstellbar: Schriftgröße (4 Stufen), Zeilenabstand (normal, weit, mit mehr Wort- und Zeichenabstand), Schriftart, Farben (Papier, hoher Kontrast, dunkel), ruhige Seite (kleinere Bilder, eine Spalte). Gespeichert nur im Browser (`localStorage`, Schlüssel `lp-entwurf1-lesen`).

## Technik

- Reines HTML, CSS und JavaScript, kein Build, keine externen Dienste, keine Schriften von Google zur Laufzeit.
- JavaScript in ES5 (kein `fetch`, keine Pfeilfunktionen), damit ältere Board-Browser es ausführen.
- CSS ohne `color-mix()`, `:has()`, Verschachtelung, `inset` und `aspect-ratio`. `clamp()` nur mit festem Ersatzwert davor. Bildhöhen fest statt Seitenverhältnis.
- `prefers-reduced-motion`: Das Modell im Lernmodul springt sofort ins Endbild.
- Die Materialübersicht liest dieselbe `projects.json` wie das Portal. Außerhalb des Repos (Vorschau) nimmt sie den Auszug in `daten/`.

## Schriften (alle SIL Open Font License 1.1)

| Datei | Schrift | Urheber |
|---|---|---|
| `fonts/newsreader-var.woff2`, `newsreader-italic-var.woff2` | Newsreader (variabel, lateinischer Zeichensatz) | Production Type |
| `fonts/andika-regular.woff2`, `andika-bold.woff2` | Andika (Kopie aus `assets/fonts/`) | SIL International |
| `fonts/atkinson-next-var.woff2` | Atkinson Hyperlegible Next (variabel) | Braille Institute of America |

Bildquellen: siehe [LIZENZEN.md](LIZENZEN.md).

## Repo-Notiz (Stand 16.12.2026, Commit fbc4acb)

Kurz untersucht, bevor der Entwurf entstand:

- **Seitenstruktur:** Übersichtsseiten `index.html`, `biologie/`, `geografie/`, `themenfeld/?fach=…&nr=…` (eine Seite für alle Themenfelder), `alle/`, `begriffe/`, `bne/`, `nachrichten/`, `woche/`, `fakten/`, `suchsel/`, `kalender/`, `hilfe/`. Stunden liegen unter `<fach>/klasse-<n>/<themenfeld>/[<reihe>/]<stunde>/`.
- **CSS:** `styles.css` (Portal, 672 Zeilen), `material.css` und `materialseite.css` (Stunden), `praesentation.css` und `praesentation-design.css`, `lernmodul.css`, `schlicht.css`, `themenfarben.css`. Andika liegt in `assets/fonts/`.
- **JavaScript:** `nav.js` (Navigation aus einer Liste `SEITEN`), `app.js` (Listen, Suche und Filter aus `projects.json`, 1.179 Zeilen), `prefs.js` (Lesemodus, „Zuletzt geöffnet“, Offline-Speicher), `material.js`, `materialseite.js`, `rueckweg.js`, `lernmodul.js`, `praesentation.js` und Spiele in `assets/games/`.
- **Daten:** `projects.json` (114 Einträge, davon 60 Materialseiten, 24 Suchsel, 14 Präsentationen, 9 Lernmodule, 1 Simulation), `themenfelder.json` (RLP-Themenfelder), `bne.json`, `nachrichten.json`, `impuls.json`, `mythen.json`, `kalender.json`. `tools/check.py` prüft die Einträge.
- **Was ein Umbau berührt:** Nur die Übersichtsseiten mit `styles.css`, `nav.js` und `app.js`. Präsentationen, Spiele und Lernmodule haben eigene Stile und bleiben unberührt, solange `material.css`, `lernmodul.css` und `praesentation*.css` nicht geändert werden. `sw.js` (Offline-Speicher) muss neue Dateien kennen.
- **Fund für die Übertragung:** Die Beschreibungen in `projects.json` sind oft für Lehrkräfte geschrieben („Do Now, Impuls, Fragenentwicklung …“, „Die SuS entwickeln …“). Für Schülerseiten fehlt ein kurzes Feld in Schülersprache. Der Entwurf zeigt auf den Fachseiten deshalb nur Titel und Format.
