#!/usr/bin/env python3
"""Baut die BNE-Seite (bne.html) aus bne.json und projects.json.
17 Ziele als aufklappbare Zeilen (details, ohne JavaScript): Schülerfrage, Bedeutung, Materialien.
Die Texte stammen aus der Portalseite bne/. Keine UN-Farben und keine UN-Logos (Nutzungsregeln), nur Zahlen in Tinte.

    python3 entwuerfe/konzept-5-garden/werkzeug/bne.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
import re  # noqa: E402
from bauen import e, projekte, titel, stunden_titel, PORTAL, FUSS, ENTWURF, REPO  # noqa: E402

bauen.NAV[1] = ("biologie.html", "Biologie", "bio")
bauen.NAV[2] = ("geografie.html", "Geografie", "geo")
ziele = json.load(open(os.path.join(REPO, "bne.json"), encoding="utf-8"))["ziele"]

IKON = {1: "hand-coins", 2: "wheat", 3: "heart-pulse", 4: "graduation-cap", 5: "scale", 6: "droplet", 7: "zap", 8: "briefcase", 9: "factory",
        10: "arrow-up-down", 11: "building-2", 12: "recycle", 13: "thermometer", 14: "fish", 15: "trees", 16: "landmark", 17: "handshake"}


def ikon(nr):
    s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lucide-art", IKON[nr] + ".svg"), encoding="utf-8").read()
    inner = re.sub(r"\s+", " ", re.search(r"<svg[^>]*>(.*)</svg>", s, re.S).group(1)).strip()
    return ('<svg class="bne-ikon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>' % inner)


zeilen = ""
kacheln = ""
for z in ziele:
    mats = [p for p in projekte if z["nr"] in (p.get("bne") or []) and p["subject"] in ("Biologie", "Geografie")]
    mats.sort(key=lambda p: (p["subject"], p["grade"], p["title"]))
    nb = len([p for p in mats if p["subject"] == "Biologie"])
    ng = len(mats) - nb

    def spalte(fach, kurz):
        ms = [p for p in mats if p["subject"] == fach]
        if not ms:
            return '<div class="bne-fach" data-fach="%s"><h4>%s</h4><p class="klein neben">Noch kein Material.</p></div>' % (kurz, fach)
        li = "".join('<li><a href="%s%s"><span class="bne-m-titel">%s</span><span class="klein neben">%s</span></a></li>'
                     % (PORTAL, e(p["path"]), e(stunden_titel(p)), e(p["grade"])) for p in ms)
        return '<div class="bne-fach" data-fach="%s"><h4>%s</h4><ul class="bne-mats">%s</ul></div>' % (kurz, fach, li)
    inner = '<div class="bne-faecher">%s%s</div>' % (spalte("Biologie", "bio"), spalte("Geografie", "geo"))
    if nb and ng:
        zahl = '<span class="bne-z-bio">%d Bio</span><span class="bne-z-geo">%d Geo</span>' % (nb, ng)
    elif nb or ng:
        zahl = '<span class="bne-z-bio">%d %s</span>' % (nb or ng, "Bio" if nb else "Geo")
    else:
        zahl = "Noch nichts"
    kacheln += ('<li><a class="bne-kachel%s" href="#ziel-%d" data-bio="%d" data-geo="%d"><span class="bne-k-kopf">%s<span class="bne-nr">%d</span></span>'
                '<span class="bne-k-name">%s</span><span class="bne-k-zahl klein">%s</span></a></li>'
                % ("" if mats else " leer", z["nr"], nb, ng, ikon(z["nr"]), z["nr"], e(z["kurz"]).replace("Geschlechtergleichheit", "Geschlechter&shy;gleichheit"), zahl))
    zeilen += ('<section class="bne-panel" id="ziel-%d" aria-labelledby="hz-%d"><p class="bne-kurz klein">Ziel %d: %s</p><h3 id="hz-%d">%s</h3>'
               '<p>%s</p>%s</section>' % (z["nr"], z["nr"], z["nr"], e(z["kurz"]), z["nr"], e(z["frage"]), e(z["bedeutung"]), inner))

SEITE = bauen.kopf("Nachhaltigkeit (BNE): Lernportal (Entwurf 5)", "17 Ziele der Vereinten Nationen mit Fragen und dem Material zu jedem Ziel.", "bne")
SEITE += """<main id="inhalt" class="fach-bne">
<section class="bne-kopf" aria-labelledby="h-bne">
  <div class="rahmen bne-kopf-innen">
    <p class="bne-groesse" aria-hidden="true">17</p>
    <div>
      <p class="pfad klein">Nachhaltigkeit (BNE)</p>
      <h1 id="h-bne">17 Ziele. Nur eins heißt Klimaschutz.</h1>
      <p class="lead">Es geht um Handy, Hunger, Schule, Jobs und die Frage, wer was bekommt. Ohne Moralpredigt.</p>
    </div>
  </div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-erkl">
  <div class="abschnitt-kopf"><h2 id="h-erkl">Worum geht es?</h2></div>
  <div class="bne-erkl">
    <div><h3>Die 17 Ziele</h3><p>2015 haben 193 Staaten der UN 17 Ziele für eine bessere Welt bis 2030 beschlossen. <b>Nachhaltig</b> heißt: Heute so leben und wirtschaften, dass es für alle reicht. Und für alle nach uns auch.</p></div>
    <div><h3>BNE</h3><p><b>Bildung für nachhaltige Entwicklung.</b> Du lernst nicht, was du denken sollst. Du prüfst Fälle, vergleichst Interessen und bildest dir ein eigenes Urteil.</p></div>
    <div><h3>Warum wichtig?</h3><p>Die meisten Ziele handeln von Menschen: Essen, Gesundheit, Schule, Arbeit, Frieden. Du entscheidest schon jetzt mit. Das Zieljahr ist 2030.</p></div>
  </div>
  <p class="bne-satt"><b>Keine Moralpredigt:</b> Hier gibt es Fälle, Zahlen und zwei Seiten. Du darfst widersprechen.</p>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-ziele">
  <div class="abschnitt-kopf"><h2 id="h-ziele">Die 17 Ziele und das Material dazu</h2><p class="mass">Tippe auf ein Ziel. Du siehst die Frage und das Material aus Biologie und Geografie. Kacheln ohne Fläche haben noch nichts.</p></div>
  <div class="f-themen bne-wahl" role="group" aria-label="Fach wählen"><button type="button" class="f-thema" data-f="alle" aria-pressed="true">Beide Fächer</button><button type="button" class="f-thema" data-f="bio" aria-pressed="false">Biologie</button><button type="button" class="f-thema" data-f="geo" aria-pressed="false">Geografie</button></div>
  <ul class="bne-kacheln">""" + kacheln + """</ul>
  <div class="bne-panels" id="bne-panels">""" + zeilen + """</div>
  <p class="klein neben bne-quelle">Ziele für nachhaltige Entwicklung (SDG) der Vereinten Nationen, Agenda 2030. Fragen und Kurztexte: eigene schülergerechte Fassung. Im RLP gehört das Thema zum übergreifenden Thema „Nachhaltige Entwicklung/Lernen in globalen Zusammenhängen“.</p>
</section>
</main>
<script src="bne.js" defer></script>
"""
SEITE += FUSS
open(os.path.join(ENTWURF, "bne.html"), "w", encoding="utf-8").write(SEITE)
print("bne.html geschrieben.")
