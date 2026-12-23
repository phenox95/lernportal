# Film „Vom Hämoglobin zur Sichelzelle“

Reihenfolge (die Skripte nutzen Arbeitsordner unter `/tmp/w/gf`, vor dem Start anpassen):

1. `film-haemoglobin.py b 0 264 1 1440`: Hämoglobine Atom für Atom (Struktur 2HBS), 264 Bilder.
2. `ader-bewegung.py`: Bewegung der Blutzellen, schreibt `sim.npy`.
3. `ader.py platte p 0 1 1 2400 40`: Ader einmal in Blender. `ader.py film z 0 170 1 1440 10`: nur die Zellen. `ader.py blatt bl 0 128 1 160 24`: Drehbilder für die Animation (`zellen.webp`).
4. `film-ganz.py 0 405`: legt alles übereinander (`komp.py`) und blendet zwischen den Teilen über.
5. `film-namen.py`: Wege der wandernden Namen für den Player.

Kodieren: x264, 24 Bilder je Sekunde, crf 27, `-g 16`.
