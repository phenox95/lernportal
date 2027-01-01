#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 8, Exkursion „Der Wald als Zeitzeuge“ (Fuchsberge, Königswald, Sacrow). Schreibt ../index.html
Fotos in ../bilder/ entstehen mit tools/wald-bilder/fotos.py, Nachweise in bilder.json"""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 5, "tools"))
from praes_garden import Bilder, auftrag, e, folie, fragenfeld, kopfzeile, seite  # noqa: E402
from praes_uebung import DICHT, FRAGE, entdecker, haken, kurz, schieber, schreib, zwei  # noqa: E402

F = Bilder("bilder", os.path.join(HIER, "bilder.json"))
STIL = "<style>\n" + DICHT + """
.wa-start { display: grid; grid-template-columns: minmax(0, 1fr) 600px; grid-gap: 36px; -webkit-align-items: center; align-items: center; }
.wa-start img { display: block; width: 100%; height: 372px; object-fit: cover; }
.wa-start h1 { margin: 10px 0 14px; font-size: 76px; line-height: 1.04; color: var(--color-tinte-kopf); }
.wa-phasen { display: grid; grid-template-columns: repeat(6, 1fr); grid-gap: 12px; margin: 24px 0 0; }
.wa-phasen button { min-height: 92px; padding: 10px 12px; border: 0; border-top: 5px solid var(--color-sonne); border-radius: 0; background: rgba(255, 255, 255, .1); color: var(--color-tinte-kopf); font: inherit; font-size: 21px; font-weight: 700; line-height: 1.25; text-align: left; cursor: pointer; }
.wa-phasen span { display: block; margin-top: 6px; font-size: 17px; font-weight: 400; }
.wa-stock { display: block; }
.wa-stock button { display: block; position: relative; width: 100%; margin: 0 0 6px; padding: 0; border: 0; border-radius: 0; background: none; overflow: hidden; cursor: pointer; font: inherit; text-align: left; }
.wa-stock img { display: block; width: 100%; height: 100%; object-fit: cover; }
.wa-stock b { position: absolute; left: 12px; bottom: 10px; padding: 3px 14px; background: var(--color-paper); color: var(--color-ink); font-size: 22px; }
.wa-stock i { position: absolute; right: 12px; bottom: 10px; padding: 3px 12px; background: rgba(7, 35, 17, .85); color: #fff; font-size: 20px; font-style: normal; }
.wa-stock button.an, .wa-arten button.an img { outline: 6px solid var(--color-sonne); outline-offset: -6px; }
.wa-stock button.an b { background: var(--color-ink); color: var(--color-paper); }
.wa-stock button.gesehen b::after, .wa-arten button.gesehen b::after { content: " ✓"; }
.wa-arten { display: grid; -webkit-align-items: start; align-items: start; grid-template-columns: repeat(5, 1fr); grid-gap: 14px; }
.wa-arten button { padding: 0; border: 0; border-radius: 0; background: none; font: inherit; font-size: 20px; line-height: 1.25; color: var(--color-ink); text-align: left; cursor: pointer; }
.wa-arten img { display: block; width: 100%; height: 178px; object-fit: cover; }
.wa-arten b { display: block; margin-top: 8px; }
.wa-arten + div, .wa-unten { margin-top: 14px; }
.wa-arten-text .en-text { min-height: 62px; font-size: 22px; }
.wa-arten-text .en-zahl { margin: 8px 0 10px; padding-top: 6px; }
.wa-arten-text .en-name { font-size: 28px; }
.wa-kern { margin: 14px 0 0; padding: 12px 18px; background: var(--color-paper-3); font-size: 22px; line-height: 1.38; }
.wa-kreis [data-n] .ring { fill: none; stroke: #1b241d; stroke-width: 5; }
.wa-kreis [data-n].an .ring { stroke: #E0A21B; stroke-width: 12; }
.wa-kreis .en-bild [data-n] text, .en-bild [data-n] text.name { font: 700 27px Andika, sans-serif; fill: #1b241d; }
.wa-kreis .en-bild [data-n].an text:not(.name) { fill: #fff; }
.en-bild [data-n].an text.name { fill: #1b241d; }
.wa-drei { display: grid; grid-template-columns: 1fr 1fr 1fr; grid-gap: 20px; margin: 12px 0 0; }
.wa-drei img { display: block; width: 100%; height: 240px; object-fit: cover; }
.wa-drei h3 { margin: 12px 0 6px; font-size: 25px; line-height: 1.2; }
.wa-drei p { margin: 0; font-size: 20px; line-height: 1.38; }
.wa-drei .pr-loesung p { padding: 10px 14px !important; }
.wa-zwei { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 20px; margin: 0 0 14px; }
.wa-zwei figure { margin: 0; }
.wa-zwei img { display: block; width: 100%; height: 218px; object-fit: cover; }
.wa-zwei figcaption { margin-top: 6px; font-size: 24px; font-weight: 700; line-height: 1.3; }
.wa-tab { width: 100%; border-collapse: collapse; font-size: 21px; line-height: 1.3; }
.wa-tab th, .wa-tab td { padding: 7px 12px 7px 0; border-bottom: 1px solid var(--color-rule-2); text-align: left; vertical-align: top; }
.wa-tab td:first-child { width: 190px; font-weight: 700; }
.wa-ort img { display: block; width: 100%; height: 340px; object-fit: cover; }
.wa-ort .ub-haken { min-height: 60px; font-size: 24px; line-height: 1.3; }
.wa-ort .pr-hilfe { margin-top: 12px; }
.wa-wort { white-space: nowrap; }
.wa-themen { display: grid; grid-template-columns: repeat(5, 1fr); grid-gap: 14px; }
.wa-themen button { padding: 0 0 10px; border: 3px solid var(--color-ink); border-radius: 0; background: var(--color-paper); font: inherit; font-size: 18px; line-height: 1.3; color: var(--color-ink); text-align: left; cursor: pointer; }
.wa-themen img { display: block; width: 100%; height: 130px; object-fit: cover; }
.wa-themen b { display: block; margin: 8px 12px 0; font-size: 21px; }
.wa-themen span { display: block; margin: 0 12px; }
.wa-themen button.an { background: var(--color-ink); color: var(--color-paper); }
.wa-luft .ub-schieber img { width: 100%; }
.wa-luft .pr-auftrag { margin-bottom: 14px; }
.wa-eigen { margin-top: 10px; font-size: 18px; line-height: 1.35; }
.wa-eigen label { display: inline-block; margin: 6px 14px 0 0; text-decoration: underline; cursor: pointer; }
.wa-eigen input { position: absolute; width: 1px; height: 1px; opacity: 0; }
.wa-mass { display: grid; grid-template-columns: repeat(3, 1fr); grid-gap: 14px; }
.wa-mass button { display: -webkit-flex; display: flex; -webkit-flex-direction: column; flex-direction: column; -webkit-justify-content: flex-start; justify-content: flex-start; -webkit-align-items: stretch; align-items: stretch; position: relative; padding: 0; border: 3px solid transparent; border-radius: 0; background: var(--color-paper-2); font: inherit; font-size: 21px; font-weight: 700; line-height: 1.25; color: var(--color-ink); text-align: left; cursor: pointer; }
.wa-mass img { display: block; -webkit-flex: none; flex: none; width: 100%; height: 100px; object-fit: cover; }
.wa-mass span { display: block; padding: 7px 12px 9px; }
.wa-mass button[aria-pressed="true"] { border-color: var(--color-ink); background: var(--color-ink); color: var(--color-paper); }
.wa-mass button[aria-pressed="true"]::after { content: "✓"; position: absolute; right: 8px; top: 8px; width: 44px; height: 44px; background: var(--color-ink); color: #fff; font-size: 30px; line-height: 44px; text-align: center; }
.wa-aus { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 14px; margin: 12px 0 0; }
.wa-aus p { margin: 0; padding: 9px 16px; min-height: 118px; box-sizing: border-box; background: var(--color-paper-2); font-size: 18px; line-height: 1.35; }
.wa-warn { position: absolute; right: 80px; top: 60px; margin: 0; font-size: 21px; font-weight: 700; color: #A3281C; }
html.lp-lesen .pr-folie .wa-warn { position: static; }
.wa-pole { display: grid; grid-template-columns: auto minmax(0, 1fr) auto; grid-gap: 20px; -webkit-align-items: center; align-items: center; font-size: 26px; font-weight: 700; }
html.lp-lesen-schmal .pr-folie .wa-start, html.lp-lesen-schmal .pr-folie .wa-drei, html.lp-lesen-schmal .pr-folie .wa-zwei, html.lp-lesen-schmal .pr-folie .wa-aus { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .wa-start h1 { font-size: 44px; }
html.lp-lesen-schmal .pr-folie .wa-start img { height: 220px; }
html.lp-lesen-schmal .pr-folie .wa-phasen, html.lp-lesen-schmal .pr-folie .wa-arten, html.lp-lesen-schmal .pr-folie .wa-themen, html.lp-lesen-schmal .pr-folie .wa-mass { grid-template-columns: 1fr 1fr !important; }
html.lp-lesen-schmal .pr-folie .wa-arten img { height: 150px; }
html.lp-lesen-schmal .pr-folie .wa-stock b, html.lp-lesen-schmal .pr-folie .wa-stock i { left: 6px; right: auto; bottom: 6px; padding: 2px 8px; font-size: 16px; }
html.lp-lesen-schmal .pr-folie .wa-stock i { left: auto; right: 6px; }
html.lp-lesen-schmal .pr-folie .wa-mass button, html.lp-lesen-schmal .pr-folie .wa-themen button { font-size: 17px; }
html.lp-lesen-schmal .pr-folie .wa-mass img { height: 96px; }
html.lp-lesen-schmal .pr-folie .wa-ort img { height: 240px; }
html.lp-lesen-schmal .pr-folie .wa-pole { grid-template-columns: 1fr 1fr !important; font-size: 20px; }
html.lp-lesen-schmal .pr-folie .wa-pole input { grid-column: 1 / -1; grid-row: 2; }
.pr-folie[data-einfach] .wa-drei .pr-schritt { display: block; }
</style>
"""


def nachweis(*namen, dazu=""):
    return '<p class="pr-nachweis ge-fest">%s</p>' % " · ".join(list(dict.fromkeys(F.nachweis(n) for n in namen)) + ([dazu] if dazu else []))


def karte(n, name, text, innen, stil=""):
    return '<button type="button" data-n="%s" data-t="%s"%s>%s</button>' % (e(name), e(text), ' style="%s"' % stil if stil else "", innen)


def feld(html, anfang, dazu=""):
    """Rahmen für [data-entdecker] mit eigenen Knöpfen"""
    return '<div class="en-bild" data-welt="1">%s</div>' % html, '<p class="en-name" aria-live="polite">%s</p><p class="en-text"></p><p class="en-zahl"></p>%s' % (anfang, dazu)


PUNKTE = ((760, 500, "Beschreibe", "Beschreibe, wo der Waldboden licht oder dunkel ist."), (905, 170, "Vergleiche", "Vergleiche die Höhe der Bäume. Wo sind sie unterschiedlich hoch?"), (440, 340, "Suche", "Suche Totholz. Wo liegt oder steht es?"),
          (500, 95, "Zeige", "Zeige, wo die Bäume besonders dicht stehen."), (640, 590, "Nenne", "Nenne Orte, an denen unterschiedliche Pflanzen wachsen."))
STOCK = (("kronen", "Baumschicht", "über 5 m", "Hohe Bäume über 5 m. Ihre Kronen fangen das meiste Licht. Hier leben Vögel und Fledermäuse.", 160), ("mischwald", "Strauchschicht", "1 bis 5 m", "1 bis 5 m. Junge Bäume und Sträucher. Sie bieten Nistplätze und Beeren.", 132),
         ("baerlauch", "Krautschicht", "bis 1 m", "Bis 1 m. Gräser, Farne und Blumen. Das Licht am Boden entscheidet, was hier wächst.", 112), ("moos", "Moos- und Bodenschicht", "am Boden", "Moos, Pilze und Laub. Hier leben Zersetzer. Der Boden hält Wasser fest.", 84))
ARTEN = (("koenigswald", "Bäume und Pflanzen", "Sie bauen mit Licht Nahrung und Holz auf. Sie sind Nahrung und Lebensraum für andere Arten."), ("hummel", "Bestäuber", "Bienen und Schmetterlinge übertragen Pollen von Blüte zu Blüte. So entstehen Früchte und Samen."),
         ("reh", "Pflanzenfresser", "Rehe und Raupen fressen Pflanzenteile. Sie sind selbst Nahrung für andere Tiere."), ("specht", "Räuber und Insektenfresser", "Spechte, Fledermäuse und Füchse fressen andere Tiere. So bleiben die Bestände im Gleichgewicht."),
         ("assel", "Zersetzer", "Pilze, Bakterien und Bodentiere bauen Totes ab. Die Nährstoffe gehen zurück in den Boden."))
KREIS = (("birkenholz", "Totholz entsteht", "Ein Baum stirbt. Der Stamm bleibt stehen oder liegt am Boden."), ("pilz", "Pilze und Insekten", "Pilze und Insekten dringen in das Holz ein. Das Holz wird weich."), ("assel", "Zersetzer", "Bakterien und Bodentiere zersetzen das Holz. Sie sind die Zersetzer."),
         ("humus", "Nährstoffe und Humus", "Es entsteht Humus. Er enthält Nährstoffe für Pflanzen."), ("jungpflanze", "Neue Bäume", "Auf dem Humus keimen junge Bäume. Der Kreislauf ist geschlossen."))
ALTS = {"birkenholz": "Moosbewachsene Birkenstämme am Boden", "pilz": "Baumpilz an einem Birkenstamm", "assel": "Kellerassel auf Holz", "humus": "Dunkler Waldboden mit alten Blättern und Nadeln", "jungpflanze": "Junge Pflanze auf dem Waldboden"}


def schild(x, y, zeilen):
    b, h = max(len(z) for z in zeilen) * 13.5 + 26, 30 * len(zeilen) + 12
    return '<rect x="%.0f" y="%d" width="%.0f" height="%d" style="fill:#F4F1E4;stroke:#1b241d;stroke-width:3"/>' % (x - b / 2, y + 96 - h, b, h) + "".join('<text class="name" x="%d" y="%d" style="font-size:24px">%s</text>' % (x, y + 96 - h + 30 + 30 * j, z) for j, z in enumerate(zeilen))


def kreislauf():
    orte = ((400, 114), (672, 252), (580, 494), (220, 494), (128, 252))
    pfeile = ("M500 118Q590 134 634 160", "M694 354Q690 392 660 428", "M480 500H324", "M144 432Q112 392 108 358", "M166 160Q212 132 300 118")
    s = '<defs><marker id="wa-p" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10Z" style="fill:#1b241d"/></marker></defs>'
    s += "".join('<path d="%s" marker-end="url(#wa-p)" style="fill:none;stroke:#1b241d;stroke-width:6"/>' % p for p in pfeile)
    for i, ((bild, name, text), (x, y)) in enumerate(zip(KREIS, orte)):
        zeilen = {"Nährstoffe und Humus": ("Nährstoffe", "und Humus"), "Pilze und Insekten": ("Pilze und", "Insekten")}.get(name, (name,))
        d = F.daten[bild]
        g = 184 if d["w"] <= d["h"] else 184 * d["w"] / d["h"]
        s += ('<g data-n="%d. %s" data-t="%s" tabindex="0" role="button" aria-label="Schritt %d: %s"><clipPath id="wa-c%d"><circle cx="%d" cy="%d" r="90"/></clipPath><image href="%s" xlink:href="%s" x="%.0f" y="%d" width="%.0f" height="184" clip-path="url(#wa-c%d)" preserveAspectRatio="xMidYMid slice"/>'
              '<circle class="ring" cx="%d" cy="%d" r="90" style="fill:none"/><circle cx="%d" cy="%d" r="25" style="stroke-width:4"/><text x="%d" y="%d" style="font-size:28px">%d</text>%s</g>'
              % (i + 1, name, e(text), i + 1, name, i, x, y, F.src(bild), F.src(bild), x - g / 2, y - 92, g, i, x, y, x - 72, y - 62, x - 72, y - 52, i + 1,
                 schild(x, y, zeilen)))
    return s + '<text x="400" y="300" style="font:700 30px Andika,sans-serif;text-anchor:middle;fill:#1b241d">Kreislauf</text><text x="400" y="336" style="font:700 30px Andika,sans-serif;text-anchor:middle;fill:#1b241d">des Totholzes</text>'


KREISBILD, KREISTEXT = '<div class="en-bild" data-welt="1"><svg viewBox="0 14 800 584" role="group" aria-label="Kreislauf des Totholzes">%s</svg></div>' % kreislauf(), '<p class="en-name" aria-live="polite">Tippe auf eine Station.</p><p class="en-text"></p><p class="en-zahl"></p>'
KLIMA = (("jahresringe", "Kohlenstoff speichern", "Bäume nehmen CO<sub>2</sub> auf und bauen Holz. Auch Totholz und Humus speichern Kohlenstoff.", "Jahresringe in einem Baumstamm"), ("blick-hoch", "Kühlen durch Verdunstung", "Bäume geben Wasserdampf ab. Das kühlt die Umgebung, besonders an heißen Tagen.", "Blick nach oben in Baumkronen"),
         ("moos", "Wasser halten", "Waldboden und Moos halten Wasser fest. Sie geben es langsam wieder ab.", "Moos auf einem Baumstamm"))


def ort(buchstabe, name, aufgaben, woerter, saetze, bild, alt, lage="50% 50%"):
    links = '<p class="pr-tipp" style="margin:0 0 4px">Tippe eine Aufgabe an, wenn ihr sie erledigt habt.</p>' + haken(aufgaben) + '<p class="pr-hilfe"><b>Wortspeicher:</b> %s</p><p class="pr-hilfe"><b>Satzbausteine:</b> %s</p>' % (" · ".join('<span class="wa-wort">%s</span>' % w for w in woerter), saetze)
    return folie(name, kopfzeile("Forschen, Schwerpunkt " + buchstabe, 0, "mündlich, am Ort"), buchstabe + " · " + name,
                 zwei(links, F.img(bild, alt).replace("<img", '<img style="object-position:%s"' % lage, 1) + nachweis(bild), "minmax(0,1fr) 440px").replace("ge-zwei", "ge-zwei wa-ort"), "ge-dicht")


THEMEN = (("mischwald", "Stockwerkbau", "Schichten", "Verschiedene Vegetationsschichten bieten unterschiedliche Lebensräume."), ("hummel", "Artenvielfalt", "Aufgaben", "Unterschiedliche Arten erfüllen unterschiedliche Aufgaben im Ökosystem."), ("birkenholz", "Totholz", "Kreislauf", "Totholz ist Lebensraum und Nahrung. Pilze, Bakterien und Bodentiere zersetzen es."),
          ("blick-hoch", "Wald und Klima", "Kohlenstoff, Wasser", "Wälder speichern Kohlenstoff, kühlen durch Verdunstung und beeinflussen den Wasserhaushalt."), ("kiefernforst", "Waldtypen", "Forst, Mischwald", "Gleichförmige Bestände können anfälliger sein. Die Eignung hängt auch vom Standort ab."))
MASSNAHMEN = (("birkenholz", "Totholz erhalten", "Lebensraum und Nahrung für Pilze, Käfer und Spechte.", "Äste und Stämme an Wegen können gefährlich sein."), ("mischwald", "Mischwald fördern", "Mehr Arten und Schichten. Der Wald kann widerstandsfähiger werden.", "Pflanzung und Pflege kosten Zeit und Geld."),
              ("weg", "Wege bündeln", "Weniger Störung, mehr ruhige Waldbereiche.", "Längere Wege, weniger Zugang zu manchen Stellen."), ("reh", "Ruhezonen schaffen", "Rückzugsräume für scheue Tiere.", "Teile des Waldes sind für Besucher gesperrt."),
              ("wegstein", "Besucherströme lenken", "Besucher verteilen sich. Schilder erklären den Wald.", "Lenkung kostet Geld. Regeln werden nicht immer befolgt."), ("pfuhl", "Waldflächen natürlich entwickeln lassen", "Struktur und Totholz entstehen von selbst.", "Weniger Holzertrag. Die Entwicklung dauert Jahrzehnte."))

SKRIPT = """<script>
document.addEventListener("DOMContentLoaded", function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  function alle(s) { return [].slice.call(document.querySelectorAll(s)); }
  var folien = alle(".pr-folie");
  /* Sprung zu einer Phase */
  alle("[data-go]").forEach(function (b) { b.addEventListener("click", function () { var ziel = +b.getAttribute("data-go") - 1, n = 0; while (folien[ziel].className.indexOf(" an") < 0 && n++ < 60) $("pr-vor").click(); }); });
  /* Eigene Bilder bleiben auf dem Gerät */
  [["wa-frueher", ".wa-luft .ub-oben img"], ["wa-heute", ".wa-luft .ub-schieber > img"]].forEach(function (p) {
    $(p[0]).addEventListener("change", function () { var d = this.files && this.files[0], r; if (!d) return; r = new FileReader(); r.onload = function () { document.querySelector(p[1]).src = r.result; $("wa-quelle").textContent = "Eigenes Bild von diesem Gerät."; }; r.readAsDataURL(d); });
  });
  /* Genau zwei Maßnahmen */
  var K = alle(".wa-mass button"), wahl = [];
  function zeige() {
    K.forEach(function (b) { b.setAttribute("aria-pressed", wahl.indexOf(b) >= 0 ? "true" : "false"); });
    alle(".wa-aus p").forEach(function (p, i) { var b = wahl[i]; p.innerHTML = b ? "<b>" + b.textContent + "</b><br><b>Dafür:</b> " + b.getAttribute("data-dafuer") + "<br><b>Dagegen:</b> " + b.getAttribute("data-dagegen") : i ? (wahl.length ? "Wähle noch eine Maßnahme." : "") : "Tippe zwei Maßnahmen an."; });
    $("wa-gewaehlt").innerHTML = wahl.length ? "<b>Eure Maßnahmen:</b> " + wahl.map(function (b) { return b.textContent; }).join(" und ") : "<b>Eure Maßnahmen:</b> noch keine gewählt (Folie davor).";
  }
  K.forEach(function (b) { b.addEventListener("click", function () {
    var i = wahl.indexOf(b); $("wa-warn").textContent = "";
    if (i >= 0) wahl.splice(i, 1); else if (wahl.length < 2) wahl.push(b); else { $("wa-warn").textContent = "Höchstens zwei Maßnahmen. Wähle eine ab."; return; }
    zeige();
  }); });
  zeige();
  $("wa-pos").addEventListener("input", function () { var v = +this.value; $("wa-pos-text").textContent = v < 35 ? "Näher am Naturschutz." : v > 65 ? "Näher an der Erholung." : "Ausgewogen zwischen Naturschutz und Erholung."; });
});
</script>
"""

PHASEN = ((2, "Einstieg", "0–15 Min."), (4, "Waldwissen", "15–30 Min."), (9, "Forschen", "30–65 Min."), (14, "Auflösung", "65–85 Min."), (16, "Entscheiden", "85–110 Min."), (19, "Sicherung", "110–120 Min."))
stock = feld('<div class="wa-stock">%s</div>' % "".join(karte(b, n, t, F.img(b, n) + "<b>%s</b><i>%s</i>" % (n, h), "height:%dpx" % g) for b, n, h, t, g in STOCK), "Tippe links auf eine Schicht.", '<p class="wa-kern"><b>Erkenntnis:</b> Verschiedene Schichten bieten unterschiedliche Lebensräume.</p>')
arten = feld('<div class="wa-arten">%s</div>' % "".join(karte(b, n, t, F.img(b, n) + "<b>%s</b>" % n) for b, n, t in ARTEN), "Tippe auf eine der fünf Gruppen.")
themen = feld('<div class="wa-themen">%s</div>' % "".join(karte(b, n, t, F.img(b, n) + "<b>%s</b><span>%s</span>" % (n, k)) for b, n, k, t in THEMEN), "Tippe ein Thema an. Dann erscheint die Erkenntnis dazu.")
GRENZE = (("mauer-1980", "1961–1989", "Die deutsch-deutsche Grenze verläuft durch diesen Raum. Grenzanlagen prägen die Landschaft.", "Mauer und kahler Sandstreifen vor der Heilandskirche in Sacrow, 1980"), ("schild-1989", "1989/1990", "Die Grenze öffnet sich. Die Grenzanlagen verschwinden nach und nach.", "Schild an der Straße zwischen Spandau und Groß Glienicke: Hier waren Deutschland und Europa bis zum 24. Dezember 1989 um 8 Uhr geteilt."),
          ("park-heute", "Heute", "Auf freien Flächen wachsen neue Pflanzen und junge Bäume.", "Wiese mit Weg, Büschen und Bäumen im Park Sacrow"))
ZUKUNFT = (("schutzgebiet", "Naturschutz", "Alte Bäume, Totholz und Lebensräume erhalten.", "Schild Naturschutzgebiet im Königswald"), ("holz", "Forstwirtschaft", "Klimastabilen Wald entwickeln und Holz nachhaltig nutzen.", "Gestapelte Baumstämme an einem Waldweg bei Sacrow"), ("spazieren", "Erholung", "Wald zugänglich machen, Naturerfahrungen ermöglichen.", "Menschen gehen auf einem Waldweg spazieren, von hinten gesehen"))


def drei(liste, schritte=False):
    return '<div class="wa-drei">' + "".join('<div%s>%s<h3>%s</h3><p>%s</p></div>' % (' class="pr-schritt" data-s="%d"' % (i + 1) if schritte else "", F.img(b, a), t, x) for i, (b, t, x, a) in enumerate(liste)) + '</div>'


FOLIEN = [
    '<section class="pr-folie pr-dunkel" aria-label="Titel"><div class="wa-start"><div><p class="pr-phase"><span>Biologie, Klasse 8, Exkursion</span></p><h1>Der Wald als Zeitzeuge</h1><p class="pr-lead">Fuchsberge und Königswald am Sacrower See</p><p style="margin:10px 0 0;font-size:20px">120 Minuten. Biologie, Geografie, Geschichte, BNE</p></div><div>' +
    F.img("koenigswald", "Sonne scheint durch junge Buchen im Königswald") + nachweis("koenigswald", dazu="Königswald am Sacrower See") + '</div></div><div class="wa-phasen" role="group" aria-label="Zu einer Phase springen">' + "".join('<button type="button" data-go="%d">%s<span>%s</span></button>' % p for p in PHASEN) + '</div></section>',

    folie("Beobachten", kopfzeile("Einstieg, 0–15 Min.", 8, "alle"), "Beobachte den Wald",
          '<p class="pr-tipp" style="margin:0 0 10px;font-size:21px">Geht gemeinsam durch den Waldabschnitt. Tippt die Punkte im Bild an. Ihr schreibt nicht. Zeigt euch die Stellen direkt am Ort. Vorlesen lassen ist erlaubt.</p>' +
          entdecker([("Wald", "0 0 1024 681", '<image href="%s" xlink:href="%s" width="1024" height="681"/>' % ((F.src("wald-stumpf"),) * 2), PUNKTE)], "Tippe einen Punkt im Bild an.", "Dann erscheint der Beobachtungsauftrag.", nachweis("wald-stumpf", dazu="Ein Beispielwald, nicht euer Exkursionsort"), "690px minmax(0,1fr)"), "ge-dicht"),

    fragenfeld(5, ["Was fällt euch auf?", "Was überrascht euch?", "Wo sieht der Wald anders aus?", "Welche Frage stellt sich euch?"]).replace('<div class="pr-fragenfeld"', auftrag(1, "<b>Tauscht</b> euch zu zweit aus: Was habt ihr gesehen?", "●○○ D") + '<div class="pr-fragenfeld"'),

    folie("Stockwerkbau", kopfzeile("Waldwissen, 15–30 Min.", 3, "alle"), "Stockwerkbau",
          '<div data-entdecker class="ge-zwei" style="grid-template-columns:680px minmax(0,1fr)">' + stock[0] + '<div>' + auftrag(1, "<b>Tippe</b> eine Schicht an. <b>Nenne</b> danach ein Beispiel aus dem Wald.", "●○○ D") + stock[1] + '</div></div>' + nachweis("kronen", "mischwald", "baerlauch", "moos", dazu="Krautschicht: Bärlauch am Sacrower See"), "ge-dicht"),

    folie("Artenvielfalt", kopfzeile("Waldwissen, 15–30 Min.", 3, "alle"), "Artenvielfalt",
          auftrag(1, "<b>Tippe</b> eine Gruppe an. <b>Erkläre</b>, welche Aufgabe sie im Wald hat.", "●●○ E") + '<div data-entdecker>' + arten[0] + '<div class="wa-arten-text wa-unten">' + arten[1] + '</div></div><p class="wa-kern" style="margin-top:0"><b>Erkenntnis:</b> Unterschiedliche Arten erfüllen unterschiedliche Aufgaben im Ökosystem.</p>' +
          nachweis(*[a[0] for a in ARTEN]), "ge-dicht"),

    folie("Totholz", kopfzeile("Waldwissen, 15–30 Min.", 4, "alle"), "Totholz ist lebendig",
          '<div data-entdecker class="ge-zwei wa-kreis" style="grid-template-columns:690px minmax(0,1fr)">' + KREISBILD + '<div>' + auftrag(1, "<b>Beschreibe</b> den Kreislauf. Tippe die Stationen der Reihe nach an.", "●●○ D–E") + KREISTEXT + '<p class="wa-kern"><b>Erkenntnis:</b> Totholz ist Lebensraum und Nahrung. Zersetzer bauen es ab.</p></div></div>' +
          nachweis(*[k[0] for k in KREIS]), "ge-dicht"),

    folie("Wald und Klima", kopfzeile("Waldwissen, 15–30 Min.", 3, "alle"), "Wald und Klima",
          auftrag(1, "<b>Nenne</b> drei Wirkungen, die ein Wald auf seine Umgebung hat.", "●○○ D") + '<p class="pr-tipp">Vermute zuerst mit den Bildern. Tippe dann auf „Wirkung zeigen“.</p><div class="wa-drei">' +
          "".join('<div>%s%s</div>' % (F.img(b, a), kurz("<b>%s:</b> %s" % (t, x), "Wirkung zeigen")) for b, t, x, a in KLIMA) + '</div>' + nachweis(*[k[0] for k in KLIMA]), "ge-dicht"),

    folie("Waldtypen", kopfzeile("Waldwissen, 15–30 Min.", 3, "zu zweit"), "Kiefernforst und Mischwald",
          '<div class="wa-zwei"><figure>' + F.img("kiefernforst", "Gleich alte Kiefern in Reihen, kahler Boden") + '<figcaption>Kiefernforst</figcaption></figure><figure>' + F.img("mischwald", "Hohe Bäume, darunter dichte Sträucher und junge Bäume") + '<figcaption>Mischwald</figcaption></figure></div>' +
          auftrag(1, "<b>Vergleiche</b> die Waldtypen. <b>Nenne</b> einen sichtbaren Unterschied.", "●●○ E") +
          '<details class="pr-loesung ub-kurz"><summary>Vergleich zeigen</summary><table class="wa-tab" style="margin-top:6px"><tr><td></td><th>Kiefernforst</th><th>Mischwald</th></tr>' + "".join("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % z for z in (
              ("Baumarten", "meist eine Art, gleich alt", "mehrere Arten, verschieden alt"), ("Schichten", "meist eine Schicht", "mehrere Schichten, auch Totholz"), ("Bei Trockenheit", "kann anfälliger sein", "kann widerstandsfähiger sein"))) + '</table></details>'
          '<p class="pr-tipp"><b>Wichtig:</b> Ob ein Wald geeignet ist, hängt auch vom Standort ab.</p>' + nachweis("kiefernforst", "mischwald"), "ge-dicht"),

    folie("Forschen", kopfzeile("Forschen, 30–65 Min.", 35, "Gruppen"), "Den Wald lesen lernen",
          auftrag(1, "<b>Verteilt</b> die drei Schwerpunkte in eurer Gruppe.") + auftrag(2, "<b>Untersucht</b> zwei unterschiedliche Waldabschnitte.", "●●○ E–F") + auftrag(3, "<b>Zeigt</b> eure Entdeckungen direkt am Untersuchungsort.", "●●○ E") +
          drei((("forstweg", "A · Waldstruktur", "Wie ist der Wald aufgebaut?", "Weg durch den Königswald mit Buchen und Birken"), ("spechthoehlen", "B · Lebensräume", "Wer lebt hier und wo?", "Abgestorbene Birke mit Spechthöhlen"), ("waldlicht", "C · Waldzustand", "Wie geht es dem Wald?", "Lange Schatten in einem lichten Wald in Kladow"))) +
          '<p class="wa-kern"><b>Arbeitsweise:</b> Nicht schreiben. Beobachten, zeigen und mündlich erklären.</p>' + nachweis("forstweg", "spechthoehlen", "waldlicht"), "ge-dicht"),

    ort("A", "Waldstruktur", ("<b>Nenne</b> die Baumarten, die du erkennst.", "<b>Vergleiche</b> Höhe und Stammdicke der Bäume.", "<b>Beschreibe</b>, welche Vegetationsschichten es gibt."), ("Baum-art", "Stamm-di-cke", "Ve-ge-ta-ti-ons-schicht", "Baum-schicht", "Kraut-schicht"), "Hier stehen … · Die Bäume sind … als … · Ich sehe … Schichten.", "forstweg", "Weg durch den Königswald mit Buchen und Birken"),
    ort("B", "Lebensräume", ("<b>Zeige</b>, wo Tiere Schutz finden.", "<b>Erkläre</b>, welche Bedeutung Totholz hat.", "<b>Suche</b> Hinweise auf Pilze und Zersetzer."), ("Tot-holz", "Zer-set-zer", "Le-bens-raum", "Pilz", "Hu-mus"), "Hier finden Tiere Schutz, weil … · Totholz ist wichtig, weil … · Ich sehe Spuren von …", "spechthoehlen", "Abgestorbene Birke mit Spechthöhlen", "50% 20%"),
    ort("C", "Waldzustand", ("<b>Prüfe</b>, ob es Anzeichen für Trockenstress gibt.", "<b>Beschreibe</b>, wie viel Licht den Boden erreicht.", "<b>Zeige</b>, wo junge Bäume nachwachsen.", "<b>Beurteile</b>, welcher Abschnitt strukturreicher ist."), ("Troc-ken-stress", "Nach-wuchs", "struk-tur-reich", "Licht"), "Ich erkenne Trockenstress an … · Abschnitt … ist strukturreicher, weil …", "waldlicht", "Lange Schatten in einem lichten Wald in Kladow"),

    folie("Erklären", kopfzeile("Forschen, 30–65 Min.", 5, "Gruppen"), "Erklärt eure Beobachtungen",
          auftrag(1, "<b>Erkläre</b> eine Beobachtung mit dem Waldwissen von vorhin. Tippe ein Thema an.", "●●○ E–F") + '<div data-entdecker>' + themen[0] + '<div class="wa-arten-text wa-unten">' + themen[1] + '</div></div>'
          '<p class="pr-hilfe" style="margin-top:0"><b>Satzbausteine:</b> Ich habe gesehen, dass … · Das passt zu …, weil … · Das erkläre ich so: …</p><p class="pr-tipp">Freiwillig: Beobachtungen auf dem Klemmbrett festhalten, Bäume und Pflanzen mit der Bestimmungshilfe bestimmen.</p>' + nachweis(*[t[0] for t in THEMEN]), "ge-dicht"),

    folie("Früher und heute", kopfzeile("Auflösung, 65–85 Min.", 10, "Gruppen"), "Die Landschaft hat eine Geschichte",
          zwei(schieber(F.img("frueher", "Sacrow 1980: Mauer und kahler Sandstreifen vor der Heilandskirche"), F.img("heute", "Sacrow 2020: Wiese, Büsche und ein großer Baum vor der Heilandskirche"), "1980", "2020", "Regler zwischen früher und heute") +
               '<p class="pr-nachweis ge-fest" id="wa-quelle">Heilandskirche in Sacrow, von Norden. ' + F.nachweis("frueher") + " · " + F.nachweis("heute") + '</p>',
               auftrag(1, "<b>Zeige</b>, wo die Grenzanlagen verliefen.", "●○○ D") + auftrag(2, "<b>Nenne</b> die Freiflächen, die du erkennst.", "●○○ D") + auftrag(3, "<b>Beschreibe</b>, wie sich die Vegetation verändert hat.", "●●○ E") + auftrag(4, "<b>Vermute</b>, wie die damalige Nutzung die Landschaft geprägt haben könnte.", "●●○ E–F") +
               '<div class="wa-eigen ge-text">Andere Bilder vergleichen, zum Beispiel Luftbilder aus dem Geoportal Berlin. Sie bleiben auf diesem Gerät.<br><label>Bild früher laden<input type="file" id="wa-frueher" accept="image/*"></label><label>Bild heute laden<input type="file" id="wa-heute" accept="image/*"></label></div>', "740px minmax(0,1fr)").replace("ge-zwei", "ge-zwei wa-luft"), "ge-dicht"),

    folie("Die Grenze", kopfzeile("Auflösung, 65–85 Min.", 8, "alle"), "Die Grenze prägte die Landschaft",
          drei(GRENZE, True) + '<div style="height:12px"></div>' + auftrag(1, "<b>Erkläre</b>, welche Spuren davon in unserem Wald sichtbar sein könnten.", "●●● F") +
          kurz("Politische Entscheidungen und Nutzungen prägen Landschaften über Jahrzehnte.", "Erkenntnis zeigen") + nachweis(*[g[0] for g in GRENZE], dazu="Orte: Sacrow, Straße Spandau–Groß Glienicke, Park Sacrow"), "ge-dicht", "data-aufbau data-einfach"),

    folie("Zukunft", kopfzeile("Entscheiden, 85–110 Min.", 5, "alle"), "Wem gehört der Wald der Zukunft?",
          drei(ZUKUNFT) + '<p class="wa-kern" style="font-size:20px"><b>Hier gibt es Streit:</b> Altholz belassen oder Holz ernten? · Holzeinschlag oder ruhiger Wald? · Totholz und Ruhezonen oder freie, sichere Wege?</p><div style="height:12px"></div>' +
          auftrag(1, "<b>Entwickelt</b> als Planungsteam zwei Maßnahmen für die zukünftige Waldentwicklung.", "●●● F–G") + nachweis(*[z[0] for z in ZUKUNFT]), "ge-dicht"),

    folie("Maßnahmen", kopfzeile("Entscheiden, 85–110 Min.", 10, "Gruppen"), "Wählt genau zwei Maßnahmen",
          auftrag(1, "<b>Wähle</b> zwei Maßnahmen. <b>Wäge</b> ab, was dafür und dagegen spricht.", "●●● F") +
          '<div class="wa-mass">' + "".join('<button type="button" aria-pressed="false" data-dafuer="%s" data-dagegen="%s">%s<span>%s</span></button>' % (e(a), e(g), F.img(b, "").replace("<img", '<img style="object-position:50%% %s"' % {"reh": "14%"}.get(b, "50%"), 1), n) for b, n, a, g in MASSNAHMEN) + '</div><div class="wa-aus" aria-live="polite"><p></p><p></p></div><p class="wa-warn" id="wa-warn" role="status"></p>' + nachweis(*[m[0] for m in MASSNAHMEN]), "ge-dicht"),

    folie("Begründen", kopfzeile("Entscheiden, 85–110 Min.", 10, "Gruppen"), "Begründet und positioniert euch",
          '<p class="ge-text" id="wa-gewaehlt" style="margin:0 0 16px;font-size:23px"></p>' + auftrag(1, "<b>Begründe</b> eure Empfehlung. Hake ab, was ihr genannt habt.", "●●● F") + haken(("Beobachtung 1 aus dem Gelände", "Beobachtung 2 aus dem Gelände", "Ein Zusammenhang aus dem Waldwissen")) + '<div style="height:20px"></div>' +
          auftrag(2, "<b>Positioniert</b> euch zwischen den Polen.", "●●● F") + '<div class="wa-pole"><span>Naturschutz</span><input class="ub-regler" type="range" id="wa-pos" min="0" max="100" value="50" aria-label="Position zwischen Naturschutz und Erholung"><span>Erholung</span></div><p id="wa-pos-text" role="status" style="margin:0;font-size:22px;text-align:center">Ausgewogen zwischen Naturschutz und Erholung.</p>', "ge-dicht"),

    folie("Sicherung", kopfzeile("Sicherung, 110–120 Min.", 10, "alle"), "Was nehmen wir mit?",
          FRAGE + zwei(auftrag(1, "<b>Stelle</b> eure Empfehlung kurz <b>vor</b>: zwei Maßnahmen, Begründung, Position.", "●●○ E") + auftrag(2, "<b>Formuliere</b> eine neue Erkenntnis. Was werdet ihr beim nächsten Waldspaziergang anders wahrnehmen?", "●●○ E") + schreib("Neue Erkenntnis", "Beim nächsten Waldspaziergang …", 96) +
                       '<div style="height:18px"></div>' + auftrag(3, "<b>Beurteile</b> zum Schluss: Ist ein Wald ohne Menschen automatisch ein besserer Wald?", "●●● F"),
                       F.img("koenigswald", "Sonne scheint durch junge Buchen im Königswald").replace("<img", '<img style="width:100%;height:auto"', 1) + nachweis("koenigswald"), "minmax(0,1fr) 480px"), "ge-dicht"),
]

seite("biologie/klasse-8/lebensraeume/wald-als-zeitzeuge", "Der Wald als Zeitzeuge (Bio 8, Exkursion)", "Präsentation zur Exkursion Fuchsberge und Königswald am Sacrower See: Beobachten, Waldwissen, Forschen, früher und heute an der Grenze, Maßnahmen für die Zukunft.",
      FOLIEN, "praes-b8-wald-als-zeitzeuge", stil=STIL, skript=SKRIPT, ueben=True, direkt=True, zurueck="../../../", zurueck_text="Zu Biologie")
