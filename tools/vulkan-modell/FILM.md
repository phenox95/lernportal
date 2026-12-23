# Film „Der Ätna bricht aus“ (Probe)

Das feste Bild ist die Grundlage: gleicher Berg, gleiches Licht, gleiche Kamera. Nur was sich bewegt, wird je Bild neu gerechnet.

1. `flaechen.py`, dann `film-platte.py 80 3840 g_`: Berg mit Blender, Sonne und Umgebungslicht getrennt, dazu Ort und Richtung jeder Stelle (rund 35 Min. auf 4 Kernen).
2. `film-karten.py`: Wege der Lava auf dem echten Gelände, Weg des Magmas durch den Schlot. `film-gelaende.py` legt das Gelände für die Lavafetzen ab.
3. `film-rauch.py`: Aschewolke als räumliche Strömung, 208 x 144 x 240 Felder (rund 15 Min.).
4. `film.py g_ 1440 b 0 384 1`: Bilder zusammensetzen, mit Schatten der Wolke auf dem Berg (4 Vorgänge gleichzeitig, rund 15 Min.).

Die Pfade zeigen auf den Arbeitsordner /tmp/w/vf und müssen angepasst werden. `film-lib.py` heißt dort `lib.py`.
Vereinfacht: Zeit gerafft, Wege der Lava nach Hangneigung und Augenmaß.
