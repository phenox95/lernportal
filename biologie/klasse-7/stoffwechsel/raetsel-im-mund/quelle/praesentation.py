#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Stoffwechsel, Stunde 4 „Das Rätsel im Mund“ (Speichel, Stärke, Enzyme). Schreibt ../praesentation/index.html

Der Film zeigt die menschliche Alpha-Amylase aus Messdaten (PDB 3OLD), Technik: tools/enzym-modell/README.md. Gezeigt werden nur die ersten 19 Sekunden,
danach beginnt die Hitze (Thema der Modellseite werkzeuge/enzyme/)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, schritte, selbst, titel  # noqa: E402
from praes_uebung import FRAGE, aussagen, folge, schreib, zwei  # noqa: E402

F = R.FOTOS
FILM = "../../../../../assets/garden/bilder/enzym/"
MODELL = "Film: eigene Rechnung nach Messdaten der Amylase (PDB 3OLD), Farben ausgedacht"
BILDER = {1: ("Die orange Kette schwimmt zum grauen Enzym.", "Die Stärke kommt zur Amylase."),
          2: ("Das Ende der orangen Kette liegt genau in der Spalte des Enzyms.", "Die Stärke passt genau hinein."),
          3: ("Ein kleines gelbes Stück schwimmt weg. Die orange Kette ist kürzer.", "Ein Stück Zucker ist abgeschnitten.")}


def amylase(n):
    return bild("../../bilder/amylase-%d.webp" % n, 820, 604, BILDER[n][0])


STIL = """.rm-gross { display: grid; grid-template-columns: 560px minmax(0, 1fr); grid-gap: 48px; align-items: center; }
.rm-gross img { display: block; width: 560px; height: 420px; object-fit: cover; }
.rm-gross p { margin: 0 0 20px; font-size: 34px; line-height: 1.4; }
.rm-test { margin: 0 0 12px; padding: 0 0 0 32px; font-size: 26px; line-height: 1.35; }
.rm-test li { margin: 0 0 8px; }
.rm-werte { width: 100%; border-collapse: collapse; }
.rm-werte th, .rm-werte td { padding: 9px 8px 9px 0; border-bottom: 1px solid var(--color-rule); text-align: left; font-size: 24px; }
.rm-film video { display: block; width: 100%; height: auto; background: #e4e4d9; }
.sw-druesen { display: block; width: 100%; height: auto; }
.rm-folge .ub-schritt { font-size: 24px; }
.rm-folge img { display: block; width: 100%; height: auto; }
.rm-satz img { display: block; width: 100%; height: auto; }
.rm-satz .pr-schritte li { padding: 9px 0; font-size: 25px; line-height: 1.35; }
.rm-satz .pr-schritte li p { font-size: 25px; }
.rm-malz { display: grid; grid-template-columns: 500px minmax(0, 1fr); grid-gap: 36px; }
.rm-malz img { display: block; width: 500px; height: 348px; }
html.lp-lesen-schmal .pr-folie .rm-gross, html.lp-lesen-schmal .pr-folie .rm-malz { grid-template-columns: 1fr; }
html.lp-lesen-schmal .pr-folie .rm-gross img, html.lp-lesen-schmal .pr-folie .rm-malz img { width: 100%; height: auto; }
"""

FOLIEN = [
    titel(R.PHASE, "Das Rätsel im Mund", "Stoffwechsel, Stunde 4", F.figur("brot", "Mehrere Scheiben Brot.", "Ein ganz normales Stück Brot.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Was weißt du noch über Nährstoffe?",
          auftrag("→", "<b>Entscheide</b>: richtig oder falsch? <b>Begründe</b> die falsche Aussage in einem Satz.", "●○○ D–E") +
          aussagen([("Iodlösung färbt Stärke blau-schwarz.", True, "So haben wir Stärke in Kartoffel, Brot und Chips gefunden."),
                    ("Käse enthält viel Stärke.", False, "Käse enthält viel Fett und Eiweiß, aber keine Stärke."),
                    ("Stärke gehört zu den Kohlenhydraten.", True, "Auch Zucker gehört zu den Kohlenhydraten.")]) +
          '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>', "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "allein, ganz still"), "Kaue und schmecke genau hin",
          '<div class="rm-gross"><div>' + F.img("brot", "Mehrere Scheiben Brot.") + '</div><div><p>Nimm ein kleines Stück Brot in den Mund.</p><p>Kaue es <b>1 Minute</b> lang. Schlucke noch nicht.</p>'
          '<p class="pr-schritt" data-s="1">Wie schmeckt das Brot am Anfang? Wie schmeckt es am Ende?</p></div></div>' + R.nachweis("brot"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?"]),

    folie("Vermutung", kopfzeile("Vermutung", 3, "allein, dann zu zweit"), "Was ist im Mund passiert?", FRAGE + zwei(
        auftrag(1, "<b>Stelle</b> eine Vermutung <b>auf</b>: Warum hat sich der Geschmack vom Brot verändert?", "●○○ E") + schreib("Unsere Vermutung", "Der Geschmack ändert sich, weil …", 150),
        '<p class="pr-hilfe" style="margin-top:0"><b>Das hilft dir:</b><br>Im Brot ist viel <b>Stärke</b>. Stärke schmeckt nicht süß.<br>Beim Kauen kommt <b>Speichel</b> dazu.</p>', "minmax(0,1fr) 420px"), "ge-dicht sw-gross"),

    folie("Versuch", kopfzeile("Erarbeitung", 8, "zu viert"), "Was macht Speichel mit Stärke?", FRAGE + auftrag(2, "<b>Untersucht</b>, was Speichel mit Stärke macht. <b>Notiert</b> die Farben in M1.", "●●○ E") + zwei(
        '<ol class="rm-test"><li>Füllt in Glas A und Glas B gleich viel Stärke-Wasser.</li><li>Gebt in jedes Glas 1 Tropfen Iodlösung.</li><li>Gebt in Glas A 1 Löffel Wasser.</li><li>Gebt in Glas B 1 Löffel Speichel.</li><li>Rührt um. Benutzt für jedes Glas einen eigenen Löffel.</li></ol>',
        '<table class="rm-werte"><tr><th>Zeit</th><th>Glas A: Wasser</th><th>Glas B: Speichel</th></tr>' + "".join('<tr><td>%s</td><td></td><td></td></tr>' % t for t in ("sofort", "nach 5 Min.", "nach 10 Min.")) + '</table>', "minmax(0,1fr) 540px") +
        '<p class="pr-hilfe" style="margin-bottom:0"><b>Sicherheit:</b> Schutzbrille auf. Nichts essen oder trinken. Nur eine Person gibt Speichel und fasst Glas B an. Danach Hände waschen.</p>', "ge-dicht sw-gross"),

    folie("Film", kopfzeile("Erarbeitung", 8, "alle, dann zu zweit"), "Ein Blick in den Speichel", FRAGE + zwei(
        '<div class="rm-film"><video src="' + FILM + 'film-enzym.mp4#t=0,19" poster="' + FILM + 'film-start.webp" width="1440" height="810" muted playsinline controls preload="metadata" aria-label="Film ohne Ton: Eine orange Stärkekette legt sich in die Spalte eines grauen Enzyms. Das Enzym schneidet kleine gelbe Stücke ab."></video></div>'
        '<p style="margin:10px 0 0;font-size:23px"><b>Grau:</b> Amylase · <b>Orange:</b> Stärke · <b>Gelb:</b> Zucker</p>',
        auftrag(3, "<b>Beschreibe</b>, was im Film mit der Stärke passiert.", "●○○ E") +
        auftrag(4, "<b>Ordne</b> den Bildern in M3 die Sätze <b>zu</b>. Lest dafür M2.", "●●○ E") +
        '<p class="pr-hilfe" style="margin-bottom:0"><b>Wortspeicher:</b> En-zym · A-my-la-se · Spei-chel · Stär-ke · Zu-cker</p>', "660px minmax(0,1fr)") + R.nachweis(MODELL), "ge-dicht sw-gross"),

    folie("Auswertung", kopfzeile("Auswertung", 5, "zu viert, dann zu zweit"), "Was ist in Glas B passiert?", FRAGE + zwei(
        auftrag(5, "<b>Vergleicht</b> die Farben in Glas A und Glas B.", "●●○ E") +
        auftrag(6, "<b>Erklärt</b> mit M2, was in Glas B mit der Stärke passiert ist.", "●●○ F") +
        auftrag(7, "<b>Begründet</b>, warum ihr auch Glas A braucht.", "●●● F") +
        '<p class="pr-hilfe" style="margin-bottom:0"><b>Satzbaustein:</b> In Glas B wird die Farbe heller, weil …</p>',
        R.speicheldruesen(), "minmax(0,1fr) 640px") + R.nachweis("speicheldruesen"), "ge-dicht sw-gross"),

    folie("Übung", kopfzeile("Sicherung", 3, "alle, am Board"), "Wie arbeitet die Amylase?",
          '<div class="rm-folge">' + auftrag("→", "<b>Ordne</b> die Bilder. Tippe sie der Reihe nach an.", "●●○ E") +
          folge([(n, amylase(n) + BILDER[n][1]) for n in (3, 1, 2)], "grid-template-columns:repeat(3,minmax(0,1fr))", True) + '</div>' + R.nachweis("Bilder aus dem Film"), "ge-dicht"),

    folie("Sicherung", kopfzeile("Sicherung", 4, "alle, ins Heft"), "", '<h2>Verdauung beginnt im Mund</h2>' + FRAGE + zwei(
        '<ol class="pr-schritte">' + schritte((
            ("Was ist im Speichel?", "Amylase", "Im Speichel ist das Enzym Amylase."),
            ("Was macht die Amylase?", "Aufgabe", "Sie zerlegt Stärke in Zucker. Darum schmeckt Brot süß."),
            ("Warum zerlegt sie nur Stärke?", "Schlüssel und Schloss", "Nur Stärke passt genau in die Amylase."),
            ("Was passiert mit der Amylase?", "Enzym", "Sie bleibt gleich und arbeitet sofort weiter."))) + '</ol>',
        amylase(2), "minmax(0,1fr) 440px"), "ge-dicht rm-satz", "data-aufbau"),

    folie("Transfer", kopfzeile("Transfer", 3, "zu zweit, dann alle"), "Brei ohne Mund",
          '<div class="rm-malz"><div>' + F.img("iodprobe", "Eine weiße Schale mit Mulden. Links ist der Brei mit Iodlösung fast schwarz. Rechts ist er gelb.") + '</div><div>' +
          '<p class="pr-impuls" style="margin:0 0 20px;font-size:28px">Gekeimte Gerste wird mit warmem Wasser zu Brei. Links ist der Brei frisch. Rechts stand er lange warm. In beide kam Iodlösung.</p>' +
          auftrag(8, "<b>Erkläre</b> die Farben. Was muss in der Gerste sein?", "●●○ F") + schreib("Unsere Erklärung", "Links ist noch … Rechts …", 100) + '</div></div>' + R.nachweis("iodprobe"), "ge-dicht sw-gross"),

    folie("Reflexion", kopfzeile("Reflexion", 1, "allein"), "Ich kann …", FRAGE + selbst((
        "Ich kann <b>untersuchen</b>, was Speichel mit Stärke macht.",
        "Ich kann <b>beschreiben</b>, wie die Amylase arbeitet.",
        "Ich kann <b>erklären</b>, warum Brot beim Kauen süß wird."))),
]

SPIEL = {"titel": "Speichel und Enzyme", "geprueft": False, "paare": [
    ["Speichel", "Flüssigkeit im Mund, enthält ein Enzym", "Spei-chel"],
    ["Speicheldrüsen", "Bilden den Speichel", "Spei-chel-drü-sen"],
    ["Enzym", "Zerlegt oder verändert einen Stoff und bleibt selbst gleich", "En-zym"],
    ["Amylase", "Enzym im Speichel, zerlegt Stärke in Zucker", "A-my-la-se"],
    ["Stärke", "Lange Kette aus vielen Zucker-Teilchen, schmeckt nicht süß", "Stär-ke"],
    ["Schlüssel und Schloss", "Bild dafür, dass nur ein Stoff genau in das Enzym passt", "Schlüs-sel und Schloss"]]}

if __name__ == "__main__":
    R.zeige("raetsel-im-mund", "Das Rätsel im Mund (Bio 7)", "Präsentation Biologie Klasse 7: Warum wird Brot beim Kauen süß? Mit einem Versuch zu Speichel und Stärke und einem Film aus Messdaten.", FOLIEN, SPIEL, STIL)
