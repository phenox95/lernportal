"""Bilder der Stunde „12.000 Löcher“: Schnitt durch ein Feld im Sahel, Versuchsaufbau mit Ton, Erntewerte als Balken.
Schnittbilder sind vereinfacht: Gruben sind 20 bis 40 cm breit und 10 bis 20 cm tief, die Hirse ist zu klein gezeichnet."""

# Name: (Beschreibung, Überschrift, Schilder (x, y, Text, Breite, Zielpunkt))
BILDER = {
    "ohne": ("Schnitt durch ein Feld ohne Gruben. Es regnet stark. Das Wasser fließt auf der harten Kruste ab. Darunter bleibt der Boden trocken.", "Regen ohne Gruben", ((20, 430, "harte Kruste", 220, 130, 352), (560, 470, "trockener Boden", 270, None, None))),
    "grube": ("Schnitt durch ein Feld mit 3 Gruben. In den Gruben liegt Mist. Darunter sind Gänge von Termiten.", "Trockenzeit: graben", ((20, 540, "Mist", 110, 180, 390), (560, 540, "Gänge von Termiten", 320, 800, 470))),
    "regen": ("Schnitt durch ein Feld mit 3 Gruben im Regen. Wasser steht in den Gruben und sickert tief in den Boden.", "Regen mit Gruben", ((20, 570, "Wasser", 150, 190, 365), (560, 570, "feuchter Boden", 250, 770, 480))),
    "ernte": ("Schnitt durch ein Feld mit 3 Gruben. In jeder Grube wächst hohe Hirse. Die Wurzeln reichen tief in den feuchten Boden.", "Ernte", ((330, 560, "Wurzeln", 160, 200, 500), (560, 560, "Hirse", 120, 800, 230))),
}
# Jahr, Regen in mm, Ernte ohne Gruben, Ernte mit Gruben in kg je Hektar (Somyaga, Burkina Faso)
ERNTE = ((2016, 718, 128, 1384), (2017, 625, 54, 1046), (2018, 889, 262, 1489))


def _schild(x, y, t, w, zx=None, zy=None):
    s = '<path d="M%d %dL%d %d" stroke="#fff" stroke-width="9"/><path d="M%d %dL%d %d" stroke="#111" stroke-width="4"/>' % ((x + w / 2, y + 24, zx, zy) * 2) if zx else ""
    return s + '<rect x="%d" y="%d" width="%d" height="48" rx="5" fill="#fff" stroke="#111" stroke-width="3"/><text x="%d" y="%d" text-anchor="middle" font-weight="700" fill="#111">%s</text>' % (x, y, w, x + w / 2, y + 35, t)


def _bild(alt, datei):
    return '<svg class="bo" viewBox="0 0 1000 640" role="img" aria-label="%s" font-family="Andika, sans-serif" font-size="32"><image href="%s" width="1000" height="640"/>' % (alt, datei)


def feld(name, ordner="../../bilder/", endung="webp", schilder=True):
    """Schnittbild ohne, grube, regen oder ernte. Druck: ordner=druckbilder/, endung=jpg"""
    alt, titel, sch = BILDER[name]
    return _bild(alt, "%ssahel-%s.%s" % (ordner, name, endung)) + _schild(20, 20, titel, 60 + 17 * len(titel)) + ("".join(_schild(*s) for s in sch) if schilder else "") + "</svg>"


def versuch(art="gruben", ordner="../../bilder/", endung="webp"):
    """Aufbau: Platte aus Ton, hinten höher, vorn eine Schale. Das Ergebnis bleibt offen"""
    s = _bild("Eine Platte aus Ton%s liegt schräg auf einem Brett. Aus einer Flasche fällt Regen darauf. Davor steht eine leere Schale." % (" mit 10 Gruben" if art == "gruben" else ", glatt gestrichen,"), "%sversuch-%s.%s" % (ordner, art, endung))
    return s + _schild(20, 20, "Flasche mit Löchern", 340, 400, 130) + _schild(690, 60, "Rand aus Ton", 230, 705, 170) + _schild(20, 300, "Ton", 90, 240, 320) + _schild(430, 530, "Schale", 140) + "</svg>"


def ernte(sw=False, w=620, hoch=300):
    """Balken: Hirse-Ernte ohne und mit Gruben, 3 Jahre"""
    hell, voll = ("#fff", "#777") if sw else ("#e0c48a", "#2f7d4f")
    u, h = 60 + hoch, 130 + hoch
    y = lambda v: u - v / 1600 * hoch
    s = ['<svg class="bo" viewBox="0 0 %d %d" role="img" aria-label="Ernte in Kilogramm je Hektar: 2016 ohne Gruben 128, mit 1.384. 2017 ohne 54, mit 1.046. 2018 ohne 262, mit 1.489." font-family="Andika, sans-serif" font-size="20" fill="#111"><rect width="%d" height="%d" fill="%s"/>' % (w, h, w, h, "#fff" if sw else "#fbf8f0")]
    for v in range(0, 1501, 500):
        s.append('<path d="M70 %.1fH%d" stroke="#bbb"/><text x="62" y="%.1f" text-anchor="end">%s</text>' % (y(v), w - 8, y(v) + 7, "{:,}".format(v).replace(",", ".")))
    s.append('<text x="8" y="26" font-weight="700">kg Körner</text>')
    for i, (f, t, b) in enumerate(((hell, "ohne Gruben", 215), (voll, "mit Gruben und Mist", 385))):
        s.append('<rect x="%d" y="10" width="20" height="20" fill="%s" stroke="#111" stroke-width="1.5"/><text x="%d" y="27">%s</text>' % (b - 30, f, b - 3, t))
    for i, (j, r, a, m) in enumerate(ERNTE):
        x = 92 + i * 178
        for k, (v, f) in enumerate(((a, hell), (m, voll))):
            s.append('<rect x="%d" y="%.1f" width="64" height="%.1f" fill="%s" stroke="#111" stroke-width="1.5"/><text x="%d" y="%.1f" text-anchor="middle" font-weight="700">%s</text>' % (x + k * 72, y(v), u - y(v), f, x + 32 + k * 72, y(v) - 7, "{:,}".format(v).replace(",", ".")))
        s.append('<text x="%d" y="%d" text-anchor="middle" font-weight="700">%d</text><text x="%d" y="%d" text-anchor="middle">%d mm Regen</text>' % (x + 68, u + 25, j, x + 68, u + 51, r))
    return "".join(s) + '<path d="M70 %dH%d" stroke="#111" stroke-width="2.5"/></svg>' % (u, w - 8)
