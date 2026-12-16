#!/usr/bin/env python3
"""Piktogramme von ARASAAC (https://arasaac.org) für das Lernportal.

Die Liste steht in assets/img/piktogramme/piktogramme.json. Die Bilder
liegen daneben im Repository (kein Hotlink): <name>.png in Farbe für den
Bildschirm, <name>-sw.png in Schwarz-Weiß für Druckblätter.

  python3 tools/piktogramm.py suche Ohr          Treffer mit Nummer und Schlagwort zeigen
  python3 tools/piktogramm.py neu ohr Ohr        Eintrag anlegen (Name, Suchwort; optional --id 1234 --es oreja)
  python3 tools/piktogramm.py laden              fehlende Nummern suchen und fehlende Bilder holen
  python3 tools/piktogramm.py pruefen            nur prüfen, ohne Netz (läuft auch in check.py)

Lizenz: CC BY-NC-SA 4.0. Autor Sergio Palao, Eigentum der Regierung von
Aragón. Jede Seite mit Piktogrammen trägt die Quellenzeile (siehe
docs/gestaltung.md, Abschnitt Piktogramme). Braucht für „laden“ Netz zu
api.arasaac.org und Pillow. Ohne Netz im Container holt die GitHub Action
„Piktogramme laden“ die Bilder, sobald die Liste auf einem Branch geändert wird.
"""
import datetime
import io
import json
import os
import re
import sys
import urllib.parse
import urllib.request

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDNER = os.path.join(WURZEL, "assets", "img", "piktogramme")
LISTE = os.path.join(ORDNER, "piktogramme.json")
API = "https://api.arasaac.org/v1/pictograms"
GROESSE = 240  # Pixel, reicht für 2 bis 3 em auf dem Board
UA = {"User-Agent": "lernportal-piktogramme/1.0"}
QUELLE = ("Piktogramme: Sergio Palao, ARASAAC (https://arasaac.org), "
          "Eigentum der Regierung von Aragón, Lizenz CC BY-NC-SA 4.0")


def liste_laden():
    with open(LISTE, encoding="utf-8") as f:
        return json.load(f)


def liste_schreiben(d):
    with open(LISTE, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")


def holen(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read()


def suchen(wort, sprache="de"):
    url = f"{API}/{sprache}/search/{urllib.parse.quote(wort)}"
    try:
        treffer = json.loads(holen(url))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return []
        raise
    # Keine Piktogramme mit Gewalt- oder Sexualbezug
    treffer = [t for t in treffer if not t.get("violence") and not t.get("sex")]
    w = wort.lower()

    def rang(t):
        genau = any(k.get("keyword", "").lower() == w for k in t.get("keywords", []))
        # Einheitlicher Stil: zuerst ausgemalte Standardbilder, Strichfiguren (schematic) zuletzt
        return (bool(t.get("schematic")), not genau)
    return sorted(treffer, key=rang)


def stil(t):
    return "schematisch" if t.get("schematic") else "standard"


def schlagwort(t):
    k = t.get("keywords") or [{}]
    return k[0].get("keyword", "")


def bild(pid, farbe):
    from PIL import Image  # nur hier nötig
    roh = holen(f"{API}/{pid}?color={'true' if farbe else 'false'}&resolution=500&download=false")
    im = Image.open(io.BytesIO(roh)).convert("RGBA")
    im.thumbnail((GROESSE, GROESSE), Image.LANCZOS)
    if farbe:
        im = im.quantize(colors=64, method=Image.FASTOCTREE)
    else:
        grau = im.convert("LA")
        im = grau
    puffer = io.BytesIO()
    im.save(puffer, "PNG", optimize=True)
    return puffer.getvalue()


def cmd_suche(args):
    for t in suchen(args[0], args[1] if len(args) > 1 else "de")[:15]:
        print(f"{t['_id']:>6}  {stil(t):12} {schlagwort(t):30}  https://arasaac.org/pictograms/de/{t['_id']}")


def cmd_neu(args):
    if len(args) < 2:
        sys.exit("Aufruf: neu <name> <Suchwort> [--id N] [--es wort]")
    d = liste_laden()
    name, wort = args[0], args[1]
    if not re.match(r"^[a-z0-9-]+$", name):
        sys.exit("Name nur aus a-z, 0-9 und Bindestrich")
    if any(e["name"] == name for e in d["eintraege"]):
        sys.exit(f"{name} gibt es schon")
    e = {"name": name, "suche": wort}
    if "--es" in args:
        e["suche_es"] = args[args.index("--es") + 1]
    if "--id" in args:
        e["id"] = int(args[args.index("--id") + 1])
    d["eintraege"].append(e)
    d["eintraege"].sort(key=lambda x: x["name"])
    liste_schreiben(d)
    print(f"{name} eingetragen. Jetzt: python3 tools/piktogramm.py laden")


def cmd_laden(args):
    d = liste_laden()
    neu = 0
    for e in d["eintraege"]:
        if not e.get("id"):
            t = [x for x in suchen(e["suche"]) if not x.get("schematic")]
            if not t and e.get("suche_es"):
                t = [x for x in suchen(e["suche_es"], "es") if not x.get("schematic")]
            if not t:
                print(f"KEIN TREFFER im Standardstil  {e['name']} ({e['suche']})")
                continue
            e["id"] = t[0]["_id"]
            e["schlagwort"] = schlagwort(t[0])
            e["stil"] = stil(t[0])
            print(f"gefunden      {e['name']}: {e['id']} „{e['schlagwort']}“")
        for farbe, endung in ((True, ".png"), (False, "-sw.png")):
            ziel = os.path.join(ORDNER, e["name"] + endung)
            if os.path.exists(ziel):
                continue
            with open(ziel, "wb") as f:
                f.write(bild(e["id"], farbe))
            neu += 1
        e["link"] = f"https://arasaac.org/pictograms/de/{e['id']}"
        e.setdefault("abgerufen", datetime.date.today().isoformat())
    liste_schreiben(d)
    print(f"{neu} Bilddateien neu geholt")


def pruefen():
    """Gibt (fehler, warnungen) zurück. Ohne Netz."""
    fehler, warn = [], []
    if not os.path.exists(LISTE):
        return fehler, warn
    d = liste_laden()
    namen = set()
    stile_je_name = {}
    for e in d.get("eintraege", []):
        n = e.get("name", "?")
        namen.add(n)
        stile_je_name[n] = e.get("stil")
        if e.get("id") and e.get("stil") not in ("standard", "schematisch"):
            warn.append(f"piktogramme.json {n}: stil fehlt (standard oder schematisch)")
        if not e.get("suche"):
            fehler.append(f"piktogramme.json {n}: suche fehlt")
        if not e.get("id"):
            warn.append(f"piktogramme.json {n}: noch keine ARASAAC-Nummer (tools/piktogramm.py laden)")
            continue
        for endung in (".png", "-sw.png"):
            if not os.path.exists(os.path.join(ORDNER, n + endung)):
                warn.append(f"piktogramme.json {n}: Datei {n}{endung} fehlt (tools/piktogramm.py laden)")
    # Seiten: nur Bilder aus der Liste, Quellenzeile vorhanden
    muster = re.compile(r"assets/img/piktogramme/([a-z0-9-]+?)(-sw)?\.png")
    for wurzel, ordner, dateien in os.walk(WURZEL):
        ordner[:] = [o for o in ordner if not o.startswith(".")]
        for dname in dateien:
            if not dname.endswith(".html"):
                continue
            pfad = os.path.join(wurzel, dname)
            with open(pfad, encoding="utf-8", errors="ignore") as f:
                text = f.read()
            gefunden = set(m.group(1) for m in muster.finditer(text))
            if not gefunden:
                continue
            rel = os.path.relpath(pfad, WURZEL)
            stile = {stile_je_name.get(n) for n in gefunden if stile_je_name.get(n)}
            if len(stile) > 1:
                fehler.append(f"{rel}: Piktogramme in gemischtem Stil ({', '.join(sorted(stile))}), auf einer Seite nur einen Stil")
            for n in sorted(gefunden - namen):
                fehler.append(f"{rel}: Piktogramm „{n}“ steht nicht in piktogramme.json")
            if "ARASAAC" not in text or "BY-NC-SA" not in text:
                fehler.append(f"{rel}: Piktogramme ohne Quellenzeile (ARASAAC, CC BY-NC-SA 4.0)")
            for m in re.finditer(r"<img[^>]*piktogramme/[^>]*>", text):
                if "alt=" not in m.group(0):
                    fehler.append(f"{rel}: Piktogramm ohne alt-Attribut")
    return fehler, warn


def cmd_pruefen(args):
    f, w = pruefen()
    for m in w:
        print("WARNUNG ", m)
    for m in f:
        print("FEHLER  ", m)
    sys.exit(1 if f else 0)


if __name__ == "__main__":
    befehle = {"suche": cmd_suche, "neu": cmd_neu, "laden": cmd_laden, "pruefen": cmd_pruefen}
    if len(sys.argv) < 2 or sys.argv[1] not in befehle:
        sys.exit(__doc__)
    befehle[sys.argv[1]](sys.argv[2:])
