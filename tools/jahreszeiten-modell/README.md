# Film „Warum gibt es Jahreszeiten?“

38 s, 1440 x 810, 24 Bilder je Sekunde. Eigener Strahlenrechner in Python (numba), ohne Blender, rund 4 Minuten für den ganzen Film.

1. Karten: 12 Monatsbilder der NASA (Blue Marble Next Generation mit Topografie und Meerestiefe, 2004, gemeinfrei), als Kacheln aus https://github.com/marutan/terrasoar-packs/releases/tag/bluemarble-monthly-2004.1. `python3 -I karten.py ORDNER karten.npy`
2. Film: `KARTEN=karten.npy python3 film.py`, Probebilder mit `python3 film.py 11 29` (Sekunden).
3. Seiten: `python3 seite.py REPO` schreibt Film, Namen und Aufgaben in `filme/jahreszeiten/` und `geografie/`.

Echt: Aussehen der Erde je Monat, Neigung der Achse (23,44°), Lage von Berlin (52,5° Nord), Tag- und Nachtlinie. Vereinfacht: Größen, Abstände, Zahl der Drehungen, Kreisbahn. Wolken fehlen, damit Schnee und Grün zu sehen sind.
