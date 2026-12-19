#!/usr/bin/env python3
"""Baut eine Stundenseite und ihre Präsentation im Garden-Stil.
Vorlage: Bio 9, Gesundheit und Krankheit, Stunde 5 „Allergie“ (biologie/klasse-9/gesundheit/allergie/).
Inhalt, Aufgaben und Ablauf kommen aus der echten Präsentation; die Zeichnungen sind neu gezeichnet und
nutzen nur Farb-Token aus garden.css. Begriffe kommen aus dem Block lp-spiel-daten der echten Präsentation.

    python3 entwuerfe/konzept-5-garden/werkzeug/stunde.py
"""
import json
import os
import random
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import e, FUSS, ENTWURF, REPO, PORTAL  # noqa: E402

PFAD = "biologie/klasse-9/gesundheit/allergie/"
quelle = open(os.path.join(REPO, PFAD, "praesentation/index.html"), encoding="utf-8").read()
spiel = json.loads(re.search(r'id="lp-spiel-daten"[^>]*>(.*?)</script>', quelle, re.S).group(1))
PAARE = spiel["paare"]

ABLAUF = [  # Phase, Minuten, was du tust (für die Stundenseite)
    ("Do Now", 3, "Du wiederholst still, wie eine Impfung schützt."),
    ("Impuls", 2, "Zwei Menschen liegen auf derselben Wiese. Nur einer hat Beschwerden."),
    ("Fragen", 3, "Ihr sammelt Fragen und wählt eure Frage für heute."),
    ("Erarbeitung I", 12, "Du liest M1 und beschreibst den Ablauf einer Allergie."),
    ("Sicherung", 4, "Ihr baut den Ablauf am Board Schritt für Schritt auf."),
    ("Üben", 3, "Du beschriftest die Zeichnung zur Allergie."),
    ("Erarbeitung II", 10, "Du beurteilst, ob Familie Tran eine Katze nehmen sollte."),
    ("Sicherung", 5, "Die Klasse stimmt ab und begründet mit Kriterien."),
    ("Reflexion", 3, "Ihr beantwortet eure Frage und schätzt euch selbst ein."),
]

random.seed(7)
pollen = "".join('<circle class="pr-pollen" cx="%d" cy="%d" r="%.1f" style="-webkit-animation-delay:%.2fs;animation-delay:%.2fs;--dx:%dpx;--dy:%dpx"/>'
                 % (random.randint(20, 680), random.randint(30, 250), random.uniform(2.6, 4.8), d, d, random.randint(-40, 40), random.randint(-24, 24))
                 for d in [random.uniform(0, 2.5) for _ in range(54)])


def liegend(x, name):
    """Liegende Person von der Seite: Kopf links, Arm unter dem Kopf, Beine angewinkelt."""
    return ('<g transform="translate(%d 0)">'
            '<path class="f-hose" d="M96 296 L142 280 L178 300 L172 308 L140 292 L100 308Z"/>'
            '<path class="f-shirt" d="M18 286 Q24 278 40 278 L100 280 Q106 296 100 308 L36 308 Q20 306 18 296Z"/>'
            '<path class="f-arm-rand" d="M30 282 Q6 262 -6 280 Q-8 290 2 292"/><path class="f-arm" d="M30 282 Q6 262 -6 280 Q-8 290 2 292"/>'
            '<circle class="f-haut" cx="4" cy="290" r="17"/>'
            '<path class="f-haar" d="M-12 284 Q-6 268 12 272 Q4 276 0 286Z"/>'
            '<text x="80" y="345" text-anchor="middle">%s</text></g>' % (x, name))


rw = random.Random(9)


def bueschel(x, y, h, n=5):
    """Grasbüschel, schwingt im Wind (Ursprung unten)."""
    return ('<g class="pr-halm" style="-webkit-animation-delay:-%.1fs;animation-delay:-%.1fs">' % ((x % 7) / 2, (x % 7) / 2) +
            "".join('<path d="M%.0f %.0f q%.0f -%.0f %.0f -%.0f"/>' % (x + i * 3 - n, y, (i - n / 2) * 2.5, h * 0.6, (i - n / 2) * 5, h * (0.7 + rw.random() * 0.4)) for i in range(n)) + '</g>')


def blume(x, y, h, art):
    kopf = ('<circle class="f-bluete" cx="%d" cy="%d" r="8"/><circle class="f-mitte" cx="%d" cy="%d" r="3"/>' % (x, y - h, x, y - h) if art == 0 else
            '<circle class="f-bluete2" cx="%d" cy="%d" r="7"/>' % (x, y - h) if art == 1 else
            ''.join('<ellipse class="f-weiss" cx="%d" cy="%d" rx="7" ry="3" transform="rotate(%d %d %d)"/>' % (x, y - h, w, x, y - h) for w in (0, 45, 90, 135)) + '<circle class="f-bluete2" cx="%d" cy="%d" r="3"/>' % (x, y - h))
    return '<path class="s-stiel1" d="M%d %d q2 -%d 0 -%d"/>' % (x, y, h // 2, h) + kopf


def aehre(x, y, h):
    return '<path class="s-stiel1" d="M%d %d q3 -%d 2 -%d"/><ellipse class="f-aehre" cx="%d" cy="%d" rx="3.5" ry="11"/>' % (x, y, h // 2, h, x + 2, y - h - 8)


hinten = "".join(bueschel(rw.uniform(0, 700), rw.uniform(222, 238), rw.uniform(10, 16), 4) for _ in range(30))
mitte = "".join(blume(rw.uniform(10, 690), rw.uniform(250, 268), rw.randint(18, 30), rw.randint(0, 2)) for _ in range(16))
aehren = "".join(aehre(x, rw.uniform(262, 276), rw.randint(40, 56)) for x in (30, 92, 268, 336, 470, 548, 650))
vorne = "".join(bueschel(rw.uniform(0, 700), rw.uniform(348, 362), rw.uniform(18, 32), 6) for _ in range(26))
schub = "".join('<circle class="pr-pollen pr-schub" cx="%d" cy="%d" r="%.1f" style="-webkit-animation-delay:%.2fs;animation-delay:%.2fs;--dx:%dpx;--dy:%dpx"/>'
                % (ax + 2, rw.uniform(200, 225), rw.uniform(2.2, 3.6), d, d, rw.randint(30, 110), rw.randint(-120, -40))
                for ax in (30, 92, 268, 336, 470, 548, 650) for d in [rw.uniform(0, 3) for _ in range(4)])
WIESE = ('<svg class="pr-wiese" viewBox="0 0 700 360" role="img" aria-label="Eigene Zeichnung: Blühende Wiese mit Gräsern und Blumen. Aus den Gräsern steigen Pollen auf und fliegen durch die Luft. Tarek und Linh liegen nebeneinander im Gras.">'
         '<defs><linearGradient id="g-himmel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="st-himmel-oben"/><stop offset="1" class="st-himmel-unten"/></linearGradient></defs>'
         '<rect fill="url(#g-himmel)" width="700" height="360"/>'
         '<circle class="f-sonne" cx="610" cy="62" r="30"/>'
         '<path class="f-ferne" d="M0 214 Q120 186 260 204 T520 196 T700 206 V360 H0Z"/>'
         '<path class="f-huegel" d="M0 236 Q160 214 330 230 T700 222 V360 H0Z"/>'
         '<g class="s-halm">' + hinten + '</g>'
         '<path class="f-wiese" d="M0 268 Q200 252 380 264 T700 258 V360 H0Z"/>'
         + mitte + aehren + liegend(150, "") + liegend(410, "") +
         '<g class="s-halm s-halm-vorne">' + vorne + '</g>'
         + "".join('<rect class="t-name-bg" x="%d" y="318" width="76" height="32"/><text class="t-name" x="%d" y="342" text-anchor="middle">%s</text>' % (x - 38, x, n) for x, n in ((230, "Tarek"), (490, "Linh"))) +
         '<g class="f-pollen">' + pollen + schub + '</g></svg>')

# Impuls als Blender-Film (werkzeug/blender/wiese.py); die gezeichnete WIESE bleibt als Ersatz im Quelltext
ANTI = '<path d="M0 0 V-26 M0 -26 L-13 -42 M0 -26 L13 -42"/>'
hist = "".join('<circle class="pr-hist" cx="300" cy="230" r="7" style="--tx:%dpx;--ty:%dpx;-webkit-animation-delay:%.2fs;animation-delay:%.2fs"/>' % (tx, ty, d, d)
               for tx, ty, d in [(239, 35, .03), (241, -41, .2), (230, 68, .29), (247, -55, .21), (228, -39, .32), (248, -40, .1), (247, 0, .55), (247, -38, .49), (222, 54, .38)])
KOERNER = [(291, 206), (188, 266), (312, 223), (319, 237), (238, 167), (253, 180), (192, 153), (303, 180), (223, 278), (230, 260), (188, 281), (290, 290), (205, 205), (320, 270), (270, 140)]


def nase():
    """Drei Zellen der Nasenschleimhaut mit Kern, Flimmerhärchen rechts und Andockstellen links."""
    z = ""
    for i, y in enumerate((120, 200, 280)):
        z += '<rect class="f-nase" x="560" y="%d" width="190" height="80"/><ellipse class="f-nkern" cx="660" cy="%d" rx="22" ry="15"/>' % (y, y + 40)
        z += '<path class="s-flimmer" d="' + "".join("M750 %d q14 -4 22 4 " % (y + 10 + k * 14) for k in range(5)) + '"/>'
    z += "".join('<path class="s-dock" d="M560 %d h-14 v-10 M560 %d h-14 v10"/>' % (y, y + 20) for y in (160, 210, 260, 310))
    return z


def mastzelle():
    return ('<circle class="f-mast" cx="250" cy="220" r="120"/><circle class="s-membran" cx="250" cy="220" r="112"/>'
            '<circle class="f-kern" cx="250" cy="220" r="30"/><circle class="f-kernk" cx="258" cy="214" r="8"/>'
            '<g class="f-koern">' + "".join('<circle cx="%d" cy="%d" r="%d"/>' % (x, y, 6 + (x + y) % 3) for x, y in KOERNER) + '</g>')


MAST = ('<svg class="pr-mast" viewBox="0 0 780 430" role="img" aria-label="Eigene Zeichnung: links eine Mastzelle mit Histamin-Körnchen, rechts drei Zellen der Nasenschleimhaut mit Andockstellen. Schritt für Schritt kommen Allergene, Antikörper, gebundene Allergene, Histamin und ein Medikament dazu.">'
        + nase() + '<text x="655" y="395" text-anchor="middle">Zellen in der Nase</text>' + mastzelle() +
        '<text x="250" y="395" text-anchor="middle">Mastzelle</text>'
        '<g class="pr-s pr-s1" data-s="1"><g class="f-allergen"><circle cx="60" cy="60" r="10"/><circle cx="110" cy="40" r="10"/><circle cx="40" cy="120" r="10"/></g><text x="30" y="24" class="t-reiz">Allergen</text></g>'
        '<g class="pr-s pr-s2" data-s="2"><g class="s-anti">' + "".join('<g transform="translate(%d %d) rotate(%d)">%s</g>' % (x, y, r, ANTI) for x, y, r in [(250, 100, 0), (370, 220, 90), (335, 305, 135), (165, 135, -45)]) + '</g><text x="290" y="58">Antikörper</text></g>'
        '<g class="pr-s pr-s3 f-allergen" data-s="3"><circle cx="250" cy="58" r="10"/><circle cx="412" cy="220" r="10"/><circle cx="365" cy="335" r="10"/><circle cx="135" cy="105" r="10"/></g>'
        '<g class="pr-s pr-s4" data-s="4"><g class="f-hist">' + hist + '</g><text x="420" y="110">Histamin</text>'
        '<g class="pr-sym" transform="translate(655 60)"><path class="s-reiz" d="M-30 -30 q10 12 0 24 M0 -38 q10 12 0 24 M30 -30 q10 12 0 24"/><text x="0" y="22" text-anchor="middle" class="t-reiz">Schwellung, Tränen</text></g></g>'
        '<g class="pr-s pr-s5" data-s="5"><g class="f-medi">' + "".join('<rect x="546" y="%d" width="14" height="14"/>' % y for y in (163, 213, 263, 313)) + '</g><text x="470" y="420" class="t-medi">Medikament</text></g>'
        '</svg>')

# Beschriften: dieselbe Zeichnung, alle Teile sichtbar, Nummern statt Namen
FELDER = [  # Nummer, Wort, Silben, Kreis der Nummer, Ziel der Linie
    (1, "Mastzelle", "Mast-zel-le", (90, 395), (168, 300)),
    (2, "Antikörper", "An-ti-kör-per", (340, 20), (264, 84)),
    (3, "Allergen", "Al-ler-gen", (150, 10), (240, 54)),
    (4, "Histamin", "His-ta-min", (470, 345), (480, 258)),
    (5, "Andockstelle", "An-dock-stel-le", (520, 70), (548, 150)),
]
BESCHRIFT = ('<svg class="pr-mast" viewBox="-20 -30 800 460" role="img" aria-label="Eigene Zeichnung zum Beschriften: Mastzelle mit Antikörpern und Allergenen, Histamin, Zellen der Nase mit Andockstellen. Fünf Nummern zeigen mit Linien auf die Teile.">'
             + nase() + mastzelle() +
             '<g class="s-anti">' + "".join('<g transform="translate(%d %d) rotate(%d)">%s</g>' % (x, y, r, ANTI) for x, y, r in [(250, 100, 0), (370, 220, 90), (335, 305, 135), (165, 135, -45)]) + '</g>'
             '<g class="f-allergen"><circle cx="250" cy="58" r="10"/><circle cx="412" cy="220" r="10"/><circle cx="365" cy="335" r="10"/><circle cx="135" cy="105" r="10"/></g>'
             '<g class="f-hist"><circle cx="450" cy="190" r="7"/><circle cx="480" cy="250" r="7"/><circle cx="430" cy="290" r="7"/><circle cx="520" cy="210" r="7"/></g>'
             + "".join('<path class="s-zeiger" d="M%d %d L%d %d"/><circle class="f-marke" cx="%d" cy="%d" r="20"/><text class="t-marke" x="%d" y="%d" text-anchor="middle">%d</text>'
                       % (k[0], k[1], z[0], z[1], k[0], k[1], k[0], k[1] + 8, n) for n, w, si, k, z in FELDER) +
             '</svg>')
rng = random.Random(3)
chips = list(FELDER)
rng.shuffle(chips)
BESCHRIFT_FELDER = ('<ol class="pr-bs-felder">' + "".join('<li><span class="pr-bs-nr">%d</span><button type="button" class="pr-bs-feld" data-wort="%s" aria-label="Feld %d, noch leer">&nbsp;</button><span class="pr-bs-check" aria-live="polite"></span></li>' % (n, e(w), n) for n, w, si, k, z in FELDER) + '</ol>'
                    '<p class="pr-bs-knoepfe"><button type="button" class="knopf" data-bs-pruefen>Prüfen</button><button type="button" class="knopf" data-bs-speicher>Wortspeicher ausblenden</button></p>')
BESCHRIFT_SPEICHER = ('<div class="pr-bs-speicher"><p class="pr-bs-titel">Wortspeicher</p><p class="pr-bs-woerter">' + "".join('<button type="button" class="pr-bs-wort" data-wort="%s" aria-pressed="false">%s</button>' % (e(w), e(si)) for n, w, si, k, z in chips) + '</p></div>')


SCHRITTE = [("Wie kommt das Allergen in den Körper?", "① Erstkontakt", "Das Allergen gelangt in den Körper. Der Körper bildet Antikörper."),
            ("Wo setzen sich die Antikörper fest?", "② Sensibilisierung", "Die Antikörper setzen sich an die Mastzelle. Noch keine Beschwerden."),
            ("Wo bindet das Allergen beim zweiten Kontakt?", "③ Zweitkontakt", "Das Allergen bindet an die Antikörper auf der Mastzelle."),
            ("Wohin wandert das Histamin?", "④ Allergische Reaktion", "Die Mastzelle schüttet Histamin aus. Es dockt an Zellen in Nase und Augen an. Sie schwellen an und tränen."),
            ("Wo muss ein Medikament angreifen?", "⑤ Medikament", "Ein Antihistaminikum besetzt die Andockstellen. Histamin kann nicht mehr wirken.")]
schritte = "".join('<li class="pr-schritt" data-s="%d"><p class="pr-frage">%s</p><p class="pr-antwort"><b>%s:</b> %s</p></li>' % (i + 1, e(f), e(t), e(a)) for i, (f, t, a) in enumerate(SCHRITTE))


def kopfzeile(phase, minuten, form):
    return ('<p class="pr-phase"><span>%s</span><button type="button" class="pr-zeit" data-min="%d" aria-label="%d Minuten. Antippen startet die Uhr.">%d Min.</button><span class="pr-form">%s</span></p>'
            % (e(phase), minuten, minuten, minuten, e(form)))


def wort(t):
    return "".join('<span>%s</span>' % e(x) for x in t)


FOLIEN = [
    '<section class="pr-folie pr-titelfolie" aria-label="Titel"><p class="pr-phase"><span>Biologie, Klasse 9, Stunde 5</span></p><h1>Allergie</h1>'
    '<p class="pr-lead">Gesundheit und Krankheit, Themenfeld 3.5</p></section>',

    '<section class="pr-folie" aria-label="Do Now">' + kopfzeile("Do Now", 3, "allein, still, ins Heft") +
    '<h2>Impfung</h2><p class="pr-auftrag"><span class="pr-nr">1</span><span><b>Erkläre</b> in zwei bis drei Sätzen, warum ein geimpfter Mensch bei der ersten echten Infektion schneller abwehrt.</span></p>'
    '<p class="pr-wort">' + wort(["An-ti-gen", "An-ti-kör-per", "Ge-dächt-nis-zel-le"]) + '</p>'
    '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>'
    '<details class="pr-loesung"><summary>Beispiel zeigen</summary><p>Bei der Impfung lernt das Immunsystem das Antigen eines Erregers kennen. Es bildet Antikörper und Gedächtniszellen. Bei einer echten Infektion erkennen die Gedächtniszellen das Antigen sofort. Deshalb entstehen schnell viele Antikörper.</p></details></section>',

    '<section class="pr-folie pr-impuls" aria-label="Impuls" data-film>' + kopfzeile("Impuls", 2, "alle, erst still schauen") +
    '<h2>Zwei Menschen auf einer Wiese</h2><div class="pr-impuls-raster"><div>' + WIESE +
    '<p class="pr-zaehler">Pollen in 1 m³ Luft: <b data-zaehler data-bis="180">180</b><button type="button" class="knopf" data-film-neu>Noch einmal</button></p>'
    '</div><div class="pr-zwei"><div class="pr-aussage"><p class="pr-wer">Tarek, 13</p><p class="pr-balken"><span>Beschwerden</span><i><b style="width:4%"></b></i></p><p class="pr-zitat">„Ich liege auf der Wiese. Mir geht es gut.“</p></div>'
    '<div class="pr-aussage"><p class="pr-wer">Linh, 14</p><p class="pr-balken"><span>Beschwerden</span><i><b style="width:92%"></b></i></p><p class="pr-zitat">„Ich liege auf derselben Wiese. Meine Augen brennen, meine Nase läuft. Dabei ist hier kein einziger Krankheitserreger!“</p></div></div></div></section>',

    '<section class="pr-folie" aria-label="Fragen entwickeln">' + kopfzeile("Fragen", 3, "alle") +
    '<h2>Welche Fragen stellen sich euch?</h2>'
    '<div class="pr-fragenfeld" data-fragenfeld><p class="pr-impulsfrage" data-impulse="Was fällt euch auf?|Was ist bei Linh anders als bei Tarek?|Was überrascht euch?|Welche Frage stellt sich euch?">Was fällt euch auf?</p>'
    '<button type="button" class="knopf" data-impuls-weiter>Nächster Impuls</button>'
    '<form class="pr-frage-neu" data-frage-form><label for="pr-frage-ein" class="vh">Frage eintippen</label><input id="pr-frage-ein" type="text" autocomplete="off" placeholder="Frage eintippen"><button type="submit" class="knopf voll">Dazu</button></form>'
    '<ol class="pr-fragen" data-fragen></ol><p class="pr-tipp">Tippe eine Frage an. Sie wird eure Frage für heute.</p></div></section>',

    '<section class="pr-folie" aria-label="Erarbeitung 1">' + kopfzeile("Erarbeitung I", 12, "allein, dann zu zweit") +
    '<h2>M1: Wie eine Allergie entsteht</h2><div class="pr-bild-raster"><div>'
    '<p class="pr-auftrag"><span class="pr-nr">1</span><span><b>Lies</b> M1 auf dem Arbeitsblatt. <b>Markiere</b> die fett gedruckten Fachbegriffe.</span></p>'
    '<p class="pr-auftrag"><span class="pr-nr">2</span><span><b>Beschreibe</b> den Ablauf einer Allergie (A1). <b>Vergleiche</b> dann Impfung und Allergie (A2).</span></p>'
    '<p class="pr-auftrag"><span class="pr-nr">3</span><span><b>Vergleiche</b> deine Lösung mit deinem Partner oder deiner Partnerin (3 Min.).</span></p>'
    '<p class="pr-hilfe">Du darfst dir M1 vorlesen lassen. Wortspeicher und Satzbausteine stehen auf dem Blatt.</p></div>'
    '<figure class="pr-foto"><img src="bilder/pollen-rem.webp" width="900" height="685" alt="Viele verschiedene Pollenkörner, rund, oval und stachelig, stark vergrößert."><figcaption>Pollen im Elektronenmikroskop, etwa 500-fach vergrößert. Ein Pollenkorn ist so klein, dass du es nicht siehst. Foto: Dartmouth College Electron Microscope Facility, gemeinfrei.</figcaption></figure></div></section>',

    '<section class="pr-folie" aria-label="Üben: Beschriften">' + kopfzeile("Üben", 3, "allein") +
    '<h2>Beschrifte die Allergie</h2><div class="pr-bs-raster" data-beschriften><div>' + BESCHRIFT + BESCHRIFT_SPEICHER + '</div><div>'
    '<p class="pr-auftrag pr-klein"><span class="pr-nr">1</span><span><b>Beschrifte</b> die Zeichnung: Tippe ein Wort an, dann ein Feld. <span class="pr-niveau">●○○ Nummer 1 bis 3, ●●○ alle fünf, ●●● alle fünf erst ohne Wortspeicher ins Heft, dann hier</span></span></p>'
    + BESCHRIFT_FELDER + '</div></div></section>',

    '<section class="pr-folie pr-aufbau" aria-label="Sicherung: Ablauf einer Allergie" data-aufbau data-stand="0">' + kopfzeile("Sicherung", 4, "alle, am Board") +
    '<h2>Wie entsteht eine Allergie?</h2><div class="pr-aufbau-raster">' + MAST + '<ol class="pr-schritte">' + schritte + '</ol></div>'
    '</section>',

    '<section class="pr-folie" aria-label="Erarbeitung 2">' + kopfzeile("Erarbeitung II", 10, "allein, dann zu zweit") +
    '<h2>Familie Tran und die Katze</h2><div class="pr-bild-raster"><div><p class="pr-lead">Die Familie möchte eine Katze. Linh hat Heuschnupfen.</p>'
    '<p class="pr-auftrag"><span class="pr-nr">1</span><span><b>Lies</b> M2 und M3 auf dem Arbeitsblatt.</span></p>'
    '<p class="pr-auftrag"><span class="pr-nr">2</span><span><b>Beurteile</b> die drei Möglichkeiten (A3). Wende mindestens zwei Kriterien an. Schließe mit einer begründeten Empfehlung ab.</span></p>'
    '<p class="pr-wort">' + wort(["Katze und Medikamente", "keine Katze", "erst Allergietest"]) + '</p>'
    '<p class="pr-tipp">Danach vergleicht ihr 4 Minuten zu zweit.</p></div>'
    '<figure class="pr-foto pr-foto-hoch"><img src="bilder/katze.webp" width="720" height="961" alt="Eine getigerte Katze sitzt auf einer Mauer."><figcaption>Foto: Alvesgaspar, CC BY-SA 3.0, Wikimedia Commons</figcaption></figure></div></section>',

    '<section class="pr-folie" aria-label="Sicherung: Abstimmung">' + kopfzeile("Sicherung", 5, "alle") +
    '<h2>Was empfehlt ihr?</h2><p class="pr-auftrag"><span class="pr-nr">1</span><span><b>Nenne</b> deine Empfehlung. Die Klasse zählt mit.</span></p>'
    '<div class="pr-strich" data-strich>' + "".join('<div class="pr-strich-feld"><button type="button" class="pr-strich-plus"><b>0</b><span>%s</span></button><button type="button" class="pr-strich-minus" aria-label="Einen Strich zurück bei %s">−</button></div>' % (t, t) for t in ("Katze und Medikamente", "Keine Katze", "Erst Allergietest")) + '</div>'
    '<p class="pr-auftrag"><span class="pr-nr">2</span><span><b>Begründe</b> deine Empfehlung mit einem Kriterium.</span></p>'
    '<div class="pr-notiz" contenteditable="true" role="textbox" aria-multiline="true" aria-label="Kriterien, die wir genutzt haben"></div></section>',

    '<section class="pr-folie" aria-label="Reflexion">' + kopfzeile("Reflexion", 3, "alle, dann allein") +
    '<h2>Zurück zu unserer Frage</h2><p class="pr-leitfrage" data-leitfrage>Hier steht eure Frage aus dem Anfang der Stunde.</p>'
    '<p class="pr-auftrag"><span class="pr-nr">1</span><span><b>Erkläre</b> mündlich: Eine Allergie ist ein Fehlalarm des Immunsystems, weil …</span></p>'
    '<div class="pr-selbst">' + "".join('<div class="pr-selbst-zeile"><p>%s</p><p class="pr-selbst-wahl" role="group" aria-label="Selbsteinschätzung">%s</p></div>' % (t, "".join('<button type="button" aria-pressed="false">%s</button>' % w for w in ("kann ich", "fast", "noch nicht")))
                                for t in ("Ich kann den Ablauf einer Allergie in vier Schritten <b>beschreiben</b>.", "Ich kann <b>erklären</b>, warum beim ersten Kontakt noch nichts passiert.")) + '</div>'
    '<p class="pr-tipp">Hausaufgabe, freiwillig: A3 fertig schreiben.</p></section>',
]

FOLIEN[5], FOLIEN[6] = FOLIEN[6], FOLIEN[5]  # erst den Ablauf aufbauen, dann beschriften

PRAES = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Präsentation: Allergie (Bio 9)</title>
<meta name="description" content="Präsentation Biologie Klasse 9: Allergie als Fehlalarm des Immunsystems. Entwurf im Garden-Stil.">
<meta name="robots" content="noindex">
<link rel="preload" href="schrift/andika-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="schrift/vollkorn-600-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="garden.css">
<link rel="stylesheet" href="praes-werkzeuge.css">
<script src="garden.js"></script>
</head>
<body class="pr-body">
<main class="pr-buehne" id="pr-buehne">
<div class="pr-stage" id="pr-stage">
""" + "\n".join(FOLIEN) + """
</div>
<nav class="pr-leiste" aria-label="Folien">
  <a class="pr-zurueck-link" href="stunde-allergie.html">Zur Stundenseite</a>
  <p class="pr-nummer" id="pr-nummer"></p>
  <button type="button" class="pr-pfeil" id="pr-zur" aria-label="Zurück"><svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg></button>
  <button type="button" class="pr-pfeil" id="pr-vor" aria-label="Weiter"><svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg></button>
  <span class="pr-fortschritt" aria-hidden="true"><i id="pr-fortschritt"></i></span>
</nav>
</main>
<script src="praes.js" defer></script>
""" + re.search(r'<script type="application/json" id="lp-spiel-daten">.*?</script>', quelle, re.S).group(0) + """
<script src="praes-werkzeuge.js" defer></script>
<script src="praes-extra.js" defer></script>
</body>
</html>
"""
open(os.path.join(ENTWURF, "praesentation-allergie.html"), "w", encoding="utf-8").write(PRAES)

# ---------------------------------------------------------------- Stundenseite
zeitleiste = "".join('<span style="-webkit-flex:%d;flex:%d" title="%s"><b>%d</b></span>' % (m, m, e(p), m) for p, m, w in ABLAUF)
ablauf = "".join('<li><span class="st-min">%d Min.</span><span class="st-phase">%s</span><span class="st-was">%s</span></li>' % (m, e(p), e(w)) for p, m, w in ABLAUF)
begriffe = "".join('<li><b>%s</b><span class="bg-silben">%s</span><span>%s</span></li>' % (e(w), e(s), e(x[:1].upper() + x[1:])) for w, x, s in PAARE)
summe = sum(m for _, m, _ in ABLAUF)
SEITE = bauen.kopf("Allergie: Biologie Klasse 9", "Stunde 5 im Themenfeld Gesundheit und Krankheit: Warum reagiert der Körper auf harmlose Pollen?", "bio") + """
<main id="inhalt" class="st-seite">
<section class="titel rahmen" aria-labelledby="h-st">
  <p class="klein neben"><a href="biologie.html">Biologie</a>, Klasse 9, Stunde 5 im Thema Gesundheit und Krankheit</p>
  <div class="titel-text">
    <div><h1 id="h-st">Allergie</h1>
      <p class="lead" style="margin-top:1.25rem">Linh niest auf der Wiese, Tarek nicht. Dabei gibt es dort keinen einzigen Krankheitserreger.</p></div>
    <div class="st-start"><a class="knopf voll" href="praesentation-allergie.html">Präsentation öffnen</a>
      <p class="klein neben">Für das Board: Pfeiltasten oder Tippen auf die Pfeile.</p></div>
  </div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-ab">
  <div class="abschnitt-kopf"><h2 id="h-ab">So läuft die Stunde</h2><p class="mass">""" + str(summe) + """ Minuten. Am Anfang findet ihr eure eigene Frage.</p></div>
  <p class="st-zeitleiste" aria-hidden="true">""" + zeitleiste + """</p>
  <ol class="st-ablauf">""" + ablauf + """</ol>
</section>
<section class="abschnitt rahmen st-zwei" aria-labelledby="h-mat">
  <div><h2 id="h-mat">Material</h2>
    <ul class="st-material">
      <li><a href=\"""" + PORTAL + PFAD + """arbeitsblatt.pdf">Arbeitsblatt mit M1 bis M3 (PDF)</a><span class="klein neben">Mit Wortspeicher und Satzbausteinen. Du darfst dir die Texte vorlesen lassen.</span></li>
      <li><a href="praesentation-allergie.html">Präsentation (Entwurf im neuen Stil)</a><span class="klein neben">Do Now, Impuls, eure Fragen, Ablauf zum Aufbauen, Beschriften, Abstimmung.</span></li>
      <li><a href=\"""" + PORTAL + PFAD + """praesentation/">Präsentation im jetzigen Portal</a><span class="klein neben">Zum Vergleich.</span></li>
    </ul></div>
  <div><h2 id="h-ziel">Das kannst du danach</h2>
    <ul class="st-ziele"><li><b>Beschreiben</b>, wie eine Allergie in vier Schritten abläuft.</li><li><b>Erklären</b>, warum beim ersten Kontakt noch nichts passiert.</li><li><b>Beurteilen</b>, was eine Familie mit Allergie tun kann.</li></ul></div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-bg">
  <div class="abschnitt-kopf"><h2 id="h-bg">Begriffe der Stunde</h2><p class="mass">""" + str(len(PAARE)) + """ Begriffe. <a href="begriffe.html">Alle Begriffe und Üben</a></p></div>
  <ul class="st-begriffe">""" + begriffe + """</ul>
</section>
</main>
"""
SEITE += FUSS
open(os.path.join(ENTWURF, "stunde-allergie.html"), "w", encoding="utf-8").write(SEITE)
print("stunde-allergie.html und praesentation-allergie.html geschrieben, %d Folien, %d Begriffe." % (len(FOLIEN), len(PAARE)))
