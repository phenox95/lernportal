"""Wirkungsgefüge zur Rodung für Folien und Druck: 8 Karten, 9 Pfeile, zu jedem Pfeil ein Satz. Dazu die Flächenbilder zur Weide in Rondônia."""
import math

B, H = 250, 100  # Größe einer Karte
FARBE = {"Klima": "#cf5b3a", "Boden": "#8a5a2b", "Wasser": "#2f6f9f", "Pflanzen": "#3f7a45", "Tiere": "#6b6f3a", "Mensch": "#5a3f78"}
# Geofaktor, Text (zwei Zeilen möglich), Platz links oben
KARTEN = (("Mensch", ("Eine Straße", "entsteht"), 90, 4), ("Mensch", ("Rinder brauchen", "Weiden"), 660, 4), ("Mensch", ("Menschen", "roden Wald"), 375, 132),
          ("Boden", ("Regen wäscht", "den Boden aus"), 4, 268), ("Pflanzen", ("Das Gras", "wächst schlecht"), 4, 444), ("Wasser", ("Weniger Wasser", "verdunstet"), 746, 268),
          ("Klima", ("Es regnet", "weniger"), 746, 444), ("Tiere", ("Tiere verlieren", "ihren Lebensraum"), 432, 306))
LEER = 6  # diese Karte finden die SuS selbst
KREIS = (2, 3, 4)  # Pfeile, die zusammen einen Kreis bilden
# von, nach, Satz, Anfang und Ende des Pfeils
PFEILE = ((0, 2, "Weil eine Straße entsteht, kommen Menschen in den Wald und roden.", 300, 108, 415, 128), (1, 2, "Weil Rinder Weiden brauchen, roden Menschen Wald.", 710, 108, 590, 128),
          (2, 3, "Weil der Wald fehlt, wäscht der Regen den Boden aus.", 370, 190, 200, 262), (3, 4, "Weil der Boden ausgewaschen ist, wächst das Gras schlecht.", 129, 372, 129, 438),
          (4, 2, "Weil das Gras schlecht wächst, roden Menschen neuen Wald.", 260, 452, 412, 238), (2, 5, "Weil der Wald fehlt, verdunstet weniger Wasser.", 630, 190, 800, 262),
          (5, 6, "Weil weniger Wasser verdunstet, regnet es weniger.", 871, 372, 871, 438), (6, 4, "Weil es weniger regnet, wächst das Gras noch schlechter.", 740, 494, 260, 494),
          (2, 7, "Weil der Wald fehlt, verlieren Tiere ihren Lebensraum.", 557, 236, 557, 300))


def gefuege(sw=False, pfeile=range(len(PFEILE)), leer=False, name="Wirkungsgefüge zur Rodung"):
    """SVG. sw: für den Druck. pfeile: Nummern der gezeichneten Pfeile. leer: eine Karte ohne Text"""
    s = ['<svg class="wg" viewBox="0 0 1000 548" role="img" aria-label="%s" font-family="Andika, sans-serif">' % name]
    f = "#111" if sw else "#1d2e28"
    for n in pfeile:
        x, y, u, v = PFEILE[n][3:]
        w = math.atan2(v - y, u - x)
        p = lambda r, d: "%.1f,%.1f" % (u + r * math.cos(w + d), v + r * math.sin(w + d))
        d = "M%.1f %.1fL%.1f %.1f" % (x, y, u - 14 * math.cos(w), v - 14 * math.sin(w))
        s.append('<g class="wg-pfeil" data-n="%d"><path class="wg-griff" d="%s" stroke="#fff" stroke-opacity="0" stroke-width="44"/><path d="%s" stroke="%s" stroke-width="6"/><polygon points="%.1f,%.1f %s %s" fill="%s"/></g>' % (n, d, d, f, u, v, p(-24, .5), p(-24, -.5), f))
    for i, (g, t, x, y) in enumerate(KARTEN):
        c = "#111" if sw else FARBE[g]
        s.append('<g><rect x="%d" y="%d" width="%d" height="%d" fill="#fff" stroke="%s" stroke-width="3"/><text x="%d" y="%d" font-size="19" font-weight="700" fill="%s">%s</text>' % (x, y, B, H, c, x + 12, y + 23, c, g))
        if not (leer and i == LEER):
            for k, z in enumerate(t):
                s.append('<text x="%d" y="%d" font-size="27" fill="#111">%s</text>' % (x + 12, y + (64 if len(t) == 1 else 54 + 31 * k), z))
        s.append("</g>")
    return "".join(s) + "</svg>"


def hundert(anteil, sw=False, name=""):
    """100 Kästchen, davon sind so viele gefüllt wie der Anteil in Prozent"""
    voll, rest = ("#333", "#fff") if sw else ("#c98a3a", "#3f7a45")
    return '<svg class="wg" viewBox="0 0 204 204" role="img" aria-label="%s">' % name + "".join('<rect x="%d" y="%d" width="18" height="18" fill="%s" stroke="%s" stroke-width="1"/>' % (3 + i % 10 * 20, 3 + (9 - i // 10) * 20, voll if i < anteil else rest, "#111" if sw else "#14302a") for i in range(100)) + "</svg>"
