#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 9, Dunkelflaute. Schreibt ../praesentation/index.html
Sonnenbahn: berechnet für Berlin. Stromdaten: daten/strom.json (Bundesnetzagentur, SMARD.de)."""
import json
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import REPO, auftrag, bild, e, folie, fragenfeld, kopfzeile, titel  # noqa: E402

STIL = """
.du-m2 .gl-zeilen { padding-right: 6px; font-size: 19px; line-height: 1.75; }
.du-m2 .ge-zwei { grid-gap: 20px; }
.du-weg { position: absolute; left: 72px; right: 96px; bottom: 14px; display: -webkit-flex; display: flex; margin: 0; padding: 0; list-style: none; font-size: 17px; line-height: 26px; color: var(--color-muted); }
.pr-folie .du-weg li { -webkit-flex: 1; flex: 1; max-width: none; margin: 0 6px 0 0; padding: 5px 0 0; border-top: 4px solid var(--color-rule-2); font-size: 17px; line-height: 26px; }
.pr-folie .du-weg li::before { display: none; }
.du-weg li[aria-current] { border-color: #1F6A19; font-weight: 700; color: var(--color-ink); }
.pr-dunkel .du-weg li { color: var(--color-tinte-ink); border-color: rgba(255, 255, 255, .25); }
.pr-dunkel .du-weg li[aria-current] { color: var(--color-tinte-kopf); border-color: var(--color-sonne); }
html.lp-lesen-schmal .pr-folie .du-weg { position: static; margin-top: 14px; }
html.lp-lesen-schmal .pr-folie .du-weg li { font-size: 13px; }
.du-drei { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 22px; margin: 16px 0 12px; }
.du-drei img, .du-bild img { display: block; width: 100%; height: auto; }
.du-drei img { height: 270px; object-fit: cover; }
.du-drei p { margin: 6px 0 0; font-size: 26px; font-weight: 700; text-align: center; }
.du-balken { margin: 14px 0 0; }
.du-balken p { margin: 0 0 4px; font-size: 21px; color: var(--color-tinte-ink); }
.du-balken p b { font: 700 38px/1.1 Andika, sans-serif; color: var(--color-tinte-kopf); }
.du-balken i { display: block; height: 40px; background: var(--color-sonne); -webkit-transform-origin: 0 0; transform-origin: 0 0; }
.pr-film-an .du-balken i { -webkit-animation: du-wachs 1.8s linear .3s both; animation: du-wachs 1.8s linear .3s both; }
@-webkit-keyframes du-wachs { from { -webkit-transform: scaleX(0); } to { -webkit-transform: scaleX(1); } }
@keyframes du-wachs { from { transform: scaleX(0); } to { transform: scaleX(1); } }
.du-frage { margin: 40px 0; padding: 34px 40px; border-left: 8px solid var(--color-sonne); background: rgba(255, 255, 255, .09); font: 600 46px/1.3 var(--font-display); color: var(--color-tinte-kopf); }
.du-svg { display: block; width: 100%; height: auto; }
.du-svg text { font-family: Andika, sans-serif; font-size: 18px; fill: #1d2e28; }
.du-preis { display: grid; grid-template-columns: 330px minmax(0, 1fr) 140px; grid-gap: 10px 18px; -webkit-align-items: center; align-items: center; margin-top: 10px; font-size: 21px; }
.du-preis i { display: block; height: 38px; background: #C4702F; }
.du-preis b { font: 700 26px/1.2 Andika, sans-serif; }
.du-kette { display: grid; grid-template-columns: minmax(0, 1fr) 40px minmax(0, 1fr) 40px minmax(0, 1fr) 40px minmax(0, 1fr); -webkit-align-items: stretch; align-items: stretch; margin: 16px 0; font-size: 22px; }
.du-kette > div { padding: 14px 16px; background: var(--color-paper-2); }
.du-kette b { display: block; }
.du-kette > span { -webkit-align-self: center; align-self: center; text-align: center; font-size: 30px; }
.du-kette .ub-schreib { min-height: 128px; background: var(--color-druck-papier); }
.du-kette .um { background: none; padding: 0; }
.du-ziehen { margin: 8px 0; font: 700 64px/1.2 Andika, sans-serif; color: #1F6A19; }
.du-zahl { width: 84px; height: 50px; box-sizing: border-box; padding: 0 10px; border: 2px solid var(--color-ink); background: #fff; font: 400 24px/1 Andika, sans-serif; }
.du-vier { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 16px; margin-top: 14px; }
.du-vier p { margin: 6px 0 0; font-size: 21px; font-weight: 700; line-height: 1.25; }
.du-vier img { display: block; width: 100%; height: 158px; object-fit: cover; }
.du-krit { display: -webkit-flex; display: flex; margin: 20px 0; }
.du-krit span { margin-right: 14px; padding: 12px 24px; background: var(--color-paper-2); font-size: 26px; font-weight: 700; }
.ub-strich.ub-strich .ub-zahl > span:first-child { width: 240px; }
"""
WEG = ("Frage", "Ursache", "Folge", "Urteil", "Vorschlag")
E9 = "../../erneuerbare-energien/bilder/"
EE = json.load(open(os.path.join(REPO, "geografie/klasse-9/ressourcen/erneuerbare-energien/quelle/bilder.json"), encoding="utf-8"))


def weg(n):
    return '<ol class="du-weg" aria-label="Weg der Stunde">%s</ol>' % "".join('<li%s>%d %s</li>' % (' aria-current="step"' if i + 1 == n else "", i + 1, w) for i, w in enumerate(WEG))


def ee(name, alt):
    """Foto aus der Stunde Erneuerbare Energien"""
    return bild(E9 + name + ".webp", EE[name]["w"], EE[name]["h"], alt)


def ee_nachweis(*namen):
    return "Fotos: " + " · ".join('<a href="%s" rel="noopener">%s</a>, %s' % (e(EE[n]["seite"]), e(EE[n]["urheber"].replace(" (Diskussion)", "")), e(EE[n]["lizenz"])) for n in namen)


def sonnenbahn():
    """Lauf der Sonne über Berlin (52,5° Nord) am 21. Juni und 21. Dezember: Blick nach Süden, Höhe und Himmelsrichtung berechnet"""
    B, breite = math.radians(52.5), 560
    s = ['<svg class="du-svg" viewBox="0 0 560 300" role="img" aria-label="Lauf der Sonne über Berlin. Im Juni steigt sie mittags auf 61 Grad und scheint etwa 17 Stunden. Im Dezember steigt sie nur auf 14 Grad und scheint knapp 8 Stunden.">'
         '<defs><linearGradient id="du-h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fbcd6"/><stop offset="1" stop-color="#e6eee6"/></linearGradient></defs><rect width="560" height="300" fill="url(#du-h)"/>']

    def ort(dek, h):
        d, w = math.radians(dek), math.radians(15 * (h - 12))
        hoch = math.asin(math.sin(B) * math.sin(d) + math.cos(B) * math.cos(d) * math.cos(w))
        az = math.degrees(math.atan2(math.sin(w), math.cos(w) * math.sin(B) - math.tan(d) * math.cos(B)))
        return breite / 2 + az * 270 / 135, 252 - math.degrees(hoch) * 3.3, math.degrees(hoch)
    for dek, farbe, r in ((23.44, "#E8A317", 11), (-23.44, "#C4521F", 11)):
        punkte = [ort(dek, h / 10) for h in range(0, 241)]
        s.append('<path d="M%s" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="2 5"/>' % ("L".join("%.1f %.1f" % p[:2] for p in punkte if p[2] >= -.4), farbe))
        s.append("".join('<circle cx="%.1f" cy="%.1f" r="%d" fill="%s"/>' % (x, y, r, farbe) for x, y, z in (ort(dek, h) for h in range(3, 22)) if z > 0))
    # Häuser und Bäume am Horizont, Höhe im gleichen Maßstab wie die Sonne
    haus = "M0 252V240H34V232H60V240H92V226L108 218L124 226V240H170V234H206V244H236V228H262V244H300V236H332V244H352V222L368 214L384 222V240H430V230H462V242H500V236H560V252Z"
    s.append('<path d="%s" fill="#5d7466"/><rect y="252" width="560" height="48" fill="#dfe5d3"/>' % haus)
    for y, text in ((104, "21. Juni: 61° hoch,"), (132, "etwa 17 Stunden"), (164, "21. Dezember: 14° hoch,"), (190, "knapp 8 Stunden")):
        s.append('<text x="280" y="%d" text-anchor="middle" style="font-size:24px;font-weight:700">%s</text>' % (y, text))
    for t, x in (("Osten", 100), ("Süden", 280), ("Westen", 460)):
        s.append('<text x="%d" y="284" text-anchor="middle" style="font-size:24px">%s</text>' % (x, t))
    return "".join(s) + "</svg>"


def novemberdaten():
    """Wind- und Solarstrom gegen Verbrauch, 3. bis 16. November 2026, Stundenwerte"""
    D = json.load(open(os.path.join(REPO, "daten", "strom.json"), encoding="utf-8"))
    r, n = D["reihen"], len(D["zeit"])
    wind = [(a + b) / 1000 for a, b in zip(r["Wind Onshore"], r["Wind Offshore"])]
    ws = [w + p / 1000 for w, p in zip(wind, r["Photovoltaik"])]
    last = [v / 1000 for v in r["Netzlast"]]
    X, Y = (lambda i: 60 + i * 1020 / (n - 1)), (lambda v: 390 - v * 4.6)

    def flaeche(oben, unten):
        return "M" + "L".join("%.1f %.1f" % (X(i), Y(v)) for i, v in enumerate(oben)) + "L" + "L".join("%.1f %.1f" % (X(i), Y(v)) for i, v in reversed(list(enumerate(unten)))) + "Z"
    s = ['<svg class="du-svg" viewBox="0 0 1100 450" role="img" aria-label="Stromverbrauch und Strom aus Wind und Sonne in Deutschland, 3. bis 16. November 2026. Vom 8. bis 12. November liefern Wind und Sonne sehr wenig.">']
    for v in range(0, 81, 20):
        s.append('<path d="M60 %.0fH1080" stroke="#c9cfbf"/><text x="50" y="%.0f" text-anchor="end">%d</text>' % (Y(v), Y(v) + 6, v))
    s.append('<path d="%s" fill="#2f6f9e"/><path d="%s" fill="#E8A317"/>' % (flaeche(wind, [0] * n), flaeche(ws, wind)))
    s.append('<path d="M%s" fill="none" stroke="#1d2e28" stroke-width="3"/>' % "L".join("%.1f %.1f" % (X(i), Y(v)) for i, v in enumerate(last)))
    for i, z in enumerate(D["zeit"]):
        if z.endswith("T00:00") or i == 0:
            s.append('<path d="M%.1f 390v8" stroke="#1d2e28" stroke-width="2"/>' % X(i))
        if z.endswith("T12:00"):
            s.append('<text x="%.1f" y="416" text-anchor="middle">%d.11.</text>' % (X(i), int(z[8:10])))
    s.append('<text x="60" y="16">Gigawatt (GW)</text><text x="300" y="16" style="font-weight:700">Linie: Verbrauch</text><rect x="500" y="2" width="22" height="16" fill="#E8A317"/><text x="530" y="16">Solar</text><rect x="620" y="2" width="22" height="16" fill="#2f6f9e"/><text x="650" y="16">Wind</text></svg>')
    return "".join(s), min(ws), D


def preis(name, wert, text):
    return '<span>%s</span><i style="width:%.1f%%"></i><b>%s</b>' % (name, wert / 9, text)


DIAGRAMM, KLEINSTER, SMARD = novemberdaten()

FOLIEN = [
    titel("Geografie, Klasse 9, Ressourcen", "Dunkelflaute", "Wenn Wind und Sonne fehlen", R.FOTOS.figur("strommast", "Strommast mit Leitungen in der Abenddämmerung. Auf dem Feld liegt Schnee.", "Strommast im Winter.", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:84px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, Arbeitsblatt Seite 1 oben"), "Strom aus Sonne, Wind oder Wasser", auftrag(1, "<b>Erkläre</b> in zwei Sätzen, wie aus einer erneuerbaren Energiequelle Strom entsteht. Wähle eine: Sonne, Wind oder Wasser.", "●○○ E") +
          '<div class="du-drei">' + "".join('<div>%s<p>%s</p></div>' % (ee(n, a), t) for n, t, a in (("sonne-dach", "Sonne", "Solaranlage auf einem Hausdach"), ("wind-land", "Wind", "Windräder auf einem Feld"), ("wasser-lauf", "Wasser", "Wasserkraftwerk an einem Fluss"))) + '</div>' + R.VORLESEN + '<p class="pr-nachweis ge-fest">%s</p>' % ee_nachweis("sonne-dach", "wind-land", "wasser-lauf"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 5, "alle"), "Eine Meldung aus dem November 2025", R.zwei(
        '<p class="ge-text"><b>M1</b> Wochenende im November 2025: Alle Windräder und Solaranlagen in Deutschland können zusammen 163 GW Strom erzeugen. Sie lieferten zeitweise weniger als 5 GW.</p>'
        '<div class="du-balken"><p>Möglich: <b><span data-zaehler data-bis="163" data-stellen="0" data-dauer="1800">163</span> GW</b> alle Anlagen zusammen</p><i style="width:100%"></i></div><div class="du-balken"><p>Geliefert: <b>unter 5 GW</b> zeitweise</p><i style="width:3.07%"></i></div>'
        '<p class="pr-tipp">GW = Gigawatt: Das misst, wie viel Strom gleichzeitig erzeugt wird. Im ganzen Jahr 2025 kamen 55,9 % des Stroms aus erneuerbaren Energien.</p>',
        '<div class="du-bild">' + R.FOTOS.img("windraeder", "Fünf Windräder vor grauem Himmel") + '<div style="height:10px"></div>' + R.FOTOS.img("solar-schnee", "Zwei Solaranlagen im Schnee. Die Module sind weiß bedeckt.") + '</div>', "minmax(0,1fr) 316px") +
        auftrag(1, "<b>Beschreibe</b> M1 und schreibe zwei Beobachtungen auf.", "●○○ E") + '<p class="pr-nachweis ge-fest">Quelle: ingenieur.de, 13.11.2025 (Prognose Fraunhofer IEE); Fraunhofer ISE, Energy-Charts 2026. %s · %s</p>' % (R.FOTOS.nachweis("windraeder"), R.FOTOS.nachweis("solar-schnee")) + weg(1), "pr-dunkel ge-dicht", "data-film"),

    fragenfeld(5, R.IMPULSE).replace('<div class="pr-fragenfeld"', auftrag(2, "<b>Entwickle</b> eine Frage, die M1 bei dir aufwirft. Einigt euch zu zweit auf eine gemeinsame Frage.", "●●○ E–F", True) + '<div class="pr-fragenfeld"'),

    folie("Unsere Frage", kopfzeile("Fragen", 0, "alle"), "Unsere Frage für heute", '<p class="du-frage" data-leitfrage>Wähle auf der vorigen Folie eine Frage aus.</p><p class="pr-gross" style="font-size:30px">Schreibe die Frage in den Kasten auf dem Arbeitsblatt, Seite 1. Wir kommen am Ende der Stunde darauf zurück.</p>' + weg(1), "pr-dunkel"),

    folie("Ursache", kopfzeile("Erarbeitung, Ursache", 10, "allein, dann zu zweit"), "Warum gibt es Dunkelflauten?", auftrag(3, "<b>Erkläre</b> mit M2 (Z. 4–6), warum eine Dunkelflaute vor allem im Winter vorkommt.", "●●○ E–F") + R.zwei(
        R.zeilen(("Eine <b>Dunkelflaute</b> ist eine Wetterlage mit wenig Sonne und wenig Wind.", "Das gilt für ein großes Gebiet, zum Beispiel für ganz Deutschland.", "Dann liefern Solaranlagen und Windräder fast keinen Strom.", "Eine Dunkelflaute kommt vor allem im Spätherbst und im Winter vor.",
                  "Dann bleibt das Wetter oft mehrere Tage gleich: Nebel, Wolken, Windstille.", "Außerdem sind die Tage kurz und die Sonne steht tief.", "Das Fraunhofer ISE spricht von einer Dunkelflaute, wenn Wind und Sonne", "mindestens 2 Tage lang zusammen weniger als 10 % des Strombedarfs decken."),
                 "<b>M2</b> · Quelle: Vattenfall Magazin (21.10.2026), Definition nach Fraunhofer ISE; Z. 5–6 ergänzt."),
        sonnenbahn() + '<p class="pr-tipp" style="margin:4px 0 0">Sonne über Berlin, ein Punkt je Stunde, berechnet.</p><p class="pr-hilfe"><b>Tipp:</b> Im Winter bleibt das Wetter … · Außerdem sind die Tage … · Deshalb liefern …</p>', "minmax(0,1fr) 380px") +
        R.buch("Echte Daten: November 2026", DIAGRAMM, 'Daten: <a href="https://www.smard.de">%s</a>, <a href="%s">CC BY 4.0</a>, Stundenwerte, eigene Zeichnung' % (e(SMARD["vermerk"]), SMARD["lizenz"]), '<p class="pr-tipp">So viel Strom brauchte Deutschland, und so viel kam aus Wind und Sonne. Kleinster Wert: %s GW.</p>' % ("%.1f" % KLEINSTER).replace(".", ",")) + weg(2), "ge-dicht du-m2"),

    folie("Folge", kopfzeile("Erarbeitung, Folge", 14, "allein, dann zu zweit"), "Was passiert, wenn Wind und Sonne fehlen?", R.zwei(
        R.zeilen(("In einer Dunkelflaute fehlt der Strom aus Wind und Sonne.", "Gas- und Kohlekraftwerke und Stromimporte aus dem Ausland springen ein.", "Gaskraftwerke lassen sich schnell regeln, sind aber die teuersten Kraftwerke.", "Dann bestimmen sie den Preis an der Strombörse."), "<b>M3</b> · Quelle: utopia.de, Ratgeber Dunkelflaute (vereinfacht)."),
        '<div class="du-bild">%s</div><p class="pr-tipp" style="margin-top:4px">Kohlekraftwerk Niederaußem bei Köln</p>' % R.FOTOS.img("kraftwerk", "Kraftwerk mit Kühltürmen und Dampfwolken, davor Strommasten"), "minmax(0,1fr) 400px") +
        '<p style="margin:8px 0 0;font-size:21px"><b>Börsenpreis für Strom</b> in Euro pro MWh (MWh = Megawattstunde, eine Strommenge)</p><div class="du-preis">' + preis("Jahresdurchschnitt 2024", 79, "79 €") + preis("Dunkelflaute Nov./Dez. 2024, zeitweise", 300, "über 300 €") + preis("Spitze in der Dunkelflaute 2024", 900, "über 900 €") + '</div><p class="pr-nachweis ge-fest">%s</p>' % R.FOTOS.nachweis("kraftwerk") + weg(3), "ge-dicht"),

    folie("Wirkungskette", kopfzeile("Erarbeitung, Folge", 0, "allein, dann zu zweit"), "Von der Ursache zur Folge", auftrag(4, "<b>Verknüpfe</b> die Ursache aus M2 mit der Folge aus M3. Fülle die Wirkungskette aus.", "●●○ E–F") +
          '<div class="du-kette"><div><b>Ursache</b>wenig Sonne und wenig Wind</div><span aria-hidden="true">→</span><div class="um">%s</div><span aria-hidden="true">→</span><div class="um">%s</div><span aria-hidden="true">→</span><div><b>Folge</b>%s</div></div>' % (R.schreib("Zweites Glied der Kette", "Wer springt ein?", 128), R.schreib("Drittes Glied der Kette", "Was kostet das?", 128), R.schreib("Folge", "", 90)) +
          '<p class="pr-hilfe"><b>Wortspeicher:</b> Gas-kraft-wer-ke · Koh-le-kraft-wer-ke · Strom-im-por-te · teu-rer · Bör-sen-preis</p>' +
          R.kurz("<b>Eine mögliche Kette:</b> wenig Sonne und wenig Wind → Gas- und Kohlekraftwerke und Stromimporte springen ein → Gaskraftwerke sind teuer und bestimmen den Börsenpreis → Strom wird teurer. <b>Vergleiche</b> mit deiner Kette.", "Prüfe deine Kette") + weg(3), "ge-dicht"),

    folie("Urteil", kopfzeile("Erarbeitung, Urteil", 16, "zu zweit, dann allein"), "Zwei Stimmen: Wie sicher ist unser Strom?", '<div class="ge-zwei" style="grid-template-columns:repeat(2,minmax(0,1fr));grid-gap:20px;margin-bottom:8px"><div class="ge-text"><h3>Position A: Bundesnetzagentur</h3><p><b>M4</b> Die Behörde sagt: Strom wird auch im Winter nicht knapp. Preisspitzen von 300 € pro MWh sind eingeplant. Deutschland kauft Strom im Ausland, wenn er dort billiger ist. Die Nachbarländer machen das auch.</p></div>'
          '<div class="ge-text"><h3>Position B: Chef eines Energiekonzerns</h3><p>Er sagt: Dunkelflauten kommen regelmäßig vor. Das Stromsystem muss darauf ausgelegt sein. Deshalb braucht Deutschland Kraftwerke, die jederzeit einschaltbar sind.</p></div></div>'
          '<p class="pr-nachweis ge-fest" style="margin:0 0 10px">Quellen: Bundesnetzagentur, Insight „Dunkelflaute? Kein Grund zur Panik“; Euronews, 13.11.2026 (Uniper). Vereinfacht.</p>' + auftrag("4 Min.", "<b>Beschreibe</b> deiner Partnerin oder deinem Partner eine Position in einem Satz. Links nimmt Position A, rechts Position B.", "●○○ E") +
          auftrag(5, "<b>Beurteile</b>, wie sicher unser Strom bei einer Dunkelflaute ist. Beantworte damit auch unsere Frage. Belege je einen Punkt aus M3 und M4.", "●●○ F–G") + '<p class="pr-hilfe"><b>Kriterien:</b> Versorgung · Preis · Klima. <b>Satzanfänge:</b> Ich beurteile die Lage so: … · Das zeigt M … · Dagegen spricht …</p>' + weg(4), "ge-dicht"),

    folie("Gruppenpuzzle", kopfzeile("Vertiefung, Gruppenpuzzle", 18, "Vierergruppen"), "Vier Lösungsbausteine", '<div class="du-vier">' + "".join('<div>%s<p>%s</p></div>' % (b, n) for n, b in (
        ("A Stromverbund", R.FOTOS.img("strommast", "Strommast mit Leitungen im Winter")), ("B Speicher", ee("pumpspeicher-oben", "Oberes Becken eines Pumpspeicherwerks")),
        ("C Steuerbare Kraftwerke", R.FOTOS.img("kraftwerk", "Kraftwerk mit Kühltürmen und Dampfwolken")), ("D Flexibler Verbrauch", R.FOTOS.img("e-auto", "Elektroauto an einer Ladesäule")))) + '</div>' +
        '<div class="ge-zwei" style="grid-template-columns:repeat(2,minmax(0,1fr));margin-top:12px"><div><p class="ge-text" style="margin:0 0 10px"><b>1 · Experten (5 Min.)</b><br>Jede Person der Vierergruppe bekommt eine Karte (A bis D, Blatt 2).</p>' + auftrag(6, "<b>Beschreibe</b> mit deiner Karte, wie dein Baustein in einer Dunkelflaute hilft und wo er an Grenzen stößt. Trage es in deine Zeile ein.", "●●○ F") +
        '</div><div><p class="ge-text" style="margin:0 0 10px"><b>2 · Austausch (11 Min.)</b><br>Reihum erklärt jede Person ihren Baustein. Alle füllen die Tabelle aus.</p>' + auftrag(7, "<b>Erkläre</b> deiner Gruppe deinen Baustein. Trage die Erklärungen der anderen in die Tabelle ein.", "●●○ F") + '</div></div>'
        '<p class="pr-tipp">Bleibt an eurem Tisch. Wer fertig ist, prüft: Passen „Hilfe“ und „Grenze“ zu den Texten?</p><p class="pr-nachweis ge-fest" style="margin-top:4px">%s · %s · %s</p>' % (ee_nachweis("pumpspeicher-oben"), R.FOTOS.nachweis("strommast", True), R.FOTOS.nachweis("kraftwerk", True) + " · " + R.FOTOS.nachweis("e-auto")) + weg(5), "ge-dicht"),

    folie("Dein Vorschlag", kopfzeile("Transfer", 3, "allein"), "Dein Vorschlag", auftrag(8, "<b>Entwickle</b> einen Vorschlag: Wie soll sich Deutschland auf die nächste Dunkelflaute vorbereiten? Wähle zwei Bausteine. Begründe mit Kriterien.", "●●● G") + '<div class="du-krit"><span>Kosten</span><span>Klima</span><span>Tempo</span><span>Dauer der Flaute</span></div><p class="pr-tipp">Allein, 3 Minuten. Dann geht es in die Gruppe.</p>' + weg(5)),

    folie("Gruppenvorschlag", kopfzeile("Sicherung, Gruppe", 3, "Gruppe"), "Gruppenvorschlag", auftrag(9, "<b>Vergleiche</b> eure Vorschläge in der Gruppe und einigt euch auf einen. Eine Person stellt ihn der Klasse in einem Satz vor.", "●●○ F–G") + '<p class="du-frage" style="margin:26px 0;color:var(--color-ink);background:var(--color-paper-2)">Wir schlagen vor: … und …, weil …</p><p class="pr-tipp">Ihr habt 3 Minuten. Bestimmt eine Sprecherin oder einen Sprecher. Schreibt den Satz in den Kasten auf Blatt 2.</p>' + weg(5)),

    folie("Pitch", kopfzeile("Sicherung, Pitch", 5, "alle"), "Pitch-Runde: Die Klasse moderiert", R.zwei('<div class="ge-text"><h3>Moderationskarten 1 und 2</h3><p>Zwei Schülerinnen oder Schüler moderieren. Jede Person hat eine gedruckte Karte.</p><p><b>1</b> Ziehe eine Gruppe (Knopf rechts).</p><p><b>2</b> Die Gruppe nennt ihren Vorschlag in einem Satz.</p><p><b>3</b> Fragt die Klasse: Überzeugt das? Welches Kriterium passt?</p><p><b>4</b> Tippt die gewählten Bausteine in der Strichliste an.</p></div>',
          '<div data-ziehen><div class="ub-knoepfe" style="margin-top:0"><label style="font-size:21px">Gruppen <input class="du-zahl" type="number" min="2" max="12" value="6" inputmode="numeric" aria-label="Anzahl der Gruppen"></label><button type="button" class="knopf voll">Nächste Gruppe ziehen</button></div><p class="du-ziehen" aria-live="polite">–</p></div>'
          '<div data-zaehlen="strich">' + "".join('<div class="ub-strich"><button type="button" class="ub-zahl"><span>%s</span><span class="ub-anz"></span></button><span class="ub-summe">0</span><button type="button" class="ub-minus" title="Strich zurück" aria-label="Strich zurück bei %s">−</button></div>' % (n, n) for n in ("A Stromverbund", "B Speicher", "C Kraftwerke", "D Verbrauch")) + '</div>', "480px minmax(0,1fr)") + weg(5), "ge-dicht"),

    folie("Ergebnis", kopfzeile("Sicherung, Ergebnis", 4, "Gruppe"), "Wir beantworten unsere Frage", '<p class="pr-unsere">Unsere Frage: <b data-leitfrage></b></p>' + auftrag(10, "<b>Erkläre</b> in der Gruppe in zwei Sätzen, wie sicher der Strom bei einer Dunkelflaute ist. Schreibt euren Merksatz in den Kasten auf Blatt 2.", "●●○ F") + '<p class="pr-hilfe"><b>Satzanfänge:</b> Wenn Wind und Sonne fehlen, … · Dadurch … · Streitpunkt ist … · Hilfreich sind …</p>'
          '<details class="pr-loesung" style="margin-top:16px"><summary>Vergleiche mit dem Tafelbild</summary><div class="du-kette" style="grid-template-columns:minmax(0,1fr) 40px minmax(0,1fr) 40px minmax(0,1fr)"><div><b>Wind und Sonne fehlen</b>Dunkelflaute, meist im Winter</div><span aria-hidden="true">→</span><div><b>Ersatz</b>Gas- und Kohlekraftwerke und Importe springen ein</div><span aria-hidden="true">→</span><div><b>Folge</b>Der Börsenpreis steigt.</div></div>'
          '<p class="ge-text"><b>Streitfrage:</b> Reicht das System (A) oder braucht es mehr Reserve (B)? Bausteine helfen, jeder hat eine Grenze.</p></details>' + weg(5), "ge-dicht"),

    folie("Exit-Ticket", kopfzeile("Reflexion", 3, "allein"), "Exit-Ticket", auftrag(11, "<b>Beurteile</b> allein in zwei Sätzen: Hat sich deine Meinung seit Aufgabe 5 verändert? Begründe.", "●●○ F") + '<p class="pr-tipp" style="margin-top:26px">Abgabe am Ende der Stunde.</p>' + weg(4)),
]
SKRIPT = """<script>
/* Gruppe ziehen: jede Gruppe kommt einmal dran */
(function () {
  "use strict";
  var box = document.querySelector("[data-ziehen]"), ein = box.querySelector("input"), aus = box.querySelector(".du-ziehen"), rest = [], n = 0;
  function voll() { n = Math.max(2, Math.min(12, parseInt(ein.value, 10) || 6)); rest = []; for (var i = 1; i <= n; i++) rest.push(i); }
  ein.addEventListener("change", function () { voll(); ein.value = n; aus.textContent = "\\u2013"; });
  box.querySelector("button").addEventListener("click", function () {
    if (!n) voll();
    if (!rest.length) { aus.textContent = "Alle waren dran"; n = 0; return; }
    aus.textContent = "Gruppe " + rest.splice(Math.floor(Math.random() * rest.length), 1)[0];
  });
})();
</script>
"""

R.zeige("ressourcen/dunkelflaute", "Dunkelflaute (Geo 9)", "Präsentation Geografie Klasse 9: Dunkelflaute: Ursache, Folge, Urteil und Lösungsvorschlag.", FOLIEN, "praes-g9-dunkelflaute", STIL, SKRIPT)
