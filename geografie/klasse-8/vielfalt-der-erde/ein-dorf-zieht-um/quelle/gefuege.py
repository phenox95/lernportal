"""Wirkungsgefüge Newtok für Folien und Druck: 8 Karten, 9 Pfeile, zu jedem Pfeil ein Satz."""
import math

B, H = 226, 84  # Größe einer Karte
FARBE = {"Klima": "#cf5b3a", "Boden": "#8a5a2b", "Wasser": "#2f6f9f", "Relief": "#6b6f3a", "Mensch": "#5a3f78"}
# Geofaktor, Text (zwei Zeilen möglich), Platz links oben
KARTEN = (("Klima", ("Es wird wärmer",), 387, 6), ("Boden", ("Der Permafrost taut",), 90, 112), ("Boden", ("Der Boden", "wird weich"), 90, 232),
          ("Wasser", ("Es gibt weniger", "Meereis"), 684, 112), ("Wasser", ("Hohe Wellen", "treffen das Ufer"), 684, 232), ("Relief", ("Das Ufer bricht ab",), 387, 300),
          ("Mensch", ("Häuser sinken ein",), 90, 416), ("Mensch", ("Das Dorf zieht um",), 387, 416))
PFEILE = ((0, 1, "Weil es wärmer wird, taut der Permafrost."), (1, 2, "Weil der Permafrost taut, wird der Boden weich."), (2, 6, "Weil der Boden weich ist, sinken Häuser ein."),
          (0, 3, "Weil es wärmer wird, gibt es weniger Meereis."), (3, 4, "Weil das Meereis fehlt, treffen hohe Wellen das Ufer."), (2, 5, "Weil der Boden weich ist, hält das Ufer nicht."),
          (4, 5, "Weil hohe Wellen das Ufer treffen, bricht es ab."), (5, 7, "Weil das Ufer abbricht, verliert das Dorf Land. Es zieht um."), (6, 7, "Weil Häuser einsinken, zieht das Dorf um."))


def rand(a, b):
    """Punkt am Kartenrand von a in Richtung b"""
    ax, ay, bx, by = KARTEN[a][2] + B / 2, KARTEN[a][3] + H / 2, KARTEN[b][2] + B / 2, KARTEN[b][3] + H / 2
    dx, dy = bx - ax, by - ay
    f = min((B / 2 + 6) / abs(dx) if dx else 9e9, (H / 2 + 6) / abs(dy) if dy else 9e9)
    return ax + dx * f, ay + dy * f


def gefuege(sw=False, pfeile=range(len(PFEILE)), text=True, name="Wirkungsgefüge zu Newtok", cls=""):
    """SVG. sw: für den Druck. pfeile: Nummern der gezeichneten Pfeile. text=False: Karten nur mit Geofaktor"""
    s = ['<svg class="wg %s" viewBox="0 0 1000 506" role="img" aria-label="%s" font-family="Andika, sans-serif">' % (cls, name)]
    for n in pfeile:
        a, b, satz = PFEILE[n]
        (x, y), (u, v) = rand(a, b), rand(b, a)
        if (a, b) == (0, 1):
            x, y, u, v = 382, 48, 252, 106
        if (a, b) == (0, 3):
            x, y, u, v = 618, 48, 748, 106
        w = math.atan2(v - y, u - x)
        p = lambda r, d: "%.1f,%.1f" % (u + r * math.cos(w + d), v + r * math.sin(w + d))
        f = "#111" if sw else "#1d2e28"
        s.append('<g class="wg-pfeil" data-n="%d"><path d="M%.1f %.1fL%.1f %.1f" stroke="%s" stroke-width="6"/><polygon points="%.1f,%.1f %s %s" fill="%s"/></g>' % (n, x, y, u - 14 * math.cos(w), v - 14 * math.sin(w), f, u, v, p(-24, .5), p(-24, -.5), f))
    for g, t, x, y in KARTEN:
        s.append('<g><rect x="%d" y="%d" width="%d" height="%d" fill="#fff" stroke="%s" stroke-width="3"/><text x="%d" y="%d" font-size="17" font-weight="700" fill="%s">%s</text>' % (x, y, B, H, "#111" if sw else FARBE[g], x + 12, y + 21, "#111" if sw else FARBE[g], g))
        if text:
            for i, z in enumerate(t):
                s.append('<text x="%d" y="%d" font-size="22" fill="#111">%s</text>' % (x + 12, y + (55 if len(t) == 1 else 46 + 26 * i), z))
        s.append("</g>")
    return "".join(s) + "</svg>"
