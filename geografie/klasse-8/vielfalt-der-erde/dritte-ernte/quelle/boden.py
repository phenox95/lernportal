"""Bilder der Stunde „Dritte Ernte: null“: Schnitt durch Wald und Feld mit Nährstoffen als Punkten, Versuchsaufbau mit Beschriftung.
Punkte sind ein Modell: Sie zeigen, wo viele und wo wenige Nährstoffe sind, keine Messwerte."""
import random

# Name: (Beschreibung, Punkte in Pflanzen, oben im Boden, tief im Boden, Regenpfeile)
BILDER = {
    "wald": ("Schnitt durch den Wald. Fast alle Punkte für Nährstoffe liegen in den Bäumen, einige in der dunklen Humusschicht, kaum einer im roten Boden.", 62, 14, 2, False),
    "feld1": ("Feld bei der 1. Ernte. Der Mais ist hoch und grün. Auf dem Boden liegt helle Asche mit vielen Nährstoffen.", 14, 34, 6, True),
    "feld2": ("Feld bei der 2. Ernte. Der Mais ist klein und gelblich. Es liegt wenig Asche auf dem Boden. Nährstoffe sind tief im Boden.", 6, 11, 13, True),
    "feld3": ("Feld bei der 3. Ernte. Nur ein paar vertrocknete Pflanzen stehen da. Es gibt fast keine Nährstoffe mehr.", 0, 2, 4, True),
}


def _punkt(x, y, sw):
    return '<circle cx="%d" cy="%d" r="9" fill="%s" stroke="%s" stroke-width="3"/>' % (x, y, "#fff" if sw else "#ffd54a", "#111")


def _schild(x, y, t, w, zx=None, zy=None):
    s = '<path d="M%d %dL%d %d" stroke="#fff" stroke-width="9"/><path d="M%d %dL%d %d" stroke="#111" stroke-width="4"/>' % ((x + w / 2, y + 24, zx, zy) * 2) if zx else ""
    return s + '<rect x="%d" y="%d" width="%d" height="48" rx="5" fill="#fff" stroke="#111" stroke-width="3"/><text x="%d" y="%d" text-anchor="middle" font-weight="700" fill="#111">%s</text>' % (x, y, w, x + w / 2, y + 35, t)


def boden(name, sw=False, punkte=True, ordner="../../bilder/", endung="webp"):
    """Schnittbild wald, feld1, feld2 oder feld3. Druck: sw=True, ordner=druckbilder/, endung=jpg"""
    alt, pflanze, oben, tief, regen = BILDER[name]
    z = random.Random(4)
    s = ['<svg class="bo" viewBox="0 0 1000 760" role="img" aria-label="%s" font-family="Andika, sans-serif" font-size="32"><image href="%sboden-%s.%s" width="1000" height="760"/>' % (alt, ordner, name, endung)]
    if regen:
        s += ['<path d="M%d %dl-14 46" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % (x, 40 + 58 * (i % 3), "#111" if sw else "#1f6fa8") for i, x in enumerate(range(330, 990, 42))]
        s += ['<path d="M%d 590v92" stroke="#fff" stroke-width="18"/><path d="M%d 590v92" stroke="%s" stroke-width="9"/><path d="M%d 710l-19-32h38z" fill="%s" stroke="#fff" stroke-width="3"/>' % (x, x, "#111" if sw else "#0f64a0", x, "#111" if sw else "#0f64a0") for x in (300, 640, 960)]
    if punkte:
        orte = []
        if name == "wald":
            for i in range(pflanze):
                m, h = ((245, 175), (755, 185))[i % 2]
                orte.append((m + z.uniform(-185, 185), h + z.uniform(-85, 90)) if i % 5 else (m + z.uniform(-14, 14), z.uniform(300, 490)))
        else:
            maiskopf = {"feld1": 340, "feld2": 440}.get(name, 480)
            orte += [(150 + 62 * z.randrange(12) + z.uniform(-6, 6), z.uniform(maiskopf, 500)) for _ in range(pflanze)]
        orte += [(z.uniform(20, 980), z.uniform(526, 546)) for _ in range(oben)] + [(z.uniform(30, 970), z.uniform(600, 735)) for _ in range(tief)]
        s += [_punkt(x, y, sw) for x, y in orte]
    s.append(_schild(20, 610, "Humus" if name == "wald" else "Asche" if name != "feld3" else "kaum Asche", 130 if name != "feld3" else 210, 170, 538) + _schild(700, 640, "roter Boden", 220))
    s.append(_schild(20, 20, {"wald": "Wald", "feld1": "1. Ernte", "feld2": "2. Ernte", "feld3": "3. Ernte"}[name], 170))
    if punkte:
        s.append('<rect x="710" y="20" width="270" height="48" rx="5" fill="#fff" stroke="#111" stroke-width="3"/>' + _punkt(736, 44, sw) + '<text x="758" y="55" fill="#111">= Nährstoffe</text>')
    return "".join(s) + "</svg>"


def versuch(sw=False, ordner="../../bilder/", endung="webp"):
    """Versuchsaufbau: Sand und Blumenerde in Filtertüten, das Ergebnis bleibt offen"""
    s = '<svg class="bo" viewBox="0 0 1000 640" role="img" aria-label="Zwei Gläser mit Kaffeefiltern. Links ist Sand im Filter, rechts Blumenerde. Aus einem Messbecher fließt Wasser hinein. Die Farbe im Glas ist noch offen." font-family="Andika, sans-serif" font-size="32"><image href="%sversuch-tinte.%s" width="1000" height="640"/>' % (ordner, endung)
    s += _schild(20, 20, "A: Sand", 160) + _schild(500, 20, "B: Blumenerde", 240) + _schild(430, 130, "Wasser", 140, 395, 120) + _schild(420, 330, "Kaffeefilter", 200, 330, 290)
    return s + "".join('<text x="%d" y="552" text-anchor="middle" font-size="66" font-weight="700" fill="#111" stroke="#fff" stroke-width="12" paint-order="stroke">?</text>' % x for x in (260, 740)) + "</svg>"
