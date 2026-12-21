# Bildnachweise und Lizenzen, Entwurf 5 „Garden“

## Fotos

Alle Fotos von Wikimedia Commons, verkleinert und als WebP gespeichert. Keine erkennbaren Personen. Unter dem Titelbild steht die Bildzeile mit Urheber, Lizenz und Quelle. Bilder unter CC BY-SA bleiben in bearbeiteter Form unter derselben Lizenz.

| Datei | Inhalt | Urheber | Lizenz | Quelle |
|---|---|---|---|---|
| `bilder/start-aletsch.webp` | Aletschgletscher mit Lärchenwald, Schweiz | JoachimKohler-HB | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.de) | [Commons](https://commons.wikimedia.org/wiki/File:Aletschgletscher,_Aletschwald_und_Wannenh%C3%B6rner_(2017).jpg) |
| `bilder/bio-*.webp` | Fotos aus Entwurf 1 (auf dieser Seite noch nicht eingebaut, für die Fachseite Biologie vorbereitet) | siehe Entwurf 4, `LIZENZEN.md` | | |

## Daten

- `bilder/streifen.svg`: eigene Darstellung aus `werkzeug/gistemp.csv`. Daten NASA GISS, GISTEMP v4 (gemeinfrei), über [datasets/global-temp](https://github.com/datasets/global-temp) (CC BY 4.0). Farbskala nach Ed Hawkins' Warming Stripes.

## Schriften (selbst gehostet)

- Vollkorn 600: The Vollkorn Project Authors, SIL OFL 1.1, `schrift/OFL-vollkorn.txt` (Dateien von fonts.gstatic.com, Teilsätze latin und latin-ext)
- Andika: SIL International, SIL OFL 1.1, `schrift/OFL-andika.txt`
- Atkinson Hyperlegible Next: Braille Institute, SIL OFL 1.1, `schrift/OFL-atkinsonhyperlegiblenext.txt`

## Symbole

- Lucide 1.2.100 (Paket `@iconify-json/lucide`), Lizenz ISC, `bilder/LICENSE-lucide.txt`. Verwendet: microscope, leaf, refresh-ccw, heart, cross, zap, dna, trees, mountain, arrow-left-right, globe, scale, droplet, thermometer, network, flag.

## Mikroskopfoto Mitose (biologie.html)

- `bilder/mitose-zwiebelwurzel.webp`: Josef Reischig, „Mitosis (261 13) Pressed; root meristem of onion (cells in prophase, metaphase, anaphase, telophase)“, Wikimedia Commons, CC BY-SA 3.0 (Archiv von Josef Reischig, gespendet von den Erben, Wikimedia Česká republika). Auf 1280 px Breite verkleinert und als WebP gespeichert, sonst unverändert. Quelle: https://commons.wikimedia.org/wiki/File:Mitosis_(261_13)_Pressed;_root_meristem_of_onion_(cells_in_prophase,_metaphase,_anaphase,_telophase).jpg
- Keine erkennbaren Personen im Bild.
- `bilder/insel-relief.webp`: eigene Berechnung (werkzeug/hoehen.py), Schummerung der erfundenen Insel aus einer Formel, kein echtes Gelände. Keine Fremdquelle.
- Farbverlauf der Inselkarte nach den Regeln von Patterson und Jenny, „The Development and Rationale of Cross-blended Hypsometric Tints“ (Cartographic Perspectives 69): stufenlose Rampe Grün, Gelb, Khaki, Braun, graues Violett, leichte Schummerung. Es sind nur Regeln übernommen, keine Daten oder Farbwerte.
- `werkzeug/lucide-art/*.svg` (book-open, grid-3x3, presentation, puzzle, pencil-line, activity, printer): Lucide, ISC-Lizenz, wie die übrigen Symbole (bilder/LICENSE-lucide.txt). Sie stehen als Art-Symbole in der Materialübersicht und sind nie der einzige Bedeutungsträger, daneben steht der Name.

Lucide-Symbole der 17 BNE-Ziele (hand-coins, wheat, heart-pulse, graduation-cap, scale, droplet, zap, briefcase, factory, arrow-up-down, building-2, recycle, thermometer, fish, trees, landmark, handshake): Lucide, ISC-Lizenz, https://lucide.dev. Keine UN-Symbole.

bilder/erde-0.webp bis erde-5.webp (Schicht hervorgehoben): eigenes Bild, mit Blender 5.3 (GPL, Ausgabe frei nutzbar) aus werkzeug/blender/erde-film.py (Modus still) gerendert. Kruste vergrößert dargestellt.
bilder/erde-film.webm, erde-film.mp4, erde-film-start.webp: eigener Film, mit Blender aus werkzeug/blender/erde-film.py gerendert (204 Bilder, 24 fps), mit ffmpeg kodiert.
bilder/filme/jahreszeiten.*, platten.*, synapse.* (WebM, MP4, Start- und Endbild als WebP): eigene Filme, mit Blender 5.3 (GPL, Ausgabe frei nutzbar) aus werkzeug/blender/jahreszeiten-film.py, platten-film.py und synapse-film.py gerendert (24 fps), mit film_post.py nachbearbeitet und mit ffmpeg kodiert. Keine fremden Texturen außer der Erdoberfläche im Jahreszeiten-Film: NASA Blue Marble (gemeinfrei, siehe unten).

Erdoberfläche: NASA Visible Earth, Blue Marble „Whole world - land and oceans 12000.jpg“ (gemeinfrei, NASA Goddard Space Flight Center, https://commons.wikimedia.org/wiki/File:Whole_world_-_land_and_oceans_12000.jpg), auf 3840 × 1920 Pixel verkleinert, nicht im Repo. Glanz und Relief der Kontinente: Maske aus Natural Earth ne_50m_land (gemeinfrei, https://www.naturalearthdata.com), eingefärbt mit werkzeug/blender/erdtextur.py. Film und Bohrbilder aus werkzeug/blender/erde-film.py (Modus film bzw. still).
- `bilder/pollen-rem.webp`: „Misc pollen.jpg“, Dartmouth College Electron Microscope Facility, gemeinfrei (Public domain). https://commons.wikimedia.org/wiki/File:Misc_pollen.jpg (verkleinert)
- `bilder/katze.webp`: „Cat November 2010-1a.jpg“, Alvesgaspar, CC BY-SA 3.0. https://commons.wikimedia.org/wiki/File:Cat_November_2010-1a.jpg (verkleinert)
- `bilder/nervenzelle-mikroskop.webp`: „Pyramidal hippocampal neuron 40x.jpg“, MethoxyRoxy, CC BY-SA 2.5. https://commons.wikimedia.org/wiki/File:Pyramidal_hippocampal_neuron_40x.jpg (übernommen aus dem Portal)

## Daten der Werkzeuge (18.12.)
- `daten/erdbeben.json` und Erdbebenkarte: U.S. Geological Survey, Earthquake Hazards Program, Feed 4.5_month, US-Public-Domain (Credit: U.S. Geological Survey). Übernommen aus daten/ im Portal.
- Küsten der Erdbebenkarte: Natural Earth, ne_110m_land, gemeinfrei.
- Plattengrenzen: Peter Bird (2003), An updated digital model of plate boundaries; Aufbereitung fraxen/tectonicplates, Open Data Commons Attribution License 1.0.
- Klimadiagramm Berlin: gerundete Beispielwerte, keine amtlichen Messwerte.

## Vorlese-Stimmen (Hörprobe)

- Piper (github.com/rhasspy/piper, MIT), Stimmen „Thorsten“ high und medium (Thorsten-Voice, CC0) und „Kerstin“ low (dataset-voice-kerstin, CC0), von huggingface.co/rhasspy/piper-voices bzw. Piper-Release v0.0.2. Die MP3-Dateien in bilder/vorlesen/ wurden mit werkzeug/vorlesen_audio.py erzeugt.

## Nacht 18./19.12.
- `qrcode.js`: QR Code Generator for JavaScript, Kazuhiko Arase, MIT-Lizenz (Kopie aus assets/js/qrcode.js im Portal). „QR Code“ ist eine Marke der DENSO WAVE INCORPORATED.
- `portal/jsQR.js`: jsQR (QR-Code-Leser), Cosmo Wolfe, Apache-Lizenz 2.0 (Kopie aus assets/js/vendor/jsQR.js im Portal). Für Rückkanal, Papierkarten und Zählbogen.
- Weltzeit-Karte (`werkzeug-weltzeit.html`): Küsten aus daten/weltkarte.json im Portal (Natural Earth, gemeinfrei).
- Übungsbild Zwiebelhaut (`werkzeug-mikroskop.html`): eigene Zeichnung im Browser, Zellmaße als typische Schätzwerte (220 bis 360 µm lang), kein Foto.
- `daten/begriffe-sprachen.js`: aus daten/begriffe-sprachen.json im Portal, ungeprüfte eigene Zusammenstellung, auf der Seite als ungeprüft gekennzeichnet.
- Impressum und Datenschutz: Text unverändert aus dem Portal übernommen.

## Startseite 19.12.: Impuls-Fotos (bilder/impuls/)

Aus dem echten Portal (assets/img/impuls/) übernommen, auf 1000 px Breite verkleinert. Angaben wie in impuls.json:

- 2026-11-09-handy.webp: Foto: Raimond Spekking, CC BY-SA 4.0, Wikimedia Commons (IPhone 3G teardown - main board-3298.jpg), Ausschnitt, verkleinert.
- 2026-11-16-impfen.webp: Foto: Tim Reckmann, CC BY 2.0, Wikimedia Commons (Spritze mit Impfstoff (50744954516).jpg), Ausschnitt, verkleinert.
- 2026-11-30-aetna-tourismus.webp: Foto: Walter Isack, CC BY-SA 3.0 AT, Wikimedia Commons (Etna Crateri Silvestri 2012.JPG), Ausschnitt, verkleinert.
- 2026-12-14-heizen.webp: Foto: Uki_71, CC0, Wikimedia Commons (Heimeier-Thermostat-1283675.jpg), Ausschnitt, verkleinert.
- 2027-01-11-natur.webp: Foto: 4028mdk09, CC BY-SA 3.0, Wikimedia Commons (Blühende Blumenwiese.JPG), Ausschnitt, verkleinert.
- 2027-01-18-berlin.webp: Foto: C.Suthorn, CC BY-SA 4.0, Wikimedia Commons (3661 Radweg Berlin.jpg), Ausschnitt, verkleinert.

Nachrichten auf der Startseite: nur Titel, Quelle und eigene Einordnung aus nachrichten.json, keine fremden Vorschaubilder.

## Präsentation Erneuerbare Energien (bilder/energie/, 19.12.)

Von Wikimedia Commons, auf 1280 px verkleinert, als WebP gespeichert.

- sonne-dach.webp: 4028mdk09, CC BY-SA 3.0, Photovoltaikanlage auf einem Dach in Neuenheim.JPG (https://commons.wikimedia.org/wiki/File:Photovoltaikanlage_auf_einem_Dach_in_Neuenheim.JPG)
- wind-land.webp: Adl252, CC0, Windpark Arnoldsweiler 2025-06-16 01.jpg (https://commons.wikimedia.org/wiki/File:Windpark_Arnoldsweiler_2025-06-16_01.jpg)
- wind-see.webp: Drahnier, CC0, Offshore-Windpark Amrumbank West.JPG (https://commons.wikimedia.org/wiki/File:Offshore-Windpark_Amrumbank_West.JPG)
- wasser-lauf.webp: Michael Burgholzer, CC BY-SA 4.0, Laufwasserkraftwerk Egglfing-Obernberg am 3.11.2024.jpg (https://commons.wikimedia.org/wiki/File:Laufwasserkraftwerk_Egglfing-Obernberg_am_3.11.2024.jpg)
- biogas.webp: DALIBRI, CC BY-SA 3.0, Biogasanlage Lauterhofen 001.JPG (https://commons.wikimedia.org/wiki/File:Biogasanlage_Lauterhofen_001.JPG)
- erdwaerme.webp: Niteshift, gemeinfrei, Geothermiekraftwerk Neustadt-Glewe.jpg (https://commons.wikimedia.org/wiki/File:Geothermiekraftwerk_Neustadt-Glewe.jpg)
- pumpspeicher-unten.webp: Carsten Pietzsch, CC0, Pumpspeicherkraftwerk Niederwartha.JPG (https://commons.wikimedia.org/wiki/File:Pumpspeicherkraftwerk_Niederwartha.JPG)
- pumpspeicher-oben.webp: Xidrep, CC BY-SA 3.0, Pumpspeicherkraftwerk Wehr - Hornbergbecken.JPG (https://commons.wikimedia.org/wiki/File:Pumpspeicherkraftwerk_Wehr_-_Hornbergbecken.JPG)
- belo-monte.webp: Fernanda Brandt, CC BY-SA 4.0, UHE Belo Monte rio Xingu.jpg (https://commons.wikimedia.org/wiki/File:UHE_Belo_Monte_rio_Xingu.jpg)
- Pumpspeicher-Schnitt und Netz-Diagramm: eigene Zeichnungen. Modellwerte wie in der Präsentation des Portals (gerundete Beispielwerte).

## Werkzeugleiste der Präsentationen (praes-werkzeuge.js/.css, spiele/, werkzeug-gruppen.html)

Übernommen aus dem Lernportal (assets/js/praesentation.js, assets/css/praesentation.css, assets/games/, interaktiv/gruppen/), eigener Code. Angepasst an die Garden-Folien und die Garden-Farben. Das Märchenriff der Lärmampel ist neu: Hintergrund und 7 Tiere in `bilder/aquarium/` sind eigene Blender-Renders (werkzeug/blender/riff.py für den Hintergrund, fische.py für die Tiere: arttreue Formen nach Lehrbuch-Seitenansichten, Muster selbst gezeichnet, keine fremden Texturen), sie ersetzen die KI-Bilder des Portals. `praes-extra.js` (Referentenansicht, Foto in die Folie) ist aus assets/js/referent.js und fotofolie.js übernommen, eigener Code.

## Digitale Übungen (uebung-*.html, portal/, uebungen/)

Inhalte, Zeichnungen und Skripte stammen aus dem Lernportal selbst (phenox95/lernportal, Quellenangaben wie dort auf jeder Seite). Übernommen ohne Änderung des Inhalts; Fotos mit Personen wurden weggelassen.
