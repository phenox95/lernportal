# Stadtklima Berlin: Karte und Modell

## Karte (karte.py)
Quelle: **ESA WorldCover 10 m, 2021, v200** (CC BY 4.0), Kachel `N51E012`
aus dem S3-Speicher `esa-worldcover.s3.amazonaws.com`. `rasterio` liest nur das
Fenster um Berlin (13,088 bis 13,761 Ost, 52,338 bis 52,676 Nord) und fasst es
mit `Resampling.mode` auf 180 mal 108 Felder zusammen. Ein Feld ist also rund
400 mal 400 Meter groß. Das dauert wenige Sekunden, die große Kachel wird nie
ganz geladen.

    python3 karte.py ../../daten/stadtklima-berlin.json

Die WorldCover-Klassen werden auf fünf Gruppen zusammengefasst:
1 Wald und Bäume (10, 90, 95), 2 Wiese, Acker, Park (30, 40, 100),
3 bebaut (50), 4 offener Boden (60, 70), 5 Wasser (80).
Anteile im Ausschnitt: 53,6 / 25,8 / 17,6 / 0,0 / 3,0 Prozent.

## Modell (werkzeuge/stadtklima/stadtklima.js)
Jedes Feld bekommt einen Grundwert für eine Sommernacht, in Grad über dem
Umland: bebaut +4,2, offener Boden +1,0, Wiese 0,0, Wald −0,8, Wasser −1,2.
Danach wird zweimal über die Nachbarschaft gemittelt (Kastenfilter mit Radius 3
und 2 Feldern), weil Wärme sich in der Luft verteilt und ein einzelnes
Grundstück das Viertel nicht allein bestimmt.

Die Werte sind gerundete Erfahrungswerte aus Messungen in Städten, keine
Messreihe für Berlin. Das steht auch auf der Seite im Modellhinweis.

Ein Pinselstrich ändert 3 mal 3 Felder, also etwa 1,2 mal 1,2 Kilometer.
Neben dem Mittel über alle bebauten Felder zeigt die Seite den Wert für das
geänderte Viertel (geänderte Felder plus 1 Kilometer drumherum) vorher und
nachher. Geprüft: 8 Striche Bäume in der Innenstadt senken dort 3,01 auf 2,30
Grad, 8 Striche Bebauung heben 1,78 auf 2,09 Grad.
