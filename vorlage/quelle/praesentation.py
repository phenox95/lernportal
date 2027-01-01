#!/usr/bin/env python3
"""Vorlage für eine Präsentation im Garden-Stil. Schreibt ../praesentation/index.html

So entsteht eine neue Stunde:
1. Diese Datei nach <stunde>/quelle/praesentation.py kopieren, zum Beispiel biologie/klasse-8/zelle/atmung/quelle/praesentation.py.
2. Unten TITEL, BESCHREIBUNG, FACH, PHASE, SPIEL und die Folien anpassen. Der Ordner wird von selbst erkannt.
3. Fotos nach <stunde>/bilder/ legen, Urheber und Lizenz nach <stunde>/quelle/bilder.json schreiben:
   {"blatt": {"urheber": "…", "lizenz": "CC BY 2.0", "seite": "https://…", "w": 1024, "h": 683}}
   Dann: F = Bilder("bilder", os.path.join(HIER, "bilder.json")) und F.img("blatt", "Alternativtext"), F.nachweis("blatt").
4. python3 <stunde>/quelle/praesentation.py, jede Folie ansehen, danach python3 tools/check.py.

Regeln: docs/praesentationen.md, Abschnitt „Präsentationen im Garden-Stil“. Alles im Repository ist öffentlich, auch diese Datei:
keine Erwartungshorizonte und keine Lehrkrafthinweise. Die Leitfrage steht nie vorab da, die Klasse schreibt sie ins Fragenfeld.
"""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = HIER
while not os.path.exists(os.path.join(REPO, "tools", "praes_garden.py")):
    REPO = os.path.dirname(REPO)
    if REPO == os.path.dirname(REPO):
        raise SystemExit("tools/praes_garden.py nicht gefunden. Die Datei muss im Repository liegen.")
sys.path.insert(0, os.path.join(REPO, "tools"))
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, schritte, seite, selbst, titel  # noqa: E402
from praes_uebung import DICHT, FRAGE, SATZ, karte, knoepfe, silben, ziel, zwei  # noqa: E402

STUNDE = os.path.relpath(os.path.dirname(HIER), REPO).replace(os.sep, "/")
WURZEL = "../" * (STUNDE.count("/") + 2)

TITEL = "Thema der Stunde"
BESCHREIBUNG = "Vorlage: Grundaufbau einer Präsentation im Garden-Stil."
FACH = "bio"  # "bio" oder "geo"
PHASE = "Fach, Klasse, Reihe"
# Begriffe-Seite und Belohnungsspiele: mindestens 4 Paare, besser 8, nur Inhalte dieser Stunde. Dritter Wert je Paar (freiwillig): Silben.
# Erst mit "geprueft": True erscheinen die Begriffe unter begriffe/. Dazu im Eintrag in projects.json "begriffe": true setzen.
SPIEL = {"titel": TITEL, "geprueft": False, "paare": [["Begriff 1", "Erklärung 1"], ["Begriff 2", "Erklärung 2"], ["Begriff 3", "Erklärung 3"], ["Begriff 4", "Erklärung 4"]]}

# Platzhalter: eigene Weltkarte. In der Stunde ein passendes, klar lizenziertes Foto nehmen (F.img, F.figur).
KARTE = bild(WURZEL + "assets/garden/bilder/weltkarte-relief.jpg", 2048, 1024, "Weltkarte mit Relief")
NACHWEIS = "Karte: eigene Karte, Höhen Mapzen (SRTM, GMTED2010, ETOPO1), Küsten Natural Earth"

# Nur, was allein diese Stunde braucht. Raster am Handy mit html.lp-lesen-schmal … !important auf eine Spalte setzen.
STIL = "<style>\n" + DICHT + SATZ + """
.vo-bild img { display: block; width: 100%; height: auto; }
.vo-paare { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 14px 26px; margin: 0 0 16px; }
.vo-paare p { margin: 0 0 4px; font-size: 24px; }
.vo-paare .ub-ziel { display: block; min-height: 56px; }
html.lp-lesen-schmal .pr-folie .vo-paare { grid-template-columns: 1fr !important; }
</style>
"""

FOLIEN = [
    titel(PHASE, TITEL, "Ein kurzer Untertitel", '<figure class="pr-titel-foto">%s<figcaption>%s</figcaption></figure>' % (KARTE, NACHWEIS)),

    # Do Now: immer 3 Minuten, immer Wiederholung der letzten Stunde
    folie("Do Now", kopfzeile("Do Now", 3, "allein"), "Erinnerst du dich?",
          auftrag(1, "<b>Erkläre</b> in einem Satz einen Begriff aus der letzten Stunde.", "●○○ D") + '<p class="pr-tipp">Schreibe in dein Heft. Du darfst dir die Aufgabe vorlesen lassen.</p>'),

    # Impuls: ohne Erklärung verständlich, nur offene Fragen. Impuls und Fragen zusammen höchstens 5 Minuten, in der Doppelstunde 10.
    folie("Impuls", kopfzeile("Impuls", 2, "alle, erst still schauen"), "Was fällt euch auf?",
          '<div class="vo-bild" style="width:940px;max-width:100%%">%s</div><p class="pr-nachweis ge-fest">%s</p>' % (KARTE, NACHWEIS), "pr-dunkel ge-dicht"),

    # Fragenfeld: Die Klasse sammelt Fragen. Antippen macht eine davon zu „Unsere Frage für heute“ (FRAGE zeigt sie später).
    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?"]),

    folie("Erarbeitung", kopfzeile("Erarbeitung", 10, "zu zweit"), "Beschreiben und erklären", FRAGE + zwei(
        auftrag(1, "<b>Beschreibe</b> die Abbildung in 2 Sätzen.", "●○○ D") + auftrag(2, "<b>Erkläre</b>, warum …", "●●○ E") + auftrag(3, "<b>Beurteile</b>, ob …", "●●● F"),
        '<p class="pr-hilfe"><b>Wortspeicher:</b> Pho-to-syn-the-se · Fach-be-griff</p><p class="pr-hilfe"><b>Satzbausteine:</b><br>Auf der Abbildung sieht man …<br>Das liegt daran, dass …</p>', "minmax(0,1fr) 400px")),

    # Übung: weitere Bausteine in tools/praes_uebung.py und am Anfang von assets/garden/praes-ueben.js
    folie("Übung", kopfzeile("Übung", 5, "alle, am Board"), "Was gehört zusammen?",
          '<div data-ablegen>' + auftrag(1, "<b>Ordne</b> jeder Erklärung den Begriff zu. Tippe erst die Karte an, dann das Feld.", "●○○ D") +
          '<div class="vo-paare">' + "".join('<div><p>%s</p>%s</div>' % (t, ziel(b, "Feld zu " + t)) for b, t in SPIEL["paare"]) + '</div>'
          '<div class="ub-vorrat">' + "".join(karte(b) for b in ("Begriff 3", "Begriff 1", "Begriff 4", "Begriff 2")) + '</div>' + knoepfe(True) + '</div>', "ge-dicht"),

    # Sicherung: erster Tipp auf den Pfeil zeigt die Frage, der zweite die Antwort
    folie("Sicherung", kopfzeile("Sicherung", 5, "alle"), "", '<h2>Das nehmen wir mit</h2>' + FRAGE + '<ol class="pr-schritte">' + schritte((
        ("Welche Frage beantwortet Schritt 1?", "Begriff 1", "Die Antwort steht hier."), ("Welche Frage beantwortet Schritt 2?", "Begriff 2", "Die Antwort steht hier."))) + '</ol>', attr="data-aufbau"),

    folie("Reflexion", kopfzeile("Reflexion", 3, "allein"), "Ich kann …", selbst(("Ich kann … <b>beschreiben</b>.", "Ich kann … <b>erklären</b>.", "Ich kann … <b>beurteilen</b>."))),
]

if __name__ == "__main__":
    seite(STUNDE, TITEL, BESCHREIBUNG, [silben(f) for f in FOLIEN], "praes-" + STUNDE.replace("/", "-"), fach=FACH, stil=STIL, ueben=True, spiel=SPIEL)
