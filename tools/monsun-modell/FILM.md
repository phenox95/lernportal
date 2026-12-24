# Film „Der Regen zieht ins Land“

Arbeitsordner `/tmp/mon` mit allen Skripten, Studiolicht wie beim Auge unter `/tmp/auge/studio.hdr`. Rund 45 Min. auf 4 Kernen.

1. `mkdir t; holen.py`, `land.json` von Natural Earth, `karte.py`, `wetter.py x.js` (schreibt `wetter.npz`).
2. `satellit.py`: Farbe und Pflanzenwert (NDVI) aus Sentinel-2, 1.200 Kacheln, 6 Min. `farben.py`: daraus das Land am Ende der Trockenzeit und am Ende der Regenzeit.
3. `block.py 1 3840 /tmp/mon/orte.exr paesse`, `block.py 26 3840 /tmp/mon/trocken-platte.png trocken`, `… gruen-platte.png gruen`.
4. `film.py 0 480` in 4 Teilen gleichzeitig. `film-namen.py`: Wege der Namen für `film.js`.

Kodieren: x264, 24 Bilder je Sekunde, crf 26, `-g 16`.

Wolken: Strahlen durch ein räumliches Rauschen. Wie dicht und hoch sie sind, bestimmt der Regen im jeweiligen Halbmonat (ERA5, Mittel 1990 bis 2019). Windfäden folgen dem Wind aus denselben Daten. Das Land wird dort grün, wo seit Mai genug Regen gefallen ist.
