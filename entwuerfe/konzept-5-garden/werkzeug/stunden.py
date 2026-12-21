#!/usr/bin/env python3
"""Baut stunde.html: eine Stundenseite für jede Stunde im Portal und die Übersicht „Alle Stunden“.
Quelle ist projects.json (wie die Stundenseiten im echten Portal), Begriffe kommen aus den Blöcken
lp-spiel-daten der Präsentationen (nur "geprueft": true). Alles steht fertig im HTML.
stunde.js zeigt nur die gewählte Stunde (Adresse stunde.html#b9-gesundheit-allergie) oder die Übersicht.
Ohne JavaScript stehen Übersicht und alle Stunden untereinander.

    python3 entwuerfe/konzept-5-garden/werkzeug/stunden.py
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import e, FUSS, ENTWURF, REPO, PORTAL, projekte, stunden_titel, felder  # noqa: E402

STUNDE = ("Materialseite", "Interaktive Präsentation", "Präsentation")
FACH = {"Biologie": ("b", "biologie.html", "bio"), "Geografie": ("g", "geografie.html", "geo")}
# Schon im neuen Stil nachgebaut: Pfad im Portal -> Seite im Entwurf
NEU = {"biologie/klasse-9/gesundheit/allergie/praesentation/": "praesentation-allergie.html",
       "geografie/klasse-9/ressourcen/erneuerbare-energien/praesentation/": "praesentation-erneuerbare-energien.html",
       "biologie/klasse-9/nervensystem/nervenzelle/": "lernmodul-nervenzelle.html",
       "biologie/klasse-10/gesundheit/energydrinks/praesentation/": "praesentation-energydrinks.html"}
for p in projekte:
    if p.get("type") == "Interaktives Suchsel":
        NEU[p["path"]] = "suchsel.html#s-" + p["path"].rstrip("/").split("/")[-1].replace("suchsel-", "")
EIGENE_SEITE = {"biologie/klasse-9/gesundheit/allergie/": "stunde-allergie.html"}


def sid(p):
    teile = p["path"].strip("/").split("/")
    return FACH[p["subject"]][0] + re.sub(r"\D", "", teile[1]) + "-" + "-".join(teile[2:])


def ziel(pfad):
    return NEU.get(pfad, PORTAL + pfad)


def klasse(p):
    return re.sub(r"Klasse ", "", p.get("grade", ""))


def tf_name(p):
    for t in felder.get(p["subject"], []):
        if t["nr"] == p.get("themenfeld"):
            return t["kurz"]
    return ""


def reihe(p):
    return (p.get("reihe") or tf_name(p) or "Weitere Stunden").replace(" – ", " und ")


# Begriffe je Stunde aus den Präsentationen
def begriffe_zu(p):
    gefunden, gesehen = [], set()
    pfade = [d["pfad"] for d in p.get("dateien", []) if d["art"] == "Präsentation"]
    if p["type"] != "Materialseite":
        pfade.append(p["path"] if p["path"].endswith("praesentation/") else p["path"] + "praesentation/")
        pfade.append(p["path"])
    for pf in pfade:
        datei = os.path.join(REPO, pf, "index.html")
        if not os.path.exists(datei):
            continue
        m = re.search(r'<script[^>]*id="lp-spiel-daten"[^>]*>(.*?)</script>', open(datei, encoding="utf-8").read(), re.S)
        if not m:
            continue
        try:
            d = json.loads(m.group(1))
        except ValueError:
            continue
        if d.get("geprueft") is not True:
            continue
        for paar in d.get("paare", []):
            if isinstance(paar, list) and len(paar) >= 2 and paar[0].strip().lower() not in gesehen:
                gesehen.add(paar[0].strip().lower())
                gefunden.append((paar[0].strip(), paar[1].strip(), (paar[2] or "").strip() if len(paar) > 2 else ""))
    return gefunden


stunden = [p for p in projekte if p["type"] in STUNDE and p["subject"] in FACH]
stunden.sort(key=lambda p: (p["subject"], int(re.sub(r"\D", "", p["grade"])[:2] or 0), reihe(p), 99 if p.get("folge") is None else p["folge"], p["title"]))
alle_sichtbar = [p for p in projekte if p["subject"] in FACH]


def reihe_von(p):
    return [q for q in stunden if q["subject"] == p["subject"] and q["grade"] == p["grade"] and reihe(q) == reihe(p)]


def material(p):
    """Material einer Stunde: Präsentation, Arbeitsblätter, Übungen. Interaktive Präsentationen sind selbst die Präsentation."""
    liste = []
    if p["type"] != "Materialseite":
        liste.append(("Präsentation", p["path"], "Präsentation", None))
    for d in p.get("dateien", []):
        liste.append((d["titel"], d["pfad"], d["art"], d.get("stufe")))
    # Lernmodule, Simulationen und Übungen derselben Stunde (gleiche Reihe und Nummer)
    for q in alle_sichtbar:
        if q is p or q in stunden or q["type"] == "Interaktives Suchsel":
            continue
        if q.get("reihe") and q.get("reihe") == p.get("reihe") and q.get("folge") == p.get("folge") and q["grade"] == p["grade"]:
            liste.append((q["title"].split(" – ")[-1], q["path"], q["type"], None))
    return liste


ART = {"Präsentation": "Präsentation", "Arbeitsblatt": "Arbeitsblatt (PDF)", "Übung": "Übung", "Spiel": "Spiel", "Hilfe": "Hilfe",
       "Lernmodul": "Lernmodul", "Simulation": "Simulation", "Interaktive Übung": "Übung", "Interaktive Anwendung": "Übung", "Arbeitsblatt (Seite)": "Arbeitsblatt"}


def niveau(s):
    return ' <span class="lm-g-niveau" title="Niveau %s">%s</span>' % (("Mindest", "Regel", "Erweiterung")[s - 1], "●" * s + "○" * (3 - s)) if s in (1, 2, 3) else ""


def stunden_link(q):
    return EIGENE_SEITE.get(q["path"], "stunde.html#" + sid(q))


def detail(p):
    fach_k, fach_seite, _ = FACH[p["subject"]]
    r = reihe_von(p)
    i = r.index(p)
    nr = (" Stunde %d" % p["folge"]) if p.get("folge") else ""
    pfadzeile = '<a href="%s">%s</a>, Klasse %s,%s im Thema %s' % (fach_seite, p["subject"], e(klasse(p)), nr, e(reihe(p)))
    mat = material(p)
    praes = [m for m in mat if m[2] == "Präsentation"]
    start = ""
    if praes:
        start = ('<div class="st-start"><a class="knopf voll" href="%s">Präsentation öffnen</a><p class="klein neben">Für das Board. '
                 'Der Link öffnet %s.</p></div>' % (e(ziel(praes[0][1])), "den Entwurf im neuen Stil" if praes[0][1] in NEU else "die Präsentation im jetzigen Portal"))
    zeilen = []
    for t, pf, art, st in mat:
        zusatz = "im neuen Stil" if pf in NEU else ("öffnet als PDF" if pf.endswith(".pdf") else "im jetzigen Portal")
        zeilen.append('<li><span class="sd-art">%s</span><a href="%s">%s</a>%s<span class="klein neben">%s</span></li>'
                      % (e(ART.get(art, art)), e(ziel(pf)), e(t), niveau(st), zusatz))
    bg = begriffe_zu(p)
    bg_html = ""
    if bg:
        bg_html = ('<section class="abschnitt rahmen" aria-labelledby="h-bg-%(id)s"><div class="abschnitt-kopf"><h2 id="h-bg-%(id)s">Begriffe der Stunde</h2>'
                   '<p class="mass">%(n)d Begriffe. <a href="begriffe.html">Alle Begriffe und Üben</a> · <a href="karteikasten.html#%(id)s">Im Karteikasten wiederholen</a></p></div>'
                   '<ul class="st-begriffe">%(li)s</ul></section>') % {
            "id": sid(p), "n": len(bg),
            "li": "".join('<li><b>%s</b>%s<span>%s</span></li>' % (e(w), '<span class="bg-silben">%s</span>' % e(s) if s else "", e(x)) for w, x, s in bg)}
    reihe_li = "".join('<li%s><span class="sd-nr">%s</span>%s</li>' % (
        ' class="jetzt" aria-current="page"' if q is p else "", q.get("folge") if q.get("folge") is not None else "·",
        e(stunden_titel(q)) if q is p else '<a href="%s">%s</a>' % (stunden_link(q), e(stunden_titel(q)))) for q in r)
    weiter = []
    if i > 0:
        weiter.append('<a href="%s">Vorige Stunde: %s</a>' % (stunden_link(r[i - 1]), e(stunden_titel(r[i - 1]))))
    if i < len(r) - 1:
        weiter.append('<a href="%s">Nächste Stunde: %s</a>' % (stunden_link(r[i + 1]), e(stunden_titel(r[i + 1]))))
    verweise = ""
    vs = [v for v in p.get("verweise", []) if any(q["path"] == v["pfad"] for q in projekte)]
    if vs:
        def vz(v):
            q = next(q for q in projekte if q["path"] == v["pfad"])
            href = stunden_link(q) if q in stunden else ziel(q["path"])
            return '<li><a href="%s">%s</a><span class="klein neben">%s</span></li>' % (e(href), e(stunden_titel(q)), e(v["grund"]))
        verweise = '<div><h2 id="h-vw-%s">Passt dazu</h2><ul class="st-material">%s</ul></div>' % (sid(p), "".join(vz(v) for v in vs))
    else:
        verweise = '<div></div>'
    infos = []
    if p.get("dauer"):
        infos.append("Dauer: " + p["dauer"])
    if p.get("niveau"):
        infos.append("Niveaustufen " + p["niveau"])
    if p.get("themenfeld"):
        infos.append("Themenfeld %s %s" % (p["themenfeld"], tf_name(p)))
    return """<article class="sd-stunde" id="%(id)s" data-fach="%(fk)s" aria-labelledby="h-%(id)s">
<section class="titel rahmen">
  <p class="klein neben">%(pfad)s</p>
  <div class="titel-text">
    <div><h1 id="h-%(id)s">%(titel)s</h1><p class="lead" style="margin-top:1.25rem">%(desc)s</p><p class="klein neben sd-infos">%(infos)s</p></div>
    %(start)s
  </div>
</section>
<section class="abschnitt rahmen st-zwei">
  <div><h2>Material</h2><ul class="st-material sd-material">%(mat)s</ul></div>
  <div><h2>In diesem Thema</h2><ol class="sd-reihe">%(reihe)s</ol><p class="sd-weiter">%(weiter)s</p></div>
</section>
%(bg)s
<section class="abschnitt rahmen st-zwei">
  %(verweise)s
  <div><h2>Mit der Klasse teilen</h2><p class="mass">Die Klasse scannt den Code mit der Handykamera. Sie kommt dann genau auf diese Seite.</p>
    <div class="sd-teilen" data-teilen="%(id)s"><p class="klein neben">Der Code erscheint hier, sobald die Seite geladen ist.</p></div></div>
</section>
<p class="rahmen klein neben sd-zurueck"><a href="stunde.html">Alle Stunden</a> · <a href="%(portal)s">Diese Stunde im jetzigen Portal</a></p>
</article>
""" % {"id": sid(p), "fk": fach_k, "pfad": pfadzeile, "titel": e(stunden_titel(p)), "desc": e(p.get("description", "")),
       "infos": e(" · ".join(infos)), "start": start, "mat": "".join(zeilen), "reihe": reihe_li, "weiter": "".join(weiter),
       "bg": bg_html, "verweise": verweise, "portal": PORTAL + p["path"]}


# Übersicht: Fach, Klasse, Reihe
gruppen = []
for p in stunden:
    k = (p["subject"], klasse(p), reihe(p))
    if not gruppen or gruppen[-1][0] != k:
        gruppen.append((k, []))
    gruppen[-1][1].append(p)


def zeile(p):
    praes = any(m[2] == "Präsentation" for m in material(p))
    ab = sum(1 for m in material(p) if m[2] == "Arbeitsblatt")
    marken = []
    if praes:
        marken.append("Präsentation")
    if ab:
        marken.append("%d Arbeitsbl%s" % (ab, "att" if ab == 1 else "ätter"))
    if p["path"] in EIGENE_SEITE:
        marken.append("im neuen Stil")
    return ('<li data-praes="%s"><span class="sd-nr">%s</span><a href="%s">%s</a><span class="klein neben">%s</span></li>'
            % ("ja" if praes else "nein", p.get("folge") if p.get("folge") is not None else "·", stunden_link(p), e(stunden_titel(p)), e(" · ".join(marken))))


liste = "".join('<section class="sd-gruppe" data-fach="%s" data-klasse="%s"><h3><span class="sd-fach %s">%s</span> Klasse %s: %s</h3><ol class="sd-liste">%s</ol></section>'
                % (FACH[k[0]][0], e(re.sub(r"\D.*", "", k[1])), FACH[k[0]][2], k[0], e(k[1]), e(k[2]), "".join(zeile(p) for p in ps)) for k, ps in gruppen)
n_praes = sum(1 for p in stunden if any(m[2] == "Präsentation" for m in material(p)))

SEITE = bauen.kopf("Alle Stunden: Lernportal (Entwurf 5)", "Jede Stunde mit Präsentation, Arbeitsblättern, Begriffen und dem Weg durch das Thema.", "stunden")
SEITE += """<main id="inhalt" class="sd-seite">
<div class="sd-uebersicht" id="alle">
<section class="titel rahmen" aria-labelledby="h-alle">
  <p class="klein neben">Stunden</p>
  <div class="titel-text">
    <div><h1 id="h-alle">Alle Stunden</h1>
      <p class="lead" style="margin-top:1.25rem">Jede Stunde hat eine Seite. Dort findest du die Präsentation, die Arbeitsblätter und die Begriffe.</p></div>
    <aside class="lm-g-legende"><p><b>In Zahlen</b></p><p class="klein">%(n)d Stunden, davon %(np)d mit Präsentation. Eine Stunde ist schon ganz im neuen Stil: Allergie (Biologie, Klasse 9).</p></aside>
  </div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-liste">
  <h2 class="vh" id="h-liste">Stunden nach Fach und Thema</h2>
  <div class="filter" id="sd-filter" hidden>
    <div class="filter-feld"><label for="sd-fach"><b>Fach</b></label><select id="sd-fach"><option value="">Beide Fächer</option><option value="b">Biologie</option><option value="g">Geografie</option></select></div>
    <div class="filter-feld"><label for="sd-klasse"><b>Klasse</b></label><select id="sd-klasse"><option value="">Alle Klassen</option><option>7</option><option>8</option><option>9</option><option>10</option></select></div>
    <div class="filter-feld sd-knopf-feld"><button type="button" class="f-thema" id="sd-praes" aria-pressed="false">Nur mit Präsentation</button></div>
  </div>
  <p class="klein neben" id="sd-zahl" aria-live="polite"></p>
  <div class="sd-gruppen">%(liste)s</div>
</section>
</div>
<div class="sd-details">
%(details)s
</div>
</main>
<script src="qrcode.js" defer></script>
<script src="stunde.js" defer></script>
""" % {"n": len(stunden), "np": n_praes, "liste": liste, "details": "".join(detail(p) for p in stunden if p["path"] not in EIGENE_SEITE)}
SEITE += FUSS
open(os.path.join(ENTWURF, "stunde.html"), "w", encoding="utf-8").write(SEITE)

# Daten für den Karteikasten und die Do Now im Lehrkraft-Bereich: Begriffe je Stunde
kasten = []
for p in stunden:
    bg = begriffe_zu(p)
    if bg:
        kasten.append({"id": sid(p), "titel": stunden_titel(p), "fach": p["subject"], "klasse": klasse(p), "reihe": reihe(p),
                       "folge": p.get("folge"), "paare": [[w, x] for w, x, s in bg]})
open(os.path.join(ENTWURF, "daten", "stunden-begriffe.js"), "w", encoding="utf-8").write(
    "/* Erzeugt von werkzeug/stunden.py aus den geprüften Begriffen der Präsentationen. */\nwindow.STUNDEN_BEGRIFFE = "
    + json.dumps(kasten, ensure_ascii=False, separators=(",", ":")) + ";\n")
print("stunde.html: %d Stunden, %d mit Präsentation, %d mit Begriffen." % (len(stunden), n_praes, len(kasten)))
