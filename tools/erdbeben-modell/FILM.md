# Film „Ein Beben läuft auf Tokio zu“

Arbeitsordner `/tmp/tok` mit allen Skripten, Studiolicht wie beim Auge unter `/tmp/auge/studio.hdr`. Rund 15 Min. auf 4 Kernen.

1. `mkdir t; holen.py`, `land.json` von Natural Earth, dann `karte.py` und `wand.py`.
2. `block.py 1 2880 /tmp/tok/orte.exr paesse`: Ort jeder Stelle, dazu Kamera, Messstationen und Gelände in `orte.npz`.
3. `block.py 44 2880 /tmp/tok/platte.png platte`: der ganze Block ohne Herd.
4. Ausschnitt um Tokio, 5-mal so fein: `block.py 40 14000 /tmp/tok/nah.png nah`, `… stadt.png stadt`, `block.py 1 14000 /tmp/tok/nahorte.exr nahpaesse`, `… stadtorte.exr stadtpaesse`.
5. `film.py 0 480`: Bilder zusammensetzen (4 Teile gleichzeitig, rund 3 Min.). `film-namen.py`: Wege der Namen für `film.js`.

Kodieren: x264, 24 Bilder je Sekunde, crf 25, `-g 16`.

So bewegt sich das Gestein: Zu jeder Stelle ist der Ort im Raum bekannt. Daraus rechnet `film.py` die Verschiebung (Spannung an der Plattengrenze, schnelle Welle längs, starke Welle quer) und zieht das Bild dorthin. Die Häuser liegen als eigene Ebene darüber und biegen sich.

Vereinfacht: 7 und 4 km je Sekunde wie auf der Karte, Film 5-mal so schnell, Bewegungen stark übertrieben, Herd zu tief gezeichnet, Orte der Stationen ausgedacht, kein Tsunami.
