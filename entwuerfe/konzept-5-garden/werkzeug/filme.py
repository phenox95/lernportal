#!/usr/bin/env python3
"""Setzt die drei Blender-Filme mit Namen, Begriffen und Aufgaben in die Fachseiten (Entwurf 5 Garden).

  Geografie: Jahreszeiten und Tag/Nacht, Plattentektonik im Schnitt
  Biologie:  Synapse

Die Filme entstehen mit werkzeug/blender/<name>-film.py und film_post.py (siehe README im Ordner blender).
Lage der Namen im Bild: werkzeug/filme-pos.json (aus MODUS pos der Blender-Skripte).
Der Block steht zwischen <!-- filme --> und <!-- /filme --> vor „Alle Themenfelder“ und wird bei jedem Lauf ersetzt.

    python3 entwuerfe/konzept-5-garden/werkzeug/filme.py
"""
import html
import json
import os
import re

HIER = os.path.dirname(os.path.abspath(__file__))
ENTWURF = os.path.dirname(HIER)
POS = json.load(open(os.path.join(HIER, "filme-pos.json"), encoding="utf-8"))
e = html.escape
NIV = {1: ("Mindest", "●○○"), 2: ("Regel", "●●○"), 3: ("Erweiterung", "●●●")}


def aufgabe(n, auftrag, loesung):
    return ('<div class="aufgabe"><p><b>Aufgabe</b> <span class="niveau" title="Niveau: %s">%s</span></p><p>%s</p>'
            '<details class="loesung"><summary>Lösung zeigen</summary><p>%s</p></details></div>' % (NIV[n][0], NIV[n][1], auftrag, loesung))


def film(f):
    pos = POS[f["name"]]
    namen = ""
    for nr, (wort, schluessel, von, bis, seite, _) in enumerate(f["namen"], 1):
        x = pos
        for k in schluessel.split("/"):
            x = x[k]
        namen += ('<span class="bfilm-name" data-von="%s"%s data-seite="%s" style="left:%s%%;top:%s%%" aria-hidden="true">'
                  '<i></i><b><span class="bfilm-nr">%d</span>%s</b></span>' % (von, ' data-bis="%s"' % bis if bis else "", seite, x[0], x[1], nr, e(wort)))
    pfad = "bilder/filme/" + f["name"]
    begriffe = "".join('<li><span class="f-nr">%d</span><div><h3>%s</h3><p>%s</p></div></li>' % (nr, e(w), t)
                       for nr, (w, _, _, _, _, t) in enumerate(f["namen"], 1) if t)
    return (
        '<section class="abschnitt rahmen" aria-labelledby="h-%s"><div class="abschnitt-kopf"><h2 id="h-%s">%s</h2><p class="mass">%s</p></div>'
        '<figure class="bfilm" id="film-%s" data-ende="%s-ende.webp"><div class="bfilm-bild">'
        '<video muted playsinline preload="metadata" controls poster="%s-start.webp" width="960" height="540" aria-label="%s">'
        '<source src="%s.webm" type="video/webm"><source src="%s.mp4" type="video/mp4"></video>%s</div>'
        '<div class="bfilm-steuer" hidden><button type="button" class="knopf voll">Abspielen</button>'
        '<div class="regler"><label for="film-%s-zeit"><b>Selbst steuern</b> <span class="bfilm-stand klein neben"></span></label>'
        '<input type="range" id="film-%s-zeit" min="0" max="1000" step="1" value="0"></div></div>'
        '<figcaption class="bildzeile">%s</figcaption></figure>'
        '<div class="erd-raster"><div>%s%s</div><ol class="f-fragen bfilm-liste">%s</ol></div></section>'
        % (f["name"], f["name"], f["titel"], f["mass"], f["name"], pfad, pfad, e(f["alt"]), pfad, pfad, namen,
           f["name"], f["name"], f["quelle"], "".join(aufgabe(*a) for a in f["aufgaben"]), f.get("weiter", ""), begriffe))


# (Name, Schlüssel in filme-pos.json, sichtbar ab s, bis s, Seite des Schilds, Erklärung in der Liste)
JAHRESZEITEN = {
    "name": "jahreszeiten",
    "titel": "Warum gibt es Jahreszeiten?",
    "mass": "Die Erde läuft in einem Jahr einmal um die Sonne. Dabei dreht sie sich. Achte auf die Erdachse.",
    "alt": "Film ohne Ton: Die Erde läuft auf ihrer Bahn um die Sonne und dreht sich dabei. Die Erdachse ist schräg und zeigt immer in dieselbe Richtung. "
           "Am 21. Juni ist der Nordpol zur Sonne geneigt, am 21. Dezember von der Sonne weg. Zum Schluss ist die Erde nah zu sehen: "
           "Eine Hälfte hat Tag, die andere Nacht. Am Nordpol bleibt es hell, am Südpol dunkel.",
    "namen": [
        ("Sonne", "Sonne", 0.3, 10.3, "unten", ""),
        ("21. Juni: Sommer im Norden", "Juni", 2.9, 4.5, "oben", ""),
        ("21. Dezember: Winter im Norden", "Dezember", 7.4, 9.0, "oben", ""),
        ("Erdachse", "Erdachse", 12.2, None, "rechts", "Gedachte Linie durch Nordpol und Südpol. Um sie dreht sich die Erde einmal am Tag. Sie ist um 23,4° schräg."),
        ("Tag", "Tag", 12.4, None, "mitte", "Die Hälfte der Erde, die zur Sonne zeigt, ist hell."),
        ("Nacht", "Nacht", 12.4, None, "mitte", "Die andere Hälfte liegt im Schatten der Erde."),
        ("Äquator", "Äquator", 12.6, None, "unten", "Teilt die Erde in Nordhalbkugel und Südhalbkugel."),
        ("Polartag", "Polartag", 12.8, None, "links", "Die Sonne geht den ganzen Tag nicht unter. Am 21. Juni am Nordpol."),
        ("Polarnacht", "Polarnacht", 12.8, None, "rechts", "Die Sonne geht den ganzen Tag nicht auf. Am 21. Juni am Südpol."),
    ],
    "quelle": "Eigener Film, mit Blender gerendert, ohne Ton. Erdoberfläche: NASA Blue Marble (gemeinfrei). "
              "Größen und Abstände stimmen nicht: Die Sonne ist 109-mal so groß wie die Erde und 150 Millionen km entfernt. Im Film dreht sich die Erde viel seltener als 365-mal.",
    "aufgaben": [
        (1, "<b>Beschreibe</b>, wohin die Erdachse während des ganzen Jahres zeigt.",
         "Die Erdachse ist schräg. Sie zeigt immer in dieselbe Richtung, egal wo die Erde auf ihrer Bahn ist."),
        (2, "<b>Erkläre</b> mit dem Film, warum auf der Nordhalbkugel im Juni Sommer ist.",
         "Im Juni ist die Nordhalbkugel zur Sonne geneigt. Die Sonnenstrahlen treffen steiler auf. Die Tage sind länger als die Nächte. Darum wird es wärmer."),
        (3, "<b>Beurteile</b> die Aussage: „Im Sommer ist es warm, weil die Erde dann näher an der Sonne ist.“",
         "Die Aussage stimmt nicht. Die Erdbahn ist fast ein Kreis. Wenn bei uns Sommer ist, ist auf der Südhalbkugel Winter, bei gleichem Abstand. "
         "Entscheidend ist die schräge Erdachse: Sie bestimmt, wie steil die Sonnenstrahlen auftreffen und wie lang die Tage sind."),
    ],
    "weiter": '<p class="klein neben bfilm-weiter">Weiter: <a href="werkzeug-schatten.html">Wie lang ist dein Schatten?</a> · <a href="werkzeug-weltzeit.html">Wie spät ist es in Tokio?</a></p>',
}

PLATTEN = {
    "name": "platten",
    "titel": "Wo entstehen Vulkane und Erdbeben?",
    "mass": "Ein Schnitt durch die Erde. In der Mitte des Ozeans driften zwei Platten auseinander. Am Rand des Kontinents taucht eine Platte ab.",
    "alt": "Film ohne Ton: Ein Blockbild mit Ozean, Kontinent und Erdmantel. Am Mittelozeanischen Rücken steigt Magma auf, die ozeanischen Platten bewegen sich "
           "auseinander. An der Tiefseerinne taucht die ozeanische Platte unter die kontinentale Platte ab. An der Grenze der Platten leuchtet ein Erdbebenherd auf. "
           "Unter dem Vulkan steigt Magma auf, dann bricht der Vulkan aus.",
    "namen": [
        ("Mittelozeanischer Rücken", "Mittelozeanischer Rücken", 1.8, None, "oben-weit", "Gebirge am Meeresboden. Hier driften zwei Platten auseinander."),
        ("Magma", "Magma", 2.4, None, "links", "Geschmolzenes Gestein. Es steigt auf und wird fest. So entsteht neue ozeanische Platte."),
        ("ozeanische Platte", "Ozeanische Platte", 3.0, None, "unten", "Platte unter dem Ozean. Sie ist dünn und schwer. Die Streifen zeigen das Alter: Am Rücken ist das Gestein jung."),
        ("Erdmantel", "Erdmantel", 3.6, None, "mitte", "Heißes, zähes Gestein unter den Platten. Auf ihm bewegen sich die Platten, wenige Zentimeter im Jahr."),
        ("Tiefseerinne", "Tiefseerinne", 4.4, None, "oben", "Hier taucht die ozeanische Platte unter die kontinentale Platte ab (Subduktion)."),
        ("kontinentale Platte", "Kontinentale Platte", 5.0, None, "unten", "Platte mit dem Festland. Sie ist dick und leichter als die ozeanische Platte."),
        ("Erdbebenherd", "Erdbebenherd", 6.3, None, "rechts", "Ort in der Tiefe, an dem das Gestein ruckartig bricht. Von hier laufen die Erdbebenwellen los."),
        ("Vulkan", "Vulkan", 9.0, None, "links", "Hier tritt Magma an die Oberfläche. Es kommt aus der Tiefe über der abtauchenden Platte."),
    ],
    "quelle": "Eigener Film, mit Blender gerendert, ohne Ton. Stark vereinfacht: Die Platten sind in echt viel dünner, der Vulkan viel kleiner. "
              "Die Bewegung ist millionenfach schneller als in echt.",
    "aufgaben": [
        (1, "<b>Beschreibe</b>, wie sich die ozeanischen Platten am Mittelozeanischen Rücken bewegen.",
         "Die beiden ozeanischen Platten bewegen sich voneinander weg. In den Spalt steigt Magma. Es wird fest und bildet neue ozeanische Platte."),
        (2, "<b>Erkläre</b>, wie an der Tiefseerinne ein Vulkan entsteht.",
         "Die schwere ozeanische Platte taucht unter die leichtere kontinentale Platte ab. In der Tiefe wird es heiß und Gestein schmilzt. "
         "Das Magma steigt auf und bricht am Vulkan aus."),
        (3, "<b>Begründe</b>, warum es dort, wo eine Platte abtaucht, oft Erdbeben gibt.",
         "Die Platten reiben aneinander und verhaken sich. Dabei baut sich Spannung auf. Wenn sich die Spannung plötzlich löst, bricht das Gestein ruckartig. "
         "Der Ort in der Tiefe ist der Erdbebenherd."),
    ],
    "weiter": '<p class="klein neben bfilm-weiter">Weiter: <a href="werkzeug-erdbebenkarte.html">Wo bebt die Erde?</a> · <a href="werkzeug-seismograph.html">Handy als Seismograf</a></p>',
}

SYNAPSE = {
    "name": "synapse",
    "titel": "Wie kommt ein Signal über den Spalt?",
    "mass": "Zwischen zwei Nervenzellen liegt ein Spalt. Schau zu, wie das Signal trotzdem weiterkommt.",
    "alt": "Film ohne Ton: Ein elektrisches Signal läuft als Lichtband das Axon entlang bis zum Endknöpfchen. Das Endknöpfchen ist aufgeschnitten. "
           "Bläschen wandern zur Membran und verschmelzen mit ihr. Transmitter wandern über den synaptischen Spalt und docken an Rezeptoren der nächsten Zelle an. "
           "Die Rezeptoren leuchten grün, in der nächsten Zelle entsteht ein neues Signal.",
    "namen": [
        ("Axon", "weit/Axon", 0.5, 3.0, "oben", "Langer Fortsatz der Nervenzelle. Er leitet das elektrische Signal weiter."),
        ("Endknöpfchen", "nah/Endknöpfchen", 5.2, None, "oben", "Verdicktes Ende des Axons. Hier kommt das Signal an."),
        ("Bläschen", "nah/Bläschen", 5.6, None, "links", "Kleine Kugeln im Endknöpfchen. In ihnen sind Transmitter gespeichert."),
        ("synaptischer Spalt", "nah/Synaptischer Spalt", 7.0, None, "unten", "Schmaler Spalt zwischen Endknöpfchen und nächster Zelle. Das elektrische Signal kann ihn nicht überspringen."),
        ("Transmitter", "nah/Transmitter", 7.6, None, "oben", "Botenstoffe. Sie wandern über den synaptischen Spalt."),
        ("Rezeptor", "nah/Rezeptor", 9.0, None, "rechts", "Andockstelle an der nächsten Zelle. Ein Transmitter passt wie ein Schlüssel ins Schloss."),
        ("nächste Zelle", "nah/Nächste Zelle", 10.0, None, "oben", "Hier entsteht ein neues elektrisches Signal."),
    ],
    "quelle": "Eigener Film, mit Blender gerendert, ohne Ton. Das Endknöpfchen ist vorn aufgeschnitten. Stark vereinfacht: "
              "Der synaptische Spalt ist in echt nur etwa 20 nm breit, und es gibt viel mehr Bläschen und Transmitter.",
    "aufgaben": [
        (1, "<b>Beschreibe</b>, was mit den Bläschen passiert, wenn das Signal am Endknöpfchen ankommt.",
         "Die Bläschen wandern zur Membran und verschmelzen mit ihr. Dabei geben sie Transmitter in den synaptischen Spalt ab."),
        (2, "<b>Erkläre</b>, wie das Signal über den synaptischen Spalt kommt.",
         "Das elektrische Signal kann nicht über den synaptischen Spalt springen. Die Transmitter wandern über den Spalt und docken an Rezeptoren der nächsten Zelle an. "
         "Dort entsteht ein neues elektrisches Signal."),
        (3, "<b>Beurteile</b> die Aussage: „Das Signal springt wie ein Funke über den Spalt.“",
         "Die Aussage stimmt nicht. Über den synaptischen Spalt wandern Transmitter, also Stoffe. Ein Funke wäre elektrisch. "
         "Erst in der nächsten Zelle entsteht wieder ein elektrisches Signal."),
    ],
    "weiter": '<p class="klein neben bfilm-weiter">Weiter: <a href="uebung-b9-nervensystem-synapse.html">Synapse im Modell: Signal senden, Stoff X testen</a></p>',
}


def einsetzen(datei, filme):
    pfad = os.path.join(ENTWURF, datei)
    t = open(pfad, encoding="utf-8").read()
    t = re.sub(r"<!-- filme -->.*?<!-- /filme -->\n", "", t, flags=re.S)
    filme = [f for f in filme if os.path.exists(os.path.join(ENTWURF, "bilder/filme/%s.mp4" % f["name"]))]
    if not filme:
        open(pfad, "w", encoding="utf-8").write(t)
        print(datei, "ohne Filme")
        return
    block = "<!-- filme -->\n" + "".join(film(f) for f in filme) + '<script src="film.js" defer></script>\n<!-- /filme -->\n'
    anker = '<section class="abschnitt rahmen ohne-linie" aria-labelledby="h-themen">'
    assert anker in t, datei
    t = t.replace(anker, block + anker, 1)
    open(pfad, "w", encoding="utf-8").write(t)
    print(datei, "ok")


einsetzen("geografie.html", [JAHRESZEITEN, PLATTEN])
einsetzen("biologie.html", [SYNAPSE])
