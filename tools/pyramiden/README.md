# Bevölkerungspyramiden und Fotos (Geo 8, Migration)

- `daten.py`: rechnet aus den UN-Daten (World Population Prospects 2024, CC BY 3.0 IGO) die Altersgruppen für Nigeria, Indien, China und Deutschland, 1953 bis 2053 in Schritten von 5 Jahren. Quelle ist das R-Paket `github.com/PPgp/wpp2024` (klonen, `pip install rdata`). Weitere Länder: Nummer nach ISO 3166 in `LAENDER` ergänzen.
- `fotos.py`: schneidet die Fotos zu und schreibt die Nachweise.
- Gezeichnet werden die Pyramiden in `geografie/klasse-8/migration/quelle/reihe.py` (`pyramide`, `land`, `regler`), bewegt mit `data-pyramide` in `assets/garden/praes-ueben.js`.

Die Arbeitsblätter der Stunden zeigen vereinfachte Modellpyramiden nach Weltbank-Daten 2023. Die Form ist dieselbe, die Balken sind nicht gleich lang.
