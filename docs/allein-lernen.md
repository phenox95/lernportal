# „Allein lernen“: Lernwege für zu Hause

Eine Seite je Stunde, die ohne Lehrkraft funktioniert. Dauer 15 bis 20 Minuten. Muster: `biologie/klasse-9/nervensystem/reiz-reaktion/allein/`.

## Aufbau
| Schritt | Aufgabe | Regel |
|---|---|---|
| Rätsel | Anlass zum Selbermachen, danach eine Vermutung | Die Vermutung wird nie als richtig oder falsch bewertet. Sie taucht in Schritt 3 wieder auf |
| Ansehen | Bilder, Film oder Modell in kleinen Stationen | Ein Gedanke je Station, vorhandene Bilder der Stunde nutzen |
| Üben | drei bis vier Aufgaben von ●○○ bis ●●● | Operator zuerst. Hilfe in Stufen: Tipp, Satzanfang oder Ansatz, Lösung |
| Testen | fünf Fragen, dann ein Auftrag für zu Hause | Jede falsche Antwort hat eine eigene Erklärung. Ergebnis als „Das kannst du schon“, keine Punkte, keine Noten |

Der Auftrag für zu Hause liefert etwas, das im Unterricht gebraucht wird, zum Beispiel für die Do Now.

## Anspruch wächst mit der Klasse
Die Sprache bleibt einfach, der Denkschritt wird schwerer. Der Einstieg ist in jeder Klasse für alle lösbar.

| Klasse | Niveau (grob) | ●●●-Aufgabe |
|---|---|---|
| 7 | D bis E | Zusammenhang in mehreren Schritten erklären, ein Material |
| 8 | E, teils F | zwei Materialien verbinden, auf einen neuen Fall übertragen |
| 9 | F, teils G | Daten prüfen, Für und Wider abwägen, Urteil begründen |
| 10 | F bis G | mehrere Materialien, eigene Kriterien, eigene Lösung begründen |

Beispiele für Aufgabe 4:

- Klasse 7, „Zwei Beben, ein Rätsel“: zwei Beben in Taiwan vergleichen, einen Vorschlag begründen.
- Klasse 7, „Woraus wächst ein Baum?“: eine historische Deutung beurteilen, einen fairen Versuch planen.
- Klasse 7, „Warum rast dein Herz?“: zwei Herzen vergleichen, eine falsche Aussage beurteilen.
- Klasse 7, „Warum zieht hier niemand weg?“: ein echter Streit um umgeleitete Lava, eine eigene Regel begründen.
- Klasse 7, „Lebt dieser Stein?“: ein Bärtierchen nach 30 Jahren im Eis, eine Schlagzeile beurteilen, einen Versuch planen.
- Klasse 7, „Tiere im Zahnbelag“: eigene Prüffragen entwickeln und drei Beiträge damit beurteilen.
- Klasse 7, „Salat macht schlapp“: Streusalz und Straßenbäume, eine eigene Regel begründen.
- Klasse 7, „Durch das Sieb“: eine eigene Regel für „ein Organismus“ entwickeln und an der Portugiesischen Galeere prüfen.
- Klasse 7, „Tausend kleine Münder“: aus Museumsblättern auf die Luft von früher schließen und einen Versuch dazu planen.
- Klasse 7, „Die Erde atmet“: das fehlende Kohlenstoffdioxid in „Biosphäre 2“ finden und einen neuen Versuch entwerfen.
- Klasse 7, „Eine Zelle mit Hut“: zwei Tausch-Versuche vergleichen, die Aufgabe des Zellkerns erklären und das Zellmodell verbessern.
- Klasse 7, „Der Blob findet den Weg“: zwei Netze mit Messwerten vergleichen und einen eigenen Versuch planen.
- Klasse 8, „Welches Land ist das?“: Gelerntes auf Katar übertragen, eine falsche Aussage beurteilen.
- Klasse 9, „Fängst du den Schein?“: Startregel im Sprint, echter Fall mit widersprüchlichen Daten.
- Klasse 9, „Wenn der Wind schläft“: Annahmen und Auftraggeber zweier Studien prüfen, einen Vorschlag mit Kriterien entwickeln.
- Klasse 9, „Wer schützt Mia?“: einen Post mit richtigen Zahlen und falschem Schluss prüfen, Für und Wider abwägen.
- Klasse 10, „Wer verträgt Milch?“: zwei Hypothesen mit Befunden prüfen, Sicherheit des Ergebnisses beurteilen.
- Klasse 10, „Wie viel Wasser steckt in deiner Jeans?“: vier widersprüchliche Zahlen nach Zählweise und Interesse beurteilen, ein ehrliches Etikett entwickeln.
- Klasse 10, „Die Katze ohne Schwanz“: zwei Zählungen mit zwei Erwartungen vergleichen, die Stichprobe beachten, eine Zucht nach eigenen Kriterien bewerten.
- Klasse 10, „Die blaue Familie“: zwei Versionen einer Geschichte am Stammbaum prüfen und beide Quellen beurteilen.

## Technik
- `assets/garden/allein.css` und `allein.js`. Fachinhalte stehen nur im HTML. Die Seite trägt `main[data-allein="kennung"][data-titel][data-pfad]`.
- Bausteine: `data-vermutung`, `data-stationen`, `data-kette` (Karten in richtiger Reihenfolge, `data-frage` ist die Rückfrage bei einem Fehler), `data-vergleich` (freier Text und Beispielantwort), `data-zahl` (`data-fehler` ordnet typischen Fehlern einen Hinweis zu), `data-test`, `data-messen` (cm in Sekunden), `data-schaetzen` (erst schätzen, dann auflösen: mit Knöpfen oder mit Schieber von 0 bis 100, zeigt danach `data-nach-wette`), `data-notizen` (eigene Beobachtungen merken). `data-schein` gehört nur zur Musterstunde.
- Der Stand liegt in `localStorage` unter `garden.allein`, nur auf dem Gerät. Die Startseite zeigt daraus „Hier weitermachen“.
- In `projects.json` als erste Datei der Stunde eintragen, `"art": "Lernweg"`.
- Die Seite ist öffentlich: Lösungen nur so, dass die SuS sie selbst per Knopf öffnen. Keine Lehrkrafthinweise.

## Zusätze seit Dezember 2026

- `data-richtig="…"` am Schieber ersetzt den Satz „Richtig sind etwa N.“, zum Beispiel wenn die Lösung fast 0 ist.
- `.al-hundert.al-felder` zeigt Kästchen statt Gläser.
- `.al-mini` für kleine Zeichnungen auf Kettenkarten (Pyramiden ordnen).
- `.al-breit-tab` für Tabellen mit viel Text, `.al-lang` für Textfelder im Auftrag.
- Zahlenfelder verstehen „10000“, „10 000“ und „10.000“ als dieselbe Zahl.
- Zahlenfelder mit negativem Ergebnis ohne `inputmode`, sonst fehlt auf dem iPhone das Minus.

## Einstiege und Aufgaben abwechseln (Dezember 2026)

Nicht jeder Lernweg beginnt mit einer Schätzfrage. Mit `data-einstieg` und einer `id` steht ein Baustein im Rätsel (Klasse `al-spielfeld`), danach erscheint `data-nach-wette`. Ohne `data-einstieg` ist er eine Aufgabe.

- `data-tippbild`: Punkte (`.al-punkt` mit `data-ziel`, `data-text`) auf einem Bild, Suchaufträge in `.al-suche`. Jeder falsche Punkt erklärt, was er zeigt. Lage der Punkte immer am Bild prüfen.
- `data-vorhersage` mit `data-wahl="A|B"`: zu jedem Ding eine von zwei bis vier Antworten, dann auflösen. Bei drei oder vier Antworten `al-flach` an die Liste (niedrigere Bilder), bei nur zwei Dingen `al-zweidinge`, bei drei `al-drei`. `al-ganz` zeigt breite Bilder ohne Zuschnitt. `data-tipp` erscheint bei Fehlern, `data-warum` bei der Lösung.
- `data-fehlertext`: falsche Sätze antippen, der berichtigte Satz steht in `data-falsch`.
- `data-stoppuhr`: kleiner Versuch zu Hause mit Ansagen. Immer mit Ausweg (`data-ohne`), wenn Material fehlt.
- `data-enthuellen`: Ein Knopf zeigt das Bild danach.
- `data-bildregler`: Ein Regler blättert durch die Bilder in `.al-film`, gesucht ist eine Stelle (`data-von`, `data-bis`).
- `data-fehlertext` mit `data-treffer="Zucker gefunden."`: gesuchte Wörter sammeln statt Fehler.
- `data-falten`: Band im Kasten, zeigt große Oberfläche auf wenig Platz (nur zum Ausprobieren).

Beispiele, alle Stunden der Reihe: Stoffwechsel (Bio 7), Zelle (Bio 7), Hundezuchtverein (Bio 10) und Gesundheit (Bio 9). Lernwege verraten die Lösung der Stunde nicht.

Aufgabe 4 in Klasse 10 verlangt Daten und ein eigenes Urteil: Hypothesen an einer Tabelle prüfen (`mutagene/allein/`), ein Diagramm gegen eine Werbung halten (`genmutation/allein/`), eine Regel mit eigenen Kriterien entwickeln (`autosomal-gonosomal/allein/`).

## „Zu Hause lernen“ (`zuhause/`)

Einstieg auf der Startseite. Klasse, Fach und Thema wählen, dann:

- **Ich war krank:** verpasste Stunden antippen. Der Plan je Stunde: Lernweg (wenn es einen gibt), Präsentation, Karteikasten, erste Übung, Arbeitsblatt. Am Ende eine eigene Frage für den Unterricht.
- **Ich übe für den Test:** Termin wählen und jede Stunde als „unsicher“, „geht so“ oder „sicher“ einschätzen. Unsichere Stunden kommen zuerst, verteilt auf mehrere Tage. Am letzten Tag wird alles laut wiederholt, dazu der Lerncheck des Themenfelds.

Alles kommt aus `projects.json`: `reihe`, `folge`, `begriffe` und `dateien` mit `art`. Wer eine Stunde dort sauber einträgt, muss hier nichts tun. Stunden mit dem Titel „Lerncheck …“ stehen nur am letzten Tag, „LEK …“ gar nicht im Testplan. Keine Punkte, keine Noten. Der Stand liegt im Browser unter `garden.zuhause`.
