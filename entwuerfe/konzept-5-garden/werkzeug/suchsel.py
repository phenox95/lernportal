#!/usr/bin/env python3
"""Baut die Suchsel-Seite im Garden-Stil.
Vorlage: suchsel/ (Übersicht) und die 24 Suchsel-Seiten im echten Portal (assets/js/suchsel.js).
Gitter, Wortlisten und Aufgabe 2 werden aus den Original-Seiten gelesen (Stand origin/main).
Übersicht und Spiel stehen auf einer Seite: Wer ein Suchsel wählt, spielt es direkt darunter.

    python3 entwuerfe/konzept-5-garden/werkzeug/suchsel.py
"""
import html
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import FUSS, ENTWURF, REPO, PORTAL, e  # noqa: E402


def git(name):
    return subprocess.check_output(["git", "-C", REPO, "show", "origin/main:" + name]).decode("utf-8")


proj = json.loads(git("projects.json"))
proj = proj if isinstance(proj, list) else proj.get("projects", [])
such = [p for p in proj if p.get("type") == "Interaktives Suchsel" and p.get("sichtbar", True) is not False]


def nach(p):
    return (p.get("folge") if p.get("folge") is not None else 99, p["title"])


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


DATEN = []
for p in such:
    q = git(p["path"] + "index.html")
    gitter = re.search(r'data-gitter="([^"]+)"', q).group(1)
    woerter = [[w, text(s)] for w, s in re.findall(r'<li data-wort="([^"]+)">([^<]+)</li>', q)]
    a2 = q[q.index('id="a2"'):]
    a2 = a2[:a2.index("</section>")]
    stufe = int(re.search(r'data-stufe="(\d)"', a2).group(1))
    op = text(re.search(r'<strong class="lp-op">(.*?)</strong>', a2).group(1))
    auftrag = text(re.search(r'<p class="lp-auftrag">(.*?)</p>', a2, re.S).group(1))[len(op):].strip()
    hilfe = [text(x) for x in re.findall(r"<li>(.*?)</li>", a2, re.S)]
    DATEN.append({
        "id": p["path"].rstrip("/").split("/")[-1].replace("suchsel-", ""),
        "titel": p["title"].replace("Suchsel: ", "").replace(" – ", ": "), "fach": p["subject"], "klasse": p.get("grade", ""),
        "reihe": p.get("reihe", "Suchsel"), "folge": p.get("folge"), "dauer": p.get("dauer", ""),
        "gitter": gitter, "woerter": woerter, "stufe": stufe, "op": op, "auftrag": auftrag, "hilfe": hilfe,
        "pdf": PORTAL + p["dateien"][0]["pfad"] if p.get("dateien") else "",
    })

# Übersicht: nach Fach, dann Reihe (Reihenfolge wie im Portal: erstes Vorkommen), dann Stunde
gruppen = []
for fach in ("Biologie", "Geografie"):
    fp = sorted([d for d in DATEN if d["fach"] == fach], key=lambda d: (d["folge"] if d["folge"] is not None else 99, d["titel"]))
    reihen = []
    for d in fp:
        if d["reihe"] not in reihen:
            reihen.append(d["reihe"])
    teile = []
    for r in reihen:
        items = "".join(
            '<li><a class="su-g-wahl" href="#s-%s" data-id="%s"><span class="su-g-titel">%s</span>'
            '<span class="su-g-meta">%d Wörter%s</span></a></li>'
            % (d["id"], d["id"], e(d["titel"]), len(d["woerter"]),
               (", Stunde %d" % d["folge"]) if d["folge"] is not None and d["reihe"] != "Suchsel" else "")
            for d in fp if d["reihe"] == r)
        teile.append('<div class="su-g-reihe"><h3>%s</h3><ul class="su-g-liste">%s</ul></div>'
                     % (e("Weitere Themen" if r == "Suchsel" else r), items))
    gruppen.append('<section class="su-g-fach" data-fach="%s" aria-labelledby="h-%s"><h2 id="h-%s">%s, %s</h2><div class="su-g-reihen">%s</div></section>'
                   % (fach, fach.lower(), fach.lower(), fach, fp[0]["klasse"] if fp else "", "".join(teile)))

SEITE = bauen.kopf("Suchsel", "Fachbegriffe im Buchstabengitter finden. Am Bildschirm spielen oder als Blatt ausdrucken.", "suchsel") + """
<main id="inhalt" class="su-g">
<section class="titel rahmen" aria-labelledby="h-su">
  <div class="titel-text">
    <div><h1 id="h-su">Suchsel</h1>
      <p class="lead" style="margin-top:1.25rem">Finde die Fachbegriffe im Buchstabengitter. Spiele am Bildschirm oder drucke das Blatt aus.</p></div>
    <aside class="lm-g-legende" aria-labelledby="h-so"><p><b id="h-so">So spielst du</b></p>
      <p class="klein">Ziehe mit dem Finger über ein Wort. Oder tippe erst den ersten, dann den letzten Buchstaben an. Die Wörter stehen waagerecht oder senkrecht. Du darfst dir alles vorlesen lassen.</p></aside>
  </div>
</section>
<noscript><p class="rahmen">Das Suchsel am Bildschirm braucht JavaScript. Die Blätter zum Ausdrucken findest du im Portal.</p></noscript>
<section class="abschnitt rahmen su-g-auswahl" aria-labelledby="h-wahl">
  <div class="abschnitt-kopf"><h2 id="h-wahl">Wähle ein Suchsel</h2>
    <div class="su-g-filter" role="group" aria-label="Fach wählen">
      <button type="button" class="su-g-fknopf" data-f="" aria-pressed="true">Alle</button>
      <button type="button" class="su-g-fknopf" data-f="Biologie" aria-pressed="false">Biologie</button>
      <button type="button" class="su-g-fknopf" data-f="Geografie" aria-pressed="false">Geografie</button></div></div>
  <p class="klein neben" id="su-zahl" aria-live="polite">%d Suchsel</p>
  %s
</section>
<section class="abschnitt rahmen su-g-spiel" id="su-spiel" aria-labelledby="su-titel" hidden>
  <p class="klein neben"><span id="su-ort"></span>. <a href="#h-wahl">Anderes Suchsel wählen</a></p>
  <h2 id="su-titel" tabindex="-1">Suchsel</h2>
  <section class="lm-g-aufgabe" aria-labelledby="a1"><p class="lm-g-kopf"><b id="a1">Aufgabe 1</b><span class="lm-g-niveau" title="Niveau Mindest">●○○</span></p>
    <p class="lm-g-auftrag" id="su-a1"></p></section>
  <div class="su-g-feld">
    <div class="su-g-links"><p class="su-g-zaehler" id="su-zaehler" aria-live="polite"></p>
      <div class="su-g-gitter" id="su-gitter" role="grid"></div>
      <div class="lm-g-leiste"><button type="button" class="knopf" id="su-tipp">Tipp</button><button type="button" class="knopf" id="su-neu">Neu beginnen</button></div>
      <p class="lm-g-rm" id="su-rm" aria-live="polite"></p></div>
    <div class="su-g-rechts"><p class="su-g-wl-titel"><b>Wortliste</b></p><ul class="su-g-woerter" id="su-woerter" aria-label="Wortliste"></ul>
      <p class="klein neben">Das ß steht im Gitter als SS.</p></div>
  </div>
  <section class="lm-g-aufgabe" aria-labelledby="a2"><p class="lm-g-kopf"><b id="a2">Aufgabe 2</b><span class="lm-g-niveau" id="su-n2"></span></p>
    <p class="lm-g-auftrag" id="su-a2"></p><div id="su-hilfe"></div>
    <label class="vh" for="su-schreib">Schreibraum für Aufgabe 2</label><textarea class="lm-g-schreib" id="su-schreib" rows="5"></textarea></section>
  <p class="su-g-druck"><a class="knopf voll" id="su-pdf" href="#" target="_blank" rel="noopener">Blatt zum Ausdrucken (PDF)</a></p>
  <p class="klein neben">Gefundene Wörter und dein Text bleiben nur auf diesem Gerät.</p>
</section>
</main>
<script type="application/json" id="su-daten">""" % (len(DATEN), "".join(gruppen)) + json.dumps(DATEN, ensure_ascii=False).replace("</", "<\\/") + """</script>
<script src="suchsel.js" defer></script>
""" + FUSS
open(os.path.join(ENTWURF, "suchsel.html"), "w", encoding="utf-8").write(SEITE)
print("suchsel.html geschrieben: %d Suchsel." % len(DATEN))
