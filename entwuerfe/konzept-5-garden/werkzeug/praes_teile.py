"""Gemeinsame Bausteine für Präsentationen im Garden-Stil (Folie 1280 × 720, praes.js).
Vorlage war werkzeug/stunde.py (Allergie). Neue Präsentationen bauen ihre Folien mit diesen Helfern
und schreiben die Seite mit seite(). Fotos kommen mit Urheber und Lizenz aus einer JSON-Datei."""
import json
import os
import re

from bauen import e, ENTWURF


def kopfzeile(phase, minuten, form):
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
        return 'Foto: %s, %s, <a href="%s" rel="noopener">Wikimedia Commons</a>' % (e(urheber), e(lizenz), e(d["seite"]))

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


WERKZEUG_KOPF = '<link rel="stylesheet" href="praes-werkzeuge.css">\n'


def werkzeug_fuss(spiel_pfad=None):
    """Werkzeugleiste (Stift, Timer, Lärmampel, Weitere) aus dem Portal, Garden-Haut. spiel_pfad = Ordner der echten
    Präsentation (relativ zum Repo): dessen lp-spiel-daten werden für die Belohnungsspiele übernommen."""
    teile = []
    if spiel_pfad:
        from bauen import REPO
        q = open(os.path.join(REPO, spiel_pfad, "index.html"), encoding="utf-8").read()
        m = re.search(r'<script type="application/json" id="lp-spiel-daten">.*?</script>', q, re.S)
        if m:
            teile.append(m.group(0) + "\n")
    teile.append('<script src="praes-werkzeuge.js" defer></script>\n<script src="praes-extra.js" defer></script>\n')
    return "".join(teile)


def seite(datei, titel, beschreibung, folien, zurueck, speicher, fach="bio", skripte=(), spiel_pfad=None):
    """Schreibt die Präsentation. speicher = Schlüssel für localStorage (Fragen, eure Frage)."""
    html = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(titel)s</title>
<meta name="description" content="%(beschreibung)s">
<meta name="robots" content="noindex">
<link rel="preload" href="schrift/andika-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="schrift/vollkorn-600-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="garden.css">
%(wkopf)s<script src="garden.js"></script>
</head>
<body class="pr-body pr-%(fach)s" data-speicher="%(speicher)s">
<main class="pr-buehne" id="pr-buehne">
<div class="pr-stage" id="pr-stage">
%(folien)s
</div>
<nav class="pr-leiste" aria-label="Folien">
  <a class="pr-zurueck-link" href="%(zurueck)s">Zur Stundenseite</a>
  <p class="pr-nummer" id="pr-nummer"></p>
  <button type="button" class="pr-pfeil" id="pr-zur" aria-label="Zurück">%(zur)s</button>
  <button type="button" class="pr-pfeil" id="pr-vor" aria-label="Weiter">%(vor)s</button>
  <span class="pr-fortschritt" aria-hidden="true"><i id="pr-fortschritt"></i></span>
</nav>
</main>
<script src="qrcode.js" defer></script>
%(skripte)s<script src="praes.js" defer></script>
%(wfuss)s</body>
</html>
""" % {"titel": e(titel), "beschreibung": e(beschreibung), "fach": fach, "speicher": e(speicher), "folien": "\n".join(folien),
       "zurueck": e(zurueck), "zur": PFEIL_ZUR, "vor": PFEIL_VOR, "skripte": "".join('<script src="%s" defer></script>\n' % s for s in skripte if s != "qrcode.js"),
       "wkopf": WERKZEUG_KOPF, "wfuss": werkzeug_fuss(spiel_pfad)}
    open(os.path.join(ENTWURF, datei), "w", encoding="utf-8").write(html)
