#!/usr/bin/env python3
"""Schreibt alle Stundenseiten (Materialseite einer Stunde, <stunde>/index.html) im Garden-Stil.

Aufruf ohne Angaben: alle Seiten, die assets/js/materialseite.js nutzen. Mit Ordnern: nur diese, auch neue Stunden.
Titel, Fach, Klasse und Dateien kommen beim Öffnen live aus projects.json. Fest in der Seite stehen nur Titel (damit beim Laden
nichts springt) und das Foto: das Titelbild der ersten Präsentation mit seiner Bildzeile, sonst data-bild einer älteren Seite.
Kopf, Menü und Fuß kommen aus stunden/index.html. Aussehen: assets/garden/stundenseite.css."""
import html
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VORSATZ = re.compile(r"^.*?\bStunde\s+\d+\s*:\s*", re.I)


def lies(pfad):
    with open(os.path.join(REPO, pfad), encoding="utf-8") as f:
        return f.read()


def rahmen(root):
    """Kopf mit Menü und Lesemodus sowie Fußzeile aus stunden/index.html, Pfade passend zur Tiefe der Seite"""
    s = lies("stunden/index.html")
    kopf = s[s.index('<a class="sprung"'):s.index('<main id="inhalt"')].replace(' aria-current="page"', "")
    fuss = s[s.index('<footer class="fuss">'):]
    return kopf.replace('="../', '="' + root), fuss.replace('="../', '="' + root)


def foto(eintrag, ordner, root, alt_seite):
    for d in (eintrag or {}).get("dateien") or []:
        seite = os.path.join(d.get("pfad", ""), "index.html")
        if d.get("art") != "Präsentation" or not os.path.exists(os.path.join(REPO, seite)):
            continue
        m = re.search(r'<figure class="pr-titel-foto">\s*<img[^>]*?>\s*<figcaption>.*?</figcaption>', lies(seite), re.S)
        if not m:
            continue
        img = re.search(r"<img[^>]*>", m.group(0)).group(0)
        src = re.search(r'src="([^"]+)"', img).group(1)
        ziel = os.path.normpath(os.path.join(os.path.dirname(seite), src)).replace(os.sep, "/")
        rest = " ".join(re.findall(r'(?:width|height|alt)="[^"]*"', img))
        text = re.search(r"<figcaption>(.*?)</figcaption>", m.group(0), re.S).group(1)
        text = re.sub(r'href="(?!https?:)[^"]*"', 'href="#"', text)
        return '<figure class="sts-bild"><img src="%s%s" %s decoding="async"><figcaption>%s</figcaption></figure>' % (root, ziel, rest, text)
    m = re.search(r'data-bild="([^"]+)" data-bild-alt="([^"]*)" data-bild-quelle="([^"]*)"', alt_seite)
    if m:
        return '<figure class="sts-bild"><img src="%s%s" alt="%s" decoding="async"><figcaption>%s</figcaption></figure>' % ((root,) + m.groups())
    m = re.search(r'<figure class="sts-bild">.*?</figure>', alt_seite, re.S)
    return m.group(0) if m else ""


def schreibe(ordner, eintrag):
    ziel = os.path.join(ordner, "index.html")
    alt_seite = lies(ziel) if os.path.exists(os.path.join(REPO, ziel)) else ""
    root = "../" * (ordner.strip("/").count("/") + 1)
    kopf, fuss = rahmen(root)
    titel = VORSATZ.sub("", (eintrag or {}).get("title") or "") or "Materialseite"
    fach = (eintrag or {}).get("subject", "")
    bild = foto(eintrag, ordner, root, alt_seite)
    seite = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(t)s: Lernportal</title>
<meta name="robots" content="noindex">
<link rel="icon" href="%(r)sassets/favicon/favicon.svg" type="image/svg+xml">
<link rel="icon" href="%(r)sassets/favicon/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="%(r)sassets/favicon/apple-touch-icon.png">
<link rel="manifest" href="%(r)smanifest.json">
<script src="%(r)sassets/garden/offline.js" defer></script>
<link rel="preload" href="%(r)sassets/fonts/andika-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="%(r)sassets/garden/schrift/vollkorn-600-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="%(r)sassets/garden/garden.css">
<link rel="stylesheet" href="%(r)sassets/garden/stundenseite.css">
<script src="%(r)sassets/garden/garden.js"></script>
<script src="%(r)sassets/js/materialseite.js" defer></script>
</head>
<body data-root="%(r)s" data-title="%(t)s">
%(kopf)s<!-- Geschrieben von tools/stundenseiten.py. Titel, Fach, Klasse und Dateien kommen aus projects.json (gleicher Pfad wie diese Seite, Feld "dateien"). -->
<main id="inhalt" class="sts%(fach)s">
<section class="sts-kopf" aria-labelledby="sts-titel">
  <div class="rahmen sts-kopf-innen">
    <div class="sts-kopf-text">
      <p class="sts-meta" id="sts-meta"></p>
      <h1 id="sts-titel">%(t)s</h1>
      <div class="sts-start" id="sts-start"></div>
    </div>
    %(bild)s
  </div>
</section>
<div class="rahmen sts-inhalt" id="sts-inhalt"><p class="ms-meldung">Dateien werden geladen …</p></div>
<noscript><p class="rahmen">Diese Seite braucht JavaScript, um die Dateien anzuzeigen. <a href="%(r)s">Zurück zum Portal</a></p></noscript>
</main>
%(fuss)s""" % {"t": html.escape(titel), "r": root, "kopf": kopf, "fuss": fuss, "bild": bild,
               "fach": " fach-bio" if fach == "Biologie" else " fach-geo" if fach == "Geografie" else ""}
    if "noindex" not in alt_seite and alt_seite:
        seite = seite.replace('<meta name="robots" content="noindex">\n', "")
    with open(os.path.join(REPO, ziel), "w", encoding="utf-8") as f:
        f.write(seite.rstrip("\n") + "\n")
    return bool(bild)


def main():
    eintraege = {p.get("path", "").strip("/"): p for p in json.loads(lies("projects.json"))}
    ordner = [o.strip("/") for o in sys.argv[1:]]
    if not ordner:
        for wurzel in ("biologie", "geografie", "vorlage"):
            for pfad, _, dateien in os.walk(os.path.join(REPO, wurzel)):
                if "index.html" in dateien:
                    o = os.path.relpath(pfad, REPO).replace(os.sep, "/")
                    if "js/materialseite.js" in lies(o + "/index.html"):
                        ordner.append(o)
    ohne = [o for o in sorted(ordner) if not schreibe(o, eintraege.get(o))]
    print("%d Stundenseiten geschrieben." % len(ordner))
    if ohne:
        print("Ohne Foto: " + ", ".join(ohne))


if __name__ == "__main__":
    main()
