# Entwurf 3 „Lernraum“ (Contemporary Learning Space)

Prototyp, **nicht Teil des produktiven Portals**. Kein Link aus dem Portal hierher, keine bestehende Datei geändert. Alle Seiten tragen `noindex`. Einstieg: `uebersicht.html`.

| Datei | Seitentyp | Dramaturgie |
|---|---|---|
| `index.html` | Startseite | Titelblatt: Leitsatz, großes Bild, zwei Fachtore, Fragen-Treppe, Wärmestreifen als Datenband, Meldungen |
| `biologie.html` | Fachübersicht | Inhaltsverzeichnis: festes Verzeichnis links, Kapitel je Themenfeld rechts |
| `geografie.html` | Fachübersicht | Doppeljahrgänge nebeneinander, Orte mit Koordinaten, Bild-Text-Wechsel |
| `klimawandel.html` | Themenübersicht | Das Thema in vier Fragen, je Frage das Material, zwei Sichten auf die COP31 |
| `materialien.html` | Materialübersicht | Register mit Suche und Filtern (Fach, Klasse, Format) |
| `lernmodul.html` | Lernmodul | Eigener Modus ohne Hauptnavigation, Aufgabe links, Arbeitsfläche rechts, 4 Schritte |

Inhalte sind echt: Titel, Beschreibungen, Klassen und Themenfelder stammen aus `projects.json` und `themenfelder.json` (Stand 16.12.2026), Meldungen aus `nachrichten.json`. Links zu einzelnen Stunden führen ins Live-Portal. Das Lernmodul ist eine Neufassung von „Wettlauf der Signale“ (`biologie/klasse-9/nervensystem/erregungsleitung/`) mit denselben Werten. Die kurzen Teaser-Fragen auf den Fachseiten (zum Beispiel „Was haben eine Zwiebel, ein Blatt und deine Haut gemeinsam?“) sind für den Entwurf formuliert und keine Leitfragen der Stunden.

## Bestandsaufnahme des Repos (vor dem Entwurf)

- **Aufbau:** statische Seiten ohne Build. `index.html` (Start), `biologie/`, `geografie/`, `alle/`, `themenfeld/`, `begriffe/`, `kalender/`, `fakten/`, `bne/`, `nachrichten/`, `suchsel/`, `labor/`, `lehrkraft/`, `hilfe/`. Materialien liegen unter `<fach>/klasse-N/<themenfeld>/<material>/`.
- **Daten:** `projects.json` (114 Einträge, 111 sichtbar in Bio und Geo; Felder `title`, `subject`, `grade`, `type`, `description`, `path`, `themenfeld`, `sichtbar`), `themenfelder.json` (RLP-Themenfelder mit `nr`, `titel`, `klassen`, `slug`, `kurz`, `bezuege`), `nachrichten.json`, `impuls.json`, `kalender.json`, `bne.json`, `mythen.json`.
- **CSS:** `styles.css` (Portal), `material.css`, `materialseite.css`, `praesentation*.css`, `lernmodul.css`, `schlicht.css` (Stil B, opt-in), `themenfarben.css` und weitere je Werkzeug.
- **JS:** `nav.js` (Navigation aus einer Liste `SEITEN`, Kopfleiste und Handy-Leiste), `prefs.js` (Lesemodus: Größe, Abstand, Hell/Dunkel; Offline und „Zuletzt geöffnet“), `app.js` (Liste, Suche, Filter), `material.js`, `lernmodul.js`, `praesentation.js`, Spiele in `assets/games/`.
- **Abhängigkeiten, die eine Übertragung schützen muss:** `data-root` und `data-page` am `body`, `nav.js` als einzige Quelle der Navigation, `prefs.js` im `head` (Lesemodus vor dem ersten Zeichnen, Service Worker), Pfade in `projects.json`, `lp-spiel-daten` in Präsentationen (Begriffe-Seite liest sie), `rueckweg.js`.
- **Folgerung:** Der Entwurf lässt sich als neues Stylesheet plus neue Seitenvorlagen für Start, Fach- und Themenseiten übertragen. Präsentationen, Spiele und Simulationen bleiben unberührt. Lernmodule bekommen die Arbeitsflächen-Hülle erst einzeln und nach Test.

## Designsystem

Alles steht in **`lernraum.css`** (Variablen, Lesemodus, Grundelemente, Raster, Bausteine, Lernmodul) mit Kommentar am Anfang. `seiten.css` enthält nur die Kompositionen der Seitentypen. `lernraum.js` setzt den Lesemodus und klappt Menü und Lesemodus-Feld auf.

- **Schrift:** Überschriften *Archivo* in leicht breitem Schnitt (font-stretch 112 %, Groteskschrift mit Charakter). Bricolage Grotesque wurde verworfen, weil sie auf KI-generierten Seiten inzwischen sehr häufig ist, Text *Andika* wie im Portal. Bewusst **keine Serifenschrift**: Die bleibt Entwurf 1 vorbehalten, damit sich die Entwürfe wirklich unterscheiden. Im Lesemodus wählbar: alles in Andika, oder Atkinson Hyperlegible Next.
- **Farben:** Papier `#F4F2EC`, Tinte `#1D201B`, Grau `#565A51`. Biologie Salbei `#3D6A4C`, Geografie Terrakotta `#A04B2C`, Interaktion Blaugrau `#2E5A6E`. Alle Textfarben mit mindestens 4,5:1 auf Papier geprüft, Rahmen von Bedienelementen 3,3:1.
- **Farbe als Orientierung:** senkrechter Fachstreifen am linken Rand, Fachfarbe nur an Nummern, Linien und Unterstreichungen. Alles Bedienbare ist blaugrau oder schwarz umrandet.
- **Formen:** keine Rundungen, keine Schatten, keine Icons. Haarlinien statt Kästen, große Zahlen als Anker, Pfeile als Textzeichen.
- **Lesemodus:** Schriftgröße (3 Stufen), Zeilenabstand (normal, weit mit mehr Wortabstand), Schrift (3), Darstellung (Papier, hoher Kontrast, dunkel), Bewegung (normal, ohne). Speichert nur im Browser.
- **Ältere Boards:** kein `color-mix()`, kein `:has()`, keine Container-Queries, kein Nesting. `clamp()` nur mit Ersatzwert.

## Lizenzen und Quellen

| Datei | Urheber, Lizenz |
|---|---|
| `schrift/archivo.woff2` | The Archivo Project Authors (Omnibus-Type), SIL Open Font License 1.1, `schrift/OFL-archivo.txt` |
| `schrift/atkinson-hyperlegible-next.woff2` | The Atkinson Hyperlegible Next Project Authors (Braille Institute), SIL OFL 1.1, `schrift/OFL-atkinsonhyperlegiblenext.txt` |
| `schrift/andika-*.woff2` | SIL International, SIL OFL 1.1, `schrift/OFL-andika.txt` (Kopie aus `assets/fonts/`) |
| `bilder/erde.webp` | „Blue Marble“, NASA Goddard Space Flight Center, Reto Stöckli, gemeinfrei (aus `daten/hoehe/`) |
| `bilder/streifen.webp` | Ed Hawkins (SVG: CarlinMack), CC BY-SA 4.0, Wikimedia Commons (aus `klima-info`) |
| `bilder/keeling.webp` | Oeneis, Daten NOAA/ESRL und Scripps, CC BY-SA 4.0, Wikimedia Commons (aus `klima-info`) |
| `bilder/wiese.webp` | 4028mdk09, CC BY-SA 3.0, Wikimedia Commons (aus `impuls.json`) |
| `bilder/thermostat.webp` | Uki_71, CC0, Wikimedia Commons (aus `impuls.json`) |
| `bilder/platine.webp` | Raimond Spekking, CC BY-SA 4.0, Wikimedia Commons (aus `impuls.json`) |
| Modell im Lernmodul | eigene Zeichnung |

Keine erkennbaren Personen. Die Fachbilder `assets/img/fach/*.webp` sind bewusst nicht verwendet, weil ihre Lizenz im Repo noch fehlt.

## Werkzeuge aus dem Briefing

Nicht installiert. Gearbeitet wurde mit den Grundsätzen des Skills *frontend-design* (eigene Schriftwahl, keine generischen Kartenlisten, klare Haltung). Hallmark, UI UX Pro Max, Impeccable und genjutsu sind für den Prototyp nicht nötig gewesen. Für die Übertragung wäre am ehesten *Impeccable* als Prüfwerkzeug sinnvoll (Schwächen aufdecken), weil es ohne Build an bestehenden Seiten arbeitet. Das ist ungeprüft.

## Selbsteinschätzung (Briefing Abschnitt 9)

| Kriterium | Einschätzung |
|---|---|
| Eigenständigkeit | Hoch. Große Groteskschrift, Fragen-Treppe, Koordinaten statt Kacheln und Fachstreifen sind wiedererkennbar. Risiko: wirkt auf manche kühl, eher „Designbüro“ als „Natur“. |
| Eignung als Lernportal | Gut. Jede Einheit beginnt mit einer Frage, Reihen stehen in Unterrichtsfolge, Register mit Filtern. Schwäche: Die Startseite zeigt wenig Bilder aus Biologie. |
| Orientierung Kl. 7–10 | Gut für 9/10. Für Klasse 7 sind die riesigen Überschriften und die langen Kapitelseiten ein Risiko: Wer schwach liest, scrollt lange. Ein „Weiter in der Reihe“ fehlt noch. |
| Lesbarkeit, Barrierearmut | Stark: Andika, 18 px Grundgröße, Lesemodus mit 5 Einstellungen, Kontraste geprüft, Rückmeldung nie nur über Farbe, Vorlesen im Lernmodul. Schwäche: Die Display-Schrift ist eng gesetzt; wer sie nicht mag, muss im Lesemodus „Nur Andika“ wählen. |
| Mobile Bedienbarkeit | Gut. Geprüft von 320 bis 1920 px ohne Überlauf, Ziele mind. 44 px. Das Modell im Lernmodul ist am Handy klein (SVG wird nur gestaucht). |
| Interaktive Lernmodule | Stark: eigener Modus mit Schrittleiste, fester Fußleiste und großer Fläche; die Hülle lässt sich auf andere Module übertragen. |
| Technische Umsetzbarkeit | Gut. Reines HTML/CSS/JS, nutzt dieselben JSON-Dateien. Die Seiten sind hier statisch erzeugt; im Portal müssten Fach- und Themenseiten aus den JSON-Daten gebaut werden (wie `app.js` es heute tut). |
| Wartbarkeit | Mittel bis gut. Ein Stylesheet, wenige Bausteine. Die Themenseite Klimawandel ist redaktionell geschrieben und braucht für jedes Thema Handarbeit (Fragen, Texte). |
