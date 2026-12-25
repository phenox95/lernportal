#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, „Nervenzellen mikroskopieren“. Schreibt ../mikroskopie/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, titel, folie, loesung  # noqa: E402
import praes_uebung as U  # noqa: E402

B = "../../bilder/"

G = R.GARDEN
FOTO = '<img src="../../nervenzelle/bilder/nervenzelle-mikroskop.webp" width="640" height="480" alt="Foto durch das Mikroskop: ein dunkler, dreieckiger Zellkörper mit vielen dünnen, verzweigten Fortsätzen. Ein dicker Fortsatz läuft lang nach rechts unten.">'
FOTO_VON = ('Foto: MethoxyRoxy, <a href="https://commons.wikimedia.org/wiki/File:Pyramidal_hippocampal_neuron_40x.jpg" rel="noopener">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/2.5/deed.de" rel="noopener">CC BY-SA 2.5</a>, verkleinert')
SCHEMA = R.schema()

NUMMERN = [(410, 170, 302, 280), (190, 850, 350, 590), (690, 800, 632, 566), (980, 300, 960, 530), (1680, 860, 1800, 590)]
DO_NOW = R.grafik("0 80 1920 860", R.ZELLE_ALT + " Fünf Bauteile tragen die Nummern 1 bis 5.", R.ZELLE + "".join(R.nummer(x, y, i + 1, zx, zy, 50) for i, (x, y, zx, zy) in enumerate(NUMMERN)))

SCHRITTE = ["Tragt das Mikroskop mit beiden Händen am Stativ und am Fuß.", "Legt das Dauerpräparat auf den Objekttisch. Das Deckglas zeigt nach oben.", "Stellt das kleinste Objektiv ein, also das kürzeste.",
            "Stellt mit dem Grobtrieb, dann mit dem Feintrieb scharf.", "Regelt mit der Blende Helligkeit und Kontrast.", "Wechselt erst dann zum nächsten Objektiv, wenn das Bild scharf ist."]
REGELN = ["Spitzer Bleistift, klare Linien", "Kreis als Sichtfeld", "Nur zeichnen, was du siehst", "Kein Schatten, kein Ausmalen", "Beschriftungslinien mit Lineal", "Darunter: Objekt und Vergrößerung"]
TABELLE = [("Zellkörper und Zellkern", "zu sehen", "zu sehen"), ("Fortsätze", "viele, oft abgeschnitten", "Dendriten und ein Axon, ordentlich"),
           ("Myelinscheide, Endknöpfchen", "meist nicht zu erkennen", "eingezeichnet"), ("Signalrichtung", "nicht zu sehen", "mit Pfeil gezeigt")]

STIL = """<style>
.pr-titelfolie h1 { font-size: 72px; }
.mz-paar { display: grid; grid-template-columns: 640px minmax(0, 1fr); grid-gap: 24px; -webkit-align-items: center; align-items: center; }
.mz-paar img, .mz-klein img { display: block; width: 100%; height: auto; }
.mz-haken { display: grid; grid-template-columns: minmax(0, 1fr) 430px; grid-gap: 36px; }
.mz-haken .ub-haken { font-size: 21px; padding-top: 7px; padding-bottom: 7px; }
.mz-regeln { margin: 0; padding: 16px 20px 16px 48px; background: var(--color-paper-2); font-size: 21px; line-height: 1.45; }
.mz-suchen { display: grid; grid-template-columns: minmax(0, 1fr) 420px; grid-gap: 36px; }
.mz-sicher { display: grid; grid-template-columns: 400px minmax(0, 1fr); grid-gap: 28px; }
.mz-klein figcaption { font-size: 15px; }
</style>
"""

FOLIEN = [
    titel(R.PHASE, "Nervenzellen mikroskopieren", "Themenfeld 3.6, Nr. 6, Teil 2, Pflichtuntersuchung", R.FOTOS.figur("mikroskop", "Ein Schulmikroskop steht auf einem Tisch.", "Schulmikroskop.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Fünf Bauteile",
          '<div class="pr-halb" style="grid-template-columns:720px minmax(0,1fr)"><div>' + DO_NOW + '<p class="pr-tipp" style="font-size:15px">' + R.MODELL_HINWEIS + '</p></div><div>' + auftrag(1, "<b>Beschrifte</b> die Bauteile 1 bis 5. Schreibe in dein Heft: 1 = …") + R.VORLESEN +
          loesung("1 Dendriten, 2 Zellkörper, 3 Axon, 4 Myelinscheide, 5 Endknöpfchen") + '</div></div>'),

    folie("Impuls", kopfzeile("Impuls", 2, "alle, erst still schauen"), "Beides sind Nervenzellen",
          '<div class="mz-paar"><div>' + SCHEMA + '</div><div>' + FOTO + '</div></div><p class="pr-nachweis">Links: eigene Zeichnung. Rechts: gefärbte Nervenzelle aus dem Gehirn, 40-fach. ' + FOTO_VON + '</p>', "pr-dunkel"),

    fragenfeld(2, ["Was erkennt ihr wieder?", "Was fehlt rechts, was fehlt links?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 5, "zu zweit, am Mikroskop"), "Das Mikroskop vorbereiten",
          '<div class="mz-haken"><div>' + auftrag(1, "<b>Prüft</b> zu zweit jeden Schritt am Mikroskop. Tippt an, was erledigt ist.", klein=True) + U.haken(SCHRITTE) + '<p class="pr-tipp">Das kennt ihr aus Klasse 7. Wir lesen die Schritte einmal vor.</p></div>' +
          R.FOTOS.figur("mikroskop", "Ein Schulmikroskop auf einem Tisch: oben das Okular, darunter die Objektive, der Objekttisch, die Lampe und die Drehknöpfe.") + '</div>'),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 18, "zu zweit, Bleistift"), "Suchen und zeichnen",
          '<div class="mz-suchen"><div>' + auftrag(1, "<b>Suche</b> eine Nervenzelle bei 100-facher Vergrößerung (Objektiv 10× mal Okular 10×).", klein=True) + auftrag(2, "<b>Zeichne</b> die Nervenzelle mit Bleistift. <b>Beschrifte</b> zwei Bauteile, die du wirklich siehst.", "●○○", True) +
          auftrag(3, "<b>Zeichne</b> nach den Zeichenregeln. <b>Beschrifte</b> alles, was du sicher erkennst.", "●●○", True) + auftrag(4, "<b>Schätze</b> die Größe des Zellkörpers ab. Das Sichtfeld ist bei 100-fach etwa 1,8 mm breit.", "●●●", True) +
          '<p class="pr-hilfe" style="font-size:21px">Suche Zellen mit sternförmigen Ausläufern. Kleine Kerne ohne Fortsätze gehören zu anderen Zellen.</p></div>'
          '<div><h3 style="margin:0 0 8px">Zeichenregeln</h3><ol class="mz-regeln">' + "".join("<li>%s</li>" % x for x in REGELN) + '</ol><p class="pr-tipp">Ohne Präparat: Zeichnet nach dem Foto M2 im Lernmodul „<a href="../../nervenzelle/" target="_blank" rel="noopener">Die Nervenzelle</a>“.</p></div></div>'),

    folie("Sicherung", kopfzeile("Sicherung", 8, "zu zweit, dann alle"), "Mikroskop und Schema",
          auftrag(1, "<b>Vergleiche</b> deine Zeichnung mit dem Schema. Nenne zwei Gemeinsamkeiten und zwei Unterschiede.", "●●○", True) + '<p class="pr-tipp" style="margin:0 0 12px">Satzanfang: Im Mikroskop sehe ich …, im Schema dagegen …</p>'
          '<div class="mz-sicher"><div class="mz-klein">' + SCHEMA + '<figure class="pr-foto" style="margin-top:8px;width:215px">' + FOTO + '<figcaption>' + FOTO_VON + '</figcaption></figure></div>'
          '<div><table class="pr-tab" style="font-size:21px"><thead><tr><th style="width:30%"></th><th>Im Mikroskop</th><th>Im Schema</th></tr></thead><tbody>' + "".join('<tr class="pr-schritt" data-s="%d"><td>%s</td><td>%s</td><td>%s</td></tr>' % ((i + 1,) + z) for i, z in enumerate(TABELLE)) + '</tbody></table>'
          '<p class="pr-merk pr-schritt" data-s="5" style="margin-top:12px;font-size:23px">Ein <b>Schema</b> ist ein <b>Modell</b>. Es vereinfacht und zeigt auch, was man im Mikroskop nicht sieht.</p></div></div>', "", "data-aufbau data-einfach"),

    folie("Transfer", kopfzeile("Transfer", 4, "allein, dann zu zweit"), "Schema oder Foto?",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Erläutere</b>, warum Biologiebücher meist ein Schema zeigen und kein Foto.", "●●○") + auftrag(2, "<b>Nenne</b> eine Grenze des Schemas: Was zeigt es falsch oder gar nicht?", "●●●") +
          wort(["Sche-ma", "Mo-dell", "Ori-gi-nal", "ver-ein-fa-chen", "Dau-er-prä-pa-rat"]) + '</div><div class="mz-klein">' + SCHEMA + '<figure class="pr-foto" style="margin-top:12px;width:330px">' + FOTO + '<figcaption>' + FOTO_VON + '</figcaption></figure></div></div>'),

    folie("Reflexion", kopfzeile("Reflexion", 3, "allein, Zettel"), "Exit-Ticket",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' + auftrag(1, "<b>Notiere</b>, was dir das Mikroskop gezeigt hat, das Schema nicht.") +
          '<p class="pr-tipp">Danach: Präparate zurücklegen, Lampe aus, Mikroskop mit beiden Händen in den Schrank.</p>'),
]

R.zeige("nervenzelle-stunde/mikroskopie", "Nervenzellen mikroskopieren (Bio 9)", "Präsentation Biologie Klasse 9: Nervenzellen im Mikroskop suchen, zeichnen und mit dem Schema vergleichen.", FOLIEN, stil=STIL, ueben=True, direkt=True)
