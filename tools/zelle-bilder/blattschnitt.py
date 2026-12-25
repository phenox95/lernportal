#!/usr/bin/env python3
"""Zeichnet Blattquerschnitte nach dem Mikroskopbild (Laubblatt und Schwimmblatt der Seerose) als SVG und rechnet sie mit Chrome in webp um.
Lage der Schichten wie in M2 auf dem Arbeitsblatt (Fotosynthese 4), damit Nummern und Felder passen.
Aufruf: python3 tools/zelle-bilder/blattschnitt.py, Ergebnis: biologie/klasse-7/zelle/fotosynthese-4/praesentation/bilder/"""
import math
import os
import random
import subprocess
import tempfile

from PIL import Image

ZIEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../biologie/klasse-7/zelle/fotosynthese-4/praesentation/bilder/")
DEFS = """<defs>
<linearGradient id="pa" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#A9CF7F"/><stop offset=".3" stop-color="#D7ECB9"/><stop offset=".7" stop-color="#CDE6AB"/><stop offset="1" stop-color="#9BC46F"/></linearGradient>
<radialGradient id="sw" cx=".42" cy=".36" r=".75"><stop offset="0" stop-color="#E3F2CC"/><stop offset=".65" stop-color="#C6E1A2"/><stop offset="1" stop-color="#94BC6A"/></radialGradient>
<radialGradient id="ch" cx=".4" cy=".32" r=".8"><stop offset="0" stop-color="#7CC558"/><stop offset=".55" stop-color="#3F9438"/><stop offset="1" stop-color="#1F6124"/></radialGradient>
<linearGradient id="ep" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E6EFDC"/></linearGradient>
<linearGradient id="cu" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#F9E3A0"/><stop offset="1" stop-color="#D9A93B"/></linearGradient>
<radialGradient id="xy"><stop offset="0" stop-color="#FFFDF8"/><stop offset="1" stop-color="#F0D9C6"/></radialGradient>
<radialGradient id="ph"><stop offset="0" stop-color="#FBF3CF"/><stop offset="1" stop-color="#E0CC85"/></radialGradient>
<radialGradient id="sc" cx=".42" cy=".38" r=".75"><stop offset="0" stop-color="#C9E6A6"/><stop offset="1" stop-color="#7DB058"/></radialGradient></defs>"""


def chloroplast(x, y, w, r=5.6):
    """Linsenförmig, innen feine dunkle Stapel (Grana)"""
    s = "".join('<path d="M%.1f -1.9 V1.9"/>' % (r * k) for k in (-.5, -.15, .2, .55))
    return '<g transform="translate(%.1f %.1f) rotate(%d)"><ellipse rx="%.1f" ry="%.1f" fill="url(#ch)" stroke="#1C5520" stroke-width=".5"/><g stroke="#1B5A20" stroke-width="1" opacity=".55">%s</g></g>' % (x, y, w, r, r * .62, s)


def rund(punkte):
    """Geschlossene weiche Linie durch die Punkte"""
    n = len(punkte)
    d = "M%.1f %.1f" % punkte[0]
    for i in range(n):
        a, b, c, e = punkte[i - 1], punkte[i], punkte[(i + 1) % n], punkte[(i + 2) % n]
        d += "C%.1f %.1f %.1f %.1f %.1f %.1f" % (b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (e[0] - b[0]) / 6, c[1] - (e[1] - b[1]) / 6, c[0], c[1])
    return d + "Z"


def lappen(z, x, y, r, streck=1.25, gruen=6):
    """Zelle des Schwammgewebes: unregelmäßig gelappt, Chloroplasten am Rand"""
    p0, k = z.random() * 6.28, z.choice((3, 4))
    f = lambda w: 1 + .2 * math.sin(k * w + p0) + .06 * math.sin(7 * w + p0 * 2)  # noqa: E731
    pkt = [(x + streck * r * f(w) * math.cos(w), y + r * f(w) * math.sin(w)) for w in (i * math.pi / 8 for i in range(16))]
    aus = '<path d="%s" fill="url(#sw)" stroke="#5F8747" stroke-width="2"/>' % rund(pkt)
    for i in range(gruen):
        w = p0 + i * 6.283 / gruen + z.uniform(-.2, .2)
        aus += chloroplast(x + streck * r * f(w) * .66 * math.cos(w), y + r * f(w) * .66 * math.sin(w), math.degrees(w) + 90, 4.9)
    return aus


def epidermis(z, breite, y, h, luecken, oben):
    """Eine Zellschicht, luecken: Mitten der Spaltöffnungen"""
    aus, x = "", 0
    while x < breite:
        b = z.uniform(38, 58)
        for m in luecken:
            if x < m - 17 and x + b > m - 36:
                b = m - 17 - x
            elif m - 17 <= x < m + 17:
                x, b = m + 17, z.uniform(38, 50)
        if breite - x - b < 24:
            b = breite - x
        q = z.uniform(-2, 2)
        aus += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="9" fill="url(#ep)" stroke="#7E9A69" stroke-width="2.2"/>' % (x + .6, y + max(0, q), b - 1.2, h - abs(q))
        aus += '<ellipse cx="%.1f" cy="%.1f" rx="5" ry="3.4" fill="#C9BEDA" stroke="#9A8BB3" stroke-width=".8" opacity=".85"/>' % (x + b * z.uniform(.25, .75), y + h * (.7 if oben else .35))
        x += b
    return aus


def spalt(x, y, oben):
    """Spaltöffnung im Querschnitt: zwei Schließzellen mit dicker Innenwand, dazwischen der Spalt"""
    s = 1 if oben else -1
    aus = ""
    for v in (-1, 1):
        aus += '<path d="M%.1f %.1f q%.1f %.1f %.1f %.1f q%.1f %.1f %.1f %.1f q%.1f %.1f %.1f %.1fZ" fill="url(#sc)" stroke="#3E6B2F" stroke-width="2.4" stroke-linejoin="round"/>' % (x + v * 3.2, y - s * 11, v * 9, -s * 5, v * 15, s * 3, v * 3, s * 12, -v * 3, s * 19, -v * 9, s * 5, -v * 12, -s * 4)
        aus += chloroplast(x + v * 10, y - 3, 60 * v, 3.8) + chloroplast(x + v * 11, y + 6, -50 * v, 3.8)
    return aus


def leitbuendel(z, x, y, r):
    aus = '<circle cx="%d" cy="%d" r="%.1f" fill="#EAF1D6" stroke="#5F8747" stroke-width="2"/>' % (x, y, r)
    n = 15
    for i in range(n):
        w = i * 6.283 / n
        aus += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" transform="rotate(%d %.1f %.1f)" fill="url(#sw)" stroke="#6B9150" stroke-width="1.6"/>' % (x + r * .86 * math.cos(w), y + r * .86 * math.sin(w), r * .17, r * .15, math.degrees(w) + 90, x + r * .86 * math.cos(w), y + r * .86 * math.sin(w))
    for a, b, g in ((-.36, -.2, .17), (0, -.34, .2), (.37, -.2, .17), (-.18, -.02, .13), (.17, 0, .14), (-.5, .04, .1), (.5, .05, .1), (-.2, -.52, .09), (.22, -.55, .09)):
        aus += '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="url(#xy)" stroke="#A9573B" stroke-width="3"/>' % (x + a * r, y + b * r, g * r)
    for i in range(15):
        a, b = -.42 + (i % 5) * .21 + (i // 5 % 2) * .08, .24 + (i // 5) * .15
        aus += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="url(#ph)" stroke="#96803A" stroke-width="1.4"/>' % (x + a * r, y + b * r, r * .1, r * .08)
    return aus


def palisaden(z, breite, y, h, luecken=()):
    aus, n = "", round(breite / 38)
    b = breite / n
    for i in range(n):
        x, o, u = i * b, y + z.uniform(0, 3), y + h - z.uniform(0, 8)
        if any(abs(x + b / 2 - m) < b * .8 for m in luecken):
            o += 24  # Atemhöhle unter der Spaltöffnung
        aus += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="14" fill="url(#pa)" stroke="#5F8747" stroke-width="2"/>' % (x + 1.2, o, b - 2.4, u - o)
        aus += '<ellipse cx="%.1f" cy="%.1f" rx="5.5" ry="6.5" fill="#C9BEDA" stroke="#9A8BB3" stroke-width=".9"/>' % (x + b / 2 + z.uniform(-3, 3), o + (u - o) * z.uniform(.35, .7))
        for s in (0, 1):
            k = o + 11 + s * 3
            while k < u - 8:
                aus += chloroplast(x + (8.5 if not s else b - 8.5) + z.uniform(-1, 1), k, 90 + z.uniform(-14, 14))
                k += z.uniform(10.5, 13)
        aus += chloroplast(x + b / 2 - 3, o + 7.5, 8) + chloroplast(x + b / 2 + 3, u - 7, -8)
    return aus


def laubblatt():
    z, w, h = random.Random(7), 500, 342
    aus = '<rect width="%d" height="%d" fill="#F4F8EC"/>' % (w, h)
    spaltx, lx, ly = 310, 122, 236
    orte = []
    for reihe, y in enumerate((192, 220, 250, 281)):
        x = -8 + (reihe % 2) * 27
        while x < w + 14:
            px, py, r = x + z.uniform(-4, 4), y + z.uniform(-3, 3), z.uniform(14, 18)
            if math.hypot(px - lx, py - ly) > 62 and math.hypot((px - spaltx) * .9, py - 306) > 46 and not (reihe in (1, 2) and z.random() < .12):
                orte.append((px, py, r))
            x += z.uniform(46, 58)
    aus += "".join(lappen(z, *o) for o in orte)
    aus += leitbuendel(z, lx, ly, 38) + palisaden(z, w, 50, 120)
    aus += '<rect width="%d" height="9" rx="3" fill="url(#cu)" stroke="#A87E22" stroke-width="1.2"/>' % w + epidermis(z, w, 9, 38, (), True)
    aus += epidermis(z, w, 304, 34, (spaltx,), False) + '<path d="M0 339.5 H%d M%d 339.5 H%d" stroke="#D9A93B" stroke-width="3"/>' % (spaltx - 14, spaltx + 14, w) + spalt(spaltx, 322, False)
    return aus, w, h


def seerose(oben):
    """Schwimmblatt: Palisaden, darunter große Luftkammern zwischen dünnen Zellwänden aus einer Zellreihe"""
    z, w, h = random.Random(11), 760, 230
    sp = (190, 560)
    aus = '<rect width="%d" height="%d" fill="#F4F8EC"/>' % (w, h)
    for x in range(-20, w + 40, 95):
        neig = z.uniform(-16, 16)
        for k in range(5):
            aus += lappen(z, x + neig * k / 4, 116 + k * 20, 11, 1.05, 3)
    for x in range(8, w + 20, 27):
        aus += lappen(z, x, 192 + z.uniform(-1, 1), 10, 1.35, 3) + lappen(z, x - 12, 109, 10, 1.3, 4)
    aus += leitbuendel(z, 375, 152, 30) + palisaden(z, w, 38, 66, sp if oben else ())
    aus += '<path d="M0 3 H%d" stroke="#D9A93B" stroke-width="6"/>' % w + epidermis(z, w, 6, 30, sp if oben else (), True) + epidermis(z, w, 202, 26, () if oben else sp, False)
    if oben:
        aus += "".join('<rect x="%d" y="-1" width="24" height="9" fill="#EAF4F8"/>' % (m - 12) for m in sp)
    aus += "".join(spalt(m, 21 if oben else 215, oben) for m in sp)
    return aus, w, h


def webp(bild, name):
    inhalt, w, h = bild
    with tempfile.TemporaryDirectory() as t:
        with open(t + "/b.html", "w", encoding="utf-8") as f:
            f.write('<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" style="display:block">%s%s</svg>' % (w, h, w, h, DEFS, inhalt))
        subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=3", "--window-size=%d,%d" % (w, h), "--screenshot=" + t + "/b.png", t + "/b.html"], check=True, capture_output=True)
        b = Image.open(t + "/b.png").convert("RGB")
        b.resize((round(w * 2.6), round(h * 2.6)), Image.LANCZOS).save(ZIEL + name, quality=84, method=6)
        print(name, b.size, os.path.getsize(ZIEL + name) // 1024, "KB")


os.makedirs(ZIEL, exist_ok=True)
webp(laubblatt(), "blattschnitt.webp")
webp(seerose(True), "seerose-oben.webp")
webp(seerose(False), "seerose-unten.webp")
