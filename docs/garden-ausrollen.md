# Garden-Design ausrollen (ab 21.12.2026)

Felix hat entschieden, das Design aus Entwurf 5 „Garden“ (Branch `entwurf/konzept-5-garden`, Draft-PR #390) Stück für Stück ins Portal zu übernehmen. Reihenfolge: risikoärmstes zuerst. **Startseite, Menü (`assets/js/nav.js`) und bestehende Seiten ändern sich erst nach Felix' ausdrücklichem Ja.**

Werkzeug für alle Etappen: `tools/garden-uebernehmen.py` holt Seiten aus dem Entwurfs-Branch, setzt sie an ihren Portal-Ort und biegt Pfade, Kopf und Fußzeile auf das Portal um. Stil und Skripte liegen in `assets/garden/`.

## Etappen

| Nr. | Was | Ändert Bestehendes? | Prüfschritt |
|---|---|---|---|
| 1 | **Werkzeuge** unter `werkzeuge/`: Reaktionstest, Räuber und Beute, Kreuzungsquadrat, Mikroskop, Klimadiagramm, Erdbebenkarte, Maßstab, Weltzeit, Quellenblatt, Übersicht `werkzeuge/`. Noch nirgends verlinkt, `noindex` | nein | `tools/check.py`, `tools/umbruch-pruefen.js werkzeuge/`, Browser 1280 px und 390 px ohne Fehler, Daten laden, ES5 (kein `=>`, `let`, `const`), kein `color-mix`, `inset`, `:has` |
| 2 | Weitere Werkzeuge: die übrigen Labor-Nachbauten (Sensor, Kamera, Ablauf, Modelle) mit den Skripten aus `labor/` (keine Kopien), Karteikasten mit Stunden-Begriffen. Familiensprachen erst, wenn die Übersetzungen gegengelesen sind | nein | wie 1, dazu Kamera, Mikrofon, Kompass und QR am Handy und am Board |
| 3 | **Blender-Filme** (Reise zum Erdmittelpunkt, Jahreszeiten, Plattentektonik, Synapse) als eigene Seiten | nein | Video spult (Range-Anfragen), MP4 läuft am Board, Größe unter 1,5 MB je Film, Namen lesbar am Handy |
| 4 | Übungen und Lernmodule im Garden-Rahmen, neben den bisherigen | nein | jede Übung einmal durchspielen, Speichern im Browser, Board-Touch |
| 5 | **Verlinken**: Labor, Fachseiten und Präsentationsleiste zeigen auf die neuen Seiten, alte Adressen leiten weiter | ja, Ja nötig | Linkprüfung, alte QR-Codes funktionieren |
| 6 | Neue Seitentypen, die Bestehendes ersetzen: Stundenseiten, Lehrkraft-Bereich, Kalender, Begriffe, Suchsel, BNE, Nachrichten, Fakten-Check | ja, Ja nötig | je Seite Vorher/Nachher-Bild für Felix, Funktionen wie bisher (Filter, Speichern, Druck) |
| 7 | Fachseiten Biologie und Geografie, Materialübersicht | ja, Ja nötig | alle Materialien auffindbar, `check.py` |
| 8 | Startseite, Kopf, Menü, Fußzeile, Hilfe, Impressum, Datenschutz, danach Offline-Speicher (`sw.js`) | ja, Ja nötig | Gerätetest Handy, Tablet, Board; Rechtstexte wörtlich |

Ältere Präsentationen werden seit 24.12.2026 einzeln umgebaut, siehe `docs/garden-praesentationen.md`.

## Regeln bei jeder Etappe

- Board: ES5-Skripte, kein `color-mix()` ohne Ersatz, kein `inset`, kein `:has()`, `aspect-ratio` nur mit Ersatz (siehe `docs/gestaltung.md`, „Ältere Browser“). Touch: Pointer-Events, `touch-action` bei Ziehflächen.
- Bilder: eigene Zeichnungen, Blender-Renders oder klar lizenzierte Fotos, Nachweis in `assets/garden/LIZENZEN.md`. Keine erkennbaren Personen.
- Nichts für die Lehrkraft (Lösungen, Erwartungshorizonte) in öffentliche Seiten.

## Stand

- Etappe 1: 21.12.2026, `werkzeuge/` mit 9 Werkzeugen (PR #405).
- Etappe 2: 21.12.2026, 21 weitere Werkzeuge und Karteikasten, Übersicht nach Gruppen. Papierkarten: `inset` wird beim Übernehmen ausgeschrieben. Familiensprachen: seit 26.12.2026 unter `werkzeuge/begriffe-sprachen/`, siehe `tools/begriffe-sprachen/bauen.py`.
- Etappe 3: 21.12.2026, `filme/` mit Übersicht und 4 Filmen (Reise zum Erdmittelpunkt, Jahreszeiten, Plattentektonik, Synapse), Namen im Bild, Regler, Aufgaben mit Lösung zum Aufklappen. Medien in `assets/garden/bilder/` (zusammen 3,6 MB), Skripte `film.js` und `erde.js`, CSS Abschnitte 40 und 41 in `garden.css`.
- Etappe 4: 21.12.2026, `uebungen/` mit Übersicht nach Fach und Klasse und 18 Übungen und Lernmodulen. Eigene Dateien der Übungen (Skripte, Bilder) kommen von ihrem bisherigen Ort, Seiten-CSS wird beim Übernehmen auf `.ub-portal` begrenzt. Relative Links der alten Seiten (`../signalweg/`) werden zum Portal-Pfad aufgelöst und zeigen, wo vorhanden, auf die neue Fassung.

- Etappe 5: 21.12.2026 (Felix' Ja: „Ja, verlinken (ohne Menü)“). Alte Adressen `labor/<werkzeug>/` (31) und die 18 bisherigen Übungsseiten leiten auf die neuen Seiten weiter. In den Weiterleitungen bleibt `lp-spiel-daten` stehen, weil Begriffe-Seite und `check.py` die Begriffe unter der alten Adresse lesen. Labor-Übersicht: Hinweis oben, Karten zeigen direkt auf `werkzeuge/`. Fachseiten Biologie und Geografie: Abschnitt „Selbst ausprobieren“ (Werkzeuge, Filme, Übungen) vor „Aktuell“. Menü und Startseite unverändert. Übungen und Filme ohne `noindex`, Werkzeuge mit `noindex` wie das Labor.
- Etappe 6: 21.12.2026 (Felix: „Weiter“, Wahl „Live-Daten wie bisher“). Im Garden-Stil an derselben Adresse: `kalender/`, `nachrichten/` (mit Themenarchiv `#archiv`), `fakten/` (mit „Zum Üben im Unterricht“), `bne/`, `suchsel/` (Übersicht und Spiel auf einer Seite, die einzelnen Suchsel-Seiten bleiben), `begriffe/` (A bis Z und nach Thema; alte Adressen `?fach=…&nr=…` öffnen das Themenfeld). Neu: `stunden/` (eine Seite je Stunde per Anker, zum Beispiel `stunden/#b9-gesundheit-allergie`) und `fuer-lehrkraefte/` (öffentlich: Do Now aus der Vorstunde, QR-Code, Ablauf-Werkzeuge). `lehrkraft/` bleibt der geschützte Bereich mit Passwort.
  - **Live-Daten:** Keine Seite enthält eingefrorene Inhalte. `assets/garden/live.js` lädt `kalender.json`, `nachrichten.json`, `impuls.json`, `mythen.json`, `bne.json`, `projects.json`, `themenfelder.json` und die Spielinhalte (`lp-spiel-daten`, nur `"geprueft": true`) der Stunden, baut die Inhalte und startet danach das Bedienskript der Seite (`data-danach`). Begriffe, Do Now und Karteikasten sammeln die Spielinhalte aus etwa 90 Seiten (6 gleichzeitig, eine Stunde im Sitzungsspeicher). `assets/garden/daten/stunden-begriffe.js` (Schnappschuss) ist entfernt.
  - Neue Einträge in `projects.json`, `nachrichten.json` usw. erscheinen also sofort, ohne Neubau.
- Etappe 7: 21.12.2026 (Felix' Karte „Ja, Etappe 7 Fachseiten“). `biologie/` und `geografie/` im Garden-Stil: Kopfbild, gleich danach alle Themenfelder (live gezählt), dann die Schaustücke des Entwurfs (Biologie: Zoom bis zur DNA, Größenlineal, Mitose, Synapse-Film; Geografie: Klimastreifen, Insel und Meeresspiegel, Filme Erde, Jahreszeiten, Platten), „Aktuell“ (3 neueste Meldungen des Fachs, live), Materialliste des Fachs mit Suche, Klasse und Art (live, `material.js`), „Ausprobieren“ mit Links zu Werkzeugen, Filmen, Übungen. Alte Adressen: `?klasse=9` setzt den Filter, `#tf-3-1` wählt das Themenfeld. Stunden führen auf `stunden/#…`, Suchsel auf `suchsel/#s-…`. Der BNE-Filter der alten Fachseite entfällt (dafür `bne/`).
- Etappe 8: 21.12.2026 (Felix' Karte „Ja, Etappe 8“). Startseite im Garden-Stil: Suche über Stunden, Materialien, Suchsel und Begriffe, Einstiege Biologie und Geografie mit den größten Themenfeldern, Klassenstufen (`alle/?klasse=N`), Impuls der Woche (nur `"aktiv": true`, Vorschau mit `?impuls=JJJJ-MM-TT`), 3 neueste Meldungen. Alles live über den Baustein `start` in `live.js`. `hilfe/`, `impressum/`, `datenschutz/` im Garden-Stil, Rechtstexte wörtlich (Platzhalter bleiben, `noindex` bleibt). Garden-Kopf, Menü und Fußzeile gelten damit auf allen übernommenen Seiten. Alle Garden-Seiten bekommen Favicon, Manifest und `assets/garden/offline.js` (meldet `sw.js` an). `sw.js` Version `lp-2` mit Garden-Dateien im Offline-Speicher. Altes Menü (`nav.js`) zeigt zusätzlich „Alle Stunden“ und „Für Lehrkräfte“. Korrektur zu Etappe 7: `biologie/` und `geografie/` wieder ohne `noindex`.
  - Noch alt: `alle/` (Materialliste; die Startseiten-Suche „Alle Treffer“ übergibt `?q=`, die alte Liste wertet das noch nicht aus), `labor/`, `offline.html`, die einzelnen Stunden- und Präsentationsseiten.

- Handy kompakt: 22.12.2026 (Felix: „Ich finde die Seiten sehr lang“). `garden.css` Abschnitt 42 gilt nur am Bildschirm bis 40em: kleinere Titel, engere Abstände, dichtere Listen, Fließtext bleibt 18 px. Themenfelder der Materialliste, Schaustücke der Fachseiten, Reihen in `stunden/`, Buchstaben und Themen in `begriffe/` und Monate in `nachrichten/` beginnen dort geschlossen (`gardenKlapp` in `garden.js`), Meldungen zeigen 2 Zeilen und „Mehr“ (`gardenMeldungen`). Suche, Klassenfilter und Links mit `#…` öffnen die passenden Gruppen. Tablet, Rechner, Board und Druck bleiben unverändert. Neue lange Listen am Handy ebenso einklappen.

- Mehr Luft, weniger Text: 22.12.2026 (Felix: „Mich stört auch dass so viel dicht geschrieben steht“, „Es klebt alles so zusammen“). `garden.css` Abschnitt 43: sichtbarer Abstand zwischen Quellenzeile, Titel und Text, Haarlinie mit Luft zwischen Listeneinträgen, dicke Linie nur für neue Abschnitte. Am Handy beginnen Textblöcke in Hilfe, Fakten-Check, Nachhaltigkeit, Für Lehrkräfte und auf den Stundenseiten als Überschriften, lange Einleitungen mit 2 Zeilen (`gardenLang`), lange Reihen mit den ersten Einträgen (`gardenReihe`). Meldungen beginnen auf allen Geräten kurz. Es wurde kein Text gelöscht. Neue Seiten ebenso bauen. Abschnitt 44 (Felix: „Man könnte denke, dass wäre einfach ein Block und alles würde zusammengehören“): Am Handy ist jeder Listeneintrag eine eigene Karte mit Abstand, innen stehen Titel und Zusatzzeile eng zusammen. Danach mit unslop-anything 4.0.0 geprüft (detect.js und dom-probe.js): keine festen Materialzahlen in Fachköpfen, keine Unterzeilen, die nur die Überschrift wiederholen.

**Wichtig ab jetzt:** Änderungen an einer übernommenen Übung oder einem Werkzeug in der neuen Datei (`uebungen/…`, `werkzeuge/…`) machen, nicht mehr an der alten Adresse. `tools/garden-uebernehmen.py` erneut laufen zu lassen überschreibt die neuen Seiten mit dem Stand des Entwurfs-Branches, also danach nur noch gezielt nutzen.

## Nachtrag 23.12.2026: Material und Feinschliff

- `alle/` („Material“) hat jetzt Kopf, Fuß, Lesemodus und Farben des Garden-Designs. Die Liste kommt weiter aus `assets/js/app.js` und `assets/css/styles.css`, das Aussehen gibt `assets/garden/material.css`. `alle/?q=Vulkan` übernimmt das Suchwort der Startseite.
- Regeln für `garden.css`: `:hover` nur in `@media (hover: hover) and (pointer: fine)`. Bereiche, die `live.js` füllt, bekommen eine Mindesthöhe (`:empty`), damit die Seite beim Laden nicht springt (Abschnitt 45).
- Am Handy sind die Themenfelder bei „Material“ eingeklappt, mit Filter offen, bei einer Suche erscheint die flache Trefferliste.
- `themenfeld/` und alle Stundenseiten (Materialseiten) sind im Garden-Design: Kopf und Aussehen in `assets/garden/stundenseite.css`, Liste der Themenfelder wie bei „Material“, Stundenseiten schreibt `tools/stundenseiten.py`.
- Noch im alten Design: `labor/`, `woche/`, `offline.html`, die einzelnen Suchsel-Seiten und einige Übungen (Quiz, Rollen, Stationen).
