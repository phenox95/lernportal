# Film „Ein Signal kommt über den Spalt“

Arbeitsordner `/tmp/syn`, Studiolicht wie beim Auge unter `/tmp/auge/studio.hdr`. Rund 20 Min. auf 4 Kernen, davon 15 Min. für `platte.png`.

1. `modell.py 1 2880 /tmp/syn/orte.exr paesse`: Ort jeder Stelle im Bild (für Verdeckung und Leuchten).
2. `modell.py 48 2880 /tmp/syn/offen.png stufe:1`: 3 geöffnete Bläschen, nur Ausschnitt.
3. `modell.py 32 2880 /tmp/syn/teile.png teile`: ein Bläschen und ein Transmitter einzeln.
4. `modell.py 40 2880 /tmp/syn/platte.png platte`: die Synapse in Ruhe.
5. `film.py 0 432`: Bilder zusammensetzen (unter 1 Min.). `film-namen.py`: Wege der Namen für `film.js`.

Kodieren: x264, 24 Bilder je Sekunde, crf 25, `-g 16`. Vereinfacht: nur 3 Bläschen, die Leuchtfarben sind ausgedacht, die Zeit ist stark verlangsamt.
