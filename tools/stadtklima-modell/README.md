# Stadtklima Berlin: Karte und Modell

## Karte (karte.py, bild.py)
Quelle: **ESA WorldCover 10 m, 2021, v200** (CC BY 4.0), Kachel `N51E012`, dazu das Sentinel-2-Mosaik von ESA WorldCover
(`esa-worldcover-s2`, Kachel `N52E013`). `rasterio` liest nur das Fenster um Berlin (13,088 bis 13,761 Ost, 52,338 bis 52,676 Nord).

    python3 karte.py daten.js s2.npy && python3 bild.py    # daten.js nach werkzeuge/stadtklima/, berlin.webp nach assets/garden/bilder/stadtklima/

228 mal 188 Felder zu 200 mal 200 Metern. Je Feld drei Ziffern (0 bis f): Anteil Bäume, bebaut, Wasser, der Rest ist Wiese.
Seitenverhältnis 1,213. Die erste Fassung war 180 mal 108 Felder in 1,667 gestreckt, ihre Felder waren nicht 400 mal 400 Meter groß.
Die Daten liegen als Skript vor (nicht als JSON), damit die Seite sie ohne Nachladen hat.

## Modell (werkzeuge/stadtklima/stadtklima.js)
Abstand zur Wiese im Umland in Grad, für 100 Prozent dieser Bodenart:

| | Wiese | Wald | bebaut | Wasser |
|---|---|---|---|---|
| 4 Uhr | 0 | +2,0 | +4,7 | +5,5 |
| 14 Uhr | 0 | −3,0 | +3,0 | −4,0 |

Ein Feld mischt seine Bodenarten, danach zweimal Kastenfilter (Radius 2 und 1 Feld, also etwa 600 Meter).
„Bebaut“ ist so gewählt, dass Felder mit mehr als der Hälfte Bebauung im Mittel nachts etwa 3,3 Grad und am Tag etwa 0,5 Grad
wärmer sind als die Wiese (Klimaanalyse 2022, Umweltatlas Berlin, Karte 04.10.2). Nachts sind Wiesen am kühlsten, große Seen am wärmsten.
Annahmen: 30 Grad um 14 Uhr und 14 Grad um 4 Uhr auf der Wiese, dazwischen gleitender Übergang.

Umbauen: Pinsel mit 7 Feldern Durchmesser, höchstens 1000 Felder (40 km²). Umgebaute Flächen liegen über der Wärmekarte, mit echtem Muster aus dem Satellitenbild und einem Umriss in der Farbe der Bodenart, damit man das Gemalte sofort sieht.
