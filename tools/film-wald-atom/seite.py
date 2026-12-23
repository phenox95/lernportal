"""Baut filme/wald-atom/index.html: Kopf und Fuß von filme/fotosynthese/, Lage der Namen und Bildbreite passend zu den Fahrten in fotos.py, zelle-fahrt.py, chloroplast.py, membran.py, atom.py.
    python3 seite.py
"""
import json, math, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(H, "..", ".."); START = {1: 0, 2: 206, 3: 328, 4: 440, 5: 734}
z = lambda x: ("%.2f" % x).rstrip("0").rstrip(".")
STUFEN = [("Wald", "", 20, "Viele Bäume und andere Lebewesen auf einer Fläche. Alles, was du gleich siehst, steckt hier drin."),
          ("Baum", "etwa 25 m", 112, "Ein einzelnes Lebewesen. Im Film: eine Rotbuche."),
          ("Blatt", "etwa 5 cm", 180, "Ein Organ des Baums. Es fängt Licht ein. Im Film: junge Blätter der Rotbuche."),
          ("Zelle", "etwa 0,05 mm", 206 + 34, "Der kleinste Teil des Baums, der selbst lebt. Mit dem Auge siehst du eine einzelne Zelle nicht."),
          ("Chloroplast", "etwa 0,005 mm", 328 + 26, "Grüner Teil der Pflanzenzelle. Hier läuft die Fotosynthese ab."),
          ("Membran", "etwa 5 nm dick", 440 + 70, "Dünne Haut aus Fetten. Darin stecken Eiweiße. Die Stapel im Chloroplasten bestehen aus solchen Membranen."),
          ("Molekül", "etwa 2 nm", 440 + 230, "Viele Atome, die fest verbunden sind. Im Film: Chlorophyll, der grüne Farbstoff. Es besteht aus 137 Atomen."),
          ("Atom", "etwa 0,3 nm", 734 + 50, "Ein Baustein der Stoffe. Im Film: Magnesium, in der Mitte vom Chlorophyll. Außen ist die Atomhülle mit den Elektronen. Die Punkte zeigen, wo sie sein können. Der orange Fleck gehört noch zur Hülle, er ist nicht der Kern."),
          ("Atomkern", "etwa 0,00001 nm", 943, "Der winzige Kern in der Mitte vom Atom. Beim Magnesium besteht er aus 12 Protonen und 12 Neutronen.")]
NR = {s[0]: i + 1 for i, s in enumerate(STUFEN)}


def name(text, nr, seite, bahn, bis=True):
    d = ";".join("%s,%s,%s" % (z(t), x, y) for t, x, y in bahn)
    return '<span class="bfilm-name" data-von="%s"%s data-seite="%s"%s style="left:%s%%;top:%s%%" aria-hidden="true"><i></i><b>%s%s</b></span>' % (
        z(bahn[0][0]), ' data-bis="%s"' % z(bahn[-1][0]) if bis else "", seite, ' data-bahn="%s"' % d if len(bahn) > 1 else "", bahn[0][1], bahn[0][2], '<span class="bfilm-nr">%s</span>' % nr if nr else "", text)


fest = lambda s, a, b, x, y: [((START[s] + a) / 24, x, y), ((START[s] + b) / 24, x, y)]
wort = lambda k: k + (", " + STUFEN[NR[k] - 1][1] if STUFEN[NR[k] - 1][1] else "")
namen = [name(wort("Wald"), 1, "oben", fest(1, 8, 48, 34, 34)), name(wort("Baum"), 2, "oben", fest(1, 94, 124, 50, 40)), name(wort("Blatt"), 3, "links", fest(1, 156, 180, 38, 70)), name(wort("Zelle"), 4, "unten", fest(2, 14, 50, 53, 76)),
         name(wort("Chloroplast"), 5, "unten", fest(3, 12, 48, 66, 79)), name(wort("Membran"), 6, "unten", fest(4, 52, 86, 54, 27)), name("Chlorophyll im Eiweiß", None, "unten", fest(4, 146, 168, 52, 74)), name(wort("Molekül"), 7, "unten", fest(4, 214, 252, 53, 58)),
         name(wort("Atom"), 8, "unten", fest(5, 12, 66, 60, 76)), name("Atomhülle", None, "rechts", fest(5, 34, 66, 61, 42)), name("Hier sitzt der Kern", None, "oben", fest(5, 104, 136, 50, 48)),
         name(wort("Atomkern"), 9, "oben", [((START[5] + 172) / 24, 50, 20)], False), name("Proton", None, "links", [((START[5] + 172) / 24, 38, 57)], False), name("Neutron", None, "rechts", [((START[5] + 172) / 24, 60, 65)], False)]
# Bildbreite in Metern, als Zehnerlogarithmus: Sekunde,log10 (geschätzt aus Baum 20 m, junges Blatt 5 cm lang, Chloroplast 5 µm, ab der Membran genau aus membran.py und atom.py)
weich = lambda t: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., t)))
lg = lambda a, b, p: math.log10(a) + (math.log10(b) - math.log10(a)) * p
wald = lambda f: lg(.765 * 105, .20 * 105, .07 * f / 84 + .93 * weich((f - 40) / 52.) ** 1.2)
baum = lambda f: lg(.97 * 37, .16 * 37, .06 * (f - 74) / 76 + .94 * weich((f - 116) / 44.) ** 1.3)
blatt = lambda f: lg(.72 * .15, .034 * .15, .05 * (f - 140) / 76 + .95 * weich((f - 172) / 46.) ** 1.3)
zelle = lambda f: math.log10(1.3e-4) - (.10 * weich(f / 60.) + (math.log(21.) - .10) * weich((f - 44) / 88.)) / math.log(10)
chl = lambda f: lg(1840 * 3.1e-9, 45.7 * 4.07e-9, weich((f - 44) / 78.))
mem = lambda f: math.log10(1860e-10) + lg(1, 880 / 1860, weich(f / 74.)) + lg(1, 150 / 880, weich((f - 66) / 74.)) + lg(1, 36 / 150, weich((f - 158) / 56.)) + lg(1, 4.6 / 36, weich((f - 246) / 58.))
ato = lambda f: lg(4.6e-10, 20e-15, weich((f - 62) / 104.)) + math.log10(.93) * weich((f - 150) / 90.)
mass = [(f / 24, wald(f) if f < 79 else baum(f) if f < 145 else blatt(f)) for f in range(0, 211, 3)] + [((START[s] + f) / 24, g(f)) for s, g, n in ((2, zelle, 126), (3, chl, 116), (4, mem, 300), (5, ato, 210)) for f in range(6, n, 3)]
glatt = []
for t, m in mass:
    m = min([m] + [q for _, q in glatt]); 
    if len(glatt) > 1 and abs(glatt[-1][1] - m) < .004 and abs(glatt[-2][1] - m) < .004: glatt[-1] = (t, m)
    else: glatt.append((t, m))
sprung = "".join('<button type="button" class="knopf" data-sprung="%s">%s</button>' % (z(f / 24), n) for n, _, f, _ in STUFEN)
liste = "".join('<li><span class="f-nr">%d</span><div><h3>%s</h3><p>%s%s</p></div></li>' % (i + 1, n, "Größe: %s. " % g if g else "", t) for i, (n, g, _, t) in enumerate(STUFEN))
BILD = "../../assets/garden/bilder/filme/wald-atom"
ALT = ("Film: Ein Wald auf Hügeln. Die Kamera fliegt zu einem Baum, einer Rotbuche. Dann sind junge Blätter an einem Zweig zu sehen. Die Kamera taucht in ein Blatt ein. Viele Zellen liegen nebeneinander, wie im Lichtmikroskop. "
       "In der Zelle geht es zu einem Chloroplasten, jetzt grau wie im Elektronenmikroskop. Ein Stapel ist grün gefärbt, dort geht es hinein. Dann sind Membranen aus Fetten zu sehen, in denen viele bunte Eiweiße stecken. Jede kleine Kugel ist ein Atom. Ein Eiweiß wird durchsichtig, darin liegen grüne Farbstoffe. Einer davon ist ein Molekül Chlorophyll. In seiner Mitte sitzt ein Magnesium-Atom. Das Atom ist eine Wolke aus Punkten. Die Kamera fliegt hinein, lange ist fast nichts zu sehen. Am Ende erscheint der Atomkern aus 24 Kugeln.")
QUELLEN = ('Fotos, zugeschnitten und als Kamerafahrt bearbeitet: Wald: Gianluca Congi, <a href="https://www.inaturalist.org/observations/291016921">iNaturalist</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.de">CC BY-SA 4.0</a>. '
           'Rotbuche: jamie-aa, <a href="https://www.inaturalist.org/observations/302399720">iNaturalist</a>, <a href="https://creativecommons.org/licenses/by/4.0/deed.de">CC BY 4.0</a>. '
           'Blatt: Gerd Eichmann, <a href="https://commons.wikimedia.org/wiki/File:Baden-Baden-Fagus_sylvatica-34-Rot-Buche-Blatt-2012-gje.jpg">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.de">CC BY-SA 4.0</a>. Der Film steht unter CC BY-SA 4.0. '
           'Formen der Eiweiße: <a href="https://www.rcsb.org/">Protein Data Bank</a>, frei nutzbar (CC0), Einträge 5XNL, 5L8R (Erbse), 6RQF, 6FKF, 1RCX, 1AG6 (Spinat).')


def aufgabe(niveau, titel, frage, loesung):
    return '<div class="aufgabe"><p><b>Aufgabe</b> <span class="niveau" title="Niveau: %s">%s</span></p><p>%s</p><details class="loesung"><summary>Lösung zeigen</summary><p>%s</p></details></div>' % (titel, niveau, frage, loesung)


aufg = (aufgabe("●○○", "Mindest", "<b>Beschreibe</b> den Weg im Film vom Wald bis zum Atom. Nutze die Wörter Baum, Blatt, Zelle, Chloroplast, Molekül und Atom. Du kannst so beginnen: „Im Wald steht ein Baum. Am Baum …“", "Im Wald steht ein Baum. Am Baum hängt ein Blatt. Das Blatt besteht aus vielen Zellen. In der Zelle liegt ein Chloroplast. Im Chloroplasten ist das Molekül Chlorophyll. In der Mitte vom Molekül sitzt ein Magnesium-Atom.")
        + aufgabe("●●○", "Regel", "<b>Berechne</b>: Eine Reihe aus Zellen ist 1 cm lang. Jede Zelle ist 0,05 mm lang. Wie viele Zellen liegen in der Reihe?", "1 cm sind 10 mm. 10 mm : 0,05 mm = 200. In der Reihe liegen 200 Zellen.")
        + aufgabe("●●●", "Erweiterung", "<b>Beurteile</b> die Aussage: „Ein Baum lebt. Also leben auch seine Atome.“", "Die Aussage stimmt nicht. Die Zelle ist der kleinste Teil, der selbst lebt. Sie hat Stoffwechsel und kann sich teilen. Ein Chloroplast, ein Molekül und ein Atom leben allein nicht. Erst viele Teile zusammen bilden eine lebende Zelle."))
haupt = '''<main id="inhalt">
<section class="titel rahmen" aria-labelledby="h-film">
  <p class="klein neben"><a href="../../biologie/">Biologie</a>, Klasse 7 und 8, Zelle, Film zum Anschauen</p>
  <div class="titel-text"><div><h1 id="h-film">Was steckt alles in einem Wald?</h1><p class="lead" style="margin-top:1.25rem">Reise vom Wald bis in ein Atom. Achte auf die Bildbreite unten links. Sie zeigt, wie klein alles wird.</p></div></div>
</section>
<section class="abschnitt rahmen" aria-label="Film und Aufgaben"><figure class="bfilm hell" id="film-wald-atom" data-ton data-ende="%(b)s-ende.webp"><div class="bfilm-bild"><video muted playsinline preload="metadata" controls poster="%(b)s-start.webp" width="1280" height="720" aria-label="%(alt)s"><source src="%(b)s.webm" type="video/webm"><source src="%(b)s.mp4" type="video/mp4"></video>%(namen)s<span class="bfilm-mass" data-mass="%(mass)s" hidden></span></div><div class="bfilm-steuer" hidden><button type="button" class="knopf voll">Abspielen</button><div class="regler"><label for="film-wald-atom-zeit"><b>Selbst steuern</b> <span class="bfilm-stand klein neben"></span></label><input type="range" id="film-wald-atom-zeit" min="0" max="1000" step="1" value="0"></div></div><div class="bfilm-stufen" role="group" aria-label="Zu einer Stufe springen" hidden>%(sprung)s</div><figcaption class="bildzeile">Wald, Baum und Blatt sind echte Fotos. Ab der Zelle sind die Bilder am Computer gezeichnet, nach dem Vorbild echter Mikroskopbilder. Vereinfacht: Das Elektronenmikroskop zeigt keine Farben, ein Stapel ist nachträglich grün gefärbt. Die Farben von Eiweißen, Molekül und Atom sind ausgedacht. In der Membran ist jede kleine Kugel vorn im Bild ein Atom. Die Form der Eiweiße haben Forschende gemessen. Wo die Eiweiße in der Membran sitzen, ist ausgedacht. Der Atomkern ist am Anfang als Punkt markiert, der viel zu groß ist. Erst am Ende stimmt die Größe. Der Ton ist am Computer berechnet.<br>%(quellen)s</figcaption></figure><div class="erd-raster"><div>%(aufg)s<p class="klein neben bfilm-weiter">Weiter: <a href="../../biologie/klasse-7/zelle/zelle-zum-organismus/">Von der Zelle zum Organismus</a> · <a href="../fotosynthese/">Film: Was macht das Blatt mit dem Licht?</a></p></div><div><ol class="f-fragen bfilm-liste">%(liste)s</ol><p class="klein"><b>So klein ist das:</b> 1 nm heißt 1 Nanometer. 1 mm hat 1&nbsp;000&nbsp;000&nbsp;nm. Stell dir ein Atom so groß wie das Berliner Olympiastadion vor (300 m). Dann ist der Atomkern so groß wie eine Erbse.</p></div></div></section>
<p class="rahmen klein neben">Alle Filme: <a href="../">Filme zum Anschauen</a></p>
</main>''' % dict(b=BILD, quellen=QUELLEN, alt=ALT, namen="".join(namen), mass=";".join("%s,%.2f" % (z(t), m) for t, m in glatt), sprung=sprung, aufg=aufg, liste=liste)
s = open(os.path.join(W, "filme", "fotosynthese", "index.html"), encoding="utf-8").read()
s = re.sub(r'<main id="inhalt">.*?</main>', lambda m: haupt, s, flags=re.S)
s = s.replace("<title>Was macht das Blatt mit dem Licht?</title>", "<title>Was steckt alles in einem Wald?</title>").replace('content="Reise in ein Blatt. Schau genau hin, was sich ändert, wenn das Licht kommt."', 'content="Film: Reise vom Wald über Baum, Blatt, Zelle, Chloroplast, Membran und Molekül bis in ein Atom."')
os.makedirs(os.path.join(W, "filme", "wald-atom"), exist_ok=True); open(os.path.join(W, "filme", "wald-atom", "index.html"), "w", encoding="utf-8").write(s)
