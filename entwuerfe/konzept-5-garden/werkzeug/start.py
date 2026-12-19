#!/usr/bin/env python3
"""Startseite von Entwurf 5 „Garden“, Fassung 19.12.: Inhalte und Funktionen der echten Startseite
(origin/main index.html + assets/js/app.js) im Garden-Stil, dazu verbessert.

Übernommen: Suche mit Treffern beim Tippen (und Hinweis auf den Fakten-Check), Zuletzt geöffnet mit
„Liste leeren“, Biologie und Geografie mit Zahlen, Nach Klassenstufe, Impuls der Woche (impuls.json,
Wochenplan, ?impuls=JJJJ-MM-TT), Aktuell (nachrichten.json, 3 Meldungen der letzten 30 Tage),
Fächerübergreifend (Nachhaltigkeit, Fakten-Check).
Verbessert: Treffer führen auf die Stundenseiten des Entwurfs, Klassenstufen zeigen Stunden und Themen,
Impuls verlinkt die Stundenseite, Meldungen ohne Fremdbilder, Selbst ausprobieren mit Werkzeugen,
kürzer auf dem Handy (Klimastreifen klein, „Gerade im Unterricht“ geht im Impuls auf).

Wird von bauen.py aufgerufen:  python3 entwuerfe/konzept-5-garden/werkzeug/bauen.py
"""
import datetime
import json
import os
import re

import bauen
from bauen import e, FUSS, ENTWURF, REPO, PORTAL, projekte, felder, stunden_titel, titel, einstieg, kopf

FACHK = {"Biologie": "b", "Geografie": "g"}
STUNDE = ("Materialseite", "Interaktive Präsentation", "Präsentation")
NEU = {"biologie/klasse-9/gesundheit/allergie/": "stunde-allergie.html", "biologie/klasse-9/nervensystem/nervenzelle/": "lernmodul-nervenzelle.html"}


def link(p):
    if p["path"] in NEU:
        return NEU[p["path"]]
    if p.get("type") == "Interaktives Suchsel":
        return "suchsel.html#s-" + p["path"].rstrip("/").split("/")[-1].replace("suchsel-", "")
    if p.get("type") in STUNDE:
        t = p["path"].strip("/").split("/")
        return "stunde.html#" + FACHK[p["subject"]] + re.sub(r"\D", "", t[1]) + "-" + "-".join(t[2:])
    return PORTAL + p["path"]


def klassen(p):
    return re.findall(r"\d+", p.get("grade", ""))


ART = {"Materialseite": "Stunde", "Interaktive Präsentation": "Stunde", "Präsentation": "Präsentation", "Lernmodul": "Lernmodul",
       "Interaktives Suchsel": "Suchsel", "Interaktive Übung": "Übung", "Simulation": "Simulation", "Arbeitsblatt": "Arbeitsblatt"}


def bauen_start(daten):
    erstes, letztes, jahre, waermste = daten
    sichtbar = [p for p in projekte if p["subject"] in FACHK]

    # ---------- Suchindex (klein, steht in der Seite) ----------
    index = [{"t": stunden_titel(p), "f": p["subject"], "k": p.get("grade", "").replace("Klasse ", "Kl. "), "a": ART.get(p["type"], p["type"]),
              "h": link(p), "x": (p["title"] + " " + p.get("description", "") + " " + (p.get("reihe") or "") + " " + p["subject"] + " " + p.get("grade", "")).lower()}
             for p in sichtbar]

    # ---------- Klassenstufen ----------
    stufen = []
    for k in ("7", "8", "9", "10"):
        ps = [p for p in sichtbar if k in klassen(p)]
        st = [p for p in ps if p["type"] in STUNDE]
        themen = []
        for p in st:
            r = (p.get("reihe") or "").replace(" – ", " und ")
            r = re.sub(r"^Der Hundezuchtverein$", "Genetik", r)
            if r and r not in themen:
                themen.append(r)
        stufen.append('<li><a class="sx-stufe" href="materialien.html?klasse=%s"><span class="sx-stufe-nr">%s</span><span class="sx-stufe-text"><b>%d Stunden</b>, %d Seiten<span class="klein">%s</span></span></a></li>'
                      % (k, k, len(st), len(ps), e(", ".join(themen[:4]) + (" …" if len(themen) > 4 else ""))))

    # ---------- Impuls der Woche ----------
    imp = json.load(open(os.path.join(REPO, "impuls.json"), encoding="utf-8"))
    bne = {z["nr"]: z for z in json.load(open(os.path.join(REPO, "bne.json"), encoding="utf-8"))["ziele"]}
    wochen = []
    for w in sorted([w for w in imp.get("wochen", []) if w.get("frage")], key=lambda w: w.get("ab", "")):
        mats = []
        for pfad in w.get("material") or []:
            p = next((q for q in projekte if q["path"] == pfad), None)
            if p:
                mats.append({"t": titel(p["title"]), "h": link(p)})
        bild = ""
        if w.get("bild"):
            name = os.path.basename(w["bild"])
            if os.path.exists(os.path.join(ENTWURF, "bilder", "impuls", name)):
                bild = "bilder/impuls/" + name
        wochen.append({"ab": w.get("ab", ""), "k": w.get("klasse", ""), "q": w["frage"], "e": w.get("erklaerung", ""), "b": bild, "alt": w.get("bildAlt", ""),
                       "src": w.get("bildQuelle", ""), "m": mats, "z": [{"n": n, "t": bne[n]["kurz"]} for n in w.get("bne") or [] if n in bne]})
    heute = datetime.date.today().isoformat()
    aktuell = ([w for w in wochen if w["ab"] <= heute] or wochen[:1])[-1]

    def impuls_html(w):
        bild = ('<img src="%s" width="1000" height="563" alt="%s" loading="lazy"><p class="bildzeile">%s</p>' % (e(w["b"]), e(w["alt"]), e(w["src"]))
                if w["b"] else '<div class="sx-impuls-ohne"><span>?</span></div>')
        ziele = "".join('<a class="sx-ziel" href="bne.html#ziel-%d">Ziel %d %s</a>' % (z["n"], z["n"], e(z["t"])) for z in w["z"])
        mats = "".join('<li><a href="%s">%s</a></li>' % (e(m["h"]), e(m["t"])) for m in w["m"])
        return ('<div class="sx-impuls-kopf"><div class="sx-impuls-bild">%s</div><div class="sx-impuls-text"><p class="sx-label">Impuls der Woche%s</p><h2 id="h-impuls" class="sx-frage">%s</h2>'
                '<p class="sx-ziele">%s</p></div></div><div class="sx-impuls-unten">%s%s</div>') % (
            bild, (" · " + e(w["k"])) if w["k"] else "", e(w["q"]), ziele,
            ('<div class="sx-kurz"><p class="sx-label">Kurz erklärt</p><p>%s</p></div>' % e(w["e"])) if w["e"] else "",
            ('<div class="sx-mat"><p class="sx-label">Dazu im Unterricht</p><ul>%s</ul></div>' % mats) if mats else "")

    # ---------- Aktuell (Meldungen) ----------
    nach = json.load(open(os.path.join(REPO, "nachrichten.json"), encoding="utf-8"))["eintraege"]
    nach = sorted([n for n in nach if n.get("sichtbar", True) and n.get("titel") and str(n.get("link", "")).startswith("https://")],
                  key=lambda n: n.get("datum", ""), reverse=True)[:3]
    KURZ = {"zdfheute": "ZDF", "tagesschau.de": "TS", "deutschlandfunk": "DLF", "umweltbundesamt (uba)": "UBA", "deutscher wetterdienst (dwd)": "DWD",
            "robert koch-institut": "RKI", "germanwatch": "GW", "deutsche umwelthilfe": "DUH"}
    ARTN = {"Medienbericht": "Medienbericht", "Regierung": "Sicht der Regierung", "Position": "Position eines Verbands"}

    def kurz(q):
        k = KURZ.get(q.strip().lower())
        if k:
            return k
        w = [x for x in re.split(r"[\s\-–.]+", re.sub(r"\(.*?\)", "", q)) if x]
        return ("".join(x[0] for x in w) if len(w) > 1 else (w[0] if w else "?")[:3]).upper()[:4]

    def datum(d):
        try:
            return "%d.%d.%s" % (int(d[8:10]), int(d[5:7]), d[:4])
        except ValueError:
            return ""

    def bildtag(n):
        b = n.get("bild", "")
        if not b.startswith("https://") or "merz" in b.lower():
            return ""
        return '<img src="%s" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer" onerror="this.remove()">' % e(b)

    meldungen = "".join(
        '<li class="sx-meldung"><span class="sx-quelle" aria-hidden="true">%s%s</span><div><p class="klein neben">%s</p>'
        '<h3><a href="%s" rel="noopener noreferrer" target="_blank">%s<span class="vh"> (externe Seite, öffnet in neuem Tab)</span></a></h3>%s</div></li>'
        % (bildtag(n), e(kurz(n.get("quelle", ""))), e(" · ".join(x for x in (n.get("quelle", ""), datum(n.get("datum", "")), ARTN.get(n.get("art"), ""), "Externe Seite") if x)),
           e(n["link"]), e(titel(n["titel"])), ('<p class="sx-einordnung">%s</p>' % e(n["einordnung"])) if n.get("einordnung") else "")
        for n in nach)

    # ---------- Selbst ausprobieren ----------
    PROBIEREN = [("lernmodul-nervenzelle.html", "Lernmodul", "Biologie", "Kl. 9", "Wie ist eine Nervenzelle gebaut?", "Antippen, zuordnen, ordnen. Du prüfst selbst."),
                 ("werkzeug-kreuzung.html", "Werkzeug", "Biologie", "Kl. 10", "Schwarz oder braun?", "Kreuzungsquadrat aufdecken und Welpen würfeln."),
                 ("werkzeug-erdbebenkarte.html", "Werkzeug", "Geografie", "Kl. 7", "Wo bebt die Erde?", "Erdbeben der letzten 30 Tage als Punkte."),
                 ("werkzeug-weltzeit.html", "Werkzeug", "Geografie", "Kl. 7", "Wie spät ist es in Tokio?", "Zeitzonen und die Nachtseite der Erde."),
                 ("karteikasten.html", "Üben", "beide Fächer", "", "Karteikasten", "Begriffe aus deinen Stunden mit Abstand wiederholen."),
                 ("suchsel.html", "Üben", "beide Fächer", "", "Suchsel", "24 Rätsel mit den Fachwörtern der Stunden.")]
    probieren = "".join('<li><a class="sx-karte" href="%s"><span class="sx-karte-art klein">%s · %s%s</span><span class="sx-karte-titel">%s</span><span class="sx-karte-text">%s</span></a></li>'
                        % (h, e(a), e(f), (" · " + k) if k else "", e(t), e(x)) for h, a, f, k, t, x in PROBIEREN)

    w = ", ".join("%d (%s °C)" % (j, ("%+.2f" % v).replace(".", ",")) for j, v in waermste)
    seite = kopf("Lernportal Biologie und Geografie (Entwurf 5)",
                 "Material für Biologie und Geografie, Klasse 7 bis 10: Stunden, Lernmodule und Übungen. Ohne Anmeldung.", "start")
    seite += """<main id="inhalt" class="sx-start">
<section class="rahmen sx-hero" aria-labelledby="h-start">
  <div class="sx-hero-text">
      <h1 id="h-start">Materialien für Biologie und Geografie</h1>
      <p class="lead">Stunden, Präsentationen, Übungen und Lernmodule für Klasse&nbsp;7 bis&nbsp;10. Ohne Anmeldung.</p>
      <form class="suche sx-suche" action="materialien.html" role="search">
        <label for="q">Suche ein Thema, eine Stunde oder eine Klasse</label>
        <div class="suche-zeile"><input id="q" name="q" type="search" placeholder="z. B. Vulkan" autocomplete="off" enterkeyhint="search" aria-controls="sx-treffer"><button class="knopf voll" type="submit">Suchen</button></div>
      </form>
      <div class="sx-treffer" id="sx-treffer" aria-live="polite" hidden></div>
  </div>
  <figure class="sx-hero-bild">
    <img  src="bilder/start-aletsch.webp" width="1280" height="853" alt="Blick aus einem Lärchenwald im Herbst auf den Aletschgletscher in den Schweizer Alpen. Im Hintergrund liegen schneebedeckte Berge.">
    <figcaption><span class="sx-bild-text"><b>Der Aletschgletscher in der Schweiz.</b> Im Vordergrund wächst Lärchenwald, dahinter liegt das Eis. </span>Foto: JoachimKohler-HB, <a href="https://commons.wikimedia.org/wiki/File:Aletschgletscher,_Aletschwald_und_Wannenh%%C3%%B6rner_(2017).jpg" rel="noopener">Wikimedia Commons</a>, CC BY-SA 4.0, verkleinert.</figcaption>
  </figure>
</section>

<section class="rahmen sx-zuletzt" id="sx-zuletzt" aria-labelledby="h-zuletzt" hidden>
  <div class="sx-kopfzeile"><h2 id="h-zuletzt">Zuletzt geöffnet</h2><button type="button" class="knopf" id="sx-leeren">Liste leeren</button></div>
  <ul class="sx-zuletzt-liste" id="sx-zuletzt-liste"></ul>
</section>

<div class="einstiege rahmen">
    %(bio)s
    %(geo)s
</div>

<section class="abschnitt kurz rahmen" aria-labelledby="h-klasse">
  <div class="abschnitt-kopf"><h2 id="h-klasse">Nach Klassenstufe</h2><p class="mass">Alles Material einer Klasse auf einen Blick.</p></div>
  <ul class="sx-stufen">%(stufen)s</ul>
</section>

<section class="sx-impuls-band" aria-labelledby="h-impuls">
  <div class="rahmen sx-impuls" id="sx-impuls">%(impuls)s</div>
</section>

<section class="abschnitt rahmen sx-aktuell" aria-labelledby="h-aktuell">
  <div class="abschnitt-kopf"><h2 id="h-aktuell">Aktuell</h2>
    <p class="mass">Ausgewählte Meldungen mit kurzer Einordnung. Sie führen auf Seiten anderer Anbieter. Lies verschiedene Quellen und vergleiche. <a href="fakten.html#h-q">So prüfst du Quellen</a></p></div>
  <ul class="sx-meldungen">%(meldungen)s</ul>
  <p class="sx-mehr"><a href="nachrichten.html">Alle Meldungen und das Themenarchiv</a></p>
</section>

<section class="band sx-band" aria-labelledby="h-probieren">
  <div class="rahmen">
    <div class="abschnitt-kopf"><h2 id="h-probieren">Selbst ausprobieren</h2><p class="mass">Für Handy, Tablet und Tafel. Deine Eingaben bleiben auf deinem Gerät.</p></div>
    <ul class="sx-karten">%(probieren)s</ul>
  </div>
</section>

<section class="abschnitt rahmen" aria-labelledby="h-quer">
  <div class="abschnitt-kopf"><h2 id="h-quer">Fächerübergreifend</h2><p class="mass">Für Biologie und Geografie zusammen.</p></div>
  <ul class="lab-g-liste">
    <li><a class="lab-g-karte" href="bne.html"><span class="lab-g-titel">Nachhaltigkeit</span><span class="lab-g-text">Material beider Fächer nach den 17 Nachhaltigkeitszielen.</span></a></li>
    <li><a class="lab-g-karte" href="fakten.html"><span class="lab-g-titel">Fakten-Check</span><span class="lab-g-text">Stimmt das? Mythen prüfen, Quellen prüfen, Gespräche führen.</span></a></li>
    <li><a class="lab-g-karte" href="begriffe.html"><span class="lab-g-titel">Begriffe</span><span class="lab-g-text">Alle Fachwörter von A bis Z, mit Silben und Üben.</span></a></li>
    <li><a class="lab-g-karte" href="kalender.html"><span class="lab-g-titel">Kalender</span><span class="lab-g-text">Was war in deiner Klasse dran? Tag antippen.</span></a></li>
  </ul>
</section>

<section class="abschnitt rahmen sx-streifen" aria-labelledby="h-daten">
  <div class="sx-streifen-kopf"><h2 id="h-daten">%(jahre)d Jahre, %(jahre)d Streifen</h2>
    <p class="mass">Jeder Streifen ist ein Jahr, von %(erstes)d bis %(letztes)d. Die Farbe zeigt, wie warm es auf der ganzen Erde war. <a href="geografie.html#h-klima">Abspielen und lesen</a></p></div>
  <figure class="abb">
    <img class="daten" src="bilder/streifen.svg" width="1000" height="100" alt="%(jahre)d senkrechte Streifen. Links überwiegt Blau, ab etwa 1980 wird es immer roter. Die letzten Streifen sind dunkelrot.">
    <div class="achse" aria-hidden="true"><span>%(erstes)d</span><span>1950</span><span>%(letztes)d</span></div>
    <figcaption><span class="legende-farbe kalt" aria-hidden="true"></span>kühler als im Mittel 1951 bis 1980, <span class="legende-farbe warm" aria-hidden="true"></span>wärmer. Die wärmsten Jahre: %(w)s.
      <span class="quelle">Daten: NASA GISS, GISTEMP v4, gemeinfrei, über github.com/datasets/global-temp (CC BY 4.0). Farbskala nach Ed Hawkins.</span></figcaption>
  </figure>
</section>

<div class="rahmen"><p class="sx-lehrkraft klein"><b>Sie unterrichten?</b> Alle Stunden mit QR-Code, eine Do Now aus der Vorstunde und Hinweise zum Board: <a href="lehrkraft.html">Für Lehrkräfte</a></p></div>
</main>
<script>window.START_INDEX = %(index)s; window.START_IMPULSE = %(wochen)s;</script>
<script src="start.js" defer></script>
""" % {"bio": einstieg("Biologie", "", ""), "geo": einstieg("Geografie", "", ""), "stufen": "".join(stufen), "impuls": impuls_html(aktuell),
       "meldungen": meldungen, "probieren": probieren, "jahre": jahre, "erstes": erstes, "letztes": letztes, "w": w,
       "index": json.dumps(index, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"),
       "wochen": json.dumps(wochen, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}
    seite += FUSS
    open(os.path.join(ENTWURF, "index.html"), "w", encoding="utf-8").write(seite)
    return len(index), aktuell["q"]
