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

Die Symbole der Themenfelder sind **Lucide** 1.2.100 (ISC-Lizenz, `bilder/LICENSE-lucide.txt`), eingebettet als Inline-SVG über `@iconify-json/lucide`. Einfarbige Linien ohne Kachel, 22 px, in der Fachfarbe. Zelle = `microscope` (Lucide hat kein Zellsymbol). Frühere Fassung dieses Entwurfs nutzte die Symbole aus `assets/js/app.js`; deren Herkunft ist im Portal nicht vermerkt, deshalb ersetzt.

## Offen

- Nur die Startseite. Fachseiten, Lernmodul und Themenübersicht folgen nach Felix' Urteil.
- Die Fotos aus Entwurf 1 sind kopiert, aber noch nicht eingebaut.
- Nachrichten-Texte sind aus Entwurf 4 übernommen (Stand 16.12.2026).

## Biologie-Seite (biologie.html)

- Erzeugt von `werkzeug/bio.py` (nach `bauen.py` ausführen), Skript `bio.js`.
- Größenlineal: 7 Stufen von 10⁰ m (Mensch) bis 10⁻⁹ m (DNA), Wahl über die Punkte der Zehnerskala, Größer/Kleiner als Textlinks. Ohne JavaScript stehen alle Stufen untereinander. Zeichnungen sind eigene SVG, gleich groß gezeichnet (nicht maßstäblich), die Größenangabe steht daneben.
- Mitose: 6 Phasen, 4 Chromosomen (vereinfacht). Übergänge per requestAnimationFrame und setAttribute (keine neuen CSS-Funktionen, läuft auf älteren Boards). Bei „Ohne Bewegung“ und prefers-reduced-motion springt die Zeichnung ohne Übergang.
- Aufgaben mit Operator und Niveau-Markierung; Lösung nur per Knopf (details), kein Erwartungshorizont im Portal.
- Geprüft: sloplint 0 FAIL, Impeccable ohne Befund (nach Entfernen der animierten Marker-Position), unslop ohne Befund; Playwright 1440 und 390 ohne Überlauf und ohne Konsolenfehler. Nicht auf echten Boards getestet.

### Skills für Zeichnung und Bewegung (17.12.)

- **Concept Diagrams** (nousresearch/hermes-agent, MIT) und **Anima** (Garinmckayl/anima, MIT) wurden gelesen und als Regeln übernommen, nicht eingebunden: flach statt Verlauf, nur Details mit Lernfunktion (Zellorganellen entfernt), Beschriftung mit Linien, die an etwas enden, nur 2 Farbbedeutungen, Quellen für Zahlen, ruhige Ersatzansicht.
- **Emil Kowalski** und **genjutsu** (motion-principles): starke Ease-in-out-Kurve (Quart) für Bewegung auf der Fläche, Klick auf eine Phase 700 ms, Abspielen 1500 ms (erklärende Animation), Einblenden der Größenstufe 220 ms mit ease-out, Marker per transform statt left, Druckgefühl (scale 0,97) auf Knöpfen, Beschriftung erst nach der Bewegung.

## Geografie-Seite (geografie.html)

- Erzeugt von `werkzeug/geo.py` (nutzt `werkzeug/hoehen.py`, dafür beim Bauen `pip install matplotlib`; die fertige Seite enthält nur SVG), Skripte `geo.js` und `geo-daten.js`.
- Klimastreifen: 146 Streifen aus GISTEMP, Regler „Bis Jahr“ blendet ein, „Abspielen“ läuft die Jahre ab (linear, in 7 Sekunden, anhaltbar), Anzeige der Abweichung je Jahr. Bei „Ohne Bewegung“ springt das Abspielen ans Ende.
- Insel: erfundenes Gelände aus einer Formel (zwei Berge, Küstenebene), Höhenlinien alle 10 m, dicke alle 50 m, Schnitt von A nach B 4-fach überhöht. Meeresspiegel-Regler 0, 1, 2, 5, 10, 20 m. Überflutetes Land mit Muster und Farbe, Orte A bis D mit Text „Trocken“ oder „Überflutet“.
- Hinweis: Die Insel ist erfunden und wird auch so beschriftet. Die Pegelstufen über 2 m sind Gedankenspiele, keine Prognose.

## Themenseite Klimawandel (klimawandel.html)

- Erzeugt von `werkzeug/thema.py`, Skript `thema.js`. Beispiel für eine Themenseite: Treibhausschema mit Umschalter „Früher“ und „Mehr Treibhausgase“ (laufende Pfeile, bei „Ohne Bewegung“ ruhig), nummerierte Beschriftung, Aufgabe mit Operator, darunter die 4 echten Materialien aus projects.json mit neu geschriebenen Schülertexten.
- Das Schema ist qualitativ, ohne erfundene Zahlen. Die „etwa 15 °C“ sind das übliche Mittel der Erdoberfläche und sollten vor dem Einsatz gegen eine Quelle geprüft werden.

## Nacht 18./19.12.: der Rest

Neu gebaut, alle Seiten mit dem gleichen Menü und der neuen Fußzeile (Alle Stunden, Karteikasten, Familiensprachen, Suchsel, Labor · Hilfe, Für Lehrkräfte, Quellenblatt, Impressum, Datenschutz):

| Seite | Generator | Inhalt |
|---|---|---|
| `stunde.html` | `werkzeug/stunden.py`, `stunde.js` | Übersicht „Alle Stunden“ (73, Filter Fach, Klasse, nur mit Präsentation) und eine Stundenseite je Stunde (`stunde.html#b7-zelle-fotosynthese-1`): Material mit Niveau, Weg durch das Thema mit voriger/nächster Stunde, Begriffe der Stunde, „Passt dazu“, QR-Code. Allergie behält ihre eigene Seite. |
| `hilfe.html`, `impressum.html`, `datenschutz.html`, `404.html` | `werkzeug/seiten.py` | Hilfe neu für den Entwurf (Lesen, Vorlesen, Hilfen, Präsentation). Rechtstexte wörtlich aus dem Portal, Platzhalter bleiben. |
| `lehrkraft.html` | `werkzeug/seiten.py`, `lehrkraft.js` | Öffentlicher Bereich ohne Lösungen: Stunden und Präsentationen, Stundenaufbau, Do Now aus der Vorstunde (3 Aufgaben aus geprüften Begriffen, Groß-Ansicht fürs Board), QR-Code für eine Adresse, Ablauf-Werkzeuge (Link ins Portal), Regeln. Lösungen nur im geschützten Bereich des Portals. |
| `sprachen.html`, `karteikasten.html`, `quellenblatt.html` | `werkzeug/werkzeuge_mehr.py`, `werkzeuge-mehr.js` | Bausteine: Familiensprachen (9 Begriffe, ungeprüft, eigenes Wort ergänzen), Karteikasten nach Leitner mit allen Stunden, Quellenblatt nach TULLU mit 6 Fällen. |
| `werkzeug-kreuzung.html`, `-mikroskop.html`, `-massstab.html`, `-weltzeit.html` | ebenso | Zweite Runde Fachwerkzeuge, auch unter „Ausprobieren“ auf den Fachseiten. |
| `fakten.html` | `werkzeug/fakten.py` | Druckknöpfe: Prüfbogen (A4, s/w, Andika 9 pt) und Gesprächskarten. |

Reihenfolge beim Neubauen: bauen.py, Fachseiten-Generatoren, stunden.py, seiten.py, werkzeuge_mehr.py, labor.py, material.py, fakten.py, uebungen.py, zuletzt `verlinken.py` (biegt Links auf Stunden im Portal auf die Stundenseiten um).
Gemeinsame Aufgaben-Bausteine (Niveau, Aufgabe, Hilfen, Schreibraum, Seitenkopf) stehen in `werkzeug/teile.py`.

## Startseite 19.12. (nach der echten Startseite)

`werkzeug/start.py` baut index.html (von bauen.py aufgerufen; die alte Funktion `start()` bleibt als Rückweg). Übernommen aus der echten Startseite: Suche mit Treffern beim Tippen, „Zuletzt geöffnet“ (garden.js `gardenMerken`, localStorage `garden.zuletzt`), Klassenstufen, Impuls der Woche (impuls.json, Vorschau `?impuls=JJJJ-MM-TT`), Aktuell (3 neueste Meldungen), Fächerübergreifend. Neu: Einstiege Bio/Geo bleiben oben, „Selbst ausprobieren“ mit 6 Werkzeugen, kompakte Klimastreifen, Zeile für Lehrkräfte. materialien.html versteht `?klasse=`, `?fach=`, `?q=`. CSS Abschnitt 36. JavaScript: start.js (ES5).

## Präsentationen Stück für Stück (ab 19.12.)

Gemeinsame Bausteine: `werkzeug/praes_teile.py` (Kopfzeile, Aufgabe, Wortspeicher, Fotos mit Nachweis, Seitenrahmen). Je Präsentation ein Skript, erstes: `werkzeug/praes_erneuerbare.py` (Geo 9, Erneuerbare Energien, 15 Folien, Fotos in bilder/energie/, Nachweise in werkzeug/energie-bilder.json). praes.js kann jetzt zusätzlich: Schätzen mit Stimmen und Auflösen, Aufdecken (Tabelle, Lücken), Zuordnen mit Prüfen, Netz-Modell, QR-Code. Neue Präsentationen in `werkzeug/stunden.py` (NEU) eintragen, damit die Stundenseite sie verlinkt. CSS Abschnitt 39.

## Werkzeugleiste in den Präsentationen

`praes-werkzeuge.js` ist die Werkzeugleiste des Portals (Stift, Timer, Lärmampel mit Aquarium, Folie ausblenden, Blende, Wer ist dran, Gruppen losen, Stoppuhr, Notizzettel, Link und QR-Code, Leseansicht, Belohnungsspiele). Angepasst: `#pr-stage` und `.pr-folie` statt `#stage` und `.slide`, die Minutenangaben `.pr-zeit` starten den Timer, das Garden-Fragenfeld bleibt bei `praes.js`. Gestaltung in `praes-werkzeuge.css` (Portal-CSS plus Garden-Haut am Ende). Eingebunden über `praes_teile.seite(..., spiel_pfad=...)`; der Spielinhalt kommt aus `lp-spiel-daten` der echten Präsentation.

Märchenriff: `python3 werkzeug/blender/riff.py hintergrund 128` und `python3 werkzeug/blender/fische.py 24` (Tiere im gezeichneten Stil: Umrisse mit Freestyle, flache Schatten; Blender als `pip install bpy`, Cycles auf der CPU, etwa 2 Min.), danach `python3 werkzeug/blender/riff_webp.py`; die ausgegebenen Maße gehören in `SPRITES` in praes-werkzeuge.js. `praes-extra.js` bringt Referentenansicht (Taste R, zweites Fenster, zeigt nächste Folie, Phase, Minuten, Sozialform, Uhr; keine Lehrkrafthinweise, weil das Portal öffentlich ist) und Foto in die Folie (Taste F, auch Einfügen und Ziehen). Unter „Weitere Werkzeuge“ stehen außerdem Links auf die Ablauf-Werkzeuge des Portals (Rückkanal, Papierkarten, Planspiel, Zählbogen, Mystery).

## Digitale Übungen der Stunden (19.12.)

`werkzeug/uebungen.py` holt alle Lernmodule, interaktiven Übungen und Simulationen (Bio und Geo) aus dem echten Portal (origin/main) und stellt sie als `uebung-<kennung>.html` in den Garden-Rahmen: Garden-Kopf und -Fuß, Pfadzeile mit Fach, Klasse, Typ und Link zur Stunde. Der Inhalt bleibt wie im Portal, damit Aufgaben und Lösungsprüfung (lernmodul.js, schrittfilm.js, beschriften.js) unverändert laufen.
- Bausteine des Portals liegen in `portal/` (CSS ohne Schriften und Themenfarben), Dateien der einzelnen Seiten in `uebungen/<kennung>/`.
- `uebung-haut.css` legt die Garden-Haut darüber: Garden-Farben, eckig, ohne Schatten, Vollkorn-Überschriften, Linie in Fachfarbe über Material und Aufgabe.
- Inline-CSS der Seiten wird auf `.ub-portal` begrenzt, damit es den Garden-Rahmen nicht verändert.
- Fotos mit Personen (Mystery „Familien“) werden nicht übernommen.
- `daten/uebungen.json` listet alle Übungen; `verlinken.py` biegt damit Portal-Links auf Übungen (in Stunden, Materialien, Begriffen) auf die Garden-Seiten um.

Blender-Filme mit Namen (21.12.): `werkzeug/blender/jahreszeiten-film.py`, `platten-film.py`, `synapse-film.py` (gemeinsame Teile in `film_teile.py`). Aufruf `python3 <film>.py -- film 16 960 0 ENDE /tmp/b3d/<name>/film` (mehrere Prozesse gleichzeitig teilen sich die Bilder über Sperrdateien, `FADEN=1` je Prozess), `-- test 16 960 F F DIR` für ein Probebild, `-- pos 0 960 0 0 DIR` schreibt die Lage der Namen (pos.json, gesammelt in `werkzeug/filme-pos.json`). Danach `python3 werkzeug/blender/film_post.py DIR <name> bilder/filme` (dunkle Bühne, leichtes Leuchten, WebM + MP4, Start- und Endbild) und `python3 werkzeug/filme.py` (setzt die Abschnitte mit Namen, Begriffsliste und Aufgaben in geografie.html und biologie.html). Der Jahreszeiten-Film braucht die Blue-Marble-Textur unter /tmp/nasa/welt.jpg.
