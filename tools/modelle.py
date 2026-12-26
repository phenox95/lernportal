#!/usr/bin/env python3
"""Schreibt modelle/index.html (alle Modelle, Filme und Werkzeuge mit Bild) aus modelle.json.

Neues Modell: Eintrag in modelle.json, Vorschaubild 480 x 270 px nach assets/garden/bilder/modelle/, dann dieses Skript aufrufen.
modelle.json speist auch die Suche (alle/), die Themenseiten und die Stundenseiten.
Kopf, Menü und Fuß kommen aus stunden/index.html."""
import html
import json
import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRUPPEN = [("bio-7", "Biologie", "Klasse 7 und 8"), ("bio-9", "Biologie", "Klasse 9 und 10"),
           ("geo-7", "Geografie", "Klasse 7 und 8"), ("geo-9", "Geografie", "Klasse 9 und 10")]


def lies(pfad):
    with open(os.path.join(REPO, pfad), encoding="utf-8") as f:
        return f.read()


def karte(m):
    e = html.escape
    return ('<li data-worte="%s"><a class="mo-karte" href="../%s"><img src="../%s" width="480" height="270" alt="" loading="lazy">'
            '<span class="mo-text"><span class="mo-art">%s · Klasse %s</span><span class="mo-titel">%s</span></span></a></li>'
            % (e(" ".join((m["titel"], m["worte"], m["art"])).lower()), e(m["pfad"]), e(m["bild"]), e(m["art"]), e(m["klasse"]), e(m["titel"])))


def main():
    modelle = json.loads(lies("modelle.json"))
    fehlt = [p for m in modelle for p in (m["pfad"] + "index.html", m["bild"]) if not os.path.exists(os.path.join(REPO, p))]
    if fehlt:
        raise SystemExit("Fehlt: " + ", ".join(fehlt))
    s = lies("stunden/index.html")
    kopf = s[s.index('<a class="sprung"'):s.index('<main id="inhalt"')].replace(' aria-current="page"', "")
    kopf = kopf.replace('<a href="../modelle/">', '<a href="../modelle/" aria-current="page">')
    fuss = s[s.index('<footer class="fuss">'):]
    teile = []
    for gid, fach, klasse in GRUPPEN:
        # „7 bis 10“ steht einmal, bei Klasse 7 und 8
        mine = [m for m in modelle if m["fach"] == fach and (m["klasse"].startswith("9") == gid.endswith("9"))]
        anker = '<span id="%s"></span>' % gid[:3] if gid.endswith("7") else ""
        teile.append('%s<section class="rahmen mo-gruppe" id="%s" data-fach="%s" aria-labelledby="h-%s">\n<h2 id="h-%s">%s, %s</h2>\n<ul class="mo-liste">%s</ul>\n</section>'
                     % (anker, gid, gid[:3], gid, gid, fach, klasse, "".join(karte(m) for m in mine)))
    seite = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Modelle und Filme: Lernportal</title>
<meta name="description" content="Modelle, Filme und Werkzeuge für Biologie und Geografie, Klasse 7 bis 10.">
<link rel="icon" href="../assets/favicon/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../assets/favicon/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="../assets/favicon/apple-touch-icon.png">
<link rel="manifest" href="../manifest.json">
<script src="../assets/garden/offline.js" defer></script>
<link rel="stylesheet" href="../assets/garden/garden.css">
<link rel="stylesheet" href="../assets/garden/modelle.css">
<script src="../assets/garden/garden.js"></script>
<script src="../assets/garden/modelle.js" defer></script>
</head>
<body data-root="../">
%s<!-- Geschrieben von tools/modelle.py aus modelle.json. Nicht von Hand ändern. -->
<main id="inhalt" class="mo">
<section class="rahmen mo-kopf" aria-labelledby="h-mo">
<h1 id="h-mo">Modelle und Filme</h1>
<p class="lead">Schau zu, verändere etwas und sieh, was passiert.</p>
<div class="mo-wahl" id="mo-wahl" hidden>
<div class="mo-faecher" role="group" aria-label="Fach"><button type="button" data-fach="" aria-pressed="true">Alle</button><button type="button" data-fach="bio" aria-pressed="false">Biologie</button><button type="button" data-fach="geo" aria-pressed="false">Geografie</button></div>
<label class="mo-suche"><span class="mo-label">Suchen</span><input type="search" id="mo-q" placeholder="z. B. Herz" autocomplete="off"></label>
</div>
<p class="mo-leer" id="mo-leer" role="status"></p>
</section>
%s
<p class="rahmen mo-mehr">Du willst üben? <a href="../uebungen/">Übungen und Lernmodule</a></p>
</main>
%s""" % (kopf, "\n".join(teile), fuss)
    os.makedirs(os.path.join(REPO, "modelle"), exist_ok=True)
    with open(os.path.join(REPO, "modelle", "index.html"), "w", encoding="utf-8") as f:
        f.write(seite.rstrip("\n") + "\n")
    print("%d Einträge geschrieben." % len(modelle))


if __name__ == "__main__":
    main()
