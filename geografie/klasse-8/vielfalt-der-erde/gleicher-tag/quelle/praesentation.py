#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 8, Vielfalt der Erde, Stunde 2 (Versuch mit Lampe und Karopapier). Schreibt ../praesentation/index.html
Wetter am 20.03.2025: NOAA GSOD, Tromsø-Langnes 01025099999 und Manaus-Ponta Pelada 82332099999 (Höchstwert), Schneehöhe GHCN-Daily NO000001026."""
import json
import math
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"), os.path.dirname(os.path.abspath(__file__))]
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, titel  # noqa: E402
from versuch import aufbau, fleck  # noqa: E402

STIL = """.vs-bild { display: block; width: 100%; height: auto; }
.vs-drei { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 14px; }
.vs-drei p { margin: 6px 0 0; text-align: center; font: 700 26px/1.2 Andika, sans-serif; }
.gt-paar { max-width: 1010px; display: grid; grid-template-columns: 1fr 1fr; grid-gap: 26px; }
.gt-paar p { margin: 10px 0 0; font: 400 24px/1.35 Andika, sans-serif; color: var(--color-tinte-ink); }
.gt-paar b { font-size: 46px; color: var(--color-sonne); }
.gt-werte td, .gt-werte th { vertical-align: middle; }
.gt-werte .ub-schreib { min-height: 44px; }
.gt-stand { margin: 4px 0 0; font: 700 24px/1.4 Andika, sans-serif; }
.gt-ordnen .ub-ziel { display: inline-block; min-width: 176px; min-height: 54px; }
.gt-ordnen > div { margin: 8px 0; }
html.lp-lesen-schmal .pr-folie .gt-paar.gt-paar { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .gt-ordnen .ub-ziel.ub-ziel { min-width: 130px !important; }
"""
F = R.FOTOS
WETTER = 'Wetter am 20. März 2025: <a href="https://www.ncei.noaa.gov/products/global-surface-summary-day">NOAA</a>, Höchstwert des Tages. Fotos: März 2006 und März 2024'
WINKEL = (90, 60, 30)


def kuesten(cx, cy, r, mitte=15):
    """Küstenlinien der Kugel von der Seite (Natural Earth), für den Druck. Punkte auf der Rückseite liegen auf dem Rand."""
    d = ""
    for ring in json.load(open(os.path.join(R.REPO, "daten/weltkarte.json"), encoding="utf-8"))["ringe"]:
        p, vorn = [], False
        for lon, lat in ring:
            a, b = math.radians(lon - mitte), math.radians(lat)
            x, y, z = math.cos(b) * math.sin(a), math.sin(b), math.cos(b) * math.cos(a)
            if z < 0:
                n = math.hypot(x, y) or 1
                x, y = x / n, y / n
            vorn = vorn or z > 0
            p.append("%.1f %.1f" % (cx + r * x, cy - r * y))
        if vorn:
            d += "M" + "L".join(p) + "Z"
    return '<path d="%s" fill="#cfcfcf" stroke="#111" stroke-width="1.2"/>' % d


def erdbild(sw=False, bild="../../bilder/erde-maerz.webp"):
    """Erde am 20. März von der Seite. Zwei gleich breite Bündel Sonnenlicht treffen auf Manaus und auf Tromsø."""
    cx, cy, r, d = 560, 350, 345, 44
    s = ['<svg class="vs-bild" viewBox="0 0 910 700" role="img" aria-label="Die Erde von der Seite. Zwei gleich breite Bündel Sonnenlicht kommen von links. Bei Manaus ist die beleuchtete Fläche klein, bei Tromsø ist sie lang." font-family="Andika, sans-serif" font-size="27">']
    if sw:
        s.append('<circle cx="%d" cy="%d" r="%d" fill="#fff" stroke="#111" stroke-width="3"/>%s<path d="M%d %dh%d" stroke="#111" stroke-width="2" stroke-dasharray="10 7"/><text x="%d" y="%d">Äquator</text>' % (cx, cy, r, kuesten(cx, cy, r), cx - r, cy, 2 * r, cx + 120, cy - 10))
    else:
        s.append('<image href="%s" x="%d" y="0" width="700" height="700"/>' % (bild, cx - 350))
    for name, breite, winkel in (("Manaus", -3.1, 87), ("Tromsø", 69.65, 20)):
        a = [math.asin(max(-1, min(1, math.sin(math.radians(breite)) + v * d / 2 / r))) for v in [j / 10 for j in range(-10, 11)]]
        p = [(cx - r * math.cos(w), cy - r * math.sin(w)) for w in a]
        s.append('<polygon points="0,%.1f %s 0,%.1f" fill="%s" fill-opacity=".8"%s/>' % (p[0][1], " ".join("%.1f,%.1f" % q for q in p), p[-1][1], "#fff" if sw else "#ffd54a", ' stroke="#111" stroke-width="2"' if sw else ""))
        m = sum(q[1] for q in p[::20]) / 2
        s.append('<path d="M16 %.1fH%.1f" stroke="#111" stroke-width="3"/><path d="M%.1f %.1fl-14 -8v16z" fill="#111"/>' % (m, p[10][0] - 60, p[10][0] - 48, m))
        s.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="13" stroke-linecap="round"/>' % (" ".join("%.1f,%.1f" % q for q in p), "#111" if sw else "#e2472b"))
        x, y = (p[10][0] + 26, m + 9) if name == "Manaus" else (p[10][0] + 20, m + 92)
        s.append('<text x="%.1f" y="%.1f" font-weight="700" fill="%s" stroke="%s" stroke-width="6" paint-order="stroke" stroke-linejoin="round">%s, Sonne %d° hoch</text>' % (x, y, "#111" if sw else "#fff", "#fff" if sw else "#0b1a24", name, winkel))
    return "".join(s) + "</svg>"


ZONEN = ("Tropen", "Subtropen", "Gemäßigte Zone", "Polarzone")
SKRIPT = """<script>
/* Regler zum Versuch: Die Rolle kippt, der Lichtfleck wird länger. Gleiche Rechnung wie quelle/versuch.py */
(function () {
  var r = document.getElementById("vs-regler"); if (!r) return;
  var k = 11, d = 8 * k, B = 420, y0 = 205, lang = 9.5 * k, o = y0 + 16;
  function g(t) { return document.getElementById("vs-" + t); }
  function zeichne() {
    var w = +r.value, h = w * Math.PI / 180, L = d / Math.sin(h), x0 = B / 2 - L / 2 + (w > 60 ? 0 : 14);
    function p(a, b) { return (x0 + a * Math.sin(h) - b * Math.cos(h)).toFixed(1) + "," + (y0 - a * Math.cos(h) - b * Math.sin(h)).toFixed(1); }
    g("strahl").setAttribute("points", [p(0, 0), p(d, 0), (x0 + L).toFixed(1) + "," + y0].join(" "));
    g("rolle").setAttribute("points", [p(0, 0), p(d, 0), p(d, lang), p(0, lang)].join(" "));
    g("handy").setAttribute("points", [p(-d * .3, lang), p(d * 1.45, lang), p(d * 1.45, lang + 13), p(-d * .3, lang + 13)].join(" "));
    g("fleck").setAttribute("cx", x0 + L / 2); g("fleck").setAttribute("rx", L / 2); g("fleck").setAttribute("fill-opacity", (.25 + .75 * Math.sin(h)).toFixed(2));
    var s = "", j; for (j = -60; j < 60; j++) if (x0 + j * k >= 6 && x0 + j * k <= B - 6) s += "M" + (x0 + j * k).toFixed(1) + " " + o + "v" + 9 * k;
    for (j = 0; j < 10; j++) s += "M6 " + (o + j * k) + "h" + (B - 12);
    g("gitter").setAttribute("d", s);
    document.getElementById("vs-text").innerHTML = "Winkel: " + w + "°<br>Länge: " + Math.round(8 / Math.sin(h)) + " Kästchen<br>Licht je Kästchen: " + Math.round(100 * Math.sin(h)) + " %";
  }
  r.addEventListener("input", zeichne); zeichne();
})();
</script>
"""

FOLIEN = [
    titel(R.PHASE, "Gleicher Tag, andere Welt", "Ein Versuch mit Licht", F.figur("titel-erde", "Die Erde aus dem All. Links ist Tag, rechts ist Nacht.", "Die Erde am 20. März, berechnet aus Satellitenbildern.", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:76px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Klimazonen", '<div data-ablegen class="gt-ordnen">' +
          auftrag("a", "<b>Ordne</b> die 4 Klimazonen vom Äquator zum Pol. Schreibe sie in dein Heft.", "●○○ D") +
          auftrag("b", "<b>Berichtige</b> den Satz: „In den Tropen gibt es immer viel Regen.“ Denke an Akte A aus der letzten Stunde.", "●●○ E") + R.VORLESEN +
          '<div style="height:10px"></div><div>Äquator → ' + " → ".join(R.ziel(z, "Platz %d" % (i + 1)) for i, z in enumerate(ZONEN)) + ' → Pol</div><div class="ub-vorrat">' + "".join(R.karte(z) for z in ("Gemäßigte Zone", "Polarzone", "Tropen", "Subtropen")) + '</div>' + R.knoepfe() + '</div>' +
          R.kurz("b: In den Tropen gibt es Orte mit viel Regen und Orte mit fast keinem Regen, zum Beispiel Tamanrasset in der Wüste.", "Lösung b zeigen"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "20. März 2025", '<div class="gt-paar"><div>%s<p><b>−2 °C</b><br>Tromsø, Norwegen. 107 cm Schnee.</p></div><div>%s<p><b>31 °C</b><br>Manaus, Brasilien.</p></div></div>' % (
        R.foto("tromsoe-maerz", "Eine Straße in Tromsø. Am Rand liegt meterhoch Schnee."), R.foto("manaus-maerz", "Eine Straße in Manaus mit bunten Häusern in der Sonne.")) +
        '<p class="pr-gross" style="margin-top:12px">An beiden Orten ist es an diesem Tag etwa 12 Stunden hell.</p>' + R.nachweis("tromsoe-maerz", "manaus-maerz", WETTER), "pr-dunkel ge-dicht"),

    fragenfeld(3, R.IMPULSE),

    folie("Methode", kopfzeile("Methode kennenlernen", 5, "alle, dann allein"), "Versuch in 3 Schritten", R.zwei(
        R.methodenkarte("versuch"), '<div style="max-width:430px;margin:0 auto">' + aufbau(90, breite=420, name="Aufbau: Das Handy leuchtet von oben durch eine Papprolle auf Karopapier. Der Lichtfleck ist rund.") + '</div>' +
        '<p class="pr-tipp">Handylampe, Papprolle, Karopapier. Oben: von der Seite. Unten: von oben. Wir messen bei 90° zusammen: <b>8 Kästchen</b>.</p>' +
        auftrag(1, "<b>Vermute</b>: Wie verändert sich der Lichtfleck, wenn die Rolle schräg steht?", "●○○ E"), "520px minmax(0,1fr)"), "ge-dicht"),

    folie("Versuch", kopfzeile("Erarbeitung 1, Versuch", 10, "Gruppen zu dritt"), "Wie lang ist der Lichtfleck?", '<div class="vs-drei">' + "".join("<div>%s<p>%d°</p></div>" % (aufbau(w, verdeckt=True, name="Versuch bei %d Grad. Das Ergebnis fehlt noch." % w), w) for w in WINKEL) + '</div><div style="height:12px"></div>' + R.zwei(
        auftrag(2, "<b>Miss</b> die Länge des Lichtflecks bei 90°, 60° und 30°. Miss jeden Winkel 2-mal. <b>Protokolliere</b> die Werte.", "●●○ E"),
        '<p class="pr-hilfe" style="margin-top:0"><b>Rollen:</b> Lampe halten · Fleck umfahren und zählen · Protokoll schreiben<br><b>Winkel:</b> Lege die Rolle an die Winkelkarte an. <br><b>Achtung:</b> Nie in die Augen leuchten.</p>', "minmax(0,1fr) 520px"), "ge-dicht"),

    folie("Auswertung", kopfzeile("Auswertung", 6, "Gruppen, dann alle"), "Was zeigen eure Werte?", R.zwei(
        '<table class="pr-tab gt-werte"><thead><tr><th>Winkel</th><th>Eure Werte</th><th>Gerechnet</th></tr></thead><tbody>' + "".join('<tr><td>%d°</td><td>%s</td><td><span data-aufdeck>%s</span></td></tr>' % (w, R.schreib("Eure Werte bei %d Grad" % w, "Kästchen", 44), R.deck("%d Kästchen" % round(fleck(w)))) for w in WINKEL) + '</tbody></table><div style="height:14px"></div>' +
        auftrag(3, "<b>Fasse</b> das Ergebnis in einem Satz <b>zusammen</b>: Je flacher das Licht kommt, desto …", "●●○ E") + auftrag("", "<b>Überprüfe</b> deine Vermutung aus Aufgabe 1.", "●●○ E") + '<p class="pr-tipp">Eure Flecken sind länger? Handylicht läuft auseinander, Sonnenlicht fast nicht.</p>',
        aufbau(90, breite=420, id_="vs", name="Zeichnung zum Regler: Rolle, Licht und Lichtfleck") + '<input class="ub-regler" id="vs-regler" type="range" min="15" max="90" value="90" aria-label="Winkel der Lampe, 15 bis 90 Grad"><p class="gt-stand" id="vs-text" aria-live="polite"></p>', "minmax(0,1fr) 440px"), "ge-dicht"),

    folie("Erde", kopfzeile("Erarbeitung 2, vom Versuch zur Erde", 7, "zu zweit"), "Zwei gleiche Bündel Sonnenlicht", R.zwei(
        erdbild() + '<p class="pr-nachweis ge-fest">Erde am 20. März, mittags in Manaus und Tromsø. Winkel vereinfacht. Bild: NASA, Blue Marble, gemeinfrei, eigene Berechnung</p>',
        auftrag(4, "<b>Erkläre</b>: Warum ist es am 20. März in Tromsø kälter als in Manaus?", "●●○ F") + '<p class="pr-hilfe"><b>Benutze:</b> Win-kel · Son-nen-licht · Flä-che · ver-teilt sich · er-wärmt</p>' +
        '<p class="pr-hilfe"><b>Satzbausteine:</b> In Tromsø kommt das Licht … · Es verteilt sich auf … · Darum …</p>' + auftrag(5, "<b>Übertrage</b> das Ergebnis auf Berlin. Dort steht die Sonne an diesem Tag 38° hoch.", "●●● F") + auftrag("+", "Fertig? <b>Untersucht</b> Aufgabe + auf dem Blatt: Tromsø im Dezember.", "●●● F"), "650px minmax(0,1fr)"), "ge-dicht"),

    R.merksatz(4, "alle, Heft", "Am Äquator steht die Sonne mittags {hoch}. Das Licht trifft auf eine {kleine} Fläche.<br>In der Nähe der Pole kommt das Licht {flach} an. Es verteilt sich auf eine {große} Fläche.<br>Darum wird der Boden dort {weniger} warm.",
               ("flach", "kleine", "weniger", "hoch", "näher", "große", "länger")).replace('<span class="pr-nr">1</span>', '<span class="pr-nr">→</span>', 1),

    folie("Reflexion", kopfzeile("Reflexion", 3, "allein, dann alle"), "Wie gut war unser Versuch?", auftrag("→", "<b>Schätze</b> dich bei jedem Schritt <b>ein</b>. Zeige mit den Fingern: 3 = sicher, 2 = geht so, 1 = noch schwer.", "●○○ E") +
          '<div class="vs-drei" style="margin:20px 0">' + "".join('<div class="ge-text" style="min-height:130px"><h3>%d %s</h3><p style="font-weight:400;font-size:21px;text-align:left">%s</p></div>' % x for x in ((1, "Vermuten", "Ich habe meine Vermutung vorher aufgeschrieben."), (2, "Messen", "Ich habe nur den Winkel geändert und 2-mal gemessen."), (3, "Erklären", "Ich kann sagen, was die Werte mit der Erde zu tun haben."))) + '</div>' +
          auftrag("", "<b>Schlage</b> 1 Verbesserung <b>vor</b>: Was machen wir beim nächsten Versuch anders?", "●●○ E"), "ge-dicht"),
]

SPIEL = {"titel": "Sonne und Klima", "geprueft": False, "paare": [
    ["Sonnenhöhe", "Winkel zwischen dem Boden und der Sonne"], ["Äquator", "Dort steht die Sonne mittags sehr hoch"], ["Vermutung", "Antwort, die man vor dem Versuch aufschreibt"], ["Protokoll", "Aufgeschriebene Werte und Beobachtungen aus einem Versuch"],
    ["Polarnacht", "Zeit, in der die Sonne den ganzen Tag nicht aufgeht"], ["Tagundnachtgleiche", "Tag, an dem es überall etwa 12 Stunden hell ist"], ["Klimazone", "Zum Beispiel Tropen oder Polarzone, vom Äquator zum Pol geordnet", "Kli-ma-zo-ne"], ["Tropen", "Klimazone am Äquator", "Tro-pen"]]}

if __name__ == "__main__":
    da = os.path.exists(os.path.join(R.REPO, R.ORDNER, "gleicher-tag/praesentation/index.html"))
    R.zeige("gleicher-tag", "Gleicher Tag, andere Welt (Geo 8, Vielfalt der Erde)", "Präsentation Geografie Klasse 8: Warum ist es nicht überall gleich warm? Versuch mit Handylampe, Papprolle und Karopapier.", FOLIEN, STIL, True if da else SPIEL, SKRIPT)
