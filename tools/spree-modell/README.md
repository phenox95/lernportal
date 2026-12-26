# Hochwasser an der Spree

Daten und Rechenweg für `werkzeuge/hochwasser/`.

## Was das Werkzeug zeigt

Ein räumliches Ufer, an dem das Wasser steigt und fällt, die Spree von der Oberlausitz bis Berlin
als Satellitenkarte mit Relief und die Ganglinie an vier Pegeln.
Die Schülerinnen und Schüler stellen Regenmenge, Versiegelung, freien Platz in der
Talsperre Spremberg und den Spreewald ein und verfolgen die Hochwasserwelle.

## Daten (`lauf.py`)

    python3 tools/spree-modell/lauf.py     # schreibt werkzeuge/hochwasser/lauf.js (rund 4 KB)

- **Flusslauf**: Natural Earth 10 m, `ne_10m_rivers_europe` (gemeinfrei). Alle Abschnitte
  mit dem Namen „Spree“ werden an ihren Endpunkten verbunden, beginnend an der Quelle,
  abgeschnitten an der Mündung in die Havel bei Spandau. Danach alle 2 km neu abgetastet.
  Die Linie ist 297 km lang, der echte Fluss 382 km: Natural Earth kürzt die Schleifen ab.
  Im Oberlauf folgt die Linie einem östlichen Quellarm, Bautzen liegt 24 km daneben und
  bekommt deshalb keinen Punkt. Alle anderen Orte liegen weniger als 3,5 km neben der Linie.
- **Höhen**: Copernicus DEM GLO-30 (Amazon Open Data, `copernicus-dem-30m`). Je Punkt das
  Minimum im Umkreis von etwa 200 m, weil der Fluss die tiefste Stelle im Tal ist und die
  Linie oft einige 100 m daneben liegt. Danach flussabwärts laufendes Minimum, weil ein
  Fluss nicht bergauf fließt. Ergebnis: 278 m im Bergland, 96 m an der Talsperre, 69 m in
  Cottbus, 50 m im Spreewald, 30 m in Berlin.
- Braucht `numpy`, `tifffile` und `imagecodecs`. Die Kacheln liegen danach in `/tmp/lp-spree-cache`.

## Bilder

- **Karte** (`karte.py ZIEL.webp`): Satellitenfarben aus dem Sentinel-2-Mosaik von ESA WorldCover 2021
  (CC BY 4.0), Relief aus dem Copernicus DEM. Rand: 13,15 bis 15,0 Grad Ost, 51,02 bis 52,66 Grad Nord,
  gleiche Zahlen in `hochwasser.js` (`LO0` bis `LA1`). Braucht `rasterio` und `opencv`.
- **Ufer** (`ufer.py wiese|kai ORDNER 0,0.1,...,2.8 32 80`): Blender als Python-Modul. Maße in Metern,
  z = 0 ist der normale Wasserstand. Uferwiese auf 0,8 m, Weg und Haus auf 1,5 m, Kellerfenster ab 1,63 m.
  In Berlin-Mitte unterer Uferweg auf 0,8 m, Straße auf 2,05 m. 29 Bilder je Ufer, je Bild rund 30 Sekunden.
  Die Texte in `folge()` richten sich nach diesen Höhen. Modelle und Texturen von Poly Haven (CC0) liegen
  dabei im Ordner `roh/`: tree_small_02, shrub_02, grass_medium_01, grass_medium_02, dandelion_01,
  painted_wooden_bench, street_lamp_01 als glTF, die Oberflächen als `roh/tex/NAME_Diffuse.jpg` und `_Rough.jpg`.
  Danach auf den Hintergrund #F3F5E9 legen und als WebP `wiese-00` bis `wiese-28`, `kai-00` bis `kai-28` sichern.

## Modell (`werkzeuge/hochwasser/hochwasser.js`)

Fünf Abschnitte: Bergland, Lausitz, Spreewald, Mittlere Spree, Berlin. Je Abschnitt eine
Fläche (zusammen rund 10 100 km², die veröffentlichte Größe des Einzugsgebiets), eine
Fließgeschwindigkeit (veröffentlicht: im Mittel 50 cm/s, zwischen Cottbus und Köpenick
17 cm/s, in Berlin 9 cm/s) und eine Zeit, bis das Wasser aus der Fläche im Fluss ankommt.

1. **Abflussbeiwert**: versiegelte Flächen geben 80 % des Regens ab, unversiegelte je nach
   Boden 6 bis 14 % (Sandboden in der Lausitz hält viel zurück).
2. **Sammeln**: Der Zufluss läuft durch zwei Speicher hintereinander, deshalb steigt die
   Ganglinie langsam an und fällt noch langsamer ab.
3. **Laufen**: Flussabwärts wird die Welle verzögert (Länge durch Geschwindigkeit) und
   abgeflacht (Speicher). Die Welle läuft anderthalbmal so schnell wie das Wasser selbst.
4. **Talsperre Spremberg**: hält alles über 45 m³/s zurück, bis der eingestellte freie
   Platz voll ist, und lässt danach langsam ab. In echt: Gesamtstauraum 38,47 Mio. m³, davon
   17,40 Mio. m³ Hochwasser-Rückhalteraum (Landesamt für Umwelt Brandenburg). Der Regler
   startet deshalb bei 17 und geht bis 38.
5. **Spreewald**: als Binnendelta ein starker Speicher (110 h). Mit offenem Umflutkanal
   läuft das Wasser daran vorbei (18 h), die Welle wird höher und kommt früher an.
6. **Wasserstand**: Faustformel aus dem Abfluss, der Stand wächst mit der Wurzel aus dem
   Verhältnis zum mittleren Abfluss.

Prüfen ohne Seite: `node tools/spree-modell/pruefen.js` schneidet den Rechenteil aus der Datei
und gibt für acht Fälle Scheitel, Tag und Wasserstand an allen Pegeln aus.

**Vergleich mit dem Hochwasser im Juni 2013** (Darstellung des Hochwassers 2013, FGG Elbe):
Spremberg 146 m³/s am 5./6. Juni, Lübben rund 90 m³/s am 12. Juni, Leibsch rund 59 m³/s etwa
zwei Tage später. Für Berlin fehlt ein solcher Vergleichswert.

## Grenzen

Flächen, Beiwerte und Rückhaltezeiten sind geschätzt. Das Modell zeigt Größenordnungen und
Zusammenhänge, es ist keine Vorhersage. Das steht auch auf der Seite.
