"""Gemeinsame Bausteine für Präsentationen im Garden-Stil (Folie 1280 × 720, assets/garden/praes.js).

Je Stunde gibt es ein Skript <stunde>/quelle/praesentation.py. Es baut die Folien mit diesen Helfern und schreibt
mit seite() die Datei <stunde>/praesentation/index.html. Der Block lp-spiel-daten (Begriffe-Seite, Belohnungsspiele)
wird dabei aus der vorhandenen Datei übernommen. Fotos liegen in <stunde>/bilder/, Urheber und Lizenz in
<stunde>/quelle/bilder.json. Muster: biologie/klasse-9/gesundheit/allergie/quelle/praesentation.py
"""
import html as _html
import json
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTAL = "https://phenox95.github.io/lernportal/"


def e(t):
    return _html.escape(t, quote=True)


def kopfzeile(phase, minuten, form):
    """Phase, Minuten (Antippen startet die Uhr, 0 = ohne Uhr), Sozialform"""
    if not minuten:
        return '<p class="pr-phase"><span>%s</span><span class="pr-form">%s</span></p>' % (e(phase), e(form))
    return ('<p class="pr-phase"><span>%s</span><button type="button" class="pr-zeit" data-min="%d" aria-label="%d Minuten. Antippen startet die Uhr.">%d Min.</button><span class="pr-form">%s</span></p>'
            % (e(phase), minuten, minuten, minuten, e(form)))


def auftrag(nr, html, niveau="", klein=False):
    """Eine Aufgabe: Nummer, Text mit fettem Operator (als HTML), optional Niveau-Markierung."""
    n = '<span class="pr-niveau">%s</span>' % niveau if niveau else ""
    return '<p class="pr-auftrag%s"><span class="pr-nr">%s</span><span>%s%s</span></p>' % (" pr-klein" if klein else "", nr, html, n)


def wort(woerter):
    return '<p class="pr-wort">' + "".join('<span>%s</span>' % e(x) for x in woerter) + '</p>'


class Bilder:
    """Fotos mit Nachweis: bilder.json hält je Name Titel, Lizenz, Urheber, Seite, Breite, Höhe."""

    def __init__(self, ordner, json_pfad):
        self.ordner = ordner
        self.daten = json.load(open(json_pfad, encoding="utf-8"))

    def nachweis(self, name, kurz=False):
        d = self.daten[name]
        lizenz = "gemeinfrei" if d["lizenz"].lower() in ("public domain",) else d["lizenz"]
        urheber = d["urheber"].replace(" (Diskussion)", "")
        if kurz:
            return "%s, %s" % (urheber, lizenz)
        ort = "Flickr" if "flickr.com" in d["seite"] else "H01" if "h01-release" in d["seite"] else "iNaturalist" if "inaturalist.org" in d["seite"] else "GitHub" if "github.com" in d["seite"] else "NASA" if "nasa.gov" in d["seite"] else "Wikimedia Commons"
        return 'Foto: %s, %s, <a href="%s" rel="noopener">%s</a>%s' % (
            e(urheber), e(lizenz), e(d["seite"]), ort, (", " + e(d["bearbeitet"])) if d.get("bearbeitet") else "")

    def src(self, name):
        return "%s/%s.webp" % (self.ordner, name)

    def img(self, name, alt, cls=""):
        d = self.daten[name]
        return '<img%s src="%s" width="%d" height="%d" alt="%s" loading="lazy" decoding="async">' % (
            (' class="%s"' % cls) if cls else "", self.src(name), d["w"], d["h"], e(alt))

    def figur(self, name, alt, text="", cls="pr-foto"):
        return '<figure class="%s">%s<figcaption>%s%s</figcaption></figure>' % (
            cls, self.img(name, alt), (e(text) + " ") if text else "", self.nachweis(name))


PFEIL_ZUR = '<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg>'
PFEIL_VOR = '<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>'


def fragenfeld(minuten, impulse, starter="Tippe eine Frage an. Sie wird eure Frage für heute."):
    """Folie Fragenentwicklung: Die Klasse sammelt Fragen, eine davon wird die Leitfrage. Sie steht nie vorab da."""
    return ('<section class="pr-folie" aria-label="Fragen entwickeln">' + kopfzeile("Fragen", minuten, "alle") +
            '<h2>Welche Fragen stellen sich euch?</h2>'
            '<div class="pr-fragenfeld" data-fragenfeld><p class="pr-impulsfrage" data-impulse="%s">%s</p>'
            '<button type="button" class="knopf" data-impuls-weiter>Nächster Impuls</button>'
            '<form class="pr-frage-neu" data-frage-form><label for="pr-frage-ein" class="vh">Frage eintippen</label><input id="pr-frage-ein" type="text" autocomplete="off" placeholder="Frage eintippen"><button type="submit" class="knopf voll">Dazu</button></form>'
            '<ol class="pr-fragen" data-fragen></ol><p class="pr-tipp">%s</p></div></section>' % (e("|".join(impulse)), e(impulse[0]), e(starter)))


def selbst(saetze):
    """Selbsteinschätzung mit drei Knöpfen je Satz (Satz als HTML, Operator fett)."""
    knoepfe = "".join('<button type="button" aria-pressed="false">%s</button>' % w for w in ("kann ich", "fast", "noch nicht"))
    return '<div class="pr-selbst">' + "".join(
        '<div class="pr-selbst-zeile"><p>%s</p><p class="pr-selbst-wahl" role="group" aria-label="Selbsteinschätzung">%s</p></div>' % (s, knoepfe) for s in saetze) + '</div>'


def schritte(liste):
    """Aufbau-Folie: je Schritt (Frage, Begriff, Antwort). Erster Tipp zeigt die Frage, zweiter die Antwort."""
    return "".join('<li class="pr-schritt" data-s="%d"><p class="pr-frage">%s</p><p class="pr-antwort"><b>%s:</b> %s</p></li>' % (i + 1, e(f), e(t), e(a))
                   for i, (f, t, a) in enumerate(liste))


def titel(phase, name, lead, figur):
    """Titelfolie mit Bild rechts. figur = <figure class="pr-titel-foto">…, zum Beispiel aus Bilder.figur(cls="pr-titel-foto")."""
    return ('<section class="pr-folie pr-titelfolie pr-titel-bild" aria-label="Titel"><div><p class="pr-phase"><span>%s</span></p><h1>%s</h1>'
            '<p class="pr-lead">%s</p></div>%s</section>' % (e(phase), name, e(lead), figur))


def folie(name, kopf, titel_, inhalt, cls="", attr=""):
    """Eine Folie: Name für Vorleseprogramme, Kopfzeile, Überschrift (leer = ohne), Inhalt als HTML."""
    return '<section class="pr-folie%s" aria-label="%s"%s>%s%s%s</section>' % (
        (" " + cls) if cls else "", e(name), (" " + attr) if attr else "", kopf, "<h2>%s</h2>" % titel_ if titel_ else "", inhalt)


def loesung(html, knopf="Lösung prüfen"):
    return '<details class="pr-loesung"><summary>%s</summary><p>%s</p></details>' % (e(knopf), html)


def qr(ziel, text):
    """QR-Code zu einer Portalseite. ziel = Pfad ab Portalwurzel. Der Text darunter ist zugleich der Link."""
    return ('<div class="pr-qr-block"><div class="pr-qr" data-qr="%s" role="img" aria-label="QR-Code: %s"></div><a href="%s" target="_blank" rel="noopener">%s</a></div>'
            % (e(PORTAL + ziel), e(text), e(PORTAL + ziel), e(text)))


def bild(pfad, w, h, alt, cls=""):
    return '<img%s src="%s" width="%d" height="%d" alt="%s" loading="lazy" decoding="async">' % ((' class="%s"' % cls) if cls else "", pfad, w, h, e(alt))


def seite(pfad, titel, beschreibung, folien, speicher, fach="bio", stil="", skript="", messen=False, ueben=False, direkt=False, spiel=True, zurueck="../", zurueck_text="Zur Stundenseite"):
    """Schreibt <pfad>/praesentation/index.html. pfad = Stundenordner ab Repo-Wurzel, speicher = Schlüssel für localStorage
    (Fragen, eure Frage). stil und skript: nur für Dinge, die allein diese Stunde braucht.
    messen=True lädt assets/js/messen.js (Reaktionstest am Board, Klassenmessung, Vermuten und Prüfen, Gruppenwerte per QR-Code).
    ueben=True lädt assets/garden/praes-ueben.js (Karten ablegen, Wahlfragen, richtig oder falsch, Stammbäume).
    direkt=True schreibt <pfad>/index.html, für Präsentationen, die selbst die Stundenadresse sind (ohne Ordner praesentation/).
    spiel=True übernimmt lp-spiel-daten aus der vorhandenen Datei, spiel={"titel": …, "geprueft": False, "paare": [[Begriff, Erklärung], …]} schreibt sie neu (neue Stunde).
    spiel=False: Präsentation ohne Begriffe und Belohnungsspiele (kein Unterricht, zum Beispiel ein AG-Vorschlag).
    zurueck, zurueck_text: Ziel und Text des Links unten links."""
    pfad = pfad.strip("/")
    ziel = os.path.join(REPO, pfad, "index.html" if direkt else "praesentation/index.html")
    root = "../" * (pfad.count("/") + (1 if direkt else 2))
    m = re.search(r'<script type="application/json" id="lp-spiel-daten">.*?</script>', open(ziel, encoding="utf-8").read(), re.S) if os.path.exists(ziel) else None
    if isinstance(spiel, dict):
        block = '<script type="application/json" id="lp-spiel-daten">\n%s\n</script>' % json.dumps(spiel, ensure_ascii=False, indent=1).replace("</", "<\\/")
    else:
        block = m.group(0) if m and spiel else ""
    if not block and spiel:
        raise SystemExit("lp-spiel-daten fehlt in " + ziel)
    html = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(titel)s</title>
<meta name="description" content="%(beschreibung)s">
<meta name="robots" content="noindex">
<link rel="preload" href="%(root)sassets/fonts/andika-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="%(root)sassets/garden/schrift/vollkorn-600-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="%(root)sassets/garden/garden.css">
<link rel="stylesheet" href="%(root)sassets/garden/praes-werkzeuge.css">
%(messen_css)s<link rel="stylesheet" href="%(root)sassets/garden/praes-lernen.css">
%(ueben_css)s<script src="%(root)sassets/garden/garden.js"></script>
%(stil)s</head>
<body class="pr-body pr-%(fach)s" data-speicher="%(speicher)s" data-root="%(root)s">
<main class="pr-buehne" id="pr-buehne">
<div class="pr-stage" id="pr-stage">
%(folien)s
</div>
<nav class="pr-leiste" aria-label="Folien">
  <a class="pr-zurueck-link" href="%(zurueck)s">%(zurueck_text)s</a>
  <p class="pr-nummer" id="pr-nummer"></p>
  <button type="button" class="pr-pfeil" id="pr-zur" aria-label="Zurück">%(zur)s</button>
  <button type="button" class="pr-pfeil" id="pr-vor" aria-label="Weiter">%(vor)s</button>
  <span class="pr-fortschritt" aria-hidden="true"><i id="pr-fortschritt"></i></span>
</nav>
</main>
<script src="%(root)sassets/js/qrcode.js" defer></script>
<script src="%(root)sassets/garden/praes.js" defer></script>
%(messen_js)s%(spiel)s
<script src="%(root)sassets/garden/praes-werkzeuge.js" defer></script>
<script src="%(root)sassets/garden/praes-extra.js" defer></script>
%(skript)s%(ueben_js)s</body>
</html>
""" % {"titel": e(titel), "beschreibung": e(beschreibung), "fach": fach, "speicher": e(speicher), "folien": "\n".join(folien), "root": root,
       "zurueck": e(zurueck), "zurueck_text": e(zurueck_text), "zur": PFEIL_ZUR, "vor": PFEIL_VOR, "stil": stil, "skript": skript,
       "messen_css": '<link rel="stylesheet" href="%sassets/css/messen.css">\n' % root if messen else "",
       "ueben_css": '<link rel="stylesheet" href="%sassets/garden/praes-ueben.css">\n' % root if ueben else "",
       "ueben_js": '<script src="%sassets/garden/praes-ueben.js" defer></script>\n' % root if ueben else "",
       "messen_js": '<script src="%sassets/js/messen.js" defer></script>\n' % root if messen else "", "spiel": block}
    os.makedirs(os.path.dirname(ziel), exist_ok=True)
    open(ziel, "w", encoding="utf-8").write(html)
    minuten = sum(int(x) for x in re.findall(r'class="pr-zeit" data-min="(\d+)"', html))
    print("%s: %d Folien, %d Minuten." % (os.path.relpath(ziel, REPO), len(folien), minuten))
