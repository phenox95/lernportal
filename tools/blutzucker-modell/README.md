# Modell „Wie bleibt der Blutzucker im Gleichgewicht?“

Seite: `werkzeuge/blutzucker/`. Zwei Teile: ein berechneter Film und eine Kurve, die im Browser läuft (`blutzucker.js`).

## Film (32 s, 1440 x 810, 24 Bilder je Sekunde)

Gezeichnet wird mit demselben Kugel-Zeichner wie beim Film „Vom Wald bis zum Atom“ (`tools/film-wald-atom/membran.py`). Jede Kugel in einem Eiweiß ist ein Atom an der gemessenen Stelle.

1. `python3 -I bau.py ORDNER_MIT_CIF teile.npz` liest die Strukturen ein und richtet sie aus. Die Dateien kommen von der PDBe, zum Beispiel `https://www.ebi.ac.uk/pdbe/entry-files/download/6pxv.cif`. Gebraucht werden 6pxv, 4zxb, 7wsm, 1ir3 und die Bausteindatei `glc.sdf`.
   - 6PXV: Insulin-Empfänger mit vier Insulin, zusammengeklappt.
   - 4ZXB: derselbe Empfänger, aber offen. Aus beiden rechnet `bau.py` für jeden der sechs Teile die Drehung aus, mit der das Modell im Film zuklappt.
   - 7WSM: das Zucker-Tor GLUT4. Die Achse der Zellhaut kommt aus der Richtung seiner Helices.
2. `KUGELN=../film-wald-atom TEILE=teile.npz python3 film.py ORDNER 0 768 1` rechnet die Bilder (rund 25 Minuten auf 4 Kernen). Danach mit ffmpeg kodieren: x264, crf 31, `-g 16`.
3. `python3 namen.py > namen.html` schreibt die wandernden Namen für `film.js`.

`organe.py` rendert Bauchspeicheldrüse, Leber und Darm aus dem Human Reference Atlas (für spätere Bilder, im Film nicht verwendet).

## Kurve

Der Rechenkern steht in `werkzeuge/blutzucker/blutzucker.js` (Funktion `minute`). Ein Schritt ist eine Minute. Enthalten sind: Aufnahme aus dem Darm in zwei Stufen (Stärke langsam, Zucker schnell), Insulin aus der Bauchspeicheldrüse, gespritztes Insulin, Glukagon, Abgabe aus der Leber, Aufnahme in Muskeln und Gehirn, Zuckerverlust über die Nieren ab 180 mg/dl. Typ 1: kein eigenes Insulin. Typ 2: höherer Nüchternwert, Zellen sprechen schwächer an.

Die Werte sind typisch, keine Messung: gesund nach Brot etwa 120 mg/dl, nach einer Limo etwa 175, Typ 1 ohne Insulin über 300.
