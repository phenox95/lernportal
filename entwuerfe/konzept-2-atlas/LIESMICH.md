# Entwurf 2: Digitaler Wissensatlas

Prototyp für die Neugestaltung des Lernportals. **Getrennt vom produktiven Portal**: Keine bestehende Datei wurde geändert. Die Seiten lesen nur Daten aus dem Repository (über `werkzeug/daten-bauen.py`) und verlinken auf das echte Portal.

## Die Idee

Das Portal wird ein Schulatlas, der digital geworden ist. Jede Seite ist ein **Blatt** mit Kolumnentitel, Legende und Fundstellen.

- **Geografie ordnet nach Raum**: Weltkarte (Equal Earth, flächentreu) mit Planquadraten A bis L und 1 bis 6, wie im Schulatlas. Die Fachseite gliedert nach **Maßstabsebenen** (lokal, regional, global).
- **Biologie ordnet nach Größe**: eine Maßstabsleiste in Zehnerpotenzen, vom Wald (10³ m) bis zur DNA (10⁻⁹ m). Auf der Fachseite läuft sie beim Lesen mit.
- **Fundstelle** statt Schlagwort: Jedes Material hat im Register ein Planquadrat (Geografie) oder eine Größenordnung (Biologie).
- **Signaturen** statt Icons: Form = Format (■ Materialseite, ▲ Präsentation, ● Lernmodul/Übung, ◆ Simulation, □ Suchsel), Farbe = Fach.
- **Weiße Flecken**: Themenfelder ohne Material werden ehrlich als „noch nicht kartiert“ gezeigt.
- **Kernbereich und Ergänzung**: Hauptkarten (Biologie, Geografie, Themen) und Beikarten (Nachhaltigkeit, Nachrichten, Fakten-Check, Kalender) im Menü.
- **Daten als Bilder**: Warming Stripes, Keeling-Kurve, Meeresspiegel, Strom aus Wind und Sonne, 683 echte Erdbeben. Alle aus offenen Quellen.

## Seiten

| Datei | Seitentyp | Charakter |
|---|---|---|
| `index.html` | Startseite | Titelblatt: Weltkarte als Titelbild, Maßstabsleiste, Fächer als Inhaltsverzeichnis, Thema der Woche, Lernmodule, SDG-Balken, Meldungen |
| `biologie.html` | Fachübersicht Biologie | Zoom von groß nach klein, mitlaufende Maßstabsleiste, Zahl oder Foto je Stufe |
| `geografie.html` | Fachübersicht Geografie | Karte mit Ebenen und Ortsregister, Gliederung nach Maßstabsebenen, Stromdiagramm |
| `klimawandel.html` | Themenübersicht | Warming Stripes als Titelbild, drei Messreihen mit „Lies so“, vier Schritte als Inhaltsverzeichnis, Begriffe, Beikarte, Bezug zu Biologie |
| `register.html` | Materialübersicht | Atlasregister: eine Zeile je Material, Suche, Filter, nach Thema oder A bis Z, Fundstelle |
| `lernmodul-erdbeben.html` | Lernmodul | Neues Beispiel „Wo bebt die Erde?“ (Geo 7, 3.1): vermuten, beobachten, erklären, beurteilen. Schmale Leiste, große Karte |

Alle Titel, Beschreibungen, Reihen, Klassen und Links stammen aus `projects.json` (Stand 16.12.2026, 111 sichtbare Materialien). Einleitungstexte der Themenfelder und das Lernmodul sind neu geschrieben.

## Dateien

- `atlas.css`: Designsystem mit Kommentaren (Schriften, Farben, Lesemodus, Blatt, Legende, Abbildungen, Listen, Karten, Aufgaben)
- `atlas.js`: Lesemodus, Menü, Weltkarte, Orte, Liniendiagramm, Materialliste, Vorlesen
- `daten.js`: erzeugt, nicht von Hand ändern (`python3 entwuerfe/konzept-2-atlas/werkzeug/daten-bauen.py`)
- `werkzeug/kopf-einsetzen.py`: setzt den gemeinsamen Kopf und Fuß in die Seiten ein (nur beim Bauen des Entwurfs)
- `fonts/`, `bilder/`: siehe Lizenzen

## Designsystem in Kürze

| Rolle | Wert | Verwendung |
|---|---|---|
| Papier | `#F3F0E8` | Grund |
| Tinte | `#252923` | Text, Linien (13:1) |
| Nebentext | `#5E6158` | 5,5:1 |
| Biologie | `#78836B` Fläche, `#4F5B43` Text | Salbei |
| Geografie | `#B56F4C` Fläche, `#8F4E2E` Text | Terrakotta |
| Klima, Wasser | `#8498A0` Fläche, `#46616B` Text | Blaugrau |

- Schrift: **Andika** für Text und Bedienung (wie im Portal), **Source Serif 4** für Überschriften und kursiv für Orts- und Bildnamen (wie Gewässernamen im Atlas).
- Keine Rundungen, keine Schatten, keine Verläufe (Ausnahme: Farbskala der Warming Stripes). Linien statt Kästen.
- Farbe trägt nie allein Bedeutung: Signaturen haben Formen, Kurven sind beschriftet, Diagramme haben „Lies so“.
- Lesemodus: Schriftgröße (3 Stufen), Zeilenabstand, Schrift (mit Serifen oder nur Andika), Darstellung (Papier, Hoher Kontrast, Dunkel). Gespeichert nur im Browser.
- Ältere Boards: kein `color-mix()`, kein `:has()`, keine Container-Queries, kein `?.`. `clamp()` und `position: sticky` haben Ersatzwerte.

## Lizenzen

- **Andika**: SIL International, SIL Open Font License 1.1 (Kopie aus `assets/fonts/`, damit der Entwurf allein läuft)
- **Source Serif 4**: Adobe (Frank Grießhammer), SIL Open Font License 1.1, über Google Fonts geladen und selbst gehostet
- Zwiebelzellen: loganrickert, CC BY 2.0, Wikimedia Commons (Onion Epidermis Cells W.M. 40x - 276.jpg)
- Purkinje-Zellen: Santiago Ramón y Cajal (1899), gemeinfrei, Wikimedia Commons (PurkinjeCell.jpg)
- Blue Marble: NASA Goddard Space Flight Center, gemeinfrei (liegt schon unter `daten/hoehe/`)
- Ätna: Walter Isack, CC BY-SA 3.0 AT; Thermostat: Uki_71, CC0 (beide schon unter `assets/img/impuls/`)
- Küsten: Natural Earth, gemeinfrei. Erdbeben: USGS, gemeinfrei. Plattengrenzen: Peter Bird (2003), ODC-BY 1.0. Meeresspiegel: EPA/CSIRO/NOAA, PDDL 1.0. Strom: Bundesnetzagentur SMARD.de, CC BY 4.0
- Temperatur: NASA GISS GISTEMP v4, gemeinfrei, über datasets/global-temp (CC BY 4.0), Datei `werkzeug/gistemp.csv`
- CO₂: NOAA Global Monitoring Laboratory, gemeinfrei, über datasets/co2-ppm, Datei `werkzeug/co2-mlo.csv`

## Notiz zum Repository (Stand 16.12.2026, Commit fbc4acb)

- **Seitenstruktur**: Portalseiten `index.html`, `biologie/`, `geografie/`, `alle/`, `begriffe/`, `bne/`, `nachrichten/`, `fakten/`, `kalender/`, `suchsel/`, `woche/`, `hilfe/`. Material liegt unter `<fach>/klasse-<n>/<themenfeld>/[<reihe>/]<stunde>/`. Weiterleitungen alter Pfade bleiben.
- **CSS**: `styles.css` (Portal), `material.css` (Materialseiten), `praesentation*.css`, `lernmodul.css`, dazu Sonderstile (`schlicht.css` für Stil B, `themenfarben.css`). Farben und Schrift als Variablen am Dateianfang.
- **JS**: `nav.js` (eine Liste `SEITEN` für die Navigation), `app.js` (Listen, Suche, Filter), `prefs.js` (Lesemodus, `localStorage`), `material.js`/`materialseite.js`/`rueckweg.js` (Kopf, Dateiliste, Reihen-Navigation), `praesentation.js` (Werkzeuge der Folien), `lernmodul.js` (Übungen mit Selbstprüfung), Spiele in `assets/games/`.
- **JSON**: `projects.json` (Materialien, Pflichtfelder geprüft von `tools/check.py`), `themenfelder.json` (RLP-Themenfelder, Ordnernamen, Bezüge), `bne.json`, `impuls.json`, `nachrichten.json`, `mythen.json`, `kalender.json`; Messdaten in `daten/`.
- **Abhängigkeiten, die eine Umstellung beachten muss**: Präsentationen und Lernmodule bringen ihre eigenen Stile mit und laden kein `styles.css`. Die Begriffe-Seite liest `lp-spiel-daten` aus den Präsentationen. `sw.js` speichert Seiten offline. Gedruckte QR-Codes zeigen auf feste Pfade.
- **Folgerung für eine Übernahme**: Zuerst nur die Portalseiten (Start, Fach, Themenfeld, Alle, Begriffe) umstellen, über `styles.css` und `nav.js`. Materialseiten, Präsentationen und Lernmodule bleiben unberührt, bis eine eigene Prüfung stattgefunden hat.
