#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Nervensystem, Auftakt „Unser Nervensystem“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, selbst, titel, folie, loesung, qr, bild  # noqa: E402

B = "../../bilder/"

PFEILE = "".join(R.nummer(x, y, n, zx, zy, 40) for n, x, y, zx, zy in (("A", 760, 90, 520, 130), ("B", 760, 330, 462, 470), ("C", 60, 560, 226, 760)))

TOR = R.grafik("0 0 994 559", "Foto: Elfmeter im Stadion, von hinter dem Tor gesehen. Der Schütze hat geschossen, der Ball fliegt, der Torwart springt schon.",
               '<g class="el-bild">' + R.svgbild(B + "elfmeter.webp", 994, 559) + '</g>')

STIL = """<style>
/* Impulsfilm Elfmeter, 5,4 s: Fahrt über das Foto vom Schützen über den Ball zum Torwart. Grundzustand = ganzes Foto */
.el-bild { -webkit-transform-origin: 0 0; transform-origin: 0 0; }
.pr-film-an .el-bild { -webkit-animation: el-bild 5.4s ease-in-out both; animation: el-bild 5.4s ease-in-out both; }
@-webkit-keyframes el-bild { 0%, 10% { -webkit-transform: translate(0, -226px) scale(2.2); } 38% { -webkit-transform: translate(-310px, -358px) scale(2.2); } 68%, 80% { -webkit-transform: translate(-625px, -622px) scale(2.2); } 100% { -webkit-transform: translate(0, 0) scale(1); } }
@keyframes el-bild { 0%, 10% { transform: translate(0, -226px) scale(2.2); } 38% { transform: translate(-310px, -358px) scale(2.2); } 68%, 80% { transform: translate(-625px, -622px) scale(2.2); } 100% { transform: translate(0, 0) scale(1); } }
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
@media (prefers-reduced-motion: reduce) { .el-bild { -webkit-animation: none !important; animation: none !important; } }
</style>
"""

MYTHEN = ["1. „Wir nutzen nur 10 % unseres Gehirns.“", "2. „Nerven sind dünne Röhren, durch die etwas fließt.“",
          "3. „Bei einem Reflex ist das Gehirn nicht beteiligt.“", "4. „Drogen verändern, wie Nervenzellen Signale weitergeben.“"]
STRICHE = '<div class="pr-strich">' + "".join('<div class="pr-strich-feld"><button type="button" class="pr-strich-plus"><b>0</b><span>%s</span></button><button type="button" class="pr-strich-minus" aria-label="Einen Strich zurück bei %s">−</button></div>' % (t, t)
                                              for t in ("stimmt", "stimmt nicht", "weiß nicht")) + '</div>'
G = R.GARDEN
GEHIRN = R.koerper(box="300 30 330 190", alt="Gehirn im Kopf")
STATIONEN = [(R.FOTOS.img("iris", "Iris und Pupille eines Auges, ganz nah"), "1 Sinne", "Sinnesorgane, Reize"),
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
          '<figure class="pr-titel-foto">%s<figcaption>%s</figcaption></figure>' % (bild(G + "nervenzelle/ganz.webp", 1920, 1080, "Eine Nervenzelle mit violettem Zellkern und verzweigten Armen."), R.MODELL_HINWEIS)),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, still, ins Heft"), "Was kennst du schon?",
          '<div class="pr-bild-raster"><div>' + auftrag(1, "<b>Beschrifte</b> A, B und C in deinem Heft.") + wort(["Ge-hirn", "Rü-cken-mark", "Nerv"]) + R.VORLESEN +
          loesung("A Gehirn, B Rückenmark, C Nerv") + '</div><figure class="pr-foto">' +
          R.koerper(PFEILE, box="0 0 904 990", alt="Umriss eines Menschen mit Nervensystem. A zeigt in den Kopf, B auf die Mitte des Rückens, C auf den Arm.") +
          '<figcaption>%s, Beschriftung ersetzt</figcaption></figure></div>' % R.FOTOS.nachweis("nervensystem").replace("Foto:", "Grafik:")),

    folie("Impuls", kopfzeile("Impuls", 2, "alle, erst still schauen"), "Elfmeter",
          '<div class="el-raster"><div>' + TOR + '</div><div><p class="pr-tipp">Das Foto zeigt einen Augenblick. Die Uhr läuft 10-mal langsamer.</p><p class="el-uhr"><span data-zaehler data-bis="0.4" data-stellen="2" data-dauer="4300">0,40</span> s</p>'
          '<p class="pr-gross">Der Ball braucht etwa <b>0,4 Sekunden</b> bis ins Tor.</p><button type="button" class="knopf" data-film-neu>Noch einmal</button><p class="pr-nachweis" style="margin-top:16px">' + R.FOTOS.nachweis("elfmeter") + '</p></div></div>', "pr-dunkel", "data-film"),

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
          '<div style="width:500px">' + R.FOTOS.figur("herd", "Ein Herd mit runden Kochplatten. Am Schalter leuchtet eine rote Lampe.") + '</div>'),

    folie("Reflexion", kopfzeile("Reflexion", 4, "allein, Begleitbogen 5"), "Was kann ich schon?",
          '<p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>' + auftrag(1, "<b>Schätze</b> dich bei jedem Satz ein: ●○○ noch nicht, ●●○ teilweise, ●●● sicher.", klein=True) +
          '<ol class="ich-kann">' + "".join("<li>Ich kann %s</li>" % s for s in ("Sinnesorgane ihren Reizen <b>zuordnen</b>.", "den Bau einer Nervenzelle <b>erklären</b>.", "den Weg vom Reiz zur Reaktion <b>beschreiben</b>.",
                                                                                "Reflex und Reaktion <b>unterscheiden</b>.", "<b>erklären</b>, wie ein Signal von Zelle zu Zelle kommt.", "<b>erklären</b>, wie Drogen im Gehirn wirken.")) +
          '</ol><p class="pr-tipp">Hausaufgabe, freiwillig: Beobachte dich in einer schnellen Situation. Notiere eine neue Frage.</p>'),
]

R.zeige("auftakt", "Unser Nervensystem (Bio 9)", "Präsentation Biologie Klasse 9: Auftakt der Reihe Nervensystem.", FOLIEN, stil=STIL)
