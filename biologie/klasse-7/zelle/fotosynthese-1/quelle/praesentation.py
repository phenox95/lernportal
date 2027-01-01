#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Fotosynthese 1, Van Helmonts Weide. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

IMG = "../../../../../assets/img/fotosynthese-1/"
STIL = """
.f1-vier { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 18px; margin: 6px 0 14px; }
.f1-vier > div { position: relative; }
.f1-vier img, .f1-vier svg { display: block; width: 100%; height: 190px; object-fit: cover; background: #eef0e2; }
.f1-vier b { position: absolute; left: 10px; top: 8px; width: 38px; height: 38px; border-radius: 50%; background: #072311; color: #fff; font-size: 22px; line-height: 38px; text-align: center; }
.f1-vier .ub-ziel { display: block; height: 52px; margin-top: 8px; }
.pr-folie[data-einfach] .f1-versuch .pr-schritt { display: block; max-width: none; margin: 0; padding: 0; border: 0; }
.f1-versuch { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 36px; }
.f1-paar { display: grid; grid-template-columns: 250px minmax(0, 1fr); grid-gap: 28px; -webkit-align-items: center; align-items: center; }
.f1-bild { height: 430px; overflow: hidden; background: #fff; }
.f1-bild img { display: block; width: 632px; max-width: none; height: 430px; }
.f1-paar p { margin: 0 0 18px; font-size: 22px; color: var(--color-tinte-ink); }
.f1-paar p b { display: block; font-size: 40px; line-height: 1.15; color: #fff; }
.f1-paar h3 { margin: 0 0 20px; font-size: 26px; color: #F2B21B; }
.f1-strich { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 16px; }
.f1-strich > div { position: relative; }
.f1-strich .ub-zahl { display: block; width: 100%; min-height: 110px; padding: 8px; border: 0; background: var(--color-paper-2); font: inherit; font-size: 21px; color: var(--color-ink); cursor: pointer; }
.f1-strich .ub-anz { display: block; min-height: 50px; font-size: 40px; font-weight: 700; line-height: 50px; color: #1F6A19; }
.f1-strich .ub-anz:empty::after { content: "0"; }
.f1-strich .ub-minus { position: absolute; right: 0; top: 0; width: 46px; height: 46px; border: 0; background: none; font: 700 26px/1 Andika, sans-serif; cursor: pointer; }
.f1-werte { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 20px; margin-bottom: 12px; }
.f1-werte p { margin: 0; padding: 8px 20px; background: var(--color-paper-2); font-size: 21px; }
.f1-werte b { display: block; font-size: 42px; line-height: 1.15; color: #1F6A19; }
.f1-baustoff .ub-aussage { padding-top: 6px; padding-bottom: 6px; }
html.lp-lesen-schmal .pr-folie .f1-paar.f1-paar { grid-template-columns: 150px minmax(0, 1fr) !important; grid-gap: 12px !important; }
html.lp-lesen-schmal .pr-folie .f1-bild { height: 215px !important; }
html.lp-lesen-schmal .pr-folie .f1-bild img { width: 316px !important; max-width: none !important; height: 215px !important; }
html.lp-lesen-schmal .pr-folie .f1-bild img[style*="-376"] { margin-left: -188px !important; }
html.lp-lesen-schmal .pr-folie .f1-paar p b { font-size: 28px; }
"""
M2 = bild(IMG + "m2.webp", 900, 512, "M2: Schema der Fotosynthese. Pfeile führen zu den Pflanzenzellen mit Blattgrün und von ihnen weg.")
M3 = bild(IMG + "m3.webp", 1000, 560, "M3: Schema einer Blattzelle mit Chloroplasten, Zellwand, Zellkern und Vakuole")
VH = bild(IMG + "vh.webp", 856, 582, "Versuch von van Helmont: Weidenzweig im Kübel, nach fünf Jahren ein kleiner Baum")
BUCHE = (("A", R.FOTOS.img("wasserpest", "Viele gleiche Zellen dicht nebeneinander unter dem Mikroskop"), "Gewebe"), ("B", R.FOTOS.img("weide", "Eine große Weide an einem Teich"), "Organismus"),
         ("C", bild("../../bilder/modell-pflanzenzelle.webp", 1600, 900, "Eine einzelne Pflanzenzelle als Modell"), "Zelle"), ("D", R.FOTOS.img("blatt", "Ein großes grünes Blatt"), "Organ"))


def seite_(x, jahr, weide, erde):
    return ('<div class="f1-paar"><div class="f1-bild"><img src="%svh.webp" width="856" height="582" alt="%s" style="margin-left:-%dpx"></div><div><h3>%s</h3><p>Weide <b>%s</b></p><p>Erde (trocken) <b>%s</b></p></div></div>'
            % (IMG, "Weidenzweig in einem Kübel mit Erde" if not x else "Kleiner Weidenbaum in demselben Kübel", x, jahr, weide, erde))


FOLIEN = [
    titel(R.PHASE, "Fotosynthese", "Woraus eine Weide wächst", R.FOTOS.figur("weide", "Eine große Weide mit hängenden Zweigen an einem Teich", "Eine Trauerweide.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Von klein nach groß", '<div data-ablegen>' + auftrag(1, "<b>Ordne</b> den Bildern die Organisationsstufen zu: Zelle, Gewebe, Organ, Organismus. Schreibe sie von klein nach groß in dein Heft.", "●○○ D") + '<div class="f1-vier ub-raster-2">' +
          "".join('<div>%s<b>%s</b>%s</div>' % (i, n, R.ziel(w, "Bild " + n)) for n, i, w in BUCHE) + '</div>' + R.vorrat("Organismus", "Zelle", "Organ", "Gewebe") + R.knoepfe(True) + '</div>' + R.nachweis("wasserpest", "weide", "blatt", R.MODELLBILD), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "erst still schauen"), "Ein Versuch, fünf Jahre lang", '<div class="f1-versuch"><div class="pr-schritt an" data-s="0">%s</div><div class="pr-schritt" data-s="1">%s</div></div>' % (seite_(0, "Am Anfang", "2,5 kg", "100,00 kg"), seite_(376, "Nach 5 Jahren", "84,5 kg", "99,94 kg")) +
          '<p class="pr-tipp" style="margin-top:14px">Die Pflanze bekam nur Regenwasser. Der Kübel war abgedeckt.</p>', "ge-dicht pr-dunkel", "data-aufbau data-einfach"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]),

    folie("Hypothese", kopfzeile("Erarbeitung, Hypothese", 4, "allein, zu zweit, alle"), "Woher kommen die 82 kg?", auftrag(1, "<b>Stelle</b> eine Hypothese <b>auf</b>: Woher stammen die 82 kg, die die Weide zugenommen hat?", "●●○ E") + '<p class="pr-hilfe"><b>Hilfe:</b> Ich vermute, dass …, weil …</p><p class="pr-tipp" style="margin:22px 0 10px">Unsere Hypothesen: Ein Tipp zählt einen Strich dazu. Wir prüfen sie am Ende der Stunde.</p>' +
          '<div class="f1-strich ub-raster-2" data-zaehlen="zahl">' + "".join('<div><button type="button" class="ub-zahl"><span class="ub-anz"></span>%s</button><button type="button" class="ub-minus" aria-label="%s: eins zurück">−</button></div>' % (x, x) for x in ("aus der Erde", "aus dem Wasser", "aus der Luft", "etwas anderes")) + '</div>', "ge-dicht"),

    folie("Aufgaben 2 und 3", kopfzeile("Erarbeitung 1, M1 und M2", 10, "allein, dann zu zweit"), "Was braucht die Pflanze?", R.zwei(auftrag(2, "<b>Lies</b> M1. <b>Markiere</b> in jedem Absatz 1 bis 2 Schlüsselwörter.", "●○○ D–E") + auftrag(3, "<b>Beschrifte</b> die Pfeile in M2 mit diesen Wörtern: Licht, Wasser, Kohlenstoffdioxid, Sauerstoff, Traubenzucker.", "●●○ E") +
          '<p class="pr-hilfe"><b>Wortspeicher:</b> Fo-to-syn-the-se · Koh-len-stoff-di-oxid · Sau-er-stoff · Trau-ben-zu-cker · Was-ser · Licht</p><p class="pr-tipp">Du darfst dir M1 vorlesen lassen.</p>', R.weiss(M2, "M2 auf dem Arbeitsblatt"), "minmax(0,1fr) 620px"), "ge-dicht"),

    folie("Pfeile beschriften", kopfzeile("Sicherung", 3, "alle, eine Person am Board"), "Pfeile beschriften", '<div data-ablegen>' + auftrag(1, "<b>Beschrifte</b> die Pfeile. Die Klasse <b>prüft</b>.", "●●○ E") + R.zwei(R.ueber(M2, (("Licht", 32, 19.6, 15), ("Kohlenstoffdioxid", 18, 40.2, 31), ("Sauerstoff", 71, 40.5, 21), ("Traubenzucker", 56, 53, 24), ("Wasser", 52, 75.4, 17))),
          R.vorrat("Wasser", "Licht", "Sauerstoff", "Kohlenstoffdioxid", "Traubenzucker") + R.knoepfe(True), "800px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Aufgaben 4 und 5", kopfzeile("Erarbeitung 2, M1 und M3", 8, "zu zweit"), "Wo geschieht die Fotosynthese?", auftrag(4, "<b>Gib</b> die Wortgleichung der Fotosynthese <b>an</b>. Nutze M1 und M2.", "●●○ E") + auftrag(5, "<b>Beschreibe</b> mit M1 und M3, welche Aufgabe die Chloroplasten in der Blattzelle haben.", "●●○ E") + '<p class="pr-hilfe" style="margin-bottom:14px"><b>Hilfe:</b> Im Chloroplast wird …</p>' +
          '<div class="f1-chloro" data-chloro>' + R.zwei('<div class="ze-ueber">%s%s</div>' % (M3, "".join('<button type="button" class="f1-ort" data-n="%s" aria-label="Stelle in der Zelle" style="left:%s%%;top:%s%%"></button>' % (n, x, y) for n, x, y in (("Chloroplast", 12, 58.9), ("Chloroplast", 21, 78.6), ("Chloroplast", 30, 21.4), ("Chloroplast", 47, 26.8), ("Chloroplast", 53.5, 46.4), ("Chloroplast", 52, 71.4), ("Chloroplast", 12, 41), ("Zellkern", 15, 25), ("die Vakuole", 35, 53.5)))),
          '<p style="margin:0 0 6px;font-size:22px"><b>Tippe</b> auf alle Chloroplasten.</p><p style="margin:0;font-size:40px;font-weight:700"><span class="f1-anz">0</span> von 7</p><p class="ub-stand" role="status" style="margin:10px 0"></p><button type="button" class="knopf ub-neu">Neu</button>', "560px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Wortgleichung", kopfzeile("Sicherung", 3, "alle, eine Person am Board"), "Die Wortgleichung", '<div data-ablegen>' + auftrag(1, "<b>Ergänze</b> die Wortgleichung. Zwei Wörter passen nicht.", "●●○ E") + '<div style="height:10px"></div>' + R.gleichung(("{Kohlenstoffdioxid|Wasser}", "+", "{Wasser|Kohlenstoffdioxid}", "→", "{Traubenzucker|Sauerstoff}", "+", "{Sauerstoff|Traubenzucker}")) + R.gleichung(("mit", "{Lichtenergie}", "im", "{Chloroplast}")) + '<div style="height:10px"></div>' +
          R.vorrat("Traubenzucker", "Chloroplast", "Wasser", "Erde", "Lichtenergie", "Sauerstoff", "Wärme", "Kohlenstoffdioxid") + R.knoepfe(True) + '</div>', "ge-dicht"),

    folie("Zusatz", kopfzeile("Vertiefung", 0, "für Schnelle"), "Zusatz für Schnelle", R.zwei(auftrag("7a", "<b>Beurteile</b> van Helmonts Deutung: Die Weide habe ihre Masse nur aus dem Wasser aufgebaut.", "●●● F") + '<div style="height:16px"></div>' + auftrag("7b", "<b>Erläutere</b>, warum die Erde trotzdem 0,06 kg leichter wurde.", "●●● F"), R.weiss(VH, "Der Versuch von van Helmont (M0 auf dem Arbeitsblatt)"), "minmax(0,1fr) 640px"), "ge-dicht"),

    folie("Hypothesen prüfen", kopfzeile("Sicherung, Hypothesen prüfen", 8, "allein, dann alle"), "Woher stammt die Masse?", '<div class="f1-werte ub-raster-2"><p>Weide <b>+ 82 kg</b></p><p>Erde (trocken) <b>− 0,06 kg</b></p></div>' + R.zwei(auftrag(6, "<b>Erkläre</b> mit den Messwerten aus M0 und mit Zeilenangaben aus M1, woher die 82 kg der Weide stammen.", "●●○ E–F") + '<p class="pr-hilfe"><b>Hilfe:</b> Die Erde wurde nur 0,06 kg leichter. Deshalb … (Z. …) Die Weide baut ihre Masse aus … und … auf (Z. …).</p>', '<p class="pr-tipp" style="margin:0">Prüft danach: Liefert das Masse für die Weide?</p><div class="f1-baustoff">' + R.janein(("", "Liefert Masse?"), (("Erde", False), ("Wasser", True), ("Kohlenstoffdioxid aus der Luft", True), ("Licht", False)), "minmax(0,1fr) 170px") + '</div>', "minmax(0,1fr) 560px"), "ge-dicht"),

    R.merksatz(4, "allein, dann prüfen", "Pflanzen bauen ihre Masse selbst auf. Ihre Baustoffe sind {Kohlenstoffdioxid} aus der Luft und {Wasser}, nicht die {Erde}. Das geschieht bei der {Fotosynthese} im {Chloroplast}. Die Energie dafür liefert das {Licht}.", ("Licht", "Erde", "Chloroplast", "Kohlenstoffdioxid", "Fotosynthese", "Wasser"), titel_="Unser Merksatz", vorn=R.FRAGE, aufgabe="<b>Ergänze</b> den Merksatz. Schreibe ihn danach ins Heft.", niveau="●○○ D–E"),

    folie("Exit-Ticket", kopfzeile("Reflexion", 4, "allein, auf den Zettel"), "Exit-Ticket", R.zwei(R.FRAGE + auftrag("ET", "<b>Begründe</b>, warum Zwiebelzellen keine Fotosynthese betreiben können.", "●●○ E") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Zwiebelzellen haben keine … · Die Fotosynthese läuft nur im … ab · Deshalb …</p><p class="pr-tipp">Schreibe auf das Arbeitsblatt (letzte Seite) oder auf einen Zettel. Wir sammeln ein.</p>',
          R.frei(bild(R.GARDEN + "zwiebelhaut-rot.webp", 1680, 1175, "Zellen der Haut einer roten Zwiebel unter dem Mikroskop"), "Zwiebelzellen") + R.nachweis(R.ZWIEBEL), "minmax(0,1fr) 480px"), "ge-dicht"),

    R.ich_kann(2, ["Ich kann eine <b>Hypothese aufstellen</b>, woher die Masse einer Pflanze stammt.", "Ich kann die Wortgleichung der Fotosynthese <b>angeben</b>.", "Ich kann <b>erklären</b>, warum die Masse der Weide nicht aus der Erde stammt."]),
]
STIL += """
.f1-ort { position: absolute; width: 11%; height: 17%; margin: -5% 0 0 -5.5%; border: 0; border-radius: 50%; background: none; cursor: pointer; }
.f1-ort.an { box-shadow: 0 0 0 5px #1F6A19; }
.f1-ort.nein { box-shadow: 0 0 0 5px #B3382C; }
html.lp-lesen-schmal .pr-folie .f1-ort.f1-ort { height: 17% !important; min-height: 0; }
"""
SKRIPT = """<script>
(function () {
  var f = document.querySelector("[data-chloro]"), o = [].slice.call(f.querySelectorAll(".f1-ort")), z = f.querySelector(".f1-anz"), s = f.querySelector(".ub-stand");
  function sagt(t, k) { s.textContent = t; s.className = "ub-stand" + (k ? " " + k : ""); }
  o.forEach(function (b) {
    b.addEventListener("click", function () {
      if (b.getAttribute("data-n") !== "Chloroplast") { b.classList.add("nein"); sagt("Das ist " + b.getAttribute("data-n").replace("Zellkern", "der Zellkern") + ".", "falsch"); setTimeout(function () { b.classList.remove("nein"); }, 900); return; }
      b.classList.add("an"); var n = f.querySelectorAll(".f1-ort.an").length; z.textContent = n;
      if (n === 7) sagt("Alle gefunden. Dort läuft die Fotosynthese ab.", "richtig"); else sagt("");
    });
  });
  f.querySelector(".ub-neu").addEventListener("click", function () { o.forEach(function (b) { b.classList.remove("an"); }); z.textContent = "0"; sagt(""); });
})();
</script>
"""

R.zeige("fotosynthese-1", "Fotosynthese 1: Woraus eine Weide wächst (Bio 7)", "Präsentation Biologie Klasse 7: Der Versuch von van Helmont, die Wortgleichung der Fotosynthese und der Chloroplast.", FOLIEN, STIL, SKRIPT)
