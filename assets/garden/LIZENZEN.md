# Lizenzen in assets/garden/

- Code und Gestaltung: Portal-Fassung von Entwurf 5 „Garden“ (Branch `entwurf/konzept-5-garden`), eigene Arbeit für dieses Portal.
- Schriften: Vollkorn 600 (The Vollkorn Project Authors) und Atkinson Hyperlegible Next (Braille Institute), beide SIL Open Font License 1.1, Lizenztexte in `schrift/`. Andika kommt aus `assets/fonts/`.
- `bilder/aquarium/`: eigene Bilder, mit Blender (GPL, Ausgabe frei nutzbar) aus `entwuerfe/konzept-5-garden/werkzeug/blender/riff.py` und `fische.py` gerendert.

## Werkzeuge (`werkzeuge/`, ab 21.12.2026)

- Seiten, `werkzeuge.js` und `werkzeuge-mehr.js`: eigene Arbeit, übernommen aus Entwurf 5 mit `tools/garden-uebernehmen.py`. Alle Bilder sind im Browser gezeichnet (SVG), keine Fotos, keine Personen.
- Erdbebenkarte: Daten aus `daten/erdbeben.json` (U.S. Geological Survey, Earthquake Hazards Program, US-Public-Domain). Küsten: Natural Earth, ne_110m_land, gemeinfrei. Plattengrenzen: Peter Bird (2003), An updated digital model of plate boundaries, Aufbereitung fraxen/tectonicplates, Open Data Commons Attribution License 1.0.
- Weltzeit-Uhr: Küsten aus Natural Earth (gemeinfrei), wie `daten/weltkarte.json`.
- Klimadiagramm Berlin: gerundete Beispielwerte, keine amtlichen Messwerte.
- Mikroskop: Übungsbild Zwiebelhaut als eigene Zeichnung, Zellmaße als typische Schätzwerte (220 bis 360 µm lang).

### Etappe 2 (21.12.2026)

- 21 weitere Werkzeuge (Sensor, Kamera, Ablauf, Modelle, Daten): Inhalt und Skripte der Laborseiten aus `labor/` unverändert im Garden-Rahmen, Haut `labor-haut.css` (eigene Arbeit). Daten, Bilder und Lizenzen wie im jeweiligen Labor-Werkzeug (`daten/`, Nachweise dort). QR-Leser jsQR (Cosmo Wolfe, Apache 2.0) aus `assets/js/vendor/`. Die Simulation „Natural Selection“ wird von PhET (University of Colorado Boulder, CC BY 4.0) eingebettet, wie im Labor.
- `daten/stunden-begriffe.js` (Karteikasten): Begriffe aus den Präsentationen mit `"geprueft": true`, Stand 21.12.2026. Neue Begriffe kommen erst mit einem neuen Lauf von `tools/garden-uebernehmen.py` dazu.
