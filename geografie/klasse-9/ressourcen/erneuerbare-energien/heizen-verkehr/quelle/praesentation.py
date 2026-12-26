#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 9, Ressourcen, Erneuerbare Energien Stunde 2 (Strom, Wärme, Verkehr). Schreibt ../index.html
Fotos: tools/geo-aeltere-bilder/fotos.py"""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, *[".."] * 6, "tools"))
from praes_garden import Bilder, auftrag, e, folie, fragenfeld, kopfzeile, seite, selbst, titel  # noqa: E402
from praes_uebung import DICHT, FRAGE, SATZ, aussagen, deck, folge, haken, karte, knoepfe, matrix, silben, ziel, zwei  # noqa: E402

F = Bilder("bilder", os.path.join(HIER, "bilder.json"))
STIL = "<style>\n" + DICHT + SATZ + """
.hv-saeulen { display: block; width: 100%; height: auto; }
.hv-saeulen text { font: 700 27px Andika, sans-serif; text-anchor: middle; fill: var(--color-tinte-kopf); }
.hv-saeulen .wert { font-size: 38px; }
.hv-frage { margin: 0 0 18px; font-size: 32px; line-height: 1.3; color: var(--color-tinte-kopf); }
.hv-bild img { display: block; width: 100%; height: auto; }
.hv-balken { margin: 0 0 14px; }
.hv-balken h3 { margin: 0 0 6px; font-size: 25px; }
.hv-balken h3 small { font: 400 19px Andika, sans-serif; color: var(--color-muted); }
.hv-teile { display: -webkit-flex; display: flex; height: 74px; }
.hv-teile > * { display: block; box-sizing: border-box; min-width: 0; height: 74px; margin: 0; padding: 4px 8px; overflow: hidden; border: 0; border-right: 3px solid var(--color-paper); border-radius: 0; font: 700 20px/1.2 Andika, sans-serif; text-align: center; color: #fff; }
.hv-teile button { cursor: pointer; }
.hv-teile > .hell { color: #1b241d; }
.hv-teile button.an { box-shadow: inset 0 0 0 6px #E0A21B; }
.hv-klein { margin: 5px 0 0; font-size: 18px; line-height: 1.35; text-align: right; }
.hv-klein i { display: inline-block; width: 16px; height: 16px; margin: 0 6px 0 16px; vertical-align: -2px; }
.hv-text .en-name { margin: 0; font-size: 26px; }
.hv-text .en-text { min-height: 34px; margin: 2px 0; font-size: 23px; }
.hv-text .en-zahl { margin: 4px 0 0; padding-top: 4px; }
.hv-drei { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 18px; margin: 18px 0 0; }
.hv-drei > div { padding: 14px 20px; background: var(--color-paper-2); font-size: 21px; line-height: 1.35; }
.hv-drei b.zahl { display: block; font: 700 46px/1.15 Andika, sans-serif; color: var(--color-accent); }
.hv-partner { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 26px; }
.hv-partner > div { display: grid; grid-template-columns: 200px minmax(0, 1fr); grid-gap: 18px; }
.hv-partner img { display: block; width: 100%; }
.hv-partner h3 { margin: 0 0 2px; font-size: 26px; }
.hv-partner .pr-auftrag { margin: 0; padding: 4px 0; }
.hv-kette { display: grid; grid-template-columns: minmax(0, 1fr) 40px minmax(0, 1fr) 40px minmax(0, 1fr); -webkit-align-items: center; align-items: center; margin: 18px 0; }
.hv-kette > div { padding: 18px 20px; min-height: 96px; background: var(--color-paper-2); font-size: 22px; line-height: 1.35; }
.hv-kette b { display: block; font-size: 27px; }
.hv-kette i { font-style: normal; font-size: 40px; text-align: center; }
.hv-schaetzen { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 30px; }
.hv-schaetzen img { display: block; width: 100%; height: 188px; object-fit: cover; }
.hv-schaetzen .frage { margin: 10px 0 6px; font-size: 23px; line-height: 1.35; min-height: 62px; }
.hv-schaetzen output { display: block; font: 700 46px/1.2 Andika, sans-serif; }
.hv-schaetzen .wahr { min-height: 58px; margin: 6px 0 0; font-size: 22px; line-height: 1.3; }
.hv-schaetzen .wahr b { color: var(--color-accent); }
.hv-ketten { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 30px; }
.hv-ketten h3 { margin: 0 0 8px; font-size: 27px; }
.hv-merk { display: grid; grid-template-columns: repeat(3, 1fr); grid-gap: 22px; }
.hv-merk h3 { margin: 0 0 6px; font-size: 27px; }
.hv-merk .ub-deck { display: block; width: 100%; min-height: 70px; padding: 4px 12px; border: 2px dashed var(--color-rule-2); text-align: left; font-size: 21px; line-height: 1.3; }
.hv-merk .ub-deck.gross { min-height: 58px; font-size: 32px; font-weight: 700; }
.pr-folie .hv-merk p.pfeil { display: block; width: 100%; max-width: none; margin: 0; font-size: 22px; line-height: 1; text-align: center; }
.hv-reihe { display: grid; grid-template-columns: 300px minmax(0, 1fr); -webkit-align-items: center; align-items: center; }
.hv-reihe .ub-knoepfe { margin: 0; }
.hv-mass { width: 100%; }
.hv-mass td:first-child { width: 520px; }
.hv-mass td img { display: block; width: 150px; height: 84px; object-fit: cover; }
.hv-mass td .mit { display: grid; grid-template-columns: 150px minmax(0, 1fr); grid-gap: 18px; -webkit-align-items: center; align-items: center; font-weight: 700; }
html.lp-lesen-schmal .pr-folie .hv-drei, html.lp-lesen-schmal .pr-folie .hv-partner, html.lp-lesen-schmal .pr-folie .hv-kette, html.lp-lesen-schmal .pr-folie .hv-schaetzen, html.lp-lesen-schmal .pr-folie .hv-ketten, html.lp-lesen-schmal .pr-folie .hv-merk { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .hv-kette i { -webkit-transform: rotate(90deg); transform: rotate(90deg); }
html.lp-lesen-schmal .pr-folie .hv-teile > * { padding: 4px 2px; font-size: 13px !important; }
html.lp-lesen-schmal .pr-folie .hv-mass td:first-child { width: auto; }
html.lp-lesen-schmal .pr-folie .hv-mass td .mit { grid-template-columns: 1fr !important; font-size: 15px; }
html.lp-lesen-schmal .pr-folie .hv-mass td img { width: 100%; height: 60px; }
</style>
"""
GRUEN, BRAUN, BLAU, GRAU, GELB = "#2F6B2A", "#6E4A2F", "#1F5673", "#5A625C", "#E9C46A"


def foto(name, alt, hoch=None, lage="50% 50%"):
    b = F.img(name, alt)
    return b.replace("<img", '<img style="height:%dpx;object-fit:cover;object-position:%s"' % (hoch, lage), 1) if hoch else b


def nachweis(*namen, dazu=""):
    return '<p class="pr-nachweis ge-fest">%s</p>' % " · ".join(list(dict.fromkeys(F.nachweis(n) for n in namen)) + ([dazu] if dazu else []))


def saeulen(werte=True):
    """Drei Säulen im echten Verhältnis. Ohne Werte: nur die Säulen als Impuls."""
    s = '<path d="M20 372H620" style="stroke:var(--color-tinte-ink);stroke-width:3"/>'
    for i, (name, w) in enumerate((("Strom", 55.1), ("Wärme", 19.0), ("Verkehr", 8.0))):
        h, x = w * 5.6, 50 + i * 200
        s += '<rect x="%d" y="%.1f" width="140" height="%.1f" style="fill:%s"/>' % (x, 371 - h, h, "#E0A21B")
        if werte:
            s += '<text class="wert" x="%d" y="%.1f">%s %%</text><text x="%d" y="408">%s</text>' % (x + 70, 357 - h, ("%.1f" % w).replace(".", ","), x + 70, name)
    return '<svg class="hv-saeulen" viewBox="0 0 640 420" role="img" aria-label="%s">%s</svg>' % ("Säulendiagramm: Strom 55,1 Prozent, Wärme 19,0 Prozent, Verkehr 8,0 Prozent" if werte else "Säulendiagramm mit drei Säulen, noch ohne Beschriftung", s)


def balken(name, klein, teile, legende=""):
    """teile: (Name, Anteil, Farbe, Text im Balken, Erklärung beim Antippen). Schmale Teile stehen in der Legende."""
    k = "".join('<button type="button" data-n="%s" data-t="%s" aria-label="%s" class="%s" style="width:%.1f%%;background:%s">%s</button>' % (e(n), e(t), e(n), "hell" if f == GELB else "", w, f, innen) for n, w, f, innen, t in teile)
    return '<div class="hv-balken"><h3>%s <small>%s</small></h3><div class="hv-teile" role="group" aria-label="%s">%s</div>%s</div>' % (name, klein, name, k, '<p class="hv-klein">%s</p>' % legende if legende else "")


def balkenfolie(minuten, ueber, liste, quelle):
    return folie(ueber, kopfzeile("Erarbeitung", minuten, "alle"), ueber, '<div data-entdecker><div class="en-bild" data-welt="1">%s</div><div class="hv-text"><p class="en-name" aria-live="polite">Tippe auf einen Teil der Balken.</p><p class="en-text"></p><p class="en-zahl"></p></div></div><p class="pr-nachweis ge-fest">%s</p>' % ("".join(liste), quelle), "ge-dicht")


leg = lambda f, t: '<i style="background:%s"></i>%s' % (f, t)
HEIZEN = [
    balken("Bestand", "43,8 Mio. Wohnungen", (("Gas und Heizöl", 73.3, BRAUN, "Gas und Heizöl<br>73,3 %", "73,3 % von 43,8 Mio. Wohnungen sind etwa 32 Mio. Wohnungen."), ("Fernwärme", 15.4, BLAU, "Fernwärme<br>15,5 %", "15,5 % sind etwa 6,8 Mio. Wohnungen."),
                                                  ("Wärmepumpe, Solar-, Erdwärme", 4.5, GRUEN, "", "4,5 % sind etwa 2 Mio. Wohnungen."), ("Holz, Strom, Sonstiges", 6.8, GELB, "", "6,8 % sind etwa 3 Mio. Wohnungen.")),
           leg(GRUEN, "Wärmepumpe, Solar-, Erdwärme 4,5 %") + leg(GELB, "Holz, Strom, Sonstiges 6,8 %")),
    balken("Neubau 2025", "172 600 neue Wohnungen", (("Wärmepumpe oder Fernwärme", 77.4, GRUEN, "Wärmepumpe oder Fernwärme<br>77,4 %", "77,4 % von 172 600 neuen Wohnungen sind etwa 133 600 Wohnungen."), ("Gas u. a.", 22.6, BRAUN, "Gas u. a.<br>22,6 %", "22,6 % sind etwa 39 000 Wohnungen."))),
    balken("Berlin 2022", "1,67 Mio. Mieterhaushalte, 304 000 Eigentümerhaushalte", (("Fernwärme", 43, BLAU, "Fernwärme<br>43 %", "43 % der Berliner Haushalte heizen mit Fernwärme."), ("Gas", 46, BRAUN, "Gas<br>rund 46 %", "Rund 46 % der Berliner Haushalte heizen mit Gas."),
                                                                               ("Andere", 11, GELB, "andere<br>11 %", "11 % der Berliner Haushalte heizen anders.")))]
FAHREN = [
    balken("Bestand", "49,5 Mio. Autos (1.1.2026)", (("Benzin", 59.3, BRAUN, "Benzin<br>59,3 %", "59,3 % von 49,5 Mio. Autos sind etwa 29,4 Mio. Autos."), ("Diesel", 27, GRAU, "Diesel<br>27,0 %", "27,0 % sind etwa 13,4 Mio. Autos."), ("Hybrid (auch Plug-in)", 8.8, GELB, "", "8,8 % sind etwa 4,4 Mio. Autos."),
                                                     ("Elektro", 4.1, GRUEN, "", "4,1 % sind etwa 2 Mio. Autos."), ("Rest", .8, BLAU, "", "0,8 % sind etwa 0,4 Mio. Autos.")), leg(GELB, "Hybrid (auch Plug-in) 8,8 %") + leg(GRUEN, "Elektro 4,1 %") + leg(BLAU, "Rest 0,8 %")),
    balken("Neue Autos 2025", "alle Neuzulassungen", (("Elektro", 19.1, GRUEN, "Elektro<br>19,1 %", "19,1 % aller neuen Autos 2025 sind Elektroautos."), ("Alle anderen Antriebe", 80.9, BRAUN, "alle anderen Antriebe<br>80,9 %", "80,9 % aller neuen Autos 2025 haben einen anderen Antrieb.")))]

ENERGIE = (("Verkehr", 30.5, BRAUN, "30,5 %"), ("Haushalte", 27.9, BLAU, "27,9 %"), ("Industrie", 26.9, GRAU, "26,9 %"), ("Gewerbe u. a.", 14.7, GELB, "14,7 %"))


def partner(bild, alt, name, zeilen, lage):
    return '<div>%s<div><h3>%s</h3><p style="margin:0 0 2px;font-size:20px">M3 bis M7 auf Seite 2 und 3.</p>%s</div></div>' % (foto(bild, alt, 250, lage), name, "".join(auftrag(i + 3, t, n) for i, (t, n) in enumerate(zeilen)))


def schaetzen(bild, alt, frage, wert, lage):
    return ('<div data-anteil="%s">%s<p class="frage">%s</p><output>50 %%</output><input class="ub-regler" type="range" min="0" max="100" value="50" aria-label="Schätzung in Prozent"><p class="wahr" role="status"></p></div>' % (wert, foto(bild, alt, 188, lage), frage))


def merk(kopf, a, b, c):
    return '<div><h3>%s</h3>%s<p class="pfeil">↓</p>%s<p class="pfeil">↓</p>%s</div>' % (kopf, deck(a), deck(b), deck(c).replace("ub-deck", "ub-deck gross", 1))


SKRIPT = """<script>
document.addEventListener("DOMContentLoaded", function () {
  "use strict";
  var felder = [].slice.call(document.querySelectorAll("[data-anteil]"));
  function komma(n) { return String(Math.round(n * 10) / 10).replace(".", ","); }
  felder.forEach(function (f) { var r = f.querySelector("input"), o = f.querySelector("output"); r.addEventListener("input", function () { o.textContent = r.value + " %"; f.querySelector(".wahr").innerHTML = ""; }); });
  document.getElementById("hv-loesen").addEventListener("click", function () {
    felder.forEach(function (f) { var w = +f.getAttribute("data-anteil"), d = +f.querySelector("input").value - w; f.querySelector(".wahr").innerHTML = "Es sind <b>" + komma(w) + " %</b>. Deine Schätzung liegt " + komma(Math.abs(d)) + " Prozentpunkte " + (d > 0 ? "darüber." : "darunter."); });
  });
});
</script>
"""

FOLIEN = [
    titel("Geografie, Klasse 9, Ressourcen", "Erneuerbare Energien", "Stunde 2", F.figur("altbau", "Straße in Berlin-Kreuzberg mit alten Wohnhäusern und vielen Autos", "Berlin-Kreuzberg.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein"), "Erinnerst du dich?",
          auftrag(1, "<b>Erkläre</b> in einem Satz: Warum brauchen Wind und Sonne Speicher?", "●●○ F") + auftrag(2, "<b>Entscheide</b> und <b>begründe</b>:", "●●○ F–G") +
          aussagen((("Erneuerbare Energien decken mehr als die Hälfte unserer gesamten Energie.", False, "Nur beim Strom sind es mehr als die Hälfte. Bei der gesamten Energie ist der Anteil deutlich kleiner."),), False) +
          '<p class="pr-tipp">Du darfst dir die Aufgaben vorlesen lassen. Arbeite leise und allein.</p>'),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Drei Säulen. Was zeigen sie?",
          zwei('<p class="hv-frage">Was fällt euch auf?</p><p class="hv-frage">Was könnten die Säulen sein?</p>', saeulen(False), "400px minmax(0,1fr)"), "pr-dunkel ge-dicht"),

    folie("Auflösung", kopfzeile("Impuls", 3, "alle"), "Erneuerbare Energien 2025",
          zwei('<p style="margin:0 0 20px;font-size:23px;line-height:1.4">Anteil am Energieverbrauch des jeweiligen Bereichs in Deutschland.</p><p class="hv-frage">Was überrascht euch?</p><p class="hv-frage">Was wollt ihr herausfinden?</p>'
               '<p class="pr-nachweis ge-fest">Quelle: Umweltbundesamt (AGEE-Stat), 2025. Strom: Anteil am Stromverbrauch. Wärme (Heizen und Industrie) und Verkehr: Anteil am Endenergieverbrauch des Bereichs.</p>', saeulen(), "400px minmax(0,1fr)"), "pr-dunkel ge-dicht"),

    fragenfeld(4, ["Wie kommt es, dass Heizen …?", "Warum ist der Verkehr …?", "Wieso ist die Industrie …?"]).replace('<div class="pr-fragenfeld"', auftrag(1, "<b>Sortiert</b> eure Fragen von letzter Stunde. <b>Formuliert</b> dann gemeinsam eine Frage, die zu allen passt.", "●●○ F") + '<div class="pr-fragenfeld"'),

    folie("Energie", kopfzeile("Erarbeitung", 5, "alle, dann allein"), "Wofür brauchen wir Energie?",
          '<div class="hv-balken"><h3>Endenergie 2024 <small>8 141 Petajoule</small></h3><div class="hv-teile">' + "".join('<span class="%s" style="width:%.1f%%;background:%s">%s<br>%s</span>' % ("hell" if f == GELB else "", w, f, n, z) for n, w, f, z in ENERGIE) + '</div></div>'
          '<div class="hv-drei"><div><b class="zahl">56 %</b>der Energie ist Wärme: Heizen, Warmwasser, Hitze in Fabriken.</div><div><b class="zahl">88,9 %</b>der Energie in Haushalten ist Wärme. Im Verkehr sind es 98,4&nbsp;% Bewegung.</div><div><b class="zahl">Strom: ? %</b><b>Berechne</b> (Aufgabe 2): 466 Mrd. kWh von rund 2 260 Mrd. kWh. <span class="pr-niveau">●●○ F</span></div></div>'
          '<p class="pr-nachweis ge-fest" style="margin-top:14px">Quellen: AG Energiebilanzen (2026), BDEW Statusreport Wärme (2026). Die Anteile sind gerundet.</p>'),

    folie("Partnerarbeit", kopfzeile("Erarbeitung", 27, "zu zweit"), "Partnerarbeit", '<div class="hv-partner">' +
          partner("waermepumpe", "Anlage einer Wärmepumpe im Haus mit Rohren und rotem Druckbehälter", "Partner A: Heizen", (("<b>Markiere</b> Schlüsselwörter.", "●○○ E"), ("<b>Beschreibe</b> mit M4 und M5.", "●●○ E–F"), ("<b>Berechne</b> die Jahre.", "●○○ E"), ("<b>Erkläre</b> mit M5 bis M7.", "●●○ F")), "50% 40%") +
          partner("stau", "Viele Autos im Stau auf einer Autobahn", "Partner B: Verkehr", (("<b>Markiere</b> Schlüsselwörter.", "●○○ E"), ("<b>Beschreibe</b> mit M4 und M7.", "●●○ E–F"), ("<b>Berechne</b> die Jahre.", "●○○ E"), ("<b>Erkläre</b> mit M5 bis M7.", "●●○ F")), "50% 60%") + '</div>'
          '<p class="pr-hilfe" style="margin-top:10px"><b>Wortspeicher:</b> Be-stand · Neu-bau · Wär-me-pum-pe · Fern-wär-me · Ver-mie-ter · Neu-zu-las-sung</p><p class="pr-tipp" style="margin-top:4px">Mit der Sitznachbarin oder dem Sitznachbarn. Vorlesen lassen und Taschenrechner sind erlaubt.</p>' + nachweis("waermepumpe", "stau"), "ge-dicht"),

    folie("Austausch", kopfzeile("Erarbeitung", 6, "zu zweit"), "Erklärt euch gegenseitig",
          auftrag(1, "<b>Erkläre</b> deiner Partnerin oder deinem Partner in drei Sätzen, was in deiner Kette steht.", "●●○ F") +
          '<div class="hv-kette"><div><b>Neues</b>Was ist bei Neubauten oder neuen Autos anders?</div><i>→</i><div><b>Bestand</b>Wie viel ist schon da?</div><i>→</i><div><b>Folge</b>Was heißt das für ganz Deutschland?</div></div>' +
          auftrag(2, "<b>Vergleiche</b> danach beide Bereiche. Fülle die Tabelle in Aufgabe 7 aus (Seite 4).", "●●○ F") + '<p class="pr-hilfe"><b>Satzstarter:</b> Im Neubau … · Aber im Bestand … · Darum …</p>'),

    folie("Schätzen", kopfzeile("Erarbeitung", 2, "allein"), "Schätze, bevor du nachsiehst",
          auftrag(1, "<b>Schätze</b> beide Anteile mit dem Regler. Tippe dann auf „Auflösen“.", "●○○ E") + '<div class="hv-schaetzen">' +
          schaetzen("altbau", "Alte Wohnhäuser in Berlin-Kreuzberg", "Wie viel Prozent der Wohnungen in Deutschland heizen mit Wärmepumpe, Solar- oder Erdwärme?", "4.5", "50% 45%") +
          schaetzen("laden", "Ein Elektroauto lädt an einer Ladesäule in Berlin", "Wie viel Prozent der Autos in Deutschland fahren elektrisch?", "4.1", "50% 40%") +
          '</div><div class="ub-knoepfe"><button type="button" class="knopf voll" id="hv-loesen">Auflösen</button></div>' + nachweis("altbau", "laden"), "ge-dicht"),

    balkenfolie(2, "So heizt Deutschland", HEIZEN, "Quellen: BDEW (2025), Amt für Statistik Berlin-Brandenburg (2022). Verschiedene Jahre, Summen gerundet."),
    balkenfolie(2, "So fährt Deutschland", FAHREN, "Quelle: Kraftfahrt-Bundesamt (KBA), Bestand 1. Januar 2026 und Neuzulassungen 2025. Ein Auto im Bestand ist im Durchschnitt 10,9 Jahre alt."),

    folie("Beurteilen", kopfzeile("Erarbeitung", 12, "zu zweit"), "Vergleichen und beurteilen",
          '<p class="pr-tipp" style="margin:0 0 6px">Seite 4 des Arbeitsblatts. Arbeitet weiter mit eurer Partnerin oder eurem Partner. Tippt an, was fertig ist.</p>' +
          haken(("<b>7 · Vergleiche</b> Heizen und Verkehr. Fülle die Tabelle aus. <span class=\"pr-niveau\">●●○ F</span>", "<b>8 · Beurteile</b>: Was bremst am stärksten? Nenne eine Zahl aus euren Materialien. <span class=\"pr-niveau\">●●● G</span>")) +
          '<h3 style="margin:24px 0 4px;font-size:26px">Für schnelle Paare</h3>' +
          haken(("<b>9 · Entwickle</b> einen Vorschlag, wie der Bestand schneller erneuerbar werden könnte. <span class=\"pr-niveau\">●●● G–H</span>", "<b>10 · Prüfe</b> die Aussage „Es gibt viel zu wenige Ladesäulen.“ <span class=\"pr-niveau\">●●● G</span>")) +
          '<p class="pr-tipp">Vorlesen lassen ist erlaubt. Taschenrechner ist erlaubt.</p>', "ge-dicht"),

    folie("Kette", kopfzeile("Sicherung", 3, "zu zweit"), "Baue die Kette",
          auftrag(1, "<b>Ordne</b> die Aussagen: erst Neues, dann Bestand, dann Folge. Tippe sie in der richtigen Reihenfolge an.", "●●○ E–F") + '<div class="hv-ketten"><div><h3>Heizen</h3>' +
          folge(((2, "43,8 Millionen Wohnungen sind schon da"), (3, "Der Anteil wächst nur langsam"), (1, "Nur 172 600 neue Wohnungen im Jahr")), loesen=True) + '</div><div><h3>Verkehr</h3>' +
          folge(((3, "Der Anteil wächst nur langsam"), (1, "19,1 % der neuen Autos sind elektrisch"), (2, "Autos fahren im Schnitt 10,9 Jahre")), loesen=True) + '</div></div>', "ge-dicht"),

    folie("Sicherung", kopfzeile("Sicherung", 8, "alle, dann allein"), "Das nehmen wir mit",
          FRAGE + '<div data-aufdeck><div class="hv-merk">' + merk("Strom", "Neue Wind- und Solaranlagen kommen laufend dazu.", "Der Anteil wächst fast jedes Jahr.", "55,1 %") +
          merk("Heizen", "Nur wenige neue Wohnungen im Jahr (172 600).", "43,8 Millionen Wohnungen sind schon da.", "19,0 %") + merk("Verkehr", "19,1 % der neuen Autos sind elektrisch.", "Autos fahren im Schnitt 10,9 Jahre.", "8,0 %") + '</div></div>'
          '<div data-ablegen style="margin-top:14px"><p class="mi-satz" style="margin:0;font-size:23px"><b>Ergänze</b>: Neues wird schnell erneuerbar. Der %s ändert sich nur %s. <span class="pr-niveau">●●○ F</span></p>' % (ziel("Bestand", "Lücke 1", "min-width:140px"), ziel("langsam", "Lücke 2", "min-width:140px")) +
          '<div class="hv-reihe"><div class="ub-vorrat" style="margin:0">' + karte("langsam") + karte("Bestand") + '</div>' + knoepfe(True) + '</div></div>', "ge-dicht"),

    folie("Transfer", kopfzeile("Transfer", 0, "wenn Zeit bleibt"), "Was bringt die Energiewende schneller voran?",
          auftrag(1, "<b>Beurteile</b>, welche Maßnahme am schnellsten wirkt. Nutze zwei Kriterien und kreuze an, was für die Maßnahme spricht.", "●●● G") +
          matrix(("Maßnahme", "Tempo", "Kosten", "Gerechtig\u00adkeit", "Summe"), ['<span class="mit">%s<span>%s</span></span>' % (foto(b, a), t) for b, a, t in (
              ("waermepumpe", "Anlage einer Wärmepumpe", "Alte Heizungen früher austauschen"), ("laden", "Elektroauto an der Ladesäule", "Mehr Ladestationen bauen"), ("tram", "Straßenbahn in Berlin", "Mehr Busse und Bahnen"))]).replace('class="ub-matrix"', 'class="ub-matrix hv-mass"') + nachweis("waermepumpe", "laden", "tram"), "ge-dicht"),

    folie("Selbsteinschätzung", kopfzeile("Reflexion", 2, "allein"), "Wie sicher bist du?", '<p class="pr-tipp">Tippe bei jeder Aussage an, wie sicher du bist. Das ist nur für dich.</p>' + selbst((
        "Ich kann <b>beschreiben</b>, wie Deutschland heizt und fährt.", "Ich kann <b>erklären</b>, warum Heizen und Verkehr langsamer vorankommen als Strom.", "Ich kann eine Maßnahme anhand von zwei Kriterien <b>beurteilen</b>."))),

    folie("Exit-Ticket", kopfzeile("Reflexion", 5, "allein"), "Exit-Ticket",
          auftrag(1, "<b>Erkläre</b> in einem Satz, warum Heizen und Verkehr langsamer vorankommen als Strom.", "●●○ F") + '<p style="margin:0 0 20px;font-size:25px">Dein Zettel ist deine Eintrittskarte für die nächste Stunde.</p>'
          '<p class="pr-hilfe" style="font-size:26px"><b>Nächste Stunde:</b> Was passiert, wenn Wind und Sonne fehlen?</p>'),
]

seite("geografie/klasse-9/ressourcen/erneuerbare-energien/heizen-verkehr", "Strom, Wärme, Verkehr: Erneuerbare Energien, Stunde 2 (Geo 9)", "Präsentation Geografie Klasse 9: Warum Heizen und Verkehr langsamer erneuerbar werden als Strom. Bestand und Neubau vergleichen, Maßnahmen beurteilen.",
      [silben(f) for f in FOLIEN], "praes-g9-heizen-verkehr", fach="geo", stil=STIL, skript=SKRIPT, ueben=True, direkt=True, zurueck="../", zurueck_text="Zur Stundenseite")
