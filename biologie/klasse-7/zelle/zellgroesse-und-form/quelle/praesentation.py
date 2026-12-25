#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Zellgröße und Form. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

STIL = """
.gr-raetsel { margin: 0; padding: 0; list-style: none; counter-reset: r; }
.pr-folie .gr-raetsel li { position: relative; max-width: none; margin: 0 0 8px; padding: 9px 16px 9px 56px; background: rgba(255, 255, 255, .09); font-size: 24px; line-height: 1.3; }
.pr-folie .gr-raetsel li::before { display: block; counter-increment: r; content: counter(r); position: absolute; left: 18px; top: 9px; width: auto; height: auto; background: none; font-weight: 700; color: var(--color-sonne); }
.gr-strahl { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); border-top: 5px solid var(--color-ink); }
.gr-strahl > div { padding: 8px 8px 0; border-left: 3px solid var(--color-ink); }
.gr-strahl b { display: block; margin-bottom: 8px; font-size: 21px; }
.gr-strahl .ub-ziel { display: block; min-height: 190px; }
.gr-strahl .ub-karte { width: 100%; margin: 0 0 6px; }
.gr-uebung .ub-karte { padding: 4px 10px; font-size: 18px; line-height: 1.2; }
.gr-link { display: block; max-width: 760px; padding: 20px 26px; background: var(--color-paper-2); font-size: 24px; color: var(--color-ink); }
"""
TYPEN = (("Mycoplasma", "0,1–1 µm", 0), ("Bakterium", "1–10 µm", 0), ("rotes Blutkörperchen", "ca. 7 µm", 0), ("Nervenzelle (Zellkörper)", "ca. 20 µm", 1), ("Eizelle (Mensch)", "ca. 120 µm", 2), ("Pantoffeltierchen", "ca. 200 µm", 2), ("Muskelzelle", "mehrere cm", 4), ("Straußenei (Zelle)", "ca. 15 cm", 4))
STUFEN = ("0,1–10 µm", "10–100 µm", "100–1000 µm", "1–10 mm", "1–20 cm")
FOLGE = (4, 0, 7, 2, 6, 1, 5, 3)

FOLIEN = [
    titel(R.PHASE, "Zellgröße und Form", "Vom Bakterium bis zum Straußenei", R.FOTOS.figur("strausseneier", "Mehrere große, helle Straußeneier auf trockenem Boden", "Straußeneier.", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:84px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Unsichtbares sichtbar machen", auftrag(1, "<b>Nenne</b> das Alltagsgerät aus der Hausaufgabe, das Unsichtbares sichtbar macht. Schreibe es in dein Heft.", "●○○ D") + R.VORLESEN),

    folie("Impuls", kopfzeile("Impuls", 3, "alle"), "Wer bin ich?", '<ol class="gr-raetsel">' + "".join('<li class="pr-schritt" data-s="%d">%s</li>' % (i + 1, t) for i, t in enumerate(("Ich wurde im Jahr 1665 entdeckt.", "Es wird streng reguliert, was ich aufnehme und abgebe.", "In mir herrscht klare Arbeitsteilung.", "Ich bin zwischen 1/1000 und 70 Millimeter groß.", "Von mir gibt es mehrere Hundert verschiedener Typen.", "Im Menschen gibt es ca. 10 bis 100 Billionen von mir.", "Ich bin die kleinste Baueinheit aller Lebewesen."))) + '</ol>' +
          '<p style="margin:16px 0 0;font-size:24px">Gruppen von mir, die die gleiche Aufgabe erfüllen, nennt man %s</p><p class="pr-tipp">Wer bin ich? Sprecht in der Klasse.</p>' % R.luecke("Gruppe von Zellen", 220), "ge-dicht pr-dunkel", "data-aufbau data-einfach"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Welche Frage stellt sich euch?"]),

    folie("Aufgaben", kopfzeile("Erarbeitung", 10, "zu zweit, Arbeitsblatt"), "Zellen nach ihrer Größe ordnen", R.zwei(auftrag(1, "<b>Ordne</b> die acht Zelltypen aus M1 nach ihrer Größe in die Tabelle ein.", "●○○ D") + auftrag(2, "<b>Beschreibe</b> für eine selbst gewählte Zelle aus M1, wie ihre Form zu ihrer Aufgabe passt.", "●●○ E") + auftrag(3, "<b>Rechne</b> um: Ein Bakterium ist im Durchschnitt 5 Mikrometer groß. Wie viele Bakterien passen nebeneinander in einen Millimeter? <b>Erläutere</b> deinen Rechenweg.", "●●○ E") +
          '<p class="pr-hilfe"><b>Tipp:</b> 1 Millimeter = 1000 Mikrometer. 1 Mikrometer = 1 µm.</p>', R.foto("pantoffeltier", "Pantoffeltierchen unter dem Mikroskop", "Pantoffeltierchen, ca. 200 µm") + R.nachweis("pantoffeltier"), "minmax(0,1fr) 315px"), "ge-dicht"),

    folie("Größenstrahl", kopfzeile("Sicherung, Größenstrahl", 6, "alle"), "Der Größenstrahl", '<div data-ablegen class="gr-uebung">' + auftrag(1, "<b>Ordne</b> die acht Zelltypen nach ihrer Größe in den Größenstrahl ein. Achtung: Einheiten umrechnen!", "●○○ D") + '<p class="pr-tipp" style="margin:0 0 10px">1 mm = 1000 µm, 1 cm = 10 mm</p><div class="gr-strahl">' +
          "".join('<div><b>%s</b>%s</div>' % (s, R.ziel("|".join(n for n, _, k in TYPEN if k == i), "Feld " + s, viele=True)) for i, s in enumerate(STUFEN)) + '</div><div class="ub-vorrat">' + "".join(R.karte("%s<br>%s" % TYPEN[i][:2], TYPEN[i][0]) for i in FOLGE) + '</div>' + R.knoepfe(False) + '</div>', "ge-dicht"),

    R.merksatz(4, "erst selbst, dann am Board", "Zellen sind unterschiedlich {groß} und unterschiedlich {geformt}, weil ihr {Aufbau} zu ihrer {Funktion} passt.", ("Funktion", "Farbe", "groß", "Aufbau", "alt", "geformt"), vorn=R.FRAGE + auftrag(1, "<b>Formuliere</b> zuerst selbst im Heft: Zellen sind unterschiedlich …", "●●○ E"), niveau="●○○ D").replace('<span class="pr-nr">1</span><span><b>Ergänze</b> den', '<span class="pr-nr">2</span><span><b>Ergänze</b> danach den').replace('data-ok="groß"', 'data-ok="groß|geformt"').replace('data-ok="geformt"', 'data-ok="geformt|groß"'),

    folie("Nervenzelle", kopfzeile("Vertiefung, Nervenzelle", 8, "allein"), "Nervenzelle: nur eine Zelle?", R.zwei(auftrag(4, "Zusatz: Eine Nervenzelle hat einen runden Zellkörper von 20 Mikrometer, aber einen bis zu 1 Meter langen Fortsatz. <b>Erläutere</b>, warum man trotzdem von „einer einzigen Zelle“ spricht.", "●●● F") + R.schreib("Eure Antwort", "Ergebnis der Klasse hier eintippen", 150), R.frei(bild(R.GARDEN + "nervenzelle/ganz.webp", 1600, 900, "Eine Nervenzelle: runder Zellkörper mit verzweigten Fortsätzen, ein sehr langer Fortsatz führt weg"), "Zellkörper 20 µm, Fortsatz bis zu 1 m"), "minmax(0,1fr) 600px") + R.nachweis(R.NERVENZELLE), "ge-dicht"),

    folie("Hausaufgabe", kopfzeile("Ausblick", 2, "alle"), "Ausblick und Hausaufgabe", '<p style="margin:0 0 20px;font-size:26px"><b>Nächste Stunde:</b> Mikroskopieren. Wie machen wir Zellen selbst sichtbar?</p>' + auftrag(1, "<b>Schätze</b>: Wie viele deiner Körperzellen bräuchte man, um einen Millimeter aneinanderzureihen?", "●●○ E") +
          '<p class="pr-tipp" style="margin-top:44px"><b>Weiter entdecken (freiwillig):</b> Zoome von einem Millimeter bis zu einem Atom und vergleiche die Größen (englisch, ohne Anmeldung).</p><a class="gr-link" href="https://learn.genetics.utah.edu/content/cells/scale/" target="_blank" rel="noopener noreferrer"><b>Cell Size and Scale</b><br>Genetic Science Learning Center, University of Utah: Regler zum Zoomen von Zellen bis zu Atomen</a><p class="pr-tipp">Der Link öffnet eine externe Seite in einem neuen Tab. Inhalte und Datenschutz dieser Seite liegen nicht beim Lernportal.</p>'),

    R.ich_kann(2, ("Ich kann Zellen nach ihrer Größe <b>ordnen</b> und Einheiten <b>umrechnen</b>.", "Ich kann <b>beschreiben</b>, wie die Form einer Zelle zu ihrer Aufgabe passt.", "Ich kann <b>erläutern</b>, warum eine Nervenzelle trotz ihrer Länge nur eine Zelle ist.")),
]

R.zeige("zellgroesse-und-form", "Zellgröße und Form (Bio 7)", "Präsentation Biologie Klasse 7: Warum Zellen unterschiedlich groß und unterschiedlich geformt sind.", FOLIEN, STIL)
