#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Gesund oder krank? Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

STIL = """
.gk-foto img { height: 440px; object-fit: cover; object-position: 60% 50%; }
.gk-dim { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 16px; margin: 12px 0; }
.gk-dim .ze-foto img { height: 150px; object-fit: cover; }
.gk-dim .ze-foto p { font-size: 20px; }
.gk-dim .ze-foto p small { display: block; font-size: 17px; font-weight: 400; }
.gk-rad { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 12px; margin-bottom: 10px; }
.gk-rad .ze-foto img { height: 142px; object-fit: cover; }
.gk-rad .ze-foto p { padding: 3px 10px; font-size: 19px; }
.gk-m { margin: 0 0 14px; padding: 12px 18px; background: var(--color-paper-2); font-size: 22px; line-height: 1.4; }
.pr-dunkel .gs-eins .ub-haken { border-color: #fff; background: none; color: #fff; }
.pr-dunkel .gs-eins .ub-haken[aria-pressed="true"] { background: #F2B21B; color: #072311; }
.pr-dunkel .ub-schreib { color: var(--color-ink); }
.gk-satz { margin: 10px 0; font-size: 24px; line-height: 1.7; }
html.lp-lesen-schmal .pr-folie .gk-satz .ub-luecke { min-width: 300px !important; }
html.lp-lesen-schmal .pr-folie .gk-rad.gk-rad { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; }
html.lp-lesen-schmal .pr-folie .gk-rad .ze-foto img { height: 90px !important; }
html.lp-lesen-schmal .pr-folie .gk-dim.gk-dim { grid-template-columns: repeat(3, minmax(0, 1fr)) !important; grid-gap: 6px !important; }
html.lp-lesen-schmal .pr-folie .gk-dim .ze-foto img { height: 74px !important; }
html.lp-lesen-schmal .pr-folie .gk-dim .ze-foto p { padding: 4px 6px; font-size: 13px !important; -webkit-hyphens: auto; hyphens: auto; }
html.lp-lesen-schmal .pr-folie .gk-dim .ze-foto p small { font-size: 12px; }
"""


def material(nr, text, quelle):
    return '<div class="gk-m"><b>%s</b> %s</div><p class="pr-nachweis ge-fest" style="margin:-8px 0 12px">%s</p>' % (nr, text, quelle)


RAD = (("freunde", "Beziehungen", "Vier Personen gehen nebeneinander, von hinten"), ("balkone", "Wohnung", "Balkone an zwei Wohnhäusern in Kreuzberg"), ("fussball", "Freizeit", "Fußball auf einer Wiese"), ("park", "Umwelt", "Park mit Bäumen und Wiese"),
       ("klassenraum", "Bildung", "Leerer Klassenraum mit Tischen"), ("laufen", "Bewegung", "Zwei Personen joggen im Winter, von hinten"), ("gemuese", "Ernährung", "Frisches Gemüse in einem Korb"), ("schreibtisch", "Arbeitsplatz", "Schreibtisch mit Computer und Stuhl"))
DIM = '<div class="gk-dim">%s</div>' % "".join(R.foto(n, a, "%s<small>%s</small>" % (t, z)) for n, a, t, z in (
    ("laufen", "Zwei Personen joggen im Winter, von hinten", "Körperlich", "z. B. Ernährung, Bewegung, Schlaf"), ("wecker", "Wecker in der Nacht: 4:12 Uhr", "Geistig / psychisch", "z. B. Stress, Selbstwertgefühl"), ("freunde", "Vier Personen gehen nebeneinander, von hinten", "Sozial", "z. B. Freundschaften, Einbindung")))
FALL_A = '<table class="gs-tab"><thead><tr><th style="width:150px">Dimension</th><th>Einschränkung</th><th>Wohlbefinden</th></tr></thead><tbody>%s</tbody></table>' % "".join(
    "<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>" % (d, R.schreib(d + ": Einschränkung", "", 62), R.schreib(d + ": Wohlbefinden", "", 62)) for d in ("körperlich", "geistig", "sozial"))

FOLIEN = [
    titel(R.PHASE, "Gesund oder krank?", "Stunde 1", R.FOTOS.figur("stethoskop", "Bruststück eines Stethoskops, ganz nah", "Stethoskop.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Organe des Menschen", auftrag(1, "<b>Nenne</b> drei Organe des Menschen. <b>Beschreibe</b> zu jedem Organ eine Aufgabe.", "●○○ E") + '<p class="pr-tipp">Das kennst du aus Klasse 7 und 8. Du darfst dir die Aufgabe vorlesen lassen.</p>' +
          R.kurz("<b>Herz:</b> pumpt das Blut durch den Körper<br><b>Lunge:</b> nimmt Sauerstoff auf und gibt Kohlenstoffdioxid ab<br><b>Darm:</b> nimmt Nährstoffe aus der Nahrung auf<br><b>Gehirn:</b> steuert und verarbeitet Informationen", "Beispiele zeigen"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "allein"), "Gesund oder krank?", R.zwei('<div class="gk-foto">' + R.foto("rollstuhl-sport", "Eine Person im Rollstuhl mit Tennisschläger auf einem blauen Spielfeld, weit weg. Auf dem Boden: das Zeichen der Paralympischen Spiele") + '</div>' + R.nachweis("rollstuhl-sport"),
          '<p style="font-size:23px;margin:0 0 14px">Eine Person im Rollstuhl nimmt an einer internationalen Sportveranstaltung teil.</p>' + auftrag(1, "<b>Beurteile</b>: Ist diese Person gesund oder krank? <b>Tippe</b> an.", "●○○ E") + R.eins(["gesund", "krank", "kommt darauf an"]) + '<div style="height:14px"></div>' + auftrag(2, "<b>Begründe</b> in einem Satz.", "●●○ F") + R.schreib("Begründung", "Ich finde …, weil …", 60) +
          R.kurz("Der Mann im Schulbuch (S. 9) ist seit einem Fahrradunfall querschnittsgelähmt. Er macht Leistungssport, ist mehrfacher deutscher Meister (Rollstuhl-Curling, Tischtennis) und war bei internationalen Wettkämpfen. Das Foto zeigt einen anderen Sportler.", "Auflösung zeigen"), "520px minmax(0,1fr)"), "ge-dicht pr-dunkel"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Passt deine Einschätzung noch?", "Welche Frage stellt sich euch?"]),

    folie("M1", kopfzeile("Erarbeitung 1, M1", 10, "zu zweit"), "Wie definiert die WHO Gesundheit?", material("M1", "Gesundheit ist ein Zustand vollkommenen körperlichen, geistigen und sozialen Wohlbefindens und nicht allein das Fehlen von Krankheit und Gebrechen.", "Weltgesundheitsorganisation (WHO), Verfassung, deutsche Übersetzung") + DIM +
          auftrag(1, "<b>Formuliere</b> die WHO-Definition (M1) in eigenen Worten. <b>Nenne</b> dabei die drei Dimensionen.", "●●○ E–F") + R.schreib("Definition in eigenen Worten", "Gesundheit ist …", 54) + '<p class="pr-hilfe" style="margin-top:8px;padding:6px 14px"><b>Wortspeicher:</b> Wohl-be-fin-den · Di-men-si-on · Ge-bre-chen</p>', "ge-dicht"),

    folie("Fall A", kopfzeile("Erarbeitung 2, Fall A", 6, "zu zweit"), "Der Leistungssportler im Rollstuhl", material("M2", "Nach einem Fahrradunfall ist er querschnittsgelähmt. Er sitzt seitdem im Rollstuhl. Er macht Leistungssport, ist mehrfacher deutscher Meister und reist zu internationalen Wettkämpfen.", "Schulbuch S. 9, „Gehandicapt“, mit eigenen Worten gekürzt") +
          auftrag(1, "<b>Ordne</b> seine Situation den drei Dimensionen <b>zu</b>. <b>Zeige</b>, wo Einschränkung und wo Wohlbefinden sichtbar wird.", "●●○ F") + FALL_A, "ge-dicht"),

    folie("Fall B", kopfzeile("Erarbeitung 2, Fall B", 6, "zu zweit"), "Die Krebspatientin nach der Chemotherapie", R.zwei(material("M3", "Eine Patientin berichtet am Ende ihrer Chemotherapie: Die Behandlung hat sie erschöpft und ihre Haare sind ausgefallen. Sie genießt die Tage ohne Beschwerden. Sie arbeitet wieder im Garten. Ihre Familie hilft ihr viel. Ihr Selbstbewusstsein ist gewachsen.", "Schulbuch S. 8, Erfahrungsbericht, mit eigenen Worten gekürzt") +
          auftrag(1, "<b>Beschreibe</b> ihre Stimmungslage.", "●○○ E") + R.schreib("Stimmungslage", "Sie fühlt sich …", 54) + '<div style="height:12px"></div>' + auftrag(2, "<b>Beurteile</b>, ob sie gesund oder krank ist. <b>Begründe</b> mit den drei Dimensionen.", "●●● G") + R.schreib("Beurteilung", "Ich beurteile sie als …, weil sie körperlich …, aber geistig … und sozial …", 84),
          R.foto("garten", "Hände pflanzen eine gelbe Blume in die Erde") + R.nachweis("garten"), "minmax(0,1fr) 400px"), "ge-dicht"),

    folie("Einflussfaktoren", kopfzeile("Erarbeitung 3", 8, "zu zweit"), "Was beeinflusst unsere Gesundheit?", '<div class="gk-rad">' + "".join(R.foto(n, a, t) for n, t, a in RAD) + '</div>' +
          auftrag(1, "<b>Erläutere</b> an Beispielen, wie diese 8 Faktoren aus dem Gesundheitsrad (Schulbuch S. 9) positiv oder negativ wirken können.", "●●○ F") + '<p class="pr-hilfe" style="margin-top:4px;padding:6px 14px"><b>Satzanfänge:</b> Der Faktor … wirkt positiv, wenn … Er wirkt negativ, wenn …</p>' + R.nachweis(*[r[0] for r in RAD]), "ge-dicht"),

    folie("Sicherung", kopfzeile("Sicherung", 5, "alle"), "Unsere Frage von heute", R.FRAGE + auftrag(1, "<b>Begründe</b>: Warum reicht „keine Krankheit haben“ als Definition von Gesundheit nicht aus? <b>Formuliert</b> gemeinsam eine Antwort.", "●●● F–G") +
          '<p class="gk-satz">Gesundheit ist ' + R.luecke("Gesundheit ist", 620) + '</p><p class="gk-satz">Krankheit allein ist nicht das Gegenteil, weil ' + R.luecke("weil", 480) + '</p>' +
          R.kurz("Gesundheit ist mehr als „nicht krank sein“: Körperliches, geistiges und soziales Wohlbefinden gehören dazu.", "Merksatz zeigen"), "ge-dicht"),

    R.ich_kann(2, ["Ich kann die WHO-Definition von Gesundheit mit eigenen Worten <b>formulieren</b>.", "Ich kann an einem Fall <b>beurteilen</b>, ob jemand gesund oder krank ist.", "Ich kann Einflussfaktoren auf die Gesundheit <b>erläutern</b>."]),

    folie("Hausaufgabe", kopfzeile("Hausaufgabe, Transfer", 0, "allein"), "Aufgabe 5b (Schulbuch S. 8)", auftrag("5b", "<b>Beurteile</b>, welche Bedeutung die Einflussfaktoren des Gesundheitsrads für dein eigenes Wohlbefinden haben. <b>Wähle</b> 2 Faktoren aus und <b>begründe</b> in je 2 bis 3 Sätzen.", "●●● G") +
          '<p class="pr-hilfe"><b>Hilfe:</b> Wähle Faktoren, die du aus deinem Alltag kennst. Nutze: Der Faktor … wirkt positiv, wenn … Er wirkt negativ, wenn …</p>', "ge-dicht"),
]

R.zeige("gesund-oder-krank", "Gesund oder krank? (Bio 9)", "Präsentation Biologie Klasse 9: Was Gesundheit bedeutet, mit der Definition der WHO, zwei Fällen und acht Einflussfaktoren.", FOLIEN, STIL)
