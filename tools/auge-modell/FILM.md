# Film „Von der Tafel ins Buch“

Reihenfolge (Arbeitsordner `/tmp/auge`, rund 25 Min. auf 4 Kernen):

1. `fundus.py` in `/tmp/auge` starten. Dazu `studio_small_09` (Poly Haven, CC0) als `studio.hdr` und Andika Bold als `andika-bold.ttf` ablegen.
2. `modell.py 90 1440 /tmp/auge/platte.png 0`: das ganze Auge einmal.
3. `modell.py 40 1440 /tmp/auge/f/nJ.png J/24 .2,.46,.2,.8` für J = 0 bis 24: nur Linse, Ziliarmuskel und Iris, vom Blick in die Ferne bis zum Blick ins Buch.
4. `film.py 0 456`: Licht, Lichtfleck, Nervensignale und Sehbild darüberlegen.

Kodieren: x264, 24 Bilder je Sekunde, crf 24, `-g 16`. Vereinfacht: Die Linse ändert sich stärker als in echt, der Lichtfleck ist vergrößert.
