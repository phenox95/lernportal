#!/usr/bin/env python3
"""Baut die Begriffsseite (begriffe.html) aus den Spielinhalten der Präsentationen im Portal.
Wie im echten Portal (assets/js/begriffe.js) gibt es keine zweite Liste: Quelle sind die Blöcke
<script type="application/json" id="lp-spiel-daten"> und nur Blöcke mit "geprueft": true.
Ein Begriff, der in mehreren Stunden vorkommt, steht einmal da, mit allen Stunden als Fundstelle.
Die Liste steht fertig im HTML (ohne JavaScript lesbar). begriffe.js filtert und deckt auf.

    python3 entwuerfe/konzept-5-garden/werkzeug/begriffe.py
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import e, FUSS, ENTWURF, REPO, PORTAL, projekte, stunden_titel, felder, symbol, titel  # noqa: E402

KURZ = {"Biologie": "Bio", "Geografie": "Geo"}


def projekt_zu(pfad):
    """Projekt, dessen Pfad am längsten zum Pfad der Präsentation passt."""
    best = None
    for p in projekte:
        if p["subject"] in KURZ and pfad.startswith(p["path"]) and (best is None or len(p["path"]) > len(best["path"])):
            best = p
    return best


def sortkey(w):
    w = w.lower()
    for a, b in (("ä", "a"), ("ö", "o"), ("ü", "u"), ("ß", "ss")):
        w = w.replace(a, b)
    return re.sub(r"[^a-z0-9 ]", "", w)


begriffe = {}
for wurzel, _, dateien in os.walk(REPO):
    if "/entwuerfe" in wurzel or "/.git" in wurzel or "/labor" in wurzel:
        continue
    for d in dateien:
        if not d.endswith(".html"):
            continue
        pfad = os.path.join(wurzel, d)
        s = open(pfad, encoding="utf-8").read()
        m = re.search(r'<script[^>]*id="lp-spiel-daten"[^>]*>(.*?)</script>', s, re.S)
        if not m:
            continue
        try:
            daten = json.loads(m.group(1))
        except ValueError:
            continue
        if daten.get("geprueft") is not True:
            continue
        rel = os.path.relpath(wurzel, REPO).replace(os.sep, "/") + "/"
        p = projekt_zu(rel)
        if not p:
            continue
        klasse = re.sub(r"\D", "", p.get("grade", ""))
        quelle = {"fach": p["subject"], "klasse": klasse, "titel": stunden_titel(p), "link": PORTAL + rel, "tf": p.get("themenfeld") or ""}
        for paar in daten.get("paare", []):
            if not isinstance(paar, list) or len(paar) < 2:
                continue
            wort, erkl = paar[0].strip(), paar[1].strip()
            silben = paar[2].strip() if len(paar) > 2 and paar[2] else ""
            k = sortkey(wort)
            if not k:
                continue
            k = k + "|" + p["subject"]   # gleiches Wort in Bio und Geo kann etwas anderes bedeuten (Ausbruch)
            if False:
                continue
            b = begriffe.setdefault(k, {"wort": wort, "erkl": erkl, "silben": silben, "quellen": []})
            if not any(q["link"] == quelle["link"] for q in b["quellen"]):
                b["quellen"].append(quelle)

liste = sorted(begriffe.items(), key=lambda kv: kv[0])
buchstaben = {}
for k, b in liste:
    bu = k[0].upper() if k[0].isalpha() else "#"
    buchstaben.setdefault(bu, []).append(b)

ALPHA = [chr(c) for c in range(ord("A"), ord("Z") + 1)]
leiste = "".join(('<a href="#b-%s" data-bu="%s">%s</a>' % (b, b, b)) if b in buchstaben else '<span class="leer" aria-hidden="true">%s</span>' % b for b in ALPHA)

def silben_passen(wort, silben):
    """Silben nur zeigen, wenn sie zum Wort passen (Daten aus den Spielen enthalten Tippfehler, z. B. Ge-burts-ra-te)."""
    if "-" not in silben:
        return False
    w = re.sub(r"\s*\(.*?\)", "", wort).lower().replace(" ", "").replace("-", "")
    t = silben.lower().replace("-", "").replace(" ", "")
    return w == t or (w.startswith(t) and len(t) >= 6)


def eintrag(b, nur_tf=None):
    faecher = sorted({q["fach"] for q in b["quellen"]})
    klassen = sorted({q["klasse"] for q in b["quellen"]})
    fund = "".join('<li><a href="%s">%s %s: %s</a></li>' % (e(q["link"]), KURZ[q["fach"]], e(q["klasse"]), e(q["titel"])) for q in b["quellen"])
    silben = ('<span class="bg-silben">%s</span>' % e(b["silben"])) if silben_passen(b["wort"], b["silben"]) else ""
    return ('<li class="bg-eintrag" data-f="%s" data-k="%s">'
            '<h3 class="bg-wort"><button type="button" class="bg-wort-knopf" tabindex="-1">%s</button>%s</h3>'
            '<p class="bg-erkl">%s</p><ul class="bg-fund klein">%s</ul></li>'
            % (" ".join(KURZ[f].lower() for f in faecher), " ".join(klassen), e(b["wort"]), silben, e(b["erkl"][:1].upper() + b["erkl"][1:]), fund))


register = ""
for bu in sorted(buchstaben):
    register += ('<section class="bg-gruppe" id="b-%s" aria-labelledby="h-b-%s"><h2 class="bg-bu" id="h-b-%s">%s</h2><ul class="bg-liste">%s</ul></section>'
                 % (bu, bu, bu, bu, "".join(eintrag(b) for b in buchstaben[bu])))

# Nach Thema: je Fach die Themenfelder in RLP-Reihenfolge, darin die Begriffe von A bis Z
themen = ""
sprung = ""
for fach in ("Biologie", "Geografie"):
    for t in felder[fach]:
        drin = [b for _, b in liste if any(q["fach"] == fach and q["tf"] == t["nr"] for q in b["quellen"])]
        if not drin:
            continue
        gid = "t-%s-%s" % (KURZ[fach].lower(), t["nr"].replace(".", "-"))
        sprung += '<a href="#%s" data-bu="%s">%s %s %s</a>' % (gid, gid[2:], symbol(t["icon"]), KURZ[fach], e(t["kurz"]))
        themen += ('<section class="bg-gruppe bg-tgruppe" id="%s" aria-labelledby="h-%s"><div class="bg-tf-kopf">%s<p class="bg-tf-nr klein neben">%s %s</p><h2 class="bg-tf" id="h-%s">%s</h2>'
                   '<p class="bg-tf-zahl klein">%d Begriffe</p><div class="bg-ueben-wahl"><button type="button" class="knopf voll" data-ueben="quiz" data-gruppe="%s">Quiz</button><button type="button" class="knopf" data-ueben="karten" data-gruppe="%s">Karteikarten</button></div></div><ul class="bg-liste">%s</ul></section>'
                   % (gid, gid, symbol(t["icon"]), fach, t["nr"], gid, e(titel(t["titel"])), len(drin), gid, gid, "".join(eintrag(b) for b in drin)))

zahl_bio = sum(1 for _, b in liste if any(q["fach"] == "Biologie" for q in b["quellen"]))
zahl_geo = sum(1 for _, b in liste if any(q["fach"] == "Geografie" for q in b["quellen"]))

SEITE = bauen.kopf("Begriffe", "Fachbegriffe aus Biologie und Geografie, Klasse 7 bis 10, einfach erklärt.", "begriffe") + """
<main id="inhalt">
<section class="titel rahmen" aria-labelledby="h-bg">
  <div class="titel-text">
    <div>
      <h1 id="h-bg">Begriffe</h1>
      <p class="lead" style="margin-top:1.25rem">Alle Fachbegriffe aus unseren Stunden, kurz erklärt.</p>
    </div>
    <div><p class="neben mass">Unter jedem Begriff steht, in welcher Stunde er vorkommt. Zum Üben kannst du die Erklärungen verdecken.</p>
    <p class="bg-zahlen klein"><span><b>""" + str(len(liste)) + """</b> Begriffe</span><span class="bne-z-bio">""" + str(zahl_bio) + """ Biologie</span><span class="bne-z-geo">""" + str(zahl_geo) + """ Geografie</span></p></div>
  </div>
</section>
<section class="rahmen bg-werkzeug" aria-label="Begriffe suchen und filtern">
  <div class="filter">
    <div class="filter-feld bg-suche"><label for="bg-suche"><b>Suchen</b></label><input type="search" id="bg-suche" autocomplete="off" placeholder="zum Beispiel Zelle"></div>
    <div class="filter-feld"><label for="bg-klasse"><b>Klasse</b></label><select id="bg-klasse"><option value="">Alle Klassen</option><option value="7">Klasse 7</option><option value="8">Klasse 8</option><option value="9">Klasse 9</option><option value="10">Klasse 10</option></select></div>
  </div>
  <div class="bg-wahl" role="group" aria-label="Fach"><button type="button" class="f-thema" data-f="" aria-pressed="true">Alle</button><button type="button" class="f-thema" data-f="bio" aria-pressed="false">Biologie</button><button type="button" class="f-thema" data-f="geo" aria-pressed="false">Geografie</button>
  <button type="button" class="f-thema bg-ueben" id="bg-ueben" aria-pressed="false">Erklärungen verdecken</button></div>
  <p class="klein neben bg-ueben-tipp" id="bg-ueben-tipp" hidden>Lies den Begriff und erkläre ihn dir selbst. Tippe dann auf den Begriff und prüfe.</p>
  <p class="klein bg-treffer" id="bg-treffer" aria-live="polite"></p>
  <div class="bg-ansicht" role="group" aria-label="Sortierung"><span class="klein"><b>Sortieren</b></span><button type="button" class="f-thema" data-ansicht="az" aria-pressed="true">A bis Z</button><button type="button" class="f-thema" data-ansicht="thema" aria-pressed="false">Nach Thema</button></div>
  <nav class="bg-leiste" id="bg-leiste-az" aria-label="Buchstaben">""" + leiste + """</nav>
  <nav class="bg-leiste bg-leiste-thema" id="bg-leiste-thema" aria-label="Themen">""" + sprung + """</nav>
</section>
<section class="rahmen bg-register" id="bg-register"><div class="bg-ansicht-az" id="bg-az">""" + register + """</div>
<div class="bg-ansicht-thema" id="bg-thema"><h2 class="vh">Begriffe nach Thema</h2>
<section class="bg-uebung" id="bg-uebung" aria-labelledby="bg-u-titel" hidden><p class="klein neben" id="bg-u-thema"></p><h2 id="bg-u-titel" class="bg-u-titel"></h2><div id="bg-u-feld" aria-live="polite"></div><p><button type="button" class="knopf" id="bg-u-schliessen">Übung beenden</button></p></section>""" + themen + """</div>
<p class="bg-nichts" id="bg-nichts" hidden>Kein Begriff gefunden. Prüfe die Schreibweise oder wähle „Alle“.</p>
</section>
<section class="rahmen abschnitt bg-hinweis-abschnitt"><p class="klein neben mass">Die Erklärungen stammen aus den geprüften Spielen der Präsentationen. Neue Stunden bringen ihre Begriffe automatisch mit.</p></section>
</main>
<script src="begriffe.js" defer></script>
"""
SEITE += FUSS
open(os.path.join(ENTWURF, "begriffe.html"), "w", encoding="utf-8").write(SEITE)
print("begriffe.html geschrieben, %d Begriffe (Bio %d, Geo %d), %d Buchstaben." % (len(liste), zahl_bio, zahl_geo, len(buchstaben)))
