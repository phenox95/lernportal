# Film „Fotosynthese“ (2. Fassung, 23.12.2026)

Mikroskop-Look, alles gezeichnet, keine Fotos. Braucht Python mit numpy, scipy und pillow, dazu ffmpeg. Blender (`bpy`) nur, wenn sich die Teilchen ändern.
Alles in einem Arbeitsordner ausführen, `andika-b.ttf` (aus `assets/fonts/andika-bold.woff2`) dazulegen.

1. `blatt.py laub laub.png`, `blatt.py quer q0.png 0 0 1600 3840`, `blatt.py quer q1.png 642 122.5 400 3840`, `blatt.py quer q2.png 787 204.0625 110 2560`
2. `chloroplast.py em2 0 0 1 2560`
3. `teilchen.png` und `teilchen.json` liegen fertig hier. Neu: `BILD=karte ART=T teilchen-blender.py -- test 24 1920 0 0 ../le-karte-T`, noch einmal mit `EINZELN=1` nach `../le-einzeln`, dann `teilchen.py`. Das kleine „2“ wird einzeln gesetzt, weil die Schriftdatei kein tiefgestelltes Zeichen hat.
4. `film.py bild fr 0 561` (4 Prozesse mit SCHRITT 4: etwa 30 Sekunden), `ton.py ton.wav`, dann mit ffmpeg als MP4 (H.264, crf 25) und WebM (VP9, crf 38) ausgeben, 24 Bilder je Sekunde
5. `film.py lage`, dann `seite.py` (Namen und Begriffe auf der Filmseite)
