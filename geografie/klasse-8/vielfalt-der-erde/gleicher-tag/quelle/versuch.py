"""Zeichnungen zum Versuch „Lampe und Karopapier“ für Folien und Druck: Papprolle, Handylampe, Lichtfleck auf Karopapier."""
import math

ROLLE = 8  # Durchmesser der Papprolle in Kästchen (4 cm)


def fleck(winkel):
    """Länge des Lichtflecks in Kästchen, gerechnet mit parallelem Licht"""
    return ROLLE / math.sin(math.radians(winkel))


def aufbau(winkel, sw=False, k=11, breite=360, name="", hoch=330, id_="", verdeckt=False):
    """Oben die Seitenansicht mit Rolle und Handy, unten der Lichtfleck von oben. k: Pixel je Kästchen. id_: Kennung, damit der Regler die Teile bewegen kann.
    verdeckt: ohne Licht und Lichtfleck, damit die Zeichnung das Ergebnis nicht verrät"""
    h, d = math.radians(winkel), ROLLE * k
    n, u, lang, y0 = (math.sin(h), -math.cos(h)), (-math.cos(h), -math.sin(h)), 9.5 * k, hoch - 125
    x0 = breite / 2 - (d / math.sin(h)) / 2 + (0 if winkel > 60 else 14)
    if verdeckt:
        x0 = breite * (.4 if winkel > 60 else .56 if winkel > 30 else .62)
    p = lambda a, b: (x0 + a * n[0] + b * u[0], y0 + a * n[1] + b * u[1])
    pk = lambda *q: " ".join("%.1f,%.1f" % x for x in q)
    L = d / math.sin(h)
    licht, pappe, handy, tinte, gitter, rand = ("#fff", "#ddd", "#555", "#111", "#aaa", "#111") if sw else ("#ffd54a", "#b98a5a", "#26343d", "#1d2e28", "#9fb7c4", "#6d4c2c")
    i = lambda t: ' id="%s-%s"' % (id_, t) if id_ else ""
    s = ['<svg class="vs-bild" viewBox="0 0 %d %d" role="img" aria-label="%s" font-family="Andika, sans-serif" font-size="17">' % (breite, hoch, name or "Versuch: Die Lampe leuchtet durch eine Papprolle auf Karopapier, Winkel %d Grad" % winkel)]
    if not verdeckt:
        s.append('<polygon%s points="%s" fill="%s" fill-opacity=".75"%s/>' % (i("strahl"), pk(p(0, 0), p(d, 0), (x0 + L, y0)), licht, ' stroke="#111" stroke-width="1" stroke-dasharray="4 3"' if sw else ""))
    s.append('<polygon%s points="%s" fill="%s" stroke="%s" stroke-width="2"/>' % (i("rolle"), pk(p(0, 0), p(d, 0), p(d, lang), p(0, lang)), pappe, rand))
    s.append('<polygon%s points="%s" fill="%s" stroke="#111" stroke-width="1.5"/>' % (i("handy"), pk(p(-d * .3, lang), p(d * 1.45, lang), p(d * 1.45, lang + 13), p(-d * .3, lang + 13)), handy))
    s.append('<path d="M6 %d H%d" stroke="%s" stroke-width="4"/>' % (y0 + 2, breite - 6, tinte))
    # Karopapier von oben
    o, zeilen = y0 + 16, 9
    s.append('<rect x="6" y="%.1f" width="%.1f" height="%.1f" fill="#fff"/>' % (o, breite - 12, zeilen * k))
    if not verdeckt:
        s.append('<ellipse%s cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" stroke="%s" stroke-width="2.5"/>' % (i("fleck"), x0 + L / 2, o + zeilen * k / 2, L / 2, d / 2, "#ccc" if sw else licht, tinte))
    g = "".join("M%.1f %.1fv%.1f" % (x0 + j * k, o, zeilen * k) for j in range(-60, 60) if 6 <= x0 + j * k <= breite - 6) + "".join("M6 %.1fh%.1f" % (o + j * k, breite - 12) for j in range(zeilen + 1))
    s.append('<path%s d="%s" stroke="%s" stroke-width="1" fill="none"/>' % (i("gitter"), g, gitter))
    if verdeckt:
        s.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="56" font-weight="700" fill="%s" stroke="#fff" stroke-width="10" paint-order="stroke">?</text>' % (breite / 2, o + zeilen * k / 2 + 20, tinte))
    return "".join(s) + "</svg>"
