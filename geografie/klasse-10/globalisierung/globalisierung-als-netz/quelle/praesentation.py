#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 10, Globalisierung als Netz (Wirkungsgefüge). Schreibt ../index.html
Legefläche und mögliches Ergebnis: gefuege.js. Fotos: tools/geo-aeltere-bilder/fotos.py, Schiff und Laden aus der Reihe."""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import Bilder, auftrag, folie, fragenfeld, kopfzeile, titel  # noqa: E402
from praes_uebung import zwei  # noqa: E402

F = Bilder("bilder", os.path.join(HIER, "bilder.json"))
STIL = """
.pr-titel-bild h1 { font-size: 78px; }
.gn-foto img { display: block; width: 100%; height: auto; }
.gn-verben span { display: inline-block; margin: 0 8px 8px 0; padding: 4px 14px; border: 2px solid var(--color-ink); font-size: 23px; font-weight: 700; }
.gn-leiste { margin: 0 0 10px; }
.gn-leiste button { min-height: 46px; margin: 0 8px 0 0; padding: 2px 16px; border: 2px solid var(--color-ink); border-radius: 0; background: var(--color-paper); font: inherit; font-size: 20px; color: var(--color-ink); cursor: pointer; }
.gn-leiste button[aria-pressed="true"] { background: var(--color-ink); color: var(--color-paper); }
.gn-leiste button.voll { border-color: var(--color-accent); background: var(--color-accent); color: #fff; }
#r-count { font-size: 20px; }
#gcanvas { position: relative; width: 100%; height: 448px; box-sizing: border-box; background: #fff; border: 2px solid var(--color-ink); overflow: hidden; -ms-touch-action: none; touch-action: none; }
#gsvg { position: absolute; left: 0; top: 0; width: 100%; height: 100%; z-index: 1; color: #8A2F1C; pointer-events: none; }
#gsvg marker path, #refwrap marker path { fill: #8A2F1C; }
.gcard { position: absolute; z-index: 2; box-sizing: border-box; width: 172px; padding: 6px 8px; -webkit-transform: translate(-50%, -50%); transform: translate(-50%, -50%); border: 2px solid var(--color-ink); background: var(--color-paper-2); font-size: 19px; font-weight: 700; line-height: 1.2; text-align: center; cursor: grab; -webkit-user-select: none; user-select: none; touch-action: none; }
.gcard.drag { z-index: 5; box-shadow: 0 6px 16px rgba(0, 0, 0, .28); }
.gcard.zentrum { background: #E9B93A; }
.gcard.pending { outline: 5px solid var(--color-accent); }
.alabel { position: absolute; z-index: 3; min-height: 36px; padding: 1px 12px; -webkit-transform: translate(-50%, -50%); transform: translate(-50%, -50%); border: 2px solid #8A2F1C; border-radius: 0; background: #fff; color: #8A2F1C; font: 700 19px/1.2 Andika, sans-serif; white-space: nowrap; cursor: pointer; }
.alabel.empty { border-style: dashed; }
.menu { position: absolute; z-index: 9; box-sizing: border-box; width: 470px; max-width: 98%; padding: 10px 4px 4px 10px; border: 2px solid var(--color-ink); background: var(--color-paper); box-shadow: 0 8px 24px rgba(0, 0, 0, .3); }
.menu button { min-height: 44px; margin: 0 6px 6px 0; padding: 2px 14px; border: 2px solid var(--color-ink); border-radius: 0; background: #fff; color: var(--color-ink); font: 700 19px/1.2 Andika, sans-serif; cursor: pointer; }
.menu .del { border-color: #A3281C; color: #A3281C; }
#refwrap svg { display: block; width: 100%; height: auto; }
.rnode rect { fill: var(--color-paper-2); stroke: #1b241d; stroke-width: 2; }
.rnode.hot rect { fill: #E9B93A; }
.rnode text { fill: #1b241d; font: 700 18px Andika, sans-serif; text-anchor: middle; }
.rarrow { fill: none; stroke: #8A2F1C; stroke-width: 3; opacity: 0; -webkit-transition: opacity .35s; transition: opacity .35s; }
.rlabel { fill: #8A2F1C; font: 700 17px Andika, sans-serif; opacity: 0; -webkit-transition: opacity .35s; transition: opacity .35s; }
.rarrow.on, .rlabel.on { opacity: 1; }
.gn-text p { margin: 0 0 9px; font-size: 23px; line-height: 1.42; }
.gn-wort { display: inline; margin: 0; padding: 0 3px; border: 0; border-bottom: 3px dotted var(--color-accent); border-radius: 0; background: none; font: inherit; color: inherit; cursor: pointer; }
.gn-wort[aria-pressed="true"] { border-bottom: 3px solid #1b241d; background: #F2D27A; font-weight: 700; }
.gn-weg { display: grid; grid-template-columns: repeat(5, 1fr); grid-gap: 10px; margin: 0 0 12px; }
.gn-weg img { display: block; width: 100%; height: 124px; object-fit: cover; }
.gn-weg span { display: block; margin-top: 4px; font-size: 18px; line-height: 1.25; }
.gn-stand { display: grid; grid-template-columns: repeat(3, 1fr); grid-gap: 18px; }
.gn-stand .ub-zahl { display: block; width: 100%; min-height: 150px; padding: 12px; border: 2px solid var(--color-ink); background: var(--color-paper-2); font-size: 24px; font-weight: 700; text-align: center; }
.gn-stand .ub-anz { display: block; min-height: 66px; font: 700 54px/66px Andika, sans-serif; color: var(--color-accent); }
.gn-stand .ub-anz:empty::before { content: "0"; }
html.lp-lesen-schmal .pr-folie #gcanvas { height: 560px !important; }
html.lp-lesen-schmal .pr-folie #gcanvas .gcard { width: 31% !important; padding: 5px 2px; font-size: 13px !important; overflow-wrap: break-word; }
html.lp-lesen-schmal .pr-folie #refwrap { overflow-x: auto; -webkit-overflow-scrolling: touch; }
html.lp-lesen-schmal .pr-folie #refwrap svg { width: 800px !important; max-width: none !important; }
html.lp-lesen-schmal .pr-folie .alabel { font-size: 14px !important; }
html.lp-lesen-schmal .pr-folie .gn-leiste button { margin-bottom: 8px; }
html.lp-lesen-schmal .pr-folie .gn-weg { grid-template-columns: 1fr 1fr !important; }
html.lp-lesen-schmal .pr-folie .gn-stand { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .gn-stand .ub-zahl { min-height: 90px; }
"""


def foto(name, alt):
    return '<div class="gn-foto">%s</div>' % F.img(name, alt)


def nachweis(*namen):
    return '<p class="pr-nachweis ge-fest">%s</p>' % " · ".join((F if n in F.daten else R.FOTOS).nachweis(n) for n in namen)


w = lambda text: '<button type="button" class="gn-wort" aria-pressed="false">%s</button>' % text
VERBEN = "".join("<span>%s</span>" % v for v in ("ermöglicht", "senkt", "steuert", "verlagert", "verbindet", "führt zu"))
WEG = ((F, "mine", "Tagebau: Eine Bergwand ist stufenweise abgetragen", "Rohstoffe"), (F, "handy", "Smartphone auf weißem Grund", "Bau und Entwurf"), (F, "container", "Gestapelte Container in einem Hafen", "Container"), (R.FOTOS, "schiff", "Containerschiff auf dem Meer", "Transport"), (F, "bangalore", "Bürogebäude eines Computer-Konzerns in Bangalore", "Büros in Bangalore"))

FOLIEN = [
    titel(R.PHASE, "Globalisierung als Netz", "Ein Wirkungsgefüge legen", F.figur("container", "Bunte Container in einem Hafen, dahinter Hochhäuser", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein"), "Erinnerst du dich?", auftrag(1, "<b>Erkläre</b> in 2 Sätzen, warum Singapur eine Global City ist.", "●●○ F") + '<p class="pr-tipp">Schreibe in dein Heft. Du darfst dir die Aufgabe vorlesen lassen.</p>'),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Schau genau hin", '<div class="gn-foto" style="width:780px;max-width:100%">' + F.img("singapur", "Hafen von Singapur mit sehr vielen Containern und Kränen, direkt dahinter Hochhäuser") + '</div>' + nachweis("singapur"), "pr-dunkel ge-dicht"),

    fragenfeld(3, ["Wie …?", "Warum …?", "Was passiert, wenn …?"]).replace('<div class="pr-fragenfeld"', auftrag(1, "<b>Formuliere</b> eine Frage in einem Satz. Tausche sie mit deiner Partnerin oder deinem Partner aus.", "●●○ F") + '<div class="pr-fragenfeld"'),

    folie("Auftrag", kopfzeile("Erarbeitung", 1, "Vierergruppe"), "Wirkungsgefüge legen", R.FRAGE + zwei(
        auftrag(1, "<b>Verknüpfe</b> die 12 Begriffskarten auf dem Blatt.", "●●○ F") + auftrag(2, "<b>Beschrifte</b> jeden Pfeil mit einem Verb.", "●●○ F") + auftrag(3, "<b>Begründe</b> in einem Satz: Welcher Begriff steht im Zentrum?", "●●● G") + '<p class="pr-tipp">Ihr habt 15 Minuten.</p>',
        '<h3 style="margin:0 0 10px;font-size:26px">Verben</h3><p class="gn-verben" style="margin:0 0 16px">' + VERBEN + '</p><p class="pr-hilfe"><b>Satzbausteine:</b><br>Weil …, kann …<br>Dadurch …</p>', "minmax(0,1fr) 440px")),

    folie("Legefläche", kopfzeile("Erarbeitung", 15, "Vierergruppe"), "Lege das Gefüge",
          '<p class="gn-leiste"><button type="button" id="m-move" aria-pressed="true">Verschieben</button><button type="button" id="m-arrow" aria-pressed="false">Pfeil ziehen</button><button type="button" id="m-center" aria-pressed="false">Zentrum</button><button type="button" id="g-hint">Startkette</button><button type="button" id="g-reset">Neu</button></p>'
          '<div id="gcanvas" aria-label="Legefläche für Begriffskarten"><svg id="gsvg"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z"/></marker></defs><g id="glines"></g></svg></div>'
          '<p class="pr-tipp" id="ghint" role="status" style="margin-top:8px">Verschieben: Karten mit dem Finger oder der Maus ziehen.</p>', "ge-dicht"),

    folie("Ergebnis", kopfzeile("Sicherung", 5, "alle"), "Mögliches Ergebnis",
          '<p class="gn-leiste"><button type="button" class="voll" id="r-next">Nächster Zusammenhang</button><button type="button" id="r-all">Alle</button><button type="button" id="r-reset">Neu</button><span id="r-count">0 von 11</span></p><div id="refwrap"></div>', "ge-dicht"),

    folie("M2", kopfzeile("Erarbeitung, Material", 2, "alle"), "M2: Der Weg eines Smartphones",
          '<div class="gn-weg">' + "".join('<div>%s<span>%s</span></div>' % (q.img(n, a), t) for q, n, a, t in WEG) + '</div><div class="gn-text"><p>' + w("Ein Konzern") + ' aus den USA entwirft das Smartphone. ' + w("Die Zentrale") + ' liegt in einer ' + w("Global City") + '. Die Rohstoffe kommen aus Afrika, Südamerika und Australien. Die Chips werden in Ostasien gebaut.</p>'
          '<p>In China oder Vietnam ' + w("bauen Arbeiter alles zusammen") + ', denn die ' + w("Löhne sind dort niedrig") + '. Ein Schiff bringt die Geräte im ' + w("Container") + ' nach Hamburg. Von dort geht das Smartphone in einen Laden in Berlin.</p>'
          '<p>Die Software wird auch in ' + w("Bangalore") + ' in Indien entwickelt: ein ' + w("Dienstleistungsexport") + '.</p></div>' + auftrag(1, "<b>Markiere</b> die Begriffe, die du aus deinem Gefüge wiedererkennst. Tippe sie an. <span id=\"m2count\" role=\"status\">0 von 8 markiert</span>", "●○○ E") +
          '<p class="pr-nachweis ge-fest">Vereinfachtes Beispiel, kein Originaltext. %s</p>' % " · ".join(q.nachweis(n) for q, n, _, _ in WEG), "ge-dicht"),

    folie("Transfer", kopfzeile("Transfer", 10, "allein"), "Dein Smartphone", R.FRAGE + zwei(
        auftrag(1, "<b>Beschreibe</b> mithilfe von M2 den Weg eines Smartphones vom Entwurf bis zum Kunden.", "●○○ F–G") + auftrag(2, "<b>Erkläre</b> mithilfe von M1 und M2, welche Begriffe deines Gefüges dabei eine Rolle spielen. Nenne mindestens vier und verwende Verben.", "●●○ G") + auftrag(3, "<b>Beurteile</b>, wer im Netz am meisten profitiert. Begründe mit zwei Kriterien.", "●●● H"),
        '<p class="pr-hilfe"><b>Wortspeicher:</b> Glo-ba-li-sie-rung · Han-dels-strö-me · Kon-zern · Pro-duk-ti-ons-stand-or-te · Lohn-kos-ten</p><p class="pr-hilfe"><b>Satzbausteine:</b><br>Weil …, kann …<br>Dadurch …<br>Am meisten profitiert …, denn …</p>', "minmax(0,1fr) 400px"), "ge-dicht"),

    folie("Reflexion", kopfzeile("Reflexion", 5, "allein"), "Was sitzt, was nicht?", '<div data-zaehlen="zahl"><div class="gn-stand">' + "".join('<div><button type="button" class="ub-zahl"><span class="ub-anz"></span><span>%s</span></button></div>' % t for t in ("Das muss ich noch üben", "Das ist fast sicher", "Das kann ich erklären")) +
          '</div><div class="ub-knoepfe"><button type="button" class="knopf ub-rueck">Rückgängig</button><button type="button" class="knopf ub-neu">Zähler zurücksetzen</button></div></div><div style="height:14px"></div>' + auftrag(1, "<b>Schreibe</b> einen Satz: Welcher Zusammenhang war heute neu für dich?", "●●○ F")),
]

R.zeige("globalisierung-als-netz", "Globalisierung als Netz (Geo 10)", "Präsentation Geografie Klasse 10: Begriffe der Globalisierung zu einem Wirkungsgefüge verknüpfen und auf den Weg eines Smartphones übertragen.", FOLIEN, STIL,
        "<script>\n" + open(os.path.join(HIER, "gefuege.js"), encoding="utf-8").read() + "</script>\n", direkt=True)
