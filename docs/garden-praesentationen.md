# Präsentationen ins Garden-Design umbauen

Auftrag von Felix, 24.12.2026: alle Präsentationen Stück für Stück umbauen. Technik und Folienaufbau stehen in `docs/praesentationen.md`, Abschnitt „Präsentationen im Garden-Stil“.

## Regeln beim Umbau

- Adresse, Inhalt, Aufgaben, Zahlen, Minuten und `lp-spiel-daten` bleiben. Was didaktisch nicht zu den Vorgaben passt (Leitfrage steht vorab da, fehlende Niveau-Marke), wird dabei in Ordnung gebracht und im Pull Request genannt.
- Interaktive Teile (Modelle, Zuordnen, Beschriften) müssen danach dasselbe können wie vorher.
- Vorgabe von Felix, 24.12.2026: „suche immer passende bilder und erstelle grafiken so detailgetreu wie möglich“. Also echte, klar lizenzierte Fotos mit Nachweis in der Bildzeile, vorhandene Modellbilder aus `assets/garden/bilder/` oder Bilder aus echten Messdaten (Muster `tools/nervenzelle-modell/`). Gegenstände, Räume und Menschen nicht in 3D nachbauen, sondern freie Fotos nehmen (Felix, 24.12.2026: die Fotos sind gut, die gerenderten Modelle nicht). Wo man freie Fotos findet: `tools/nervensystem-bilder/README.md`. Bewegung entsteht dann durch Fahrten über das Foto oder freigestellte Teile. Keine Strichfiguren und Symbolskizzen. Keine erkennbaren Personen, keine Abbildungen aus Schulbüchern neu aufnehmen. Buchbilder, die Felix für eine Stunde freigegeben hat (Monsun: PR 257, 260, 298), bleiben: im Impuls oder als Knopf über der Folie (`buch()` in `tools/praes_uebung.py`), mit Quelle.
- Übungen sind fertige Bausteine: `assets/garden/praes-ueben.js` (Liste am Anfang der Datei), eingeschaltet mit `seite(…, ueben=True)`. Es gibt Karten ablegen, eine Frage, richtig/falsch, Aufdecken, Stammbaum, Stelle im Bild antippen, Kreuze auf einer Linie, Säulen antippen, Stichpunkte sammeln, Strichliste, Abhaken, Reiter, Bevölkerungspyramide mit Regler, Wachstumsrechner, Vorher-nachher-Schieber, Lupe (Regler zoomt vom Gegenstand zum Mikroskopbild) und Ja-nein-Tabelle. Das HTML dazu schreibt `tools/praes_uebung.py`. Muster: `biologie/klasse-10/genetik/quelle/reihe.py`, `geografie/klasse-7/risikoraeume/quelle/reihe.py`.
- Karten: Relief aus echten Höhendaten, Muster `tools/risikoraeume-bilder/karten.py`.
- Bevölkerungspyramiden: echte Daten der Vereinten Nationen, `tools/pyramiden/README.md`, gezeichnet in `geografie/klasse-8/migration/quelle/reihe.py`.
- Doppelstunden mit zwei Teilen dürfen zwei Fragenfelder haben. Jedes sammelt eigene Fragen.
- Prüfen: jede Folie bei 1280 × 720 mit allen Schritten und offenen Lösungen (kein Überstand, nichts überdeckt), Übungen einmal durchspielen, Handy 390 px, `python3 tools/check.py`.
- Die verschlüsselte Lehrkraft-Ansicht zeigt noch die alten Folienbilder. Sie braucht das Passwort und wird getrennt nachgezogen.

## Reihenfolge und Stand

Zuerst die Reihen, die nach den Ferien weitergehen.

| Paket | Präsentationen | Stand |
|---|---|---|
| 0 | Energydrinks (Bio 10) | fertig, 21.12.2026 |
| 1 | Allergie (Bio 9), Erneuerbare Energien (Geo 9) | umgebaut, 24.12.2026 |
| 2 | Bio 9 Nervensystem (12): Auftakt, Reiz und Reaktion, Sinnesorgane, Auge, Kurzsichtigkeit, Sinnes-Stationen, Sinnes-Auswertung, Nervenzelle, Erregungsleitung, Synapse, Signalweg, Reflex | umgebaut, 24.12.2026 |
| 3 | Bio 10 Genetik (7): Mendel 2, Stammbaumanalyse, Autosomal/gonosomal, Laktose, Genmutation, Mutagene, LEK-Berichtigung | umgebaut, 24.12.2026 |
| 4 | Geo 7 Risikoräume (8): Ätna, Tokio 1 und 2, Haiti und Chile, Monsun (3), Jangtse | umgebaut, 24.12.2026 |
| 5 | Geo 8 Migration (4): Pyramiden, Folgen, Bevölkerungspolitik, Mystery | umgebaut, 24.12.2026 |
| 6 | Geo 9 und 10 (6): Dunkelflaute, Mini-COP31, COP31, Globale Jacke, Baumwolle, Doku Fast Fashion | umgebaut, 24.12.2026 |
| 7 | Bio 7 Zelle (13). Teil 1: Entdeckung der Zelle, Zellgröße und Form, Zellmodelle, Euglena, Einzeller, Zelle zum Organismus. Teil 2: Fotosynthese 1 bis 4, Zellatmung, Fotosynthese und Zellatmung, Weihnachtsbaum-Nadel | umgebaut, 24.12.2026 |
| 8 | Bio 9 Gesundheit (7): Gesund oder krank, Impfen (3), LEK-Rückgabe, Gesund leben, Vernetzen. Gleiche Folien der drei Impfen-Präsentationen stehen nur einmal in `biologie/klasse-9/gesundheit/quelle/impfen.py` | umgebaut, 24.12.2026 |

Alle Pakete sind umgebaut. Offen ist nur noch die Vorlage `vorlage/praesentation/`. `biologie/klasse-8/zelle/fotosynthese-1/praesentation/` ist nur eine Weiterleitung und bleibt.
