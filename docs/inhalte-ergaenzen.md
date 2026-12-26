# Inhalte ergänzen

Anleitung für neue Materialien, die Felder in `projects.json`, Materialseiten, Impuls der Woche und Themenfelder.

## Inhalte ergänzen

1. Lege einen Ordner für das neue Material an, z. B. `biologie/klasse-10/meiose/`.
2. Lege die Startdatei der Anwendung dort als `index.html` ab.
3. Ergänze einen Eintrag in `projects.json`:

```json
{
  "title": "Meiose",
  "subject": "Biologie",
  "grade": "Klasse 10",
  "type": "Interaktive Präsentation",
  "description": "Chromosomenverteilung während der Meiose.",
  "path": "biologie/klasse-10/meiose/",
  "themenfeld": "Zellteilung",
  "dauer": "45 Min.",
  "niveau": "F–G",
  "datum": "2026-11-03",
  "sichtbar": true
}
```

4. Änderungen in den `main`-Branch hochladen. GitHub Pages veröffentlicht sie anschließend automatisch.

## Felder in projects.json

| Feld | Pflicht | Wirkung |
|---|---|---|
| `title` | ja | Titel der Zeile |
| `subject` | ja | `Biologie` oder `Geografie` bestimmt die Fachseite. `Interaktiv` erscheint nur in der Suche und unter „Alle Materialien". |
| `grade` | ja | z. B. `Klasse 8`. Die Zahl steuert Klassenfilter und Register. `Klasse 7/8` zählt für beide Klassen. |
| `type` | ja | Enthält das Wort *Präsentation*, *Arbeitsblatt*, *Modul* oder *interaktiv/Spiel/Simulation/Quiz*, greift der Filter „Art". Das Wort bestimmt auch das Symbol. `Materialseite` ist der Typ für ein Thema mit Dateiliste (siehe `dateien`). |
| `path` | ja | Relativer Pfad im Repository, z. B. `biologie/klasse-8/zelle/` |
| `description` | nein | Wird durchsucht |
| `reihe` | nein | Name der Unterrichtsreihe (Sequenz), z. B. `Vulkanismus`. Die Themenfeld-Seite gliedert ihre Materialien danach: je Reihe eine Überschrift mit Klasse und Anzahl, Reihen nach Klassenstufe sortiert, Materialien ohne Reihe unter „Weitere Materialien“. Gibt es nur eine Reihe und trägt sie den Namen des Themenfelds (oder fehlt `reihe`), bleibt die Liste flach. Die Reihe wird auch durchsucht. Ordner der Reihe: `geografie/klasse-7/risikoraeume/<stunde>/`. Gleiche Schreibweise für dieselbe Reihe verwenden |
| `folge` | nein | Zahl (0, 1, 2 …): Reihenfolge und Stundennummer innerhalb einer Reihe (0 für einen Auftakt). Eine Nummer je Stunde (bzw. je Nummer der Halbjahresplanung, auch wenn sie 2 Stunden umfasst): Alles Material dieser Stunde gehört in **einen** Eintrag, möglichst eine Materialseite mit allen Dateien unter `dateien` (z. B. Nr. 5 Sinnes-Stationen mit Präsentation Teil 1 und Teil 2). Tragen doch mehrere Einträge dieselbe Zahl, zeigt die Themenfeld-Seite sie als **einen Block**: der erste Eintrag in `projects.json` mit der Nummer, die weiteren ohne Nummer darunter. Ein Eintrag, dessen Seite der erste schon unter `dateien` führt (z. B. die Lernlandkarte im Auftakt), erscheint dort nicht noch einmal. Die Materialseite zeigt im Kopf „Reihe … · Nr. …“ als Link zur Stelle der Stunde auf der Themenfeld-Seite und unter den Dateien eine Leiste „← Nr. 7 · Alle Stunden · Nr. 9 →“ (Nachbarn mit gleichem Fach, Themenfeld und Reihe; Einträge, die eine andere Seite unter `dateien` führt, und Suchsel zählen dabei nicht). Ohne `folge` gilt die Reihenfolge in `projects.json`, Leiste und Anker entfallen. Deshalb bei jeder Stunde einer Reihe `folge` setzen |
| `begriffe` | nein | `true`, wenn mindestens eine Präsentation des Eintrags in ihren Spielinhalten (`lp-spiel-daten`) `"geprueft": true` hat. Nur dann erscheint der Verweis „Begriffe nachschlagen und üben“ auf der Themenfeld-Seite und das Themenfeld in der Übersicht von `begriffe/`. `python3 tools/check.py` meldet einen Fehler, wenn Feld und Präsentation nicht zusammenpassen. Lehrkraft: `begriffe/?fach=Biologie&nr=3.1&entwurf=1` zeigt auch ungeprüfte Begriffe |

**Darstellung der Listen:** Jede Zeile zeigt das Material als kleine Symbol-Marken (Präsentation, Arbeitsblatt, Übung, Spiel, Hilfe). Sie ergeben sich aus `type` und den `art`-Werten in `dateien`. Bei genau einem Arbeitsblatt steht das Niveau (`stufe`) als ●●○ dabei. In einer Reihe steht statt des Punkts die Stundennummer (Feld `folge`, sonst die Zahl aus „… Stunde N: …“ im Titel). Der Titel wird dann um den Vorsatz vor „Stunde N:“ gekürzt, **aber nur, wenn dieser Vorsatz den Reihennamen enthält** (Reihe `Zelle`, Titel „Die Zelle – Stunde 2: …“). Klasse und Dauer stehen einmal im Reihenkopf, wenn sie bei allen Stunden gleich sind. Titel deshalb so benennen: `<Reihenname> – Stunde N: <Titel>`.
| `themenfeld` | nein | Nummer des RLP-Themenfelds, z. B. `3.1`. Das Portal ergänzt den offiziellen Titel aus `themenfelder.json`. Freier Text geht weiterhin, erscheint dann unter „Weitere“ im Filter (gleiche Schreibweise für gleiche Themenfelder) |
| `dauer` | nein | z. B. `Do Now`, `45 Min.`, `Doppelstunde` |
| `niveau` | nein | Niveaustufen D–H, nur eintragen, wenn gesichert |
| `datum` | nein | `JJJJ-MM-TT` |
| `sichtbar` | nein | `false` blendet Entwürfe aus (auch aus Zählern und Suche) |
| `status` | nein | Kleines Label, z. B. `Beispiel` |
| `bne` | nein | Liste von Nachhaltigkeitszielen (Zahlen 1–17, Titel in `bne.json`), z. B. `[13, 15]`. Wirkt als Filter „Nachhaltigkeit (BNE)“ auf Fachseiten und „Alle Materialien“, als Zeile „Nachhaltigkeit: …“ in der Liste, auf der Seite `bne/` und in „Verbindungen“ der Materialseite. Materialien beider Fächer mit gleichem Ziel gelten automatisch als verwandt |
| `verweise` | nein | Liste von Pfaden anderer Einträge (wie `path`), optional mit Grund: `["biologie/klasse-9/auge/", { "pfad": "geografie/klasse-7/risikoraeume/aetna-tourismus/", "grund": "Ein Satz, warum beide zusammengehören" }]`. Wirkt wechselseitig: Der Verweis erscheint auch beim Ziel. Sichtbar unter „Verbindungen“ auf der Materialseite |
| `dateien` | nein | Liste der Dateien eines Themas (siehe unten). Fehlt das Feld, verhält sich der Eintrag wie bisher |

### Feld `dateien` (Materialseite pro Thema)

Ein Listeneintrag pro Thema, dahinter eine Materialseite mit allen Dateien: Präsentation, Arbeitsblätter, Übung, Exit-Game. Die Seite liest ihren Eintrag aus `projects.json`, die Dateiliste wird nirgends sonst gepflegt.

```json
{
  "title": "Auge: Bau und Funktion",
  "subject": "Biologie",
  "grade": "Klasse 9",
  "type": "Materialseite",
  "path": "biologie/klasse-9/auge/",
  "dateien": [
    { "titel": "Präsentation zur Stunde", "pfad": "biologie/klasse-9/auge/praesentation.pdf", "art": "Präsentation" },
    { "titel": "Arbeitsblatt Auge", "pfad": "biologie/klasse-9/auge/arbeitsblatt-1.pdf", "art": "Arbeitsblatt", "stufe": 1 },
    { "titel": "Übung: Auge beschriften", "pfad": "biologie/klasse-9/auge/uebung/", "art": "Übung" },
    { "titel": "Exit-Game", "pfad": "biologie/klasse-9/auge/exitgame/", "art": "Spiel" }
  ]
}
```

| Feld in `dateien` | Pflicht | Wirkung |
|---|---|---|
| `titel` | ja | Anzeigename der Zeile. Ohne Titel wird die Zeile nicht angezeigt |
| `pfad` | ja | Relativ zum Repository-Stamm. Datei (`.pdf`) oder Ordner mit `index.html` (Schrägstrich am Ende). Erlaubt sind relative Pfade (ohne `..`) und `https://`. Alles andere (`javascript:`, `data:`) blendet die Zeile aus |
| `art` | ja | `Präsentation`, `Arbeitsblatt`, `Übung`, `Spiel`, `Hilfe`. Bestimmt Gruppe und Symbol. Unbekannte Werte landen in „Weitere Materialien" |
| `stufe` | nein | `1`, `2` oder `3`, angezeigt als ●○○ / ●●○ / ●●● (Mindest-/Regel-/Erweiterungsniveau) mit Text für Screenreader. Andere Werte werden ignoriert |
| `sichtbar` | nein | `false` blendet die Zeile aus |

Auf der Materialseite stehen Präsentationen als große Knöpfe im Kopf, darunter die Gruppen **Arbeitsblätter**, **Üben** (Übung, Spiel), **Hilfen**, **Weitere Materialien**. Leere Gruppen fehlen. PDFs haben die Aktionen *Ansehen* (neuer Tab) und *Herunterladen*, Anwendungen öffnen im selben Tab. Bei Übung und Spiel steht der Hinweis, dass das Ergebnis nur auf dem Gerät bleibt.

**Filter und Suche:** Die Arten eines Eintrags ergeben sich aus `type` und den `art`-Werten in `dateien`. Filter „Arbeitsblatt": mindestens ein Arbeitsblatt in `dateien`. Filter „Interaktiv": auch Einträge mit Übung oder Spiel. Filter „Präsentation": auch Einträge mit einer Präsentation. Die Suche findet zusätzlich `titel` und `art` der Dateien. Die Kartenzeile zeigt eine Inhaltsangabe, z. B. „Präsentation · 2 Arbeitsblätter · Übung · Spiel".

**Ordnerkonvention** (Dateinamen klein, ohne Umlaute und Leerzeichen):

```
biologie/klasse-9/auge/
├── index.html            Materialseite (schreibt tools/stundenseiten.py)
├── praesentation.pdf
├── arbeitsblatt-1.pdf    Niveau ●○○
├── arbeitsblatt-2.pdf    Niveau ●●○
├── uebung/index.html     eigenständige Anwendung
└── exitgame/index.html   eigenständige Anwendung
```

**Ablauf pro Thema in drei Schritten:**

1. Ordner `biologie/klasse-N/thema/` anlegen, PDFs und Präsentation hineinlegen und den Eintrag mit `dateien` in `projects.json` ergänzen (`path` muss zum Ordner passen).
2. `python3 tools/stundenseiten.py biologie/klasse-N/thema` schreibt die `index.html`. Das Foto im Kopf kommt mit Bildnachweis von der Titelfolie der ersten Präsentation. Ohne Angabe eines Ordners schreibt das Skript alle Stundenseiten neu, zum Beispiel nach einer Änderung am Menü.
3. Hochladen und kontrollieren. Änderungen können bis etwa 10 Minuten brauchen, bis sie sichtbar sind.

**Wichtig:**

- **Alles im Repository ist öffentlich.** `sichtbar: false` blendet nur aus und schützt nicht. Nie hochladen: Erwartungshorizonte, Lehrkrafthinweise, Klassenarbeiten, Lösungen für die Lehrkraft.
- **Rechte:** Nur eigene oder klar lizenzierte Bilder und Texte. Schulbuchabbildungen und Fremdmaterial nicht hochladen. Fremde Fundstellen nur verlinken.
- **PDF-Export:** Foliennotizen vor dem Export entfernen. PDFs mit echtem Text exportieren (nicht als Bild), damit Vorlesefunktionen funktionieren. Bilder komprimieren, damit die Dateien schlank bleiben.
- **Druck-Arbeitsblätter aus HTML:** Beispiel `biologie/klasse-9/nervensystem/quelle/`. Eine HTML-Datei je Arbeitsblatt mit `druck.css` (A4, Andika 9 pt, Rand 10 mm, nur Schwarz, Weiß, Grau). `node build.js` (bei laufendem `python3 -m http.server 8765` im Repository-Stamm) erzeugt die PDFs mit echtem Text in den Stundenordnern und bricht bei Überlauf einer Seite ab.
- **Benennung:** Fassungen nur über das Niveau kennzeichnen (●○○ …). Keine Kennzeichnung „LRS" oder Ähnliches in Titeln oder Dateinamen.
- **Exit-Games:** Ohne Konten gibt es keine Auswertung für die Lehrkraft. Ergebnisse bleiben im Browser der SuS.
- Das Beispiel `biologie/klasse-9/beispiel-materialseite/` (Status „Beispiel") enthält nur Platzhalter. Löschen, sobald echtes Material da ist, samt Eintrag in `projects.json`.

### Suchsel zum Spielen (`suchsel.js`)

Jedes Suchsel ist eine Seite mit dem Gitter zum Spielen (Ziehen mit Finger oder Maus, oder erst den ersten und dann den letzten Buchstaben antippen, oder Pfeiltasten und Enter), abgehakter Wortliste, „Tipp“ (erster Buchstabe eines offenen Wortes, Länge und Richtung) und dem Schüler-PDF zum Ausdrucken (`suchsel.pdf` im selben Ordner). Es gibt bewusst keinen Lösungsknopf und nichts wird gespeichert. Dateien: `assets/js/suchsel.js`, `assets/css/suchsel.css` (nach `material.css` und `lernmodul.css` laden).

```html
<div data-suchsel data-gitter="ZEILE1|ZEILE2|…">
  <ul class="ss-woerter"><li data-wort="MIKROSKOP">Mi-kro-skop</li> …</ul>
</div>
```

`data-gitter`: alle Zeilen in Großbuchstaben, durch `|` getrennt (ß steht als SS). `data-wort`: Wort in Großbuchstaben ohne Silbenstriche, der Text im `li` zeigt die Silben. Rückwärts markierte Wörter zählen auch. Beispiel: `biologie/klasse-7/stoffwechsel/suchsel-verdauung/`.

Eintrag in `projects.json`: `type` „Interaktives Suchsel“, das PDF unter `dateien` als `art: "Arbeitsblatt"`. Geografie-Suchsel stehen mit `reihe` und `folge` ihrer Stunde im selben Block wie die Stunde. Biologie-Suchsel zur Reihe „Zelle“ ebenso (Zelle und Mikroskop bei Nr. 6, Pflanzen und Photosynthese bei Nr. 15). Suchsel zu Themenfeldern ohne Stunden im Portal stehen in der Reihe „Suchsel“. **Die Lösungs-PDFs der Lehrkraft gehören nicht ins Repository.**

## Impuls der Woche (`impuls.json`)

Ein Foto mit einer Frage, die die SuS zum Material führt. Das Bild soll fachlich etwas beitragen.

```json
{
  "aktiv": true,
  "label": "Impuls der Woche",
  "klasse": "Klasse 8",
  "frage": "Was fällt dir an diesem Blatt auf?",
  "bild": "assets/img/impuls-blatt.webp",
  "bildAlt": "Beschreibung dessen, was zu sehen ist",
  "bildQuelle": "Foto: eigenes Foto, 2026",
  "link": "biologie/klasse-8/zelle/"
}
```

### Wochenplan zu den Nachhaltigkeitszielen

Statt eines einzelnen Impulses kann `impuls.json` eine Liste `wochen` tragen, pro Woche ein Thema mit Bezug zu einem Nachhaltigkeitsziel:

```json
{ "aktiv": true, "label": "Impuls der Woche",
  "wochen": [ {
    "ab": "2026-11-09", "klasse": "Klasse 10", "bne": [12],
    "frage": "Was steckt alles in deinem Handy?",
    "erklaerung": "Zwei bis drei kurze Sätze, worum es geht.",
    "material": ["geografie/klasse-10/globalisierung/globalisierung-als-netz/"]
  } ] }
```

- Es gilt der letzte Eintrag, dessen Datum `ab` erreicht ist (Montag der Woche). Neue Wochen hängst du einfach an.
- `bne`: Zielnummern aus `bne.json`. Sie erscheinen als Chips mit Link zur Zielseite. Ohne `bild` zeigt die Karte Symbol und Name des ersten Ziels.
- `material`: Pfade wie in `projects.json` (Feld `path`). Titel und Link kommen von dort. Ohne Material bleibt `link` als Ersatz.
- Optional je Woche: `bild`, `bildAlt`, `bildQuelle` (Regeln unten).
- Vorschau einer Woche: `index.html?impuls=2026-11-23`.
- Ohne `wochen` gilt weiter der einzelne Impuls mit `frage`, `bild` und `link` auf oberster Ebene.

- `"aktiv": false` blendet den Baustein aus. Ohne `bild` erscheint ein Platzhalter „Platz für eigenes Foto".
- Bilder als WebP, möglichst unter ca. 150 KB. Keine erkennbaren Personen. Bildquelle und Lizenz angeben.
- Ohne `bildAlt` gilt das Bild als Dekoration. Für Impulsbilder besser eine Beschreibung ergänzen.

## Materialseiten und Kopfleiste

Jede Anwendung bekommt dieselbe Kopfleiste mit **Zurück** und dem Lesemodus „Aa". Wohin „Zurück“ führt, ermittelt `assets/js/rueckweg.js` aus `projects.json`: von einer Datei einer Materialseite (Präsentation, Lernmodul, Übung) und aus Unterordnern einer Stunde zur Materialseite („Zur Stunde“), von einem Eintrag mit Themenfeld zur Themenfeld-Seite an die Stelle der Stunde (Name des Themenfelds), sonst zur Startseite. Auf Vorlagenseiten (`class="lp-seite"` am `body`) folgt darunter ein Titelblock mit Fach, Klasse, Titel und optional einem Themenbild. Bei eingehängten Anwendungen steht der Titel direkt in der schmalen Leiste. Alles erzeugt `assets/js/material.js` aus den `data`-Attributen am `body`. Ändert sich die Kopfleiste, ändert sich nur diese eine Datei.

| Attribut am `body` | Bedeutung |
|---|---|
| `data-root` | Weg zum Repository-Stamm, z. B. `../../../` bei `biologie/klasse-8/zelle/`. Nur relative Pfade werden akzeptiert |
| `data-title` | Titel in der Kopfleiste. Ohne Angabe gilt der `<title>` der Seite |
| `data-subject` | `Biologie`, `Geografie` oder `Interaktiv` (steuert die Fachfarbe, das Fach steht immer auch als Text da) |
| `data-grade` | z. B. `Klasse 8`, `Klasse 9/10`. Ab Klasse 9 gilt die dichtere Darstellung, davor die luftigere |

### Neues Material aus der Vorlage

1. Ordner `vorlage/` kopieren nach z. B. `biologie/klasse-8/zelle/` (nur die Datei `index.html` wird gebraucht).
2. In der kopierten Datei die Pfade um zwei Ebenen verlängern: jedes `../` durch `../../../` ersetzen (Suchen und Ersetzen, fünf Stellen: `link`, zwei `script`, `data-root`, `noscript`). Den Kommentar zum Kopieren löschen.
3. `data-title`, `data-subject`, `data-grade` anpassen, Inhalte ersetzen, `<meta name="robots" content="noindex">` entfernen.
4. Eintrag in `projects.json` ergänzen (siehe oben).

Bausteine der Vorlage: Einstieg, Material (M1, M2 …) mit Quelle, Text mit Zeilennummern (jede Zeile ein `li`, Nummer an jeder fünften), Tabelle im eigenen Scroll-Container, Abbildung mit festem Seitenverhältnis, Aufgabe mit Operator und Niveau (`data-stufe` 1 bis 3), Teilaufgaben zum Abhaken, Hilfe-Kästen (Tipp, Wortspeicher mit Silben, Satzbausteine) und Schreibraum. Aufgabe, Material und Hilfe unterscheiden sich durch Rahmen und Beschriftung, nicht nur durch Farbe. Lehrkrafthinweise und Erwartungshorizonte gehören nie auf die Schülerseite.

### Interaktive Bausteine für Lernmodule (`lernmodul.js`)

Vorlagenseiten können Übungen mit Selbstprüfung bekommen. Im `<head>` nach `material.css` ergänzen: `<link rel="stylesheet" href="…/assets/css/lernmodul.css">` und `<script src="…/assets/js/lernmodul.js" defer></script>`. Die Fachinhalte stehen nur im HTML. Nur Lernlandkarte und Ich-kann-Liste speichern etwas, und zwar im `localStorage` des Geräts (kein Server). Rückmeldungen zeigen Zeichen und Text (✓ richtig, ✗ noch nicht), nie nur Farbe. Alles geht mit Tippen und mit der Tastatur. Die Lösung prüfen die SuS selbst per Knopf, es gibt keinen Lösungsknopf.

| Baustein | Aufbau im HTML | Wirkung |
|---|---|---|
| Reihenfolge | `<div data-reihe>` mit `.lm-vorrat` (Karten `button.lm-karte[data-pos="1"]` …), leerem `ol.lm-kette`, `.lm-pruefen`, `.lm-neu`, `.lm-rm` | Karten antippen legt sie auf den nächsten Platz, Pfeile zwischen den Plätzen, Prüfen je Platz |
| Ablage | `<div data-ablage>` mit `.lm-vorrat` (Karten `button.lm-karte[data-ziel]`) und `.lm-feld[data-feld]` mit `button.lm-feld-ziel` und `.lm-inhalt` | Karte antippen, dann Feld antippen (am Rechner auch ziehen). Mehrere richtige Felder: `data-ziel="a\|b"` |
| Ja/Nein-Tabelle | `<div data-jn>` mit Tabelle, Zellen `td.lm-jn[data-ok="ja"]` oder `"nein"` | Antippen wechselt leer, ja, nein. Prüfen markiert jede Zelle |
| Entdecker | `<div data-entdecker>` mit eingebundener SVG (Teile `.lm-teil[data-teil]`), Liste `ul.lm-daten` mit `li[data-teil][data-name][data-silben]` (Text = Funktion), `.lm-info`, `.lm-knoepfe`, `.lm-zaehler` | Teil antippen zeigt Name, Silben und Funktion, Zähler „3 von 7 Teilen angesehen“. Ohne JavaScript bleibt die Liste lesbar |
| Signal-Modell | `<div data-signal data-tempo="110">` mit SVG-Pfaden `path[id]` (optional `data-ende`, `data-pause`, `data-zeige`), Knöpfen `button[data-ablauf="a; b + c"]` und `ol.lm-protokoll` | Ein Punkt läuft die Pfade ab (`;` nacheinander, `+` gleichzeitig). Das Protokoll zeigt, was nacheinander passiert, mit Modellzeit |
| Beschriften | `<div data-beschriften>` mit `.bs-bild` (SVG ohne Beschriftung, viewBox mit Rand für die Felder) und `ul.bs-felder` (ein `li` je Feld: `data-wort`, `data-silben`, `data-x`, `data-y` in viewBox-Einheiten, `data-zeigt="x,y"`, optional `data-basis`). Eigene Dateien `assets/js/beschriften.js` und `assets/css/beschriften.css`, läuft auch in Präsentationen | Wörter antippen und Feld antippen oder ziehen, volles Feld antippen legt zurück. Drei Stufen zum Umschalten: ●○○ nur `data-basis`-Felder und Silben, ●●○ alle Felder, ●●● Begriffe eintippen. „Prüfen“ markiert jedes Feld mit ✓ oder ✗. Beispiel: Beschriften üben (Nervenzelle, Reflexbogen) |
| Schrittfilm | `<div data-schrittfilm data-vermuten="an">` mit `svg.sf-bild` und `ol.sf-schritte` (ein `li` je Schritt, optional `data-frage`, `data-wahl="A\|B\|C"`, `data-ok` ab 1). Im SVG: `data-ab="3"`, `data-nur="2 3"`, `data-hl="4"`, `data-lauf="3"` (Pfad läuft als Signal), `data-zu="6"` (Klasse `sf-zu` für einen Endzustand per CSS). Eigene Dateien `assets/js/schrittfilm.js` und `assets/css/schrittfilm.css`, läuft auch in Präsentationen | Animation in Schritten, die die Klasse mit „Weiter“ selbst schaltet (Segmentierung statt durchlaufender Film). Mit „Erst vermuten“ erscheint vor einem Schritt zuerst die Frage, nach dem Antippen der Schritt mit ✓ oder ✗. Knöpfe Zurück, Noch einmal, Von vorn, Vorlesen; Pfeiltasten im Film. Mit „Bewegung reduzieren“ ohne Animation. Beispiel: Kniesehnenreflex |
| Synapsen-Baukasten | `<div data-synapse>` mit SVG-Teilen `[data-sy]` (signalweg, blaeschen, transporter, rezeptor, spalt, anzeige), Knöpfen `.sy-senden`, `.sy-zeitlupe`, `.sy-pause`, `.sy-beschriftung-knopf`, `.sy-reset`, Stoff-Auswahl `input[name="sy-stoff"][data-wirkung]` (ohne, rezeptor-blocker, wiederaufnahme-hemmer, wie-transmitter), `svg.sy-verlauf`, `.sy-vergleich`, `ol.lm-protokoll` und Ereignistexten `ul.sy-ereignisse li[data-e]` | Transmitter wandern als Punkte durch den Spalt, docken an und werden zurückgeholt. Signalstärke als Balken und Verlauf, Vergleichstabelle je Durchgang. Stoffe heißen neutral „Stoff X1–X3“, echte Namen nur bei der Lehrkraft |
| Lernlandkarte | `<main data-lernlandkarte data-speicher="…">` mit `.llk-name`, `.llk-laden`, Eingabe `.llk-neu` + `.llk-dazu`, Rückkanal-Import `.llk-import` + `.llk-einfuegen`, `.lm-vorrat`, Stationen `.lm-feld[data-feld]`, Mythen `.llk-mythos[data-id]` in `.llk-mythen`, `.llk-export`, `.llk-importdatei`, `.llk-leeren` | Die Klasse sammelt Fragen und ordnet sie Stationen zu. Mythen sind verdeckt und werden aufgedeckt, abgestimmt und einer Station zugeordnet. Eine Karte pro Klassenname, Sicherung als JSON-Datei. Keine Auflösungen im HTML |
| Ich-kann-Liste | `<section data-ichkann data-speicher="…">` mit `ol` aus Sätzen und `.lm-leeren` | Wird zur Tabelle mit Vorher/Nachher, je ●○○ noch nicht, ●●○ teilweise, ●●● sicher |

Beispiele: `biologie/klasse-9/nervensystem/signalweg/`, `…/nervenzelle/`, `…/synapse/` und `…/lernlandkarte/`.

### Bestehende Anwendung einhängen

Eine Anwendung mit eigenem Aussehen bekommt nur die Kopfleiste. Im `<head>` ergänzen (Pfade je nach Tiefe anpassen, `defer` ist Pflicht):

```html
<link rel="stylesheet" href="../../../assets/css/material.css">
<script src="../../../assets/js/prefs.js"></script>
<script src="../../../assets/js/material.js" defer></script>
```

Am `<body>` die Attribute `data-root`, `data-title`, `data-subject` und `data-grade` setzen. `material.css` ist eigenständig, alle Klassen tragen das Präfix `lp-`. Danach die Anwendung prüfen: Kopfleiste ist oben angeheftet, Vollbild-Layouts mit `100vh` können dadurch minimal überlaufen.

## Themenfelder

Die Themenfelder stammen aus dem Rahmenlehrplan Berlin-Brandenburg 2015, Teil C (RLP-Online, Kapitel „Themen und Inhalte“, Stand der veröffentlichten Fassung). Sie stehen in `themenfelder.json`. Die Fachseiten zeigen sie als Überblick nach Doppeljahrgangsstufe (7/8 und 9/10) mit der Anzahl der Materialien. Gezählt werden nur Einträge, die keine andere Seite unter `dateien` führt: das Lernmodul einer Stunde zählt mit der Stunde, nicht doppelt (gilt auch für Startseite, Filter und Themenfeld-Seite). Ein Klick wählt das Themenfeld im Filter, ein zweiter Klick hebt die Auswahl auf. Auch Themenfelder ohne Material erscheinen („Noch kein Material“), so ist die Struktur von Anfang an sichtbar.

**Neues Material einem Themenfeld zuordnen:** im Eintrag in `projects.json` nur die Nummer eintragen, z. B. `"themenfeld": "3.7"`. Der Ordner folgt der Ordnerregel: erst der Themenfeld-Ordner aus der Tabelle, darunter das Thema (z. B. `biologie/klasse-10/genetik/mitose/`). Der Ordnername ist nur eine Empfehlung und kein RLP-Bestandteil.

**Themenfeldfarben:** Jedes Themenfeld hat Tint und Ink aus der Farbfamilie seines Fachs (Biologie Blaugrün bis Gelbgrün, Geografie Rotbraun bis Ocker). Sie hängen an Fach und Nummer, stehen als CSS-Variablen (`--tf-tint`, `--tf-ink`) am Ende von `assets/css/styles.css` und färben nur das Symbolfeld und die Nummer (Themenfelder-Überblick, Themenseite). Ink auf Tint hat mindestens 5:1, im Dunkelmodus gelten eigene Werte. Farbe ist Zugabe: Nummer, Symbol und Titel tragen die Information.

### Biologie

| Nr. | Themenfeld | Klassen | Ordnername (Empfehlung) |
|---|---|---|---|
| 3.1 | Die Zelle – kleinste Funktionseinheit des Lebendigen | 7/8 | `biologie/klasse-N/zelle/` |
| 3.2 | Lebensräume und ihre Bewohner – vielfältige Wechselwirkungen | 7/8 | `biologie/klasse-N/lebensraeume/` |
| 3.3 | Stoffwechsel des Menschen | 7/8 | `biologie/klasse-N/stoffwechsel/` |
| 3.4 | Sexualität, Fortpflanzung und Entwicklung (Je nach Stundenvolumen auch in 9/10 möglich) | 7/8 | `biologie/klasse-N/sexualitaet/` |
| 3.5 | Gesundheit – Krankheit | 9/10 | `biologie/klasse-N/gesundheit/` |
| 3.6 | Bau und Funktion des Nervensystems | 9/10 | `biologie/klasse-N/nervensystem/` |
| 3.7 | Genetik | 9/10 | `biologie/klasse-N/genetik/` |
| 3.8 | Evolution | 9/10 | `biologie/klasse-N/evolution/` |

### Geografie

| Nr. | Themenfeld | Klassen | Ordnername (Empfehlung) |
|---|---|---|---|
| 3.1 | Leben in Risikoräumen | 7/8 | `geografie/klasse-N/risikoraeume/` |
| 3.2 | Migration und Bevölkerung (Fächerverbund Gesellschaftswissenschaften) | 7/8 | `geografie/klasse-N/migration/` |
| 3.3 | Vielfalt der Erde | 7/8 | `geografie/klasse-N/vielfalt-der-erde/` |
| 3.4 | Armut und Reichtum (Fächerverbund Gesellschaftswissenschaften) | 7/8 | `geografie/klasse-N/armut-reichtum/` |
| 3.5 | Umgang mit Ressourcen | 9/10 | `geografie/klasse-N/ressourcen/` |
| 3.6 | Klimawandel und Klimaschutz als Beispiel für internationale Konflikte und Konfliktlösungen | 9/10 | `geografie/klasse-N/klimawandel/` |
| 3.7 | Wirtschaftliche Verflechtungen und Globalisierung | 9/10 | `geografie/klasse-N/globalisierung/` |
| 3.8 | Europa in der Welt (Fächerverbund Gesellschaftswissenschaften) | 9/10 | `geografie/klasse-N/europa/` |

Hinweise: Das Wahlpflichtfach (3.9) ist nicht aufgeführt. Die Nummern 3.1 bis 3.8 gibt es in beiden Fächern, sie unterscheiden sich durch Fach und Titel. Beim Biologie-Themenfeld 3.4 sieht der RLP vor, dass es je nach Stundenvolumen der 7/8 oder 9/10 zugeordnet werden kann. Die Geografie-Themenfelder 3.2, 3.4 und 3.8 werden im gesellschaftswissenschaftlichen Fächerverbund unterrichtet. Wird der RLP überarbeitet, `themenfelder.json` anpassen, ohne dass sich der Code ändern muss.

## Beispiel: Erneuerbare Energien (Geografie 9)

Ordner `geografie/klasse-9/ressourcen/erneuerbare-energien/`, Themenfeld 3.5 „Umgang mit Ressourcen“. Zwei Doppelstunden als Materialseite (`index.html` mit `dateien` in `projects.json`): Stunde 1 (`praesentation/`), Stunde 2 Strom, Wärme, Verkehr (`heizen-verkehr/`, dazu `material/AB_Strom_Waerme_Verkehr.docx`, ein vierseitiges Materialheft) und ein Quiz (`quiz/`). **Der Erwartungshorizont liegt bewusst nicht im Repository.**

Beide Präsentationen folgen dem gemeinsamen Aufbau (Bühne 1280 × 720, `praesentation-design.css`, Fachfarbe Geografie, Andika) und haben Stift (P), Timer (T), Lärmampel (L) und Belohnungsspiele aus `assets/js/praesentation.js`. Eigene Ergänzungen für diese Stunden: `assets/energie.css` (nur Layout und Zustände, keine eigenen Farben), `assets/interaktiv.js` (interaktive Bausteine, arbeitet mit `data-ia`-Attributen, keine Speicherung), `assets/icons.js` (lokale Linien-Symbole) und `assets/qrcode.js` (QR-Code zum Quiz).

| Baustein (`data-ia`) | Wirkung |
|---|---|
| `tf` | Richtig oder falsch antippen, Rückmeldung erscheint (Do Now) |
| `qfield` | Fragefeld ist beschreibbar, Fragestarter fügen Text ein |
| `cards` | Karten antippen: Beispiel klappt auf |
| `cells` | Tabelle direkt auf dem Beamer beschriften |
| `tick` | Aufgaben abhaken |
| `toggle` | Pumpspeicher: Zustand „zu viel“ oder „zu wenig Strom“ wählen |
| `cover`, `gap` | Inhalte verdeckt, antippen zum Aufdecken. Lückensatz mit Wortkarten |
| `seg` | Balkenabschnitt antippen: Zahl dahinter |
| `vote` | Antippen gibt Stimmen für Maßnahmen |
| `sort` | Aussagen den Energiequellen zuordnen |
| `order` | Wirkungsketten in die richtige Reihenfolge bringen |
| `guess` | Anteile mit dem Regler schätzen, dann auflösen |
| `self` | Selbsteinschätzung (Sicher, Fast, Noch nicht), nichts wird gespeichert |
| `select` | Eine Möglichkeit auswählen |

Die Zeiten der Folien (`data-min`) ergeben je Stunde etwa 90 Minuten. Die Spielinhalte (`lp-spiel-daten`) sind ein Entwurf und gehören fachlich gegengelesen. Das Quiz ist eine eigene Anwendung mit Fragen in `quiz/fragen.js` (Format: siehe Kommentar in der Datei) und nutzt Farben und Dunkelmodus der Materialseite.


## Vernetzung und Nachhaltigkeit (BNE)

- **Nachhaltigkeitsziele:** `bne.json` enthält die 17 Ziele (UN-Agenda 2030) mit Kurztitel. Bezug im RLP: übergreifendes Thema „Nachhaltige Entwicklung/Lernen in globalen Zusammenhängen“ (Teil B). Die Zuordnung zu einem Material trägst du selbst über das Feld `bne` ein. Nichts wird automatisch zugeordnet. Kurztitel in `bne.json` vor der Veröffentlichung gegenlesen.
- **Seite `bne/`:** kurze Erklärung (Ziele, BNE, Warum) oben, darunter die klickbare Grafik der 17 Ziele mit farbiger Zahl je Fach (grün Biologie, rot Geografie), unten „Nach Themenfeld“ (nur Themenfelder mit Material, je Zeile die Ziele als Chips). Die Frage je Ziel steht in `bne.json` (Feld `frage`) und erscheint auf der Zielseite. `bne/?ziel=13` zeigt die Materialien beider Fächer, nach Fach gruppiert. Das Ziel lässt sich auch über die Adresse vorbelegen (`alle/?bne=13`).
- **Seite eines Themenfelds (`themenfeld/`):** Sie zeigt immer nur einen von drei Bereichen. **Stunden** (Materialseiten, Präsentationen, Arbeitsblätter, nach `reihe` und `folge`), **Üben** (Dateien der Art `Lernweg`, Einträge mit „Lerncheck“ am Anfang des Titels, Lernmodule, Übungen, Suchsel, Begriffe) und **Modelle und Filme**. Die Einordnung geschieht von selbst über `type` und `dateien`. Adressen: `#ueben`, `#ansehen`, `#st-zelle-3`.
- **Hauptmenü (seit 26.12.2026):** In der Kopfzeile stehen nur Biologie, Geografie, Modelle und Filme, Material und „Mehr“. Die Links im HTML bleiben vollständig, `kurzesMenue()` in `assets/garden/garden.js` verschiebt Nachrichten, Begriffe, Kalender und Nachhaltigkeit unter „Mehr“. Neue Seiten brauchen daher nichts Eigenes.
- **Neues Modell, neuer Film, neues Werkzeug (seit 26.12.2026):** Eintrag in `modelle.json` (`titel`, `art`, `fach`, `klasse`: „7/8“, „9/10“ oder „7 bis 10“, `pfad`, `worte` für die Suche, `bild`), Vorschaubild 480 x 270 px als WebP nach `assets/garden/bilder/modelle/`, dann `python3 tools/modelle.py`. Damit steht es auf der Seite `modelle/`, in der Suche und mit Bild auf Themen- und Stundenseiten. `werkzeuge/` und `filme/` leiten auf `modelle/` weiter, die einzelnen Seiten darunter bleiben.
- **Stundenseite (seit 26.12.2026):** `materialseite.js` sortiert `dateien` in bis zu vier Felder: „Ansehen und ausprobieren“ (Pfad beginnt mit `werkzeuge/` oder `filme/`), „Arbeitsblätter“ (alles zum Drucken), „Üben“, „Allein lernen“. Gleicher Titel mit verschiedener `stufe` ergibt eine Zeile mit Knöpfen Basis, Regel, Erweiterung. Passt ein Modell zur Stunde, trage es dort unter `dateien` ein. Verwandtes und Meldungen stehen zugeklappt unter „Passt auch dazu“.
- **Modell, Film oder Werkzeug einem Themenfeld zuordnen:** in `themenfelder.json` beim Themenfeld im Feld `ansehen` eintragen, z. B. `"ansehen": [{ "pfad": "werkzeuge/herz/", "art": "Modell", "titel": "Das Herz und der Blutkreislauf" }]`. Modelle und Filme aus `dateien` einer Stunde erscheinen auch ohne Eintrag.
- **Große Schaustücke der Fachseiten** (Zoom, Mitose, Insel, Filme) stehen in `biologie/entdecken/` und `geografie/entdecken/`. Die Fachseite selbst zeigt nur Themenfelder, Suche, Links und Aktuelles.
- **Themenfelder verbinden:** In `themenfelder.json` kann jedes Themenfeld das optionale Feld `bezuege` tragen, z. B. `"bezuege": [{ "fach": "Geografie", "nr": "3.6", "grund": "Ein Satz" }]`. Es genügt, die Verbindung an einem der beiden Themenfelder einzutragen, sie erscheint an beiden. Verbindungen nur eintragen, wenn sie fachlich gesichert sind.
- **Darstellung:** Auf jeder Themenfeld-Seite zeigt die **Vernetzungskarte** das Themenfeld links und rechts Äste zu verbundenen Themenfeldern (auch des anderen Fachs) und zu den Nachhaltigkeitszielen seiner Materialien. Darunter sind die Materialien nach **Reihe** (Feld `reihe`) gruppiert, jede Reihe mit den Zielen ihrer Materialien. Die Seite `bne/` zeigt unten „Nach Themenfeld“ mit den Zielen je Themenfeld.
- **Zuordnungsregel für `bne`:** Ein Ziel nur eintragen, wenn die Aufgabe oder das Urteil der Stunde es selbst behandelt, höchstens drei je Material. Materialien ohne Handlungs- oder Gesellschaftsbezug bekommen kein Ziel.
- **Prüfen:** `python3 tools/check.py` prüft `bne` (Zahlen 1–17), `verweise` (Pfad muss in `projects.json` stehen) und `bezuege` (Fach und Nummer müssen existieren).
- Präsentationen bleiben unverändert. Die Vernetzung erscheint nur in Portal, Listen und Materialseiten. Ausnahme: der Link „Aktuell“ in der Kopfleiste (siehe Meldungen, Feld `material`).


## Thema der Woche und aktuelle Meldungen

- **Seite `woche/`:** Auf der Startseite führt die Impuls-Karte („Thema der Woche mit aktuellen Meldungen“) auf diese Seite. Sie zeigt Foto, Erklärung, Nachhaltigkeitsziele, das Material zum Thema, aktuelle Meldungen und die früheren Themen. Die Daten kommen aus `impuls.json` (Wochenplan). Vorschau einer Woche: `woche/?impuls=2026-11-23`.
- **Fotos:** je Woche `bild`, `bildAlt` und `bildQuelle` in `impuls.json`. Dateien als WebP (unter ca. 150 KB, 16:9) in `assets/img/impuls/`, Dateiname z. B. `2026-11-09-handy.webp`. Urheber und Lizenz gehören in `bildQuelle`. `python3 tools/check.py` prüft Datei, Größe, Beschreibung und Quelle.
- **Foto vorbereiten (`tools/foto.py`):** Schneidet ein Foto auf 16:9 zu, wandelt es in WebP unter 150 KB um und gibt `bild` und die Quellenzeile aus. `python3 tools/foto.py commons "Datei.jpg" assets/img/impuls/2026-12-14-heizen.webp --fokus 0.5,0.4` holt das Bild aus Wikimedia Commons (nur CC0, gemeinfrei, CC BY, CC BY-SA, zwei Anfragen je Bild, bei HTTP 429 sofort abbrechen). `python3 tools/foto.py lokal bild.jpg ziel.webp --urheber "Name" --lizenz "CC BY 4.0"` bearbeitet eine vorhandene Datei. `bildAlt` schreibst du selbst: beschreiben, was zu sehen ist. Die Fotos der Wochen sucht die Routine alle zwei Wochen selbst heraus und schlägt sie im Pull Request vor.
- **Meldungen (`nachrichten.json`):** Eine zentrale Liste ausgewählter aktueller Meldungen. Pro Eintrag `datum`, `titel` (wie veröffentlicht), `quelle`, `link` (https), `einordnung` (ein bis zwei eigene Sätze), `faecher`, `bne` (Zielnummern) optional `bild` (https-Adresse des Vorschaubilds der Artikelseite, meist das `og:image` im Quelltext der Seite; der Browser lädt es direkt von der Quelle, kein Referrer, bei Fehler bleibt das Quellen-Kürzel; das steht so in `datenschutz/`; `python3 tools/vorschaubilder.py` prüft alle Bilder und schlägt für fehlende oder kaputte das `og:image` vor, mit `--schreiben` trägt es sie ein; auf GitHub läuft dieselbe Prüfung bei jedem Pull Request, der `nachrichten.json` ändert. Kein Bild mit erkennbaren Personen eintragen, dann lieber nur das Kürzel) und optional `woche` (das `ab`-Datum der Woche, an die die Meldung angepinnt wird) und optional `themenfeld` (Liste von RLP-Nummern als Text, z. B. `["3.5", "3.6"]`; die Meldung erscheint dann auf der Themenfeld-Seite des Fachs unter den Materialien, höchstens 3, neueste zuerst; es zählt Fach **und** Nummer, weil 3.1 bis 3.8 in beiden Fächern vorkommen; `python3 tools/check.py` prüft die Nummern) und optional `material` (Liste von Pfaden aus `projects.json`, z. B. `["biologie/klasse-9/gesundheit/impfen-usa/"]`; nur eintragen, wenn die Meldung fachlich zu genau diesem Material passt; `python3 tools/check.py` prüft, ob der Pfad existiert). Die Meldungen erscheinen auf der Wochenseite (passend zu den Zielen der Woche, angepinnte zuerst, höchstens 5) auf der BNE-Seite beim jeweiligen Ziel (`bne/?ziel=7`) auf den Fachseiten als Block „Aktuell in Biologie/Geografie“ und auf der Startseite als Block „Aktuell“ (Meldungen der letzten 30 Tage, höchstens 3) (die neuesten 3 mit passendem Eintrag in `faecher`).
- **Meldungen am Material (`material`):** Materialseiten mit `materialseite.js` zeigen unter den Dateien den Block „Aktuell dazu“ (höchstens 3, neueste zuerst). Präsentationen und andere Seiten mit `material.js` bekommen in der Kopfleiste den Link „Aktuell“ mit der Anzahl. Er führt auf `nachrichten/?material=<Pfad>` (nur die Meldungen zu diesem Material). Der Link gilt auch für Unterseiten, z. B. `…/erdbeben-tokio-2/praesentation/`. Die Folien selbst bleiben unverändert.
- **Fakten-Check (`fakten/`):** Eine Seite für Kinder und Jugendliche. Aussagen für den Mythen-Check stehen in `mythen.json` (Thema, Aussage so, wie man sie im Netz liest, `stimmt` true oder false, kurze Sätze als `fakt`, Quelle mit https-Link). Nur belegte Aussagen, Quelle aus `erlaubteQuellen`. Auch wahre Aussagen aufnehmen, damit nicht immer „Stimmt nicht“ richtig ist. Bei umstrittenen Themen im Thema ein `hinweis` setzen (Fakten- und Wertfrage trennen). Neues Material dort anzeigen: in `projects.json` das Feld `"fakten": true` setzen. Der Prüfbogen und „Gleiches Thema, andere Sicht“ nehmen die Meldungen aus `nachrichten.json` (Feld `art` unterscheidet die Blickwinkel).
- **Nur seriöse Quellen:** `nachrichten.json` führt die erlaubten Quellen im Feld `erlaubteQuellen` (öffentlich-rechtliche Medien, Bundesbehörden und Ministerien wie RKI, Umweltbundesamt und Bundesumweltministerium, bpb, Fachmedien). `python3 tools/check.py` meldet einen Fehler, wenn ein Link auf eine andere Seite führt. Die Liste lässt sich erweitern, das ist eine bewusste Entscheidung.
- **Seite `nachrichten/` (Nachrichten und Themenarchiv):** Zeigt alle Meldungen mit Suche und Filtern nach Fach und Nachhaltigkeitsziel (auch `nachrichten/?ziel=7`), einen kurzen Kasten „So prüfst du eine Meldung“ und das Archiv aller bisherigen Themen der Woche bis heute. Nichts wird gelöscht: Ältere Meldungen bleiben im Archiv, auf Wochen-, Fach- und Zielseiten erscheinen nur die neuesten.
- **Wessen Sicht?** Das optionale Feld `art` kennzeichnet in der Liste, wer spricht: `Medienbericht`, `Regierung` (Sicht der Regierung) oder `Position` (Position eines Verbands, z. B. Deutsche Umwelthilfe, Germanwatch). Bei Positionen und Regierungsmeldungen nennt die Einordnung ausdrücklich, dass es eine Sicht ist, und fordert zum Vergleich auf. Zu einem Thema möglichst beides aufnehmen (Beutelsbacher Konsens). Zugelassene Verbände stehen in `erlaubteQuellen`. Ebenfalls zugelassen sind `fluter.de` (Jugendmagazin der bpb) und `utopia.de` (Nachhaltigkeitsmagazin, ein privates Medium: bei Meldungen von dort `art: Medienbericht` setzen und mit einer zweiten Quelle vergleichen). `web.de` ist bewusst nicht zugelassen.
- **Regeln für Meldungen:** Nur verlinken und mit eigenen Worten einordnen, keine Artikeltexte oder Bilder übernehmen. Titel und Datum prüfen, bevor etwas eingetragen wird. Zu einem kontroversen Thema Meldungen mit verschiedenen Blickwinkeln wählen (Beutelsbacher Konsens). Die Links führen auf fremde Seiten und öffnen in einem neuen Tab. Die Seite weist darauf hin.


## Stundenkalender (`kalender.json`, Seite `kalender/`)

Die Seite zeigt, was in einer Lerngruppe wann dran war. Die Schülerinnen und Schüler wählen ihre Lerngruppe (wird im Browser gemerkt).

```json
{
  "lerngruppen": [
    { "id": "7b-geo", "klasse": "7b", "fach": "Geografie", "woche": [ { "tag": 2, "stunden": [5] }, { "tag": 4, "stunden": [2] } ] }
  ],
  "eintraege": [
    { "datum": "2026-11-19", "gruppe": "7b-geo",
      "material": ["geografie/klasse-7/risikoraeume/aetna-tourismus/"],
      "notiz": "Hausaufgabe: Aufgabe 3 fertig." }
  ]
}
```

- **Lerngruppen:** `id` (eindeutig, z. B. `7b-geo`), `klasse` (z. B. `7b`), `fach` (`Biologie` oder `Geografie`), `woche` mit `tag` (1 = Montag bis 5 = Freitag) und `stunden` (1–11). Daraus entstehen die Unterrichtstage im Kalender und die Zeile „Nächste Stunde“. **Keine Räume, keine Namen von Schülerinnen und Schülern.** Eine Klasse mit zwei Fächern bekommt zwei Lerngruppen (`9a-geo`, `9a-bio`).
- **Einträge:** `datum` (`JJJJ-MM-TT`), `gruppe` (eine `id`), `material` (Liste von Pfaden aus `projects.json`, dieselbe Schreibweise wie `path`) und/oder `notiz` (ein Satz, z. B. die Hausaufgabe). Die Seite zeigt nur Einträge bis heute (was dran war); spätere Daten bleiben verborgen, bis der Tag da ist. Bei Präsentationen zeigt die Zeile zusätzlich „Nachlesen“ (Leseansicht).
- **Nicht eintragen:** Klassenarbeiten, Noten, Erwartungshorizonte oder Lösungen. Alles im Repository ist öffentlich.
- **Prüfen:** `python3 tools/check.py` prüft Lerngruppen (Fach, Klasse, Wochentage, Stunden) und Einträge (Datum, Gruppe, Pfad in `projects.json`).
- **Pflege:** Jede Stunde wird von Hand eingetragen. Im Chat genügt eine Zeile je Termin, zum Beispiel „19.11., 7b, Ätna Tourismus“.

- **Ferien und Feiertage (`frei` in `kalender.json`):** Liste mit `name`, `von`, `bis` (beide `JJJJ-MM-TT`, einschließlich) und `art` (`ferien`, `feiertag` oder `frei` für unterrichtsfreie Tage). An solchen Tagen gilt der Wochenplan nicht: kein Unterricht im Raster, nicht in „Nächste Stunde“. Dazu die Zeile „Nächste Ferien“. Quelle der Schulferien und unterrichtsfreien Tage: Senatsverwaltung für Bildung, Jugend und Familie Berlin, Kalenderdatei `schulferien_berlin.ics` (Stand November 2026, bis Schuljahr 2027/28). Die Enddaten der Datei sind „bis ausschließlich“, in `bis` steht der letzte Ferientag. Feiertage nach dem Berliner Feiertagsgesetz (nur Werktage). Bei neuen Schuljahren die Datei erneut laden und ergänzen.

## Reihen auf der Themenfeld-Seite: Kompakt und Sprungleiste

Jede Reihe mit mindestens zwei Einträgen bekommt dieselbe kompakte Auswahl wie die langen Bio-Reihen (Biologie und Geografie, alle Klassen):

- **Kompakt:** Der Schalter „Kompakt“ im Reihenkopf zeigt je Stunde nur Nummer und Titel (eine bis zwei Zeilen statt der Marken für Präsentation, Arbeitsblatt, Übung). Voreinstellung ist an, die Wahl bleibt im Browser (`localStorage`, Schlüssel `lp-liste-kompakt`) und gilt für alle Reihen auf allen Seiten.
- **Weitere Materialien eingeklappt:** Gehören zu einer Stunde mehrere Einträge (zum Beispiel Suchsel oder Lernmodul, die nicht schon als Datei der Materialseite aufgeführt sind), stehen die weiteren unter „n weitere Materialien“ eingeklappt.
- **Sprungleiste (nur lange Reihen):** Hat eine Reihe mit Stundennummern mindestens 6 Stunden (Konstante `LANG` in `assets/js/app.js`, zum Beispiel Neurobiologie), klebt zusätzlich eine Reihe aus Nummernknöpfen (0, 1, 2 …) unter der Kopfleiste und führt per Tipp zur Stunde. Sie scrollt seitlich, braucht also nur eine Zeile.

Reihen mit nur einem Eintrag bleiben unverändert.
