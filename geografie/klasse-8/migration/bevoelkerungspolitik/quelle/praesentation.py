#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 8, Bevölkerungspolitik in China und Indien. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, loesung, qr, selbst, titel  # noqa: E402,F401

STIL = """
.bp-satz { max-width: 1060px; margin: 26px 0 34px; font: 600 50px/1.32 var(--font-display); color: var(--color-tinte-kopf); }
.bp-satz b { color: var(--color-sonne); font-weight: 600; }
.bp-fakt { margin: 0 0 8px; padding: 7px 18px; background: rgba(255, 255, 255, .09); font-size: 20px; line-height: 1.3; color: var(--color-tinte-ink); }
.bp-fakt b { display: block; font: 700 24px/1.3 Andika, sans-serif; color: var(--color-sonne); }
.bp-geb { display: block; width: 100%; height: auto; }
.bp-geb text { font-family: Andika, sans-serif; font-size: 19px; fill: var(--color-tinte-ink); }
.bp-geb .w { font-weight: 700; font-size: 22px; fill: var(--color-tinte-kopf); }
.bp-tab .pr-tab { font-size: 21px; }
.bp-tab .pr-tab td { width: 43%; }
.bp-tab .pr-tab td:first-child { width: 14%; }
.bp-tab .ub-deck { display: block; width: 100%; min-height: 58px; padding: 4px 12px; border: 2px dashed var(--color-rule-2); background: var(--color-druck-papier); text-align: left; font-size: 21px; line-height: 1.3; }
.bp-tab .ub-deck.offen { border-style: solid; }
.bp-stimmen { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 16px; }
.bp-stimmen p { margin: 0; padding: 12px 18px; border-left: 4px solid var(--color-accent); background: var(--color-druck-papier); font-size: 21px; line-height: 1.35; }
.bp-stimmen b { display: block; font-size: 18px; }
.bp-klein .ub-zahl { min-height: 104px; }
.bp-klein .ub-anz { min-height: 50px; font-size: 42px; line-height: 50px; }
"""
GEBURTEN = ((2021, 10.62), (2022, 9.56), (2023, 9.02), (2024, 9.54), (2025, 7.92))
TABELLE = (("Ziel", "zuerst weniger Wachstum, heute mehr Geburten", "weniger Wachstum"), ("Mittel", "Ein-Kind-Regel mit Geldstrafen, heute Geld für Kinder", "Programm seit 1952, Werbung, Sterilisation (zeitweise mit Zwang)"),
           ("Folge heute", "wenige Geburten, Bevölkerung schrumpft seit 2022", "etwa 2 Kinder je Frau, Bevölkerung wächst noch"), ("Rolle der Frau", "Viele Frauen arbeiten und lernen lange. Das senkt die Kinderzahl.", "Meist werden Frauen sterilisiert, Männer kaum."))


def geburten():
    s = ['<svg class="bp-geb" viewBox="0 0 560 226" style="margin-top:14px" role="img" aria-label="Säulendiagramm: Geburten in China in Millionen. %s"><text x="0" y="18">Geburten in China, in Millionen</text>' % ", ".join("%d: %s" % (j, str(v).replace(".", ",")) for j, v in GEBURTEN)]
    for i, (j, v) in enumerate(GEBURTEN):
        x, h = 8 + i * 112, v * 12
        s.append('<rect x="%d" y="%.1f" width="84" height="%.1f" fill="%s"/><text class="w" x="%d" y="%.1f" text-anchor="middle">%s</text><text x="%d" y="220" text-anchor="middle">%d</text>' % (x, 196 - h, h, "#E8A317" if i == 4 else "#8fb58a", x + 42, 188 - h, ("%.2f" % v).replace(".", ","), x + 42, j))
    return "".join(s) + '<path d="M0 196H560" stroke="#E9EFDD" stroke-width="2"/></svg>'


def deck(t):
    return '<td><button type="button" class="ub-deck" aria-label="Lösung zeigen"><span class="ub-darunter">%s</span></button></td>' % t


FOLIEN = [
    titel(R.PHASE, "Bevölkerungs\u00adpolitik", "China und Indien", R.FOTOS.figur("delhi-bahnhof", "Der rote Bahnhof von Alt-Delhi mit Türmen. Davor viele Menschen und Rikschas.", "Bahnhof in Delhi, Indien.", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:80px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, auf dem Arbeitsblatt"), "Pyramiden und ihre Folgen", auftrag(1, "<b>Beschreibe</b> die Form einer Pyramide mit schmaler Basis und breiter Spitze.", "●○○ D") + auftrag(2, "<b>Erkläre</b> in zwei Sätzen: Welche Folge hat es für ein Land, wenn viele ältere und nur wenige junge Menschen leben?", "●●○ E") +
          '<p class="pr-hilfe"><b>Tipp:</b> Denke an Rente und Pflege.</p>' + R.VORLESEN + loesung("Die Basis ist schmal, die Spitze ist breit. Es gibt wenige junge Menschen und viele Ältere. Wenige Menschen arbeiten und zahlen ein, viele brauchen Rente und Pflege.", "Lösung zeigen")),

    folie("Stell dir vor", kopfzeile("Impuls", 1, "alle"), "Stell dir vor", '<p class="bp-satz">„Ab morgen gilt in Deutschland: Jede Familie darf nur noch <b>ein Kind</b> bekommen. Wer ein zweites Kind bekommt, zahlt eine <b>hohe Geldstrafe</b>.“</p><p class="pr-gross">Was löst das bei euch aus?</p>', "pr-dunkel"),

    folie("Und in China?", kopfzeile("Impuls", 1, "alle"), "Und in China?", R.zwei(
        R.foto("china-plakate", "Zwei gekachelte Wandbilder in China. Links eine Mutter, ein Vater und ein Kind mit Luftballons, darüber chinesische Schrift.") + '<p class="pr-tipp">Wandbilder in China. Links steht: „Familienplanung nützt dem Staat und dem Volk.“</p>' + R.nachweis("china-plakate"),
        '<div class="pr-schritt" data-s="1"><p class="bp-fakt"><b>1980 bis 2015</b>Das war dort echtes Gesetz: ein Kind pro Paar, hohe Strafen.</p></div><div class="pr-schritt" data-s="2"><p class="bp-fakt"><b>Seit 2021</b>Bis zu drei Kinder sind erlaubt.</p></div><div class="pr-schritt" data-s="3"><p class="bp-fakt"><b>Seit 2025</b>Der Staat zahlt Geld für kleine Kinder.</p></div>'
        '<div class="pr-schritt" data-s="4">' + geburten() + '<p class="pr-nachweis ge-fest">Quelle: Nationales Statistikamt China, nach Medienberichten (PBS, SCMP, 2026)</p></div>', "520px minmax(0,1fr)"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(3, R.IMPULSE),

    folie("Expertenkarte", kopfzeile("Erarbeitung 1, Expertenkarte", 9, "allein, dann zu zweit, Zettel"), "Ihr werdet Expertinnen und Experten", '<p class="ge-text">Ihr bekommt eine Karte: <b>China</b> oder <b>Indien</b>. Lest zuerst allein und schreibt auf euren Zettel. Danach vergleicht ihr mit eurer Partnerin oder eurem Partner mit derselben Karte.</p>' +
          auftrag(1, "<b>Beschreibe</b> die Bevölkerungspolitik deines Landes: Was hat der Staat getan, und wann?", "●○○ D") + auftrag(2, "<b>Erkläre</b>, warum der Staat so gehandelt hat.", "●●○ E") + auftrag(3, "<b>Erkläre</b>, warum heute so wenige oder so viele Kinder geboren werden, wie die Karte zeigt.", "●●● F") +
          '<p class="pr-hilfe"><b>Wortspeicher:</b> Be-völ-ke-rungs-po-li-tik · Fa-mi-li-en-pla-nung · Ein-Kind-Po-li-tik · Ge-bur-ten-ra-te</p><p class="pr-hilfe"><b>Satzbausteine:</b> Der Staat wollte …, weil … · Er hat … gemacht. · Heute …, denn …</p><p class="pr-tipp">Du darfst dir die Karte vorlesen lassen.</p>', "ge-dicht"),

    folie("Tandem", kopfzeile("Erarbeitung 2, Tandem", 8, "Tandem"), "China und Indien vergleichen", R.zwei('<p class="ge-text">Setzt euch zu zweit: eine Person mit <b>China</b>, eine Person mit <b>Indien</b>.</p>' + auftrag(1, "<b>Erkläre</b> deinem Tandem die Bevölkerungspolitik deines Landes. Dein Tandem macht sich Notizen auf dem Zettel.", "●●○ E") +
          auftrag(2, "<b>Vergleiche</b> China und Indien. Zeichnet auf dem Zettel eine Tabelle (siehe Aufgabenblatt) und tragt eure Ergebnisse ein.", "●●○ E") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Beide Länder …, aber … · Im Unterschied zu China hat Indien … · Der Staat setzt auf …</p>',
          '<div class="ge-zwei ub-raster-2" style="grid-template-columns:repeat(2,minmax(0,1fr));grid-gap:12px">' + "".join('<div>%s<p class="pr-tipp" style="text-align:center;margin:2px 0 0"><b>%s</b></p></div>' % (R.land(n, w=250, h=250, achse=False, bis=6), R.LAENDER[n]) for n in ("china", "indien")) + '</div>' + R.LEGENDE + '<p class="pr-nachweis ge-fest">%s</p>' % R.UN, "minmax(0,1fr) 500px"), "ge-dicht"),

    folie("Tabelle", kopfzeile("Sicherung 1, Tabelle", 5, "alle"), "Wie unterscheiden sich China und Indien?", '<p class="pr-unsere">Unsere Frage: <b data-leitfrage></b></p>' + auftrag(1, "<b>Vergleiche</b> deine Tabelle auf dem Zettel mit der Klasse. Verbessere in einer anderen Farbe.", "●●○ E") +
          '<div class="bp-tab" data-aufdeck><table class="pr-tab"><thead><tr><th>Merkmal</th><th>China</th><th>Indien</th></tr></thead><tbody>' + "".join("<tr><td>%s</td>%s%s</tr>" % (m, deck(c), deck(i)) for m, c, i in TABELLE) +
          '</tbody></table><div class="ub-knoepfe"><button type="button" class="knopf voll ub-alle">Alle zeigen</button><button type="button" class="knopf ub-neu">Verdecken</button><span class="pr-tipp" style="margin:0">Oder tippe ein Feld an.</span></div></div>', "ge-dicht"),

    R.merksatz(3, "alle, Zettel", "Mit <b>Bevölkerungspolitik</b> versucht ein Staat, die Zahl der {Geburten} zu beeinflussen. China hatte von 1980 bis 2015 die {Ein-Kind-Politik}. Heute werden dort nur wenige Kinder geboren, die Bevölkerung {altert}. Indien startete schon {1952} ein Programm zur Familienplanung. Dort werden meist {Frauen} sterilisiert.",
               ("Geburten", "Ein-Kind-Politik", "altert", "1952", "Frauen", "Männer", "1990"), kopf="Sicherung 2, Merksatz"),

    folie("Beurteilen", kopfzeile("Transfer, Beurteilen", 5, "zu zweit"), "Darf ein Staat die Kinderzahl bestimmen?", auftrag(1, "<b>Beurteile</b> mit deiner Partnerin oder deinem Partner: Darf ein Staat bestimmen, wie viele Kinder Familien bekommen? Tippt euer Urteil an.", "●●● F") + '<div class="bp-klein">' + R.stimmen(("Ja", "Nein", "Es kommt darauf an")) + '</div>'
          '<div class="bp-stimmen"><p><b>Stimme 1</b>„Ein Land mit zu wenig Nahrung muss das Wachstum bremsen.“</p><p><b>Stimme 2</b>„Familien entscheiden selbst, wie viele Kinder sie haben.“</p><p><b>Stimme 3</b>„Meist tragen die Frauen die Folgen.“</p></div>'
          '<p class="pr-hilfe"><b>Prüfe:</b> Freiheit der Familie · Folgen für das Land · Folgen für Frauen. <b>Sage:</b> Ich denke, dass …, weil …</p><p class="pr-tipp">Stimmen erfunden, vereinfacht.</p>', "ge-dicht"),

    folie("Selbsteinschätzung", kopfzeile("Reflexion", 5, "allein"), "Was kann ich schon?", '<p class="pr-tipp" style="margin:0 0 14px">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' + selbst(("Ich kann die Bevölkerungspolitik von China oder Indien <b>beschreiben</b>.", "Ich kann China und Indien <b>vergleichen</b>.", "Ich kann <b>beurteilen</b>, ob ein Staat die Kinderzahl bestimmen darf.")) +
          '<div style="height:18px"></div>' + auftrag(1, "<b>Beschreibe</b> unten auf deinem Zettel in einem Satz, was du noch üben musst.", "●○○ D"), "ge-dicht"),
]

R.zeige("bevoelkerungspolitik", "Bevölkerungspolitik in China und Indien (Geo 8)", "Präsentation Geografie Klasse 8: Die Bevölkerungspolitik von China und Indien vergleichen und beurteilen.", FOLIEN, STIL)
