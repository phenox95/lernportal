"""Bilder der Stunde „26 von 31 Tagen“: Regenkalender, Schnitt durch den Regenwald (13,2 px = 1 m, Boden bei y = 960) und Wasserkreislauf.
Regentage: Wettermeldungen (METAR) vom Flughafen, mindestens eine Meldung mit Regen am Tag, Ortszeit, alle Tage mit Daten.
Quelle: NOAA Global Hourly, Stationen 82111099999 (Manaus) und 10385099999 (Berlin)."""

MANAUS_MAERZ = (2, 3, 4, 5, 7, 8, 9, 10, 11, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 31)
BERLIN_MAERZ = (12, 13, 14, 15, 17, 23, 24, 25, 26, 30, 31)
MANAUS_JULI = (1, 2, 3, 4, 5, 9, 10, 16, 26, 31)
STOCKWERKE = (("Baumriesen", "bis 65 m"), ("Kronendach", "25 bis 45 m"), ("Unterholz", "bis 20 m"), ("Boden", "0 m"))
# Bänder im Schnittbild: oben, unten
BAND = ((120, 400), (415, 712), (716, 936), (940, 1096))
KREIS = ("Regen fällt auf den Wald.", "Das Wasser tropft von Blatt zu Blatt auf den Boden.", "Flache Wurzeln nehmen das Wasser auf.", "Die Blätter geben Wasserdampf ab.", "Feuchte Luft steigt auf. In der Höhe entstehen Wolken.")


def kalender(titel, tage, start, sw=False, schrift=30, name=""):
    """Monat mit 31 Tagen als SVG. start: Wochentag des 1. (0 = Montag). Regentage mit Tropfen"""
    b, kopf = 100, 92
    reihen = (start + 31 + 6) // 7
    s = ['<svg class="wg" viewBox="0 0 %d %d" role="img" aria-label="%s" font-family="Andika, sans-serif" font-size="%d"><rect width="%d" height="%d" fill="#fff"/>' % (7 * b + 4, kopf + reihen * 84 + 4, name or titel, schrift, 7 * b + 4, kopf + reihen * 84 + 4)]
    s.append('<text x="6" y="36" font-size="36" font-weight="700" fill="#111">%s</text>' % titel)
    s += ['<text x="%d" y="82" text-anchor="middle" fill="#333">%s</text>' % (i * b + 52, t) for i, t in enumerate(("Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"))]
    for t in range(1, 32):
        x, y, r = (start + t - 1) % 7 * b + 2, (start + t - 1) // 7 * 84 + kopf + 2, t in tage
        s.append('<rect x="%d" y="%d" width="%d" height="84" fill="%s" stroke="#111" stroke-width="2"/>' % (x, y, b, ("#cfcfcf" if sw else "#1f6fa8") if r else "#fff"))
        s.append('<text x="%d" y="%d" fill="%s"%s>%d</text>' % (x + 8, y + 32, "#fff" if r and not sw else "#111", ' font-weight="700"' if r else "", t))
        if r:
            s.append('<path d="M%d %dc12 17 18 25 18 34a18 18 0 0 1-36 0c0-9 6-17 18-34z" fill="%s" stroke="%s" stroke-width="2"/>' % (x + 68, y + 20, "#444" if sw else "#bfe4fa", "#111" if sw else "#fff"))
    return "".join(s) + "</svg>"


def _schild(x, y, w, t, gross=34, anker="middle"):
    return '<rect x="%d" y="%d" width="%d" height="%d" rx="6" fill="#fff" stroke="#111" stroke-width="3"/><text x="%d" y="%d" text-anchor="%s" font-weight="700" fill="#111">%s</text>' % (x, y, w, gross * 1.5, x + (w / 2 if anker == "middle" else 14), y + gross * 1.08, anker, t)


def _nummer(n, x, y, sw=False, r=34):
    return '<circle cx="%d" cy="%d" r="%d" fill="%s" stroke="#111" stroke-width="4"/><text x="%d" y="%d" text-anchor="middle" font-size="44" font-weight="700" fill="#111">%d</text>' % (x, y, r, "#fff" if sw else "#ffd54a", x, y + 16, n)


def _pfeil(d, sx, sy, dx, dy, sw=False):
    """Kurve d mit Spitze bei (sx, sy) in Richtung (dx, dy), Länge 1"""
    p = "%d,%d %.0f,%.0f %.0f,%.0f" % (sx + dx * 34, sy + dy * 34, sx - dy * 26, sy + dx * 26, sx + dy * 26, sy - dx * 26)
    f = "#111" if sw else "#0f64a0"
    return '<path d="%s" fill="none" stroke="#fff" stroke-width="24"/><polygon points="%s" fill="%s" stroke="#fff" stroke-width="12" stroke-linejoin="round"/><path d="%s" fill="none" stroke="%s" stroke-width="13"/><polygon points="%s" fill="%s"/>' % (d, p, f, d, f, p, f)


def _anfang(bild, name, schrift):
    return '<svg class="wg" viewBox="0 0 1600 1100" role="img" aria-label="%s" font-family="Andika, sans-serif" font-size="%d"><image href="%s" width="1600" height="1100"/>' % (name, schrift, bild)


def schnitt(sw=False, bild="../../bilder/wald-schnitt.webp", namen=False, schrift=40):
    """Schnitt durch den Wald mit Höhenachse und vier Klammern 1 bis 4 (oder Namen). Druck: sw=True und bild=druckbilder/wald-schnitt.jpg"""
    s = [_anfang(bild, "Schnitt durch einen Regenwald. Zwei Baumriesen ragen über das geschlossene Kronendach. Darunter wachsen kleine Bäume, Palmen und Sträucher. Flache Wurzeln liegen im Boden. Eine Person ist zum Vergleich eingezeichnet.", schrift)]
    s.append('<rect x="0" y="100" width="112" height="880" fill="#fff" fill-opacity=".88"/><path d="M112 100V960" stroke="#111" stroke-width="4"/>')
    for m in range(0, 61, 10):
        y = 960 - m * 13.2
        s.append('<path d="M96 %.0fH112" stroke="#111" stroke-width="4"/><text x="90" y="%.0f" text-anchor="end" fill="#111">%d%s</text>' % (y, y + 13, m, " m" if m == 60 else ""))
    for i, (o, u) in enumerate(BAND):
        s.append('<path d="M1520 %dH1548V%dH1520" fill="none" stroke="#fff" stroke-width="13"/><path d="M1520 %dH1548V%dH1520" fill="none" stroke="#111" stroke-width="6"/>' % (o, u, o, u))
        s.append(_schild(1290, (o + u) // 2 - 30, 250, STOCKWERKE[i][0], schrift) if namen else _nummer(i + 1, 1548, (o + u) // 2, sw))
    s.append('<path d="M612 876V930" stroke="#fff" stroke-width="9"/><path d="M612 876V930" stroke="#111" stroke-width="4"/>' + _schild(512, 818, 200, "Mensch", schrift))
    return "".join(s) + "</svg>"


def kreislauf(sw=False, bild="../../bilder/wald-schnitt.webp"):
    """Weg des Wassers in fünf Schritten. Jede Gruppe trägt die Klasse kr und lässt sich einzeln zeigen"""
    grau, rand = ("#eee", "#111") if sw else ("#f4f7f9", "#7d95a5")
    wolke = '<path d="M560 170a62 62 0 0 1 16-122 96 96 0 0 1 170-22 84 84 0 0 1 138 22 66 66 0 0 1 24 122z" fill="%s" stroke="%s" stroke-width="5"/>' % (grau, rand)
    tropfen = "".join('<path d="M%d %dl-9 34" stroke="%s" stroke-width="7" stroke-linecap="round"/>' % (x, y, "#111" if sw else "#1f6fa8") for x, y in ((620, 200), (672, 236), (724, 200), (776, 240), (828, 200), (646, 292), (700, 320), (752, 294), (806, 322)))
    gruppen = (
        '<g transform="translate(0 40)">' + wolke + tropfen + '</g>' + _nummer(1, 890, 290, sw),
        _pfeil("M770 440C700 560 800 640 740 740S750 850 740 880", 740, 880, 0, 1, sw) + _nummer(2, 660, 640, sw),
        _pfeil("M960 1040C1020 1048 1070 1040 1110 1012", 1110, 1012, .8, -.6, sw) + _nummer(3, 900, 1040, sw),
        _pfeil("M1182 900V430", 1182, 430, 0, -1, sw) + _pfeil("M1090 215V130", 1090, 130, 0, -1, sw) + _pfeil("M1270 215V130", 1270, 130, 0, -1, sw) + _nummer(4, 1262, 640, sw),
        _pfeil("M1180 90C1120 40 1040 50 960 84", 960, 84, -.9, .4, sw) + _nummer(5, 1250, 60, sw),
    )
    return _anfang(bild, "Schnitt durch den Regenwald mit fünf Pfeilen: Regen fällt, Wasser tropft zum Boden, Wurzeln nehmen es auf, Blätter geben Wasserdampf ab, Wolken entstehen.", 40) + "".join('<g class="kr">%s</g>' % g for g in gruppen) + "</svg>"
