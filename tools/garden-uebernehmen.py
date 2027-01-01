#!/usr/bin/env python3
"""Übernimmt Seiten aus Entwurf 5 „Garden“ ins Portal (Ausrollen Stück für Stück, ab 21.12.2026).

Liest die Seiten aus dem Entwurfs-Branch (Standard: origin/entwurf/konzept-5-garden),
setzt sie an ihren Portal-Ort und biegt alle Pfade um:
  - Stil und Skripte auf assets/garden/ (Andika aus assets/fonts/),
  - Kopf und Fußzeile auf die bestehenden Portalseiten,
  - Links auf Entwurfsseiten, die noch nicht übernommen sind, auf ihr Gegenstück im Portal,
  - Links auf https://phenox95.github.io/lernportal/... auf relative Pfade.
Der Hinweis „Entwurf 5 … Prototyp“ fällt weg. Bestehende Portalseiten werden nicht angefasst.

Aufruf:  git fetch --depth=1 origin entwurf/konzept-5-garden:refs/remotes/origin/entwurf/konzept-5-garden
         python3 tools/garden-uebernehmen.py            (schreibt alle Seiten aus SEITEN)
         python3 tools/garden-uebernehmen.py --pruefen  (nur prüfen, ob alle lokalen Links ein Ziel haben)

Neue Etappe: Seiten in SEITEN eintragen, Skripte in SKRIPTE, dann ausführen.
"""
import os, re, subprocess, sys

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.environ.get("GARDEN_REF", "origin/entwurf/konzept-5-garden")
ENTWURF = "entwuerfe/konzept-5-garden/"

# Entwurfsseite -> Ort im Portal (Ordner mit index.html). Etappe 1: Werkzeuge.
SEITEN = {
    "werkzeug-reaktion.html": "werkzeuge/reaktion/",
    "werkzeug-raeuber-beute.html": "werkzeuge/raeuber-beute/",
    "werkzeug-klimadiagramm.html": "werkzeuge/klimadiagramm/",
    "werkzeug-erdbebenkarte.html": "werkzeuge/erdbebenkarte/",
    "werkzeug-kreuzung.html": "werkzeuge/kreuzung/",
    "werkzeug-mikroskop.html": "werkzeuge/mikroskop/",
    "werkzeug-massstab.html": "werkzeuge/massstab/",
    "werkzeug-weltzeit.html": "werkzeuge/weltzeit/",
    "quellenblatt.html": "werkzeuge/quellenblatt/",
    # Etappe 2: übrige Labor-Nachbauten (Inhalt und Skripte der Laborseiten, Garden-Rahmen) und Karteikasten
    "karteikasten.html": "werkzeuge/karteikasten/",
}
# Etappe 4: Übungen und Lernmodule (Kennungen aus daten/uebungen.json im Entwurf)
UEBUNGEN = ("b9-nervensystem-sinnesorgane-uebung b9-nervensystem-lernlandkarte b9-nervensystem-auge-bau "
            "b9-nervensystem-kurzsichtigkeit b9-nervensystem-nervenzelle b9-nervensystem-erregungsleitung "
            "b9-nervensystem-signalweg b9-nervensystem-kniereflex b9-nervensystem-beschriften b9-nervensystem-synapse "
            "b9-nervensystem-synapse-stoffe b10-genetik-hundezuchtverein-muenzwurf g7-risikoraeume-lerncheck-uebung "
            "g8-migration-mystery-familien g9-klimawandel-klima-info g9-ressourcen-e-fuels-uebung "
            "g9-ressourcen-lerncheck-faelle-uebung g9-ressourcen-lerncheck-lek-uebung").split()
# Etappe 6: Seiten, die eine bestehende Portalseite an derselben Adresse ersetzen. Ihre Daten kommen live
# (siehe skript_anpassen und LIVE), eingefrorene Daten aus dem Entwurf werden entfernt.
SEITEN["kalender.html"] = "kalender/"
HILFE_PRAES = '<section class="hl-block" aria-labelledby="h-praes"><h3 id="h-praes">Präsentation bedienen</h3>\n      <p>Die Werkzeuge stehen am rechten Rand der Folie. Mit einer Tastatur geht es schneller:</p><ul class="hl-tasten"><li><kbd>→</kbd> <kbd>←</kbd><span>Folie vor und zurück</span></li><li><kbd>F</kbd><span>Vollbild</span></li><li><kbd>Q</kbd><span>Link und QR-Code</span></li><li><kbd>P</kbd><span>Stift an und aus</span></li><li><kbd>T</kbd><span>Timer</span></li><li><kbd>L</kbd><span>Lärmampel</span></li><li><kbd>.</kbd><span>Folie ausblenden (schwarz)</span></li><li><kbd>W</kbd><span>Weitere Werkzeuge</span></li><li><kbd>B</kbd><span>Blende</span></li><li><kbd>Z</kbd><span>Wer ist dran?</span></li><li><kbd>G</kbd><span>Gruppen losen</span></li><li><kbd>S</kbd><span>Stoppuhr</span></li><li><kbd>Esc</kbd><span>Stift ausschalten</span></li></ul><ul class="hl-liste"><li><b>Timer:</b> Ein Tipp auf die Minutenangabe einer Folie startet den Timer mit dieser Zeit.</li><li><b>Stift:</b> Solange der Stift an ist, lässt sich die Folie nicht bedienen.</li><li><b>Lärmampel:</b> Sie braucht das Mikrofon. Der Browser fragt erst nach dem Klick auf „Start“. Es wird nichts aufgenommen.</li><li><b>Buch-Knopf:</b> Er wechselt zur Leseansicht. So sehen die Schülerinnen und Schüler die Präsentation auf dem Handy.</li><li><b>Knopf „Portal“:</b> Er führt zurück zur Startseite des Portals.</li></ul></section>'
# Seiten mit Live-Daten: (Muster, Ersatz) entfernt die im Entwurf eingefrorenen Inhalte. "live" setzt <body data-live>,
# dann lädt assets/garden/live.js die JSON-Dateien und danach das Bedienskript der Seite.
LIVE = {
    "kalender.html": {"weg": [(r'<script type="application/json" id="kal-daten">.*?</script>\n?', "")]},
    "nachrichten.html": {"live": "nachrichten.js", "weg": [
        (r'(<h2 id="h-neu">Neueste Meldung</h2></div>\n)  <article [^\n]*\n', r'\1  <div id="n-neu"><p class="klein neben">Die Meldungen werden geladen …</p></div>\n'),
        (r'<div id="n-liste">[^\n]*</div>\n', '<div id="n-liste"></div>\n'),
        # Themenarchiv (Fragen der Woche) wie bisher auf nachrichten/, Adresse #archiv
        (r'(<p class="klein neben">Es erscheinen nur Quellen[^\n]*\n</section>\n)',
         r'\1<section class="abschnitt rahmen" id="archiv" aria-labelledby="h-archiv">\n'
         r'  <div class="abschnitt-kopf"><h2 id="h-archiv">Themenarchiv</h2><p class="mass">Alle Fragen der Woche bis heute. '
         r'Tippe auf eine Frage. Dann siehst du Bild, Erklärung und Material.</p></div>\n'
         r'  <ul class="bne-mats" id="n-archiv"></ul>\n</section>\n')]},
    "fakten.html": {"live": "fakten.js", "weg": [
        (r'<div class="f-themen" role="group" aria-label="Thema wählen">[^\n]*</div>\n((?:  <p class="klein neben f-hinweis"[^\n]*\n)*)',
         '<div class="f-themen" role="group" aria-label="Thema wählen" id="f-themen"></div>\n  <div id="f-hinweise"></div>\n'),
        (r'<div class="f-karten" id="f-karten">[^\n]*</div>\n', '<div class="f-karten" id="f-karten"><p class="klein neben">Die Aussagen werden geladen …</p></div>\n'
         '  <div id="f-material"></div>\n'),
        (r'(<select id="f-wahl">)<option value="">Meldung wählen</option>.*?</select>', r'\1<option value="">Meldung wählen</option></select>')]},
    "bne.html": {"live": "bne.js", "weg": []},
    "suchsel.html": {"live": "suchsel.js", "weg": [
        (r'(<p class="klein neben" id="su-zahl" aria-live="polite">)\d+ Suchsel</p>\n  <section class="su-g-fach"[^\n]*\n',
         r'\1Die Suchsel werden geladen …</p>\n  <div id="su-gruppen"></div>\n'),
        (r'<script type="application/json" id="su-daten">.*?</script>\n', "")]},
    "begriffe.html": {"live": "begriffe.js", "weg": [
        (r'<p class="bg-zahlen klein">[^\n]*</p>', '<p class="bg-zahlen klein" id="bg-zahlen"></p>'),
        (r'(<nav class="bg-leiste" id="bg-leiste-az" aria-label="Buchstaben">)[^\n]*(</nav>)', r'\1\2'),
        (r'(<nav class="bg-leiste bg-leiste-thema" id="bg-leiste-thema" aria-label="Themen">)[^\n]*(</nav>)', r'\1\2'),
        (r'(<div class="bg-ansicht-az" id="bg-az">)[^\n]*\n', r'\1</div>\n'),
        (r'(<p><button type="button" class="knopf" id="bg-u-schliessen">Übung beenden</button></p></section>)[^\n]*\n', r'\1</div>\n')]},
    # Neue Adresse stunden/ (bisher keine Seite dafür), Stunde per Anker stunden/#b9-gesundheit-allergie
    "stunde.html": {"live": "stunde.js", "name": "stunden", "weg": [
        (r'<p class="klein">\d+ Stunden, davon \d+ mit Präsentation\.[^<]*</p>', '<p class="klein" id="sd-zahlen"></p>'),
        (r'<div class="sd-gruppen">[^\n]*</div>\n', '<div class="sd-gruppen" id="sd-gruppen"><p class="klein neben">Die Stunden werden geladen …</p></div>\n'),
        (r'<div class="sd-details">\n.*?\n</div>\n</main>', '<div class="sd-details" id="sd-details"></div>\n</main>')]},
    # Do Now und Karteikasten: Begriffe je Stunde live statt daten/stunden-begriffe.js (Schnappschuss im Entwurf)
    "lehrkraft.html": {"live": "lehrkraft.js", "name": "stundenbegriffe", "weg": [
        (r'<script src="daten/stunden-begriffe.js"></script>\n', ""),
        (r'\s*<li><a href="stunde-allergie.html">.*?</li>', "")]},
    "karteikasten.html": {"live": "werkzeuge-mehr.js", "name": "stundenbegriffe", "weg": [
        (r'<script src="daten/stunden-begriffe.js" defer></script>\n', "")]},
    # Etappe 7: Fachseiten. Themenfelder, Aktuell und Materialliste live, Schaustücke (Lineal, Mitose, Klima, Insel, Filme) wie im Entwurf
    "biologie.html": {"live": "material.js", "name": "fach", "neu": True, "weg": [
        (r'(<h2 id="h-themen">Alle Themenfelder</h2>\n    <p class="mass">)[^<]*(?:<a [^>]*>[^<]*</a>[^<]*)?</p>', r'\1Nach dem Rahmenlehrplan Berlin-Brandenburg. Tippe auf ein Themenfeld. Unten erscheint sein Material.</p>'),
        (r'<ul class="zeilen themen">[^\n]*\n</section>\n', '<ul class="zeilen themen" id="fach-themen"></ul>\n</section>\n' + '<section class="abschnitt rahmen" id="fach-aktuell" aria-labelledby="h-aktuell">\\n  <div class="abschnitt-kopf"><h2 id="h-aktuell">Aktuell</h2><p class="mass">Neue Meldungen zum Fach, kurz eingeordnet. <a href="nachrichten.html">Alle Nachrichten</a></p></div>\\n  <div id="fach-aktuell-liste"></div>\\n</section>\\n<section class="abschnitt rahmen" aria-labelledby="h-liste" id="liste">\\n  <div class="abschnitt-kopf"><h2 id="h-liste">Material</h2><p class="mass">Alle Seiten des Fachs, nach Themenfeld. Wähle Klasse und Art oder suche nach einem Wort.</p></div>\\n  <form class="filter" onsubmit="return false">\\n    <div class="filter-feld"><label for="f-text"><b>Suche</b></label><input type="search" id="f-text" autocomplete="off"></div>\\n    <div class="filter-feld" hidden><label for="f-fach"><b>Fach</b></label><select id="f-fach"></select></div>\\n    <div class="filter-feld"><label for="f-klasse"><b>Klasse</b></label><select id="f-klasse"></select></div>\\n    <div class="filter-feld"><label for="f-art"><b>Art</b></label><select id="f-art"></select></div>\\n  </form>\\n  <p class="klein neben" id="f-zahl" aria-live="polite">Das Material wird geladen …</p>\\n  <p class="klein" id="f-feld" hidden><span id="f-feld-name"></span> <button class="textlink" type="button" id="f-feld-weg">Alle Themenfelder zeigen</button></p>\\n  <div id="material-liste"></div>\\n  <p id="f-leer" class="lead" hidden>Nichts gefunden. Ändere die Filter oder das Suchwort.</p>\\n</section>\\n'),
        (r'<a href="labor.html">Mehr im Labor</a>', '<a href="https://phenox95.github.io/lernportal/werkzeuge/">Alle Werkzeuge</a> · <a href="https://phenox95.github.io/lernportal/filme/">Filme</a> · <a href="https://phenox95.github.io/lernportal/uebungen/">Übungen und Lernmodule</a>')]},
    "geografie.html": {"live": "material.js", "name": "fach", "neu": True, "weg": [
        (r'(<h2 id="h-themen">Alle Themenfelder</h2>\n    <p class="mass">)[^<]*(?:<a [^>]*>[^<]*</a>[^<]*)?</p>', r'\1Nach dem Rahmenlehrplan Berlin-Brandenburg. Tippe auf ein Themenfeld. Unten erscheint sein Material.</p>'),
        (r'<ul class="zeilen themen">[^\n]*\n</section>\n', '<ul class="zeilen themen" id="fach-themen"></ul>\n</section>\n' + '<section class="abschnitt rahmen" id="fach-aktuell" aria-labelledby="h-aktuell">\\n  <div class="abschnitt-kopf"><h2 id="h-aktuell">Aktuell</h2><p class="mass">Neue Meldungen zum Fach, kurz eingeordnet. <a href="nachrichten.html">Alle Nachrichten</a></p></div>\\n  <div id="fach-aktuell-liste"></div>\\n</section>\\n<section class="abschnitt rahmen" aria-labelledby="h-liste" id="liste">\\n  <div class="abschnitt-kopf"><h2 id="h-liste">Material</h2><p class="mass">Alle Seiten des Fachs, nach Themenfeld. Wähle Klasse und Art oder suche nach einem Wort.</p></div>\\n  <form class="filter" onsubmit="return false">\\n    <div class="filter-feld"><label for="f-text"><b>Suche</b></label><input type="search" id="f-text" autocomplete="off"></div>\\n    <div class="filter-feld" hidden><label for="f-fach"><b>Fach</b></label><select id="f-fach"></select></div>\\n    <div class="filter-feld"><label for="f-klasse"><b>Klasse</b></label><select id="f-klasse"></select></div>\\n    <div class="filter-feld"><label for="f-art"><b>Art</b></label><select id="f-art"></select></div>\\n  </form>\\n  <p class="klein neben" id="f-zahl" aria-live="polite">Das Material wird geladen …</p>\\n  <p class="klein" id="f-feld" hidden><span id="f-feld-name"></span> <button class="textlink" type="button" id="f-feld-weg">Alle Themenfelder zeigen</button></p>\\n  <div id="material-liste"></div>\\n  <p id="f-leer" class="lead" hidden>Nichts gefunden. Ändere die Filter oder das Suchwort.</p>\\n</section>\\n'),
        (r'<a href="labor.html">Mehr im Labor</a>', '<a href="https://phenox95.github.io/lernportal/werkzeuge/">Alle Werkzeuge</a> · <a href="https://phenox95.github.io/lernportal/filme/">Filme</a> · <a href="https://phenox95.github.io/lernportal/uebungen/">Übungen und Lernmodule</a>')]},
    # Etappe 8: Startseite (live), Hilfe (Bedienung der bisherigen Präsentationen bleibt beschrieben), Impressum und Datenschutz (Text wörtlich)
    "index.html": {"live": "start.js", "name": "start", "weg": [
        (r'<div class="einstiege rahmen">\n.*?\n</div>\n', '<div class="einstiege rahmen" id="sx-einstiege"></div>\n'),
        (r'<ul class="sx-stufen">[^\n]*</ul>', '<ul class="sx-stufen" id="sx-stufen"></ul>'),
        (r'<div class="rahmen sx-impuls" id="sx-impuls">[^\n]*</div>\n', '<div class="rahmen sx-impuls" id="sx-impuls"></div>\n'),
        (r'<ul class="sx-meldungen">[^\n]*</ul>', '<ul class="sx-meldungen" id="sx-meldungen"></ul>'),
        (r'<script>window.START_INDEX = .*?</script>\n', "")]},
    "hilfe.html": {"weg": [
        (r'<section class="hl-block" aria-labelledby="h-praes">.*?</section>', HILFE_PRAES),
        (r'Mit <b>Lesen</b> oben rechts machst du die Schrift größer.', 'Mit <b>Lesen</b> oben rechts machst du die Schrift größer. Auf Stunden- und Präsentationsseiten heißt der Knopf <b>Aa</b>.')]},
    "impressum.html": {"weg": [(r'\s*<p[^>]*>Der Text ist unverändert aus dem jetzigen Portal übernommen\.[^<]*</p>', "")]},
    "datenschutz.html": {"weg": [(r'\s*<p[^>]*>Der Text ist unverändert aus dem jetzigen Portal übernommen\.[^<]*</p>', "")]},
}
for _s in ("nachrichten", "fakten", "bne", "suchsel", "begriffe", "biologie", "geografie", "hilfe", "impressum", "datenschutz"):
    SEITEN[_s + ".html"] = _s + "/"
SEITEN["stunde.html"] = "stunden/"
SEITEN["index.html"] = ""
# Öffentliche Lehrkraft-Seite (Do Now, QR, Ablauf-Werkzeuge). lehrkraft/ bleibt der geschützte Bereich mit Passwort.
SEITEN["lehrkraft.html"] = "fuer-lehrkraefte/"
# Wie die bisherigen Seiten an diesen Adressen auffindbar (ohne noindex); Suchsel war schon vorher noindex
AUFFINDBAR = ("kalender/", "nachrichten/", "fakten/", "bne/", "begriffe/", "stunden/", "fuer-lehrkraefte/", "", "biologie/", "geografie/")
for _k in UEBUNGEN:
    SEITEN["uebung-%s.html" % _k] = "uebungen/%s/" % _k
for _n in ("farbmesser hoerbereich kompass schatten seismograph rueckkanal papierkarten planspiel zaehlbogen mystery "
           "energiebilanz klimaszenarien meeresspiegel meeresspiegel-karte wirkungsgefuege phet-selektion laenderquiz "
           "strom warming streuplot vergleich").split():
    SEITEN["werkzeug-%s.html" % _n] = "werkzeuge/%s/" % _n

# Korrekturen, die an kopierte Entwurfsdateien angehängt werden
NACHTRAG = {"uebung-haut.css": """
/* Portal-Nachtrag 21.12.2026 (tools/garden-uebernehmen.py): Überschriften auf dunklen Flächen behalten ihre helle Farbe
   (Mystery-Akte: Titel war dunkelgrün auf Dunkelbraun) */
.ub-portal .my-hero h2, .ub-portal .my-hero .my-titel { color: inherit; }
.ub-portal .my-hero .lp-quelle { color: #d9c3b3; }
/* Nummern-Kreis aus material.css: Ziffer hell, auch wenn die Seite .nr einfärbt (Münzwurf) */
.ub-portal .aufgabe > .nr { color: #fff; }
"""}

# Übersichtsseite werkzeuge/: Gruppen mit (Ordner unter werkzeuge/, Titel, Einordnung, Original im Labor)
UEBERSICHT = [
    ("Biologie", [
        ("auge", "Das Auge", "Klasse 9, Kurzsichtigkeit und Brille", "auge"),
        ("synapse", "Die Synapse", "Klasse 9, Signal zwischen Nervenzellen", "synapse"),
        ("impfung", "Der Körper erinnert sich", "Klasse 9, Impfung und Abwehr", "impfung"),
        ("genmutation", "Ein Buchstabe ändert alles", "Klasse 10, Genmutation", "genmutation"),
        ("zelle", "Schneide eine Zelle auf", "Klasse 7, Tier- und Pflanzenzelle", "zelle"),
        ("herz", "Das Herz und der Blutkreislauf", "Klasse 7 und 8, Herzschlag und Kreislauf", "herz"),
        ("reaktion", "Wie schnell reagierst du?", "Klasse 9, Nervensystem", "reaktion"),
        ("raeuber-beute", "Räuber und Beute", "Ökologie, Modell", "raeuber-beute"),
        ("kreuzung", "Kreuzungsquadrat", "Klasse 10, Genetik", "kreuzung"),
        ("mikroskop", "Mikroskop-Bild vermessen", "Zelle", "mikroskop"),
        ("farbmesser", "Kamera-Farbmesser", "mit Kamera", "farbmesser"),
        ("hoerbereich", "Hörbereich", "mit Ton, Sinnesorgane", "hoerbereich"),
        ("phet-selektion", "Natürliche Selektion", "Simulation, Evolution", "phet-selektion"),
    ]),
    ("Geografie", [
        ("erdbeben", "Alarm für Tokio", "Klasse 7, Erdbeben und Warnzeit", "erdbeben"),
        ("vulkan", "Der Ätna", "Klasse 7, Vulkanausbruch", "vulkan"),
        ("monsun", "Der Monsun", "Klasse 7, Wind und Regen in Indien", "monsun"),
        ("klimadiagramm", "Klimadiagramm zeichnen", "Klima", "klimadiagramm"),
        ("erdbebenkarte", "Karte ohne Karte: Erdbeben", "Plattentektonik", "erdbeben"),
        ("massstab", "Schulhof-Maßstab", "Karten", "massstab"),
        ("weltzeit", "Weltzeit-Uhr", "Orientierung", "weltzeit"),
        ("kompass", "Kompass", "mit Sensor", "kompass"),
        ("schatten", "Schatten und Sonnenstand", "Erde und Sonne", "schatten"),
        ("seismograph", "Handy-Seismograf", "mit Sensor, Risikoräume", "seismograph"),
        ("laenderquiz", "Länder-Quiz", "Orientierung", "laenderquiz"),
    ]),
    ("Klima, Energie und Daten", [
        ("energiebilanz", "Energiebilanz der Erde", "Modell", "energiebilanz"),
        ("klimaszenarien", "Klimaszenarien", "Lehrmodell", "klimaszenarien"),
        ("meeresspiegel", "Meeresspiegelanstieg", "Modell", "meeresspiegel"),
        ("meeresspiegel-karte", "Meeresspiegel auf der Karte", "Karte mit Höhendaten", "meeresspiegel-karte"),
        ("strom", "Strommix in Deutschland", "echte Daten", "strom"),
        ("warming", "Warming Stripes selbst machen", "Darstellen", "warming"),
        ("streuplot", "Streudiagramm selbst deuten", "Daten analysieren", "streuplot"),
        ("wirkungsgefuege", "Wirkungsgefüge", "Systeme erschließen", "wirkungsgefuege"),
    ]),
    ("Für den Unterricht", [
        ("zaehlbogen", "Zählbogen mit Klassendatensatz", "Daten erheben", "zaehlbogen"),
        ("mystery", "Mystery digital", "Zusammenhänge erklären", "mystery"),
        ("rueckkanal", "Rückkanal per QR", "Ergebnisse sammeln", "rueckkanal"),
        ("papierkarten", "Papierkarten-Abstimmung", "Abstimmen ohne Handys", "papierkarten"),
        ("planspiel", "Planspiel Klimaverhandlung", "Urteilen", "planspiel"),
    ]),
    ("Für alle Fächer", [
        ("karteikasten", "Karteikasten", "Begriffe üben", "karteikasten"),
        ("quellenblatt", "Quellenblatt und Lizenz-Check", "Quellen angeben", "quellenblatt"),
        ("vergleich", "Vorher-Nachher-Schieber", "Bilder vergleichen", "vergleich"),
    ]),
]

# Skripte, die nach assets/garden/ kommen (Entwurfsname -> Portalname)
SKRIPTE = {"werkzeuge.js": "werkzeuge.js", "werkzeuge-mehr.js": "werkzeuge-mehr.js",
           "film.js": "film.js", "erde.js": "erde.js", "kalender.js": "kalender.js",
           "nachrichten.js": "nachrichten.js", "fakten.js": "fakten.js", "bne.js": "bne.js",
           "suchsel.js": "suchsel.js", "begriffe.js": "begriffe.js", "stunde.js": "stunde.js", "lehrkraft.js": "lehrkraft.js",
           "material.js": "material.js", "bio.js": "bio.js", "reise.js": "reise.js", "geo.js": "geo.js", "geo-daten.js": "geo-daten.js",
           "start.js": "start.js"}

# Entwurfsseiten, die (noch) nicht übernommen sind -> bestehende Portalseite
GEGENSTUECK = {
    "materialien.html": "alle/", "bne.html": "bne/",
    "kalender.html": "kalender/",
    
    "lehrkraft.html": "lehrkraft/", "labor.html": "labor/",
    "fakten.html": "fakten/",
    "sprachen.html": "labor/begriffe-sprachen/", "LIZENZEN.md": "assets/garden/LIZENZEN.md",
    "werkzeug-erdbeben.html": "labor/erdbeben/",
    "stunde-allergie.html": "biologie/klasse-9/gesundheit/allergie/",
    "lernmodul-nervenzelle.html": "uebungen/b9-nervensystem-nervenzelle/",
}

# Dateien im Entwurf -> Portal
DATEIEN = {
    "garden.css": "assets/garden/garden.css",
    "garden.js": "assets/garden/garden.js",
    "schrift/andika-regular.woff2": "assets/fonts/andika-regular.woff2",
    "schrift/andika-bold.woff2": "assets/fonts/andika-bold.woff2",
    "schrift/vollkorn-600-latin.woff2": "assets/garden/schrift/vollkorn-600-latin.woff2",
    "schrift/vollkorn-600-latin-ext.woff2": "assets/garden/schrift/vollkorn-600-latin-ext.woff2",
    "labor-haut.css": "assets/garden/labor-haut.css",
    "qrcode.js": "assets/js/qrcode.js",
    # Portal-Skripte, im Entwurf unverändert kopiert (gleiche Datei): auf das Original zeigen
    "portal/jsQR.js": "assets/js/vendor/jsQR.js",
    "portal/hilfen.js": "assets/js/hilfen.js",
    "portal/vergleich.js": "assets/js/vergleich.js",
    "portal/lernmodul.js": "assets/js/lernmodul.js",
    "portal/beschriften.js": "assets/js/beschriften.js",
    "portal/schrittfilm.js": "assets/js/schrittfilm.js",
}
# Entwurfsdateien, die so wie sie sind nach assets/garden/ kommen
for _c in ("material.css", "lernmodul.css", "schrittfilm.css", "beschriften.css"):
    DATEIEN["portal/" + _c] = "assets/garden/portal/" + _c  # auf .ub-portal begrenzte Fassungen
DATEIEN["uebung-haut.css"] = "assets/garden/uebung-haut.css"
KOPIEN = {"uebung-haut.css": "assets/garden/uebung-haut.css",
          "portal/material.css": "assets/garden/portal/material.css",
          "portal/lernmodul.css": "assets/garden/portal/lernmodul.css",
          "portal/schrittfilm.css": "assets/garden/portal/schrittfilm.css",
          "portal/beschriften.css": "assets/garden/portal/beschriften.css",
          "labor-haut.css": "assets/garden/labor-haut.css",
}
for _e, _p in SKRIPTE.items():
    DATEIEN[_e] = "assets/garden/" + _p
DATEIEN["live.js"] = "assets/garden/live.js"  # im Portal geschrieben (Etappe 6), nicht aus dem Entwurf

PORTAL_URL = "https://phenox95.github.io/lernportal/"
# Etappe 5 (Felix' Ja am 21.12.2026): neue Seiten sind verlinkt, alte Labor- und Übungsadressen leiten weiter.
# Dann fallen Hinweise auf die „Originale“ weg, weil sie nur zurück auf die neue Seite führen würden.
VERLINKT = True
BILDER = set()  # Bilddateien aus dem Entwurf, die die übernommenen Seiten brauchen (werden nach assets/garden/bilder/ kopiert)

# Etappe 3: Blender-Filme als eigene Seiten. Ordner -> (Entwurfsseite, Abschnitts-id, Fach für Pfadzeile, Skripte)
FILME = {
    "erde": ("geografie.html", "h-erde", ("geografie", "Geografie", "Klasse 7, Risikoräume"), ("erde.js",)),
    "jahreszeiten": ("geografie.html", "h-jahreszeiten", ("geografie", "Geografie", "Erde und Sonne"), ("film.js",)),
    "platten": ("geografie.html", "h-platten", ("geografie", "Geografie", "Klasse 7, Risikoräume"), ("film.js",)),
    "synapse": ("biologie.html", "h-synapse", ("biologie", "Biologie", "Klasse 9, Nervensystem"), ("film.js",)),
}


def git_show(pfad):
    return subprocess.run(["git", "-C", WURZEL, "show", REF + ":" + ENTWURF + pfad],
                          check=True, capture_output=True).stdout.decode("utf-8")


_UEBUNGEN = None


def uebungen():
    """Übungen des Entwurfs (daten/uebungen.json), nach Kennung."""
    global _UEBUNGEN
    if _UEBUNGEN is None:
        import json
        _UEBUNGEN = {u["kennung"]: u for u in json.loads(git_show("daten/uebungen.json"))}
    return _UEBUNGEN


def uebung_original(datei):
    """Garden-Fassung, wenn übernommen, sonst die bisherige Portal-Adresse der Übung."""
    if datei in SEITEN:
        return SEITEN[datei]
    return uebungen()[datei[len("uebung-"):-len(".html")]]["pfad"]


def ziel_fuer(href):
    """Portal-Pfad (relativ zur Wurzel) für einen Entwurfs-Link, oder None (unverändert lassen)."""
    if href.startswith(PORTAL_URL):
        return href[len(PORTAL_URL):]
    if re.match(r"^(https?:|mailto:|#|data:|//|'|\{)", href) or href == "":
        return None
    name, _, anker = href.partition("#")
    name, _, frage = name.partition("?")
    if name.startswith("PORTAL:"):  # aufgelöster Pfad einer Übung (siehe relativ_aufloesen)
        z = name[len("PORTAL:"):]
        for k in UEBUNGEN:
            if uebungen()[k]["pfad"] == z:
                z = "uebungen/%s/" % k
        return z + ("?" + frage if frage else "") + ("#" + anker if anker else "")
    if name.endswith("/") or name.startswith("../"):  # schon ein Portal-Pfad
        return None
    if frage:
        z = ziel_fuer(name)
        return z + "?" + frage + ("#" + anker if anker else "")
    if name.startswith("uebungen/"):  # eigene Dateien einer Übung: im Entwurf Kopien, im Portal die Originale
        k, rest = name[len("uebungen/"):].split("/", 1)
        return uebungen()[k]["pfad"] + rest + ("#" + anker if anker else "")
    if name in SEITEN:
        p = SEITEN[name]
    elif name in DATEIEN:
        p = DATEIEN[name]
    elif name in GEGENSTUECK:
        p = GEGENSTUECK[name]
    elif name.startswith("uebung-") and name.endswith(".html"):
        p = uebung_original(name)
    elif name.startswith("bilder/"):
        p = "assets/garden/" + name
        BILDER.add(name)
    elif name.startswith("werkzeug-") and name.endswith(".html"):
        p = "labor/" + name[len("werkzeug-"):-len(".html")] + "/"
    else:
        raise SystemExit("Unbekannter Link im Entwurf: " + href)
    return p + ("#" + anker if anker else "")


def css_begrenzen(css, wurzel=".ub-portal"):
    """Selektoren ohne wurzel davor auf wurzel begrenzen (:root, html, body werden zu wurzel).
    @media/@supports bleiben, @keyframes und @font-face bleiben unberührt."""
    aus, i, stapel = [], 0, []
    while i < len(css):
        j, k = css.find("{", i), css.find("}", i)
        if k != -1 and (j == -1 or k < j):
            aus.append(css[i:k + 1]); i = k + 1
            if stapel:
                stapel.pop()
            continue
        if j == -1:
            aus.append(css[i:]); break
        vor = css[i:j]
        kopf = vor.strip()
        if kopf.startswith("@"):
            stapel.append("kf" if ("keyframes" in kopf or "font-face" in kopf) else "at")
            aus.append(vor + "{")
        elif stapel and stapel[-1] == "kf":
            stapel.append("regel"); aus.append(vor + "{")
        else:
            teile = []
            for t in kopf.split(","):
                t = t.strip()
                t = re.sub(r"^(:root|html|body)\b", wurzel, t)
                if not t.startswith(wurzel):
                    t = wurzel + " " + t
                teile.append(t)
            stapel.append("regel")
            aus.append(vor[:len(vor) - len(vor.lstrip())] + ", ".join(teile) + " {")
        i = j + 1
    return "".join(aus)


def stile_begrenzen(html):
    return re.sub(r"(<style[^>]*>)(.*?)(</style>)", lambda m: m.group(1) + css_begrenzen(m.group(2)) + m.group(3), html, flags=re.S)


def relativ_aufloesen(html, pfad):
    """Links einer Übungsseite wie ../signalweg/ beziehen sich auf ihren bisherigen Ort: zum Portal-Pfad auflösen."""
    def ersetze(m):
        v = m.group(2)
        if v.startswith(PORTAL_URL):
            # Der Entwurf hat ../x/ fälschlich zur Portal-Wurzel aufgelöst: liegt x dort nicht, war es relativ zur Übung gemeint
            rest_url = v[len(PORTAL_URL):]
            erster = rest_url.split("/", 1)[0].split("#")[0]
            if erster and not os.path.exists(os.path.join(WURZEL, erster)):
                v = "../" + rest_url
        if not v.startswith("../"):
            return m.group(0)
        haupt, sep, rest = v.partition("?") if "?" in v else v.partition("#")
        z = os.path.normpath(os.path.join(pfad, haupt)).replace(os.sep, "/")
        if haupt.endswith("/"):
            z += "/"
        return '%s="PORTAL:%s%s%s"' % (m.group(1), z, sep, rest)
    return re.sub(r'\b(href|src)="([^"]*)"', ersetze, html)


def umbiegen(html, ort):
    tiefe = ort.strip("/").count("/") + 1 if ort else 0
    vor = "../" * tiefe

    def ersetze(m):
        attr, href = m.group(1), m.group(2)
        if attr == "data-ende" and not href.startswith("bilder/"):  # data-ende ist auch Text (Signalweg)
            return m.group(0)
        z = ziel_fuer(href)
        if z is None:
            return m.group(0)
        return '%s="%s"' % (attr, (vor + z) if z else vor)

    html = re.sub(r'\b(href|src|poster|data-ende)="([^"]*)"', ersetze, html)
    # Board: inset ausschreiben (Papierkarten aus dem Labor)
    html = re.sub(r"inset:(\d+%)", r"top:\1;right:\1;bottom:\1;left:\1", html)
    html = re.sub(r'<p class="hinweis">Entwurf 5[^<]*</p>\n?', "", html)
    html = html.replace(" (Entwurf 5)</title>", "</title>")
    html = html.replace('href=""', 'href="./"')
    # Etappe 8: Symbol, App-Manifest und Offline-Speicher wie auf den bisherigen Seiten
    if "favicon.svg" not in html:
        w = "../" * ort.count("/")
        html = html.replace("</title>\n", '</title>\n<link rel="icon" href="%sassets/favicon/favicon.svg" type="image/svg+xml">\n'
                            '<link rel="icon" href="%sassets/favicon/favicon.ico" sizes="48x48">\n<link rel="apple-touch-icon" href="%sassets/favicon/apple-touch-icon.png">\n'
                            '<link rel="manifest" href="%smanifest.json">\n<script src="%sassets/garden/offline.js" defer></script>\n' % (w, w, w, w, w), 1)
    if VERLINKT and (ort.startswith(("uebungen/", "filme/")) or ort in AUFFINDBAR):
        # Die bisherigen Übungsseiten waren auffindbar, ihre neuen Fassungen sollen es auch sein (Labor-Werkzeuge bleiben noindex)
        html = re.sub(r'<meta name="robots" content="noindex">\n?', "", html)
    if VERLINKT:
        html = re.sub(r'<p class="[^"]*\b(?:lab|ub)-herkunft\b[^"]*">.*?</p>\n?', "", html)
        html = re.sub(r' ?Nachgebaut aus dem Labor im Portal: <a [^>]*>[^<]*</a>\.', "", html)
        html = re.sub(r'<p class="klein neben">\s*</p>\n?', "", html)
    if "stunde.html" not in SEITEN:  # „Alle Stunden“ zeigte sonst doppelt auf alle/
        html = re.sub(r'<li><a href="(\.\./)*alle/">Alle Stunden</a></li>', "", html)
    html = re.sub(r'<meta name="claude:search"[^>]*>\n?', "", html)
    if re.search(r"Entwurf|Prototyp", html):
        for z in html.splitlines():
            if re.search(r"Entwurf|Prototyp", z):
                print("  Achtung, Entwurfswort in", ort, ":", z.strip()[:120])
    return html


KALENDER_LADEN = r"""  /* Portal-Fassung: Daten live aus kalender.json und projects.json (wie bisher assets/js/kalender.js), nichts eingefroren */
  var ROOT = document.body.getAttribute("data-root") || "../";
  var sicher = function (p) { return typeof p === "string" && /^[a-z0-9][a-z0-9\-_\/]*\/$/i.test(p) && p.indexOf("..") < 0 ? p : ""; };
  function holen(u, fertig, fehler) {
    var x = new XMLHttpRequest();
    x.open("GET", ROOT + u);
    x.onload = function () {
      if (x.status < 200 || x.status >= 300) return fehler();
      var d; try { d = JSON.parse(x.responseText); } catch (e) { return fehler(); }
      fertig(d);
    };
    x.onerror = fehler;
    x.send();
  }
  function stundenTitel(t) {
    ["Die Zelle – ", "Gesundheit – Krankheit – ", "Der Hundezuchtverein – "].forEach(function (w) { if (t.indexOf(w) === 0) t = t.slice(w.length); });
    return t.replace(/ – /g, ": ").replace(/^Stunde \d+: /, "");
  }
  function laden(weiter) {
    var fehler = function () { var z = $("kal-naechste"); if (z) z.textContent = "Der Kalender konnte gerade nicht geladen werden. Lade die Seite später noch einmal."; };
    holen("kalender.json", function (kal) {
      holen("projects.json", function (proj) {
        proj = Object.prototype.toString.call(proj) === "[object Array]" ? proj : (proj.projects || []);
        var material = {};
        proj.forEach(function (p) {
          var pfad = sicher(p.path);
          if (!pfad) return;
          material[pfad] = { t: stundenTitel(p.title || ""), art: p.type || "", url: ROOT + pfad,
            lesen: /pr[äa]sentation/i.test(p.type || "") ? ROOT + pfad + "?ansicht=lesen" : "" };
        });
        weiter({ lerngruppen: kal.lerngruppen || [], eintraege: kal.eintraege || [], frei: kal.frei || [], material: material });
      }, fehler);
    }, fehler);
  }
"""


def skript_anpassen(js, name=""):
    js = js.replace(": Lernportal (Entwurf 5)", ": Lernportal")
    if name == "material.js":
        for alt, neu in (('document.querySelectorAll(".kachel[data-feld]")', 'document.querySelectorAll(".kachel[data-feld], .zeile[data-feld]")'),
                         ('kacheln[q].className = "kachel" + (kacheln[q] === k ? " aktiv" : "");',
                          'kacheln[q].className = kacheln[q].className.replace(/ aktiv\\b/g, "") + (kacheln[q] === k ? " aktiv" : "");'),
                         ('for (var q = 0; q < kacheln.length; q++) kacheln[q].className = "kachel";',
                          'for (var q = 0; q < kacheln.length; q++) kacheln[q].className = kacheln[q].className.replace(/ aktiv\\b/g, "");')):
            assert alt in js, "material.js: " + alt
            js = js.replace(alt, neu)
    if name == "kalender.js":
        alt = """  var quelle = $("kal-daten");
  if (!quelle) return;
  var daten = JSON.parse(quelle.textContent);
"""
        assert alt in js, "kalender.js: Datenblock nicht gefunden"
        js = js.replace(alt, KALENDER_LADEN + "  laden(function (daten) {\n", 1)
        js = js.rstrip()
        assert js.endswith("})();")
        js = js[:-len("})();")] + "  });\n})();\n"
        z = """      if (m.art) k.appendChild(neu("p", "kal-g-art klein neben", m.art));"""
        assert z in js
        js = js.replace(z, z + """
      if (m.lesen) { var lp = neu("p", "kal-g-art klein"), l = neu("a", "", "Nachlesen"); l.href = m.lesen; lp.appendChild(l); k.appendChild(lp); }""")
        js = js.replace("Daten stehen in #kal-daten (aus kalender.json und projects.json).", "Daten live aus kalender.json und projects.json.")
    js = js.replace("/* Entwurf 5 Garden:", "/* Garden (Portal-Fassung aus Entwurf 5, geschrieben von tools/garden-uebernehmen.py):", 1)
    # Daten liegen im Portal in daten/ an der Wurzel; Pfad relativ zum Skript (assets/garden/)
    js = js.replace('x.open("GET", "daten/erdbeben.json");',
                    'x.open("GET", BASIS + "../../daten/erdbeben.json");')
    if "BASIS +" in js and "var BASIS" not in js:
        js = js.replace('"use strict";',
                        '"use strict";\n  /* Portal-Fassung: Pfade relativ zu diesem Skript (assets/garden/) */\n'
                        '  var BASIS = (document.currentScript && document.currentScript.src || "").replace(/[^\\/]*$/, "");', 1)
    return js


def uebersicht():
    """werkzeuge/index.html: Rahmen (Kopf, Fuß) aus der ersten übernommenen Seite, eigener Hauptteil."""
    vorlage = open(os.path.join(WURZEL, "werkzeuge", UEBERSICHT[0][1][0][0], "index.html"), encoding="utf-8").read()
    kopf, rest = vorlage.split('<main id="inhalt"', 1)
    fuss = rest[rest.index("</main>") + len("</main>"):]
    fuss = re.sub(r'<script src="[^"]*werkzeuge(-mehr)?\.js"[^>]*></script>\n?', "", fuss)
    def hoch(t):  # Pfade eine Ebene höher (werkzeuge/x/ -> werkzeuge/)
        return re.sub(r'\b(href|src)="\.\./\.\./', r'\1="../', t)
    kopf, fuss = hoch(kopf), hoch(fuss)
    kopf = re.sub(r"<title>[^<]*</title>", "<title>Werkzeuge zum Ausprobieren</title>", kopf)
    kopf = re.sub(r'<meta name="description" content="[^"]*">',
                  '<meta name="description" content="Werkzeuge für Biologie und Geografie zum Ausprobieren: messen, zeichnen, vermessen, Quellen prüfen.">', kopf)
    kopf = re.sub(r'<script src="[^"]*werkzeuge(-mehr)?\.js"[^>]*></script>\n?', "", kopf)
    gruppen, alt = "", ""
    for i, (gruppe, eintraege) in enumerate(UEBERSICHT):
        karten = "".join(
            '<li><a class="lab-g-karte" href="%s/"><span class="lab-g-titel">%s</span>'
            '<span class="lab-g-tags">%s</span></a></li>' % (o, t, f) for o, t, f, _ in eintraege)
        gruppen += ('<section class="abschnitt rahmen" aria-labelledby="h-g%d">\n'
                    '  <div class="abschnitt-kopf"><h2 id="h-g%d">%s</h2></div>\n'
                    '  <ul class="lab-g-liste">%s</ul>\n</section>\n') % (i, i, gruppe, karten)
        alt += "".join('<li><a href="../labor/%s/">%s</a></li>' % (l, t) for _, t, _, l in eintraege)
    if VERLINKT:
        alt_teil = ""
    else:
        alt_teil = ('<section class="abschnitt rahmen" aria-labelledby="h-alt">\n  <div class="abschnitt-kopf"><h2 id="h-alt">Die bisherigen Fassungen</h2>'
                    '<p class="mass">Die Werkzeuge gibt es weiter im Labor, im bisherigen Aussehen.</p></div>\n  <ul class="klein">' + alt + '</ul>\n</section>\n')
    main = """<main id="inhalt" class="lab-g">
<section class="titel rahmen" aria-labelledby="h-wz">
  <div class="titel-text">
    <div><h1 id="h-wz">Werkzeuge zum Ausprobieren</h1>
      <p class="lead" style="margin-top:1.25rem">Hier misst, zeichnest und vermisst du selbst. Deine Eingaben bleiben auf diesem Gerät.</p><p class="mass" style="margin-top:1rem">Niveau der Aufgaben: ●○○ Mindest, ●●○ Regel, ●●● Erweiterung. Alle Texte kannst du dir vorlesen lassen.</p></div>
  </div>
</section>
""" + gruppen + alt_teil + """</main>"""
    html = kopf + main + fuss
    os.makedirs(os.path.join(WURZEL, "werkzeuge"), exist_ok=True)
    open(os.path.join(WURZEL, "werkzeuge", "index.html"), "w", encoding="utf-8").write(html)
    print("Seite werkzeuge/ (Übersicht)")


def git_bytes(pfad):
    return subprocess.run(["git", "-C", WURZEL, "show", REF + ":" + ENTWURF + pfad],
                          check=True, capture_output=True).stdout


def filme():
    """filme/<name>/: je ein Blender-Film mit Namen und Aufgaben aus den Fachseiten des Entwurfs, dazu filme/ als Übersicht."""
    vorlage = git_show("werkzeug-reaktion.html")
    kopf, rest = vorlage.split('<main id="inhalt"', 1)
    fuss = rest[rest.index("</main>") + len("</main>"):]
    fuss = re.sub(r'<script src="werkzeuge(-mehr)?\.js"[^>]*></script>\n?', "", fuss)
    kopf = re.sub(r'<script src="werkzeuge(-mehr)?\.js"[^>]*></script>\n?', "", kopf)
    karten = []
    for name, (quelle, hid, (fach_ord, fach, einordnung), skripte) in FILME.items():
        html = git_show(quelle)
        m = re.search(r'<section class="abschnitt rahmen" aria-labelledby="%s">(.*?)</section>' % hid, html, re.S)
        inhalt = m.group(1)
        k = re.match(r'<div class="abschnitt-kopf"><h2 id="[^"]*">(.*?)</h2><p class="mass">(.*?)</p></div>', inhalt)
        titel, lead = k.group(1), k.group(2)
        inhalt = inhalt[k.end():]
        sk = "".join('<script src="%s" defer></script>' % x for x in skripte)
        main = ('<main id="inhalt">\n<section class="titel rahmen" aria-labelledby="h-film">\n'
                '  <p class="klein neben"><a href="biologie.html">%s</a>, %s, Film zum Anschauen</p>\n'
                '  <div class="titel-text"><div><h1 id="h-film">%s</h1><p class="lead" style="margin-top:1.25rem">%s</p></div></div>\n'
                '</section>\n<section class="abschnitt rahmen" aria-label="Film und Aufgaben">%s</section>\n'
                '<p class="rahmen klein neben">Alle Filme: <a href="#FILME">Filme zum Anschauen</a></p>\n</main>\n%s') % (
                    fach, einordnung, titel, lead, inhalt, sk)
        main = main.replace('href="biologie.html">Geografie', 'href="geografie.html">Geografie')
        seite = kopf + main + fuss
        seite = re.sub(r"<title>[^<]*</title>", "<title>%s</title>" % re.sub("<[^>]+>", "", titel), seite)
        seite = re.sub(r'<meta name="description" content="[^"]*">',
                       '<meta name="description" content="%s">' % re.sub("<[^>]+>", "", lead), seite)
        ort = "filme/%s/" % name
        seite = umbiegen(seite, ort).replace('href="#FILME"', 'href="../"')
        os.makedirs(os.path.join(WURZEL, ort), exist_ok=True)
        open(os.path.join(WURZEL, ort, "index.html"), "w", encoding="utf-8").write(seite)
        start = re.search(r'poster="[^"]*?(bilder/[^"]+)"', seite).group(1)
        karten.append('<li><a class="lab-g-karte" href="%s/"><img src="../assets/garden/%s" width="960" height="540" alt="" loading="lazy">'
                      '<span class="lab-g-titel">%s</span><span class="lab-g-tags">%s, %s</span></a></li>'
                      % (name, start, re.sub("<[^>]+>", "", titel), fach, einordnung))
        print("Seite", ort)
    # Übersicht
    main = ('<main id="inhalt" class="lab-g">\n<section class="titel rahmen" aria-labelledby="h-fi">\n'
            '  <div class="titel-text"><div><h1 id="h-fi">Filme zum Anschauen</h1><p class="lead" style="margin-top:1.25rem">'
            'Kurze Filme ohne Ton. Die Namen erscheinen im Bild. Mit dem Regler steuerst du den Film selbst.</p></div></div>\n'
            '</section>\n<section class="abschnitt rahmen" aria-label="Alle Filme"><ul class="lab-g-liste fi-liste">%s</ul></section>\n</main>\n') % "".join(karten)
    seite = kopf + main + fuss
    seite = re.sub(r"<title>[^<]*</title>", "<title>Filme zum Anschauen</title>", seite)
    seite = re.sub(r'<meta name="description" content="[^"]*">',
                   '<meta name="description" content="Eigene Filme für Biologie und Geografie: Erdinneres, Jahreszeiten, Plattentektonik, Synapse.">', seite)
    seite = umbiegen(seite, "filme/")
    seite = seite.replace('src="../assets/garden/bilder/', 'src="../assets/garden/bilder/')
    open(os.path.join(WURZEL, "filme", "index.html"), "w", encoding="utf-8").write(seite)
    print("Seite filme/ (Übersicht)")


def uebungen_uebersicht():
    """uebungen/index.html: alle übernommenen Übungen nach Fach und Klasse."""
    vorlage = open(os.path.join(WURZEL, "werkzeuge", "index.html"), encoding="utf-8").read()
    kopf, rest = vorlage.split('<main id="inhalt"', 1)
    fuss = rest[rest.index("</main>") + len("</main>"):]
    kopf = re.sub(r"<title>[^<]*</title>", "<title>Übungen und Lernmodule</title>", kopf)
    if VERLINKT:
        kopf = re.sub(r'<meta name="robots" content="noindex">\n?', "", kopf)
    kopf = re.sub(r'<meta name="description" content="[^"]*">',
                  '<meta name="description" content="Übungen und Lernmodule für Biologie und Geografie mit Selbstkontrolle.">', kopf)
    gruppen = {}
    for k in UEBUNGEN:
        u = uebungen()[k]
        gruppen.setdefault((u["fach"], int(re.sub(r"\D", "", u["klasse"]))), []).append(u)
    teile = []
    for i, ((fach, klasse), liste) in enumerate(sorted(gruppen.items())):
        karten = "".join('<li><a class="lab-g-karte" href="%s/"><span class="lab-g-titel">%s</span><span class="lab-g-tags">%s</span></a></li>'
                         % (u["kennung"], u["titel"], u["typ"]) for u in liste)
        teile.append('<section class="abschnitt rahmen" aria-labelledby="h-u%d">\n  <div class="abschnitt-kopf"><h2 id="h-u%d">%s, Klasse %d</h2></div>\n'
                     '  <ul class="lab-g-liste">%s</ul>\n</section>\n' % (i, i, fach, klasse, karten))
    main = ('<main id="inhalt" class="lab-g">\n<section class="titel rahmen" aria-labelledby="h-ue">\n'
            '  <div class="titel-text"><div><h1 id="h-ue">Übungen und Lernmodule</h1><p class="lead" style="margin-top:1.25rem">'
            'Hier übst du allein oder zu zweit. Du prüfst deine Antworten selbst. Deine Eingaben bleiben auf diesem Gerät.</p></div></div>\n'
            '</section>\n%s</main>') % "".join(teile)
    open(os.path.join(WURZEL, "uebungen", "index.html"), "w", encoding="utf-8").write(kopf + main + fuss)
    print("Seite uebungen/ (Übersicht)")


WEITER = """<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Weiterleitung</title>
<meta http-equiv="refresh" content="0; url=%(z)s">
<link rel="canonical" href="%(z)s">
<meta name="robots" content="noindex">
%(daten)s</head>
<body>
<p>Diese Seite ist umgezogen: <a href="%(z)s">weiter zur neuen Adresse</a>.</p>
</body>
</html>
"""


def weiterleitung(alt_ordner, neu_ordner):
    """Alte index.html durch eine Weiterleitung ersetzen. Die Begriffe (lp-spiel-daten) bleiben in der Datei,
    weil die Begriffe-Seite und tools/check.py sie unter der alten Adresse lesen."""
    datei = os.path.join(WURZEL, alt_ordner, "index.html")
    alt = open(datei, encoding="utf-8").read()
    m = re.search(r'<script[^>]*id="lp-spiel-daten"[^>]*>.*?</script>', alt, re.S)
    z = os.path.relpath(os.path.join(WURZEL, neu_ordner), os.path.join(WURZEL, alt_ordner)).replace(os.sep, "/") + "/"
    open(datei, "w", encoding="utf-8").write(WEITER % {"z": z, "daten": (m.group(0) + "\n") if m else ""})


def verlinken():
    """Etappe 5: alte Adressen leiten weiter, Labor und Fachseiten zeigen auf die neuen Seiten. Menü und Startseite bleiben."""
    if not VERLINKT:
        return
    labor = {}
    for _, eintraege in UEBERSICHT:
        for ordner, _, _, alt in eintraege:
            labor[alt] = ordner
            weiterleitung("labor/%s/" % alt, "werkzeuge/%s/" % ordner)
    for k in UEBUNGEN:
        weiterleitung(uebungen()[k]["pfad"], "uebungen/%s/" % k)
    print("Weiterleitungen:", len(labor), "Labor,", len(UEBUNGEN), "Übungen")
    # Labor-Übersicht: Karten der übernommenen Werkzeuge direkt auf die neue Seite, Hinweis oben
    p = os.path.join(WURZEL, "labor", "index.html")
    h = open(p, encoding="utf-8").read()
    h = re.sub(r'<a href="([a-z-]+)/">', lambda m: '<a href="../werkzeuge/%s/">' % labor[m.group(1)] if m.group(1) in labor else m.group(0), h)
    hinweis = ('<p class="kasten" id="garden-hinweis">Die meisten Werkzeuge sind fertig und haben jetzt eine eigene Seite: '
               '<a href="../werkzeuge/">Werkzeuge zum Ausprobieren</a>. Dazu gibt es <a href="../filme/">Filme</a> und '
               '<a href="../uebungen/">Übungen</a>. Hier bleiben die Prototypen, die noch in Arbeit sind.</p>')
    if 'id="garden-hinweis"' not in h:
        h = h.replace("<h1>Labor: Prototypen</h1>", "<h1>Labor: Prototypen</h1>\n" + hinweis, 1)
    open(p, "w", encoding="utf-8").write(h)
    # Fachseiten: Abschnitt „Selbst ausprobieren“ vor „Aktuell“
    for fach, gruppe in (("biologie", "h-g0"), ("geografie", "h-g1")):
        p = os.path.join(WURZEL, fach, "index.html")
        h = open(p, encoding="utf-8").read()
        if 'id="fach-selbst"' in h or 'class="fach-hero"' in h:
            continue
        name = fach.capitalize()
        block = ('<section class="section" id="fach-selbst" aria-labelledby="h-selbst">\n'
                 '        <h2 id="h-selbst">Selbst ausprobieren</h2>\n        <div class="group">\n' + "".join(
                     '          <a class="row" href="%s"><span class="row-main"><span class="row-title">%s</span><span class="row-meta">%s</span></span>'
                     '<span class="row-chev" data-icon="chevron" data-size="20" aria-hidden="true"></span></a>\n' % x for x in (
                         ("../werkzeuge/#" + gruppe, "Werkzeuge", "Messen, simulieren, zeichnen, auch an der Tafel"),
                         ("../filme/", "Filme", "Kurze Filme ohne Ton, mit Namen im Bild und Aufgaben"),
                         ("../uebungen/", "Übungen und Lernmodule", "Allein oder zu zweit üben, Antworten selbst prüfen"))) +
                 '        </div>\n      </section>\n      ')
        h = h.replace('<section class="section" id="fach-aktuell"', block + '<section class="section" id="fach-aktuell"', 1)
        open(p, "w", encoding="utf-8").write(h)
    print("Labor-Übersicht und Fachseiten verlinkt")


def pruefen():
    fehler = 0
    for ort in list(SEITEN.values()) + ["werkzeuge/", "filme/", "uebungen/"] + ["filme/%s/" % n for n in FILME]:
        if not os.path.isfile(os.path.join(WURZEL, ort, "index.html")):
            print("Fehlt Seite:", ort); fehler += 1; continue
        datei = os.path.join(WURZEL, ort, "index.html")
        html = open(datei, encoding="utf-8").read()
        for href in re.findall(r'\b(?:href|src)="([^"#?]*)', html):
            if not href or re.match(r"^(https?:|mailto:|data:|'|\{)", href):
                continue
            z = os.path.normpath(os.path.join(WURZEL, ort, href))
            if not (os.path.isfile(z) or os.path.isfile(os.path.join(z, "index.html"))):
                print("Fehlt:", ort, "->", href)
                fehler += 1
    print("Links geprüft:", "alle vorhanden" if not fehler else "%d fehlen" % fehler)
    return fehler


def main():
    if "--pruefen" in sys.argv:
        sys.exit(1 if pruefen() else 0)
    for e, p in SKRIPTE.items():
        js = skript_anpassen(git_show(e), e)
        open(os.path.join(WURZEL, "assets/garden", p), "w", encoding="utf-8").write(js)
        print("Skript", p)
    for e, p in KOPIEN.items():
        os.makedirs(os.path.dirname(os.path.join(WURZEL, p)), exist_ok=True)
        open(os.path.join(WURZEL, p), "w", encoding="utf-8").write(git_show(e) + NACHTRAG.get(e, ""))
        print("Datei", p)
    for e, ort in SEITEN.items():
        os.makedirs(os.path.join(WURZEL, ort), exist_ok=True)
        html = git_show(e)
        if e in LIVE:
            regel = LIVE[e]
            for muster, ersatz in regel["weg"]:
                html, n = re.subn(muster, ersatz, html, count=1, flags=re.S)
                assert n == 1, e + ": eingefrorene Inhalte nicht gefunden: " + muster[:60]
            body = '<body data-root="%s"' % ("../" * ort.count("/") or "./")
            if regel.get("neu"):  # Bedienskript gibt es im Entwurf nicht: live.js vor </main> einfügen
                body += ' data-live="%s"' % regel["name"]
                html = html.replace("</main>\n", '</main>\n<script src="live.js" data-danach="%s" defer></script>\n' % regel["live"], 1)
            elif regel.get("live"):
                body += ' data-live="%s"' % regel.get("name", regel["live"][:-3])
                html, n = re.subn(r'<script src="%s" defer></script>' % re.escape(regel["live"]),
                                  '<script src="live.js" data-danach="%s" defer></script>' % regel["live"], html)
                assert n == 1, e + ": Bedienskript nicht gefunden"
            if regel.get("name") == "fach":
                # Themenfelder direkt unter den Kopf: Wer sein Material sucht, muss nicht an den Schaustücken vorbei scrollen
                m = re.search(r'<section class="abschnitt rahmen ohne-linie" aria-labelledby="h-themen">.*?</section>\n', html, re.S)
                html = html[:m.start()] + html[m.end():]
                k = html.index("</section>", html.index('class="fach-hero"')) + len("</section>\n")
                html = html[:k] + "\n" + m.group(0) + html[k:]
            html = html.replace("<body>", body + ">", 1)
        if e.startswith("uebung-"):
            html = relativ_aufloesen(html, uebungen()[e[len("uebung-"):-len(".html")]]["pfad"])
            html = stile_begrenzen(html)
        open(os.path.join(WURZEL, ort, "index.html"), "w", encoding="utf-8").write(umbiegen(html, ort))
        print("Seite", ort)
    uebersicht()
    filme()
    uebungen_uebersicht()
    verlinken()
    for b in sorted(BILDER):
        z = os.path.join(WURZEL, "assets/garden", b)
        os.makedirs(os.path.dirname(z), exist_ok=True)
        open(z, "wb").write(git_bytes(b))
        print("Bild", "assets/garden/" + b)
    sys.exit(1 if pruefen() else 0)


if __name__ == "__main__":
    main()
