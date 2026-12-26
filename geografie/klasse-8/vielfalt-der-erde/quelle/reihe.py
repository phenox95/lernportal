"""Gemeinsame Bausteine der Reihe Vielfalt der Erde (Geo 8, Themenfeld 3.3) für Präsentationen und Druckblätter.
Klimadaten: werkzeuge/klimadiagramm/orte.js (Mittel 1991 bis 2020, GHCN-Daily, NOAA). Fotos: ../bilder/, Nachweise bilder.json.
Weltkarten: weltkarte.webp (NASA Blue Marble) und daten/weltkarte.json (Natural Earth), beide 85° Nord bis 60° Süd."""
import json
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(HIER, *[".."] * 4)
sys.path.insert(0, os.path.join(REPO, "tools"))
from praes_garden import Bilder, auftrag, e, folie, kopfzeile, seite  # noqa: E402,F401
from praes_uebung import DICHT, FRAGE, SATZ, VORLESEN, deck, karte, knoepfe, kurz, merksatz, reiter, schieber, schreib, silben, ziel, zwei  # noqa: E402,F401

ORDNER = "geografie/klasse-8/vielfalt-der-erde/"
PHASE = "Geografie, Klasse 8, Vielfalt der Erde"
FOTOS = Bilder("../../bilder", os.path.join(HIER, "bilder.json"))
IMPULSE = ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]
_js = open(os.path.join(REPO, "werkzeuge/klimadiagramm/orte.js"), encoding="utf-8").read()
ORTE = {o["id"]: o for o in json.loads(re.sub(r",\s*\]\s*;?\s*$", "]", _js[_js.index("= [") + 2:].strip().rstrip(";")))}
NOAA = 'Klimadaten: <a href="https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily">GHCN-Daily, NOAA</a>, Mittel 1991 bis 2020, eigene Zeichnung'

STIL = "<style>\n" + DICHT + SATZ + """.vi-foto img, .vi-karte { display: block; width: 100%; height: auto; }
.vi-dia { display: block; width: 100%; height: auto; background: #fbf8f0; }
.vi-dia text { font-family: Andika, sans-serif; }
.ge-text + .pr-auftrag { margin-top: 14px; }
.vi-methode { border: 3px solid var(--color-accent); padding: 14px 20px 6px; }
.vi-methode > p { margin: 0 0 10px; font-size: 22px; font-weight: 700; color: var(--color-accent); }
.vi-methode ol { margin: 0; padding: 0; list-style: none; counter-reset: m; }
.vi-methode li { position: relative; margin: 0 0 14px; padding-left: 54px; font-size: 21px; line-height: 1.32; counter-increment: m; }
.vi-methode li::before { content: counter(m); position: absolute; left: 0; top: 2px; width: 38px; height: 38px; font: 700 24px/38px Andika, sans-serif; text-align: center; background: var(--color-accent); color: #fff; }
.vi-methode li b { display: block; font-size: 25px; }
"""


def _hoch(n):
    """Niederschlag in mm als Höhe auf der Temperaturachse: 10 °C = 20 mm, ab 100 mm verkürzt (10 °C = 100 mm)"""
    return n / 2 if n <= 100 else 50 + (n - 100) / 10


def klimadiagramm(ort, name, w=620, h=430, oben=50, unten=-20, sw=False, schrift=17):
    """Klimadiagramm nach Walter und Lieth als SVG. sw=True: nur Schwarz, Weiß, Grau für den Druck. name: Text für Vorleseprogramme"""
    o = ORTE[ort]
    warm, kalt, viel, tinte = ("#111", "#bbb", "#777", "#111") if sw else ("#b5371f", "#4f8fbf", "#1f557f", "#1d2e28")
    li, re_, ob, un = schrift * 2.9, schrift * 2.9, schrift * 1.9, schrift * 1.9
    y = lambda t: ob + (oben - t) / (oben - unten) * (h - ob - un)
    sp = (w - li - re_) / 12
    s = ['<svg class="vi-dia" viewBox="0 0 %d %d" role="img" aria-label="%s" font-size="%s" fill="%s">' % (w, h, e(name), schrift, tinte)]
    for t in range(unten, oben + 1, 10):
        s.append('<path d="M%.1f %.1fH%.1f" stroke="%s" stroke-width="1"/>' % (li, y(t), w - re_, "#999" if sw else "#cfc9b8"))
        if t <= 50:
            s.append('<text x="%.1f" y="%.1f" text-anchor="end" fill="%s">%s</text>' % (li - 7, y(t) + schrift * .35, warm, str(t).replace("-", "−")))
        if t >= 0:
            s.append('<text x="%.1f" y="%.1f" fill="%s">%d</text>' % (w - re_ + 7, y(t) + schrift * .35, "#111" if sw else viel, t * 2 if t <= 50 else 100 + (t - 50) * 10))
    s.append('<text x="%.1f" y="%.1f" text-anchor="end" font-weight="700" fill="%s">°C</text><text x="%.1f" y="%.1f" font-weight="700" fill="%s">mm</text>' % (li - 7, schrift * 1.05, warm, w - re_ + 7, schrift * 1.05, "#111" if sw else viel))
    for i, n in enumerate(o["n"]):
        x, b, hh = li + (i + .15) * sp, sp * .7, _hoch(n)
        if n:
            s.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"%s/>' % (x, y(min(hh, 50)), b, y(0) - y(min(hh, 50)), kalt, ' stroke="#111" stroke-width=".8"' if sw else ""))
        if hh > 50:
            s.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"%s/>' % (x, y(hh), b, y(50) - y(hh), viel, ' stroke="#111" stroke-width=".8"' if sw else ""))
    s.append('<path d="M%.1f %.1fH%.1f" stroke="%s" stroke-width="2"/>' % (li, y(0), w - re_, tinte))
    p = " ".join("%.1f,%.1f" % (li + (i + .5) * sp, y(t)) for i, t in enumerate(o["t"]))
    s.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="7" stroke-linejoin="round"/><polyline points="%s" fill="none" stroke="%s" stroke-width="3.5" stroke-linejoin="round"/>' % (p, "#fff" if sw else "#fbf8f0", p, warm))
    s += ['<text x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (li + (i + .5) * sp, h - schrift * .45, m) for i, m in enumerate("JFMAMJJASOND")]
    return "".join(s) + "</svg>"


BREITEN = ((66.6, "Nördlicher Polarkreis"), (23.4, "Nördlicher Wendekreis"), (0, "Äquator"), (-23.4, "Südlicher Wendekreis"))
ZONEN = (("Polarzone", 66.6, 85, "#7fb4d8"), ("Gemäßigte Zone", 40, 66.6, "#6fa56a"), ("Subtropen", 23.4, 40, "#e0a93b"), ("Tropen", 0, 23.4, "#cf5b3a"))


def _xy(lat, lon, w):
    return (lon + 180) / 360 * w, (85 - lat) / 360 * w


def weltkarte(punkte=(), w=1000, sw=False, linien=True, zonen=False, bild="../../bilder/weltkarte.webp", schrift=20, alt="Weltkarte", frei=""):
    """Weltkarte als SVG, 85° Nord bis 60° Süd. punkte: (Zeichen, Breite, Länge). sw=True: Umrisse für den Druck. zonen=True: vier Klimazonen als Farbbänder"""
    h = w * 145 / 360
    s = ['<svg class="vi-karte" viewBox="0 0 %d %.0f" role="img" aria-label="%s" font-family="Andika, sans-serif" font-size="%s">' % (w, h, e(alt), schrift)]
    if sw:
        d = "".join("M" + "L".join("%.1f %.1f" % _xy(max(-60, b), l, w) for l, b in ring) + "Z" for ring in json.load(open(os.path.join(REPO, "daten/weltkarte.json"), encoding="utf-8"))["ringe"] if max(b for _, b in ring) > -60)
        s.append('<rect width="%d" height="%.0f" fill="#fff" stroke="#111" stroke-width="1.5"/><path d="%s" fill="#d9d9d9" stroke="#111" stroke-width=".8"/>' % (w, h, d))
    else:
        s.append('<image href="%s" width="%d" height="%.1f" preserveAspectRatio="none"/>' % (bild, w, h))
    if zonen:
        for _, a, b, f in ZONEN:
            for u, o in ((a, b), (-min(b, 60), -a)):
                if o > u:
                    s.append('<rect x="0" y="%.1f" width="%d" height="%.1f" fill="%s" fill-opacity=".5"/>' % (_xy(o, 0, w)[1], w, (o - u) / 360 * w, f))
    if linien:
        for b, n in BREITEN:
            yy, f = _xy(b, 0, w)[1], "#111" if sw else "#fff"
            s.append('<path d="M0 %.1fH%d" stroke="%s" stroke-width="%s"%s/>' % (yy, w, f, 3 if b == 0 else 1.8, "" if b == 0 else ' stroke-dasharray="9 6"'))
            s.append('<text x="8" y="%.1f" fill="%s" stroke="%s" stroke-width="4" paint-order="stroke" stroke-linejoin="round">%s</text>' % (yy - 5, f, "#fff" if sw else "#14302a", n))
    for z, b, l in punkte:
        x, yy = _xy(b, l, w)
        r = schrift * .72
        s.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="#111" stroke-width="2"/><text x="%.1f" y="%.1f" text-anchor="middle" font-weight="700" fill="#111">%s</text>' % (x, yy, r, "#fff" if sw else "#ffd54a", x, yy + schrift * .36, z))
    return "".join(s) + frei + "</svg>"


def foto(name, alt):
    return '<div class="vi-foto">%s</div>' % FOTOS.img(name, alt)


def nachweis(*namen):
    """Bildnachweise für eine Folie, im Fluss unter den Bildern"""
    return '<p class="pr-nachweis ge-fest">%s</p>' % " · ".join(n if " " in n else FOTOS.nachweis(n) for n in namen)


# Kernmethoden der Reihe: (Name, drei Schritte). Die Karte sieht in jeder Stunde gleich aus.
METHODEN = {
    "detektive": ("Geo-Detektive in 3 Schritten", (("Spuren sammeln", "Untersuche deine Akte allein. Schreibe die Werte und die Spur auf."), ("Spuren tauschen", "Berichte deiner Gruppe. Die anderen schreiben mit."), ("Fall lösen", "Verbindet alle Spuren. Begründet eure Lösung."))),
    "versuch": ("Versuch in 3 Schritten", (("Vermuten", "Was wird passieren? Schreibe es auf, bevor du anfängst."), ("Messen", "Ändere nur 1 Sache. Miss immer gleich. Schreibe jeden Wert sofort auf."), ("Erklären", "Was zeigen die Werte? Vergleiche sie mit deiner Vermutung."))),
    "gefuege": ("Wirkungsgefüge in 3 Schritten", (("Karten finden", "Was verändert sich? Schreibe jede Veränderung auf 1 Karte."), ("Pfeile legen", "Ein Pfeil zeigt von der Ursache zur Folge."), ("Vorlesen", "Lies jeden Pfeil als Satz: „Weil …, …“ Passt der Satz? Dann bleibt der Pfeil."))),
}


def methodenkarte(name):
    """Methodenkarte für die Folie: Name der Methode und drei Schritte"""
    n, schritte = METHODEN[name]
    return '<div class="vi-methode"><p>Methode: %s</p><ol>%s</ol></div>' % (n, "".join("<li><b>%s</b>%s</li>" % s for s in schritte))


def zeige(ordner, titel, beschreibung, folien, stil="", spiel=True, skript=""):
    seite(ORDNER + ordner, titel, beschreibung, [silben(f) for f in folien], "praes-g8-" + ordner, fach="geo", stil=STIL + stil + "</style>\n", ueben=True, spiel=spiel, skript=skript)
