# Entwurf 4 „Mischung“

Prototyp, **nicht Teil des produktiven Portals**. Keine bestehende Datei geändert, kein Link aus dem Portal hierher, alle Seiten tragen `noindex`. Drei Seiten: `index.html` (Start), `biologie.html` (Fachseite), `lernmodul.html` (Wettlauf der Signale).

## Was gemischt ist

| Herkunft | Übernommen |
|---|---|
| Entwurf 3 „Lernraum“ (Grundgerüst) | Archivo und Andika, Raster ohne Kästen, Fragen aus dem Unterricht, Lernmodul-Hülle mit Schrittleiste und fester Fußleiste, Lesemodus, Stunden in Unterrichtsfolge |
| Entwurf 2 „Atlas“ | Maßstabsleiste (Biologie nach Größe), echte Messdaten (GISTEMP als Streifen), „Weiße Flecken“ als „Noch ohne Stunde“ |
| Entwurf 1 „Editorial“ | Fotos von Commons mit vollständiger Bildzeile |

Neu ist die **Idee, die alles verbindet**: ein Lineal von 10⁷ m (die ganze Erde) bis 10⁻⁹ m (DNA). Oben stehen die Geografie-Themenfelder, unten die Biologie-Themenfelder, in der Mitte bei 10⁰ m stehst du. Die Biologie-Seite ist der untere Teil dieses Lineals, das Lernmodul zeigt seinen Platz darauf (1 m Nervenfaser).

Inhalte sind echt: Titel, Klassen, Zahlen und Links kommen aus `projects.json` und `themenfelder.json` (Stand 16.12.2026). Die Fragen sind Stundentitel. Die Kurztexte der Lernmodule sind für Schülerinnen und Schüler neu geschrieben, weil `projects.json` zur Lehrkraft spricht.

## Bauen

Kein Build-Prozess für die Seiten. `index.html`, `biologie.html` und `bilder/streifen.svg` werden einmal mit `python3 entwuerfe/konzept-4-mischung/werkzeug/bauen.py` aus den Portal-Daten erzeugt. `lernmodul.html` ist von Hand geschrieben. Lokal prüfen mit `python3 -m http.server` (über `file://` laden die Schriften nicht).

## Designsystem (`mischung.css`)

| Rolle | Wert | Kontrast auf Grund |
|---|---|---|
| Grund | `#F4F6F5` Laborweiß, leicht kühl | |
| Tinte | `#121618` | 16,8:1 |
| Nebentext | `#434B4E` | 8,2:1 |
| Biologie | `#1E6B3C` Blattgrün | 6,0:1 |
| Geografie | `#1C5A7D` Gewässerblau | 6,9:1 |
| Textmarker | `#FFE14A`, nur als Fläche hinter Tinte | 14:1 |

- **Warum kein Creme mehr:** Alle drei Entwürfe nutzten warmes Papier (`#F4F2EC`, `#F3F0E8`) mit Terrakotta. Der Skill *Frontend Design* nennt genau diese Kombination als häufigsten Erkennungswert generierter Seiten, *Impeccable* meldet sie als `cream-palette`. Der neue Grund ist kühl, Geografie ist Gewässerblau wie im Atlas.
- **Textmarker-Gelb** zeigt immer, „was du gerade in der Hand hast“: Fokus, aktiver Schritt, eigene Vermutung, aktive Stufe, „du“ auf dem Lineal. Nie als Textfarbe, nie allein als Bedeutung.
- Fachmarke: 6 px Streifen links in Fachfarbe, immer mit dem Fachwort.
- Keine Rundungen, keine Schatten, keine Verläufe, keine Icons, keine Großbuchstaben-Etiketten, keine Mittelpunkt-Ketten, keine Pfeile an Links.
- Lesemodus: Größe (3), Zeilenabstand (2), Schrift (Standard, nur Andika, Atkinson), Darstellung (hell, hoher Kontrast, dunkel), Bewegung (normal, ohne).
- Ältere Boards: kein `color-mix()`, kein `:has()`, keine Container-Queries, kein `inset`, keine Einzel-Transforms (`translate:`/`scale:`), `clamp()` mit Ersatzwert, Präfixe für `transform`.

## Werkzeuge aus dem Artikel: was eingesetzt wurde

Alle Werkzeuge sind kostenlos, ohne Anmeldung, MIT oder Apache 2.0, und liefen im Container (Node 22, Chrome).

| Werkzeug | Eingesetzt | Wie |
|---|---|---|
| **Frontend Design** (Anthropic) | ja | Zweistufiger Plan: erst Farben, Schrift, Raster und Grundsätze, dann Prüfung gegen die Liste typischer KI-Muster. Ergebnis: Creme und Terrakotta raus, eine Idee statt vieler Effekte, keine Etiketten über Überschriften. |
| **Hallmark** (Together AI) | ja | `theme.mjs deal` bot drei fertige Themen an (Sport, Manifesto, Loom). Keines passte zur Schule, darum der Weg „custom“ nach `direction.md`: eigene Idee (das Lineal), Floor-Regeln, Stempel in `mischung.css`, Linter `sloplint.mjs` statisch und mit `--render` (Puppeteer). Nicht gemacht: der Review in frischem Kontext (bräuchte einen Unteragenten). |
| **genjutsu** (`cast`) | ja | Bewegung nur im Lernmodul, nach der Interaktionsthese unten. Ohne Bibliothek (CSS und `requestAnimationFrame`). Die Vorschau „the room“ wurde nicht genutzt; die These ist darum **nicht von dir bestätigt**. |
| **Impeccable** | ja, als Prüfer | `npx impeccable detect` vorher und nachher. |
| **unslop-anything** | ja, als Prüfer | Statischer Detektor `detect.js` und Bewertung nach seinem Raster (24 Punkte), aus Code und Screenshots. |
| UI UX Pro Max, Taste, Superdesign | nein | Kataloge fertiger Stile; widerspricht dem Ziel „weniger Vorlage“ (siehe KI-Look-Prüfung). Superdesign braucht ein Konto. |

### genjutsu: Interaktionsthese (nicht bestätigt)

> Beim Start kriecht das obere Signal gleichmäßig über die ganze Faser (6 s Zeitlupe), das untere springt in 8 sichtbaren Bögen von Schnürring zu Schnürring (je 140 ms, ease-in-out, 34 Einheiten Bogenhöhe). Jeder erreichte Schnürring bleibt als gelber Punkt stehen, der erreichte Muskel wird gelb. Beschädigte Abschnitte kriechen wie die Faser ohne Hülle. Nach „Weiter“ blendet der neue Auftrag in 180 ms ein (opacity und 6 px), der Fortschrittsbalken wächst mit `transform: scaleX`.
>
> Erlaubte Muster: Textmarker-Gelb als Spur, Zeitlupe. Sonst bewegt sich nichts im Portal.

Prüfung nach `cast` Schritt 7: Ohne Bewegung (Lesemodus oder Systemeinstellung) springt alles sofort in den Endstand mit Spur und Zeiten (`lernmodul.html`, `ruhig`). Keine Layout-Eigenschaften animiert (nur SVG-Koordinaten per Skript, CSS nur `transform` und `opacity`). Fokus überall sichtbar. Getestet: Wettlauf läuft, Rückmeldung stimmt, Zeit bei 2 beschädigten Abschnitten 0,26 s.

## Prüfer: vorher (Entwurf 3) und nachher (Entwurf 4)

Gleiche Seitentypen: Start, Fachseite Biologie, Lernmodul.

| Prüfer | Entwurf 3 | Entwurf 4 |
|---|---|---|
| Hallmark `sloplint`, statisch | 44 FAIL, 2 REFLEX, 10 WARN | 1 FAIL, 0 WARN (7 begründet zurückgewiesen) |
| Hallmark `sloplint --render` (320 bis 1920 px) | 56 FAIL, 16 REFLEX, 17 WARN | 7 FAIL, 8 REFLEX, 6 WARN |
| Impeccable `detect` | 8 Funde: Creme-Grund (3), zu enger Zeilenabstand (3), flache Schriftgrößen, enger Rand | 5 Funde: enger Rand (4× Lücke im Lineal am Handy, 1× Modell) |
| unslop-anything `detect` (statisch) | 0 | 0 |
| unslop-anything Bewertung (24) | 17 „Outpatient“ | 20 „Outpatient“, knapp unter „Discharged“ |

**Bewusst stehen gelassen:**
- Hallmark 19 (Gedankenstrich): Die RLP-Titel stehen wörtlich da, zum Beispiel „Lebensräume und ihre Bewohner – vielfältige Wechselwirkungen“. Fachlichkeit vor Linter.
- Hallmark 58 (Wörter je Bildschirm): Ein Lernportal listet Stunden. Gekürzt wird über aufklappbare Listen.
- Hallmark 44d, 79 und 49b: Lernmodul ist eine Arbeitsfläche über die ganze Breite; unter dem Kopf beginnt sofort das Lineal; Fragen dürfen am Handy umbrechen.
- Die Render-Läufe liefen über `file://`, darum meldet Hallmark Ersatzschriften. Die Screenshots im PR sind über einen Server gemacht.

**unslop-Bewertung im Einzelnen** (aus Code und Screenshots, `~` = geschätzt):

| Dimension | Entwurf 3 | Entwurf 4 | Grund |
|---|---|---|---|
| Aufgabenweg | 3 | 3 | Lineal führt direkt zum Themenfeld. Geografie-Ziele führen noch ins alte Portal. |
| Wahrheit | 3 | 4 | Zahlen werden aus `projects.json` gerechnet (Entwurf 3: „58 Materialien“, real 72). Fragen sind echte Stundentitel, Klimadaten echt. |
| Web-Verhalten | ~3 | ~3 | Echte Links und Knöpfe, Zurück funktioniert. |
| Zustände | ~3 | ~3 | Zeitanzeige mit „noch nicht gestartet“, „läuft“, Ergebnis. Offline nicht geprüft. |
| Zugang | ~3 | ~3 | Kontraste gerechnet, Fokus mit Textmarker, Lesemodus. Modell am Handy klein. |
| Eigenständigkeit | 2 | 4 | Entwurf 3 lag im typischen KI-Cluster (Creme, Haarlinien, Terrakotta). Das Lineal gibt es so nur hier. |

## Offene Punkte

- Geografie-Seite fehlt in der Mischung (nur Lineal-Links ins echte Portal).
- Modell im Lernmodul ist am Handy klein (SVG wird nur gestaucht).
- Die Größenangaben auf dem Lineal sind gerundete Größenordnungen (zum Beispiel „Berlin bis Lagos: etwa 5000 km“). Bitte fachlich gegenlesen.
- Schriftlizenzen und Fotos sind übernommen und geprüft, die Lizenz der Portal-Fachbilder `assets/img/fach/` fehlt weiter, darum nicht verwendet.
