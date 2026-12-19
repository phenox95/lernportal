#!/usr/bin/env python3
"""Rechnet die erfundene Insel für die Geografie-Seite (Entwurf 5).

Die Höhen sind eine Formel (zwei Berge, eine Küstenebene, leichte Unebenheiten),
kein echtes Gelände. Matplotlib wird nur beim Bauen gebraucht (pip install matplotlib),
die fertige Seite enthält reines SVG.
"""
import math

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

B, H = 300, 200          # Karte: 300 x 200 Einheiten, 1 Einheit = 10 m
SPALTEN = np.arange(0, B + 1, 2.0)
ZEILEN = np.arange(0, H + 1, 2.0)
X, Y = np.meshgrid(SPALTEN, ZEILEN)


def gelaende(x, y):
    ebene = 24 * np.exp(-(((x - 152) ** 2) / (2 * 58 ** 2) + ((y - 98) ** 2) / (2 * 34 ** 2)))
    berg1 = 150 * np.exp(-(((x - 125) ** 2) / (2 * 26 ** 2) + ((y - 88) ** 2) / (2 * 21 ** 2)))
    berg2 = 105 * np.exp(-(((x - 208) ** 2) / (2 * 19 ** 2) + ((y - 112) ** 2) / (2 * 25 ** 2)))
    rauh = 1.8 * np.sin(x / 11.0 + y / 15.0) + 1.2 * np.sin(x / 6.5 - y / 8.0) + 0.6 * np.sin(x / 3.7 + y / 4.3)
    return ebene + berg1 + berg2 + rauh - 4.0


Z = gelaende(X, Y)
Zy = H - 0  # y läuft in der Karte nach unten
STUFEN = [0, 10, 20, 40, 80, 120, 160, 200]      # Farbstufen (m)
LINIEN = list(range(10, 190, 10))                # Höhenlinien alle 10 m
PEGEL = [0, 1, 2, 5, 10, 20]                     # Meeresspiegel-Szenarien (m)


def pfad_d(pfad, mindestflaeche=0.0):
    """matplotlib-Pfad als SVG-Pfaddaten, y gespiegelt (Karte oben = Norden)."""
    d = []
    for poly in pfad.to_polygons(closed_only=False):
        if len(poly) < 4:
            continue
        if mindestflaeche:
            x, y = poly[:, 0], poly[:, 1]
            flaeche = 0.5 * abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1)))
            if flaeche < mindestflaeche:
                continue
        pts = " L".join("%.1f %.1f" % (px, H - py) for px, py in poly)
        d.append("M" + pts + "Z")
    return "".join(d)


def flaechen(levels):
    cs = plt.contourf(X, Y, Z, levels=levels)
    return cs


def schicht(untere, obere):
    cs = plt.contourf(X, Y, Z, levels=[untere, obere])
    d = "".join(pfad_d(p, 12.0) for p in cs.get_paths())
    plt.clf()
    return d


def linien(h):
    cs = plt.contour(X, Y, Z, levels=[h])
    d = "".join(pfad_d(p, 0) .replace("Z", "") for p in cs.get_paths())
    plt.clf()
    return d


def hoehe(x, y):
    return float(gelaende(np.array(x), np.array(y)))


def land_anteil(s):
    land = (Z > 0).sum()
    return 100.0 * ((Z > 0) & (Z <= s)).sum() / land


def suche_ort(x0, y0, ziel, radius=60):
    """Rasterpunkt nahe (x0, y0) mit einer Höhe nahe ziel."""
    best = None
    for yy in range(max(0, int(y0 - radius)), min(H, int(y0 + radius)), 2):
        for xx in range(max(0, int(x0 - radius)), min(B, int(x0 + radius)), 2):
            h = hoehe(xx, yy)
            if h <= 0:
                continue
            d = abs(h - ziel) + 0.05 * math.hypot(xx - x0, yy - y0)
            if best is None or d < best[0]:
                best = (d, xx, yy, h)
    return best[1], best[2], round(best[3], 1)


def bauen():
    plt.figure()
    d = {}
    d["baender"] = []
    for i in range(len(STUFEN)):
        unten = STUFEN[i]
        oben = STUFEN[i + 1] if i + 1 < len(STUFEN) else 400
        d["baender"].append(schicht(unten, oben))
    d["linien"] = [(h, linien(h)) for h in LINIEN]
    d["kueste"] = linien(0.0001)
    d["flut"] = [(s, schicht(0, s), round(land_anteil(s), 1)) for s in PEGEL if s > 0]
    # Profil entlang y = 88 (West nach Ost), 4-fach überhöht gezeichnet (1 Einheit = 10 m)
    profil = [(x, max(0.0, hoehe(x, 88))) for x in range(0, B + 1, 2)]
    d["profil"] = profil
    plt.close()
    return d


def farbe(hexstr):
    hexstr = hexstr.lstrip("#")
    return np.array([int(hexstr[i:i + 2], 16) for i in (0, 2, 4)], dtype=float) / 255.0


RAMPE = [(0, "#A9C98A"), (10, "#B9D391"), (25, "#CBD98F"), (50, "#DCD596"), (80, "#D2BE86"),
         (110, "#BFA074"), (140, "#B3A29A"), (170, "#DCD8DC")]


def relief(pfad, css=None):
    """Schummerungsbild der Insel (900 x 600 px). Stufenloser Höhenverlauf nach Imhof und Patterson:
    grüne Tiefebene, gelb, Khaki, Braun, graues Violett. Sanfte Schummerung, Dunst über dem Tiefland,
    Meer von hellem Türkis an der Küste zu tiefem Blau."""
    from matplotlib.colors import LightSource
    from PIL import Image
    px = 3
    xs = np.arange(0, B * px) / px
    ys = np.arange(0, H * px) / px
    XX, YY = np.meshgrid(xs, ys)
    Zf = gelaende(XX, YY)
    land = Zf > 0
    hs = [p[0] for p in RAMPE]
    cs = np.array([farbe(p[1]) for p in RAMPE])
    rgb = np.stack([np.interp(np.clip(Zf, 0, 170), hs, cs[:, k]) for k in range(3)], axis=-1)
    # Dunst: Tiefland leicht bläulich-hell
    dunst = np.clip(1 - Zf / 40.0, 0, 1)[..., None] * 0.14
    rgb = rgb * (1 - dunst) + farbe("#DCEBEF") * dunst
    # Meer: Entfernung zur Küste über weichgezeichnete Landmaske
    m = land.astype(float)
    k = np.ones(31) / 31.0
    for _ in range(4):
        m = np.apply_along_axis(lambda r: np.convolve(r, k, mode="same"), 1, m)
        m = np.apply_along_axis(lambda r: np.convolve(r, k, mode="same"), 0, m)
    t = np.clip(m * 2.4, 0, 1)[..., None]
    flach, mittel, tief = farbe("#C4E3E6"), farbe("#8DB7D2"), farbe("#6F9DC0")
    meer = np.where(t > 0.5, mittel * ((t - 0.5) * 2) + flach * (1 - (t - 0.5) * 2), tief * (1 - t * 2) + mittel * (t * 2))
    # t groß = nah an Land: dort hell, weit weg: tief
    nah = np.clip(m * 3.0, 0, 1)[..., None]
    meer = tief * (1 - nah) + flach * nah
    rgb[~land] = meer[~land]
    # leichter heller Saum an der Küste
    saum = (~land) & (m > 0.40)
    rgb[saum] = rgb[saum] * 0.8 + farbe("#F0F8F8") * 0.2
    # Schummerung: Flächen bleiben rein, Schattenhänge kühl, Lichthänge warm
    ls = LightSource(azdeg=315, altdeg=38)
    hang = ls.hillshade(np.where(land, Zf, 0.0), vert_exag=1.5, dx=1.0 / px, dy=1.0 / px)
    d = (hang - np.sin(np.radians(38)))[..., None]
    schatten = np.clip(-d, 0, 1)
    licht = np.clip(d, 0, 1)
    rgb2 = rgb * (1 - 0.9 * schatten) * (1 + 0.0 * schatten)
    rgb2 = rgb2 + schatten * 0.10 * np.array([0.0, 0.05, 0.2])
    rgb2 = rgb2 + licht * 0.35 * np.array([1.0, 0.92, 0.75])
    rgb[land] = np.clip(rgb2, 0, 1)[land]
    Image.fromarray(np.flipud((rgb * 255).astype("uint8"))).save(pfad, "WEBP", quality=84, method=6)
