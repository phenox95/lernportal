#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 9, Mini-COP31. Schreibt ../praesentation/index.html
Rollen ziehen, Phasenuhr, Abstimmungstafel mit QR-Leser und Kriterien: ../assets/praesentation.js. Rollennamen: ../assets/rollen.js"""
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, "..", "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import PORTAL, auftrag, folie, fragenfeld, kopfzeile, selbst, titel  # noqa: E402

STIL = """
.co-film { display: block; padding: 26px 30px 24px; background: var(--color-tinte); color: var(--color-tinte-kopf); text-decoration: none; }
.co-film svg { display: block; width: 104px; height: 104px; margin: 34px auto 30px; }
.co-film b { display: block; font: 600 32px/1.25 var(--font-display); }
.co-film span { font-size: 19px; }
.co-rollen { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 12px; margin-top: 12px; }
.co-rollen > div { display: grid; grid-template-columns: minmax(0, 1fr) 116px; grid-gap: 10px; -webkit-align-items: center; align-items: center; padding: 8px 8px 8px 16px; background: var(--color-paper-2); }
.co-rollen b { display: block; font-size: 23px; line-height: 1.2; }
.co-rollen .dran { background: var(--color-tinte); color: var(--color-tinte-kopf); }
.co-rollen small { font-size: 16px; }
.co-rollen .pr-qr { width: 116px; height: 116px; box-sizing: border-box; margin: 0; padding: 5px; background: #fff; }
.co-rollen .pr-qr svg { display: block; width: 100%; height: 100%; }
.co-phasen button { display: grid; grid-template-columns: 48px minmax(0, 1fr) auto; width: 100%; min-height: 62px; margin: 0 0 8px; padding: 6px 16px; -webkit-align-items: center; align-items: center; border: 0; background: var(--color-paper-2); font: inherit; font-size: 25px; text-align: left; color: var(--color-ink); cursor: pointer; }
.co-phasen b { font-size: 28px; }
.co-phasen button[aria-current] { background: var(--color-tinte); color: var(--color-tinte-kopf); font-weight: 700; }
.co-phasen .fertig b::after { content: " ✓"; color: #1F6A19; }
.co-uhr { margin: 0; font: 700 150px/1.1 Andika, sans-serif; text-align: center; color: var(--color-ink); }
.co-uhr.aus { color: var(--color-reiz); }
.co-text { min-height: 108px; margin: 4px 0 12px; font-size: 24px; line-height: 1.35; text-align: center; }
.co-mitte.co-mitte { -webkit-justify-content: center; justify-content: center; }
.co-antrag { padding: 10px 16px 12px; background: var(--color-paper-2); }
.co-antrag h3 { margin: 0 0 6px; font-size: 25px; }
.co-varianten { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 8px; margin-bottom: 10px; }
.co-varianten button { min-height: 46px; border: 2px solid var(--color-ink); background: var(--color-paper); font: inherit; font-size: 21px; color: var(--color-ink); cursor: pointer; }
.co-varianten button[aria-pressed="true"] { background: var(--color-ink); color: var(--color-paper); }
.co-stimmen { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 8px; }
.co-stimmen button { display: grid; grid-template-columns: minmax(0, 1fr) auto; -webkit-align-items: center; align-items: center; min-height: 58px; padding: 2px 14px; border: 2px solid var(--color-rule-2); background: #fff; font: inherit; font-size: 19px; line-height: 1.2; text-align: left; color: var(--color-ink); cursor: pointer; }
.co-stimmen button b { min-width: 62px; font-size: 24px; text-align: right; }
.co-stimmen [data-v="ja"] { border-color: #1F6A19; background: #e2efda; }
.co-stimmen [data-v="nein"] { border-color: #a5281b; background: #f8dfd8; }
.co-stimmen [data-v="enth"] { border-color: var(--color-ink); }
.co-ohne { margin: 8px 0 0; font-size: 17px; line-height: 1.35; color: var(--color-muted); }
.co-urteil { min-height: 64px; box-sizing: border-box; margin: 10px 0 0; padding: 6px 14px; border-left: 6px solid var(--color-rule-2); background: #fff; font-size: 22px; font-weight: 700; line-height: 1.3; }
.co-urteil small { display: block; font-size: 17px; font-weight: 400; }
.co-urteil.ja { border-color: #1F6A19; background: #e2efda; }
.co-urteil.nein { border-color: #a5281b; background: #f8dfd8; }
.co-komp { position: absolute; z-index: 5; left: 120px; right: 140px; top: 190px; padding: 24px 30px; border: 3px solid var(--color-ink); background: var(--color-paper); font-size: 26px; }
.co-komp p { margin: 12px 0; }
.co-scan { position: absolute; z-index: 5; right: 96px; bottom: 80px; width: 380px; border: 3px solid var(--color-ink); background: #000; }
.co-scan video { display: block; width: 100%; height: auto; }
.co-komp[hidden], .co-scan[hidden], .co-komp-knopf[hidden] { display: none; }
html.lp-lesen-schmal .pr-folie .co-komp { left: 0; right: 0; }
.co-krit { display: grid; grid-template-columns: minmax(0, 1fr) 400px; -webkit-align-items: center; align-items: center; padding: 10px 0; border-bottom: 2px solid var(--color-rule); }
.co-krit p { margin: 0; font-size: 26px; }
.co-krit .ub-jn button { min-width: 116px; }
.co-stand { font-size: 23px; line-height: 1.5; min-height: 290px; }
.co-vgl td[contenteditable] { background: #fff; }
.co-vgl .pr-tab { font-size: 21px; }
"""
rollen_js = open(os.path.join(HIER, "..", "assets", "rollen.js"), encoding="utf-8").read()
ROLLEN = re.findall(r"^\s*(\d):\{n:'([^']+)',s:'([^']+)'", rollen_js, re.M)
assert len(ROLLEN) == 6
ABSPIELEN = '<svg viewBox="0 0 104 104" aria-hidden="true"><circle cx="52" cy="52" r="50" fill="#E8A317"/><path d="M41 30l36 22-36 22z" fill="#072311"/></svg>'


def krit(text):
    return '<div class="co-krit"><p>%s</p><p class="ub-jn" role="group" aria-label="%s">%s</p></div>' % (text, text, "".join('<button type="button" data-w="%s" aria-pressed="false">%s</button>' % x for x in (("j", "Ja"), ("t", "Teils"), ("n", "Nein"))))


FOLIEN = [
    titel("Geografie, Klasse 9, Klimawandel", "Mini-COP31", "Ihr verhandelt über das Klima", R.FOTOS.figur("plenum", "Großer Saal mit vielen Tischreihen. Hunderte Menschen sitzen vor einer Bühne.", "Saal bei einem Treffen der UN-Klimakonferenz.", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:84px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein"), "Erinnerst du dich?", auftrag(1, "<b>Entscheide</b>: richtig oder falsch? Tippe an.", "●●○ E") + R.aussagen((
        ("Wind und Sonne sind erneuerbare Energien.", True, ""), ("Erdöl entsteht in wenigen Jahren.", False, "Erdöl braucht Jahrmillionen."),
        ("Beim Verbrennen von Kohle, Öl und Gas entsteht CO<sub>2</sub>.", True, ""), ("Eine Dunkelflaute ist eine Zeit mit viel Wind und Sonne.", False, "Dunkelflaute heißt wenig Wind und Sonne."))) +
        '<div style="height:14px"></div>' + auftrag(2, "<b>Begründe</b> eine falsche Aussage in einem Satz.", "●●● F") + '<p class="pr-tipp">Du darfst dir die Aussagen vorlesen lassen.</p>', "ge-dicht"),

    folie("Film", kopfzeile("Einstieg, Film", 5, "alle"), "Die Weltklimakonferenz: kurz erklärt", R.zwei(auftrag(1, "<b>Nenne</b> beim Schauen: Wer verhandelt? Wie wird entschieden?", "●●○ E") + '<p class="pr-hilfe">Schreibe Stichwörter in dein Heft.</p><p class="pr-tipp">Antippen öffnet YouTube in einem neuen Tab. Danach kommen wir hierher zurück.</p>',
          '<a class="co-film" href="https://youtu.be/f5Vqv1Kugyg" target="_blank" rel="noopener"><span>Film von Germanwatch</span>' + ABSPIELEN + '<b>Die Weltklimakonferenz: kurz erklärt</b><span>youtu.be/f5Vqv1Kugyg</span></a>', "minmax(0,1fr) 580px"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 3, "alle"), "COP31 in Antalya: zwei Entwürfe", '<div data-schalter>' + R.entwuerfe("Kohle, Öl und Gas", '<p data-teil="weg">Kohle, Öl, Gas · Kohle, Öl, Gas</p>') +
          '<p style="margin:18px 0 0"><button type="button" class="knopf voll" data-k="weg">Streichungen zeigen</button></p></div><p class="pr-nachweis ge-fest">Quelle: Reuters, ORF (19.11.2026). Blätter: Schema, eigene Zeichnung.</p>', "pr-dunkel ge-dicht"),

    fragenfeld(4, R.IMPULSE),

    folie("Rollen", kopfzeile("Erarbeitung, Rollen", 18, "Gruppen"), "Eure Rolle bei der Mini-COP", auftrag(1, "<b>Lies</b> deine Rollenkarte. <b>Nenne</b> zwei Dinge, die deiner Rolle wichtig sind.", "●●○ E") + auftrag(2, "<b>Erschließe</b> M-R1 bis M-R3. <b>Beurteile</b> in der Tabelle, welche Variante zu eurer Rolle passt. <b>Bearbeite</b> R1 bis R5.", "●●● F–G") +
          auftrag(3, "<b>Bearbeite</b> danach Arbeitsblatt Seite 1, Aufgabe 1 bis 3.", "●●● E–G") + '<div class="co-rollen">' + "".join('<div data-rolle="%s"><p style="margin:0"><b>%s %s</b><small>%s</small></p><div class="pr-qr" data-qr="%sgeografie/klasse-9/klimawandel/mini-cop31/rolle/?r=%s" role="img" aria-label="QR-Code zur Rollenkarte %s"></div></div>' % (n, n, name, s, PORTAL, n, name) for n, name, s in ROLLEN) +
          '</div><div class="ub-knoepfe" style="margin-top:12px"><button type="button" class="knopf voll" id="co-ziehe">Rolle ziehen</button><span id="co-zug" aria-live="polite" style="font-size:24px"></span></div>', "ge-dicht"),

    folie("Phasenuhr", kopfzeile("Erarbeitung, Mini-COP", 24, "Gruppen"), "Mini-COP: Phasenuhr", R.zwei('<div class="co-phasen" id="co-phasen"></div>', '<p class="co-uhr" id="co-uhr" role="timer" aria-live="off">06:00</p><p class="co-text" id="co-text"></p><div class="ub-knoepfe co-mitte"><button type="button" class="knopf voll" id="co-go">Start</button><button type="button" class="knopf" id="co-weiter">Nächste Phase</button><button type="button" class="knopf" id="co-anfang">Zurück auf Anfang</button></div>', "500px minmax(0,1fr)")),

    folie("Abstimmung", kopfzeile("Erarbeitung, Mini-COP", 5, "alle"), "Abstimmung: Wer sagt Nein?", '<div id="co-tafel" class="ge-zwei" style="grid-template-columns:repeat(2,minmax(0,1fr));grid-gap:20px"></div>'
          '<div class="ub-knoepfe" style="margin-top:12px"><button type="button" class="knopf voll" id="co-scan">Ergebnisse einscannen</button><button type="button" class="knopf co-komp-knopf" id="co-komp-auf" hidden>Kompromisse anzeigen</button><span id="co-stand" aria-live="polite" style="font-size:18px">Ein Antrag gilt, wenn keine stimmberechtigte Gruppe Nein sagt. Enthaltung ist erlaubt.</span></div>'
          '<div class="co-komp" id="co-komp" role="dialog" aria-label="Kompromisse" hidden><b>Kompromiss-Vorschläge der Präsidentschaft</b><div id="co-komp-text"></div><button type="button" class="knopf" id="co-komp-zu">Schließen</button></div><div class="co-scan" id="co-kamera" hidden><video id="co-video" playsinline muted></video></div>', "ge-dicht", 'id="co-abstimmung"'),

    folie("Die echte COP", kopfzeile("Vergleich", 14, "zu zweit, dann allein"), "Und was sagt die echte COP?", R.zwei('<div class="ub-schreib co-stand" contenteditable="true" role="textbox" aria-multiline="true" aria-label="Stand der COP31, zum Ändern antippen"><b>Stand:</b> Fr 20.11.2026, __:__ Uhr<br><b>Quelle:</b> Reuters (19.11.), UN News (18.11.)<br><b>Beschluss oder Entwurf:</b> Noch kein Beschluss. Gekürzter Entwurf vom Donnerstag.<br><b>Kohle, Öl, Gas:</b> Im Entwurf nicht mehr genannt.<br><b>Geld:</b> Streit, wer zahlt.</div><p class="pr-tipp">Der Text lässt sich antippen und ändern.</p>',
          auftrag(5, "<b>Vergleiche</b> euren Beschluss zu Antrag 1 mit dem Entwurf vom Donnerstag.", "●●● F") + '<div class="co-vgl"><table class="pr-tab"><thead><tr><th></th><th>Unser Beschluss</th><th>Entwurf (Do. 19.11.)</th></tr></thead><tbody><tr><td>Kohle, Öl, Gas</td><td contenteditable="true" role="textbox" aria-label="Unser Beschluss zu Kohle, Öl, Gas"></td><td>nicht erwähnt</td></tr><tr><td>mehr Strom</td><td contenteditable="true" role="textbox" aria-label="Unser Beschluss zu mehr Strom"></td><td>Elektrifizierung und nationale Energiepläne</td></tr></tbody></table></div><div style="height:16px"></div>' +
          auftrag(6, "<b>Erkläre</b>, warum ein Satz zu fossilen Energien im Konsens schnell verschwinden kann.", "●●● F"), "470px minmax(0,1fr)"), "ge-dicht"),

    folie("Urteil", kopfzeile("Urteil", 10, "allein"), "Ist die COP31 ein Erfolg?", '<p class="pr-unsere">Unsere Frage: <b data-leitfrage></b></p>' + auftrag(7, "<b>Beurteile</b>, ob die COP31 ein Erfolg ist. <b>Prüfe</b> die Kriterien und <b>begründe</b> dein Urteil.", "●●● G") +
          '<div id="co-krit">' + krit("Bleibt das 1,5-Grad-Ziel geschützt?") + krit("Haben alle zugestimmt?") + krit("Hilft der Text armen Ländern?") + '</div><p class="pr-hilfe" id="co-waage" aria-live="polite" style="margin-top:18px;font-size:24px">Tippe zu jedem Kriterium. Dann <b>begründe</b>, welches Kriterium für dich am meisten zählt.</p>', "ge-dicht"),

    folie("Exit-Ticket", kopfzeile("Reflexion", 4, "allein"), "Exit-Ticket", selbst(("Ich kann <b>erklären</b>, warum Beschlüsse im Konsens schwächer werden.", "Ich kann einen Beschluss mit dem echten Entwurf <b>vergleichen</b>.", "Ich kann mit Kriterien <b>beurteilen</b>, ob die COP31 ein Erfolg ist.")) +
          '<div style="height:22px"></div>' + auftrag(8, "<b>Schreibe</b> einen Satz: Das nehme ich heute mit: …", "●●○ E"), "ge-dicht"),
]
SKRIPT = '<script src="../assets/rollen.js" defer></script>\n<script src="../assets/praesentation.js" defer></script>\n'

R.zeige("klimawandel/mini-cop31", "Mini-COP31 (Geo 9)", "Präsentation Geografie Klasse 9: Mini-COP31 mit Rollen, Phasenuhr und Abstimmungstafel.", FOLIEN, "praes-g9-mini-cop31", STIL, SKRIPT)
