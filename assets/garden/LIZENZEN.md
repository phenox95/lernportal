# Lizenzen in assets/garden/

- Code und Gestaltung: Portal-Fassung von Entwurf 5 „Garden“ (Branch `entwurf/konzept-5-garden`), eigene Arbeit für dieses Portal.
- Schriften: Vollkorn 600 (The Vollkorn Project Authors) und Atkinson Hyperlegible Next (Braille Institute), beide SIL Open Font License 1.1, Lizenztexte in `schrift/`. Andika kommt aus `assets/fonts/`.
- `bilder/aquarium/` (Lärmampel, Riff „Echt“): Fotos von iNaturalist, alle CC BY 4.0, freigestellt, gedreht, Farben angepasst; aus dem Riff-Foto wurden kleine Fische entfernt (Weg: `tools/aquarium-fische/`). Clownfisch: 呂一起 (Lyu yi-chi), https://www.inaturalist.org/observations/153814254; Paletten-Doktorfisch: Jim Moore, https://www.inaturalist.org/observations/254019216; Fähnchen-Falterfisch: Darren Obbard, https://www.inaturalist.org/observations/263423438; Imperator-Kaiserfisch: Pauline Walsh Jacobson, https://www.inaturalist.org/observations/146563429; Juwelen-Fahnenbarsch: Pauline Walsh Jacobson, https://www.inaturalist.org/observations/146562903; Sattel-Spitzkopfkugelfisch: Pauline Walsh Jacobson, https://www.inaturalist.org/observations/189854433; Zwergbarsch: desertnaturalist, https://www.inaturalist.org/observations/331950327; Halfterfisch: Bill Levine, https://www.inaturalist.org/observations/178743854; Gelber Segelflossen-Doktorfisch: Will Sides, https://www.inaturalist.org/observations/100468491; Picasso-Drückerfisch: Mike Bowie, https://www.inaturalist.org/observations/293633713; Korallenriff: Ryan McMinds, https://www.inaturalist.org/observations/5606697.

## Werkzeuge (`werkzeuge/`, ab 21.12.2026)

- Seiten, `werkzeuge.js` und `werkzeuge-mehr.js`: eigene Arbeit, übernommen aus Entwurf 5 mit `tools/garden-uebernehmen.py`. Alle Bilder sind im Browser gezeichnet (SVG), keine Fotos, keine Personen.
- Erdbebenkarte: Daten aus `daten/erdbeben.json` (U.S. Geological Survey, Earthquake Hazards Program, US-Public-Domain). Küsten: Natural Earth, ne_110m_land, gemeinfrei. Plattengrenzen: Peter Bird (2003), An updated digital model of plate boundaries, Aufbereitung fraxen/tectonicplates, Open Data Commons Attribution License 1.0.
- Weltzeit-Uhr: Küsten aus Natural Earth (gemeinfrei), wie `daten/weltkarte.json`.
- Mikroskop: Übungsbild Zwiebelhaut als eigene Zeichnung, Zellmaße als typische Schätzwerte (220 bis 360 µm lang).

### Etappe 2 (21.12.2026)

- 21 weitere Werkzeuge (Sensor, Kamera, Ablauf, Modelle, Daten): Inhalt und Skripte der Laborseiten aus `labor/` unverändert im Garden-Rahmen, Haut `labor-haut.css` (eigene Arbeit). Daten, Bilder und Lizenzen wie im jeweiligen Labor-Werkzeug (`daten/`, Nachweise dort). QR-Leser jsQR (Cosmo Wolfe, Apache 2.0) aus `assets/js/vendor/`. Die Simulation „Natural Selection“ wird von PhET (University of Colorado Boulder, CC BY 4.0) eingebettet, wie im Labor.
- `daten/stunden-begriffe.js` (Karteikasten): Begriffe aus den Präsentationen mit `"geprueft": true`, Stand 21.12.2026. Neue Begriffe kommen erst mit einem neuen Lauf von `tools/garden-uebernehmen.py` dazu.

### Etappe 3: Filme (`filme/`, 21.12.2026)

- `bilder/erde-0.webp` bis `erde-5.webp`, `bilder/erde-film.*`, `bilder/filme/jahreszeiten.*`, `platten.*` (bis 24.12.2026), `synapse.*` (WebM, MP4, Start- und Endbild): eigene Filme und Bilder, mit Blender 5.3 (GPL, Ausgabe frei nutzbar) gerendert. Skripte auf dem Entwurfs-Branch unter `entwuerfe/konzept-5-garden/werkzeug/blender/` (`erde-film.py`, `jahreszeiten-film.py`, `platten-film.py`, `synapse-film.py`, `film_post.py`), mit ffmpeg kodiert. Keine Personen.
- Erdoberfläche (Erdfilm, Jahreszeiten): NASA Visible Earth, Blue Marble „Whole world - land and oceans 12000.jpg“, gemeinfrei (NASA Goddard Space Flight Center), https://commons.wikimedia.org/wiki/File:Whole_world_-_land_and_oceans_12000.jpg. Relief und Glanz: Natural Earth ne_50m_land, gemeinfrei.
- `bilder/filme/jahreszeiten.mp4`, `jahreszeiten-start.webp`, `jahreszeiten-ende.webp` (24.12.2026): eigener Film, selbst berechnet (`tools/jahreszeiten-modell/`). Erdoberfläche je Monat: NASA Earth Observatory, Blue Marble Next Generation mit Topografie und Meerestiefe, 2004, gemeinfrei.
- `werkzeuge/stadtklima/daten.js` und `assets/garden/bilder/stadtklima/berlin.webp` (25.12.2026): Landbedeckung (Anteile je Feld von 200 mal 200 Metern) und Satellitenbild von Berlin aus **ESA WorldCover 10 m, 2021, v200** und dem zugehörigen Sentinel-2-Mosaik (© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium, CC BY 4.0), Farben bearbeitet, Rechenweg `tools/stadtklima-modell/`. Keine Personen.

- `bilder/vererbung/film-meiose.mp4`, `film-start.webp`, `film-ende.webp` (24.12.2026): eigener Film, selbst berechnet (`tools/vererbung-modell/`). Die Längen der Chromosomen im Modell auf der Seite stammen aus dem Referenzgenom GRCh38 (Ensembl, Datei `Homo_sapiens.GRCh38.dna.toplevel.fa.gz.fai`, frei nutzbar, Apache-2.0-Hinweis siehe Ensembl). Alles andere ist von uns gezeichnet. Keine Personen.

- `bilder/enzym/film-enzym.mp4`, `film-start.webp`, `film-ende.webp` (24.12.2026): eigener Film, selbst berechnet (`tools/enzym-modell/`). Das Enzym ist die menschliche Alpha-Amylase aus der Proteindatenbank (PDBe, frei nutzbar, CC0): 3OLD (Alpha-Amylase der Bauchspeicheldrüse mit Zuckerketten in der Spalte, Maurus u. a.). Die Stärkekette ist aus den gemessenen Traubenzucker-Ringen dieser Struktur verlängert. Bewegung, Farben und das Entfalten bei Hitze sind von uns ergänzt. Keine Personen.

- `bilder/nahrungsnetz/*.webp` (24.12.2026): 16 Fotos von iNaturalist, alle in Deutschland aufgenommen, quadratisch zugeschnitten, keine Personen erkennbar. Stieleiche (Quercus robur): Alexis Tinker-Tsavalas, CC BY 4.0, Beobachtung 49814252 · Wiesen-Lieschgras (Phleum pratense): Alexis Tinker-Tsavalas, CC BY 4.0, Beobachtung 50644794 · Brennnessel (Urtica dioica): T. Pedro Hafermann, CC0 1.0, Beobachtung 35445856 · Reh (Capreolus capreolus): Stuart, CC0 1.0, Beobachtung 200422513 · Feldmaus (Microtus arvalis): Manuel Schwarz, CC BY 4.0, Beobachtung 52704519 · Raupe des Tagpfauenauges (Aglais io): Harald Schnöde (Schnde), CC0 1.0, Beobachtung 305782154 · Blattläuse (Aphididae): Alexis Tinker-Tsavalas, CC BY 4.0, Beobachtung 81401813 · Heuschrecke (Chorthippus): Holger Braun, CC BY 4.0, Beobachtung 317038158 · Regenwurm (Lumbricus terrestris): Jonas V., CC BY 4.0, Beobachtung 320521216 · Marienkäfer (Coccinella septempunctata): Alexis Tinker-Tsavalas, CC BY 4.0, Beobachtung 65335444 · Blaumeise (Cyanistes caeruleus): Leonard Wägele, CC0 1.0, Beobachtung 36865636 · Kreuzspinne (Araneus diadematus): Frank, CC BY 4.0, Beobachtung 180097686 · Igel (Erinaceus europaeus): Christoph Moning, CC BY 4.0, Beobachtung 37985862 · Rotfuchs (Vulpes vulpes): Kai Löhr, CC BY 4.0, Beobachtung 408993564 · Mäusebussard (Buteo buteo): Christoph Moning, CC BY 4.0, Beobachtung 192097624 · Hallimasch (Armillaria): ahabo, CC BY 4.0, Beobachtung 139248254.
- `bilder/blutzucker/film-blutzucker.mp4`, `film-start.webp`, `film-ende.webp`, `zelle-innen.webp` (24.12.2026): eigener Film, selbst berechnet (`tools/blutzucker-modell/`). Die Eiweiße sind gemessene Strukturen aus der Proteindatenbank (PDBe, frei nutzbar, CC0): 6PXV (Insulin-Empfänger mit vier Insulin, Uchikawa u. a.), 4ZXB (Insulin-Empfänger, Lage der Teile, Croll u. a.), 7WSM (Zucker-Tor GLUT4 des Menschen, Yuan u. a.), 1IR3 (innerer Teil des Empfängers, Hubbard u. a.), Bausteindatei GLC (Traubenzucker). Zellhaut, Bewegung und Farben sind von uns ergänzt. Keine Personen.
- `bilder/filme/fotosynthese.*` (23.12.2026): eigener Film, gezeichnet und berechnet, Teilchen mit Blender 5.3 gerendert, keine Fotos. Ton vollständig berechnet (`ton.py`), keine fremden Aufnahmen. Skripte: `tools/film-fotosynthese/`.
- `bilder/filme/wald-atom.*` (23.12.2026): eigener Film, steht unter CC BY-SA 4.0. Fotos, zugeschnitten und als Kamerafahrt bearbeitet: Wald von Gianluca Congi (iNaturalist, Beobachtung 291016921, CC BY-SA 4.0), Rotbuche von jamie-aa (iNaturalist, Beobachtung 302399720, CC BY 4.0), Blatt von Gerd Eichmann (Wikimedia Commons, „Baden-Baden-Fagus sylvatica-34-Rot-Buche-Blatt-2012-gje.jpg“, CC BY-SA 4.0). Tiefe der Fotos geschätzt mit Depth Anything V2 small (Apache 2.0). Zelle mit Blender 5.3, Chloroplast, Molekül und Atom mit numpy selbst gezeichnet, keine fremden Mikroskopbilder. Eiweiße, Farbstoffe und Fette der Membran aus der Protein Data Bank (CC0 1.0): 5XNL (Fotosystem II mit Lichtsammlern, Erbse), 5L8R (Fotosystem I, Erbse), 6RQF (Cytochrom b6f, Spinat), 6FKF (ATP-Synthase, Spinat), 1RCX (Rubisco, Spinat), 1AG6 (Plastocyanin, Spinat). Das gezeigte Chlorophyll a stammt aus 5XNL, die Wasserstoff-Atome sind ergänzt. Ton vollständig berechnet (`ton.py`). Skripte: `tools/film-wald-atom/`.

### Etappe 4: Übungen (`uebungen/`, 21.12.2026)

- 18 Übungen und Lernmodule: Inhalt und Skripte unverändert von den bisherigen Seiten, im Garden-Rahmen. Bilder und eigene Dateien (z. B. Nervenzelle unter dem Mikroskop, Klima-Grafiken) werden nicht kopiert, sondern an ihrem bisherigen Ort geladen. Nachweise stehen dort.
- `uebung-haut.css` und `portal/*.css` (Stile der Materialseiten und Lernmodule): eigene Arbeit, Fassungen für den Garden-Rahmen.

## Etappe 7: Fachseiten Biologie und Geografie

| Datei | Inhalt | Urheber | Lizenz | Quelle |
|---|---|---|---|---|
| `bilder/start-aletsch.webp` | Aletschgletscher mit Lärchenwald, Schweiz (Startseite) | JoachimKohler-HB | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.de) | [Commons](https://commons.wikimedia.org/wiki/File:Aletschgletscher,_Aletschwald_und_Wannenh%C3%B6rner_(2017).jpg) |
| `bilder/yukon-delta.webp` | Delta des Yukon, Alaska, 22.09.2002, Landsat 7 (Kopfbild Geografie, ab 23.12.2026) | NASA Earth Observatory, Jesse Allen und Robert Simmon, Landsat-Daten des USGS | gemeinfrei (NASA/USGS) | [NASA](https://science.nasa.gov/earth/earth-observatory/yukon-delta-alaska-72762/), Datei über [Commons](https://commons.wikimedia.org/wiki/File:Yukon_Delta,_Alaska_-_NASA_Earth_Observatory.jpg), auf 720 × 540 px zugeschnitten |
| `bilder/mitose-zwiebelwurzel.webp` | Wurzelspitze der Zwiebel, Zellen in Mitose (Biologie) | Josef Reischig | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.de) | [Commons](https://commons.wikimedia.org/wiki/File:Mitosis_(261_13)_Pressed;_root_meristem_of_onion_(cells_in_prophase,_metaphase,_anaphase,_telophase).jpg), auf 1280 px verkleinert |
| `bilder/insel-relief.webp` | Erfundene Insel, aus einer Formel berechnet (Geografie, Meeresspiegel) | eigene Berechnung | frei | – |

- Klimastreifen der Geografie-Seite: Daten NASA GISTEMP v4 (gemeinfrei), im Entwurf in die Seite gezeichnet.
- Art-Symbole der Materialliste: Lucide, ISC-Lizenz. Keine erkennbaren Personen in den Bildern.

## Das Auge (`werkzeuge/auge/`, 23.12.2026)

- `bilder/auge/modell.webp`: eigenes Computermodell, mit Blender gerendert (`tools/auge-modell/modell.py`, `fundus.py`). Studiolicht: `studio_small_09` von Poly Haven, CC0.
- `bilder/auge/schnitt.webp`: eigene Zeichnung (`tools/auge-modell/schnitt.py`).
- `bilder/auge/tafel-buch.mp4`, `film-start.webp`, `film-ende.webp`: eigener Film aus demselben Computermodell (`tools/auge-modell/FILM.md`), 24.12.2026.

## Die Synapse (`werkzeuge/synapse/`, 23.12.2026)

- `bilder/synapse/modell.webp`: eigenes Computermodell, mit Blender gerendert (`tools/synapse-modell/modell.py`). Studiolicht: `studio_small_09` von Poly Haven, CC0.
- `bilder/synapse/schnitt.webp`: eigene Zeichnung (`tools/synapse-modell/schnitt.py`, als Bild gespeichert mit `shot.js`).
- `bilder/synapse/signal-spalt.mp4`, `film-start.webp`, `film-ende.webp`: eigener Film aus demselben Computermodell (`tools/synapse-modell/FILM.md`), 24.12.2026.

## Alarm für Tokio (`werkzeuge/erdbeben/`, 23.12.2026)

- `bilder/erdbeben/karte.webp` und `bilder/erdbeben/block.webp`: eigene Karte und eigenes Computermodell (Blender), Skripte in `tools/erdbeben-modell/`. Lichtquelle: `studio_small_09` von Poly Haven, CC0.
- `bilder/erdbeben/film-tokio.mp4`, `film-start.webp`, `film-ende.webp`: eigener Film aus demselben Computermodell und denselben Höhendaten (`tools/erdbeben-modell/FILM.md`), 24.12.2026.
- Höhen und Meerestiefen: Terrain Tiles (Mapzen/Tilezen, AWS Open Data), mit GMTED2010 und SRTM (courtesy of the U.S. Geological Survey) und ETOPO1 (U.S. National Oceanic and Atmospheric Administration). Küstenlinien: Natural Earth (gemeinfrei).

## Modelle Ätna, Monsun, Impfung, Zelle, Genmutation

- Bilder in `bilder/vulkan`, `bilder/monsun`: eigene Berechnung (Blender, numpy). Höhen und Meerestiefen: Terrain Tiles (AWS Open Data; SRTM, GMTED2010, EU-DEM, ETOPO1). EU-DEM: Produced using Copernicus data and information funded by the European Union, EU-DEM layers. Studiolicht: `studio_small_09` von Poly Haven, CC0. Küsten: Natural Earth (gemeinfrei).
- `bilder/monsun/film-monsun.mp4`, `film-start.webp`, `film-ende.webp`, `block.webp`: eigener Film und eigenes Bild (`tools/monsun-modell/FILM.md`), 24.12.2026. Farben des Landes nach Satellitenbildern: ESA WorldCover 2021, Sentinel-2-Mosaike, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de), enthält veränderte Copernicus-Sentinel-Daten. Wind und Regen: ERA5 (siehe unten).
- Gesteinsschnitte in `bilder/vulkan`: gemalt mit Strukturen aus Gesteinsfotos von Poly Haven (cliff_side, marble_cliff_01, marble_cliff_03, rock_face_03, gravel_floor_02, burned_ground_01), CC0.
- Wind und Regen in `werkzeuge/monsun/wetter.js`: ERA5, Mittel 1990 bis 2019, aufbereitet von WeatherBench 2. Enthält veränderte Informationen des Copernicus Climate Change Service. Weder die Europäische Kommission noch das ECMWF haften für die Nutzung dieser Informationen.
- Bilder in `bilder/impfung`, `bilder/genmutation`: eigene Berechnung, Moleküle aus Strukturen der Protein Data Bank (CC0): 1IGT, 2RKC, 5YXW, 1BNA, 2HBS.
- Fresszelle in `bilder/zelle` (`schnitt-tier-*`, `grau-tier-*`, `fresszelle`): Datensatz jrc_macrophage-2 von [OpenOrganelle](https://openorganelle.janelia.org/), HHMI Janelia, COSEM Project Team, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de), über registry.opendata.aws/janelia-cosem (abgerufen am 23.12.2026). Zugeschnitten, eingefärbt, teils neu berechnet.
- `bilder/zelle/chloroplast.webp`: Tabakblatt, Kirk Czymmek u. a., Danforth Plant Science Center, [EMPIAR-11831](https://doi.org/10.6019/EMPIAR-11831), CC0. Zugeschnitten.
- Pflanzenzelle in `bilder/zelle` (`schnitt-pflanze-*`, `grau-pflanze-*`): eigene Berechnung (`tools/zelle-modell/`), Studiolicht `studio_small_09` von Poly Haven, CC0.

- `bilder/weltkarte-relief.jpg`: eigene Karte (Skript `tools/weltkarte-relief.py`). Höhen und Meerestiefen: Tilezen/Mapzen Terrain Tiles (ETOPO1, NOAA; GMTED2010 und SRTM, courtesy of the U.S. Geological Survey; weitere Quellen: github.com/tilezen/joerd, docs/attribution.md). Küsten: Natural Earth, gemeinfrei.
## Präsentation Allergie (`biologie/klasse-9/gesundheit/allergie/bilder/`, 24.12.2026)

- `pollen-rem.webp`: „Misc pollen.jpg“, Dartmouth College Electron Microscope Facility, gemeinfrei. https://commons.wikimedia.org/wiki/File:Misc_pollen.jpg (verkleinert)
- `katze.webp`: „Cat November 2010-1a.jpg“, Alvesgaspar, CC BY-SA 3.0. https://commons.wikimedia.org/wiki/File:Cat_November_2010-1a.jpg (verkleinert)
- `wiese.webp`: „Blühende Blumenwiese.JPG“, 4028mdk09, CC BY-SA 3.0. https://commons.wikimedia.org/wiki/File:Bl%C3%BChende_Blumenwiese.JPG (Ausschnitt, verkleinert)
- Wiese mit Tarek und Linh, Mastzelle: eigene Zeichnungen.

## Präsentation Erneuerbare Energien (`geografie/klasse-9/ressourcen/erneuerbare-energien/bilder/`, 24.12.2026)

Fotos von Wikimedia Commons, verkleinert. Urheber, Lizenz und Adresse je Bild: `quelle/bilder.json` im Stundenordner. Pumpspeicher-Schnitt und Netz-Diagramm: eigene Zeichnungen, Modellwerte gerundet.

- Bilder in `bilder/vergleich`: Landsat 5 und 8, U.S. Geological Survey und NASA, gemeinfrei. Eigene Bearbeitung, Szenen und Rechenweg in `tools/satellitenpaare.py`.
- Bilder in `bilder/kueste` (vier Küsten, ab 24.12.2026): eigene Blender-Modelle, Skripte in `tools/kueste-modell/`. Bäume, Felsen, Oberflächen und Himmelsfoto von Poly Haven, CC0.
- Bilder in `bilder/schatten` (ab 24.12.2026): eigenes Blender-Modell, Skript in `tools/schatten-modell/`. Oberflächen von Poly Haven, CC0.
- `bilder/zwiebelhaut-rot.webp`: „Cells from a red onion epidermal peel.tif“, Adrian J. Hunter, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.de). https://commons.wikimedia.org/wiki/File:Cells_from_a_red_onion_epidermal_peel.tif (verkleinert)
- `bilder/labrador/schwarz*.webp`: „Black Labrador Puppy.jpg“, Peter M. Chapman, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.de). https://commons.wikimedia.org/wiki/File:Black_Labrador_Puppy.jpg (freigestellt, zugeschnitten; Bearbeitung unter derselben Lizenz)
- `bilder/labrador/braun*.webp`: „FemaleChocolateLabrador.jpg“, Teamlabrador, gemeinfrei. https://commons.wikimedia.org/wiki/File:FemaleChocolateLabrador.jpg (freigestellt, zugeschnitten)
- `bilder/wiese/wiese.webp`: eigenes Blender-Bild (`tools/wiese/`). Gräser, Oberflächen und Himmelsfoto von Poly Haven, CC0.
- `bilder/wiese/hase-1.webp`: Patrick Hacker, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de), https://www.inaturalist.org/photos/118417722; `hase-2.webp`: Jay Pruett, CC BY 4.0, https://www.inaturalist.org/photos/197382374; `hase-3.webp`: CC0, https://www.inaturalist.org/photos/76911835; `fuchs.webp`: Genevieve Early, CC BY 4.0, https://www.inaturalist.org/photos/543807440. Alle freigestellt, Farben angepasst.


## Präsentationen Nervensystem (`biologie/klasse-9/nervensystem/`, 24.12.2026)

- `bilder/nervenzelle/` (`ganz`, `nah`, `krank`, `faser`): eigenes Computermodell, mit Blender gerendert (`tools/nervenzelle-modell/`). Zellkörper und Dendriten in `ganz` sind Messdaten einer echten menschlichen Nervenzelle: H01, Harvard University und Google, CC BY 4.0, Zelle 1304599410, bearbeitet. Axon, Hülle und Endknöpfchen nachgebaut. Studiolicht: `studio_small_09` von Poly Haven, CC0.
- Im Ordner `biologie/klasse-9/nervensystem/bilder/`: Fotos von Flickr (CC BY 2.0, über Open Images), aufbereitet mit `tools/nervensystem-bilder/`: Elfmeter, Hand, Herd, Dose, Kamera, Klassenraum, Domino, Auge, Iris. `synapse-em` und `nervenfasern-em`: Elektronenmikroskop, H01, Harvard University und Google, CC BY 4.0, Ausschnitt und Kontrast bearbeitet. `fang-lineal`: eigene Zeichnung mit Holzoberfläche `ash_veneer` von Poly Haven, CC0.
- Fotos und Grafiken von Wikimedia Commons im selben Ordner, verkleinert. Urheber, Lizenz und Adresse je Bild: `biologie/klasse-9/nervensystem/quelle/bilder.json`. `nervensystem.webp` (OpenStax, CC BY 4.0): Beschriftung entfernt, gespiegelt.
- Teil 2 der Reihe: `lupe`, `fenster`, `pupille-gross`, `briefkasten`, `funke`, `handy`, `mikroskop` von Flickr (CC BY 2.0, über Open Images), Nachweis in `bilder.json`. `papier-scharf`, `papier-unscharf`, `fenster-kopf`: aus `fenster` berechnet (um 180 Grad gedreht, auf Papier gelegt), Foto Brady Wahl, CC BY 2.0. Das Schema der Nervenzelle zeichnet `schema()` in `quelle/reihe.py`.

## Daten der Diagramme (`daten/`, 24.12.2026, Rechenweg `tools/klimadaten.py`)

- `werkzeuge/klimadiagramm/orte.js` und Potsdam in `klimastreifen.json`: GHCN-Daily, NOAA National Centers for Environmental Information (Menne u. a. 2012, doi:10.7289/V5D21VHZ). Mittel aus Tageswerten, eigene Berechnung.
- Erde in `klimastreifen.json`: NASA GISS, GISTEMP v4, gemeinfrei, über github.com/datasets/global-temp.
- `laender-co2.json`: Our World in Data, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de), github.com/owid/co2-data. Ursprung: Global Carbon Budget; Bolt und van Zanden, Maddison Project Database 2023. Auswahl, Rundung, Umrechnung je Person. Kleine Weltkarte: Natural Earth, gemeinfrei, vereinfacht.
- Farben der Klimastreifen: ColorBrewer (Cynthia Brewer, Apache 2.0), Idee der Klimastreifen: Ed Hawkins, University of Reading.

## Präsentationen Genetik (`biologie/klasse-10/genetik/`, 24.12.2026)

- Im Ordner `biologie/klasse-10/genetik/bilder/`: Fotos von Flickr (CC BY 2.0, über Open Images) und iNaturalist (CC BY 4.0), zugeschnitten mit `tools/genetik-bilder/`. Urheber, Lizenz und Adresse je Bild: `biologie/klasse-10/genetik/quelle/bilder.json`. `obst-rot-gruen.webp`: dasselbe Foto wie `obst.webp`, Farben umgerechnet nach Machado u. a. (2009).
- `blut-rund`, `blut-sichel`, `dna-stueck`, `haemoglobin`: Ausschnitte aus den eigenen Bildern in `bilder/genmutation/`. DNA (1BNA) und Hämoglobin (2HBS) aus der Protein Data Bank (CC0), die Blutzellen sind nachgebaut.
- `karte-laktose.webp`: eigene Karte, Umrisse und Relief aus Natural Earth (gemeinfrei), Klassen nach Schulbuch, schematisch. Rechenweg: `biologie/klasse-10/genetik/hundezuchtverein/quelle/karte-laktose.py`.

## Film Plattentektonik, neu (`bilder/filme/platten*`, 24.12.2026)

- Eigener Film, mit eigenem Strahlenrechner berechnet (`tools/platten-modell/`), ersetzt die Blender-Fassung vom 21.12.2026. Höhen von Meeresboden und Anden: Terrain Tiles (AWS Open Data; SRTM, GMTED2010 und ETOPO1, U.S. Geological Survey und NOAA). Farben des Landes: © ESA WorldCover project 2021, enthält veränderte Copernicus-Sentinel-Daten (2021), verarbeitet vom ESA-WorldCover-Konsortium, CC BY 4.0. Erdinneres, Magma und Aschewolke: schematisch, eigene Berechnung.

## Modell Alterspyramide (`werkzeuge/bevoelkerung/`, 25.12.2026, Rechenweg `tools/bevoelkerung-modell/daten.py`)

- `daten/bevoelkerung.json`: World Population Prospects 2019, United Nations Population Division, [CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/deed.de). Textfassungen aus dem R-Paket `wpp2019` über den CRAN-Spiegel bei GitHub. Zehn Länder, 21 Altersgruppen, Fünf-Jahres-Schritte von 1950 bis 2100, Werte in Tausend, auf Tausend gerundet.
- Die eigene Vorausberechnung auf der Seite ist eigene Arbeit. Überlebensanteile und Geburten je Frau werden aus denselben UN-Zahlen abgelesen, das steht auf der Seite.

## Modell Hochwasser an der Spree (`werkzeuge/hochwasser/`, 25.12.2026, Rechenweg `tools/spree-modell/lauf.py`)

- Flusslauf in `werkzeuge/hochwasser/lauf.js`: Natural Earth, 10 m, `ne_10m_rivers_europe`, gemeinfrei. Die Abschnitte mit dem Namen „Spree“ wurden verbunden, an der Mündung in die Havel abgeschnitten und alle 2 km neu abgetastet.
- Höhen in `werkzeuge/hochwasser/lauf.js`: Copernicus DEM GLO-30, [Copernicus](https://spacedata.copernicus.eu/), über Amazon Open Data (`copernicus-dem-30m`). Je Punkt das Minimum im Umkreis von etwa 200 m, flussabwärts laufendes Minimum.
- `bilder/hochwasser/spree.webp`: Satellitenmosaik Sentinel-2 aus ESA WorldCover 2021, © ESA WorldCover project, enthält veränderte Copernicus-Sentinel-Daten (2021), CC BY 4.0, mit Relief aus dem Copernicus DEM GLO-30. Eigene Bearbeitung.
- `bilder/hochwasser/wiese-*.webp` und `kai-*.webp`: eigene Rechnung mit Blender (`tools/spree-modell/ufer.py`). Bäume, Sträucher, Gras, Bank, Laterne und Oberflächen von [Poly Haven](https://polyhaven.com/), CC0.
- Kennzahlen im Text (Länge 382 km, Einzugsgebiet rund 10 100 km², mittlerer Abfluss 38 m³/s am Pegel Sophienwerder und 22 m³/s am Pegel Mühlendamm, Fließgeschwindigkeiten 50/17/9 cm je Sekunde, nutzbarer Stauraum der Talsperre Spremberg 42,7 Mio. m³): veröffentlichte Angaben, im Text der Seite genannt.
- Das Abflussmodell ist eigene Arbeit. Flächen der Abschnitte, Abflussbeiwerte und Rückhaltezeiten sind geschätzt und auf der Seite als Modell gekennzeichnet.

## Herz und Blutkreislauf (`bilder/herz/`, 24.12.2026)

- Herz, Klappen, Adern, Lunge, Gehirn, Leber, Darm, Nieren und Oberschenkelmuskel: 3D-Vorlagen aus der Human Reference Atlas 3D Reference Object Library (HuBMAP, Visible Human Male; Gehirn: Allen Institute; Dickdarm: SBU), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de), https://github.com/hubmapconsortium/ccf-3d-reference-object-library. Verändert: aufgeschnitten, eingefärbt, Bewegung ergänzt, mit Blender gerechnet (`tools/herz-modell/`). Taschenklappen und Blutzellen: eigenes Computermodell.
- Studiolicht: Poly Haven, CC0. Blutmengen im Modell: OpenStax, Anatomy and Physiology, Kapitel 20.4, CC BY 4.0.

## Präsentationen Risikoräume (`geografie/klasse-7/risikoraeume/`, 24.12.2026)

- Im Ordner `geografie/klasse-7/risikoraeume/bilder/`: Fotos von Flickr (CC BY 2.0, über Open Images) und Wikimedia Commons, zugeschnitten mit `tools/risikoraeume-bilder/`. Urheber, Lizenz und Adresse je Bild: `geografie/klasse-7/risikoraeume/quelle/bilder.json`.
- `karte-europa`, `karte-sizilien`, `karte-jangtse`: eigene Karten. Höhen und Meerestiefen: Tilezen/Mapzen Terrain Tiles (ETOPO1, NOAA; GMTED2010 und SRTM, courtesy of the U.S. Geological Survey; weitere Quellen: github.com/tilezen/joerd, docs/attribution.md). Küsten, Grenzen, Flüsse: Natural Earth, gemeinfrei.
- `regen-winter`, `regen-sommer`: eigene Karten. Niederschlag und Wind: ERA5, Mittel 1990 bis 2019. Enthält veränderte Informationen des Copernicus Climate Change Service; weder die Europäische Kommission noch ECMWF haften für die Nutzung. Höhen wie oben.
- `schnitt-*`: Ausschnitte aus dem eigenen Monsun-Modell (`tools/monsun-modell/`), Landfarben Sentinel-2, ESA WorldCover, CC BY 4.0.
- Diagramme Mumbai, Cherrapunji, Kalkutta: eigene Zeichnungen, Werte gerundet nach GHCN-Daily, NOAA National Centers for Environmental Information.
- Buchbilder in `monsun-indien/praesentation/bilder/` und `jangtse-hochwasser/bilder/`: Diercke Geographie 7/8, Westermann. Keine freie Lizenz, auf Wunsch von Felix im Portal, Seite steht am Bild.

## Präsentationen Migration (`geografie/klasse-8/migration/`, 24.12.2026)

- Im Ordner `geografie/klasse-8/migration/bilder/`: Fotos von Flickr (CC BY 2.0, über Open Images), zum Teil zugeschnitten mit `tools/pyramiden/fotos.py`. Urheber, Lizenz und Adresse je Bild: `geografie/klasse-8/migration/quelle/bilder.json`.
- Bevölkerungspyramiden auf den Folien: eigene Zeichnung. Daten: United Nations, World Population Prospects 2024, CC BY 3.0 IGO.

## Präsentationen Geografie 9 und 10 (`geografie/klasse-9/bilder/`, `geografie/klasse-10/globalisierung/bilder/`, 24.12.2026)

- Fotos von Flickr (CC BY 2.0, über Open Images), zugeschnitten mit `tools/geo9-10-bilder/fotos.py`. Urheber, Lizenz und Adresse je Bild: `quelle/bilder.json` in `geografie/klasse-9/` und `geografie/klasse-10/globalisierung/`.
- `weg-der-jacke.webp`: eigene Karte (`tools/weltkarte-relief.py`). Höhen: Terrain Tiles (AWS Open Data, Mapzen), Küsten: Natural Earth, gemeinfrei.
- Aralsee: Landsat 5 und 8, USGS/NASA, gemeinfrei. Stromdaten November 2026: Bundesnetzagentur | SMARD.de, CC BY 4.0, eigene Zeichnung.

## Präsentationen Die Zelle (`biologie/klasse-7/zelle/bilder/`, 24.12.2026)

- Fotos von Flickr (CC BY 2.0), iNaturalist (CC BY 4.0) und Wikimedia Commons (Wasserpest: Toony, CC BY-SA 3.0; Blattquerschnitt: Mnolf, CC BY-SA 3.0; Seerose im Querschnitt: Berkshire Community College, CC0; Priestleys Buch: Wellcome Collection, CC BY 4.0), zugeschnitten mit `tools/zelle-bilder/fotos.py`. Urheber, Lizenz und Adresse je Bild: `biologie/klasse-7/zelle/quelle/bilder.json`. Der Ausschnitt der Wasserpest steht ebenfalls unter CC BY-SA 3.0.
- Kork und Mikroskop: Robert Hooke, Micrographia, 1665, gemeinfrei.
- `minze`, `maus`, `kerze-an`, `kerze-aus`: aus den Fotos freigestellt mit `tools/zelle-bilder/` (Modell U-2-Net, Apache 2.0). Bei `kerze-aus` ist die Flamme entfernt.
- Blattquerschnitt und Seerosenblatt in `fotosynthese-4/praesentation/bilder/`: eigene Zeichnungen, `tools/zelle-bilder/blattschnitt.py`.
- Pflanzenzelle: eigene Berechnung. Tierzelle: OpenOrganelle, HHMI Janelia, CC BY 4.0.
- Ältere Stunden (25.12.2026): `haus`, `ziegelwand`, `ziegel-nah`, `haut`, `papier`, `zwiebel`, `zwiebeln-rot`, `himalaya` von Flickr (CC BY 2.0, über Open Images); `schraubenalge-100`, `schraubenalge-400` von Luka S., iNaturalist (CC0); `muskelgewebe` von Nephron, Wikimedia Commons (CC BY-SA 3.0); `blutzelle-rem` vom NCI Frederick (gemeinfrei). Nachweis je Bild in `bilder.json`, Zuschnitt: `tools/zelle-bilder/fotos_alt.py`.
- `assets/garden/bilder/zelle/zwiebelhaut-4x`, `-10x`, `-40x`: Foto der roten Zwiebel von Adrian J. Hunter, CC BY-SA 3.0. `40x` ist ein Ausschnitt, `10x` und `4x` sind aus dem verkleinerten Foto zusammengesetzt (`tools/zelle-bilder/zwiebelhaut.py`), unter derselben Lizenz.
- Fotos in `kennzeichen-des-lebendigen/bilder/`: Nachweise stehen auf den Folien. Virus: eigenes Modell. Zeichnungen in `zwiebelzellen-mikroskopieren/quelle/`: eigene (`tools/zelle-bilder/praeparat.py`).
- Schulbuchbilder in den Ordnern `praesentation/bilder/` waren schon vorher auf den Folien und bleiben mit ihrer Quellenzeile.

## Präsentationen Gesundheit (`biologie/klasse-9/gesundheit/bilder/`, 24.12.2026)

- Fotos von Flickr (CC BY 2.0) und Wikimedia Commons (gemeinfrei oder CC BY 2.0), zugeschnitten mit `tools/gesundheit-bilder/fotos.py`. Urheber, Lizenz und Adresse je Bild: `biologie/klasse-9/gesundheit/quelle/bilder.json`.
- Gedächtniszelle, Virus und Antikörper auf den Impfen-Folien: eigene Modelle aus `assets/garden/bilder/impfung/`.
- Schema der Herdenimmunität und Säulen: eigene Zeichnungen, `biologie/klasse-9/gesundheit/quelle/impfen.py`.

## Themenfeld-Seiten (`bilder/themenfelder/`)

- `meerechse.webp`: Foto Rob Foster, CC BY 4.0, https://www.inaturalist.org/observations/198861828
- `europa-relief.webp`: eigene Karte (`tools/weltkarte-relief.py`, Zoom 5, Ausschnitt -14,64,45,35, danach in der Breite auf 1280 x 983 gestaucht). Quellen wie `weltkarte-relief.jpg`.

## Lernwege „Allein lernen“ (25.12.2026, Rechenweg `tools/lernwege/`)

- `geografie/klasse-7/risikoraeume/bilder/karte-haiti.webp`, `karte-chile.webp`: eigene Karten im gleichen Maßstab. Höhen: Terrain Tiles (AWS Open Data; SRTM, GMTED2010 und ETOPO1, U.S. Geological Survey und NOAA). Erdbebenzentren: USGS.
- `biologie/klasse-10/genetik/bilder/enzym-laktose.webp`: eigenes Bild aus Messdaten. Struktur 1JYN (Beta-Galactosidase aus E. coli mit Laktose), Protein Data Bank über PDBe, CC0.
- Pyramiden in „Welches Land ist das?“: eigene Zeichnung. Nigeria, Indien, China, Deutschland aus `geografie/klasse-8/migration/quelle/pyramiden.json` (Vereinte Nationen, World Population Prospects 2024, CC BY 3.0 IGO), Katar aus World Population Prospects 2019 (Paket wpp2019, `popM.txt` und `popF.txt`, Jahr 2020).
- Stromkurve und Tageswerte in „Wenn der Wind schläft“: `daten/strom.json` (Bundesnetzagentur | SMARD.de, CC BY 4.0, bearbeitet). Strom aus dem Ausland ist Netzlast minus Erzeugung.

## Energiebilanz (`werkzeuge/energiebilanz/daten.js`, 25.12.2026)

- CO₂ 1750 bis 2025: Indicators of Global Climate Change (Forster u. a.), github.com/ClimateIndicator/forcing-timeseries, MIT-Lizenz. 2025 vorläufig.
- Temperatur 1850 bis 2025: NOAA GlobalTemp, gemeinfrei, über github.com/datasets/global-temp. Rechenweg `tools/energie-modell/daten.py`.
- Landschaft: wie bisher `bilder/kueste/klima*`, eigenes Blender-Bild mit Poly Haven (CC0).

## Klimadiagramm (`werkzeuge/klimadiagramm/bilder/`, 25.12.2026)

- `welt-01.webp` bis `welt-12.webp`: NASA Blue Marble Next Generation 2004, ein Bild je Monat, gemeinfrei (NASA Earth Observatory, Reto Stöckli). Verkleinert und leicht aufgehellt mit `tools/klimadiagramm-karten.py`.
- Fotos von Wikimedia Commons, auf 840 x 560 zugeschnitten:
  - `spitzbergen.webp`: Bernt Rostad, CC BY 2.0, File:Adventfjorden,_Svalbard.jpg
  - `jakutsk.webp`: Ilya Varlamov, CC BY-SA 3.0, File:Yakutia_-_DSC_5456.jpg (Werchojansker Gebirge)
  - `berlin.webp`: Daderot, gemeinfrei, File:Berlin_Tiergarten_vista_-_IMG_8375.JPG
  - `newyork.webp`: Christian David, CC BY-SA 4.0, File:Bethesda_Terrace_and_432_Park_Avenue_from_the_Lake,_Central_Park,_Manhattan,_New_York.jpg
  - `malaga.webp`: Juan Pablo Olmo, CC BY 2.0, File:Montes_de_Málaga_14.jpg
  - `tamanrasset.webp`: Joachim Himmeröder, CC BY-SA 2.0 DE, File:Iharen.jpg
  - `cayenne.webp`: Jonathan Rochet, CC BY-SA 4.0, File:Fromager_Saül.jpg (Saül)
  - `darwin.webp`: Dietmar Rabich, CC BY-SA 4.0, File:Kakadu_National_Park_(AU),_Marrakai_Road_--_2019_--_3765.jpg
  - `alice.webp`: ogwen, CC BY-SA 3.0, File:MacDonnell_Ranges,_April_2004_02.jpg
  - `perth.webp`: Gnangarra, CC BY 2.5 AU, File:JFNP_050626_Gnangarra-5.jpg (John Forrest National Park)

## Vorschaubilder der Modelle und Filme (`bilder/modelle/`, 26.12.2026)

480 x 270 px, Ausschnitte aus den eigenen Modellen, Filmen und Werkzeugen des Portals. Die Quellen stehen jeweils beim Original oben und auf der Seite des Modells. Fotos darin: `kreuzung.webp` aus `bilder/labrador/` (schwarz: Peter M. Chapman, CC BY-SA 3.0; braun: Teamlabrador, gemeinfrei), `phet-selektion.webp` und `raeuber-beute.webp` aus `bilder/wiese/`, `nahrungsnetz.webp` aus `bilder/nahrungsnetz/`. `farbmesser.webp`, `hoerbereich.webp` und `seismograph.webp` sind eigene Zeichnungen.

## Reihe Vielfalt der Erde (Geo 8, 26.12.2026)

- `geografie/klasse-8/vielfalt-der-erde/bilder/` (26.12.2026): `akte-a.webp` bis `akte-d.webp`, `titel-berge.webp` und `weltkarte.webp` sind Kopien aus `werkzeuge/klimadiagramm/bilder/` (tamanrasset, cayenne, spitzbergen, malaga, alice, welt-07). Urheber und Lizenz stehen oben und in `../quelle/bilder.json`.
- Stunde 2, ebenda: `tromsoe-maerz.webp` (Lars Tiede, CC BY-SA 2.0, Wikimedia Commons, File:March_Tromsø.jpg, Ausschnitt), `manaus-maerz.webp` (Ridiculopathy, CC0, Wikimedia Commons, Ausschnitt), `erde-maerz.webp` und `titel-erde.webp` (NASA Blue Marble Next Generation, März 2004, gemeinfrei, als Kugel mit Licht vom 20. März berechnet). Kugel auf den Arbeitsblättern: Küstenlinien aus `daten/weltkarte.json`.
- Wetter am 20. März 2025: NOAA, Global Surface Summary of the Day (Tromsø-Langnes, Manaus-Ponta Pelada) und GHCN-Daily (Schneehöhe Tromsø).
- Stunde 3, ebenda: `newtok-2002.webp` (Landsat 7 vom 21. August 2002, USGS und NASA, gemeinfrei, Szene LE07_L1TP_079017_20020821), `newtok-2026.webp` und `newtok-ufer.webp` (enthält veränderte Copernicus Sentinel-2-Daten vom 13. Juni 2026, Szene S2B_3VWH_20260613), gleicher Ausschnitt, Farben angepasst, Wasser 2002 geglättet, Uferlinie selbst gemessen. `permafrost.webp` (Brandt Meixell, USGS, gemeinfrei, File:Permafrost_revealed_by_coastal_erosion_(9354).jpg), `ufer-taut.webp` (Boris Radosavljevic, CC BY 2.0, File:Permafrost_in_Herschel_Island_001.jpg), `titel-newtok.webp` (Ernie Tyler, CC BY 2.0, File:Newtok_1974_012_(7344053550).jpg), alle Wikimedia Commons, Ausschnitte.
- Stunde 4, `26-von-31/`: `titel-regenwald.webp` (Neil Palmer, CIAT, CC BY-SA 2.0, File:Amazon_CIAT_(5).jpg), `wald-riese.webp` (Ivan Mlinaric, CC BY 2.0, File:Giant_Lupuna_tree_vertical_panorama.jpg), `wald-dach.webp` (Jay, CC BY 2.0, File:Amazon_rainforest_treetops_in_Tena,_Ecuador.jpg), `wald-unterholz.webp` (Bernard Dupont, CC BY-SA 2.0, File:Jungle_understorey_..._(25744010228).jpg), `wald-boden.webp` (Fährtenleser, CC BY-SA 4.0, File:Brettwurzeln_eines_Urwaldriesen_in_Ecuador.jpg), `wald-wolken.webp` (Jeff Schmaltz, MODIS, NASA, gemeinfrei, File:Afternoon_Clouds_over_the_Amazon_Rainforest.jpg), alle Wikimedia Commons, Ausschnitte oder verkleinert. `wald-schnitt.webp`: eigene Zeichnung. Regentage: NOAA Global Hourly, Stationen 82111099999 und 10385099999, gemeinfrei, eigene Auswertung.
- Stunde 5, `dritte-ernte/`: `gerodet.webp` (Matt Zimmerman, CC BY 2.0, File:Amazon_slash_and_burn_agriculture_Colombia_South_America.jpg), `roter-boden.webp` (Fährtenleser, CC BY-SA 4.0, File:Ferralsol-Boden_auf_Praslin.jpg), beide Wikimedia Commons, Ausschnitte. `boden-wald.webp`, `boden-feld1.webp` bis `boden-feld3.webp` und `versuch-tinte.webp`: eigene Zeichnungen.
- Stunde 6, `so-wenig-wie-nie/`: `waldrand.webp` (Ibama, CC BY 2.0, File:Operação_Hymenaea,_Julho-2016_(29399454651).jpg) und `rinder.webp` (A. C. Moraes, CC BY 2.0, File:Cattle_in_Pará.jpg), beide Wikimedia Commons. `rondonia-1984.webp`: Landsat 5 (USGS und NASA), 24.06.1984, gemeinfrei. `rondonia-2026.webp`: enthält veränderte Copernicus Sentinel-2-Daten, 28.07.2026. Beide: Ausschnitt 72 x 48 km bei Ariquemes, Farben angepasst.
- Stunde 7, `12000-loecher/`: `grubenfeld.webp` (1080 Film & TV, CC BY 3.0, Standbild aus File:Zai_in_Batodi.webm) und `hirsefeld.webp` (Vineke, CC0, File:Un_champ_de_mil.jpg, Ausschnitt), beide Wikimedia Commons. `sahel-ohne.webp`, `sahel-grube.webp`, `sahel-regen.webp`, `sahel-ernte.webp`, `versuch-glatt.webp` und `versuch-gruben.webp`: eigene Zeichnungen.
