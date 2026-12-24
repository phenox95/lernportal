#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 8, Pyramiden und ihre Folgen. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, loesung, qr, selbst, titel  # noqa: E402,F401

STIL = """
.pf-stimmen > div { display: grid; grid-template-columns: 200px minmax(0, 1fr); }
.pf-bild img { display: block; width: 100%; height: 200px; object-fit: cover; }
.pf-stimmen { display: grid; grid-gap: 16px; }
.pf-stimmen .mi-stimme { padding: 10px 18px 12px; }
.pf-stimmen .mi-stimme p { font-size: 26px; }
.mi-pyr.pf-phasen .ub-vorrat { min-height: 150px; }
.mi-pyr.pf-phasen .ub-ziel { min-height: 142px; }
.pf-kurve { display: block; width: 100%; height: 84px; background: var(--color-druck-papier); }
.pf-kurve text { font-family: Andika, sans-serif; font-size: 18px; }
.pf-folgen .ub-karte { width: 356px; min-height: 80px; padding: 6px 12px; font-size: 18px; }
.pf-folgen .ub-ziel { min-height: 212px; }
.pf-folgen .ub-ziel .ub-karte { display: block; width: 100%; min-height: 0; margin: 0 0 6px; }
.pf-paar { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 14px; }
.pf-paar h3 { margin: 0 0 4px; font-size: 24px; }
.pf-paar p { margin: 6px 0 0; font-size: 19px; line-height: 1.35; }
.pf-paar p b { font-family: Andika, sans-serif; }
"""
PHASE = {"nigeria": "2", "indien": "3", "china": "4", "deutschland": "4"}
# Ausschnitt aus dem Modell des demografischen Übergangs: Geburtenrate (g) und Sterberate (s) je Phase, schematisch
KURVEN = {"2": ("M8 20C120 18 220 20 352 26", "M8 34C110 44 210 78 352 96"), "3": ("M8 22C120 34 230 78 352 96", "M8 96C120 104 230 106 352 106"), "4": ("M8 92C120 98 230 98 352 98", "M8 106C120 104 230 106 352 104")}
FOLGEN = (("n", "Viele Kinder gehen zur Schule. Das Land braucht viele Schulen."), ("d", "Viele ältere Menschen brauchen Pflege. Das Land braucht Pflegekräfte."), ("n", "Jedes Jahr kommen viele junge Menschen auf den Arbeitsmarkt. Das Land braucht neue Arbeitsplätze."),
          ("d", "Wenige Menschen arbeiten, viele bekommen Rente. Die Rente wird schwer zu bezahlen."), ("n", "Die Bevölkerung wächst schnell. Das Land braucht mehr Nahrung und Wohnungen."), ("d", "Es werden wenige Kinder geboren. Die Zahl der Schulklassen sinkt."))


def kurve(p):
    g, s = KURVEN[p]
    return ('<svg class="pf-kurve" viewBox="0 0 360 118" preserveAspectRatio="none" role="img" aria-label="Phase %s im Modell: Geburtenrate und Sterberate"><path d="%s" fill="none" stroke="#1F6A19" stroke-width="5"/><path d="%s" fill="none" stroke="#A8452E" stroke-width="5" stroke-dasharray="12 7"/></svg>' % (p, g, s))


def anteil(land, von, bis):
    s = R.PYR[land]["2023"]
    return round(sum(s["m"][von:bis]) + sum(s["f"][von:bis]))


def paar():
    return '<div class="pf-paar ub-raster-2">' + "".join(
        '<div><h3>%s</h3>%s<p>unter 15 Jahren: <b>%d von 100</b><br>ab 65 Jahren: <b>%d von 100</b></p></div>' % (R.LAENDER[n], R.land(n, w=300, h=260, achse=False), anteil(n, 0, 3), anteil(n, 13, 21)) for n in ("nigeria", "deutschland")) + '</div>'


FOLIEN = [
    titel(R.PHASE, "Pyramiden und ihre Folgen", "Was braucht ein Land?", R.FOTOS.figur("kano-daecher", "Blick über viele flache Häuser der Stadt Kano in Nigeria bis zum Horizont.", "Kano, Nigeria.", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:78px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Das Modell", auftrag(1, "<b>Erkläre</b> in zwei Sätzen: Warum wächst die Bevölkerung in Phase 2 des Modells am stärksten?", "●●○ E") + auftrag(2, "<b>Nenne</b> ein Land der Pyramidenstunde, das zu Phase 2 passt.", "●○○ D") +
          '<p class="pr-hilfe"><b>Tipp:</b> Welche Rate sinkt zuerst?</p>' + R.VORLESEN + loesung("In Phase 2 sinkt die Sterberate. Die Geburtenrate bleibt hoch. Es werden mehr Menschen geboren, als sterben. Ein Land zu Phase 2: Nigeria.", "Lösung zeigen")),

    R.zwei_laender(3, "Zwei Länder, zwei Aussagen", '<div class="pf-stimmen"><div><div class="pf-bild">' + R.FOTOS.img("klassenraum", "Ein großer Raum voller Holzstühle mit Schreibplatte. An der Wand hängt eine Weltkarte.") + '</div><div class="mi-stimme"><p><b>Land 1</b>„Wir brauchen jedes Jahr mehr Schulen.“</p></div></div><div><div class="pf-bild">' +
                   R.FOTOS.img("schild-alte-menschen", "Verkehrsschild mit zwei gebeugten Menschen am Stock. Darunter steht: Elderly people.").replace("<img", '<img style="object-position:60% 50%"') + '</div><div class="mi-stimme"><p><b>Land 2</b>„Uns fehlen Pflegekräfte.“</p></div></div></div>' +
                   '<p class="pr-nachweis ge-fest">Aussagen erfunden. Raum in Uganda, Schild in Großbritannien (Elderly people = ältere Menschen). %s · %s</p>' % (R.FOTOS.nachweis("klassenraum"), R.FOTOS.nachweis("schild-alte-menschen"))),

    fragenfeld(2, R.IMPULSE),

    folie("Pyramiden zu Ende bringen", kopfzeile("Erarbeitung 1, Abschluss Pyramiden", 10, "zu zweit"), "Pyramiden zu Ende bringen", R.zwei(auftrag(1, "<b>Vervollständige</b> die Tabelle auf dem Stammgruppenblatt.", "●○○ D") + auftrag(2, "<b>Ordne</b> jedes Land einem Typ zu: Pyramide, Glocke oder Urne.", "●●○ E") +
          auftrag(3, "<b>Vergleiche</b> die Geburtenrate der Länder und <b>nenne</b> das Land mit dem höchsten Wachstum.", "●●○ E") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Die Basis ist breiter als die Mitte, weil … · Die Geburtenrate ist höher als die Sterberate, deshalb …</p>',
          '<div class="ge-zwei ub-raster-2" style="grid-template-columns:repeat(2,minmax(0,1fr));grid-gap:12px">' + "".join('<div>%s<p class="pr-tipp" style="text-align:center;margin:2px 0 0"><b>%s</b></p></div>' % (R.land(n, w=250, h=190, achse=False, bis=9), name) for n, name in R.LAENDER.items()) + '</div>' + R.LEGENDE + '<p class="pr-nachweis ge-fest">%s</p>' % R.UN, "minmax(0,1fr) 470px"), "ge-dicht"),

    folie("Pyramide und Phase", kopfzeile("Sicherung 1, Pyramide und Phase", 5, "alle"), "Welches Land passt in welche Phase?", '<div data-ablegen class="mi-pyr pf-phasen">' + auftrag(1, "<b>Ordne</b> jedes Land einer Phase zu. <b>Begründe</b> mit der Basis und den Raten.", "●●○ E") +
          '<div class="ub-vorrat">' + "".join(R.karte(R.land(n, w=250, h=118, achse=False, bis=9) + name, PHASE[n]) for n, name in R.LAENDER.items()) + '</div><div class="mi-felder" style="grid-template-columns:repeat(3,minmax(0,1fr))">' + "".join('<div><h3>Phase %s</h3>%s<div style="height:6px"></div>%s</div>' % (p, kurve(p), R.ziel(p, "Phase " + p, viele=True)) for p in "234") + '</div>' +
          '<p class="pr-tipp" style="font-size:17px"><b style="color:#1F6A19">durchgezogen:</b> Geburtenrate · <b style="color:#A8452E">gestrichelt:</b> Sterberate (Modell, schematisch)</p>' + R.knoepfe() + '</div>', "ge-dicht"),

    folie("Folgen zuordnen", kopfzeile("Erarbeitung 2, Folgen", 5, "zu zweit"), "Welche Folge gehört zu welchem Land?", '<div data-ablegen class="pf-folgen">' + auftrag(1, "<b>Ordne</b> die Folgen Nigeria oder Deutschland zu.", "●●○ E") + '<div class="ub-vorrat">' + "".join(R.karte(t, w) for w, t in FOLGEN) + '</div>'
          '<div class="mi-felder" style="grid-template-columns:repeat(2,minmax(0,1fr))"><div><h3>Nigeria</h3>' + R.ziel("n", "Feld Nigeria", viele=True) + '</div><div><h3>Deutschland</h3>' + R.ziel("d", "Feld Deutschland", viele=True) + '</div></div>' + R.knoepfe() + '</div>', "ge-dicht"),

    folie("Folge erklären", kopfzeile("Erarbeitung 2, Folgen", 3, "zu zweit"), "Eine Folge erklären", R.zwei(auftrag(1, "<b>Erkläre</b> eine Folge aus der Kartenablage mit der Form der Pyramide.", "●●○ E") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Weil die Basis … ist, braucht das Land … · Weil viele Menschen … sind, braucht das Land …</p>'
          '<p class="pr-hilfe"><b>Wortspeicher:</b> Ba-sis · Spit-ze · An-teil · Al-ters-grup-pe · Ren-te · Pfle-ge</p>', paar() + '<p class="pr-nachweis ge-fest">%s</p>' % R.UN, "minmax(0,1fr) 600px"), "ge-dicht"),

    R.merksatz(4, "alle, Heft", "Hat ein Land eine <b>breite Basis</b>, leben viele {junge} Menschen dort.<br>Es braucht {Schulen} und Arbeitsplätze.<br>Hat ein Land eine <b>schmale Basis</b> und eine <b>breite Spitze</b>, leben viele {ältere} Menschen dort. Es braucht {Pflegekräfte} und eine sichere Rente.",
               ("junge", "ältere", "Schulen", "Pflegekräfte", "Vulkane", "Strände"), kopf="Sicherung 2, Merksatz"),

    folie("Transfer", kopfzeile("Transfer", 5, "zu zweit"), "Wer steht vor der größeren Aufgabe?", auftrag(1, "<b>Beurteile</b> mit deiner Partnerin oder deinem Partner: Vor welcher Aufgabe steht ein Land stärker? Tippt euer Land an.", "●●● F") + R.stimmen(("Nigeria", "Deutschland")) +
          auftrag(2, "<b>Begründe</b> mit zwei Merkmalen: Geburtenrate, Sterberate, Anteil unter 15 oder Anteil ab 65.", "●●● F") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Ich denke, dass … vor der größeren Aufgabe steht, weil … Außerdem … · Man kann auch sagen, dass …</p>', "ge-dicht"),

    folie("Selbsteinschätzung", kopfzeile("Reflexion", 2, "allein"), "Was kann ich schon?", '<p class="pr-tipp" style="margin:0 0 14px">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' + selbst(("Ich kann eine Pyramide einem <b>Typ</b> und einer <b>Phase</b> zuordnen.", "Ich kann <b>erklären</b>, warum die Bevölkerung in Phase 2 am stärksten wächst.", "Ich kann eine <b>Folge</b> der Pyramidenform erklären.")) +
          '<div style="height:18px"></div>' + auftrag(1, "<b>Formuliere</b> auf dem Exit-Ticket eine Frage für die nächste Stunde. Sie kommt an die Fragenwand.", "●●○ E"), "ge-dicht"),
]

R.zeige("pyramiden-folgen", "Pyramiden und ihre Folgen (Geo 8)", "Präsentation Geografie Klasse 8: Pyramiden einer Phase zuordnen und Folgen für Nigeria und Deutschland erklären.", FOLIEN, STIL)
