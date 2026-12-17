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
from bauen import e, projekte, titel, stunden_titel, PORTAL, FUSS, ENTWURF, REPO  # noqa: E402

bauen.NAV[1] = ("biologie.html", "Biologie", "bio")
bauen.NAV[2] = ("geografie.html", "Geografie", "geo")
ziele = json.load(open(os.path.join(REPO, "bne.json"), encoding="utf-8"))["ziele"]

zeilen = ""
for z in ziele:
    mats = [p for p in projekte if z["nr"] in (p.get("bne") or []) and p["subject"] in ("Biologie", "Geografie")]
    mats.sort(key=lambda p: (p["subject"], p["grade"], p["title"]))
    n = len(mats)
    zahl = ("%d Material%s" % (n, "" if n == 1 else "ien")) if n else "Noch kein Material"
    if mats:
        liste = "".join('<li><a href="%s%s"><span class="bne-m-titel">%s</span><span class="klein neben"><span class="fach">%s</span>, %s</span></a></li>'
                        % (PORTAL, e(p["path"]), e(stunden_titel(p)), e(p["subject"]), e(p["grade"])) for p in mats)
        inner = '<ul class="bne-mats">%s</ul>' % liste
    else:
        inner = '<p class="klein neben">Zu diesem Ziel gibt es noch kein Material.</p>'
    zeilen += ('<li><details class="bne-ziel"><summary><span class="bne-nr">%d</span><span class="bne-frage"><span class="bne-kurz klein">%s</span>%s</span>'
               '<span class="bne-zahl klein">%s</span></summary><div class="bne-offen"><p>%s</p>%s</div></details></li>'
               % (z["nr"], e(z["kurz"]), e(z["frage"]), zahl, e(z["bedeutung"]), inner))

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
  <div class="abschnitt-kopf"><h2 id="h-ziele">Die 17 Ziele und das Material dazu</h2><p class="mass">Tippe auf ein Ziel. Dann siehst du die Frage dazu und die passenden Seiten.</p></div>
  <ol class="bne-liste">""" + zeilen + """</ol>
  <p class="klein neben bne-quelle">Ziele für nachhaltige Entwicklung (SDG) der Vereinten Nationen, Agenda 2030. Fragen und Kurztexte: eigene schülergerechte Fassung. Im RLP gehört das Thema zum übergreifenden Thema „Nachhaltige Entwicklung/Lernen in globalen Zusammenhängen“.</p>
</section>
</main>
"""
SEITE += FUSS
open(os.path.join(ENTWURF, "bne.html"), "w", encoding="utf-8").write(SEITE)
print("bne.html geschrieben.")
