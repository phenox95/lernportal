#!/usr/bin/env python3
"""Baut ein Lernmodul im Garden-Stil.
Vorlage: Bio 9, Nervensystem, Lernmodul „Die Nervenzelle: Bau und Funktion“ (biologie/klasse-9/nervensystem/nervenzelle/).
Die drei Zeichnungen und die Erklärungen der Teile kommen aus der echten Seite; ihre Farben laufen über Token aus garden.css.
Aufgaben, Niveaus und Operatoren wie im Original. Lösungen gibt es nur über „Prüfen“ bei den Tippaufgaben.

    python3 entwuerfe/konzept-5-garden/werkzeug/lernmodul.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import e, FUSS, ENTWURF, REPO  # noqa: E402

PFAD = "biologie/klasse-9/nervensystem/nervenzelle/"
quelle = open(os.path.join(REPO, PFAD, "index.html"), encoding="utf-8").read()
svgs = re.findall(r"<svg.*?</svg>", quelle, re.S)


def faerben(svg):
    svg = re.sub(r"var\(--lm-([a-z-]+)\)", r"var(--color-lm-\1)", svg)
    svg = svg.replace("var(--lp-akzent)", "var(--color-accent)").replace("var(--lp-text)", "var(--color-ink)")
    svg = re.sub(r"\s*<!--.*?-->", "", svg)
    return re.sub(r"\n\s+", "", svg)


IMPULS, M1, M3 = (faerben(s) for s in svgs[:3])
M1 = M1.replace('<g class="lm-teil"', '<g class="lm-g-teil"').replace('class="lm-tap"', 'class="lm-g-tap"')
TEILE = re.findall(r'<li data-teil="([a-z]+)" data-name="([^"]+)" data-silben="([^"]+)">([^<]+)</li>', quelle)


def niveau(n):
    return '<span class="lm-g-niveau" title="Niveau %s">%s</span>' % (("Mindest", "Regel", "Erweiterung")[n - 1], "●" * n + "○" * (3 - n))


def aufgabe(nr, n, inhalt):
    return ('<section class="lm-g-aufgabe" aria-labelledby="a%d"><p class="lm-g-kopf"><b id="a%d">Aufgabe %d</b>%s</p>%s</section>'
            % (nr, nr, nr, niveau(n), inhalt))


def bausteine(*s):
    return '<div class="lm-g-hilfe"><p class="lm-g-hilfe-titel">Satzbausteine</p><ul>' + "".join("<li>%s</li>" % e(x) for x in s) + "</ul></div>"


def schreib(nr, zeilen=5):
    return ('<label class="vh" for="schreib%d">Schreibraum für Aufgabe %d</label><textarea class="lm-g-schreib" id="schreib%d" rows="%d" data-merken></textarea>'
            % (nr, nr, nr, zeilen))


def material(nr, titel, inhalt, quelle_text, breit=False):
    return ('<figure class="lm-g-material%s" aria-labelledby="m%d"><p class="lm-g-mkopf"><b id="m%d">M%d</b> %s</p>%s<figcaption>%s</figcaption></figure>'
            % (" breit" if breit else "", nr, nr, nr, e(titel), inhalt, quelle_text))


ZUORDNEN = [("dendrit", "Dendriten", "nimmt Signale von anderen Zellen auf"),
            ("zellkoerper", "Zellkörper", "sammelt die Signale und hält die Zelle am Leben"),
            ("axon", "Axon", "leitet das Signal über weite Strecken"),
            ("myelin", "Myelinscheide", "isoliert das Axon, damit das Signal schneller läuft"),
            ("endknoepfchen", "Endknöpfchen", "gibt das Signal an die nächste Zelle weiter")]
REIHE = ["Dendriten", "Zellkörper", "Axon", "Endknöpfchen"]
JN = [("Die Zelle hat einen oder mehrere Zellkerne.", "ja ja ja"),
      ("Die Zelle hat lange Fortsätze, die sich verzweigen.", "ja nein nein"),
      ("Die Zelle kann sich zusammenziehen.", "nein ja nein"),
      ("Die Zellen liegen dicht an dicht und bilden eine Schutzschicht.", "nein nein ja"),
      ("Die Zelle gibt Signale an andere Zellen weiter.", "ja nein nein")]
WORT = [("Den-dri-ten", "Dendriten"), ("Zell-kör-per", "Zellkörper"), ("So-ma", "Soma"), ("Zell-kern", "Zellkern"), ("A-xon", "Axon"),
        ("My-e-lin-schei-de", "Myelinscheide"), ("Schnür-ring", "Schnürring"), ("End-knöpf-chen", "Endknöpfchen")]

teile_knoepfe = "".join('<li><button type="button" class="lm-g-teilknopf" data-teil="%s" aria-pressed="false">%s</button></li>' % (t, e(n.split(" (")[0])) for t, n, s, x in TEILE)
teile_daten = "".join('<li data-teil="%s" data-name="%s" data-silben="%s">%s</li>' % (t, e(n), e(s), e(x)) for t, n, s, x in TEILE)
karten = "".join('<button type="button" class="lm-g-karte" data-ziel="%s" aria-pressed="false">%s</button>' % (z, e(t)) for z, n, t in ZUORDNEN)
felder = "".join('<li class="lm-g-feld" data-feld="%s"><button type="button" class="lm-g-ziel">%s</button><span class="lm-g-inhalt" aria-live="polite"></span><span class="lm-g-check"></span></li>' % (z, e(n)) for z, n, t in ZUORDNEN)
reihe = "".join('<button type="button" class="lm-g-karte" data-pos="%d">%s</button>' % (i + 1, e(t)) for i, t in enumerate(REIHE))
jn = "".join('<tr><th scope="row">%s</th>%s</tr>' % (e(m), "".join('<td><button type="button" class="lm-g-jn" data-ok="%s" aria-label="%s, %s: noch offen">?</button></td>' % (ok, e(m.rstrip(".")), z) for ok, z in zip(o.split(), ("Nervenzelle", "Muskelzelle", "Hautzelle")))) for m, o in JN)
wort = "".join("<li><b>%s</b><span>%s</span></li>" % (e(w), e(s)) for s, w in WORT)

QUELLE_EIGEN = "Eigene, vereinfachte Zeichnung aus dem Lernportal, nicht maßstabsgetreu, CC BY 4.0."

SEITE = bauen.kopf("Die Nervenzelle: Lernmodul Biologie Klasse 9", "Lernmodul Nervensystem: Bau und Funktion der Nervenzelle. Zum Antippen, Ordnen und Prüfen.", "bio") + """
<main id="inhalt" class="lm-g-seite" data-modul="nervenzelle">
<section class="titel rahmen" aria-labelledby="h-lm">
  <p class="klein neben"><a href="biologie.html">Biologie</a>, Klasse 9, Lernmodul im Thema Nervensystem</p>
  <div class="titel-text">
    <div><h1 id="h-lm">Die Nervenzelle</h1>
      <p class="lead" style="margin-top:1.25rem">Eine einzige Zelle reicht vom Rücken bis in den Fuß. Wie ist sie gebaut?</p></div>
    <div class="lm-g-legende"><p><b>So arbeitest du</b></p>
      <p class="klein">Jede Aufgabe hat ein Niveau: ●○○ Mindest, ●●○ Regel, ●●● Erweiterung. Du darfst dir alle Texte vorlesen lassen.</p></div>
  </div>
</section>

<section class="abschnitt rahmen lm-g-zwei" aria-labelledby="h-imp">
  <div><p class="lm-g-phase">Impuls</p><h2 id="h-imp">Eine Zelle, einen Meter lang</h2>
    <p>Die meisten Zellen in deinem Körper sind winzig. Sie sind nur 0,01 bis 0,1 mm groß.</p>
    <p>Im Rückenmark liegt der Zellkörper einer Nervenzelle. Ihr Fortsatz reicht bis zu einem Muskel im Fuß.</p>
    <p><b>Diese eine Zelle kann bis zu 1 Meter lang sein.</b></p>
    <div class="lm-g-frage"><label for="klassenfrage"><b>Unsere Frage für heute</b></label>
      <p class="klein neben">Schreibe die Frage auf, die ihr in der Klasse gefunden habt.</p>
      <textarea class="lm-g-schreib" id="klassenfrage" rows="2" data-merken></textarea></div>
  </div>
  <figure class="lm-g-impuls">""" + IMPULS + """<figcaption>Eigener Text und eigene Zeichnung, CC BY 4.0.</figcaption></figure>
</section>

<section class="abschnitt rahmen" aria-labelledby="h-bau">
  <div class="abschnitt-kopf"><h2 id="h-bau">Bau der Nervenzelle</h2><p class="mass">Tippe die Teile an. Unten erscheint, was sie tun.</p></div>
  """ + material(1, "Abbildung: Bau einer Nervenzelle",
                 '<div class="lm-g-entdecken" data-entdecken><div class="lm-g-bild">' + M1 + '</div>'
                 '<div class="lm-g-unter"><div class="lm-g-info" aria-live="polite"><p class="klein neben">Tippe auf ein Teil der Zeichnung oder auf einen Namen.</p></div>'
                 '<div><ul class="lm-g-teilknoepfe" aria-label="Teile der Nervenzelle">' + teile_knoepfe + '</ul><p class="lm-g-zaehler klein neben" aria-live="polite"></p></div></div>'
                 '<ul class="lm-g-daten" hidden>' + teile_daten + '</ul></div>', QUELLE_EIGEN, breit=True) + """
  <div class="lm-g-aufgaben">
  """ + aufgabe(1, 1, '<p class="lm-g-auftrag"><b>Beschreibe</b> den Bau der Nervenzelle. Tippe dazu in M1 alle Teile an. Beschreibe danach drei Teile in eigenen Worten.</p>'
                + bausteine("Das Teil heißt …", "Es liegt …", "Es hat die Aufgabe, …") + schreib(1)) + """
  """ + aufgabe(2, 2, '<div data-zuordnen><p class="lm-g-auftrag">a) <b>Ordne</b> jedem Teil seine Aufgabe zu.</p>'
                '<p class="klein neben">Tippe eine Aufgabe an. Tippe dann auf das passende Teil. Ein volles Feld antippen leert es.</p>'
                '<div class="lm-g-vorrat">' + karten + '</div><ul class="lm-g-felder">' + felder + '</ul>'
                '<p class="lm-g-leiste"><button type="button" class="knopf voll" data-pruefen>Prüfen</button><button type="button" class="knopf" data-neu>Neu mischen</button></p><p class="lm-g-rm" aria-live="polite"></p></div>'
                '<div data-reihe><p class="lm-g-auftrag">b) <b>Ordne</b> die Teile in der Reihenfolge, in der das Signal durch die Nervenzelle läuft.</p>'
                '<p class="klein neben">Tippe die Teile nacheinander an. Ein Teil in der Kette antippen nimmt es wieder heraus.</p>'
                '<div class="lm-g-vorrat">' + reihe + '</div><ol class="lm-g-kette" aria-label="Weg des Signals"></ol>'
                '<p class="lm-g-leiste"><button type="button" class="knopf voll" data-pruefen>Prüfen</button><button type="button" class="knopf" data-neu>Neu mischen</button></p><p class="lm-g-rm" aria-live="polite"></p></div>') + """
  </div>
</section>

<section class="abschnitt rahmen" aria-labelledby="h-foto">
  <div class="abschnitt-kopf"><h2 id="h-foto">Zeichnung und Foto</h2><p class="mass">So sieht eine echte Nervenzelle unter dem Mikroskop aus.</p></div>
  <div class="lm-g-zwei">
  """ + material(2, "Foto: Eine echte Nervenzelle unter dem Mikroskop",
                 '<img class="lm-g-foto" src="bilder/nervenzelle-mikroskop.webp" width="640" height="480" loading="lazy" alt="Mikroskop-Foto auf hellem Grund. In der Mitte links liegt ein dunkler, dreieckiger Zellkörper. Von ihm gehen viele dünne, verzweigte Fortsätze in alle Richtungen ab. Ein dicker Fortsatz läuft lang nach rechts unten. Die Fortsätze haben viele kleine Dornen.">'
                 '<p class="lm-g-mtext">Forschende haben ein dünnes Stück Gehirn mit einem Farbstoff gefärbt. Nur wenige Nervenzellen nehmen die Farbe an. Sie werden schwarz. So sieht man eine einzelne Nervenzelle mit ihren Fortsätzen.</p>',
                 'Foto: MethoxyRoxy, <a href="https://commons.wikimedia.org/wiki/File:Pyramidal_hippocampal_neuron_40x.jpg">Wikimedia Commons</a>, CC BY-SA 2.5, verkleinert.') + """
  """ + aufgabe(3, 2, '<ol class="lm-g-teile"><li>a) <b>Benenne</b> im Foto M2 den Zellkörper und die Dendriten. <b>Beschreibe</b>, wo sie liegen.</li>'
                '<li>b) <b>Vergleiche</b> das Foto M2 mit der Zeichnung M1. Nenne zwei Unterschiede.</li>'
                '<li>c) <b>Erkläre</b>, warum man im Unterricht oft eine Zeichnung statt eines Fotos nutzt.</li></ol>'
                '<div class="lm-g-hilfe"><p class="lm-g-hilfe-titel">Tipp</p><p>Achte auf die Farbe, auf die Form der Fortsätze und auf die Teile, die in M1 einen Namen haben.</p></div>'
                + bausteine("Der Zellkörper liegt …", "Im Foto sieht man …, in der Zeichnung …", "Eine Zeichnung zeigt nur …, deshalb …") + schreib(3)) + """
  </div>
</section>

<section class="abschnitt rahmen" aria-labelledby="h-vergleich">
  <div class="abschnitt-kopf"><h2 id="h-vergleich">Drei Zellen im Vergleich</h2><p class="mass">Jede Zelle ist für ihre Aufgabe gebaut.</p></div>
  """ + material(3, "Abbildung und Text: Drei Zellen im Vergleich",
                 '<div class="lm-g-bild">' + M3 + '</div><ul class="lm-g-mliste"><li><b>Muskelzelle:</b> Sie ist lang und hat mehrere Zellkerne. Sie kann sich zusammenziehen. Dann bewegt sich der Muskel.</li>'
                 '<li><b>Hautzellen:</b> Sie liegen dicht an dicht in Schichten. So schützen sie den Körper.</li></ul>', QUELLE_EIGEN, breit=True) + """
  <div class="lm-g-aufgaben">
  """ + aufgabe(4, 2, '<p class="lm-g-auftrag"><b>Vergleiche</b> die Nervenzelle mit der Muskelzelle und den Hautzellen. Nutze M1 und M3. Entscheide in jeder Zeile: ja oder nein.</p>'
                '<p class="klein neben">Tippe ein Feld an: einmal ja, zweimal nein.</p>'
                '<div data-jn><div class="lm-g-scroll" tabindex="0" role="region" aria-label="Tabelle zu Aufgabe 4, seitlich wischbar"><table class="lm-g-tabelle"><thead><tr><th scope="col">Merkmal</th><th scope="col">Nervenzelle</th><th scope="col">Muskelzelle</th><th scope="col">Hautzelle</th></tr></thead><tbody>' + jn + '</tbody></table></div>'
                '<p class="lm-g-leiste"><button type="button" class="knopf voll" data-pruefen>Prüfen</button></p><p class="lm-g-rm" aria-live="polite"></p></div>') + """
  """ + aufgabe(5, 3, '<ol class="lm-g-teile"><li>a) <b>Erkläre</b> mit dem Bau der Nervenzelle, wie ein Signal vom Rückenmark bis zu einem Muskel im Fuß kommt. Nutze die Begriffe Axon, Myelinscheide und Endknöpfchen.</li>'
                '<li>b) <b>Erläutere</b>, was passiert, wenn die Myelinscheide beschädigt ist. Das passiert zum Beispiel bei der Krankheit Multiple Sklerose.</li></ol>'
                + bausteine("Das Axon ist sehr lang. Deshalb …", "Die Myelinscheide sorgt dafür, dass …", "An den Endknöpfchen …", "Wenn die Myelinscheide beschädigt ist, dann …") + schreib(5, 7)) + """
  </div>
</section>

<section class="abschnitt rahmen" aria-labelledby="h-wort">
  <div class="abschnitt-kopf"><h2 id="h-wort">Wortspeicher</h2><p class="mass"><a href="begriffe.html">Alle Begriffe und Üben</a></p></div>
  <ul class="lm-g-wort">""" + wort + """</ul>
  <p class="klein neben">Deine Eingaben bleiben auf diesem Gerät. Sie werden nicht übertragen.</p>
</section>
</main>
<script src="lernmodul.js" defer></script>
""" + FUSS
open(os.path.join(ENTWURF, "lernmodul-nervenzelle.html"), "w", encoding="utf-8").write(SEITE)
print("lernmodul-nervenzelle.html geschrieben, %d Teile in M1." % len(TEILE))
