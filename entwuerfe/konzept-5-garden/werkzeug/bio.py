#!/usr/bin/env python3
"""Baut die Biologie-Seite von Entwurf 5 „Garden“ (biologie.html).

Nutzt Kopf, Fuß und Daten aus bauen.py. Das Größenlineal und die
Mitose-Animation sind Handarbeit (SVG und bio.js), die Themenfelder-Liste
kommt aus themenfelder.json und projects.json.

    python3 entwuerfe/konzept-5-garden/werkzeug/bauen.py
    python3 entwuerfe/konzept-5-garden/werkzeug/bio.py
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import e, felder, anzahl, symbol, PORTAL, FUSS, ENTWURF  # noqa: E402

bauen.NAV[1] = ("biologie.html", "Biologie", "bio")


# --- Zeichnungen für das Größenlineal (alle in 240 x 150, bewusst gleich groß) -----
def svg(inhalt):
    return ('<svg class="zeich" viewBox="0 0 240 150" width="240" height="150" aria-hidden="true" focusable="false">%s</svg>' % inhalt)


def virus():
    s = '<circle class="fl" cx="120" cy="75" r="30"/>'
    for i in range(14):
        w = i * 2 * math.pi / 14
        x1, y1 = 120 + 30 * math.cos(w), 75 + 30 * math.sin(w)
        x2, y2 = 120 + 44 * math.cos(w), 75 + 44 * math.sin(w)
        s += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/><circle class="tx" cx="%.1f" cy="%.1f" r="3.5"/>' % (x1, y1, x2, y2, x2, y2)
    return svg(s)


def dna():
    a = "M" + " L".join("%d %.1f" % (x, 75 + 28 * math.sin(x / 11.0)) for x in range(16, 226, 3))
    b = "M" + " L".join("%d %.1f" % (x, 75 - 28 * math.sin(x / 11.0)) for x in range(16, 226, 3))
    sprossen = "".join('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (x, 75 + 28 * math.sin(x / 11.0), x, 75 - 28 * math.sin(x / 11.0))
                       for x in range(20, 226, 10))
    return svg('<g class="duenn">%s</g><path d="%s"/><path d="%s"/>' % (sprossen, a, b))


ZEICHNUNG = {
    "mensch": svg('<circle class="fl" cx="120" cy="26" r="14"/><path d="M120 42V92M120 56L98 82M120 56L142 82M120 92L104 134M120 92L136 134"/>'),
    "ameise": svg('<ellipse class="fl" cx="78" cy="80" rx="17" ry="12"/><ellipse class="fl" cx="112" cy="77" rx="10" ry="8"/>'
                  '<ellipse class="fl" cx="154" cy="82" rx="26" ry="16"/><path d="M103 84L90 112M112 85V114M121 85L136 112M72 72L58 50M84 70L78 48"/>'),
    "eizelle": svg('<circle class="fl" cx="120" cy="75" r="60"/><circle cx="120" cy="75" r="50" class="duenn"/><circle class="tx" cx="120" cy="75" r="15"/>'),
    "wangenzelle": svg('<path class="fl" d="M52 78C46 40 96 22 140 28C190 34 204 70 188 100C170 130 110 132 76 114C62 106 54 94 52 78Z"/>'
                       '<circle class="tx" cx="126" cy="72" r="17"/>'),
    "bakterium": svg('<rect class="fl" x="44" y="54" width="132" height="42" rx="21"/><path d="M176 75C192 52 206 98 226 70"/>'
                     '<path class="duenn" d="M72 75C86 60 100 90 114 75S140 62 152 75"/>'),
    "virus": virus(),
    "dna": dna(),
}

STUFEN = [
    ("mensch", "Mensch", "etwa 1,7 m", "10⁰ m", "Hier startest du. Ein Mensch besteht aus mehr als 30 Billionen Zellen.", "Du bist der Maßstab."),
    ("ameise", "Ameise", "etwa 1 cm", "10⁻² m", "Auch eine Ameise besteht aus Zellen. Mit bloßem Auge siehst du sie nicht.", "etwa 170-mal kleiner als du"),
    ("eizelle", "Menschliche Eizelle", "etwa 0,1 mm", "10⁻⁴ m", "Sie ist die größte Zelle des Körpers. Du siehst sie gerade noch als winzigen Punkt.", "etwa 17.000-mal kleiner als du"),
    ("wangenzelle", "Zelle der Mundschleimhaut", "etwa 50 µm", "10⁻⁵ m", "Diese Zellen untersuchst du mit dem Mikroskop. Der Zellkern ist der dunkle Punkt.", "etwa 34.000-mal kleiner als du"),
    ("bakterium", "Bakterium", "etwa 2 µm", "10⁻⁶ m", "Bakterien haben keinen Zellkern. Ihre Erbinformation liegt frei in der Zelle.", "etwa 850.000-mal kleiner als du"),
    ("virus", "Grippevirus", "etwa 100 nm", "10⁻⁷ m", "Viren sind keine Zellen. Sie können sich nur in einer Wirtszelle vermehren.", "etwa 17 Millionen Mal kleiner als du"),
    ("dna", "DNA", "etwa 2 nm dick", "10⁻⁹ m", "Die DNA ist ein Faden aus 2 Strängen. Er ist nur 2 nm dick, in einer Zelle aber etwa 2 m lang.", "etwa 850 Millionen Mal kleiner als du"),
]

HOCH = {"0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹", "-": "⁻"}


EXP = [0, 2, 4, 5, 6, 7, 9]


def hoch(n):
    return "10" + ("⁻" if n else "") + "".join(HOCH[c] for c in str(n))


def lineal():
    li = ""
    for i, (k, name, groesse, zehn, text, vergleich) in enumerate(STUFEN):
        li += ('<li class="stufe" data-stufe="%d">%s<div><h3>%s</h3>'
               '<p class="groesse"><b>%s</b> (%s)</p><p>%s</p><p class="neben">%s</p></div></li>'
               % (i, ZEICHNUNG[k], e(name), e(groesse), zehn, e(text), e(vergleich)))
    achse = "".join('<span class="tick" style="left:%.2f%%">%s</span>' % (n / 9.0 * 100, hoch(n) if n else "10⁰") for n in range(0, 10))
    punkte = "".join('<button class="punkt" type="button" style="left:%.2f%%" data-p="%d" aria-label="%s, %s"><span></span></button>' % (x / 9.0 * 100, i, e(STUFEN[i][1]), STUFEN[i][3]) for i, x in enumerate(EXP))
    return li, achse, punkte


MITOSE = [
    ("Interphase", "Die Zelle wächst. Am Ende der Interphase ist die DNA verdoppelt. Jedes Chromosom besteht dann aus 2 gleichen Chromatiden."),
    ("Prophase", "Die Chromosomen werden kürzer und dicker. Die Kernhülle löst sich auf. Spindelfasern wachsen von den Zellpolen aus."),
    ("Metaphase", "Die Chromosomen liegen in einer Reihe in der Mitte der Zelle. An jedem Chromosom sitzt eine Spindelfaser von jedem Pol."),
    ("Anaphase", "Die Spindelfasern ziehen die 2 Chromatiden jedes Chromosoms auseinander. Je eine Hälfte wandert zu jedem Zellpol."),
    ("Telophase", "An jedem Pol bildet sich eine neue Kernhülle. Die Chromosomen werden wieder dünn. Die Zelle schnürt sich ein."),
    ("Zellteilung", "Das Zellplasma teilt sich. Es entstehen 2 Tochterzellen mit derselben Erbinformation wie die Mutterzelle. Pflanzenzellen bauen dazu in der Mitte eine neue Zellwand."),
]


MARKEN = [
    [(1, 118, 54, 155, 85, "Zellkern"), (2, 270, 58, 210, 118, "Chromosom (dünner Faden)"), (3, 40, 190, 40, 136, "Zentriolen am Zellpol")],
    [(1, 118, 54, 155, 85, "Kernhülle, löst sich auf"), (2, 270, 58, 222, 118, "Chromosom aus 2 Chromatiden"), (3, 90, 190, 111, 124, "Spindelfaser")],
    [(1, 262, 40, 204, 66, "Chromosom"), (2, 92, 58, 118, 98, "Spindelfaser"), (3, 70, 205, 43, 136, "Zellpol")],
    [(1, 300, 52, 244, 68, "Chromatid"), (2, 92, 200, 100, 140, "Spindelfaser"), (3, 340, 205, 357, 136, "Zellpol")],
    [(1, 70, 58, 88, 98, "Neue Kernhülle"), (2, 150, 52, 118, 100, "Chromatid"), (3, 200, 40, 200, 80, "Einschnürung")],
    [(1, 70, 58, 88, 98, "Tochterkern"), (2, 330, 215, 322, 160, "Tochterzelle")],
]


def marken_svg():
    g = ""
    for i, liste in enumerate(MARKEN):
        g += '<g class="marken" data-phase="%d" aria-hidden="true">' % i
        for nr, mx, my, tx, ty, t in liste:
            g += ('<line x1="%d" y1="%d" x2="%d" y2="%d"/><circle class="m-ende" cx="%d" cy="%d" r="2.2"/>'
                  '<circle class="m-nr" cx="%d" cy="%d" r="8.5"/><text x="%d" y="%d">%d</text>' % (mx, my, tx, ty, tx, ty, mx, my, mx, my, nr))
        g += "</g>"
    return g


def mitose():
    liste = "".join('<li><button class="phase" type="button" data-phase="%d">%s</button></li>' % (i, n) for i, (n, t) in enumerate(MITOSE))
    texte = ""
    for i, (n, t) in enumerate(MITOSE):
        bes = "".join("<li><b>%d</b> %s</li>" % (nr, e(txt)) for nr, mx, my, tx, ty, txt in MARKEN[i])
        texte += '<li data-phase="%d"><b>%s.</b> %s<ul class="beschr">%s</ul></li>' % (i, n, t, bes)
    return liste, texte



THEMEN = ""
for t in felder["Biologie"]:
    n = anzahl("Biologie", t["nr"])
    THEMEN += ('<li><a class="zeile" href="%sbiologie/#tf-%s"><span class="zeile-kopf">%s<span><span class="zeile-titel">%s</span>'
               '<span class="zeile-text">Klasse %s</span></span></span><span class="zeile-info">%s</span></a></li>'
               % (PORTAL, t["nr"].replace(".", "-"), symbol(t["icon"]), e(t["titel"].replace(" – ", ": ")), e(t["klassen"]),
                  ("%d Material%s" % (n, "" if n == 1 else "ien")) if n else "Noch keine Materialien"))

ANZ = sum(1 for p in bauen.projekte if p["subject"] == "Biologie")
LI, ACHSE, PUNKTE = lineal()
PH_LISTE, PH_TEXTE = mitose()


REISE = '<section class="reise" id="reise" aria-labelledby="h-reise">'
REISE += '<div class="rahmen reise-kopf"><h2 id="h-reise">Zoome vom Menschen bis zur DNA</h2><p class="mass">Scrolle nach unten. Jeder Schritt macht 10-mal kleiner.</p></div>'
REISE += '<div class="reise-spur" id="reise-spur"><div class="reise-buehne"><div class="rahmen reise-innen">'
REISE += '<p class="reise-zahl" id="reise-zahl" aria-hidden="true">10⁰ m</p><div class="reise-bilder">'
for i, (k, name, groesse, zehn, text, vergleich) in enumerate(STUFEN):
    REISE += ('<div class="reise-szene" data-szene="%d"><div class="reise-zeich">%s</div><div class="reise-text"><h3>%s</h3>'
              '<p class="groesse"><b>%s</b> (%s)</p><p>%s</p><p class="klein">%s</p></div></div>'
              % (i, ZEICHNUNG[k], e(name), e(groesse), zehn, e(text), e(vergleich)))
REISE += '</div><p class="reise-schritt klein" id="reise-schritt" aria-hidden="true">1 von 7</p></div></div></div></section>\n\n'

SEITE = bauen.kopf("Biologie: Lernportal (Entwurf 5)", "Biologie, Klasse 7 bis 10: ein Größenlineal von der Zelle zur DNA, die Mitose als Animation und alle Themenfelder.", "bio")
SEITE += """<main id="inhalt" class="fach-bio">
<section class="fach-hero" aria-labelledby="h-bio">
  <div class="rahmen fach-hero-innen">
    <div class="fach-hero-text">
      <h1 id="h-bio">Biologie</h1>
      <p class="lead">Vom Menschen bis zur DNA, von der Zelle bis zu den Genen. %(anz)d Materialien für Klasse&nbsp;7 bis&nbsp;10.</p>
    </div>
    <figure class="fach-hero-bild">
      <img src="bilder/mitose-zwiebelwurzel.webp" alt="Zellen einer Zwiebelwurzel unter dem Mikroskop. Einige Zellen teilen sich gerade, ihre Chromosomen sind als dunkle Fäden zu sehen." width="1280" height="819">
      <figcaption>Zwiebelwurzel unter dem Mikroskop. Foto: Josef Reischig, <a href="https://commons.wikimedia.org/wiki/File:Mitosis_(261_13)_Pressed;_root_meristem_of_onion_(cells_in_prophase,_metaphase,_anaphase,_telophase).jpg" rel="noopener">Wikimedia Commons</a>, CC BY-SA 3.0, verkleinert.</figcaption>
    </figure>
  </div>
</section>

<section class="abschnitt rahmen" aria-labelledby="h-lineal">
  <div class="abschnitt-kopf">
    <h2 id="h-lineal">Wie klein ist eine Zelle?</h2>
    <p class="mass">Tippe auf einen Punkt der Skala und gehe in Zehnerschritten vom Menschen bis zur DNA.</p>
  </div>
  <div class="lineal" id="lineal">
    <div class="regler">
      <p class="regler-kopf"><b>Stufe</b> <span class="neben" id="lineal-wert">1 von 7</span></p>
      <div class="achse-log">
        <div class="linie"></div>
        %(achse)s
        %(punkte)s
        <span class="marke-log" id="lineal-marke"></span>
      </div>
      <p class="klein neben achse-erkl">Jeder Schritt nach rechts macht 10-mal kleiner. Die Zeichnungen sind alle gleich groß gezeichnet, achte auf die Größenangabe. Größen gerundet. Zahl der Körperzellen nach Bianconi u. a. 2013 (Annals of Human Biology).</p>
      <div class="lineal-schritte" hidden id="lineal-schritte"><button class="knopf" type="button" id="lineal-zurueck">Größer</button><button class="knopf" type="button" id="lineal-weiter">Kleiner</button></div>
    </div>
    <ol class="stufen" aria-live="polite">%(li)s</ol>
  </div>
  <div class="aufgabe">
    <p><b>Aufgabe</b> <span class="niveau" title="Niveau: Regel">●●○</span></p>
    <p><b>Berechne</b>, um wie viele Zehnerschritte die Eizelle größer ist als das Grippevirus. <b>Vergleiche</b> danach mit dem Bakterium.</p>
    <details class="loesung"><summary>Lösung zeigen</summary>
      <p>Eizelle: 10⁻⁴ m. Virus: 10⁻⁷ m. Der Unterschied sind 3 Zehnerschritte, also etwa 1.000-mal. Das Bakterium (10⁻⁶ m) liegt dazwischen: Es ist etwa 100-mal kleiner als die Eizelle und etwa 10-mal größer als das Virus.</p>
    </details>
  </div>
</section>

<section class="band" aria-labelledby="h-mitose">
  <div class="rahmen">
    <div class="abschnitt-kopf">
      <h2 id="h-mitose">Wie teilt sich eine Zelle?</h2>
      <p class="mass">Spiele die Mitose ab oder gehe Schritt für Schritt. Die Zelle hat hier nur 4 Chromosomen. Ein Mensch hat 46.</p>
    </div>
    <div class="mitose" id="mitose">
      <figure class="buehne">
        <svg id="mitose-svg" viewBox="0 0 400 260" width="400" height="260" role="img" aria-labelledby="mitose-titel">
          <title id="mitose-titel">Zeichnung einer sich teilenden Zelle mit 4 Chromosomen</title>
          <path id="m-zelle" class="m-zelle" d=""/>
          <g id="m-kern-g"><circle class="m-kern" cx="200" cy="130" r="64"/><circle class="m-kern-innen" cx="200" cy="130" r="59"/><circle id="m-nukleolus" class="m-nukleolus" cx="214" cy="118" r="9"/></g>
          <circle id="m-kern-a" class="m-kern" cx="120" cy="130" r="46"/>
          <circle id="m-kern-b" class="m-kern" cx="280" cy="130" r="46"/>
          <g id="m-faser" class="m-faser"></g>
          <g id="m-pole" class="m-pole"><circle cx="40" cy="130" r="6"/><circle class="m-pole-innen" cx="40" cy="130" r="2.2"/><circle cx="360" cy="130" r="6"/><circle class="m-pole-innen" cx="360" cy="130" r="2.2"/></g>
          <g id="m-chrom" class="m-chrom"></g>
          %(marken_svg)s
        </svg>
        <figcaption class="klein neben">Vereinfachte Zeichnung einer tierischen Zelle. Es gibt 2 Paare Chromosomen, ein langes und ein kurzes. Grün und Blau zeigen: ein Chromosom stammt von der Mutter, das andere vom Vater. Jedes Chromosom besteht aus 2 Chromatiden. Weißer Punkt: Zentromer, hier setzt die Spindelfaser an. Die Zahlen in der Zeichnung stehen neben dem Text. Quelle: eigene Darstellung.</figcaption>
      </figure>
      <div class="phasen">
        <ol class="phasenliste" id="phasenliste" hidden>%(phl)s</ol>
        <ol class="phasentexte" id="phasentexte" aria-live="polite">%(pht)s</ol>
        <div class="steuerung" id="steuerung" hidden>
          <button class="knopf voll" type="button" id="m-abspielen">Abspielen</button>
          <button class="knopf" type="button" id="m-zurueck">Zurück</button>
          <button class="knopf" type="button" id="m-weiter">Weiter</button>
        </div>
      </div>
    </div>
    <figure class="mikro" id="mikro">
      <div class="mikro-bild">
        <img src="bilder/mitose-zwiebelwurzel.webp" width="1280" height="819" alt="Mikroskopbild einer Zwiebelwurzelspitze mit vielen violett gefärbten Zellen. Die meisten Zellen sind rund und haben einen Zellkern. Vier Zellen sind in der Teilung: eine mit dünnen Chromosomenfäden, eine mit Chromosomen in einer Reihe, eine mit zwei auseinandergezogenen Chromosomengruppen und eine mit zwei neuen Kernen.">
        <span class="mikro-nr" style="left:17.6%%;top:20.1%%" data-phase="1">A</span>
        <span class="mikro-nr" style="left:78.9%%;top:27%%" data-phase="2">B</span>
        <span class="mikro-nr" style="left:80.5%%;top:47.6%%" data-phase="3">C</span>
        <span class="mikro-nr" style="left:89.8%%;top:22.6%%" data-phase="4">D</span>
      </div>
      <figcaption class="klein neben"><b>So sieht es echt aus.</b> Wurzelspitze der Zwiebel unter dem Mikroskop, gefärbt. A Prophase, B Metaphase, C Anaphase, D Telophase. Die vielen runden Zellen mit Kern sind in der Interphase. Einige weitere Zellen sind ebenfalls in der Teilung. Die Zuordnung folgt dem Dateititel. Foto: Josef Reischig, <a href="https://commons.wikimedia.org/wiki/File:Mitosis_(261_13)_Pressed;_root_meristem_of_onion_(cells_in_prophase,_metaphase,_anaphase,_telophase).jpg" rel="noopener">Wikimedia Commons</a>, CC BY-SA 3.0, verkleinert. Der Balken im Foto ist 50 µm lang.</figcaption>
    </figure>
    <div class="aufgabe">
      <p><b>Aufgabe</b> <span class="niveau" title="Niveau: Erweiterung">●●●</span></p>
      <p><b>Vergleiche</b> die Metaphase in der Zeichnung mit der Zelle B im Foto. Nenne eine Gemeinsamkeit und einen Unterschied.</p>
      <details class="loesung"><summary>Lösung zeigen</summary>
        <p>Gemeinsam: Die Chromosomen liegen in einer Reihe in der Mitte der Zelle. Unterschied: Im Foto sind es viel mehr Chromosomen, sie sind verschieden lang und liegen nicht so ordentlich. Die Zeichnung zeigt nur 4 Chromosomen und lässt Spindelfasern sichtbar, im Foto sieht man sie nicht.</p>
      </details>
    </div>
    <div class="aufgabe">
      <p><b>Aufgabe</b> <span class="niveau" title="Niveau: Regel">●●○</span></p>
      <p><b>Beschreibe</b> die Anaphase. Nutze die Wörter Chromatid, Spindelfaser und Zellpol.</p>
      <details class="loesung"><summary>Lösung zeigen</summary>
        <p>In der Anaphase ziehen die Spindelfasern die beiden Chromatiden jedes Chromosoms auseinander. Je ein Chromatid wandert zu einem Zellpol. So bekommt jeder Pol einen vollständigen Satz Erbinformation.</p>
      </details>
    </div>
  </div>
</section>

<section class="abschnitt rahmen ohne-linie" aria-labelledby="h-themen">
  <div class="abschnitt-kopf">
    <h2 id="h-themen">Alle Themenfelder</h2>
    <p class="mass">Nach dem Rahmenlehrplan Berlin-Brandenburg. Die Links führen ins echte Portal.</p>
  </div>
  <ul class="zeilen themen">%(themen)s</ul>
</section>
</main>
<script src="bio.js" defer></script>
""" % {"anz": ANZ, "achse": ACHSE, "punkte": PUNKTE, "li": LI, "phl": PH_LISTE, "pht": PH_TEXTE, "themen": THEMEN, "marken_svg": marken_svg()}
SEITE = SEITE.replace('<section class="abschnitt rahmen" aria-labelledby="h-lineal">', REISE + '<section class="abschnitt rahmen" aria-labelledby="h-lineal">', 1)
SEITE = SEITE.replace('<script src="bio.js" defer></script>', '<script src="reise.js" defer></script>\n<script src="bio.js" defer></script>', 1)
SEITE += FUSS
open(os.path.join(ENTWURF, "biologie.html"), "w", encoding="utf-8").write(SEITE)
print("biologie.html geschrieben.")
