# Das Herz und der Blutkreislauf

Skripte für `werkzeuge/herz/`. Arbeitsordner der Skripte: `/tmp/herz`.

1. 3D-Vorlagen: Human Reference Atlas, `hubmapconsortium/ccf-3d-reference-object-library`, Ordner `VH_Male/v1.2` (CC BY 4.0). Benötigte `.glb` nach `/tmp/herz/roh/` kopieren.
2. `feld.py`: Lage der Schnittfläche und Bewegung von Vorhöfen und Kammern. `klappen.py`: Segelklappen drehen sich um den Klappenring, Taschenklappen sind nachgebaut. `kappe.py`: welches Gewebe auf der Schnittfläche liegt (`kappe.npz`).
3. `takt.py`: Ablauf eines Herzschlags. `reihe.sh` rechnet mit `szene.py` (Blender als Python-Modul) alle Einzelbilder: aufgeschnitten (`pl/`), durchsichtige Adern (`gl/`), von außen siehe unten. Rund 45 Minuten auf 4 Kernen.
   Außenansicht: `aussen_form.py` verschmilzt die Kammern zu einer Oberfläche, legt Fett in die Furchen und lässt feine Kranzgefäße darauf wachsen (`aussen.npz`). `aussen.py` rechnet daraus mit Blender 12 Bilder eines Herzschlags (`reihe-aussen.sh`, Ordner `au3/`, 1800x1012, zeigt 1,25-mal so viel wie das Filmbild).
4. `film.py`: Blutzellen auf ihren Wegen, Zusammensetzen, Kodieren (rund 2 Minuten). Einzelne Bilder: `python3 film.py 190 290`.
5. `taktbild.py`: 12 kleine Bilder für den Herzschlag im Kreislauf. `organe.py`: Lunge, Gehirn, Leber und Darm, Nieren, Muskel.
6. `seite.py`: schreibt `werkzeuge/herz/index.html`, Namen im Film aus `namen.json`.
