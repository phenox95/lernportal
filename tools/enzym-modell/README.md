# Enzym-Modell: Film und Rechnung

## Film (film.py, bau.py, namen.py)
Quelle: **PDB 3OLD** (menschliche Alpha-Amylase der Bauchspeicheldrüse mit
Zuckerketten in der Spalte, PDBe, frei nutzbar). Geholt über
`https://www.ebi.ac.uk/pdbe/entry-files/download/3old.cif`.

`bau.py` liest daraus:

- alle Atome des Eiweißes (Kette A) mit Element, dazu Kalzium und Chlorid,
- die drei Reste des aktiven Zentrums (Asp197, Glu233, Asp300),
- die gemessene Zuckerkette in der Spalte (Kette D, drei Traubenzucker-Ringe).

Die **Stärkekette** entsteht daraus: Die Drehung und Verschiebung von Ring 1 auf
Ring 2 wird mit einem Kabsch-Fit über die gleichnamigen Atome bestimmt
(Abstand der Ringmitten 5,1 Å) und elfmal wiederholt. Die Schraubenform der
Stärke kommt dabei von selbst heraus, die Ringe 4 bis 12 liegen frei vor der
Spalte und stoßen nirgends in das Eiweiß (geprüft mit einem KD-Baum).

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
aktive Zentrum zu sehen sind. Abgeschnittene Stücke werden heller.

## Rechnung auf der Seite (werkzeuge/enzyme/enzyme.js)
    Tempo = Grundtempo · f(Temperatur) · f(pH) · Anteil heiler Enzyme
- `f(Temperatur)`: RGT-Regel, je 10 Grad doppelt so schnell.
- `f(pH)`: Glockenkurve um den besten pH-Wert des Enzyms.
- Über der Grenztemperatur (Amylase und Pepsin 50 bzw. 52 Grad, Protease aus dem
  Waschmittel 72 Grad) gehen Enzyme kaputt. Das geht **nicht** zurück, auch wenn
  man wieder abkühlt. Genau das sollen die SuS in Aufgabe 4 sehen.

Die Zahlen sind gerundete Schulbuchwerte, keine Messwerte. Das steht auch auf
der Seite im Modellhinweis.
