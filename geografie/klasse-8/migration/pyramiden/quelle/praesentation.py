#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 8, Bevölkerungspyramiden. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, loesung, qr, selbst, titel  # noqa: E402,F401

STIL = """
.py-land { margin-top: 10px; }
.py-land .pr-tipp { text-align: center; margin: 2px 0 0; font-weight: 700; color: var(--color-ink); }
.py-tab td, .py-tab th { vertical-align: middle; }
.py-tab .pr-tab th:nth-child(5) { width: 400px; }
.py-blick .ub-wahl { margin: 0 0 6px; }
.py-blick .ub-pyramide { width: 620px; }
.py-blick .ub-regler { width: 620px; }
.py-blick { display: grid; grid-template-columns: 620px minmax(0, 1fr); grid-gap: 32px; }
.py-blick { text-align: left; }
.py-blick .pr-tab { font-size: 20px; }
.py-blick .pr-tab td { font-family: Andika, sans-serif; }
"""
LAENDER = list(R.LAENDER.items())
TYP = {"nigeria": "Pyramide", "indien": "Glocke", "china": "Urne", "deutschland": "Urne"}
UMRISS = {"Pyramide": "M42 3 82 51H2z", "Glocke": "M42 3C52 5 60 14 64 24 67 32 67 42 67 51H17C17 42 17 32 20 24 24 14 32 5 42 3z", "Urne": "M42 3C54 4 62 9 66 17 70 27 63 38 58 51H26C21 38 14 27 18 17 22 9 30 4 42 3z"}
REIHEN = {n: [{"j": int(j), "n": s["mio"], "m": s["m"], "f": s["f"]} for j, s in R.PYR[n].items()] for n, _ in LAENDER}


def tausend(x):
    return "{:,.0f}".format(x).replace(",", ".")


def blick():
    """Auflösung nach der Abstimmung: die Pyramiden von 1953 bis 2053, mit den Einwohnerzahlen der UN"""
    r = "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%+d %%</td></tr>" % (name, tausend(R.PYR[n]["2023"]["mio"]), tausend(R.PYR[n]["2053"]["mio"]), round((R.PYR[n]["2053"]["mio"] / R.PYR[n]["2023"]["mio"] - 1) * 100)) for n, name in LAENDER).replace("-", "−")
    svg, mitte, skala = R.pyramide(R.PYR["nigeria"]["1953"], "Bevölkerungspyramide, die sich mit dem Regler von 1953 bis 2053 verändert", 620, 420, 10, 2)
    innen = ('<div data-pyramide data-mitte="%.1f" data-skala="%.3f" data-reihen="%s"><p class="ub-wahl">%s</p><div class="py-blick"><div>%s<input class="ub-regler" type="range" min="0" max="100" value="0" aria-label="Jahr wählen, 1953 bis 2053"></div>'
             '<div><p class="mi-stand py-jahr"></p><p class="mi-stand py-mio"></p><div class="ub-knoepfe"><button type="button" class="knopf voll ub-film">Abspielen</button></div><div style="height:22px"></div>'
             '<table class="pr-tab"><thead><tr><th>Millionen</th><th>2023</th><th>2053</th><th>Änderung</th></tr></thead><tbody>%s</tbody></table></div></div></div>'
             % (mitte, skala, R.daten(REIHEN), "".join('<button type="button" data-land="%s" aria-pressed="%s">%s</button>' % (n, "true" if n == "nigeria" else "false", name) for n, name in LAENDER), svg, r))
    return R.buch("Blick nach vorn", innen, R.UN.replace(", Stand Ende 2023", ", mittlere Vorausberechnung ab 2024"))


def zeile(name):
    return ('<tr class="re-zeile"><td>%s</td><td><input inputmode="decimal" aria-label="Geburtenrate %s"></td><td><input inputmode="decimal" aria-label="Sterberate %s"></td><td class="re-wert">–</td><td><div class="re-balken"><i></i></div></td></tr>' % (name, name, name))


FOLIEN = [
    titel(R.PHASE, "Pyramiden aus Menschen", "Wer lebt in einem Land?", R.FOTOS.figur("mumbai-bahnsteig", "Ein langer Bahnsteig in Mumbai. Viele Menschen warten auf den Zug.", "Bahnsteig in Mumbai, Indien.", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:84px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Raten", auftrag(1, "<b>Berechne</b> das natürliche Wachstum: Geburtenrate 30 ‰, Sterberate 10 ‰.", "●○○ D") + auftrag(2, "<b>Erkläre</b> in einem Satz, was dein Ergebnis bedeutet.", "●●○ E") +
          '<p class="pr-hilfe"><b>Formel:</b> natürliches Wachstum = Geburtenrate − Sterberate</p>' + R.VORLESEN + loesung("30 − 10 = 20 ‰. Von 1.000 Menschen kommen pro Jahr 20 mehr dazu, als sterben.", "Lösung zeigen")),

    R.zwei_laender(3, "Zwei Länder", '<p class="pr-gross">Ziehe den Regler hin und her.</p><p class="pr-tipp">Links Männer, rechts Frauen. Unten jung, oben alt.</p><p class="pr-tipp">Jeder Balken zeigt eine Altersgruppe: So viele von 100 Menschen sind so alt.</p>'),

    fragenfeld(3, R.IMPULSE),

    folie("Expertengruppe", kopfzeile("Erarbeitung 1, Expertengruppe", 10, "Gruppen zu sechst"), "Euer Land", R.zwei(auftrag(1, "<b>Beschreibe</b> die Form deiner Pyramide: Basis breit oder schmal? Wie sieht die Spitze aus?", "●○○ D") + auftrag(2, "<b>Berechne</b> das natürliche Wachstum deines Landes. Merke dir beide Raten.", "●○○ D") +
          auftrag(3, "<b>Vergleiche</b> die Basis mit der Mitte der Pyramide. Wo ist der Balken breiter?", "●●○ E") + auftrag(4, "<b>Erkläre</b> mit Geburtenrate und Sterberate, warum die Pyramide so aussieht. Übt die Erklärung in 3 Sätzen.", "●●○ E") +
          '<p class="pr-hilfe"><b>Wortspeicher:</b> Ge-burts-ra-te · Ster-be-ra-te · Ba-sis · Spit-ze · Al-ters-grup-pe · Wachs-tum · Ur-ne</p>',
          '<div class="ge-zwei ub-raster-2" style="grid-template-columns:repeat(2,minmax(0,1fr));grid-gap:12px">' + "".join('<div class="py-land">%s<p class="pr-tipp">%s</p></div>' % (R.land(n, w=250, h=190, achse=False, bis=9), name) for n, name in LAENDER) + '</div>' + R.LEGENDE + '<p class="pr-nachweis ge-fest">%s</p>' % R.UN, "minmax(0,1fr) 470px"), "ge-dicht"),

    folie("Stammgruppe", kopfzeile("Erarbeitung 2, Stammgruppe", 10, "Gruppen zu viert"), "Vergleicht die Länder", R.zwei(auftrag(1, "<b>Berichte</b> in 2 Minuten von deinem Land. Die anderen tragen in die Tabelle ein.", "●○○ D") + auftrag(2, "<b>Vergleiche</b> die vier Länder: Basis, Geburtenrate, Sterberate, Wachstum.", "●●○ E") +
          auftrag(3, "<b>Ordne</b> jedes Land einem Typ zu: Pyramide, Glocke oder Urne.", "●●○ E") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Die Basis ist breiter als die Mitte, weil … · Die Geburtenrate ist höher als die Sterberate, deshalb …</p>',
          R.foto("kano-daecher", "Blick über viele flache Häuser der Stadt Kano in Nigeria bis zum Horizont.") + '<p class="pr-tipp">Kano, eine der größten Städte Nigerias</p>' + R.nachweis("kano-daecher"), "minmax(0,1fr) 460px"), "ge-dicht"),

    folie("Ergebnisse", kopfzeile("Sicherung 1, eure Ergebnisse", 5, "alle"), "Wir tragen unsere Zahlen ein", '<p class="pr-unsere">Unsere Frage: <b data-leitfrage></b></p><div data-rechner class="py-tab"><table class="pr-tab"><thead><tr><th>Land</th><th>Geburtenrate</th><th>Sterberate</th><th>Wachstum</th><th>weniger | mehr</th></tr></thead><tbody>' +
          "".join(zeile(name) for _, name in LAENDER) + '</tbody></table></div><p class="pr-tipp">Balken nach rechts: mehr Geburten als Todesfälle. Balken nach links: weniger. Werte in ‰.</p><div style="height:14px"></div>' + auftrag(1, "<b>Beschreibe</b> die Balken. Was fällt dir auf?", "●○○ D"), "ge-dicht"),

    folie("Typen", kopfzeile("Sicherung 2, Typen", 5, "alle"), "Welcher Typ ist welches Land?", '<div data-ablegen class="mi-pyr">' + auftrag(1, "<b>Ordne</b> jedes Land einem Typ zu. <b>Begründe</b> mit der Basis und den Raten. Ziehe die Karte oder tippe sie an.", "●●○ E") +
          '<div class="ub-vorrat">' + "".join(R.karte(R.land(n, w=250, h=150, achse=False, bis=9) + name, TYP[n]) for n, name in LAENDER) + '</div><div class="mi-felder" style="grid-template-columns:minmax(0,1fr) minmax(0,1fr) minmax(0,1fr)">' +
          "".join('<div><h3>%s<svg viewBox="0 0 84 54" aria-hidden="true"><path d="%s" fill="#dfe8d6" stroke="#1d2e28" stroke-width="2.5"/></svg></h3>%s</div>' % (t, d, R.ziel(t, "Typ " + t, viele=True)) for t, d in UMRISS.items()) + '</div>' + R.knoepfe() + '</div>', "ge-dicht"),

    R.merksatz(4, "alle, Heft", "Ist die Basis <b>breiter</b> als die Mitte, ist die Geburtenrate {hoch} und die Bevölkerung {wächst}.<br>Ist die Basis <b>schmaler</b> als die Mitte, ist die Geburtenrate {niedrig} und die Bevölkerung {schrumpft}.",
               ("hoch", "niedrig", "wächst", "schrumpft", "gleich", "verschwindet"), kopf="Sicherung 3, Merksatz"),

    folie("Transfer", kopfzeile("Transfer", 3, "zu zweit"), "Welches Land wächst in 30 Jahren am stärksten?", auftrag(1, "<b>Beurteile</b> mit deiner Partnerin oder deinem Partner und entscheidet euch für ein Land. Tippt es dann an.", "●●● F") + R.stimmen([name for _, name in LAENDER]) +
          auftrag(2, "<b>Begründe</b> mit zwei Merkmalen aus der Tabelle oder der Pyramide.", "●●● F") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Ich denke, dass … am stärksten wächst, weil … Außerdem …</p>' + blick(), "ge-dicht"),

    folie("Selbsteinschätzung", kopfzeile("Reflexion", 2, "allein"), "Was kann ich schon?", '<p class="pr-tipp" style="margin:0 0 14px">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' + selbst(("Ich kann eine Pyramide <b>beschreiben</b> (Basis, Spitze, Form).", "Ich kann <b>erklären</b>, warum eine Pyramide breit oder schmal ist.", "Ich kann Länder den Typen Pyramide, Glocke und Urne <b>zuordnen</b>.")) +
          '<div style="height:18px"></div>' + auftrag(1, "<b>Formuliere</b> auf dem Exit-Ticket eine Frage für nächste Woche. Sie kommt an die Fragenwand.", "●●○ E"), "ge-dicht"),
]

R.zeige("pyramiden", "Bevölkerungspyramiden (Geo 8)", "Präsentation Geografie Klasse 8: Bevölkerungspyramiden von Nigeria, Indien, China und Deutschland lesen und vergleichen.", FOLIEN, STIL)
