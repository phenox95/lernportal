#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, Auftakt „Unser Nervensystem“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, selbst, titel, folie, loesung, qr, bild  # noqa: E402

B = "../../bilder/"

PFEILE = "".join(R.nummer(x, y, n, zx, zy, 40) for n, x, y, zx, zy in (("A", 760, 90, 520, 130), ("B", 760, 330, 462, 470), ("C", 60, 560, 226, 760)))

TOR = R.grafik("0 0 1400 784", "Eigene 3D-Szene in Zeitlupe: Ein Fußball fliegt vom Elfmeterpunkt in die linke obere Ecke des Tors. Der Torwart springt und lenkt ihn mit den Fingerspitzen ab.",
               R.svgbild(B + "tor.webp", 1400, 784) +
               '<g class="el-steht">' + R.svgbild(B + "torwart-steht.webp", 1400, 784) + '</g><g class="el-fliegt">' + R.svgbild(B + "torwart-fliegt.webp", 1400, 784) + '</g>'
               '<ellipse class="el-schatten" cx="700" cy="742" rx="46" ry="9"/><g class="el-ball"><g class="el-dreh">' + R.svgbild(B + "ball.webp", 100, 100, -50, -50) + '</g></g>')

STIL = """<style>
/* Impulsfilm Elfmeter, 5,4 s: Grundzustand = Endbild, .pr-film-an startet */
.el-ball { -webkit-transform: translate(204px, 236px) scale(.42); transform: translate(204px, 236px) scale(.42); }
.el-steht, .el-schatten { opacity: 0; }
.el-schatten { fill: #0b2a08; }
.pr-film-an .el-ball { -webkit-animation: el-ball 5.4s linear both; animation: el-ball 5.4s linear both; }
.pr-film-an .el-dreh { -webkit-animation: el-dreh 4s linear .6s both; animation: el-dreh 4s linear .6s both; }
.pr-film-an .el-steht { -webkit-animation: el-steht 5.4s linear both; animation: el-steht 5.4s linear both; }
.pr-film-an .el-fliegt { -webkit-animation: el-fliegt 5.4s both; animation: el-fliegt 5.4s both; }
.pr-film-an .el-schatten { -webkit-animation: el-schatten 5.4s linear both; animation: el-schatten 5.4s linear both; }
@-webkit-keyframes el-ball { 0%, 11% { -webkit-transform: translate(700px, 700px) scale(1); } 48% { -webkit-transform: translate(520px, 430px) scale(.74); } 85% { -webkit-transform: translate(262px, 262px) scale(.47); } 100% { -webkit-transform: translate(204px, 236px) scale(.42); } }
@keyframes el-ball { 0%, 11% { transform: translate(700px, 700px) scale(1); } 48% { transform: translate(520px, 430px) scale(.74); } 85% { transform: translate(262px, 262px) scale(.47); } 100% { transform: translate(204px, 236px) scale(.42); } }
@-webkit-keyframes el-dreh { from { -webkit-transform: rotate(0); } to { -webkit-transform: rotate(-420deg); } }
@keyframes el-dreh { from { transform: rotate(0); } to { transform: rotate(-420deg); } }
@-webkit-keyframes el-steht { 0%, 50% { opacity: 1; } 54%, 100% { opacity: 0; } }
@keyframes el-steht { 0%, 50% { opacity: 1; } 54%, 100% { opacity: 0; } }
@-webkit-keyframes el-fliegt { 0%, 49% { opacity: 0; -webkit-transform: translate(330px, 190px); } 53% { opacity: 1; } 85%, 100% { opacity: 1; -webkit-transform: none; } }
@keyframes el-fliegt { 0%, 49% { opacity: 0; transform: translate(330px, 190px); } 53% { opacity: 1; } 85%, 100% { opacity: 1; transform: none; } }
@-webkit-keyframes el-schatten { 0%, 11% { opacity: .5; } 30%, 100% { opacity: 0; } }
@keyframes el-schatten { 0%, 11% { opacity: .5; } 30%, 100% { opacity: 0; } }
.el-raster { display: grid; grid-template-columns: 820px minmax(0, 1fr); grid-gap: 36px; -webkit-align-items: center; align-items: center; }
.el-uhr { margin: 0; font-family: var(--font-display); font-weight: 600; font-size: 92px; line-height: 1; color: var(--color-sonne); font-variant-numeric: tabular-nums; }
.mythen { display: grid; grid-template-columns: minmax(0, 1fr) 500px; grid-gap: 14px 24px; -webkit-align-items: center; align-items: center; }
.mythen p { margin: 0; font-size: 25px; line-height: 1.3; }
.mythen .pr-strich { grid-gap: 10px; margin: 0; }
.mythen .pr-strich-plus { min-height: 82px; padding: 8px 12px; font-size: 18px; }
.mythen .pr-strich-plus b { font-size: 36px; }
.mythen .pr-strich-minus { right: 0; top: 0; }
.stationen { display: -webkit-flex; display: flex; list-style: none; margin: 0 0 20px; padding: 0; }
.stationen li { -webkit-flex: 1; flex: 1; margin-left: 14px; background: var(--color-paper-2); font-size: 19px; line-height: 1.3; }
.stationen li:first-child { margin-left: 0; }
.stationen img, .stationen svg { display: block; width: 100%; height: 118px; object-fit: cover; background: #fff; }
.stationen b { display: block; padding: 10px 12px 0; font-size: 22px; color: var(--color-ink); }
.stationen span { display: block; padding: 0 12px 10px; }
.ich-kann { margin: 0; padding-left: 34px; font-size: 25px; line-height: 1.6; }
@media (prefers-reduced-motion: reduce) { .el-ball, .el-dreh, .el-steht, .el-fliegt, .el-schatten { -webkit-animation: none !important; animation: none !important; } }
</style>
"""

MYTHEN = ["1. „Wir nutzen nur 10 % unseres Gehirns.“", "2. „Nerven sind dünne Röhren, durch die etwas fließt.“",
          "3. „Bei einem Reflex ist das Gehirn nicht beteiligt.“", "4. „Drogen verändern, wie Nervenzellen Signale weitergeben.“"]
STRICHE = '<div class="pr-strich">' + "".join('<div class="pr-strich-feld"><button type="button" class="pr-strich-plus"><b>0</b><span>%s</span></button><button type="button" class="pr-strich-minus" aria-label="Einen Strich zurück bei %s">−</button></div>' % (t, t)
                                              for t in ("stimmt", "stimmt nicht", "weiß nicht")) + '</div>'
G = R.GARDEN
GEHIRN = R.koerper(box="300 30 330 190", alt="Gehirn im Kopf")
STATIONEN = [(bild(G + "auge/modell.webp", 1920, 1080, "Modell eines Auges"), "1 Sinne", "Sinnesorgane, Reize"),
             (bild(G + "nervenzelle/ganz.webp", 1920, 1080, "Modell einer Nervenzelle"), "2 Nervenzelle", "Bau, Mikroskopie, Synapse"),
             (R.koerper(box="0 780 904 520", alt="Nerven in Armen und Rumpf"), "3 Signalweg", "Reiz, Reaktion, Reflex"),
             (GEHIRN, "4 Gehirn", "Täuschungen, Lernen"),
             (bild(G + "synapse/modell.webp", 1920, 1080, "Modell einer Synapse"), "5 Sucht", "Drogen, Vorbeugung")]

PLACEMAT = R.grafik("0 0 420 300", "Placemat: vier Randfelder, eines für jede Person, und ein Feld in der Mitte für die Gruppe.",
                    '<rect x="2" y="2" width="416" height="296" style="fill:#fff;stroke:var(--color-ink);stroke-width:3"/><path d="M2 2 L130 90 M418 2 L290 90 M2 298 L130 210 M418 298 L290 210" class="strich"/>'
                    '<rect x="130" y="90" width="160" height="120" style="fill:var(--color-paper-3);stroke:var(--color-ink);stroke-width:3"/>'
                    + "".join('<text x="%d" y="%d" text-anchor="middle" style="font-size:22px">%s</text>' % t for t in ((210, 145, "Mitte:"), (210, 172, "Gruppe"), (210, 52, "Person 1"), (356, 157, "Person 2"), (210, 264, "Person 3"), (65, 157, "Person 4"))))

FOLIEN = [
    titel(R.PHASE, "Unser Nerven&shy;system", "Auftakt der Reihe, Themenfeld 3.6",
          '<figure class="pr-titel-foto">%s<figcaption>%s</figcaption></figure>' % (bild(G + "nervenzelle/ganz.webp", 1920, 1080, "Eine Nervenzelle mit violettem Zellkern und verzweigten Armen."), "Eigenes 3D-Modell einer Nervenzelle. Farben ausgedacht.")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Was kennst du schon?",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Beschrifte</b> A, B und C in deinem Heft.") + wort(["Ge-hirn", "Rü-cken-mark", "Nerv"]) + R.VORLESEN +
          loesung("A Gehirn, B Rückenmark, C Nerv") + '</div><figure class="pr-foto">' +
          R.koerper(PFEILE, box="0 0 904 990", alt="Umriss eines Menschen mit Nervensystem. A zeigt in den Kopf, B auf die Mitte des Rückens, C auf den Arm.") +
          '<figcaption>%s, Beschriftung ersetzt</figcaption></figure></div>' % R.FOTOS.nachweis("nervensystem").replace("Foto:", "Grafik:")),

    folie("Impuls", kopfzeile("Impuls", 2, "alle, erst still schauen"), "Elfmeter",
          '<div class="el-raster"><div>' + TOR + '</div><div><p class="pr-tipp">Zeitlupe: 10-mal langsamer</p><p class="el-uhr"><span data-zaehler data-bis="0.4" data-stellen="2" data-dauer="4300">0,40</span> s</p>'
          '<p class="pr-gross">Der Ball braucht etwa <b>0,4 Sekunden</b> bis ins Tor.</p><button type="button" class="knopf" data-film-neu>Noch einmal</button></div></div>', "pr-dunkel", "data-film"),

    fragenfeld(3, ["Was muss im Körper des Torwarts in dieser Zeit alles passieren?", "Was davon merkt er bewusst, was nicht?", "Was wollt ihr über euer Nervensystem herausfinden?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 10, "zu viert, Placemat-Vorlage"), "0,4 Sekunden im Tor",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Notiere</b> in deinem Feld, was das Nervensystem des Torwarts in 0,4 Sekunden alles leistet.", "●○○") +
          auftrag(2, "<b>Formuliere</b> in deinem Feld eine Frage zum Nervensystem.", "●●○") +
          auftrag(3, "<b>Einigt euch</b> in der Mitte auf 5 Leistungen und 3 Fragen der Gruppe.") +
          '<p class="pr-hilfe">Das Nervensystem sorgt dafür, dass … <br>Ich vermute, dass …, weil … (●●●)</p></div><div>' + PLACEMAT +
          '<p class="pr-hilfe" style="font-size:22px"><b>Hilfe:</b> Denke an Augen, Beine und Arme, Herz, Gehirn.</p></div></div>'),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 10, "allein, dann alle, Begleitbogen 1 bis 3"), "Stimmt das?",
          auftrag(1, "<b>Entscheide</b> bei jeder Aussage. <b>Begründe</b> eine Entscheidung.", klein=True) +
          '<div class="mythen">' + "".join("<p>%s</p>%s" % (m, STRICHE) for m in MYTHEN) + '</div><p class="pr-tipp">Die Auflösung kommt später in der Reihe.</p>'),

    folie("Sicherung", kopfzeile("Sicherung", 10, "Gruppe, dann alle"), "Unsere Lernlandkarte",
          '<ul class="stationen">' + "".join('<li>%s<b>%s</b><span>%s</span></li>' % s for s in STATIONEN) + '</ul><div class="pr-qr-raster"><div>' +
          auftrag(1, "<b>Ordne</b> eure drei Fragen und die vier Aussagen den Stationen zu.", "●●○", True) +
          auftrag(2, "<b>Begründe</b> eine Zuordnung: An dieser Station beantworten wir die Frage, weil …", "●●●", True) +
          '<p class="pr-tipp">Fragen zu einem anderen Thema kommen in die Ecke „Später“. Tragt eure Fragen auf dem Begleitbogen in Aufgabe 4 ein.</p></div>' +
          qr(R.ORDNER + "lernlandkarte/", "Lernlandkarte") + '</div>'),

    folie("Transfer", kopfzeile("Transfer", 3, "Blitzlicht"), "Unter einer Sekunde",
          auftrag(1, "<b>Nenne</b> eine Situation aus deinem Alltag, in der dein Nervensystem in weniger als 1 Sekunde arbeitet.") + wort(["Sport", "Straße", "Spiel", "Küche"]) +
          '<figure class="pr-foto" style="width:500px">' + bild(B + "herd.webp", 1100, 682, "Eine rot glühende Herdplatte.") + '<figcaption>Eigene 3D-Szene</figcaption></figure>'),

    folie("Reflexion", kopfzeile("Reflexion", 4, "allein, Begleitbogen 5"), "Was kann ich schon?",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' + auftrag(1, "<b>Schätze</b> dich bei jedem Satz ein: ●○○ noch nicht, ●●○ teilweise, ●●● sicher.", klein=True) +
          '<ol class="ich-kann">' + "".join("<li>Ich kann %s</li>" % s for s in ("Sinnesorgane ihren Reizen <b>zuordnen</b>.", "den Bau einer Nervenzelle <b>erklären</b>.", "den Weg vom Reiz zur Reaktion <b>beschreiben</b>.",
                                                                                "Reflex und Reaktion <b>unterscheiden</b>.", "<b>erklären</b>, wie ein Signal von Zelle zu Zelle kommt.", "<b>erklären</b>, wie Drogen im Gehirn wirken.")) +
          '</ol><p class="pr-tipp">Hausaufgabe, freiwillig: Beobachte dich in einer schnellen Situation. Notiere eine neue Frage.</p>'),
]

R.zeige("auftakt", "Unser Nervensystem (Bio 9)", "Präsentation Biologie Klasse 9: Auftakt der Reihe Nervensystem.", FOLIEN, stil=STIL)
