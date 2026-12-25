# Präsentationen

## Präsentationen: Grundaufbau und Werkzeuge

Jede Präsentation (HTML) hat denselben Grundaufbau und bekommt dieselben Werkzeuge aus **einer** Datei (`assets/js/praesentation.js` mit `assets/css/praesentation.css`). Eine Änderung dort gilt für alle Präsentationen. 

**Neue Präsentationen entstehen im Garden-Stil:** Startpunkt ist `vorlage/quelle/praesentation.py` (Anleitung am Anfang der Datei, Ergebnis `vorlage/praesentation/`), Regeln im Abschnitt „Präsentationen im Garden-Stil“. Die Abschnitte bis dort beschreiben die ältere Technik (`.slide`, `praesentation.js`). Seit 25.12.2026 nutzt sie keine Präsentation des Portals mehr.

**Einheitliches Design:** `assets/css/praesentation-design.css` enthält das gemeinsame Aussehen aller Präsentationen. Gestaltung nach dem Skill „unslop“ von Damir Sokolovsky (heydamir, CC BY 4.0, https://github.com/heydamir/unslop), Vorbild sind die Präsentationen der Reihe Zelle (Biologie Klasse 7). Schrift Andika (lokal in `assets/fonts/`, SIL Open Font License), Farben als Variablen: `--g` (Fachfarbe), `--dk` (Dunkel-Farbe des Fachs, Grund dunkler Folien), `--ad` (helles Akzent, nur auf dunklem Grund), `--tint` (zarte Fläche), `--paper` (Foliengrund), `--ink`, `--ink2`, `--ink3` (Text in drei Stufen), `--line` (feine Linien), `--ok`/`--bad` (Rückmeldung). Ältere Namen bleiben nutzbar: `--mint` (= zarte Fläche), `--grey` (= `--ink3`), `--y`, `--b`, `--o`, `--p`. `--y` ist ein heller Hervorhebungston in der Farbe des Themenfelds (in der Reihe Zelle die Fachfarbe), auf dunklen Folien immer `--ad`. Die Fachfarbe je Fach kommt über `data-subject` am `<body>` (Biologie Grün, Geografie Rostrot), die Tonlage je Themenfeld aus `themenfarben.css`. Bausteine: Überschrift mit kurzem Balken in Fachfarbe, Randangabe `.badge`, Aufgabenzeilen mit Niveau-Marke (`.task`, `.snr`, `.lvl`), Hilfekästen (`.shilfe`), Rahmen (`.frame`), Karten (`.chip`), Merksatz (`.merk`), Schaltflächen (`.b`, `.b.sec`), Rückmeldung (`.fb.good`, `.fb.warn`), Phasenschilder (`.phase`), Vorlese-Knopf (`.vorl`). Klassen, die nur eine Präsentation braucht, stehen in deren eigenem `<style>`-Block, nicht in der gemeinsamen Datei (viele Namen wie `.dg`, `.bank`, `.tc` nutzt auch `stunde.css`). **Farbe je Themenfeld:** Jedes Themenfeld hat eine eigene, ruhige Tonlage (gleiche Sättigung und Helligkeit je Fach, nur der Farbton wechselt; Weiß auf der Hauptfarbe mindestens 5,6:1). Sie gilt überall: Symbole und Karten der Themenfelder, Themenfeld-Seite, Begriffe-Seite, Materialseiten (auch im Dunkelmodus) und Präsentationen. Die Farben stehen in **einer** Datei, `assets/css/themenfarben.css`, erzeugt von `python3 tools/themenfarben.py` (Farbtöne je Themenfeld oben im Skript ändern, Datei neu erzeugen). Die Zuordnung kommt aus dem Ordnernamen (`<fach>/klasse-N/<themenfeld-slug>/`): `prefs.js` setzt `data-tf` am `<body>`. Eigene Farben in einer Präsentation nur über `var(--g)`, `var(--dk)`, `var(--mint)` und `var(--fach-rgb)` setzen, feste Töne bleiben sonst beim Themenfeld-Wechsel stehen. Neue Präsentationen nutzen diese Klassen, eigene Farben und Schriften entfallen. Die Portal-Kopfleiste ist in Präsentationen ausgeblendet, damit die Folie die ganze Fläche bekommt. Der Weg zurück steht als Knopf „Zurück“ im Werkzeugrand: zur Materialseite der Stunde, wenn die Präsentation dort unter `dateien` steht, zur Themenfeld-Seite, wenn sie selbst ein Eintrag ist, sonst zur Portal-Startseite (`assets/js/rueckweg.js`). Ist die Präsentation selbst ein Eintrag mit `reihe` und `folge` (z. B. Zelle Nr. 1, 4–8), stehen vorige und nächste Stunde unten in „Weitere Werkzeuge“ und am Ende der Leseansicht (`LPReihe` in `rueckweg.js`, gleiche Regeln wie die Leiste der Materialseiten). Daneben der Vollbild-Knopf (Taste F).

### Gestaltung (verbindlich für alle Präsentationen)

- **Schrift:** Andika, Gewichte 400 und 500, nie höher. Fett nur mit `<b>` im Fließtext und beim Operator, nie in Titeln, Knöpfen, Kästen, Schildern.
- **Farbe:** nur Fachfarbe (Tonlage des Themenfelds), Papier und Text. Keine Verläufe, keine Schatten (auch kein Textschatten), kein Leuchten. Farbe nie als einziger Bedeutungsträger.
- **Dunkle Folien** (`.slide.dark`): Grund `--dk`, nie Schwarz oder Grau. Man sieht jederzeit, in welchem Fach man ist. Helles Akzent `--ad` nur auf dunklem Grund, auf hellem Grund immer `--g`.
- **Phasenschilder** (`.phase` mit `data-ph`): Farbe je Phase (`dn`, `im`, `er`, `si`, `re`) nur als zarte Tönung mit feinem Rand und dunkler Schrift.
- **Titel:** kein Doppelpunkt am Ende, keine Dauer im Titel. Die Dauer steht klein im `.badge` („4 Min. · allein“), dort startet sie auch den Timer.
- **Zeichen:** keine Emoji und keine Zeichen wie ✓ ✗ ◉ ✎ → ■ in Titeln, Knöpfen und Rückmeldungen des Skripts. Linien-Icons als SVG. Wechselt ein Skript den Knopftext, sitzt das Icon per CSS (`::before`), wie beim Vorlese-Knopf `.vorl`. Rückmeldungen ohne Ausrufezeichen („Alles richtig“). Erlaubt bleiben die Niveau-Marken ●○○ / ●●○ / ●●●, Pfeile im Fließtext und Lehrkrafthinweise in `data-notes`.
- **Maße:** Abstände im 4-px-Raster, Rahmen 1,5 bis 2 px, Bedienelemente mindestens 44 px, Bewegung nur über `transform` und `opacity`.
- **Keine externen Ressourcen:** keine CDNs, keine Webfonts von Dritten.
- **Wirkungskreis:** `praesentation-design.css` laden nicht nur die Ordner `praesentation/`, sondern auch ältere Stunden-Seiten (z. B. `biologie/klasse-7/zelle/kennzeichen-des-lebendigen/`, `biologie/klasse-9/gesundheit/impfen/`, `geografie/klasse-9/klimawandel/escape-climate-change/`). Vor einer Änderung alle betroffenen Seiten prüfen: `grep -rl praesentation-design.css --include=*.html .`
- **Variablen:** Feste Werte stehen auf `:root`, damit eigene `:root`-Variablen einer Seite gewinnen. Was von der Fachfarbe abhängt (`--tint`, `--mint`, `--y`, `--o`, `--b`, `--p`), wird am `body` berechnet. Eigene Kürzel deshalb am `body` setzen (`body{--akzent:var(--g)}`), nicht auf `:root`, sonst greift die Farbe des Themenfelds nicht.
- **`stunde.css` und `stunde.js`** folgen denselben Regeln: Gewicht 500, keine Schatten, Rahmen 2 px, Haken als Linienzeichen, Rückmeldungen ohne Haken und Ausrufezeichen („Alles richtig“). Niveau-Schilder `.niv`: n1 zarte Fläche, n2 Fachfarbe, n3 Dunkel-Farbe.

**Grundaufbau:** `#buehne` (füllt das Fenster) enthält `#stage` (feste Größe 1280 × 720, wird per Skript skaliert) mit den Folien als `<section class="slide">`. Die sichtbare Folie hat `display` ungleich `none`. Optional steht an einer Folie `data-min="5"`, das schlägt dem Timer 5 Minuten vor.

**Überschriften:** Jeder Folientitel bleibt im Quelltext eine `<h1>`. `praesentation.js` lässt nur die erste `h1` der Präsentation als Hauptüberschrift stehen und markiert alle weiteren per `role="heading"` und `aria-level="2"` als Ebene 2. Aussehen und CSS ändern sich nicht, eigene Anpassungen in der einzelnen Präsentation sind nicht nötig.

**Blätterpfeile:** Große runde Pfeile in den unteren Ecken (`.pfeil`, 84 px, Zurück in der Dunkel-Farbe, Weiter in der Fachfarbe) stehen in `praesentation-design.css`. Das Markup steht in der Vorlage. **Ein- und Ausblenden der Folien nur über `display`** (Klasse `.on`), nicht über `opacity` oder `visibility`, sonst erkennen Stift und Timer die aktuelle Folie nicht.

**Einbinden** (Pfade je nach Tiefe anpassen, `defer` ist Pflicht): im `<head>` `praesentation-design.css` und `praesentation.css`, am Ende des `<body>` `praesentation.js`. Am `<body>` steht `class="lp-pres"`.

```html
<link rel="stylesheet" href="../../../../assets/css/praesentation-design.css">
<link rel="stylesheet" href="../../../../assets/css/praesentation.css">
<script src="../../../../assets/js/praesentation.js" defer></script>
```

Am rechten Bildrand stehen Zurück (zur Materialseite der Stunde bzw. zur Themenfeld-Seite, sonst zur Portal-Startseite), Vollbild und die drei Werkzeuge. Kann der Browser kein Vollbild (Brave und einige Browser auf dem iPad), erscheint ein Hinweis mit dem Weg über den Home-Bildschirm (Teilen, Zum Home-Bildschirm) oder in Safari über „aA“ und „Symbolleiste ausblenden“. Jeder öffnet ein Fenster, das sich am Kopf frei verschieben lässt und mit × schließt. **Die Größe ist über den Griff unten rechts frei verstellbar** (Doppelklick auf den Griff setzt die Standardgröße zurück, die Größe bleibt im Browser gemerkt). Ampel, Schrift und Timer-Ziffern wachsen mit der Fensterbreite mit. Das Fenster bleibt immer vollständig im Bild, zu langer Inhalt scrollt im Fenster.

| Werkzeug | Taste | Funktion |
|---|---|---|
| Stift | P | Schreiben mit Maus, Finger oder Stift in 5 Farben und 3 Stärken, Radierer, Strich zurück, Folie leeren. Striche gehören zur Folie und bleiben beim Blättern erhalten. Solange der Stift an ist, lässt sich die Folie nicht bedienen (Esc oder P schaltet ihn aus, die Striche bleiben sichtbar) |
| Timer | T | Countdown mit 1, 3, 5, 10, 15 Min., ±1 Min., +30 s, Start/Pause/Zurücksetzen und Signalton (dreimal ein aufsteigender Glocken-Dreiklang, gut 4 Sekunden; Start, Zurücksetzen oder Antippen der Zeitanzeige bricht ihn ab). Hat die Folie `data-min`, gibt es den Knopf „Dauer dieser Folie“. Die Restzeit steht auch am Knopf, wenn das Fenster zu ist. **Die Minutenangabe auf der Folie ist antippbar:** Ein Badge oder Meta-Chip, dessen Text mit „N Min.“ beginnt (zum Beispiel `<span class="badge">5 Min. · allein</span>`), startet beim Antippen den Timer mit N Minuten und zählt selbst herunter (`▮▮ 04:37 · allein`). Nochmal antippen: Pause und Weiter. Bei Ablauf wird das Badge rot und blinkt, dazu der Signalton. Das gilt automatisch in jeder Präsentation mit `praesentation.js`, auch für `data-minuten` an anderen Elementen. Eigene Timer-Knöpfe mit `data-timer` (Impfen) bleiben unberührt |
| Lärmampel | L | Ampel (Ruhig, Etwas laut, Zu laut) mit Pegelbalken und Ruhe-Sternen (siehe unten). Erst nach Klick auf „Start“ fragt der Browser nach dem Mikrofon. „Kalibrieren“ misst 3 Sekunden und setzt die jetzige Lautstärke als ruhig. Der Regler stellt die Empfindlichkeit ein. Fenster schließen beendet die Messung und gibt das Mikrofon frei. **Töne** (Schalter „Ton: an/aus“): sanfter fallender Zweiklang, wenn die Ampel auf Rot springt (höchstens alle 8 Sekunden), kurzes Ding bei jedem Stern, Dreiklang beim Ziel. Während eines Tons wird die Ampel nicht neu bewertet, damit der Lautsprecher die Messung nicht auslöst. **Ansicht „Ampel“ oder „Aquarium“** (oben im Fenster, wird im Browser gemerkt): Im Aquarium ist jeder Ruhe-Stern ein Fisch. Im Riff „Echt“ schwimmen 10 Fischarten aus Fotos, in den Vektor-Riffen 6 gezeichnete (Clownfisch, Paletten-Doktorfisch, Falterfisch, Kugelfisch, Kaiserfisch, Fahnenbarsch; beim Darüberfahren erscheint der Name). Grün: die Fische schwimmen. Gelb: sie bleiben fast stehen. Rot: sie verstecken sich hinter dem Riff oder schwimmen aus dem Bild, die Zahl bleibt als Text stehen („3 von 8 Tieren“). Drei Riffe zur Wahl: „Echt“ (Standard: Riff und Fische aus freien Fotos, `assets/garden/bilder/aquarium/`, gezeichnet auf einer `canvas`-Fläche in `praes-werkzeuge.js`, Objekt `FISCHE`; Herstellung `tools/aquarium-fische/README.md`; die Fotos laden erst, wenn das Aquarium offen ist; fehlt eine Datei, erscheint eine Vektorzeichnung; Fotonachweis im Fenster unter „Fische und Fotos“), „Gezeichnet“ (flach, sanfter Verlauf) und „Aquarell“ (SVG-Filter für Papierkorn und unruhige Farbränder); die Wahl wird gemerkt. Beide sind Inline-SVG in `praesentation.js` (Objekt `RIFFE`, keine Bilddatei, keine Fremdquelle), die Farben des gezeichneten Riffs stehen im Block `.lp-pr-aqua` in `praesentation.css`. Der Hintergrund liegt als eigene ruhende SVG-Ebene unter den Fischen Die Zahl der Fische folgt der Einstellung „Sterne bis Spiel“. Bei `prefers-reduced-motion` schwimmen die Fische nicht. **Größe:** Der Griff unten rechts zieht das Fenster beliebig groß (das Aquarium wächst mit, Doppelklick auf den Griff = Standardgröße). „Vollbild“ lässt das Fenster die ganze Bühne füllen: links das Aquarium, rechts die Bedienung. „Verkleinern“ oder Esc geht zurück (die Präsentation selbst bleibt im Vollbild) |
| Folie ausblenden | . (Punkt) | Schwarzer Bildschirm über der Folie, Antippen, Punkt-Taste, Esc oder ein Folienwechsel zeigt sie wieder. Der Knopf bleibt auch bei eingeklapptem Dock sichtbar. |
| Dock ein-/ausklappen | – | Der kleine Pfeil oben im Dock klappt die Leiste ein. Dann bleiben nur Pfeil und „Folie ausblenden“ stehen. Der Zustand bleibt im Browser gemerkt. |
| Datum | – | Kleines Tagesdatum („Mittwoch, 25. November 2026“) unten links auf jeder Folie, neben dem Zurück-Pfeil. Es kommt aus der Uhr des Geräts und wechselt um Mitternacht mit. Ein- und ausblenden unter „Weitere Werkzeuge“ („Datum anzeigen“), die Wahl bleibt im Browser. In Leseansicht und Druck ist es ausgeblendet. |
| Weitere Werkzeuge | W | Öffnet die Auswahl für Blende, Wer ist dran?, Gruppen losen, Stoppuhr, Notizzettel, Link und QR-Code (Q) und Leseansicht (alles nur im Browser, nichts wird gesendet). |
| Blende | B | Unscharfe, transparent graue Abdeckung über der Folie (Milchglas: Formen sind zu ahnen, Text ist nicht lesbar). Sie startet vollflächig und wird an jeder Kante und Ecke kleiner gezogen (Griffe in Gelb); Ziehen in der Fläche verschiebt sie. „× Blende weg“ entfernt sie, beim Folienwechsel verschwindet sie von selbst. Sie liegt in der Bühne und skaliert mit der Folie. |
| Mini-Timer | – | Läuft der Timer und ist sein Fenster zu, schwebt eine Zeitanzeige über der Folie (frei verschiebbar, Position bleibt im Browser gemerkt). Tippen pausiert und setzt fort, × setzt zurück, bei Ablauf blinkt sie rot mit „Zeit!“. |
| Wer ist dran? | Z | Losnummer ohne Namen: Nummern 1 bis N (N einstellbar), optional „Jede Nummer nur einmal“ mit Liste der schon Gezogenen und „Neu beginnen“. |
| Gruppen losen | G | Die Seite `interaktiv/gruppen/` (Sitzplan mit Nummern) als Fenster. Beim Einbetten (`?eingebettet=1`) ist die Kopfzeile ausgeblendet, die drei Schritte (Sitzplan, Einteilen, Ergebnis) liegen auf Reitern und passen sich der Fenstergröße an, sodass nicht gescrollt werden muss. |
| Stoppuhr | S | Zählt vorwärts (Zehntelsekunden), Start/Stopp/Weiter, Runde (die letzten 5 stehen im Fenster), Zurücksetzen. |
| Notizzettel | – | Freies Textfeld je Präsentation, gespeichert nur im Browser (`localStorage`), „Leeren“. Keine Namen eintragen. |

### Bewegung (verbindlich für alle Präsentationen, Muster: Allergie-Stunde)

Vorbild ist `biologie/klasse-9/gesundheit/allergie/praesentation/`. Bewegung hat dort immer eine didaktische Aufgabe: Der Impuls läuft wie ein kurzer Film ab und lenkt den Blick in der richtigen Reihenfolge, die Sicherung entsteht Schritt für Schritt aus den Antworten der Klasse. Bewegung ist nie Schmuck. Jede neue Präsentation nutzt diese drei Bausteine, bestehende sind nachgerüstet.

| Phase | Baustein | Wirkung |
|---|---|---|
| Impuls | `<section class="slide" data-film data-folge>` und `impulsfilm.js` | Beim Zeigen erscheinen die Inhalte nacheinander: erst Bild oder Szene, dann Texte, Zahlen, Aussagen (je 0,7 s, versetzt, insgesamt höchstens etwa 4 s). Teile sind die Kinder unter Phasenschild, Titel und Minutenangabe; steht dort nur ein Rahmen ohne eigenes `data-`Attribut (z. B. `.split`, `.grid2`), zählen dessen Kinder. Eigene Reihenfolge mit `data-teil="1"`, `"2"` …. Zurückblättern und wieder vor spielt den Film erneut ab. Für eine eigene Szene wie die Pollenwiese: `<div data-film>` mit eigenem CSS an `.spielt` (Tabelle „Stunden-Bausteine“, Impulsfilm) |
| Impuls | `<span data-zaehler …>` und `class="lp-wachsen"` | Zahlen zählen hoch, Balken ziehen sich von links auf (Verzögerung über `--lp-d`, Standard 1,2 s) |
| Sicherung | `data-aufbau` mit `[data-s="1"]`, `[data-s="2"]` …, am besten mit `data-tippen` | Pfeil vor deckt den nächsten Schritt auf (weich eingeblendet), erst nach dem letzten wird geblättert. `data-aufbau` darf auch direkt an der `<section>` stehen, dann bleibt das Layout der Folie unverändert. Braucht `stunde.js` und `stunde.css` |
| Sicherung | `data-bewegung="rein"`, `"puls"`, `"wachsen"` oder `"auf"` an einem Schritt oder an einem Teil darin (z. B. SVG-Gruppe), Verzögerung über `--lp-d` | rein: fliegt herein (Allergen kommt an) · puls: leuchtet zweimal auf (etwas wird aktiv) · wachsen: Pfeil oder Balken zieht sich auf · auf: geht aus der Mitte auf |

Regeln:

- **Phasenlogik bleibt:** Do Now steht ruhig (kein Film, die Klasse arbeitet sofort). Die Fragenentwicklung läuft über das Fragenfeld, die Leitfrage erscheint nie vorab, auch nicht als später eingeblendeter Teil eines Impulses. Erarbeitung und Reflexion bekommen keine Auftritte.
- **Endbild zuerst bauen:** Ohne Bewegung (Leseansicht, Druck, `prefers-reduced-motion`) steht das fertige Bild. Bewegung entsteht nur über die Klasse `spielt` bzw. `an` und nur über `opacity` und Transform-Eigenschaften (`translate`, `scale`), damit vorhandene `transform`-Angaben, auch in SVG, nicht überschrieben werden.
- **Bewegung reduzieren:** Bei `prefers-reduced-motion` startet kein Film, alle Auftritte und Schritt-Bewegungen entfallen, der schrittweise Aufbau selbst bleibt (er ist Unterrichtslogik, keine Animation).
- **Ruhig:** keine Dauerschleifen außer in einer kurzen Impulsszene, kein Blinken, keine Bewegung während die Klasse liest oder schreibt.
- Code: `assets/js/impulsfilm.js` (Folge, Zähler), Block „Bewegung“ am Ende von `praesentation-design.css` (Auftritt, Wachsen) und am Ende von `stunde.css` (`data-bewegung`).
- **Klassen, die ein Skript setzt, dürfen keine Layout-Regel auslösen.** `impulsfilm.js` gibt jedem Teil die Klasse `lp-auftritt`, die nur eine Animation trägt. Bis 07.12.2026 hieß sie `lp-teil` und traf damit die Checklisten-Regel `.lp-teil` aus `material.css` (Flex, 70ch, Mindesthöhe): Karten standen nebeneinander, Wörter brachen mitten im Wort. Vor einem neuen Klassennamen im Repo suchen, ob es ihn schon gibt. Nach Änderungen an Bewegung oder gemeinsamen CSS-Dateien `tools/umbruch-pruefen.js` laufen lassen (Wortbrüche und Teile außerhalb der Folie, alle Folien).

### Link und QR-Code (Teilen)

Der Knopf mit dem Quadrate-Symbol (Taste **Q**) im Werkzeugrand öffnet ein Fenster mit QR-Code und Adresse. „Nachlesen“ führt zur Leseansicht dieser Präsentation, „Stundenseite“ (nur wenn es sie gibt) zur Seite darüber. Das Fenster startet groß, damit der Code am Board lesbar ist (Schalter „Groß zeigen“). Dazu „Link kopieren“ und, wo das Gerät es kann, „Per App teilen“. Auf Materialseiten steht derselbe Knopf in der Kopfleiste. Code: `assets/js/teilen.js` und `assets/css/teilen.css`, beide werden erst beim ersten Öffnen nachgeladen, der QR-Code kommt lokal aus `assets/js/qrcode.js`. Es wird nichts an Dritte gesendet. Der Code ist immer schwarz auf weiß, auch im Dunkelmodus. Beim Öffnen der Seite als Datei (`file://`) gibt es keinen Code, nur einen Hinweis.

### Leseansicht (Nachlesen auf dem Handy und zu Hause)

Jede Präsentation lässt sich ohne Zutun als **Leseansicht** öffnen: alle Folien stehen untereinander, die Werkzeuge (Stift, Timer, Lärmampel, Blätterpfeile) sind ausgeblendet, oben steht die Portal-Kopfleiste mit „Zurück“, dem Knopf „Folien“ und dem Lesemodus „Aa“. Gedacht ist sie für Schülerinnen und Schüler, die gefehlt haben oder wiederholen wollen. Sie kommt aus `praesentation.js` und `praesentation.css` und gilt für alle Präsentationen, eine einzelne Präsentation braucht dafür nichts.

| Start | Wirkung |
|---|---|
| Handy im Hochformat (Fenster höchstens 700 px breit) | Leseansicht öffnet von selbst |
| Buch-Knopf im Werkzeugrand | wechselt zur Leseansicht, an der Stelle der aktuellen Folie |
| Knopf „Folien“ in der Kopfleiste | zurück zur Präsentation |
| Adresse mit `?ansicht=lesen` | Leseansicht auf jedem Gerät, zum Beispiel als Link „Zum Nachlesen“ |
| Adresse mit `?ansicht=folien` | Präsentation auch auf dem Handy |

- **Schmale Fenster (unter 820 px):** eine Spalte. Mehrspaltige Bereiche laufen untereinander, die Minutenangabe rückt unter den Titel. Die Schriftgröße folgt dem Lesemodus (Normal, Groß, Sehr groß). Der Zeilenabstand des Lesemodus wirkt hier nicht. Was nicht umbrechen kann (beschriftete Abbildungen, feste Raster), wird als Ganzes verkleinert, breite Tabellen scrollen im eigenen Rahmen.
- **Breite Fenster:** jede Folie in Originalform, nur untereinander statt zum Blättern.
- Die Folien behalten ihre Farben, auch im Dunkelmodus des Geräts. Nur der Seitengrund und die Kopfleiste folgen dem Portal.
- Aufgaben zum Antippen und Ausfüllen bleiben bedienbar. Pfeiltasten und Leertaste scrollen, die Tastenkürzel der Präsentation ruhen. Minutenangaben starten keinen Timer, das Fragenfeld zeigt nur die Impulsfragen.
- Es wird nichts gespeichert. Beim Wechsel der Ansicht bleiben Eingaben erhalten, beim Neuladen nicht.
- **Beim Bauen beachten:** Die Leseansicht vermisst jede Folie einmal und baut sie um. Am besten gelingt das mit den Klassen des Designs (`.split`, `.grid2` bis `.grid4`, `.row`, `.task`, `.shilfe`). Frei mit `position:absolute` und festen Pixelmaßen gesetzte Folien werden lesbar, aber weniger schön. Neue Präsentationen deshalb einmal im schmalen Fenster mit `?ansicht=lesen` ansehen.
- Von Hand steuern: `window.Praesentation.lesen(true)` und `window.Praesentation.lesen(false)`.

### Fragenfeld (Fragenentwicklung)

Standardbaustein für den Einstieg nach Impuls (Abschnitt „Impuls und Fragenentwicklung“ der Planungsvorgaben): Die Klasse nennt Fragen, die Lehrkraft tippt sie ein, die Klasse priorisiert mit 👍, „→ Leitfrage“ übernimmt die gewählte Frage ins Feld „Unsere Frage für heute“, dort lässt sie sich gemeinsam umformulieren. Eine Folie braucht nur:

```html
<section class="slide" data-min="4">
  <h1>Eure Fragen</h1>
  <div data-fragenfeld></div>
</section>
```

- Links stehen die Moderationsfragen (Standard: Was fällt euch auf? Was überrascht euch? Was wollt ihr herausfinden? Welche Frage stellt sich euch?). `data-impulse="Frage 1|Frage 2|Frage 3"` am `div` ersetzt sie, die letzte wird hervorgehoben.
- Jedes Element mit `data-leitfrage` zeigt später in der Präsentation die Leitfrage der Klasse an (zum Beispiel in der Sicherung oder im Exit-Ticket).
- Fragen lassen sich entfernen (✕). Es wird nichts gespeichert, beim Neuladen sind sie weg.
- Aussehen und Verhalten stehen zentral in `praesentation-design.css` und `praesentation.js`, nicht in der einzelnen Präsentation. Eigene Bauweisen entfallen.

### Ruhe-Sterne und Belohnungsspiele

Die Klasse sammelt **gemeinsam** Sterne, solange die Lärmampel läuft und grün ist (Standard: 30 Sekunden Ruhe = 1 Stern, 8 Sterne bis zum Spiel, beides im Lärmampel-Fenster unter „Sterne einstellen“ änderbar). Bei Gelb pausiert der Balken, bei Rot beginnt er von vorn. **Sterne gehen nie verloren**, die Lehrkraft kann von Hand geben und wegnehmen. Es werden keine Namen oder Gruppen erfasst, nichts wird gespeichert (nur die Einstellungen). Beim Ziel erscheint „Spiel starten“.

**Merkregel: Spiele sind allgemein, Inhalte gehören immer zu Fach und Thema.** Die Spiele (alle Dateien in `assets/games/`) enthalten keine Fachinhalte. Jede Präsentation bringt ihre eigenen Inhalte als Datenblock mit, nie fachübergreifend wiederverwenden. Aus denselben Paaren bauen alle Spiele ihre Runden. Beim Start wird zufällig ein Spiel gewählt, das zu den Daten passt, und nicht dasselbe zweimal hintereinander.

```html
<script type="application/json" id="lp-spiel-daten">
{
 "titel": "Fotosynthese",
 "paare": [
  ["Chloroplast", "Ort der Fotosynthese in der Pflanzenzelle", "Chlo-ro-plast"],
  ["Wasser", "Ausgangsstoff, den die Wurzel aufnimmt"]
 ],
 "spiele": ["memory", "quiz"]
}
</script>
```

- Ein Paar besteht aus Begriff, kurzer Erklärung und optional den Silben des Begriffs. Mindestens 4 Paare, besser 8, nur Inhalte der Stunde. Fachliche Entwürfe vor dem Einsatz gegenlesen.
- `spiele` (optional) begrenzt die Auswahl. Fehlt es, kommen alle in Frage. Wortsalat braucht mindestens 3 einteilige Begriffe (3 bis 14 Buchstaben, ohne Leerzeichen und Bindestrich).
- **Spiele im Überblick** (alle ohne Fachinhalt, alle bauen ihre Runden aus denselben Paaren):

| Name (`spiele`) | Wer | Braucht | Kurz |
|---|---|---|---|
| `memory`, `quiz`, `zuordnen`, `wortsalat` | Klasse oder allein | 4 Paare (Wortsalat: 3 einteilige Begriffe) | die ersten vier Spiele |
| `reihum` | 2–4 Teams | 4 Paare | Reihum-Quiz mit Punktetafel, je Team 3 Fragen |
| `dreierreihe` | 2 Teams | 9 Paare | Tic-Tac-Toe mit Begriffen: Feld gehört dem Team, das zur Erklärung den Begriff antippt |
| `domino` | allein oder 1–4 Teams | 4 Paare | Kette: Erklärung am Ende der Kette, passende Karte anlegen |
| `buchstabenraten` | allein oder 1–4 Teams | 3 Begriffe aus 3–18 Buchstaben | Erklärung als Hinweis, Buchstaben raten, 7 Fehler |
| `stimmts` | allein | 4 Paare | Passt die Erklärung zum Begriff? Stimmt / Stimmt nicht |
| `duell` | 2 Spieler gegenüber | 4 Paare | Tablet in der Mitte, die obere Hälfte steht auf dem Kopf, wer zuerst richtig tippt, bekommt den Punkt |
| `erklaeren` | 2–4 Teams, 1 Gerät | 4 Paare | Begriff erklären, ohne ihn zu sagen; „Erklärung zeigen“ als Hilfe |

  **Nur auf der Begriffe-Seite** laufen `duell` und `erklaeren` (Gerät in der Hand). In der Präsentation fehlen sie bewusst: Am Beamer sähe die ganze Klasse den geheimen Begriff, und das Duell braucht eine Fläche zwischen zwei Spielern. Mehrspieler-Spiele fragen zuerst die Zahl der Teams ab. Dafür stehen `hilfe.anzahl(feld, text, werte, los)` und `hilfe.tafel(feld, n)` (Punktetafel mit `punkt(i)`, `dran(i)`, `sieger()`) in `assets/games/kern.js`.
- **Gestaltung der Spiele** (Stand: an die Designlinien angepasst): Andika (Gewicht 400/500), Rahmen 2 px, keine Schatten, Fachfarbe des Themenfelds. Alle Stile stehen im Block „Spiele“ in `praesentation.css` und gelten für Präsentation und Begriffe-Seite. **Richtig und falsch nie nur über Farbe:** Haken bzw. Kreuz (Linien-Symbol per CSS), falsche Karten mit gestricheltem Rahmen, dazu immer ein Satz („Richtig“, „Nicht richtig. Gesucht war: …“) ohne Ausrufezeichen. Teams in Dreierreihe unterscheiden sich durch volle Fläche und gestrichelten Rahmen plus Teamname im Feld, nicht durch Symbole oder Farbe. Jede Aufgabe beginnt mit einem Operator (fett, „Tippe …“, „Ordne zu: …“, „Bilde …“), darunter steht die Erklärung. **Hilfen in `LP.hilfe`** (`assets/games/kern.js`): `frage(el, auftrag, inhalt)` setzt Operator und Inhalt, `rueck(el, "gut" | "falsch" | "", text)` gibt Rückmeldung mit Symbol und `role="status"`, `weiter(feld, los, ms)` geht in der Präsentation nach kurzer Pause von selbst weiter, auf der Begriffe-Seite erst nach „Weiter“ (eigenes Tempo, in Ruhe lesen), `vorlesen(el)` zeigt auf der Begriffe-Seite einen Vorlesen-Knopf (nur mit lokaler deutscher Stimme; am Beamer liefert es `null`). Ein neues Spiel nutzt diese Hilfen, keine festen Farben und keine Symbole wie ✓ ✕ ● ○ im Text.
- Die Spieldateien werden erst geladen, wenn das Spiel startet. **Gemeinsamer Kern: `assets/games/kern.js`** (Hilfen `LP.hilfe`, Spielliste `LP.ALLE`, Eignung `LP.EIGNUNG`, Auswahl `LP.freie`/`LP.waehle`, Laden `LP.laden`). Präsentation und Begriffe-Seite laden ihn und rufen `LP.hilfeBauen("praesentation" | "begriffe")` auf, es gibt keine zweite Kopie mehr. Ein neues Spiel ist eine Datei in `assets/games/`, die sich mit `window.LPSpiele.reg.<name> = { titel, start({ feld, paare, hilfe, ende }) }` anmeldet, und ein Eintrag in `LP.ALLE` und `LP.EIGNUNG` in `kern.js` (nur für die Begriffe-Seite zusätzlich in `LP.NUR_BEGRIFFE` und `SPIELE` in `begriffe.js`). Spaltenraster und Größen stehen in `praesentation.css` (Klassen `lp-pr-spalten2`, `lp-pr-spalten3`, `lp-pr-memory`, `lp-pr-vorrat`), keine Inline-Stile in den Spielen.

### Begriffe-Seite (`begriffe/`): Nachschlagen und Üben

Aus den Spielinhalten entsteht ohne zweite Liste eine Seite für Schülerinnen und Schüler: `begriffe/?fach=Biologie&nr=3.1` zeigt alle Begriffe eines Themenfelds, geordnet nach Stunde, mit Suche, dem Verweis „Stunde nachlesen“ (öffnet die Leseansicht) und „Üben“. Die Themenfeld-Seite verlinkt darauf. `begriffe/` ohne Angaben zeigt die Themenfelder mit Material.

- **Quelle:** Die Seite liest `projects.json`, lädt die Ordner der Einträge des Themenfelds (`path` und Ordner in `dateien`) und entnimmt ihnen den Block `lp-spiel-daten`. Ein Begriff wird also nur an einer Stelle gepflegt: in der Präsentation.
- **Freigabe:** Gezeigt werden nur Blöcke mit `"geprueft": true`. Das Feld ist optional, ohne es bleibt der Block ein Entwurf: Er läuft weiter als Belohnungsspiel im Unterricht, erscheint aber nicht auf der Begriffe-Seite. Nach dem fachlichen Gegenlesen `"geprueft": true` in den Block schreiben und den Vermerk „ENTWURF“ im Kommentar darüber entfernen.
- **Vorschau für die Lehrkraft:** `&entwurf=1` an der Adresse zeigt auch ungeprüfte Blöcke, deutlich als Entwurf markiert.
- **Üben:** Dieselben Spiele wie in der Präsentation (`assets/games/`), zufällig gewählt, mit „Anderes Spiel“. `spiele` im Datenblock gilt auch hier. „Alle Begriffe üben“ nimmt jeden Begriff des Themenfelds einmal (die Erklärung aus der ersten Stunde, in der er vorkommt). **Ohne Zeitanzeige:** Die Seite setzt `hilfe.ohneZeit`, die Spiele zeigen dann keine Uhr und nennen am Ende keine Zeit. Ein neues Spiel muss `hilfe.ohneZeit` beachten.
- Es wird nichts gespeichert. Die Begriffe sind echter Text und lassen sich vorlesen.

```json
{ "titel": "Fotosynthese", "geprueft": true, "paare": [["Chloroplast", "Ort der Fotosynthese in der Pflanzenzelle", "Chlo-ro-plast"]] }
```

**Hinweise:**

- Die Lärmampel misst nur die Lautstärke im Browser. Es wird nichts aufgenommen, gespeichert oder gesendet. Sie braucht https (GitHub Pages) oder `localhost`. Die Pegelwerte hängen vom Gerät ab, deshalb vor der ersten Nutzung einmal kalibrieren.
- Die Werkzeuge liegen außerhalb der Folie und werden nicht gedruckt. Striche gibt es nur im Browser und sie sind beim Neuladen weg.
- Eigene Stift-, Timer- oder Ampelknöpfe in einer Präsentation entfallen, sonst gibt es sie doppelt. Vorhandene Timer, die Teil einer Aufgabenfolie sind, dürfen bleiben. Neue Folien nutzen stattdessen die antippbare Minutenangabe.

## Stunden-Bausteine (`stunde.css` und `stunde.js`)

Für Stunden mit Aufgaben zum Ausfüllen, Zuordnen und Prüfen gibt es **eine** gemeinsame Datei-Kombination: `assets/css/stunde.css` (nach `praesentation.css` laden) und `assets/js/stunde.js` (am Ende des `body`, vor `praesentation.js`). Sie bringt das Blättern (Pfeile, Tasten, Skalierung der Bühne) und die Bausteine mit. Vorbild: `biologie/klasse-7/zelle/` (sieben Stunden). Der Seitenrahmen steht dort in jeder `index.html`, die Folien sind `<section class="slide">` mit `<p class="phase">` (Phase), `<h1 class="k">` (Titel) und `<span class="badge">` (Sozialform und Zeit).

| Baustein | Markup | Verhalten |
|---|---|---|
| Zuordnen | `<div data-zuordnen>` mit `.bank` (Vorrat aus `.dg`), Zielen `.dz[data-ans]` (Alternativen mit `\|`), Knöpfen `.chk` `.rst` `.lsg` und `.fb` | Wörter ziehen oder antippen, Prüfen färbt Felder grün/rot, „Lösung“ setzt alles richtig |
| ABC-Quiz | `<div data-quiz>` mit `.opt` (richtige Antwort `data-ok`, Rückmeldung in `data-fb`) und `.qfb` | Antippen zeigt sofort Rückmeldung |
| Lösung zeigen | Knopf mit `data-zeige`, Inhalt in `.lsg-box`; in Tabellen `td.fill[data-l]` | schaltet die Lösung an der Folie ein |
| Reihenfolge | `<div data-ordnen>` mit `figure[data-pos]` (je `.rang` und `.buch`) | Bilder der Reihe nach antippen, Prüfen |
| Ankreuz-Tabelle | `<table data-wahl>` mit `td.w` | eine Wahl je Zeile |
| Ja/Nein-Tabelle | `<div data-jn>` mit `td.jn[data-a]`, `.chk` `.rst` `.lsg` | antippen wechselt leer, ja, nein |
| Karten aufdecken | `.aufdecken` mit `.vorn` und `.hinten` | Antippen deckt auf |
| Rechner | `[data-gv]` mit `.gv-o`, `.gv-k`, `.gv-e` | Objektiv mal Okular |
| Strichliste | `[data-strich]` mit `.tc` (`.tn`, `.tm`) | Antippen zählt hoch |
| Eingabefelder | `contenteditable="true"` an `td`, `.kasten`, `.lueck` | Texte tippen, nichts wird gespeichert |
| Schrittweiser Aufbau | `<div data-aufbau>` mit Elementen `[data-s="1"]`, `[data-s="2"]` … (Text und SVG-Gruppen) | Pfeil vor (Taste oder Knopf) deckt den nächsten Schritt auf, erst nach dem letzten Schritt wird geblättert; Pfeil zurück deckt wieder zu. In der Leseansicht ist alles sichtbar. **Mit `data-tippen`:** Trägt ein Schritt-Element `data-frage` und `data-ort-ok` (Ort, Alternativen mit `\|`), erscheint vor dem Schritt zuerst die Frage (in einem leeren `<div class="tp-frage">`, sonst oben im Aufbau). Die Klasse tippt die Stelle im Bild an: durchsichtige Flächen `.tp-ort` mit `data-ort` und `data-name` am Ende der SVG. Falsch: „Das ist: Schwammgewebe. Versuche es noch einmal.“ Richtig: der Schritt erscheint. Pfeil vor zeigt den Schritt auch ohne Tippen. Beispiel: Das Laubblatt (Fotosynthese 4, Folie „Was passiert wo im Blatt?“) |
| Kartenablage | `<div data-sortieren>` mit `.pool` (Karten `.ks`, optional `data-ziel`) und Feldern `.zone[data-z]` mit `.inh`, optional `.chk` | Karten in Felder ziehen oder antippen, mehrere je Feld, Prüfen nur mit `data-ziel` |
| Zoom-Regler | `<div data-zoom data-labels="A\|B">` mit `.zstapel > .zebene` (Ebenen), `input.zr`, `.zl` | Regler blendet Ebenen ineinander über (Lupe, Zoom) |
| Mikroskop-Trainer | `<div data-mikro>` mit `.mk-sicht`, `.mk-obj button[data-o]`, `.mk-fokus`, `.mk-gv`, `.mk-fd`, `.mk-hint` | Objektiv wählen, scharf stellen, Sichtfeld und Gesamtvergrößerung ablesen |
| Entdecker | `<div data-explorer>` mit **eingebundener** SVG (nicht als `img`) aus `.hot[data-n][data-t]` und `.ex-name`, `.ex-text`, `.ex-zahl` | Teile antippen, Name und Aufgabe erscheinen |
| Schalter | `<div data-schalter>` mit `.sch button[data-m=tier\|pflanze]`, `[data-nur="pflanze"]`, `.sch-liste` | blendet Teile ein und aus (Tierzelle ⇄ Pflanzenzelle) |
| Gewebekette | `[data-kette]` mit `circle.kp` und `button` | Signal: Kette zieht sich zusammen |
| Matrix | `<table data-matrix>` mit `td.m` und `.summe` | Merkmale ankreuzen, Summe je Zeile |
| Checkliste | `[data-checkliste]` mit `.cp`, `.cz` | Punkte abhaken, Zähler |
| „Ich kann“ | `[data-selbst]` mit `.sb` (drei Knöpfe) | Selbsteinschätzung in drei Stufen, nichts wird gespeichert |
| Impulsfilm | `<div data-film>` oder `<section class="slide" data-film data-folge>` (Auftritt in Folge, siehe Abschnitt „Bewegung“; eigene Datei `assets/js/impulsfilm.js`, nach `stunde.js` laden, ohne `stunde.js` vor `praesentation.js`), optional Knopf `[data-film-neu]` und Zähler `<span data-zaehler data-bis="0.4" data-stellen="2" data-start="600" data-dauer="4000">0,40</span>` | Bekommt beim Zeigen der Folie die Klasse `spielt`, die CSS-Animationen der Stunde hängen daran. **Das CSS ohne `spielt` zeigt das Endbild**: so sehen Leseansicht, Druck und „Bewegung reduzieren“ ein fertiges Bild. Der Zähler zählt mit Komma bis zum Endwert, mit `data-von` ab einem Startwert (auch abwärts). Beispiele: Elfmeter (Auftakt Neurobiologie), fallendes Lineal (Reiz und Reaktion), wackelnde Dose (Sinnesorgane) |
| Vermuten, dann prüfen | `<div data-vermuten>` mit `.vm-frage`, `.vm-wahl` (Knöpfe) und `.vm-pruefen` (Regler, Modell). Eigene Datei `assets/js/messen.js` mit `assets/css/messen.css`, nach `stunde.js` laden | `.vm-pruefen` bleibt verdeckt („Erst vermuten, dann prüfen“), bis eine Vermutung angetippt ist, „Neu vermuten“ deckt wieder zu. Für Regler der Art „Was passiert, wenn …?“. Höchstens ein Regler je Stunde, keine Deko. Die Regler selbst (Rechnung, Zeichnung) stehen als kleines Skript in der Präsentation, Bausteine dafür in `messen.css` (`.rg-zeile`, `.rg-knoepfe`, `.rg-erg`, `.rg-bild`, `.rg-hinweis`). Bewegung nur ohne „Bewegung reduzieren“. Beispiele: Reaktionsweg (Reiz und Reaktion), Hundepfeife (Sinnesorgane), Zwei Spitzen (Sinnesleistungen auswerten) |
| Klassenmessung | `<div data-klassenmessung data-max="50" data-key="…">` (aus `messen.js`) | Lineal-Werte der Klasse in cm eintragen: Punktdiagramm mit cm- und Sekunden-Achse (freier Fall), Mittelwert und Median. „Am Board messen“ öffnet einen Reaktionstest zum Antippen, diese Werte erscheinen als Ringe. Werte bleiben im Browser (`localStorage`, Schlüssel `data-key`), „Neu beginnen“ leert nach zweitem Antippen. Beispiel: Reiz und Reaktion |
| Reaktionstest am Board (Impuls) | `<div data-boardtest data-key="…" data-ziel="0.4" data-ja="…" data-nein="…">` (aus `messen.js`) | Großes Tippfeld für die Impulsfolie: Personen tippen nacheinander am Board, sobald „Jetzt!“ erscheint (zufällige Wartezeit, zu frühes Tippen zählt nicht). Rechts stehen die letzten fünf Zeiten, ohne Mittelwert. Mit `data-ziel` (Sekunden) bekommt jede Zeit den Text `data-ja` oder `data-nein`. Die Zeiten landen unter demselben `data-key` wie die Klassenmessung und erscheinen dort als Ringe: Die Verzögerung von Touchscreen und Bildschirm wird später zum Lernanlass („Warum sind die Board-Zeiten länger?“). Mit `data-wahl` zwei Runden: Runde 1 einfache Reaktion, Runde 2 Wahlreaktion (in etwa einem Drittel der Versuche „✋ Stopp! Nicht tippen“ statt „Jetzt!“). Daneben stehen die Mittelwerte beider Runden und die Fehler; Runde-2-Zeiten erscheinen nicht im Punktdiagramm. Beispiel: Reiz und Reaktion (Impuls und Vertiefung „Tippen oder nicht tippen?“) |
| Gruppenwerte per QR sammeln | `<div data-qr-sammeln data-key="…" data-namen="A=Name\|B=Name">` (aus `messen.js`) | Kamera der Lehrkraft liest die Codes im Format des Rückkanals (`{"v":1,"g":"Gruppe 2","a":"B: …"}`) direkt auf der Folie, jede Gruppe wird eine Zeile der Tabelle („Gruppe 2 · B: …“ in `localStorage`). Ohne Kamera: „Von Hand eintragen“. Kein Bild wird gespeichert, nichts gesendet. Beispiel: Sinnes-Stationen (Schlüssel `lp-sinnes-stationen-tabelle`, den auch die Portalseite und die Auswertungsstunde lesen) |
| Phasenmarke | `<p class="phase">` | Farbe nach Phase (Do Now, Impuls, Erarbeitung, Sicherung, Reflexion) |

Hinweise: Klassennamen `.nr` und `.hilfe` nicht verwenden (kollidieren mit `material.css`). Inhalte der Lehrkraft (Zielkorridor, Erwartungshorizont) kommen nicht in die Folien, nur Lösungen, die Schülerinnen und Schüler selbst per Knopf prüfen.

## Präsentationen im Garden-Stil (ab 21.12.2026)

Neue Präsentationen entstehen im Stil des Entwurfs „Garden“ (Entwurf 5, `entwuerfe/konzept-5-garden/` auf dem Entwurfs-Branch). Erste Stunde im Portal: `biologie/klasse-10/gesundheit/energydrinks/` (Wunsch von Felix, 21.12.2026). Ältere Präsentationen werden seit 24.12.2026 Stück für Stück umgebaut, Reihenfolge und Stand in `docs/garden-praesentationen.md`.

- **Technik:** `assets/garden/` enthält die Portal-Fassung der Garden-Bausteine: `garden.css` (Stil, Schriften Vollkorn und Andika), `garden.js` (Lesemodus, lädt `bausteine.js`: Vorlesen, Leselineal), `praes.js` (Folien 1280 × 720, Aufbau, Schätzen, Aufdecken, Fragenfeld, Leitfrage, Strichliste), `praes-werkzeuge.js` und `.css` (Werkzeugleiste: Stift, Timer, Lärmampel mit Aquarium, Blende, Wer ist dran?, Gruppen, Stoppuhr, Notizzettel, Link und QR-Code, Leseansicht, Belohnungsspiele aus `assets/games/`) und `praes-extra.js` (Referentenansicht R, Foto in die Folie F). Abweichungen vom Entwurf: Andika kommt aus `assets/fonts/`, QR-Code aus `assets/js/qrcode.js`, Spiele aus `assets/games/`, Aquarium-Bilder (freie Fotos) aus `assets/garden/bilder/aquarium/`; Pfade rechnen die Skripte relativ zu ihrem eigenen Ort.
- **Aufbau einer Folie:** `<section class="pr-folie">` mit Kopfzeile `.pr-phase` (Phase, `.pr-zeit` mit `data-min` startet den Timer, `.pr-form` Sozialform), `h2`, Aufgaben `.pr-auftrag` mit fettem Operator und `.pr-niveau`, Wortspeicher `.pr-wort`, Hilfen `.pr-hilfe`, Lösung nur per Knopf (`details.pr-loesung`, `data-aufdecken`). Sicherung als Aufbau: `data-aufbau` mit `.pr-schritt` (erster Tipp zeigt die Frage, zweiter die Antwort) und passenden `.pr-s[data-s]` in der Zeichnung.
- **Neu anfangen:** `vorlage/quelle/praesentation.py` nach `<stunde>/quelle/` kopieren, Titel, Fach und Folien anpassen, Skript starten. Den Ordner erkennt es selbst, `praesentation/index.html` legt es an. `lp-spiel-daten` steht dort als `SPIEL` im Skript.
- **Erzeugen:** Die Seite wird von einem Skript in `<stunde>/quelle/praesentation.py` geschrieben. Gemeinsame Bausteine (Kopfzeile, Auftrag, Fragenfeld, Aufbau-Schritte, Selbsteinschätzung, Fotos mit Nachweis, Seitengerüst) stehen in `tools/praes_garden.py`. Muster: Allergie (Bio 9) und Erneuerbare Energien (Geo 9). Energydrinks hat noch eigene Kopien der Bausteine. `--entwurf ORDNER` schreibt zusätzlich die Fassung für den Entwurfsordner.
- **Für Reihen (`assets/garden/praes-lernen.css`, seit Paket 2):** `data-aufbau data-einfach` am Abschnitt zeigt je Tipp einen Schritt (`.pr-schritt` oder `.pr-s` mit `data-s`, auch in SVG und Tabellenzeilen). `.pr-kette` = Bildkarten mit Pfeilen, `.pr-grafik` = SVG mit Bild und Namen, `.pr-tab`, `.pr-halb`, `.pr-qr-raster`. `seite(…, messen=True)` lädt `assets/js/messen.js` (Reaktionstest, Klassenmessung, Vermuten, Werte per QR). `data-zaehler` kann mit `data-stellen` und `data-dauer` als Stoppuhr laufen, `data-film-neu` startet den Film der Folie neu. Gemeinsames einer Reihe steht in `<reihe>/quelle/reihe.py` (Muster Nervensystem).
- **Bilder:** eigene Zeichnungen, Blender-Renders (Skript in `quelle/`) oder klar lizenzierte Fotos; Bildzeile unter dem Bild („Bild: …“). Keine Marken, keine erkennbaren Personen.
- `lp-spiel-daten` steht wie bisher in der Präsentation; die Begriffe-Seite liest ihn unverändert.

## Lehrkraft-Begleitansicht (verschlüsselt)

Zu einer Stunde gehört eine Begleitansicht für die Lehrkraft (iPad): Folienvorschau, Ablauf, Impulse, erwartete Antworten, Stolpersteine, Timer. Weil das Portal öffentlich ist, liegt sie **nur verschlüsselt** unter `<stunde>/lehrkraft/index.html`.

- Die Datei ist eine Hülle mit Passwortfeld. Der Inhalt ist mit AES-256-GCM verschlüsselt (Schlüssel per PBKDF2, 600000 Runden). Ohne Passwort ist im Quelltext nichts lesbar. Die Hülle trägt `noindex`.
- Kein Link in Navigation, Kalender oder `projects.json`.
- **Aussehen im Garden-Design (seit 25.12.2026):** Gestaltung und Bedienung stehen öffentlich in `assets/garden/begleit.css` und `assets/garden/begleit.js`. Diese beiden Dateien enthalten nie Inhalte einer Stunde. Hülle, Übersicht und entschlüsselte Ansicht laden sie über relative Pfade, deshalb schreibt `lehrkraft-verschluesseln.mjs` die Zieldatei direkt an ihren Platz im Repository.
- **Aufbau einer Ansicht:** Leiste mit Phasenwahl, Restzeit, Start/Pause und Gesamtzeit. Danach je ein Abschnitt `.lb-teil` mit `data-name` und `data-min`: zuerst der Überblick (Leitfrage, Lernziele, Material, Stolpersteine), dann die Phasen. Jede Phase zeigt ihre Folien als Bild (WebP, 960 × 540), einmal zu Beginn und einmal mit aufgedeckten Lösungen, dazu Impulse, Ablauf, Hilfen, Lösungen und erwartete Antworten. „Folie N öffnen“ springt zur Folie in der Präsentation.
- **Wenn sich eine Präsentation ändert** (Folien, Minuten, Knöpfe), die Begleitansicht im selben Arbeitsgang neu bauen. Sonst zeigt sie alte Folien.
- Das Passwort steht **nie** im Repository. Erzeugen: `LP_PASSWORT='…' node tools/lehrkraft-verschluesseln.mjs quelle.html <stunde>/lehrkraft/index.html`. Die unverschlüsselte Quelle liegt nicht im Repository.
- Klassenarbeiten und Erwartungshorizonte gehören auch verschlüsselt nicht ins Portal. Lehrkrafthinweise nicht mehr in `data-notes` schreiben.

### Pflicht bei neuem Material

Zu jeder neuen Stunde mit Präsentation gehört die Begleitansicht, im selben Arbeitsgang und mit dem Merge (Wunsch von Felix, 15.12.2026). Jede Sitzung, die Material anlegt, baut die Ansicht gleich mit:

1. **Eigene Ansicht je Präsentation.** Hat eine Stunde zwei Präsentationen (Teil 1 und Teil 2), bekommt jede ihre Ansicht unter ihrem Ordner (`<ordner>/lehrkraft/index.html`). Inhalt, Aufgaben, Minuten und Lösungen werden gegen die echte Präsentation und die PDF-Arbeitsblätter und Lernmodule geprüft, nicht aus dem Gedächtnis geschrieben.
2. **Mit Lösungen und mit Leitfragen-Vorschlägen** (Kasten oben und in der Phase Fragenentwicklung).
3. **Übersicht neu erzeugen**: `python3 tools/lehrkraft-uebersicht.py ue.html`, dann verschlüsseln nach `lehrkraft/index.html`. Titel, Nummer und Reihenfolge kommen aus `projects.json`.
4. `python3 tools/check.py`, Pull Request, nach grünem Check mergen.
5. **Das Passwort steht nie im Repository**, auch nicht in Skripten, Workflows oder Pull-Request-Texten. Es kommt als `LP_PASSWORT` aus der Umgebung der Sitzung. Fehlt es, die Ansicht nicht bauen, sondern Felix um das Passwort bitten.
6. Unverschlüsselte Quellen (Generator, Lektions-JSONs, Skizzen) bleiben privat außerhalb des Repositorys. Klassenarbeiten und Erwartungshorizonte nie ins Portal.
