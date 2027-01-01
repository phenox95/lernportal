#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Zellmodell und Euglena. Schreibt ../praesentation/index.html
Schulbuchbilder (Die Zelle, S. 47 und 48) liegen in ../praesentation/ und bleiben mit Quelle am Bild."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

STIL = """
.eu-weg { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 18px; }
.eu-weg .pr-schritt { display: block; margin: 0; padding: 18px 24px; background: var(--color-paper-2); font-size: 23px; line-height: 1.35; }
.eu-weg b { display: block; font-size: 26px; }
.eu-form { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 10px; }
.eu-form img { display: block; width: 100%; height: 104px; object-fit: cover; }
.eu-m2 { padding: 8px; background: #fff; }
.eu-m2 img { display: block; width: 100%; height: auto; }
.eu-namen { display: block; width: 100%; height: auto; }
.eu-felder { display: grid; grid-gap: 14px; margin: 4px 0 12px; }
.eu-felder b { display: block; margin-bottom: 6px; font-size: 20px; }
.eu-felder .ub-ziel { display: block; }
.eu-felder .ub-karte { margin: 0 6px 6px 0; }
.eu-uebung .ub-karte { min-height: 42px; padding: 4px 12px; font-size: 20px; }
.ub-jz { font-size: 21px; }
.ub-jz .ub-aussage { padding: 3px 0; }
.ub-jz .ub-aussage button { min-height: 38px; }
"""
FOTO = '<img src="buch-euglena-foto.webp" width="680" height="640" alt="Mikroskopbild: ein grünes, spindelförmiges Lebewesen">'
FOTOQ = "Foto: Schulbuch Die Zelle, S. 48, Abb. 04 A"
M2 = '<div class="eu-m2"><img src="m2-euglena-entwurf.webp" width="1740" height="870" alt="M2, Entwurf einer Euglena: tropfenförmige Zelle mit Zellmembran, Zellkern, Mitochondrium und Chloroplasten"></div>'
M2Q = "M2: Schema einer Euglena (Entwurf), eigene Zeichnung"
SCHEMA = R.buch("Schema aus dem Buch", '<img src="buch-euglena-schema.webp" width="725" height="665" alt="Schema der Euglena mit Namen: Geißel, Augenfleck, lichtempfindliche Stelle, pulsierendes Bläschen, Stärkekorn, Zellkern, Zellplasma, Chloroplast, Zellmembran" style="max-height:560px;width:auto;margin:0 auto">', "Schulbuch Die Zelle, S. 48, Abb. 04 B")
PANTOFFEL = R.buch("Pantoffeltierchen im Buch", '<img src="buch-pantoffeltierchen.webp" width="1000" height="757" alt="Pantoffeltierchen: Foto und Schema mit Namen" style="max-height:560px;width:auto;margin:0 auto">', "Schulbuch Die Zelle, S. 47, Abb. 03 A und B")
FORM = '<div class="eu-form ub-raster-3">' + "".join(R.FOTOS.img("euglena-%d" % i, "Euglena unter dem Mikroskop, Form %d" % i) for i in (1, 2, 3)) + '</div>'
M1 = ("Die <b>Euglena</b> (Augentierchen) lebt in Teichen und Pfützen. Sie besteht aus nur 1 Zelle und ist etwa 0,05 mm lang.", "Die Euglena hat einen Zellkern und Mitochondrien. Sie hat auch Chloroplasten und stellt im Licht Traubenzucker her. Eine feste Zellwand hat sie nicht. Eine biegsame Hülle umgibt die Zelle. Deshalb kann die Euglena ihre Form verändern. Ein pulsierendes Bläschen pumpt Wasser aus der Zelle. Alle Teile liegen im Zellplasma.",
      "Eine lange Geißel schiebt die Euglena durch das Wasser. Mit dem roten Augenfleck erkennt sie Licht. Sie schwimmt zum Licht. Im Dunkeln kann sie gelöste Nährstoffe aus dem Wasser aufnehmen.")
TEILE = (("Zellkern", True, True), ("Chloroplasten", True, True), ("Zellwand", False, False), ("Geißel", True, False), ("Augenfleck", True, False), ("pulsierendes Bläschen", True, False))


def namen():
    """Foto der Euglena mit Namen an den Teilen, die man sicher erkennt"""
    d = R.FOTOS.daten["euglena-1"]
    teile = (("Geißel", 139, 115, 260, 60, "start"), ("Augenfleck", 203, 342, 60, 440, "start"), ("Chloroplasten", 480, 440, 560, 250, "start"))
    return '<svg class="eu-namen" viewBox="0 0 %d %d" role="img" aria-label="Foto einer Euglena mit Namen: Geißel, Augenfleck, Chloroplasten"><image href="%s" width="%d" height="%d"/><g font-family="Andika, sans-serif" font-size="34" font-weight="700" fill="#1b241d">%s</g></svg>' % (
        d["w"], d["h"], R.FOTOS.src("euglena-1"), d["w"], d["h"], "".join('<path d="M%d %dL%d %d" stroke="#1b241d" stroke-width="3"/><circle cx="%d" cy="%d" r="5"/><text x="%d" y="%d" text-anchor="%s" stroke="#fff" stroke-width="7" paint-order="stroke" stroke-linejoin="round">%s</text>' % (x, y, a + 20, b + (8 if b < y else -30), x, y, a, b, w, n) for n, x, y, a, b, w in teile))


def felder(liste, hoch):
    return '<div class="eu-felder ub-voll" style="grid-template-columns:repeat(%d,minmax(0,1fr))">' % len(liste) + "".join('<div><b>%s</b>%s</div>' % (n, R.ziel("|".join(k), n, "min-height:%dpx" % hoch, viele=True)) for n, k in liste) + '</div>'


FOLIEN = [
    titel(R.PHASE, "Zellmodell und Euglena", "Unser Modell auf dem Prüfstand", R.FOTOS.figur("teich", "Ein Teich mit Seerosenblättern", "Ein Tropfen Teichwasser ist voller Leben.", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:84px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Was weißt du noch?", auftrag(1, "<b>Nenne</b> eine Stärke und eine Schwäche des Zellmodells aus der letzten Stunde.", "●○○ D") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Eine Stärke ist: Das Modell zeigt … · Eine Schwäche ist: Das Modell zeigt nicht …</p>' + R.VORLESEN + R.kurz("Zum Beispiel: Stärke: Man erkennt alle <b>Bestandteile</b>. Schwäche: Das Modell zeigt nicht, wie die Zelle <b>lebt</b>.", "Vorschlag zeigen")),

    folie("Modellkritik", kopfzeile("Anknüpfung, Modellkritik", 6, "alle"), "Eure Zellmodelle auf dem Prüfstand", auftrag("K", "<b>Stelle</b> die wichtigste Kritik an deinem Zellmodell <b>vor</b>.", "●●○ E") + R.schreib("Kritik der Klasse", "Stichworte der Klasse hier eintippen", 170) + R.prueft(("Ein Modell zeigt nur einen Teil der Wirklichkeit.", "Jedes Modell hat Stärken und Grenzen."), "Prüft den Merksatz")),

    folie("Impuls", kopfzeile("Impuls", 0, "alle"), "Schau genau hin", R.zwei('<div class="ze-foto">%s</div>' % FOTO, auftrag(1, "<b>Beschreibe</b>, was du siehst.", "●○○ D") + '<p style="font-size:24px">Mikroskopbild eines Lebewesens aus einem Teich</p><p class="pr-nachweis ge-fest">%s</p>' % FOTOQ, "530px minmax(0,1fr)"), "ge-dicht pr-dunkel"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Passt das zu eurem Zellmodell?", "Welche Frage stellt sich euch?"]),

    folie("Dein Auftrag", kopfzeile("Erarbeitung, Auftrag", 1, "alle"), "Dein Auftrag", '<p style="margin:0 0 20px;font-size:24px">Du prüfst M2, ein Schema der Euglena, wie ein Forscher oder eine Forscherin. Ein Modell ist nur gut, wenn es zum echten Lebewesen passt. Fehlt etwas, verbesserst du das Modell.</p><div class="eu-weg">' +
          "".join('<p class="pr-schritt" data-s="%d"><b>Schritt %d · %s</b>%s</p>' % (i + 1, i + 1, a, b) for i, (a, b) in enumerate((("Prüfen", "So findest du heraus, was M2 richtig zeigt und was fehlt."), ("Erklären", "So verstehst du, wozu die fehlenden Teile gebraucht werden."), ("Verbessern", "So wird aus dem alten Modell ein besseres Modell."), ("Sichern", "So hast du das Wichtigste für die nächste Stunde im Heft.")))) + '</div>', "ge-dicht", "data-aufbau data-einfach"),

    folie("Lesen", kopfzeile("Erarbeitung, Lesen", 4, "allein"), "M1: Die Euglena", auftrag("L", "<b>Lies</b> M1. <b>Markiere</b> in jedem Absatz 1 bis 2 Schlüsselwörter.", "●○○ D") + R.zwei('<div class="gl-zeilen">%s</div>' % "".join("<p>%s</p>" % a for a in M1) + '<p class="pr-tipp">M1: eigener Text. Du darfst dir M1 vorlesen lassen.</p>', '<p class="pr-tipp" style="margin:0 0 8px">Eine Euglena, dreimal fotografiert: Sie ändert ihre Form.</p>' + FORM.replace("ub-raster-3", "").replace('class="eu-form ', 'style="grid-template-columns:minmax(0,1fr)" class="eu-form') + R.nachweis("euglena-1"), "minmax(0,1fr) 300px"), "ge-dicht"),

    folie("Prüfen", kopfzeile("Erarbeitung, Prüfen", 5, "allein"), "M2 prüfen", auftrag("A1", "a) <b>Vergleiche</b> M2 mit M1. <b>Kreuze</b> auf dem Arbeitsblatt an: Hat die Euglena den Bestandteil? Zeigt M2 ihn?", "●○○ E") + auftrag("", "b) <b>Nenne</b> zwei Teile, die in M2 fehlen, obwohl die Euglena sie hat.", "●○○ D") +
          R.zwei(M2 + R.nachweis(M2Q), '<p class="pr-tipp" style="margin:0">Prüft danach hier eure Kreuze:</p>' + R.janein(("Bestandteil", "Euglena hat ihn", "M2 zeigt ihn"), TEILE, "minmax(0,1fr) 180px 180px"), "430px minmax(0,1fr)"), "ge-dicht"),

    folie("Erklären", kopfzeile("Erarbeitung, Erklären und Begründen", 6, "allein, dann zu zweit"), "Wozu braucht die Euglena das?", R.zwei(auftrag("A2", "<b>Erkläre</b>, wozu die Euglena die Geißel und den Augenfleck braucht. Nutze M1.", "●●○ E") + auftrag("A3", "<b>Begründe</b>, ob die Euglena eher einer Pflanzenzelle oder einer Tierzelle gleicht.", "●●○ E–F") +
          '<p class="pr-hilfe"><b>Satzbausteine</b><br>Die Geißel braucht die Euglena, um …<br>Der Augenfleck hilft ihr, …<br>Die Euglena gleicht einer Pflanzenzelle, weil …<br>Sie gleicht einer Tierzelle, weil …</p><p class="pr-hilfe"><b>Wortspeicher:</b> Chlo-ro-plas-ten · Zell-wand · Gei-ßel · Au-gen-fleck · Fo-to-syn-the-se · Ein-zel-ler</p>', namen() + R.nachweis("euglena-1"), "minmax(0,1fr) 560px"), "ge-dicht"),

    folie("Verbessern", kopfzeile("Erarbeitung, Verbessern", 5, "allein"), "Das Modell verbessern", R.zwei(auftrag("A4", "<b>Ändere</b> M2 auf der Kopie (Arbeitsblatt, Seite 2) so, dass es zur echten Euglena passt. <b>Zeichne</b> ein, was fehlt, und <b>beschrifte</b> es.", "●●● F") + '<p class="pr-hilfe" style="margin-bottom:18px"><b>Tipp:</b> Schau in die Liste aus A1. Was hat die Euglena, was M2 nicht zeigt?</p>' +
          auftrag("Z", "<b>Beurteile</b>, ob „Pflanze oder Tier?“ eine passende Frage für die Euglena ist.", "●●● F"), M2 + R.nachweis(M2Q), "minmax(0,1fr) 560px"), "ge-dicht"),

    folie("Am Board", kopfzeile("Sicherung, Modell verbessern", 4, "alle, eine Person am Board"), "Das Modell am Board verbessern", auftrag("S1", "<b>Ergänze</b> am Board mit dem Stift ein fehlendes Teil in M2 und <b>beschrifte</b> es. Die Klasse <b>prüft</b>: Stimmt es? Was fehlt noch?", "●●○ E") +
          R.zwei(M2.replace("eu-m2", "eu-m2 eu-gross"), '<p class="pr-hilfe" style="margin-top:0"><b>Ablauf:</b> Stift an (Taste P). Eine Person kommt nach vorn und zeichnet ein Teil. Sie ruft die nächste Person auf.</p>' + SCHEMA + R.nachweis(M2Q), "760px minmax(0,1fr)"), "ge-dicht"),

    folie("Vergleichen", kopfzeile("Sicherung, Vergleichen", 4, "alle, eine Person am Board"), "Pflanzenzelle, Euglena, Tierzelle", '<div data-ablegen class="eu-uebung">' + auftrag("S2", "<b>Ordne</b> die Karten den Feldern zu. Die Klasse <b>prüft</b> jede Zuordnung und <b>korrigiert</b>.", "●●○ E") +
          felder((("Alle drei Zellen", ("Zellkern", "Zellmembran", "Mitochondrien")), ("Pflanzenzelle und Euglena", ("Chloroplasten",)), ("Nur Pflanzenzelle", ("Zellwand",)), ("Nur Euglena", ("Geißel", "Augenfleck", "pulsierendes Bläschen"))), 200) + '<div class="ub-vorrat">' + "".join(R.karte(w) for w in ("Zellkern", "Chloroplasten", "Geißel", "Zellmembran", "Zellwand", "Augenfleck", "Mitochondrien", "pulsierendes Bläschen")) + '</div>' + R.knoepfe(False) + '</div>', "ge-dicht"),

    folie("Merksatz", kopfzeile("Sicherung, Merksatz", 3, "zu zweit, dann am Board"), "Unser Merksatz", R.FRAGE + auftrag("S3", "<b>Formuliere</b> zu zweit einen Merksatz. Eine Person <b>schreibt</b> ihn am Board ins Feld. Die Klasse <b>prüft</b> ihn.", "●●○ E–F") + R.schreib("Merksatz der Klasse", "Merksatz der Klasse hier eintippen", 76) + R.kurz("<b>Satzbausteine:</b> Ein Modell zeigt nur einen … der Wirklichkeit. · Wir prüfen ein Modell an … und ändern es, wenn …", "Hilfe zeigen") +
          R.prueft(("Der Satz sagt: Ein Modell zeigt nur einen Teil der Wirklichkeit.", "Der Satz sagt: Man prüft ein Modell an neuen Beispielen.", "Der Satz sagt: Man ändert das Modell, wenn es nicht passt.", "Der Satz nennt ein Beispiel, zum Beispiel die Euglena."), "Prüft den Merksatz"), "ge-dicht"),

    folie("Transfer", kopfzeile("Transfer, Prüfen", 4, "alle, eine Person am Board"), "Das Modell am Pantoffeltierchen prüfen", '<div data-ablegen class="eu-uebung">' + auftrag("T1", "<b>Prüfe</b> das Zellmodell der Pflanzenzelle am Pantoffeltierchen. <b>Ordne</b> die Karten zu. Die Klasse <b>korrigiert</b>.", "●●○ E") +
          R.zwei(felder((("Stimmt überein", ("Zellkern", "Zellmembran", "Mitochondrien")), ("Fehlt im Modell", ("Wimpern", "Zellmund", "Nahrungsbläschen", "pulsierendes Bläschen")), ("Zu viel im Modell", ("Zellwand", "Chloroplasten"))), 150), R.foto("pantoffeltier-quer", "Pantoffeltierchen unter dem Mikroskop") + PANTOFFEL + R.nachweis("pantoffeltier-quer"), "minmax(0,1fr) 330px") +
          '<div class="ub-vorrat">' + "".join(R.karte(w) for w in ("Zellkern", "Wimpern", "Zellwand", "Zellmembran", "Zellmund", "Nahrungsbläschen", "Mitochondrien", "pulsierendes Bläschen", "Chloroplasten")) + '</div>' + R.knoepfe(False) + '<div style="height:10px"></div>' + '</div>' + auftrag("T2", "<b>Beurteile</b>: Wie gut passt das Modell? <b>Begründe</b> mündlich.", "●●● F"), "ge-dicht"),

    R.ich_kann(2, ("Ich kann ein Modell an einem neuen Beispiel <b>prüfen</b>.",)),
]

R.zeige("zellmodell-euglena", "Zellmodell und Euglena (Bio 7)", "Präsentation Biologie Klasse 7: Ein Zellmodell an der Euglena prüfen und verbessern.", FOLIEN, STIL)
