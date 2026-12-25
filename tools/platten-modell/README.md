# Film Plattentektonik

Block vom Ostpazifischen Rücken bis zu den Anden bei 22 Grad Süd. Arbeitsordner: `/tmp/platten`.

1. Höhen: Terrain Tiles (terrarium, Zoom 6) von 122 bis 55 Grad West und 8 bis 36 Grad Süd als `h.npz` (Felder `M`, `X0`, `Y0`, `Z`).
2. `sat.py`: Farben aus ESA WorldCover Sentinel-2 nach `sat.npz`. `karte.py`: beides auf den Block umrechnen.
3. `block.py`: Strahlenrechner (numba). Rechte Hälfte maßstabsgetreu (1 Einheit = 80 km), Ozean gekürzt, Höhen etwa 8-fach. Der Meeresboden wandert mit den Platten.
4. `film.py`: Ablauf, Pfeile, Aschewolke, Kodieren (504 Bilder, rund 10 Minuten). Einzelbild bei Sekunde 13: `python3 film.py 13`.
5. `namen.py`: Namen für `filme/platten/index.html`.
