"""Übungen und dichte Folien für die Präsentationen im Garden-Stil. Gemeinsam für alle Reihen (Reihen-Datei: <reihe>/quelle/reihe.py).
Verhalten: assets/garden/praes-ueben.js, Aussehen: assets/garden/praes-ueben.css. Bilder und Folien: praes_garden.py"""
import json
import re

from praes_garden import auftrag, e, folie, kopfzeile

VORLESEN = '<p class="pr-tipp">Du arbeitest allein und leise. Du darfst dir die Aufgabe vorlesen lassen.</p>'
FRAGE = '<p class="pr-unsere">Unsere Frage für heute: <b data-leitfrage></b></p>'
# Stil für dichte Folien (Klasse ge-dicht). Bewusst je Seite eingebunden, damit jede Reihe ihn ergänzen kann.
DICHT = """.ge-dicht h2 { font-size: 44px; margin: 2px 0 16px; }
.ge-dicht .pr-auftrag { max-width: none; font-size: 22px; line-height: 1.32; margin-bottom: 10px; }
.ge-dicht .pr-nr { width: auto; min-width: 32px; padding-right: 8px; font-size: 26px; }
.ge-dicht .pr-niveau { margin-top: 1px; font-size: 17px; }
.ge-dicht .pr-hilfe { max-width: none; margin-top: 10px; padding: 10px 16px; font-size: 20px; line-height: 1.35; }
.ge-dicht .pr-tipp { font-size: 18px; margin-top: 8px; }
.ge-zwei { display: grid; grid-gap: 32px; -webkit-align-items: start; align-items: start; }
.ge-text { padding: 14px 20px; background: var(--color-paper-2); font-size: 20px; line-height: 1.38; }
.ge-text h3 { margin: 0 0 8px; font-size: 24px; }
.ge-text p { margin: 0 0 8px; }
.ge-text p:last-child { margin-bottom: 0; }
.ge-kette { margin: 0; font-size: 20px; }
.pr-nachweis.ge-fest { position: static; margin-top: 10px; }
.pr-folie sup { font-size: .65em; line-height: 0; }
.pr-dunkel .ge-text { background: rgba(255, 255, 255, .09); color: var(--color-tinte-ink); }
.pr-dunkel .ge-text b, .pr-dunkel .ge-text h3 { color: var(--color-tinte-kopf); }
"""

# Lückensatz mit Karten (merksatz)
SATZ = """.mi-wort { white-space: nowrap; }
.mi-satz { margin: 14px 0 6px; font-size: 27px; line-height: 2.25; color: var(--color-ink); }
.mi-satz .ub-ziel { display: inline-block; min-width: 190px; height: 50px; margin: 0 4px; vertical-align: middle; line-height: 1.3; }
.mi-satz .ub-ziel .ub-karte { width: 100%; min-height: 46px; padding: 2px 10px; text-align: center; font-weight: 700; }
html.lp-lesen-schmal .pr-folie .mi-satz .ub-ziel.ub-ziel { min-width: 130px !important; }
html.lp-lesen-schmal .pr-titelfolie h1 { font-size: 44px !important; }
"""


def zwei(links, rechts, spalten):
    return '<div class="ge-zwei" style="grid-template-columns:%s"><div>%s</div><div>%s</div></div>' % (spalten, links, rechts)


def knoepfe(loesen=False, neu=True):
    return ('<div class="ub-knoepfe"><button type="button" class="knopf voll ub-pruefen">Prüfen</button>' + ('<button type="button" class="knopf ub-neu">Neu</button>' if neu else "") +
            ('<button type="button" class="knopf ub-loesen">Lösung</button>' if loesen else "") + '<span class="ub-stand" role="status"></span></div>')


def karte(text, wert=None):
    return '<button type="button" class="ub-karte" data-w="%s">%s</button>' % (e(wert or text), text)


def ziel(ok, name, stil="", viele=False, vorn=""):
    return '<span class="ub-ziel" data-ok="%s" tabindex="0" role="button" aria-label="%s"%s%s>%s</span>' % (e(ok), e(name), " data-viele" if viele else "", ' style="%s"' % stil if stil else "", vorn)


def wahl(antworten):
    """antworten: (Text, richtig, Rückmeldung)"""
    return '<div data-wahlfrage><div class="ub-wahl">' + "".join('<button type="button"%s data-fb="%s">%s</button>' % (" data-richtig" if r else "", e(fb), t) for t, r, fb in antworten) + '</div><p class="ub-stand" role="status"></p></div>'


def aussagen(liste, loesen=True):
    """liste: (Satz, True/False, Begründung)"""
    return '<div data-jn>' + "".join('<div class="ub-aussage" data-a="%s"><p class="ub-satz">%s</p><p class="ub-jn"><button type="button" data-w="ja" aria-pressed="false">richtig</button><button type="button" data-w="nein" aria-pressed="false">falsch</button></p>%s</div>'
                                     % ("ja" if r else "nein", s, '<p class="ub-grund">%s</p>' % g if g else "") for s, r, g in liste) + knoepfe(loesen) + '</div>'


def schreib(name, platzhalter="", hoch=56):
    return '<div class="ub-schreib" contenteditable="true" role="textbox" aria-multiline="true" aria-label="%s" data-platzhalter="%s" style="min-height:%dpx"></div>' % (e(name), e(platzhalter), hoch)


def luecke(name, breit=200):
    return '<span class="ub-luecke" contenteditable="true" role="textbox" aria-label="%s" style="min-width:%dpx"></span>' % (e(name), breit)


def kurz(html, knopf="Abgleich"):
    return '<details class="pr-loesung ub-kurz"><summary>%s</summary><p>%s</p></details>' % (e(knopf), html)


def buch(knopf, img, quelle, dazu=""):
    """Abbildung aus dem Schulbuch als Knopf. Ein Tipp öffnet sie über der Folie. img: <img>-Tag, dazu: Auftrag unter dem Bild."""
    return ('<details class="ub-buch"><summary>%s</summary><div class="ub-buch-flaeche" role="dialog" aria-label="%s"><div class="ub-buch-kopf"><b>%s</b><button type="button" class="knopf ub-buch-zu">Schließen</button></div>'
            '<div class="ub-buch-bild">%s</div>%s<p class="ub-buch-quelle">%s</p></div></details>' % (e(knopf), e(knopf), e(knopf), img, dazu, quelle))


def daten(liste):
    """Liste oder Wörterbuch als Wert für ein data-Attribut"""
    return e(json.dumps(liste, ensure_ascii=False, separators=(",", ":")))


def reiter(felder, stil=""):
    """felder: (Name, HTML). Knöpfe oben schalten zwischen den Feldern um."""
    return '<div data-reiter%s><p class="ub-reiter" role="group">%s</p>%s</div>' % (
        ' style="%s"' % stil if stil else "", "".join('<button type="button" data-r="%d">%s</button>' % (i, n) for i, (n, _) in enumerate(felder)),
        "".join('<div class="ub-feld">%s</div>' % h for _, h in felder))


def treffer(bilder, fragen, einmal=False, drauf="", dazu="", weiter="Weiter", breit=700):
    """Stelle im Bild antippen, Bild links (breit in Pixeln), Aufträge rechts. bilder: <img>-Tags übereinander, drauf: SVG über dem Bild, dazu: HTML unter den Knöpfen."""
    if len(bilder) > 1:
        bilder = [b.replace("<img", '<img data-b="%d"%s' % (i, ' class="an"' if not i else ""), 1) for i, b in enumerate(bilder)]
    return ('<div data-treffer class="ub-neben" style="grid-template-columns:%dpx minmax(0,1fr)" data-fragen="%s"%s><div class="ub-treffer">%s%s</div><div><p class="ub-frage" aria-live="polite"></p>'
            '<span class="ub-stand" role="status"></span><div class="ub-knoepfe"><button type="button" class="knopf voll ub-weiter">%s</button><button type="button" class="knopf ub-loesen">Lösung</button><button type="button" class="knopf ub-neu">Neu</button></div>%s</div></div>'
            % (breit, daten(fragen), " data-einmal" if einmal else "", "".join(bilder), drauf, weiter, dazu))


def schieber(links, rechts, jahr_links, jahr_rechts, name):
    """Zwei gleich große Bilder mit Regler. links, rechts: <img>-Tags"""
    return ('<div data-schieber><div class="ub-schieber">%s<div class="ub-oben">%s</div><i class="ub-kante"></i><b style="left:10px">%s</b><b style="right:10px">%s</b></div><input class="ub-regler" type="range" min="0" max="100" value="50" aria-label="%s"></div>'
            % (rechts, links, jahr_links, jahr_rechts, e(name)))


def lupe(bilder, texte, name, stil=""):
    """Hineinzoomen mit Regler. bilder: (<img>-Tag, Zielpunkt "x% y%") von grob nach fein, texte: Zeile unter dem Bild je Stufe"""
    return ('<div data-lupe data-texte="%s"><div class="ub-lupe" style="%s">%s</div><input class="ub-regler" type="range" min="0" max="100" value="0" aria-label="%s"><p class="ub-lupe-text"></p></div>'
            % (daten(texte), stil, "".join(b.replace("<img", '<img data-o="%s"' % o, 1).replace(' loading="lazy"', "") for b, o in bilder), e(name)))


def deck(html):
    """Feld zum Aufdecken, im Abschnitt data-aufdeck"""
    return '<button type="button" class="ub-deck" aria-label="Antwort zeigen"><span class="ub-darunter">%s</span></button>' % html


def haken(liste):
    """Liste zum Abhaken"""
    return '<div data-haken>' + "".join('<button type="button" class="ub-haken" aria-pressed="false">%s</button>' % x for x in liste) + '</div>'


def janein(kopf, zeilen, spalten="minmax(0,1fr) 190px 190px", loesen=True):
    """Tabelle, in jedem Feld ja oder nein. kopf: Überschriften, zeilen: (Text, True, False …)"""
    r = '<div class="ub-jz%s" style="grid-template-columns:' + spalten + '">%s</div>'
    return ('<div data-jn>' + r % (" kopf", "".join("<span>%s</span>" % k for k in kopf)) + "".join(r % ("", "<span>%s</span>" % z[0] + "".join(
        '<span class="ub-aussage" data-a="%s" role="group" aria-label="%s, %s">%s</span>' % ("ja" if w else "nein", e(re.sub("<.*?>", "", z[0])), e(kopf[i + 1]), "".join('<button type="button" data-w="%s" aria-pressed="false">%s</button>' % (x, x) for x in ("ja", "nein")))
        for i, w in enumerate(z[1:]))) for z in zeilen) + knoepfe(loesen) + '</div>')


def silben(html):
    """Wortspeicher: getrennt geschriebene Wörter brechen nicht um"""
    return re.sub(r"(<b>Wortspeicher:?</b>(?: |<br>))(.*?)</p>", lambda m: m.group(1) + " · ".join('<span class="mi-wort">%s</span>' % w for w in m.group(2).split(" · ")) + "</p>", html)


def merksatz(minuten, form, satz, woerter, titel_="Wir ergänzen den Merksatz", kopf="Sicherung, Merksatz", loesen=True, vorn="", aufgabe="<b>Ergänze</b> den Merksatz. Zwei Wörter passen nicht.", niveau="●●○ E"):
    """Folie mit Lückensatz. satz: HTML mit {Wort} als Lücke. woerter: Karten in der Reihenfolge am Board. vorn: HTML über der Aufgabe. Stil: .mi-satz"""
    n = [0]

    def ersetze(m):
        n[0] += 1
        return ziel(m.group(1), "Lücke %d" % n[0])
    return folie("Merksatz", kopfzeile(kopf, minuten, form), titel_, vorn + '<div data-ablegen>' + auftrag(1, aufgabe, niveau) +
                 '<p class="mi-satz">%s</p>' % re.sub(r"\{(.+?)\}", ersetze, satz) + '<div class="ub-vorrat">' + "".join(karte(w) for w in woerter) + '</div>' + knoepfe(loesen) + '</div>', "ge-dicht")
