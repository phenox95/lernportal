"""Gemeinsame Bausteine der Reihe Migration (Geo 8, Teil Bevölkerung) für die Präsentationen im Garden-Stil.
Pyramiden: echte Daten der Vereinten Nationen (pyramiden.json, tools/pyramiden/daten.py). Fotos: ../bilder/, Nachweise bilder.json (tools/pyramiden/fotos.py).
Übungen: tools/praes_uebung.py und assets/garden/praes-ueben.js (data-pyramide, data-rechner)."""
import json
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 4, "tools"))
from praes_garden import Bilder, auftrag, bild, e, folie, kopfzeile, seite  # noqa: E402,F401
from praes_uebung import DICHT, VORLESEN, buch, daten, karte, knoepfe, kurz, schreib, ziel, zwei  # noqa: E402,F401

ORDNER = "geografie/klasse-8/migration/"
PHASE = "Geografie, Klasse 8, Migration"
FOTOS = Bilder("../../bilder", os.path.join(HIER, "bilder.json"))
IMPULSE = ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]
PYR = json.load(open(os.path.join(HIER, "pyramiden.json"), encoding="utf-8"))
UN = 'Daten: Vereinte Nationen, <a href="https://population.un.org/wpp/">World Population Prospects 2024</a>, CC BY 3.0 IGO, Stand Ende 2023, eigene Zeichnung'
LAENDER = {"nigeria": "Nigeria", "indien": "Indien", "china": "China", "deutschland": "Deutschland"}
FORM = {"nigeria": "sehr breite Basis, wird nach oben schnell schmaler", "indien": "Basis und Mitte fast gleich breit, schmale Spitze", "china": "schmale Basis, breite Mitte", "deutschland": "schmale Basis, breite Mitte, oben breit"}
ALTER = ["%d bis %d" % (a, a + 4) for a in range(0, 100, 5)] + ["ab 100"]

STIL = "<style>\n" + DICHT.replace("%", "%%") + """.mi-foto img { display: block; width: 100%%; height: auto; }
.ge-text + .pr-auftrag { margin-top: 14px; }
.mi-wort { white-space: nowrap; }
.mi-satz { margin: 14px 0 6px; font-size: 27px; line-height: 2.25; color: var(--color-ink); }
.mi-satz .ub-ziel { display: inline-block; min-width: 190px; height: 50px; margin: 0 4px; vertical-align: middle; line-height: 1.3; }
.mi-satz .ub-ziel .ub-karte { width: 100%%; min-height: 46px; padding: 2px 10px; text-align: center; font-weight: 700; }
html.lp-lesen-schmal .pr-folie .mi-satz .ub-ziel.ub-ziel { min-width: 130px !important; }
html.lp-lesen-schmal .pr-titelfolie h1 { font-size: 44px !important; }
.mi-felder { display: grid; grid-gap: 18px; }
.mi-felder h3 { display: -webkit-flex; display: flex; -webkit-align-items: center; align-items: center; margin: 0 0 6px; font-size: 26px; }
.mi-felder h3 svg { width: 84px; height: 54px; margin-left: 14px; }
.mi-felder .ub-ziel { display: block; padding: 8px; }
.mi-pyr .ub-vorrat { min-height: 176px; margin: 6px 0; }
.mi-pyr .ub-karte { width: 226px; padding: 4px 8px 6px; font-weight: 700; text-align: center; }
.mi-pyr .ub-karte svg { pointer-events: none; }
.mi-pyr .ub-ziel { min-height: 172px; }
.mi-pyr .ub-ziel .ub-karte { display: inline-block; width: 48%%; margin: 0 1%% 0 0; vertical-align: top; }
.mi-stimme { padding: 14px 20px; background: rgba(255, 255, 255, .09); }
.mi-stimme p { margin: 0; font-size: 30px; line-height: 1.3; color: var(--color-tinte-kopf); }
.mi-stimme b { display: block; margin-bottom: 4px; font-size: 21px; color: var(--color-sonne); }
.mi-stand { margin: 0; font: 700 30px/1.25 Andika, sans-serif; }
.mi-wahl { display: grid; grid-gap: 20px; margin: 14px 0; }
.mi-wahl > div { position: relative; background: var(--color-paper-2); }
.mi-wahl .ub-zahl { display: block; width: 100%%; min-height: 132px; padding: 10px 16px; text-align: center; font-size: 25px; font-weight: 700; }
.mi-wahl .ub-anz { display: block; min-height: 62px; font: 700 52px/62px Andika, sans-serif; color: var(--color-accent); }
.mi-wahl .ub-anz:empty::before { content: "0"; }
.mi-wahl .ub-minus { position: absolute; right: 2px; top: 2px; }
.mi-leg i { display: inline-block; width: 24px; height: 17px; margin: 0 8px 0 0; background: #2f6f9e; vertical-align: -2px; }
.mi-leg i + i, .mi-leg .f { margin-left: 18px; background: #c4702f; }
%s</style>
"""


def foto(name, alt):
    return '<div class="mi-foto">%s</div>' % FOTOS.img(name, alt)


def nachweis(*namen):
    """Bildnachweise für eine Folie, im Fluss unter den Bildern"""
    return '<p class="pr-nachweis ge-fest">%s</p>' % " · ".join(n if " " in n else FOTOS.nachweis(n) for n in namen)


def pyramide(stand, alt, w=560, h=400, bis=8, schritt=2, achse=True, jung=None):
    """Bevölkerungspyramide als SVG. stand: {"m": [21], "f": [21]} in Prozent. bis: Ende der Achse. achse=False: klein, nur die Form.
    jung=(von, bis): nur diese Altersgruppen kräftig, die anderen blass. Rückgabe: SVG, Mitte in Pixeln, Pixel je Prozent"""
    li, rand, ob, un = (74, 14, 34, 50) if achse else (6, 6, 4, 4)
    mitte, skala = (li + w - rand) / 2, (w - rand - li) / 2 / bis
    hh = (h - ob - un) / 21
    s = ['<svg class="ub-pyramide" viewBox="0 0 %d %d" role="img" aria-label="%s">' % (w, h, e(alt))]
    if achse:
        for v in range(-bis, bis + 1, schritt):
            x = mitte + v * skala
            s.append('<path class="py-gitter" d="M%.1f %dV%d"/><text x="%.1f" y="%d" text-anchor="middle">%d</text>' % (x, ob, h - un, x, h - un + 20, abs(v)))
        s.append('<text x="%d" y="22" style="font-weight:700">Männer</text><text x="%d" y="22" text-anchor="end" style="font-weight:700">Frauen</text><text x="4" y="22">Alter</text><text x="%.1f" y="%d" text-anchor="middle">Anteil an der Bevölkerung in %%</text>' % (li + 4, w - rand, mitte, h - 8))
    for i in range(21):
        y, b = h - un - (i + 1) * hh, ' class="blass"' if jung and not jung[0] <= i <= jung[1] else ""
        for g, v in (("m", stand["m"][i]), ("f", stand["f"][i])):
            s.append('<rect data-%s="%d"%s x="%.1f" y="%.1f" width="%.1f" height="%.1f"/>' % (g, i, b, mitte - v * skala if g == "m" else mitte, y, v * skala, hh - (1.6 if achse else .8)))
        if achse and i % 2 == 0:
            s.append('<text x="%d" y="%.1f" text-anchor="end">%s</text>' % (li - 8, y + hh / 2 + 6, "100+" if i == 20 else "%d–%d" % (i * 5, i * 5 + 4)))
    return "".join(s) + '<path d="M%.1f %dV%d" stroke="#1d2e28" stroke-width="2"/></svg>' % (mitte, ob, h - un), mitte, skala


def land(name, **k):
    return pyramide(PYR[name]["2023"], "Bevölkerungspyramide %s 2023: %s" % (LAENDER[name], FORM[name]), **k)[0]


def regler(reihen, alt, unter, w=640, h=430, bis=8, schritt=2, stufen=100, oben="", extra=""):
    """Pyramide, die der Regler von Stand zu Stand verändert. reihen: {Name: [{"j", "n", "m", "f"}]}"""
    svg, mitte, skala = pyramide(next(iter(reihen.values()))[0], alt, w, h, bis, schritt)
    return ('<div data-pyramide data-mitte="%.1f" data-skala="%.3f" data-reihen="%s">%s%s<input class="ub-regler" type="range" min="0" max="%d" value="0" aria-label="Regler: Pyramide verändern">%s%s</div>'
            % (mitte, skala, daten(reihen), oben, svg, stufen, unter, extra))


def zwei_laender(minuten, titel_, dazu, stil=""):
    """Impuls: Der Regler verwandelt Land 1 in Land 2. Die Namen der Länder stehen nicht da."""
    r = {"laender": [{"m": PYR[n]["2023"]["m"], "f": PYR[n]["2023"]["f"]} for n in ("nigeria", "deutschland")]}
    enden = '<p class="ub-enden"><span>Land 1</span><span>Land 2</span></p>'
    return folie("Impuls", kopfzeile("Impuls", minuten, "alle"), titel_, zwei(
        regler(r, "Bevölkerungspyramide. Regler links: sehr breite Basis, nach oben schnell schmaler. Regler rechts: schmale Basis, breite Mitte, oben breit", enden, h=440), dazu, "640px minmax(0,1fr)") +
        '<p class="pr-nachweis ge-fest">%s</p>' % UN, "pr-dunkel ge-dicht")


def merksatz(minuten, form, satz, woerter, titel_="Wir ergänzen den Merksatz", kopf="Sicherung, Merksatz", loesen=True):
    """satz: HTML mit {Wort} als Lücke. woerter: Karten in der Reihenfolge am Board."""
    n = [0]

    def ersetze(m):
        n[0] += 1
        return ziel(m.group(1), "Lücke %d" % n[0])
    return folie("Merksatz", kopfzeile(kopf, minuten, form), titel_, '<div data-ablegen>' + auftrag(1, "<b>Ergänze</b> den Merksatz. Zwei Wörter passen nicht.", "●●○ E") +
                 '<p class="mi-satz">%s</p>' % re.sub(r"\{(.+?)\}", ersetze, satz) + '<div class="ub-vorrat">' + "".join(karte(w) for w in woerter) + '</div>' + knoepfe(loesen) + '</div>', "ge-dicht")


def stimmen(namen):
    """Abstimmung am Board: antippen zählt"""
    return '<div data-zaehlen="zahl"><div class="mi-wahl" style="grid-template-columns:repeat(%d,minmax(0,1fr))">' % len(namen) + "".join(
        '<div><button type="button" class="ub-zahl"><span class="ub-anz"></span><span>%s</span></button><button type="button" class="ub-minus" title="Stimme zurück" aria-label="Stimme zurück">−</button></div>' % n for n in namen) + '</div></div>'


LEGENDE = '<p class="pr-tipp mi-leg"><i></i>Männer<i class="f"></i>Frauen</p>'


def silben(html):
    """Wortspeicher: getrennt geschriebene Wörter brechen nicht um"""
    return re.sub(r"(<b>Wortspeicher:</b> )(.*?)</p>", lambda m: m.group(1) + " · ".join('<span class="mi-wort">%s</span>' % w for w in m.group(2).split(" · ")) + "</p>", html)


def zeige(ordner, titel, beschreibung, folien, stil="", skript=""):
    folien = [silben(f) for f in folien]
    seite(ORDNER + ordner, titel, beschreibung, folien, "praes-g8-" + ordner, fach="geo", stil=STIL % stil, skript=skript, ueben=True)
