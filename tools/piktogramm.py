#!/usr/bin/env python3
"""Piktogramme von OpenMoji (https://openmoji.org) für das Lernportal.

Die Liste steht in assets/img/piktogramme/piktogramme.json. Die Bilder
liegen daneben im Repository (kein Hotlink): <name>.svg in Farbe für den
Bildschirm, <name>-sw.svg in Schwarz-Weiß für Druckblätter.

  python3 tools/piktogramm.py suche ear          Treffer mit Code und englischem Namen zeigen
  python3 tools/piktogramm.py neu ohr 1F442       Eintrag anlegen (Name, OpenMoji-Code) und Bilder holen
  python3 tools/piktogramm.py laden              fehlende Bilder holen
  python3 tools/piktogramm.py pruefen            nur prüfen, ohne Netz (läuft auch in check.py)

Lizenz: CC BY-SA 4.0, OpenMoji (HfG Schwäbisch Gmünd). Jede Seite mit
Piktogrammen trägt die Quellenzeile (siehe docs/gestaltung.md, Abschnitt
Piktogramme). Die Bilder kommen von raw.githubusercontent.com, festgelegt
auf eine OpenMoji-Version, damit alle Bilder gleich aussehen.
"""
import json
import os
import re
import sys
import urllib.request

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDNER = os.path.join(WURZEL, "assets", "img", "piktogramme")
LISTE = os.path.join(ORDNER, "piktogramme.json")
VERSION = "17.0.0"
BASIS = f"https://raw.githubusercontent.com/hfg-gmuend/openmoji/{VERSION}"
UA = {"User-Agent": "lernportal-piktogramme/1.0"}


def liste_laden():
    with open(LISTE, encoding="utf-8") as f:
        return json.load(f)


def liste_schreiben(d):
    with open(LISTE, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")


def holen(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


def katalog():
    return json.loads(holen(f"{BASIS}/data/openmoji.json"))


def cmd_suche(args):
    q = " ".join(args).lower()
    for e in katalog():
        if e.get("skintone"):
            continue
        text = " ".join([e.get("annotation", ""), e.get("tags", ""), e.get("openmoji_tags", "")]).lower()
        if q in text:
            print(f"{e['hexcode']:28} {e['annotation']}")


def bilder_holen(e):
    neu = 0
    for ordner, endung in (("color", ".svg"), ("black", "-sw.svg")):
        ziel = os.path.join(ORDNER, e["name"] + endung)
        if not os.path.exists(ziel):
            with open(ziel, "wb") as f:
                f.write(holen(f"{BASIS}/{ordner}/svg/{e['code']}.svg"))
            neu += 1
    return neu


def cmd_neu(args):
    if len(args) < 2:
        sys.exit("Aufruf: neu <name> <OpenMoji-Code>")
    name, code = args[0], args[1].upper()
    if not re.match(r"^[a-z0-9-]+$", name):
        sys.exit("Name nur aus a-z, 0-9 und Bindestrich")
    d = liste_laden()
    if any(e["name"] == name for e in d["eintraege"]):
        sys.exit(f"{name} gibt es schon")
    treffer = [k for k in katalog() if k["hexcode"] == code]
    if not treffer:
        sys.exit(f"Code {code} gibt es in OpenMoji {VERSION} nicht")
    e = {"name": name, "code": code, "openmoji": treffer[0]["annotation"]}
    bilder_holen(e)
    d["eintraege"].append(e)
    d["eintraege"].sort(key=lambda x: x["name"])
    liste_schreiben(d)
    print(f"{name} eingetragen ({e['openmoji']})")


def cmd_laden(args):
    d = liste_laden()
    print(f"{sum(bilder_holen(e) for e in d['eintraege'])} Bilddateien neu geholt")


def pruefen():
    """Gibt (fehler, warnungen) zurück. Ohne Netz."""
    fehler, warn = [], []
    if not os.path.exists(LISTE):
        return fehler, warn
    d = liste_laden()
    namen = set()
    for e in d.get("eintraege", []):
        n = e.get("name", "?")
        namen.add(n)
        if not e.get("code"):
            fehler.append(f"piktogramme.json {n}: code fehlt")
        for endung in (".svg", "-sw.svg"):
            if not os.path.exists(os.path.join(ORDNER, n + endung)):
                fehler.append(f"piktogramme.json {n}: Datei {n}{endung} fehlt (tools/piktogramm.py laden)")
    muster = re.compile(r"assets/img/piktogramme/([a-z0-9-]+?)(-sw)?\.(svg|png)")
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
            for n in sorted(gefunden - namen):
                fehler.append(f"{rel}: Piktogramm „{n}“ steht nicht in piktogramme.json")
            if "OpenMoji" not in text or "BY-SA" not in text:
                fehler.append(f"{rel}: Piktogramme ohne Quellenzeile (OpenMoji, CC BY-SA 4.0)")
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
