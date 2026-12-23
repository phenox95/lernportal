"""Baut filme/wald-atom/index.html: Kopf und Fuß von filme/fotosynthese/, Namen aus den pos.json der Szenen (MODUS pos).
    python3 seite.py ORDNER_MIT_pos1_BIS_pos4
"""
import json, math, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(H, "..", ".."); START = {1: 0, 2: 206, 3: 328, 4: 402, 5: 524}
pos = {s: json.load(open(os.path.join(sys.argv[1], "pos%d" % s, "pos.json"))) for s in (1, 2, 3, 4)}
z = lambda x: ("%.2f" % x).rstrip("0").rstrip(".")
STUFEN = [("Wald", "", 20, "Viele Bäume und andere Lebewesen auf einer Fläche. Alles, was du gleich siehst, steckt hier drin."),
          ("Baum", "etwa 25 m", 112, "Ein einzelnes Lebewesen. Im Film: eine Rotbuche."),
          ("Blatt", "etwa 8 cm", 180, "Ein Organ des Baums. Es fängt Licht ein."),
          ("Zelle", "etwa 0,05 mm", 206 + 78, "Der kleinste Teil des Baums, der selbst lebt. Mit dem Auge siehst du eine einzelne Zelle nicht."),
          ("Chloroplast", "etwa 0,005 mm", 328 + 20, "Grüner Teil der Pflanzenzelle. Hier läuft die Fotosynthese ab."),
          ("Molekül", "etwa 3 nm", 402 + 60, "Viele Atome, die fest verbunden sind. Im Film: Chlorophyll, der grüne Farbstoff. Es besteht aus 137 Atomen."),
          ("Atom", "etwa 0,3 nm", 663, "Ein Baustein der Stoffe. Im Film: Magnesium, in der Mitte vom Chlorophyll.")]
TEILE = [("Atomhülle", "Äußerer Teil vom Atom. Hier sind die Elektronen. Der grüne Nebel zeigt, wo sie sein können."), ("Atomkern", "Der winzige Kern in der Mitte. Er ist sehr viel kleiner als das Atom.")]
NR = {s[0]: i + 1 for i, s in enumerate(STUFEN)}


def name(text, nr, seite, bahn, bis=True):
    d = ";".join("%s,%s,%s" % (z(t), x, y) for t, x, y in bahn)
    return '<span class="bfilm-name" data-von="%s"%s data-seite="%s"%s style="left:%s%%;top:%s%%" aria-hidden="true"><i></i><b>%s%s</b></span>' % (
        z(bahn[0][0]), ' data-bis="%s"' % z(bahn[-1][0]) if bis else "", seite, ' data-bahn="%s"' % d if len(bahn) > 1 else "", bahn[0][1], bahn[0][2], '<span class="bfilm-nr">%s</span>' % nr if nr else "", text)


bahn = lambda s, k: [((START[s] + f) / 24, x, y) for f, x, y in pos[s][k]]
wort = lambda k: k + (", " + STUFEN[NR[k] - 1][1] if STUFEN[NR[k] - 1][1] else "")
namen = [name(wort("Wald"), 1, "oben", bahn(1, "Wald")), name(wort("Baum"), 2, "rechts", [(t, x - 3, y) for t, x, y in bahn(1, "Baum")]), name(wort("Blatt"), 3, "oben", bahn(1, "Blatt")), name(wort("Zelle"), 4, "rechts", bahn(2, "Zelle")),
         name(wort("Chloroplast"), 5, "unten", [(t, 70, 85.5) for t, x, y in bahn(3, "Chloroplast")][::len(bahn(3, "Chloroplast")) - 1]), name(wort("Molekül"), 6, "unten", [(t, x - 12, y + 4) for t, x, y in bahn(4, "Molekül")]), name(wort("Atom"), 7, "unten", [(t, x, y + 6) for t, x, y in bahn(4, "Magnesium-Atom")]),
         name("Atomhülle", 8, "links", [((START[5] + 76) / 24, 33.5, 50)], False), name("Atomkern", 9, "oben", [((START[5] + 76) / 24, 50, 45)], False)]
# Bildbreite in Metern, als Zehnerlogarithmus: Sekunde,log10
mass = [(f / 24, math.log10(b)) for f, b in pos[1]["_breite"] if f <= 206] + [((START[s] + f) / 24, math.log10(b / 1000)) for s in (2, 3, 4) for f, b in pos[s]["_breite"] if f >= 10 and (s == 4 or f <= (122 if s == 2 else 74))]
glatt = []
for t, m in mass:
    m = min([m] + [q for _, q in glatt]); m = max(m, math.log10(4e-10))           # wird nur kleiner, das kurze Ausholen der Kamera zählt nicht
    if len(glatt) > 1 and abs(glatt[-1][1] - m) < .004 and abs(glatt[-2][1] - m) < .004: glatt[-1] = (t, m)
    else: glatt.append((t, m))
sprung = "".join('<button type="button" class="knopf" data-sprung="%s">%s</button>' % (z(f / 24), n) for n, _, f, _ in STUFEN)
liste = "".join('<li><span class="f-nr">%d</span><div><h3>%s</h3><p>%s%s</p></div></li>' % (i + 1, n, "Größe: %s. " % g if g else "", t) for i, (n, g, _, t) in enumerate(STUFEN + [(a, "", 0, b) for a, b in TEILE]))
BILD = "../../assets/garden/bilder/filme/wald-atom"
ALT = ("Film: Ein Wald am Morgen, von oben. Die Kamera fliegt zu einem Baum, einer Rotbuche. Sie fliegt weiter zu einem Blatt und taucht in das Blatt ein. Viele Zellen liegen nebeneinander, eine wird hell. "
       "In der Zelle geht es zu einem Chloroplasten und dort in einen grünen Stapel. Dann ist ein Molekül Chlorophyll zu sehen. In seiner Mitte sitzt ein Magnesium-Atom. Es wird dunkel und still. Am Ende leuchtet innen im Atom der Atomkern auf.")


def aufgabe(niveau, titel, frage, loesung):
    return '<div class="aufgabe"><p><b>Aufgabe</b> <span class="niveau" title="Niveau: %s">%s</span></p><p>%s</p><details class="loesung"><summary>Lösung zeigen</summary><p>%s</p></details></div>' % (titel, niveau, frage, loesung)


aufg = (aufgabe("●○○", "Mindest", "<b>Beschreibe</b> den Weg im Film vom Wald bis zum Atom. Nutze die Namen 1 bis 7. Du kannst so beginnen: „Im Wald steht ein Baum. Am Baum …“", "Im Wald steht ein Baum. Am Baum hängt ein Blatt. Das Blatt besteht aus vielen Zellen. In der Zelle liegt ein Chloroplast. Im Chloroplasten ist das Molekül Chlorophyll. In der Mitte vom Molekül sitzt ein Magnesium-Atom.")
        + aufgabe("●●○", "Regel", "<b>Berechne</b>: Eine Reihe aus Zellen ist 1 cm lang. Jede Zelle ist 0,05 mm lang. Wie viele Zellen liegen in der Reihe?", "1 cm sind 10 mm. 10 mm : 0,05 mm = 200. In der Reihe liegen 200 Zellen.")
        + aufgabe("●●●", "Erweiterung", "<b>Beurteile</b> die Aussage: „Ein Baum lebt. Also leben auch seine Atome.“", "Die Aussage stimmt nicht. Die Zelle ist der kleinste Teil, der selbst lebt. Sie hat Stoffwechsel und kann sich teilen. Ein Chloroplast, ein Molekül und ein Atom leben allein nicht. Erst viele Teile zusammen bilden eine lebende Zelle."))
haupt = '''<main id="inhalt">
<section class="titel rahmen" aria-labelledby="h-film">
  <p class="klein neben"><a href="../../biologie/">Biologie</a>, Klasse 7 und 8, Zelle, Film zum Anschauen</p>
  <div class="titel-text"><div><h1 id="h-film">Was steckt alles in einem Wald?</h1><p class="lead" style="margin-top:1.25rem">Reise vom Wald bis zum Atom. Achte auf die Bildbreite unten links. Sie zeigt, wie klein alles wird.</p></div></div>
</section>
<section class="abschnitt rahmen" aria-label="Film und Aufgaben"><figure class="bfilm" id="film-wald-atom" data-ton data-ende="%(b)s-ende.webp"><div class="bfilm-bild"><video muted playsinline preload="metadata" controls poster="%(b)s-start.webp" width="960" height="540" aria-label="%(alt)s"><source src="%(b)s.webm" type="video/webm"><source src="%(b)s.mp4" type="video/mp4"></video>%(namen)s<span class="bfilm-mass" data-mass="%(mass)s" hidden></span></div><div class="bfilm-steuer" hidden><button type="button" class="knopf voll">Abspielen</button><div class="regler"><label for="film-wald-atom-zeit"><b>Selbst steuern</b> <span class="bfilm-stand klein neben"></span></label><input type="range" id="film-wald-atom-zeit" min="0" max="1000" step="1" value="0"></div></div><div class="bfilm-stufen" role="group" aria-label="Zu einer Stufe springen" hidden>%(sprung)s</div><figcaption class="bildzeile">Eigener Film, mit Blender gerendert, Ton am Computer berechnet. Vereinfacht: Die Farben von Molekül und Atom sind ausgedacht. Die Zelle und der Chloroplast sind aufgeschnitten. Der Atomkern ist viel zu groß gezeichnet. Das Molekül ist nach der echten Formel gebaut.</figcaption></figure><div class="erd-raster"><div>%(aufg)s<p class="klein neben bfilm-weiter">Weiter: <a href="../../biologie/klasse-7/zelle/zelle-zum-organismus/">Von der Zelle zum Organismus</a> · <a href="../fotosynthese/">Film: Was macht das Blatt mit dem Licht?</a></p></div><div><ol class="f-fragen bfilm-liste">%(liste)s</ol><p class="klein"><b>So klein ist das:</b> 1 nm heißt 1 Nanometer. 1 mm hat 1&nbsp;000&nbsp;000&nbsp;nm. Stell dir ein Atom so groß wie das Berliner Olympiastadion vor (300 m). Dann ist der Atomkern so groß wie eine Erbse.</p></div></div></section>
<p class="rahmen klein neben">Alle Filme: <a href="../">Filme zum Anschauen</a></p>
</main>''' % dict(b=BILD, alt=ALT, namen="".join(namen), mass=";".join("%s,%.2f" % (z(t), m) for t, m in glatt), sprung=sprung, aufg=aufg, liste=liste)
s = open(os.path.join(W, "filme", "fotosynthese", "index.html"), encoding="utf-8").read()
s = re.sub(r'<main id="inhalt">.*?</main>', lambda m: haupt, s, flags=re.S)
s = s.replace("<title>Was macht das Blatt mit dem Licht?</title>", "<title>Was steckt alles in einem Wald?</title>").replace('content="Reise in ein Blatt. Schau genau hin, was sich ändert, wenn das Licht kommt."', 'content="Film: Reise vom Wald über Baum, Blatt, Zelle, Chloroplast und Molekül bis zum Atom."')
os.makedirs(os.path.join(W, "filme", "wald-atom"), exist_ok=True); open(os.path.join(W, "filme", "wald-atom", "index.html"), "w", encoding="utf-8").write(s)
