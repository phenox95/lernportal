# Enzym-Modell: Film und Rechnung

## Film (film.py, bau.py, namen.py)
Quelle: **PDB 3OLD** (menschliche Alpha-Amylase der Bauchspeicheldrüse mit
Zuckerketten in der Spalte, PDBe, frei nutzbar). Geholt über
`https://www.ebi.ac.uk/pdbe/entry-files/download/3old.cif`.

`bau.py` liest daraus:

- alle Atome des Eiweißes (Kette A) mit Element, dazu Kalzium und Chlorid,
- die drei Reste des aktiven Zentrums (Asp197, Glu233, Asp300),
- die Zuckerringe, die wirklich in der Spalte liegen: Der Hemmstoff Acarviostatin
  belegt die Plätze +2 und +1 (Kette C, Ringe 2 und 3), −1 (ACI 503), −2 und −3
  (Kette B, Ringe 1 und 2). Geschnitten wird zwischen −1 und +1.

Achtung: Die Zuckerketten D und E kleben **außen** am Enzym, mehr als 20 Å vom
aktiven Zentrum entfernt. Eine erste Fassung des Films hat Kette D benutzt und die
Stärke deshalb an der falschen Stelle geschnitten.

Die **Stärkekette** (14 Ringe) entsteht so: An jeden der fünf Plätze kommt ein
gemessener Traubenzucker-Ring, deckungsgleich auf den dort gemessenen Ring gelegt
(Abweichung höchstens 0,3 Å). Nach außen wird mit gemessenen Schritten von Ring zu
Ring verlängert, leicht verdreht. Gesucht wird ein Weg, der dem Eiweiß nie näher als
3 Å kommt. Je Schnitt werden zwei Ringe frei, das ist Malzzucker.

Das **entfaltete Enzym** für die Hitze ist ein Zufallsweg: Die C-Alpha-Atome
werden auf eine Kette mit 3,8 Å Abstand gelegt, die Seitenketten bleiben relativ
zum Rückgrat. Im Film wird zwischen gemessener und entfalteter Lage überblendet,
dazu kommt ein Zittern, das mit der Hitze wächst.

`film.py` zeichnet alles mit dem Kugel-Zeichner aus `tools/film-wald-atom/membran.py`
(Umgebungsvariablen `KUGELN`, `TEILE`). 720 Bilder in 1440 × 810 brauchen rund
2 Minuten auf 4 Kernen:

    python3 film.py ORDNER VON BIS SCHRITT [BREITE]
    PYTHONPATH=. python3 namen.py > namen.html

Das Eiweiß bekommt eine ruhige Farbe, damit die orange Zuckerkette und das
aktive Zentrum (rosa) zu sehen sind. Abgeschnittene Stücke werden heller.

## Rechnung auf der Seite (werkzeuge/enzyme/enzyme.js)
    Tempo = Grundtempo · f(Temperatur) · f(pH) · f(Hitze) · Anteil heiler Enzyme
- `f(Temperatur)`: RGT-Regel, je 10 Grad doppelt so schnell.
- `f(pH)`: Glockenkurve um den besten pH-Wert des Enzyms.
- Über der Grenztemperatur (Amylase und Pepsin 50 bzw. 52 Grad, Protease aus dem
  Waschmittel 72 Grad) gehen Enzyme kaputt. Das geht **nicht** zurück, auch wenn
  man wieder abkühlt. Genau das sollen die SuS in Aufgabe 4 sehen.

Die Zahlen sind gerundete Schulbuchwerte, keine Messwerte. Das steht auch auf
der Seite im Modellhinweis.
