# Bilder für die Präsentationen Risikoräume (Geo 7)

1. `karten.py` rechnet die Reliefkarten Europa, Sizilien und Jangtse aus den Terrain Tiles (Höhen und Meerestiefen) mit Küsten, Grenzen und Flüssen von Natural Earth. Es schreibt auch `karten.json`: Damit rechnet `lage()` in `quelle/reihe.py` Länge und Breite in die Stelle im Bild um.
2. `monsun.py` rechnet die Regenkarten Winter und Sommer (ERA5, Mittel 1990 bis 2019) und schneidet die Modellbilder aus dem Film „Ein Jahr mit dem Monsun“ (`tools/monsun-modell/`).
3. `fotos.py ORDNER` schneidet die Fotos zu und schreibt die Nachweise nach `quelle/bilder.json`.

Ergebnis: `geografie/klasse-7/risikoraeume/bilder/`. Wie man freie Fotos findet: `tools/nervensystem-bilder/README.md`.
