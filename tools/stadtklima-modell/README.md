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
Jedes Feld bekommt einen Grundwert, verglichen mit einer Wiese im Umland:

| | Wiese | Wald | bebaut | offener Boden | Wasser |
|---|---|---|---|---|---|
| Nacht, 4 Uhr | 0 | +2,0 | +4,5 | +1,0 | +5,5 |
| Tag, 14 Uhr | 0 | −3,0 | +0,5 | +0,5 | −4,0 |

Danach wird zweimal über die Nachbarschaft gemittelt (Kastenfilter mit Radius 3
und 2 Feldern), weil Wärme sich in der Luft verteilt und ein einzelnes
Grundstück das Viertel nicht allein bestimmt.

Quelle für Richtung und Größe: Klimaanalyse 2022, Umweltatlas Berlin, Karte
04.10.2 (`https://www.berlin.de/umweltatlas/klima/klimaanalyse/2022/`).
Um 4 Uhr im Beispielgebiet Grunewald bis City West: Rasen 14,2 °C (Minimum),
begrünte Innenhöfe 16,5 bis 18 °C, versiegelte Höfe und breite Straßen bis 1,5 K
mehr, über großen Gewässern 21,8 °C (Maximum). Wälder sind nachts „relativ warm“,
weil das Kronendach sie abschirmt. Um 14 Uhr: Versiegeltes und Rasen am heißesten,
Baumbestand mindestens 3 K darunter, die niedrigsten Werte über Wasser.

Eine erste Fassung hatte nachts Wald (−0,8) und Wasser (−1,2) als kühlste Flächen.
Das ist für die Nacht falsch herum und gilt nur am Tag.

Ein Pinselstrich ändert 3 mal 3 Felder, also etwa 1,2 mal 1,2 Kilometer.
Neben dem Mittel über alle bebauten Felder zeigt die Seite den Wert für das
geänderte Viertel (geänderte Felder plus 1 Kilometer drumherum) vorher und nachher.
