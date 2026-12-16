# Gestaltung

## Favicon

Das Portal-Icon (weißes L auf Grün und Rostrot, den beiden Fachfarben) liegt in `assets/favicon/`: `favicon.svg` (Vorlage, scharf in jeder Größe), `favicon.ico` (16, 32, 48 px), `favicon-32.png`, `favicon-48.png`, `favicon-192.png` und `apple-touch-icon.png` (180 px, deckender Hintergrund für iPad und iPhone). Jede HTML-Seite bindet es mit drei `<link>`-Zeilen im `<head>` ein, mit dem Weg zum Repository-Stamm davor (`../../assets/favicon/…`). Neue Seiten aus den Vorlagen haben die Zeilen schon. Fehlen sie, ergänzt `material.js` sie über `data-root`. Das Icon ändern: `favicon.svg` anpassen und die PNG- und ICO-Dateien daraus neu erzeugen (SVG in der Größe 32, 48, 180 und 192 px als PNG exportieren).

## Gestaltung

Stil „Digital Library" mit warmer Fachfarbe: Der Aufbau ist ruhig (warmes Weiß `#f7f7f4`, dunkler Text, große Typografie, Linien in Listen). Die Wärme kommt aus flachen Fachtönungen (Biologie grün, Geografie rostrot, Werte unten), dezenten Fachmustern (`assets/img/muster/`), optionalen Themenbildern und weichen Schatten. Es gibt keine Verläufe, kein Glas und keine harten Schatten. Fachfarbe ist Punkt, Linie, Rahmen, Tönung oder Muster, der Text bleibt in Textfarbe. Alle Farben, Radien, Tönungen und Schatten stehen als Variablen am Anfang von `styles.css` bzw. `material.css`. Die Fachmuster sind rein dekorativ und werden per CSS-Maske in der Fachfarbe eingefärbt, sie folgen deshalb dem Dunkelmodus.

**Fachfarben (ein Satz für Portal, Materialseiten und Folien):**

| Rolle | Biologie | Geografie | Verwendung |
|---|---|---|---|
| Vollton | `#0F6E56` | `#A9442B` | Flächen mit weißem Text, Akzente (Schaltflächen, Aufgabenmarken) |
| Dunkel | `#0B4F3C` | `#7C2F1C` | dunkle Folien, Titel auf Weiß, Hover |
| Tint | `#E8F3EC` | `#F5EBE1` | Hilfe-, Karten- und Titelflächen |
| Ink | `#1A2B24` | `#2B211E` | Text auf Weiß und Tint |
| Grau | `#5B6A63` | `#7D726B` | Nebentext, nur auf weißem Grund |

Im Dunkelmodus gelten hellere Varianten (Biologie `#5FC8A4`, Geografie `#EE9A7F`, Tint `#1E322A` bzw. `#352A24`). Neue Farben vor der Verwendung auf Kontrast prüfen (Text 4,5:1, Bedienelemente 3:1). Es gibt keine Verläufe, kein Glas und keine Schatten hinter Text. Ausnahme: die Linien des Schreibraums (`.lp-schreib`) sind ein technisches Linienmuster, keine Farbfläche.

## Schrift

**Andika in allen Formaten**: Präsentationen, Portal- und Materialseiten, Druck-Arbeitsblätter und PDFs. Die Schriftdateien liegen in `assets/fonts/` (SIL Open Font License, je etwa 25 KB). Eingebunden per `@font-face` in `praesentation-design.css` und `praesentation.css` (Präsentationen), `styles.css` (Portal, Variable `--font-body`) und `material.css` (Materialseiten, Variable `--lp-schrift`). Dahinter steht die Systemschrift als Ersatz. Die Dateien enthalten nur lateinische Zeichen: ● ○ ≈ € und tiefgestellte Ziffern (CO₂) zeigt der Browser in der Ersatzschrift. Es gibt nur Normal (400) und Fett (700), Halbfett wird als Fett dargestellt.

**PDFs:** neue PDFs immer mit eingebetteter Andika und echtem Text exportieren (Vorlesen). Stand 15.12.2026 haben 15 von 93 PDFs eine andere Schrift. Dafür liegt keine Quelldatei im Repo, sie müssen aus dem Original (Word, Canva) neu exportiert werden:
- Biologie 7 Zelle: `entdeckung-der-zelle/arbeitsblatt-1.pdf` (Calibri), `zellgroesse-und-form/arbeitsblatt-1.pdf` (Calibri), `zelle-zum-organismus/arbeitsblatt-2.pdf` (Verdana), `fotosynthese-2/arbeitsblatt-a.pdf`, `-b.pdf`, `arbeitsblatt-do-now-sicherung.pdf` (Inter, Noto, Roboto)
- Biologie 9 Gesundheit: `impfen/arbeitsblatt.pdf` (Calibri), `allergie/arbeitsblatt.pdf` (Arial, Open Sauce)
- Geografie 7 Risikoräume: `erdbeben-tokio-2/beobachtungsbogen.pdf`, `gruppenzettel.pdf`, `massnahmenkarten-namensschilder.pdf`, `erdbeben-haiti-chile/arbeitsblatt-1.pdf` (OpenDyslexic)
- `biologie/klasse-9/beispiel-materialseite/` (3 Platzhalter-PDFs, Helvetica, nicht sichtbar)

Prüfen: `pdffonts datei.pdf` zeigt die eingebetteten Schriften.

## Themenbilder (optional)

Statt nur Typografie kann rechts neben dem Titel ein Themenbild stehen. Das Bild steht neben dem Text, nie darunter oder dahinter. Das Fachmuster bleibt hinter dem Bild sichtbar.

- **Fachseite:** In `biologie/index.html` und `geografie/index.html` steht ein auskommentierter Block. Ergänze die Klasse `mit-bild` bei `band-inner` und entferne die Kommentarzeichen um die `figure`. Bild nach `assets/img/fach/biologie.webp` bzw. `geografie.webp` legen.
- **Materialseite:** Am `body` ergänzen: `data-bild="assets/img/<material>/titel.webp"` (Pfad ab Repository-Stamm), `data-bild-alt` und `data-bild-quelle`. Lädt das Bild nicht, verschwindet es.
- **Anforderungen:** 4:3, WebP, möglichst unter ca. 150 KB, eigene Bilder oder klare Lizenz, Urheber und Lizenz in der Quelle, keine erkennbaren Personen (besonders keine Minderjährigen) ohne Einwilligung, aussagekräftiger Alternativtext. Ohne `data-bild-alt` gilt das Bild als Dekoration.

Die Fachseiten zeigen Fotos (`assets/img/fach/biologie.webp`, `geografie.webp`), der Impuls der Woche ein Foto (`assets/img/impuls/blatt.webp`). Zum Ersetzen: Datei gleichen Namens überschreiben, Alternativtext und Bildunterschrift im HTML bzw. `bildAlt` und `bildQuelle` in `impuls.json` anpassen. **Vor der Veröffentlichung** müssen in den Bildunterschriften Urheber und Lizenz stehen (derzeit steht dort „Quelle und Lizenz ergänzen").

## Piktogramme (ARASAAC)

Seit 16.12.2026 nutzt das Portal Piktogramme von [ARASAAC](https://arasaac.org) als Lesehilfe, vor allem für Schülerinnen und Schüler mit DaZ oder LRS.

**Lizenz:** CC BY-NC-SA 4.0. Autor Sergio Palao, Eigentum der Regierung von Aragón. Erlaubt ist nur nichtkommerzielle Nutzung, Bearbeitungen (z. B. zugeschnittene oder umgefärbte Piktogramme) stehen unter derselben Lizenz. Das Portal ist nichtkommerziell. Nutzungsbedingungen: https://aulaabierta.arasaac.org/en/terms-of-use

**Quellenzeile:** Jede Seite und jedes Druckblatt mit Piktogrammen trägt diese Zeile (auf Materialseiten als `<p class="lp-fuss lp-pikto-quelle">` vor `</main>`, Muster in `vorlage/index.html`):

> Piktogramme: Sergio Palao, ARASAAC (https://arasaac.org), Eigentum der Regierung von Aragón, Lizenz CC BY-NC-SA 4.0

**Ablage:** Kein Hotlink. Die Bilder liegen in `assets/img/piktogramme/`: `<name>-sw.png` (Schwarz-Weiß) und `<name>.png` (Farbe), je 240 px. **Verwendet wird die Schwarz-Weiß-Fassung**, am Bildschirm und im Druck: Sie passt zum ruhigen Portalstil. Die Farbfassung bleibt nur als Reserve im Repo. Die Liste mit ARASAAC-Nummer, Schlagwort und Link steht in `assets/img/piktogramme/piktogramme.json`. Operatoren heißen `op-…` (z. B. `op-erklaeren`), damit derselbe Operator überall dasselbe Bild hat.

**Neues Piktogramm:**

1. `python3 tools/piktogramm.py neu ohr Ohr --es oreja` trägt Name, deutsches und optional spanisches Suchwort ein (auf arasaac.org vorher nachsehen, welches Bild passt; mit `--id 1234` lässt sich die Nummer direkt setzen).
2. `python3 tools/piktogramm.py laden` holt Nummer und Bilder (braucht Netz zu api.arasaac.org und Pillow). Im Cloud-Container ist arasaac.org gesperrt: Dann die geänderte Liste auf einen Branch pushen. Die GitHub Action „Piktogramme laden“ holt die Bilder und legt sie als Commit dazu.
3. Bild ansehen. Der erste Treffer passt nicht immer (Beispiel: „Nerv“ ergab „nervös“). Dann Eintrag löschen oder `id` von Hand setzen und die PNG-Dateien entfernen.

**Einsatz:**

- Wortspeicher: Piktogramm vor dem Wort, `<img class="lp-pikto" src="…/assets/img/piktogramme/ohr-sw.png" alt="" width="240" height="240">` im `li`.
- Operatoren: Piktogramm in `<strong class="lp-op">` vor dem Verb. Immer dasselbe Bild für denselben Operator. Bisher gibt es `op-erklaeren` und `op-ordnen`. Für beschreiben, entscheiden und vergleichen hat ARASAAC nur Strichfiguren (bzw. „wählen“ ergab „telefonieren“), diese Operatoren bleiben vorerst ohne Bild.
- **Ein Stil:** Nur ausgemalte Standardbilder, keine Strichfiguren (ARASAAC `schematic`). Das Werkzeug lädt nur den Standardstil und trägt `stil` in die Liste ein. `check.py` meldet einen Fehler, wenn eine Seite Stile mischt.
- Später möglich: Stationen- und Ablaufkarten, Regeln und Werkzeuge in Präsentationen (Timer, Lärmampel), Druckblätter mit der `-sw`-Datei.
- **Nie als einziger Bedeutungsträger.** Das Wort steht immer daneben, deshalb `alt=""`. Nur dort, wo das Bild den Begriff wirklich zeigt (Ohr, Knie, Thermometer). Für abstrakte Fachbegriffe (Sinneszelle, Reflexbogen) lieber kein Piktogramm als ein irreführendes.
- Keine Piktogramme mit Gewalt- oder Sexualbezug (filtert das Werkzeug). Keine erkennbaren Personen: ARASAAC-Figuren sind gezeichnet, das ist unproblematisch.
- Dunkelmodus: `.lp-pikto` hat einen weißen Grund, sonst verschwinden die schwarzen Linien.

`python3 tools/check.py` prüft: Bilder zu jedem Eintrag vorhanden, jedes Piktogramm einer Seite steht in der Liste, Quellenzeile (ARASAAC, BY-NC-SA) auf jeder Seite mit Piktogrammen, `alt` gesetzt.

Erste Seiten (16.12.2026): `biologie/klasse-9/nervensystem/sinnesorgane/uebung/`, `biologie/klasse-9/nervensystem/kniereflex/`, `vorlage/`.

## Navigation

Die Navigation aller Portalseiten kommt aus `assets/js/nav.js` (Liste `SEITEN`). Ein neuer Bereich wird nur dort eingetragen. Die Links im HTML (`<nav class="top-nav">`) sind der Rückfall ohne JavaScript.

- **Breites Fenster (ab 46rem):** Kopfleiste mit Biologie, Geografie, Alle Materialien und „Mehr“ (Begriffe, Nachhaltigkeit, Nachrichten, Hilfe).
- **Handy:** feste Leiste am unteren Rand mit Start, Biologie, Geografie, Alle und „Mehr“. „Mehr“ öffnet ein Blatt mit den übrigen Bereichen (Escape oder Tipp daneben schließt). Der aktive Bereich ist fett und hat eine getönte Marke hinter dem Symbol, also nicht nur Farbe. Flache Fläche mit Linie, kein Glas. Die Leiste beachtet den sicheren Bereich des Geräts (`env(safe-area-inset-bottom)`).
- Materialseiten und Präsentationen haben diese Leiste bewusst nicht. Dort führt „Zurück“ (Kopfleiste bzw. Knopf im Werkzeugrand) eine Ebene höher: zur Materialseite der Stunde oder zur Themenfeld-Seite (`assets/js/rueckweg.js`, siehe docs/inhalte-ergaenzen.md). Materialseiten einer Reihe haben zusätzlich die Leiste „← Nr. 7 · Alle Stunden · Nr. 9 →“, eigenständige Präsentationen einer Reihe zeigen vorige und nächste Stunde in „Weitere Werkzeuge“ und am Ende der Leseansicht.
- **Alle Materialien und gefilterte Fachliste:** Ohne Suchwort gegliedert nach Themenfeld (Kopf führt zur Themenfeld-Seite) und darin nach Reihe, wie auf der Themenfeld-Seite. Mit Suchwort eine flache Trefferliste. Der Filter „Nachhaltigkeit“ zeigt nur Ziele mit Material.

**Startseite:** Suche, „Zuletzt geöffnet“ (nur wenn vorhanden), Fächer, Klassenstufen, Impuls der Woche, Aktuell, Fächerübergreifend. Die Wege zum Material stehen vor Impuls und Meldungen.

## Lesemodus

Das Symbol „Aa" in der Kopfleiste (Portal und Materialseiten) öffnet die Einstellungen: Schriftgröße (3 Stufen), Zeilenabstand und Darstellung (Auto, Hell, Dunkel). Gespeichert wird nur im Browser (`localStorage`), ohne Konto und ohne Übertragung. Die Einstellung gilt portalweit. Auf Vorlagenseiten wirken Schriftgröße und Zeilenabstand auf den ganzen Inhalt, bei eingehängten Anwendungen auf die Kopfleiste.


## Ältere Browser (Boards)

Manche Boards laufen mit einem älteren Chrome oder Android-Browser. Dort fehlt `color-mix()`. Eine Variable, die mit `color-mix()` berechnet wird, ist dann ungültig, und alles in dieser Farbe verschwindet (Beispiel: der Torwart im Elfmeter-Impuls, Nervensystem Stunde 1). Deshalb gilt:

- Wichtige Farben (`--ad`, `--tint`, Fachfarben) brauchen einen festen Wert. Feste Mischfarben je Themenfeld (`--tf-ad`, `--tf-tint`, `--tf-summe`) erzeugt `tools/themenfarben.py`.
- Wer `color-mix()` neu einsetzt, ergänzt einen Ersatz im Block `@supports not (color:color-mix(in srgb,red 50%,blue))` (Muster am Ende von `praesentation-design.css`).
- SVG-Figuren in einem Impuls nicht nur in einer abgeleiteten Variablen färben, sondern mit festem Ersatzwert, z. B. `stroke="var(--ad,#fff)"` reicht nicht, weil eine ungültige Variable den Ersatz nicht auslöst. Besser eine feste Farbe oder eine Variable mit festem Wert.
- `inset` nicht verwenden (ältere Browser kennen es nicht), stattdessen `top`, `right`, `bottom`, `left` ausschreiben. Für `cqw` und andere neue Einheiten vorher einen festen Wert setzen (Muster: Lärmampel in `praesentation.css`).
- `aspect-ratio` nicht allein verwenden (ältere Browser: Höhe 0). Stattdessen ein `::before` mit `padding-top` in Prozent (Muster: `.lp-pr-aquarahmen` in `praesentation.css`).
- Mikrofon und Ton (Lärmampel): den Ton-Kontext direkt beim Antippen anlegen, nicht erst nach der Mikrofon-Abfrage, und die Messung über einen stummen Regler an die Ausgabe hängen. Sonst bleibt der Messwert auf älteren Browsern bei null und die Ampel steht still auf Grün. Liefert das Mikrofon 3 Sekunden lang gar kein Signal, stoppt die Ampel und sagt, warum.
- Leise Mikrofone (Boards ohne automatische Verstärkung, Pegel oft um −85 dB): Der Balken reicht von −120 bis −10 dB, Regler und Kalibrieren bis −130 dB. Liegt der Pegel in den ersten 2 Sekunden mehr als 15 dB unter der Gelb-Grenze, passt die Ampel ihre Grenzen einmal selbst an und speichert sie für das Gerät. Unter dem Regler steht der Pegel als Zahl, dazu Gelb, Rot, die Spanne der letzten 10 Sekunden und der Stand (`LAERM_VERSION` in `praesentation.js`, bei jeder Änderung an der Ampel hochzählen). Ein Foto davon reicht zur Fehlersuche am Board.
- Gemessen wird nur die Schwankung um den Mittelwert, nach einem Hochpass bei 80 Hz. Das Promethean-Board lieferte zeitweise einen festen Versatz (konstant −9 dB, Spanne 0 dB), der sonst als Dauerlärm zählt. Kommt 5 Sekunden nur Stille, meldet die Ampel das. Ändert sich die Messung, `cfg.v` hochzählen: Dann misst sich die Ampel beim nächsten Start neu ein.
- Gestörtes Mikrofon: Bleiben alle nicht stummen Rohwerte 10 Sekunden lang über −40 dB und auf 1,5 dB gleich, ist das kein Schall. Die Ampel stoppt dann mit „Mikrofon gestört“ und empfiehlt ein USB-Mikrofon. So geschehen am Promethean-Board (Android-Chrome, 14.12.2026): immer −9 dB, auch nach Hochpass, und eine Kalibrierung ergab im Mittel etwa −99 dB, also viele völlig stumme Blöcke dazwischen.
- Nur den Rohweg des Mikrofons nutzen (`echoCancellation`, `noiseSuppression`, `autoGainControl` aus). Der normale Weg mit automatischer Verstärkung taugt nicht: Am Board drehte er die Verstärkung in Ruhe hoch, die Ampel stand dauerhaft auf Rot (Pegel um −9 dB). Am Board liegt der Rohweg in Ruhe um −105 dB, bei Lärm um −90 dB. Das reicht, wenn die Grenzen eng am Ruhepegel liegen: unter −80 dB Gelb = Ruhe + 6 dB, Rot = Gelb + 6 dB, sonst + 8 und + 10 dB.
- Werkzeug-Fenster (Lärmampel, Timer usw.) liegen über den Folien. Jede Klasse darin beginnt mit `lp-pr-`, sonst greifen Folien-Regeln wie `.m1` (Materialkasten) oder `.aus` und verformen das Fenster. Meldungen stehen direkt unter dem Startknopf, nicht am Fensterende.

### Touch (Board, Tablet)

- Hover-Hervorhebungen bleiben auf Touch-Geräten nach dem Antippen hängen. `praesentation.js` setzt deshalb bei Finger oder Stift die Klasse `lp-touch` an `html`. Neue `:hover`-Regeln in Präsentationen so schreiben: `html:not(.lp-touch) .feld:not(.an):hover`.
- Knöpfe und Antippfelder auf der Bühne sind nicht markierbar und ohne Doppeltipp-Zoom (Block am Ende von `praesentation-design.css`). Zum Ziehen gedachte Elemente brauchen `touch-action:none` und Pointer-Events (Muster: `.dg` in `stunde.js`), nicht HTML-Drag-and-drop.
