# Vererbung: Meiose-Film und „Würfle eine Eizelle“

## Daten
`chromosomen-laengen.txt`: die Längen der 24 menschlichen Chromosomen aus dem
Referenzgenom **GRCh38**, geholt von Ensembl
(`https://ftp.ebi.ac.uk/ensemblorg/pub/current_fasta/homo_sapiens/dna_index/Homo_sapiens.GRCh38.dna.toplevel.fa.gz.fai`).
Diese Längen stehen in den Balken auf der Seite und bestimmen auch die Längen
der vier Chromosomen im Film (Chromosom 1, 7, 13 und 20, maßstäblich verkleinert).

## Film (film.py, namen.py)
Gezeichnet mit dem Kugel-Zeichner aus `tools/film-wald-atom/membran.py`.
30 Sekunden, 720 Bilder, rund 2 Minuten auf 4 Kernen.

    python3 film.py ORDNER VON BIS SCHRITT [BREITE]
    PYTHONPATH=. python3 namen.py > namen.html

Ablauf: ruhender Kern, Verdopplung (aus einem Chromatid werden zwei), Paarung in
der Mitte, Crossing-over (zwei Paare tauschen ein Stück, die Farbe wechselt),
erste Teilung (die Paare werden getrennt, die Seite ist Zufall, `SEITE`),
zweite Teilung (die Chromatiden werden getrennt), vier Zellen mit vier
verschiedenen Mischungen.

Rot ist mütterlich, blau väterlich. Im Film sind es vier Paare statt 23, sonst
erkennt man nichts.

## Rechnung auf der Seite (werkzeuge/vererbung/vererbung.js)
Je Chromosom wird gewürfelt, ob es mütterlich oder väterlich anfängt. Dazu
kommen Austausche: einer ist Pflicht, dazu im Mittel etwa einer je 110 Millionen
Basen, höchstens vier. Die Stellen sind gleichverteilt. Das ist eine grobe Regel,
echte Austausche sind nicht überall gleich wahrscheinlich.

Der Vergleich zweier Eizellen zählt, wie viele Basen in beiden vom selben
Elternteil stammen. Das ergibt im Mittel etwa 50 Prozent, genau wie bei echten
Geschwistern. Geprüft mit sechs Durchgängen: 41 bis 52 Prozent.
