#!/usr/bin/env python3
"""Prüft Portal-Daten: projects.json, themenfelder.json, Pfade, Dateilisten.

Aufruf im Repo-Stamm:  python3 tools/check.py
Exit-Code 1 bei Fehlern, Warnungen brechen nicht ab.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAEHER = {"Biologie", "Geografie", "Interaktiv"}
ARTEN = {"Präsentation", "Arbeitsblatt", "Übung", "Spiel", "Hilfe", "Lernweg"}
fehler, warn = [], []


def err(m): fehler.append(m)
def wrn(m): warn.append(m)


def laden(name):
    try:
        return json.loads((ROOT / name).read_text(encoding="utf-8"))
    except Exception as e:
        err(f"{name}: nicht lesbar ({e})")
        return None


def pfad_ok(p):
    """Relativer Pfad ohne .., Datei oder Ordner mit index.html."""
    if p.startswith("https://"):
        return True
    if p.startswith("/") or ".." in p.split("/") or re.match(r"^[a-z]+:", p):
        return False
    ziel = ROOT / p
    return ziel.is_file() or (ziel.is_dir() and (ziel / "index.html").is_file())


projekte = laden("projects.json") or []
bne = laden("bne.json") or {}
bne_nrn = {z.get("nr") for z in bne.get("ziele", [])}
alle_pfade = {p.get("path") for p in projekte}
tf = laden("themenfelder.json") or {}
nummern = {f: {t["nr"] for t in tf.get(f, [])} for f in ("Biologie", "Geografie")}

# Modelle, Filme und Werkzeuge je Themenfeld (Feld "ansehen", Seite themenfeld/)
for f in ("Biologie", "Geografie"):
    for t in tf.get(f, []):
        for a in t.get("ansehen", []):
            if not a.get("titel") or not a.get("pfad") or not pfad_ok(a["pfad"].split("#")[0]):
                err(f"themenfelder.json {f} {t['nr']}: ansehen „{a.get('titel', '?')}“ ohne Titel oder Pfad nicht gefunden ({a.get('pfad')})")

gesehen = set()
for i, p in enumerate(projekte):
    n = f"projects.json[{i}] „{p.get('title', '?')}“"
    beispiel = p.get("status") == "Beispiel"
    melde = wrn if beispiel else err
    for f in ("title", "subject", "grade", "type", "path"):
        if not p.get(f):
            err(f"{n}: Pflichtfeld „{f}“ fehlt")
    if p.get("subject") and p["subject"] not in FAEHER:
        err(f"{n}: subject „{p['subject']}“ unbekannt")
    if p.get("grade") and not re.match(r"^Klasse \d+(/\d+)?$|^Verschiedene$", p["grade"]):
        err(f"{n}: grade „{p['grade']}“ hat nicht die Form „Klasse 8“ oder „Klasse 7/8“")
    pa = p.get("path", "")
    if pa:
        if pa in gesehen:
            err(f"{n}: path „{pa}“ doppelt")
        gesehen.add(pa)
        if not pa.endswith("/"):
            err(f"{n}: path muss mit / enden")
        if not pfad_ok(pa):
            melde(f"{n}: Ordner/index.html für „{pa}“ fehlt" + (" (Beispiel)" if beispiel else ""))
        m = re.match(r"^(biologie|geografie)/klasse-(\d+)/", pa)
        if m:
            if m.group(1) != (p.get("subject") or "").lower():
                err(f"{n}: Fach passt nicht zum Pfad „{pa}“")
            if m.group(2) not in re.findall(r"\d+", p.get("grade", "")):
                err(f"{n}: Klasse passt nicht zum Pfad „{pa}“")
        elif re.match(r"^(werkzeuge|filme|uebungen)/[^/]+/$", pa):
            pass
        elif p.get("subject") in ("Biologie", "Geografie"):
            wrn(f"{n}: Pfad „{pa}“ folgt nicht <fach>/klasse-<n>/…")
        # Ordnerregel: <fach>/klasse-<n>/<themenfeld-slug>/…
        th0 = str(p.get("themenfeld") or "")
        if m and th0 in {t["nr"] for t in tf.get(p.get("subject"), [])}:
            slug = next(t["slug"] for t in tf[p["subject"]] if t["nr"] == th0)
            teile = pa.split("/")
            if len(teile) < 4 or teile[2] != slug:
                wrn(f"{n}: Pfad „{pa}“ sollte unter …/klasse-{m.group(2)}/{slug}/ liegen (Themenfeld {th0})")
    th = p.get("themenfeld")
    if th and re.match(r"^\d+\.\d+$", str(th)) and p.get("subject") in nummern:
        if th not in nummern[p["subject"]]:
            err(f"{n}: Themenfeld {th} steht nicht in themenfelder.json ({p['subject']})")
    if "folge" in p and (isinstance(p["folge"], bool) or not isinstance(p["folge"], (int, float))):
        err(f"{n}: folge muss eine Zahl sein")
    if "folge" in p and not p.get("reihe"):
        wrn(f"{n}: folge ohne reihe hat keine Wirkung")
    if p.get("datum") and not re.match(r"^\d{4}-\d{2}-\d{2}$", p["datum"]):
        err(f"{n}: datum nicht im Format JJJJ-MM-TT")
    # Querbezüge (optional): bne = Zielnummern 1–17, verweise = Pfade anderer Einträge
    b = p.get("bne")
    if b is not None:
        if not isinstance(b, list) or not all(isinstance(x, int) and 1 <= x <= 17 for x in b):
            err(f"{n}: bne muss eine Liste von Zahlen 1–17 sein")
        elif bne_nrn and not set(b) <= bne_nrn:
            err(f"{n}: bne enthält Ziele, die nicht in bne.json stehen")
    v = p.get("verweise")
    if v is not None:
        if not isinstance(v, list):
            err(f"{n}: verweise muss eine Liste sein")
        else:
            for k, x in enumerate(v):
                ziel = x if isinstance(x, str) else (x.get("pfad") if isinstance(x, dict) else None)
                if not ziel:
                    err(f"{n} verweise[{k}]: Pfad fehlt")
                elif ziel not in alle_pfade:
                    err(f"{n} verweise[{k}]: „{ziel}“ steht nicht in projects.json")
                elif ziel == p.get("path"):
                    err(f"{n} verweise[{k}]: Verweis auf sich selbst")
    for j, d in enumerate(p.get("dateien", [])):
        dn = f"{n} dateien[{j}] „{d.get('titel', '?')}“"
        for f in ("titel", "pfad", "art"):
            if not d.get(f):
                err(f"{dn}: Pflichtfeld „{f}“ fehlt")
        if d.get("art") and d["art"] not in ARTEN:
            wrn(f"{dn}: art „{d['art']}“ unbekannt (landet unter „Weitere“)")
        if d.get("stufe") not in (None, 1, 2, 3):
            err(f"{dn}: stufe muss 1, 2 oder 3 sein")
        if d.get("pfad") and not pfad_ok(d["pfad"]):
            melde(f"{dn}: Datei „{d['pfad']}“ fehlt oder Pfad unzulässig")
        if re.search(r"lrs", (d.get("titel", "") + d.get("pfad", "")), re.I):
            err(f"{dn}: Kennzeichnung „LRS“ in Titel/Dateiname nicht erlaubt")

# Begriffe: Feld begriffe (true) muss zu "geprueft" in den Spielinhalten (lp-spiel-daten) der Präsentationen passen
def hat_geprueft(eintrag):
    ordner = [eintrag.get("path", "")] + [d.get("pfad", "") for d in eintrag.get("dateien", []) if isinstance(d, dict)]
    for o in ordner:
        if not o or not o.endswith("/") or ".." in o.split("/") or o.startswith(("/", "https:")):
            continue
        f = ROOT / o / "index.html"
        if not f.is_file():
            continue
        m = re.search(r'<script[^>]*id="lp-spiel-daten"[^>]*>(.*?)</script>', f.read_text(encoding="utf-8", errors="ignore"), re.S)
        if not m:
            continue
        try:
            if json.loads(m.group(1)).get("geprueft") is True:
                return True
        except ValueError:
            err(f"{o}index.html: lp-spiel-daten ist kein gültiges JSON")
    return False


for i, p in enumerate(projekte):
    n = f"projects.json[{i}] „{p.get('title', '?')}“"
    if "fakten" in p and not isinstance(p["fakten"], bool):
        err(f"{n}: fakten muss true oder false sein")
    flag = p.get("begriffe")
    if flag is not None and not isinstance(flag, bool):
        err(f"{n}: begriffe muss true oder false sein")
        continue
    echt = hat_geprueft(p)
    if flag is True and not echt:
        err(f"{n}: begriffe ist true, aber keine Präsentation hat \"geprueft\": true in lp-spiel-daten")
    elif echt and flag is not True:
        err(f"{n}: Eine Präsentation hat \"geprueft\": true, im Eintrag fehlt \"begriffe\": true (sonst fehlen die Begriffe auf der Seite begriffe/)")

eintraege = {p.get("path") for p in projekte}
# auch Ordner, die eine Materialseite unter "dateien" führt (z. B. Präsentation Teil 2 einer Stunde in einem Nachbarordner)
eintraege |= {d.get("pfad") for p in projekte for d in (p.get("dateien") or []) if isinstance(d, dict) and str(d.get("pfad", "")).endswith("/")}
for idx in ROOT.glob("*/klasse-*/**/index.html"):
    ordner = idx.parent.relative_to(ROOT).as_posix() + "/"
    if "/lehrkraft/" in ordner:
        continue  # verschlüsselte Lehrkraft-Begleitansicht, gehört zur Stunde darüber (docs/praesentationen.md)
    if 'http-equiv="refresh"' in idx.read_text(encoding="utf-8", errors="ignore")[:800]:
        continue  # Weiterleitung von einer alten Adresse
    if any(e and (ordner.startswith(e) or e.startswith(ordner)) for e in eintraege):
        continue
    wrn(f"Ordner „{ordner}“ hat index.html, aber keinen Eintrag in projects.json")

for f, liste in tf.items():
    if f == "quelle":
        continue
    slugs = set()
    for t in liste:
        for k in ("nr", "titel", "klassen", "slug"):
            if not t.get(k):
                err(f"themenfelder.json {f} {t.get('nr', '?')}: „{k}“ fehlt")
        if t.get("slug") in slugs:
            err(f"themenfelder.json {f}: slug „{t['slug']}“ doppelt")
        slugs.add(t.get("slug"))
        if t.get("bild") and (not (ROOT / t["bild"].get("pfad", "")).is_file() or not t["bild"].get("alt") or not t["bild"].get("zeile")):
            err(f"themenfelder.json {f} {t.get('nr')}: bild braucht vorhandene Datei, alt und zeile (Bildnachweis)")

# Themenfeld-Verbindungen (optional): bezuege = [{fach, nr, grund}]
for f, liste in tf.items():
    if f == "quelle":
        continue
    for t in liste:
        for k, bz in enumerate(t.get("bezuege", [])):
            ok = isinstance(bz, dict) and bz.get("nr") in nummern.get(bz.get("fach"), set())
            if not ok:
                err(f"themenfelder.json {f} {t.get('nr')} bezuege[{k}]: Fach oder Nummer unbekannt")
            elif bz["fach"] == f and bz["nr"] == t["nr"]:
                err(f"themenfelder.json {f} {t.get('nr')} bezuege[{k}]: Verweis auf sich selbst")

vorkommen = {}
for ext in ("js", "css"):
    for f in ROOT.rglob(f"*.{ext}"):
        if ".git" in f.parts:
            continue
        vorkommen.setdefault(f.read_bytes(), []).append(f.relative_to(ROOT).as_posix())
for liste in vorkommen.values():
    if len(liste) > 1:
        wrn("Identische Dateien: " + ", ".join(liste))

# Impuls der Woche: Fotos (optional). Datei muss existieren, Beschreibung und Quelle sollen angegeben sein
impuls = laden("impuls.json") or {}
wochen = impuls.get("wochen") if isinstance(impuls.get("wochen"), list) else [impuls]
ohne_foto = 0
for w in wochen:
    wn = f"impuls.json „{w.get('frage', '?')[:40]}“"
    if not w.get("bild"):
        ohne_foto += 1
        continue
    b = w["bild"]
    if b.startswith("/") or ".." in b.split("/") or re.match(r"^[a-z]+:", b):
        err(f"{wn}: bild „{b}“ ist kein zulässiger relativer Pfad")
    elif not (ROOT / b).is_file():
        err(f"{wn}: Bilddatei „{b}“ fehlt")
    else:
        kb = (ROOT / b).stat().st_size / 1024
        if kb > 200:
            wrn(f"{wn}: Bild „{b}“ ist {kb:.0f} KB groß (Ziel: unter ca. 150 KB, WebP)")
        if not b.lower().endswith(".webp"):
            wrn(f"{wn}: Bild „{b}“ ist kein WebP")
    if not w.get("bildAlt"):
        wrn(f"{wn}: bildAlt fehlt (Beschreibung für Screenreader)")
    if not w.get("bildQuelle"):
        wrn(f"{wn}: bildQuelle fehlt (Urheber und Lizenz angeben)")
if ohne_foto:
    print(f"HINWEIS  Impuls der Woche: {ohne_foto} von {len(wochen)} Einträgen ohne Foto")

# Nachrichten (nachrichten.json): nur Verweise mit eigener Einordnung
nach = laden("nachrichten.json") or {}
woche_ab = {w.get("ab") for w in (impuls.get("wochen") or []) if isinstance(w, dict)}
links = set()
for i, n in enumerate(nach.get("eintraege", [])):
    nn = f"nachrichten.json[{i}] „{str(n.get('titel', '?'))[:40]}“"
    for f in ("datum", "titel", "quelle", "link"):
        if not n.get(f):
            err(f"{nn}: Pflichtfeld „{f}“ fehlt")
    if n.get("datum") and not re.match(r"^\d{4}-\d{2}-\d{2}$", n["datum"]):
        err(f"{nn}: datum nicht im Format JJJJ-MM-TT")
    if n.get("link"):
        if not n["link"].startswith("https://"):
            err(f"{nn}: link muss mit https:// beginnen")
        else:
            host = n["link"].split("/")[2].lower()
            host = host[4:] if host.startswith("www.") else host
            erlaubt = nach.get("erlaubteQuellen", [])
            if not any(host == q or host.endswith("." + q) for q in erlaubt):
                err(f"{nn}: Quelle „{host}“ steht nicht in erlaubteQuellen (nur seriöse Quellen)")
        if n["link"] in links:
            err(f"{nn}: link doppelt")
        links.add(n["link"])
    if n.get("bild") and not str(n["bild"]).startswith("https://"):
        err(f"{nn}: bild muss mit https:// beginnen")
    if n.get("art") and n["art"] not in ("Medienbericht", "Regierung", "Position"):
        err(f"{nn}: art „{n['art']}“ unbekannt (Medienbericht, Regierung oder Position)")
    e = n.get("einordnung", "")
    if not e:
        wrn(f"{nn}: einordnung fehlt (ein bis zwei eigene Sätze)")
    elif len(e) > 320:
        wrn(f"{nn}: einordnung ist {len(e)} Zeichen lang (Ziel: höchstens 2 Sätze, Zitate vermeiden)")
    for f in n.get("faecher", []):
        if f not in ("Biologie", "Geografie"):
            err(f"{nn}: faecher „{f}“ unbekannt")
    b = n.get("bne", [])
    if not isinstance(b, list) or not all(isinstance(x, int) and 1 <= x <= 17 for x in b):
        err(f"{nn}: bne muss eine Liste von Zahlen 1–17 sein")
    tfn = n.get("themenfeld")
    if tfn is not None:
        gueltig = set().union(*[nummern.get(fa, set()) for fa in n.get("faecher", [])])
        if not isinstance(tfn, list) or not all(isinstance(x, str) for x in tfn):
            err(f"{nn}: themenfeld muss eine Liste von Texten wie \"3.5\" sein")
        elif gueltig and not set(tfn) <= gueltig:
            err(f"{nn}: themenfeld enthält Nummern, die es im Fach nicht gibt")
    mat = n.get("material")
    if mat is not None:
        if not isinstance(mat, list) or not all(isinstance(x, str) for x in mat):
            err(f"{nn}: material muss eine Liste von Pfaden aus projects.json sein")
        else:
            for x in mat:
                if x not in alle_pfade:
                    err(f"{nn}: material „{x}“ steht nicht in projects.json")
    if n.get("woche") and n["woche"] not in woche_ab:
        wrn(f"{nn}: woche „{n['woche']}“ steht nicht als ab-Datum in impuls.json")
    if not n.get("bne") and not n.get("woche"):
        wrn(f"{nn}: weder bne noch woche, wird nirgends angezeigt")

# App und Offline-Speicher: manifest.json, Symbole, Start-Dateien in sw.js, nav.js auf Portalseiten
man = laden("manifest.json") or {}
for ic in man.get("icons", []):
    if not (ROOT / str(ic.get("src", ""))).is_file():
        err(f"manifest.json: Symbol „{ic.get('src')}“ fehlt")
for k in ("name", "short_name", "start_url", "display"):
    if not man.get(k):
        err(f"manifest.json: Feld {k} fehlt")
sw = ROOT / "sw.js"
if not sw.is_file():
    err("sw.js fehlt (Offline-Speicher)")
else:
    m = re.search(r"const START = \[(.*?)\];", sw.read_text(encoding="utf-8"), re.S)
    for d in re.findall(r'"([^"]+)"', m.group(1)) if m else []:
        if d != "./" and not (ROOT / d).is_file():
            err(f"sw.js: Start-Datei „{d}“ fehlt")
for d in ("offline.html", "404.html"):
    if not (ROOT / d).is_file():
        err(f"{d} fehlt")
for seite in sorted(ROOT.glob("*/index.html")) + [ROOT / "index.html"]:
    t = seite.read_text(encoding="utf-8", errors="ignore")
    if 'class="top-nav"' in t and "assets/js/nav.js" not in t:
        err(f"{seite.relative_to(ROOT)}: Portalseite ohne assets/js/nav.js (keine Navigation auf dem Handy)")

# Stundenkalender (kalender.json): Lerngruppen mit Wochenrhythmus, Einträge mit Datum, Gruppe und Material aus projects.json
ka = laden("kalender.json") or {}
gruppen_ids = set()
for g in ka.get("lerngruppen", []):
    gg = f"kalender.json Lerngruppe „{g.get('id', '?')}“"
    if not g.get("id") or g["id"] in gruppen_ids:
        err(f"{gg}: id fehlt oder doppelt")
    gruppen_ids.add(g.get("id"))
    if g.get("fach") not in ("Biologie", "Geografie"):
        err(f"{gg}: fach muss Biologie oder Geografie sein")
    if not re.match(r"^\d{1,2}[a-z]$", str(g.get("klasse", ""))):
        err(f"{gg}: klasse wie 7a erwartet")
    for w in g.get("woche", []):
        if w.get("tag") not in (1, 2, 3, 4, 5) or not w.get("stunden") or any(not isinstance(x, int) or not 1 <= x <= 11 for x in w["stunden"]):
            err(f"{gg}: Wochentag (1–5) oder Stunden (1–11) ungültig")
for i, f in enumerate(ka.get("frei", [])):
    ff = f"kalender.json frei[{i}] „{f.get('name', '?')}“"
    if f.get("art") not in ("ferien", "feiertag", "frei"):
        err(f"{ff}: art muss ferien, feiertag oder frei sein")
    if not (re.match(r"^\d{4}-\d{2}-\d{2}$", str(f.get("von", ""))) and re.match(r"^\d{4}-\d{2}-\d{2}$", str(f.get("bis", "")))):
        err(f"{ff}: von und bis im Format JJJJ-MM-TT erwartet")
    elif f["von"] > f["bis"]:
        err(f"{ff}: von liegt nach bis")
kal_pfade = {p.get("path"): p for p in projekte if isinstance(p, dict)}
for i, e in enumerate(ka.get("eintraege", [])):
    ee = f"kalender.json eintraege[{i}] {e.get('datum', '?')}"
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", str(e.get("datum", ""))):
        err(f"{ee}: datum im Format JJJJ-MM-TT erwartet")
    if e.get("gruppe") not in gruppen_ids:
        err(f"{ee}: gruppe „{e.get('gruppe')}“ steht nicht unter lerngruppen")
    if not e.get("material") and not e.get("notiz"):
        wrn(f"{ee}: weder material noch notiz")
    for m in e.get("material", []):
        if m not in kal_pfade:
            err(f"{ee}: material „{m}“ steht nicht in projects.json")

# Mythen-Check (mythen.json): Aussagen mit belegter Quelle
my = laden("mythen.json") or {}
themen_ids = {x.get("id") for x in my.get("themen", []) if isinstance(x, dict)}
pfade = {p.get("path") for p in projekte if isinstance(p, dict)}
for x in my.get("themen", []):
    if x.get("material") and x["material"] not in pfade:
        err(f"mythen.json Thema „{x.get('id')}“: material „{x['material']}“ steht nicht in projects.json")
for i, m in enumerate(my.get("mythen", [])):
    mm = f"mythen.json[{i}] „{str(m.get('aussage', '?'))[:40]}“"
    for f in ("thema", "aussage", "fakt"):
        if not m.get(f):
            err(f"{mm}: Pflichtfeld „{f}“ fehlt")
    if m.get("thema") not in themen_ids:
        err(f"{mm}: thema „{m.get('thema')}“ steht nicht in themen")
    if not isinstance(m.get("stimmt"), bool):
        err(f"{mm}: stimmt muss true oder false sein")
    q = m.get("quelle") or {}
    if not q.get("name") or not str(q.get("link", "")).startswith("https://"):
        err(f"{mm}: quelle braucht name und https-link")
    else:
        host = q["link"].split("/")[2].lower()
        host = host[4:] if host.startswith("www.") else host
        if not any(host == e or host.endswith("." + e) for e in nach.get("erlaubteQuellen", [])):
            err(f"{mm}: Quelle „{host}“ steht nicht in erlaubteQuellen (nachrichten.json)")
    if len(m.get("fakt", "")) > 520:
        wrn(f"{mm}: fakt ist {len(m['fakt'])} Zeichen lang (Ziel: kurze Sätze, höchstens ca. 500 Zeichen)")

for m in warn:
    print("WARNUNG ", m)
for m in fehler:
    print("FEHLER  ", m)
print(f"\n{len(projekte)} Einträge geprüft: {len(fehler)} Fehler, {len(warn)} Warnungen")
sys.exit(1 if fehler else 0)
