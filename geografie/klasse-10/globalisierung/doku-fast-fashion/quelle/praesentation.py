#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 10, Doku Fast Fashion. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, titel  # noqa: E402

STIL = """
.ff-geld { display: grid; grid-template-columns: 150px 130px minmax(0, 1fr); grid-gap: 10px 18px; -webkit-align-items: center; align-items: center; font-size: 25px; color: var(--color-tinte-kopf); }
.ff-geld img { display: block; width: 150px; height: 84px; object-fit: cover; }
.ff-geld b { font: 700 30px/1.2 Andika, sans-serif; white-space: nowrap; }
.ff-geld i { display: inline-block; height: 40px; margin-right: 14px; background: #8fb58a; vertical-align: middle; }
.ff-geld .lohn i { background: var(--color-sonne); }
.ff-geld .lohn b { font-size: 46px; color: var(--color-sonne); }
.ff-drei { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 18px; margin-bottom: 20px; }
.ff-drei .ge-text { font-size: 24px; }
.ff-drei h3 { font-size: 32px; }
.ff-film { display: grid; grid-template-columns: 150px minmax(0, 1fr); -webkit-align-items: center; align-items: center; margin: 20px 0; padding: 34px 40px; background: rgba(255, 255, 255, .09); color: var(--color-tinte-kopf); text-decoration: none; }
.ff-film svg { display: block; width: 110px; height: 110px; }
.ff-film b { display: block; font: 600 38px/1.25 var(--font-display); }
.ff-film span { font-size: 22px; }
.ff-satz { margin: 0 0 14px; font: 600 36px/1.32 var(--font-display); color: var(--color-ink); }
"""
ABSPIELEN = '<svg viewBox="0 0 104 104" aria-hidden="true"><circle cx="52" cy="52" r="50" fill="#E8A317"/><path d="M41 30l36 22-36 22z" fill="#072311"/></svg>'


def betrag(foto, alt, name, euro, lohn=""):
    """Balken im gleichen Maßstab: 90 € = 90 % der Breite"""
    return '%s<span>%s</span><span%s><i style="width:%.0f%%"></i><b>%d €</b></span>' % (R.FOTOS.img(foto, alt), name, ' class="lohn"' if lohn else "", euro * .8, euro)


FOLIEN = [
    titel(R.PHASE, "Fast Fashion", "Wer näht unsere Kleidung?", R.FOTOS.figur("kleiderberg", "Markthalle voller Kleidung in großen Haufen", "Gebrauchte Kleidung auf einem Markt in Malaysia.", "pr-titel-foto")).replace("Wer näht unsere Kleidung?", "Eine Doku über Näherinnen in Bangladesch"),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Stimmt das?", auftrag(1, "<b>Entscheide</b> bei jeder Aussage zur Baumwolle von letzter Woche: Stimmt sie oder nicht?", "●●○ D–E") + R.aussagen((
        ("Baumwolle braucht sehr viel Wasser.", True, ""), ("Baumwolle wächst bei 5 °C am besten.", False, ""), ("Der Aralsee schrumpfte, weil Wasser auf Baumwollfelder geleitet wurde.", True, ""), ("Die größte Anbaufläche für Baumwolle hat Burkina Faso.", False, ""))) + R.STILL, "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Ein Monat Arbeit", '<div class="ff-geld ub-geld">' + betrag("naehen", "Nähmaschine mit dunklem Stoff", "Lohn im Monat", 70, "x") + betrag("sneaker", "Ein Paar weiße Sneaker", "Sneaker", 90) + betrag("pullover", "Dunkler Strickpullover", "Pullover", 40) + betrag("popcorn", "Schüssel mit Popcorn", "Kinokarte", 12) +
          '</div><p style="margin:10px 0 8px;font-size:25px;color:var(--color-tinte-kopf)">Etwa 70 € verdient eine Näherin in Bangladesch im Monat.</p>' + auftrag(1, "<b>Vergleiche</b> die Beträge. Sammle Beobachtungen.", "●●○ D–E") + '<p class="pr-nachweis ge-fest">Lohn nach ZDF 37 Grad „Fast Fashion – Nähen zum Überleben“ (2023). Die drei Preise sind gerundete Beispiele.</p>' + R.nachweis("naehen", "sneaker", "pullover", "popcorn"), "pr-dunkel ge-dicht"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Wie passt das zu unserer Jacke?", "Welche Frage stellt sich euch?"]),

    folie("Beobachtungsauftrag", kopfzeile("Erarbeitung, Beobachtungsauftrag", 2, "allein"), "Was du beim Film beobachtest", '<div class="ff-drei"><div class="ge-text"><h3>Wer?</h3><p>Wer näht? Wo? Wie alt? Wie lange am Tag?</p></div><div class="ge-text"><h3>Wie viel?</h3><p>Wie viel Geld gibt es? Wie viel Arbeitszeit?</p></div><div class="ge-text"><h3>Wofür?</h3><p>Wofür reicht das Geld? Wofür nicht?</p></div></div>' +
          auftrag(1, "<b>Zeichne</b> auf dein Blatt eine Tabelle mit drei Spalten (Wer? Wie viel? Wofür?). <b>Notiere</b> beim Sehen Stichworte.", "●●○ D–E") + '<p class="pr-hilfe" style="margin-top:20px"><b>●○○</b> Eine Spalte genügt. <b>●●●</b> Notiere auch, wer sonst noch an der Kleidung verdient.</p><p class="pr-tipp" style="font-size:20px">Wenn dich etwas belastet, darfst du kurz wegschauen.</p>', "ge-dicht"),

    folie("Film", kopfzeile("Erarbeitung, Film", 29, "alle"), "37 Grad: Fast Fashion", '<a class="ff-film" href="https://www.zdf.de/video/reportage/37-grad-104/37-fast-fashion-100" target="_blank" rel="noopener">' + ABSPIELEN + '<span><b>Fast Fashion – Nähen zum Überleben</b>ZDF, 2023. Film in der ZDF-Mediathek öffnen</span></a>' +
          auftrag(1, "<b>Notiere</b> beim Sehen Stichworte in deiner Tabelle „Wer? Wie viel? Wofür?“.", "●●○ D–E") + '<p class="pr-tipp">Ton an. Der Film liegt beim ZDF und wird hier nur verlinkt.</p>', "pr-dunkel"),

    folie("Gespräch", kopfzeile("Sicherung, Gespräch", 3, "zu zweit, dann alle"), "Was bleibt?", R.FRAGE + auftrag(1, "<b>Beschreibe</b> mit deiner Tabelle: Was hat dich überrascht?", "●●○ E") + auftrag(2, "<b>Verknüpfe</b> den Film mit unserer Jacke: Von einer Jeans für 22,10 US-Dollar bleiben etwa 0,90 US-Dollar für die Herstellung (Diercke S. 100, M2). Was passt zusammen?", "●●● F–G")),

    folie("Standlinie", kopfzeile("Reflexion, Standlinie", 3, "alle, im Stehen"), "Wer ist verantwortlich?", '<p class="ff-satz">„Wir als Käuferinnen und Käufer sind dafür verantwortlich, dass Näherinnen mehr verdienen.“</p>' + auftrag(1, "<b>Beurteile</b>: Stelle dich auf die Linie und <b>begründe</b> mit einem Satz.", "●●● G–H") + R.stimmen(("stimme voll zu", "stimme eher zu", "unentschieden", "stimme eher nicht zu", "stimme gar nicht zu"), 5) +
          '<p class="pr-tipp">Antippen zählt, wie viele dort stehen.</p><p class="pr-hilfe"><b>Satzbausteine:</b> Ich stimme zu, weil … · Ich stimme nicht zu, weil … · Verantwortlich sind auch Firmen und Staaten, denn …</p><p style="margin:18px 0 0;font-size:24px;font-weight:700">Frohe Weihnachten und erholsame Ferien!</p>', "ge-dicht"),
]

R.zeige("doku-fast-fashion", "Doku Fast Fashion (Geo 10)", "Präsentation Geografie Klasse 10: Arbeit und Lohn von Näherinnen in Bangladesch, mit Film und Standlinie.", FOLIEN, STIL)
