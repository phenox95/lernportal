#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 7, Risikoräume, Erdbeben Stunde 4 „Alarm für Tokio“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, selbst, titel  # noqa: E402

STIL = """
.to-liste { margin: 0; padding: 0 0 0 34px; font-size: 25px; line-height: 1.4; }
.to-liste li { margin: 0 0 8px; }
.to-rollen { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 16px; margin: 0 0 26px; }
.to-rollen span { min-height: 96px; box-sizing: border-box; padding: 20px 22px; background: var(--color-paper-3); font: 600 29px/1.2 var(--font-display, serif); color: var(--color-ink); }
"""
ROLLEN = ("Geologen", "Seismologen", "Bauingenieure", "Stadtverwaltung", "Caritas International", "Bürgerinitiative")
AP = "https://www.wric.com/news/u-s-world/ap-strong-earthquake-shakes-central-japan-shattering-store-windows-and-injuring-at-least-22/"
liste = lambda punkte: '<ol class="to-liste">%s</ol>' % "".join("<li>%s</li>" % p for p in punkte)

FOLIEN = [
    titel(R.PHASE, "Alarm für Tokio", "Erdbeben, Stunde 4", R.FOTOS.figur("tokio-abend", "Blick über Tokio am Abend. In der Mitte leuchtet der Tokyo Tower.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Erinnerst du dich?",
          auftrag("a", "<b>Erkläre</b> in zwei Sätzen, wie ein Erdbeben entsteht.", "●○○ D–E") + auftrag("b", "<b>Nenne</b>, was die Magnitude eines Erdbebens angibt.", "●○○ D") +
          auftrag("c", "<b>Ergänze:</b> Plattenbewegung → %s → Erdbeben." % R.luecke("Ergänzung", 340), "●○○ D–E") + R.VORLESEN +
          R.kurz("<b>a)</b> Zwei Erdplatten verhaken sich. Die Spannung wird größer und entlädt sich ruckartig. <b>b)</b> Die Stärke eines Erdbebens (wie viel Energie frei wird). <b>c)</b> Spannung baut sich auf.", "Lösung zeigen")),

    folie("Impuls", kopfzeile("Impuls", 3, "alle"), "Meldungen aus Japan", R.zwei(
        '<div class="ri-meldung pr-schritt" data-s="1"><p class="ri-ort">8. November 2026 · Zentraljapan</p><p class="ri-zahl">Erdbeben der Stärke 5,7</p><p>Mindestens 22 Verletzte. Fensterscheiben zerbrechen. Der Zugverkehr ist gestört.</p><small>Quelle: <a href="%s" rel="noopener">AP, 8.11.2026</a> (Magnitude laut japanischer Wetterbehörde JMA)</small></div>'
        '<div class="ri-meldung pr-schritt" data-s="2" style="margin-top:18px"><p class="ri-ort">Prognose für Tokio</p><p class="ri-zahl">Etwa 70 %%</p><p>Die japanische Regierung schätzt: Ein Beben der Stärke 7 oder höher trifft die Region Tokio in den nächsten 30 Jahren.</p><small>Quelle: Schätzung der japanischen Regierung für die Region Kanto</small></div>' % AP,
        R.foto("tokio-tag", "Tokio am Tag: Hochhäuser und Wohnhäuser bis zum Horizont, davor der Tokyo Tower.") + R.nachweis("tokio-tag"), "minmax(0,1fr) 520px"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(4, R.IMPULSE),

    folie("Einladung", kopfzeile("Erarbeitung 1, Buch S. 24", 5, "alle"), "Eine Einladung aus Tokio", '<div class="pr-halb"><div>' +
          auftrag("a", "<b>Lies</b> die Einladung des Gouverneurs (Buch S. 24).", "●○○ D") + auftrag("b", "<b>Nenne</b>, wozu der Gouverneur euch einlädt.", "●○○ D") + '<p class="pr-tipp">Eine Person liest die Einladung laut vor.</p></div>'
          '<div class="ge-text"><h3>So läuft ein Rollenspiel</h3>' + liste(("Jede Gruppe bekommt eine Rolle.", "Ihr bereitet eure Rolle in der Gruppe vor.", "Pro Gruppe spielen 1 bis 2 Personen, die anderen beobachten.", "Wir halten uns an die Gesprächsregeln.", "Wir werten das Spiel gemeinsam aus.")) + '</div></div>'),

    folie("Rollen", kopfzeile("Erarbeitung 1, Buch S. 25", 0, "alle"), "Wir losen die Rollen", '<div class="to-rollen">' + "".join("<span>%s</span>" % r for r in ROLLEN) + '</div>' +
          auftrag("→", "<b>Bildet</b> Gruppen mit 4 Personen. <b>Zieht</b> eine Rolle und <b>lest</b> die Rollenkarte (Buch S. 25).", "●○○ D")),

    folie("Rolle vorbereiten", kopfzeile("Erarbeitung 2, Buch S. 25", 22, "Gruppe"), "Bereitet eure Rolle vor",
          auftrag("a", "<b>Lies</b> eure Rollenkarte. Eine Person liest laut vor.", "●○○ D", True) + auftrag("b", "<b>Notiere</b> in einem Satz, was eure Rolle fordert.", "●○○ D", True) +
          auftrag("c", "<b>Nenne</b> zwei Argumente für eure Forderung.", "●●○ E", True) + auftrag("d", "<b>Formuliere</b> ein Zugeständnis: Worauf könntet ihr euch einlassen?", "●●○ E", True) +
          '<p class="pr-hilfe"><b>Hilfe:</b> Gruppenzettel Seite 2 (Satzbausteine, Wortspeicher, Argumente zum Auswählen).</p><div style="height:20px"></div>' +
          auftrag("+", "<b>Fertig?</b> <b>Formuliere</b> ein Gegenargument einer anderen Rolle und eine Antwort darauf.", "●●● F", True)),

    folie("Sicherung", kopfzeile("Sicherung", 5, "Gruppe, alle"), "Wer spielt, wer beobachtet?", '<div class="pr-halb"><div>' +
          auftrag("a", "<b>Bestimme</b>, wer eure Gruppe im Spiel vertritt (1 bis 2 Personen).", "●○○ D") + auftrag("b", "<b>Lies</b> als Beobachterin oder Beobachter den Beobachtungsbogen. <b>Nenne</b>, worauf du achtest.", "●○○ D–E") +
          '</div><div class="ge-text"><h3>Beobachter achten darauf</h3>' + liste(("Bleibt die Person in der Rolle?", "Nennt sie Gründe?", "Hört sie zu und geht auf andere ein?")) + '</div></div>'),

    folie("Selbsteinschätzung", kopfzeile("Reflexion", 3, "allein"), "Ich kann …", '<p class="pr-tipp">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' +
          selbst(("Ich kann <b>nennen</b>, was meine Rolle fordert.", "Ich kann zwei Argumente für meine Rolle <b>nennen</b>.", "Ich kann ein Zugeständnis <b>formulieren</b>.")) + '<div style="height:18px"></div>' +
          auftrag(1, "<b>Schreibe</b> einen Satz: Ich brauche noch …", "●○○ D")),
]

R.zeige("erdbeben-tokio-1", "Alarm für Tokio (Geo 7)", "Präsentation Geografie Klasse 7: Rollen für die Erdbebenkonferenz in Tokio verteilen und vorbereiten.", FOLIEN, STIL)
