#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 10, Genetik, Hundezuchtverein Teil 2 (Logbuch, Münzwurf, Mendel). Schreibt ../index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, fragenfeld, qr, titel, folie  # noqa: E402

STIL = """
.t2-hilfen { display: grid; grid-template-columns: 1fr 1fr 1fr; grid-gap: 20px; margin: 12px 0 6px; }
.t2-hilfen .pr-loesung { margin-top: 0 !important; }
.t2-fotos { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 20px; margin: 0 0 14px; }
.t2-fotos figure { margin: 0; }
.t2-fotos img { display: block; width: 100%; height: auto; }
.t2-fotos figcaption { visibility: hidden; margin-top: 8px; font-size: 24px; line-height: 1.3; }
.t2-fotos.an figcaption { visibility: visible; }
.t2-still { display: inline-block; min-width: 90px; font-size: 40px; font-weight: 700; line-height: 1; text-align: center; vertical-align: middle; }
.t2-zwei { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 24px; margin: 6px 0 12px; }
.t2-zwei h3 { margin: 0 0 8px; font-size: 24px; }
.t2-zwei .ub-schreib { margin-bottom: 8px; }
.t2-name { margin: 0 0 4px; font-size: 18px; color: var(--color-muted); }
/* Münzen: Kopf = K, Zahl = l */
.t2-muenzen { display: -webkit-flex; display: flex; -webkit-justify-content: center; justify-content: center; margin: 12px 0 14px; }
.t2-muenze { width: 138px; height: 138px; margin: 0 16px; }
.t2-muenze svg { display: block; width: 100%; height: 100%; }
.t2-muenze.wirf { -webkit-animation: t2-wurf .6s ease; animation: t2-wurf .6s ease; }
@-webkit-keyframes t2-wurf { 0% { -webkit-transform: none; } 50% { -webkit-transform: translateY(-40px) scaleX(.05); } 100% { -webkit-transform: none; } }
@keyframes t2-wurf { 0% { transform: none; } 25% { transform: translateY(-30px) scaleX(.05); } 50% { transform: translateY(-44px) scaleX(1); } 75% { transform: translateY(-24px) scaleX(.05); } 100% { transform: none; } }
.t2-aus { display: grid; grid-template-columns: repeat(4, 1fr); grid-gap: 14px; margin: 12px 0 8px; }
.t2-aus > div { display: grid; grid-template-columns: 74px minmax(0, 1fr); grid-gap: 12px; -webkit-align-items: center; align-items: center; padding: 8px; border: 3px solid transparent; background: var(--color-paper-2); font-size: 19px; line-height: 1.25; }
.t2-aus > div.an { border-color: var(--color-accent); background: var(--color-paper-3); }
.t2-aus img { display: block; width: 74px; height: 74px; }
.t2-aus b { display: block; font-size: 28px; }
.t2-tun { display: -webkit-flex; display: flex; -webkit-flex-wrap: wrap; flex-wrap: wrap; -webkit-align-items: center; align-items: center; margin: 0 0 12px; font-size: 20px; }
.t2-tun > * { margin: 0 14px 6px 0 !important; }
.t2-tun input[type="number"] { width: 84px; min-height: 48px; padding: 0 8px; border: 2px solid var(--color-ink); border-radius: 0; background: var(--color-druck-papier); font: inherit; font-size: 24px; text-align: center; color: var(--color-ink); }
.t2-tun button:disabled { opacity: .4; cursor: default; }
.t2-welpen { display: grid; grid-template-columns: repeat(10, minmax(0, 1fr)); grid-gap: 6px; margin: 0; padding: 0; list-style: none; }
.t2-welpen li { height: 110px; box-sizing: border-box; border: 2px dashed var(--color-rule-2); font-size: 16px; line-height: 1.25; text-align: center; color: var(--color-muted); }
.t2-welpen li.voll { border: 0; color: var(--color-ink); }
.t2-welpen li.lang { background: var(--color-ink); color: var(--color-paper); }
.t2-welpen li b { display: block; font-size: 18px; }
.t2-welpen img { display: block; width: 66px; height: 66px; margin: 0 auto; }
.t2-welpen .leer { display: block; margin-top: 40px; }
.t2-liste { width: 100%; border-collapse: collapse; font-size: 19px; line-height: 1.3; }
.t2-liste th, .t2-liste td { height: 44px; padding: 2px 8px; border-bottom: 1px solid var(--color-rule-2); text-align: left; }
.t2-liste td:nth-child(2) { letter-spacing: 1px; font-weight: 700; }
.t2-liste td:last-child, .t2-liste th:last-child { text-align: right; }
.t2-qr { position: absolute; left: 50%; top: 90px; width: 620px; margin-left: -310px; padding: 26px 30px; box-sizing: border-box; border: 3px solid var(--color-ink); background: var(--color-paper); z-index: 5; }
.t2-qr[hidden] { display: none; }
.t2-paare { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 6px 18px; }
.t2-paare label { display: grid; grid-template-columns: minmax(0, 1fr) 72px; -webkit-align-items: center; align-items: center; font-size: 19px; }
.t2-paare input { width: 72px; min-height: 42px; box-sizing: border-box; padding: 0 6px; border: 2px solid var(--color-ink); border-radius: 0; background: var(--color-druck-papier); font: inherit; font-size: 20px; text-align: center; color: var(--color-ink); }
.t2-bild { display: block; width: 100%; height: auto; font-family: Andika, sans-serif; }
.t2-werte { display: grid; grid-template-columns: 1fr 1fr 1fr; grid-gap: 14px; margin: 8px 0 0; }
.t2-werte p { margin: 0; padding: 8px 14px; background: var(--color-paper-2); font-size: 18px; line-height: 1.3; }
.t2-werte b { display: block; font-size: 34px; line-height: 1.15; }
.t2-balken { display: grid; grid-template-columns: 74.74fr 25.26fr; margin: 12px 0 6px; font-size: 24px; font-weight: 700; text-align: center; }
.t2-balken span { padding: 12px 4px; }
.t2-balken span:first-child { background: #3F7A2C; color: #fff; }
.t2-balken span:last-child { background: #E2C25A; color: #16181A; }
.t2-gross { margin: 0; font-size: 58px; font-weight: 700; line-height: 1.1; }
.t2-folge { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 20px; margin: 0 0 16px; }
.t2-folge button { min-height: 104px; padding: 10px 20px; border: 3px solid var(--color-ink); border-radius: 0; background: var(--color-paper); font: inherit; font-size: 24px; line-height: 1.3; text-align: left; color: var(--color-ink); cursor: pointer; }
.t2-folge button b { display: block; font-size: 30px; }
.t2-folge button[aria-pressed="true"] { background: var(--color-ink); color: var(--color-paper); }
.pr-folie .pr-loesung.ub-kurz p { max-width: none; }
html.lp-lesen-schmal .pr-folie .t2-hilfen, html.lp-lesen-schmal .pr-folie .t2-fotos, html.lp-lesen-schmal .pr-folie .t2-zwei, html.lp-lesen-schmal .pr-folie .t2-folge { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .t2-aus { grid-template-columns: 1fr 1fr !important; }
html.lp-lesen-schmal .pr-folie .t2-aus > div { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .t2-welpen { grid-template-columns: repeat(5, minmax(0, 1fr)) !important; }
html.lp-lesen-schmal .pr-folie .t2-welpen img { width: 56px; height: 56px; }
html.lp-lesen-schmal .pr-folie .t2-muenze { width: 104px; height: 104px; }
html.lp-lesen-schmal .pr-folie .t2-qr { position: static; width: auto; margin: 0; }
html.lp-lesen-schmal .pr-folie .t2-werte { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .t2-paare { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .t2-gross { font-size: 40px; }
@media (prefers-reduced-motion: reduce) { .t2-muenze.wirf { -webkit-animation: none !important; animation: none !important; } }
"""
F = R.FOTOS


def hilfen(a, b, c, d=""):
    return '<div class="t2-hilfen" data-einzeln>' + R.kurz(a, "Hilfe 1: Wohin schauen") + R.kurz(b, "Hilfe 2: Vorgehen") + R.kurz(c, "Hilfe 3: Teilergebnis") + '</div>' + d


def achse(b, h, links, oben, unten, werte, text):
    """Linien und Zahlen der y-Achse. werte: (Wert, Anteil 0 bis 1)"""
    hoch = h - oben - unten
    return "".join('<path d="M%d %.1fH%d" style="stroke:#C9C8B8;stroke-width:1.5"/><text x="%d" y="%.1f" style="font-size:17px;text-anchor:end;fill:#16181A">%s</text>' % (links, oben + hoch * (1 - a), b - 10, links - 8, oben + hoch * (1 - a) + 6, text(w)) for w, a in werte)


SAEULEN = ('<svg class="t2-bild" viewBox="0 0 700 300" role="img" aria-label="Säulendiagramm: Welpen mit langem Fell je Paar">' + achse(700, 300, 40, 24, 34, [(w, w / 12) for w in range(0, 13, 2)], str) +
           "".join('<g><rect x="%d" y="266" width="32" height="0" style="fill:#1D5C2E"/><text x="%d" y="288" style="font-size:16px;text-anchor:middle;fill:#4C524D">%d</text><text class="w" x="%d" y="0" style="font-size:17px;font-weight:700;text-anchor:middle;fill:#16181A"></text></g>' % (50 + i * 46, 66 + i * 46, i + 1, 66 + i * 46) for i in range(14)) +
           '<path d="M40 165.2H690" style="stroke:#C4561A;stroke-width:4;stroke-dasharray:12 8"/><text x="688" y="18" style="font-size:17px;font-weight:700;text-anchor:end;fill:#A84310">gestrichelt: Erwartung 5</text></svg>')
VERLAUF = ('<svg class="t2-bild" viewBox="0 0 1130 330" role="img" aria-label="Liniendiagramm: Anteil der langhaarigen Welpen bei wachsender Zahl von Welpen">' + achse(1130, 330, 66, 14, 34, [(w, w / 50) for w in (0, 10, 20, 25, 30, 40, 50)], lambda w: "%d %%" % w) +
           '<path d="M66 155H1120" style="stroke:#C4561A;stroke-width:4;stroke-dasharray:14 9"/><path id="t2-linie" style="fill:none;stroke:#1D5C2E;stroke-width:4;stroke-linejoin:round"/><text x="66" y="322" style="font-size:17px;fill:#16181A">1</text><text id="t2-ende" x="1120" y="322" style="font-size:17px;text-anchor:end;fill:#16181A"></text></svg>')

SKRIPT = """<script>
document.addEventListener("DOMContentLoaded", function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  function alle(s) { return [].slice.call(document.querySelectorAll(s)); }
  function wort(x) { return x.toString().replace(".", ","); }
  function eins(x) { return wort(Math.round(x * 10) / 10); }
  var FOTO = "../../bilder/kopf-", i;
  /* Impuls: 20 Sekunden Stille, Bildunterschriften */
  var uhr = null, fotos = document.querySelector(".t2-fotos");
  $("t2-stille").addEventListener("click", function () { if (uhr) return; var s = 20; $("t2-sek").textContent = s; uhr = setInterval(function () { s--; $("t2-sek").textContent = s > 0 ? s : "Los"; if (s <= 0) { clearInterval(uhr); uhr = null; } }, 1000); });
  $("t2-unter").addEventListener("click", function () { var an = fotos.className.indexOf(" an") < 0; fotos.className = "t2-fotos" + (an ? " an" : ""); this.textContent = an ? "Bildunterschriften verbergen" : "Bildunterschriften zeigen"; });
  /* Münzen */
  function seite(buchstabe) {
    var K = buchstabe === "K", l = buchstabe === "l";
    return '<svg viewBox="0 0 140 140" aria-hidden="true"><defs><radialGradient id="t2-r" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#F4F1E8"/><stop offset=".55" stop-color="#C4C0B3"/><stop offset="1" stop-color="#7E7A6E"/></radialGradient><radialGradient id="t2-g" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#FBE9A9"/><stop offset=".55" stop-color="#D9AE49"/><stop offset="1" stop-color="#94691C"/></radialGradient></defs>' +
      '<circle cx="70" cy="70" r="67" fill="url(#t2-r)" stroke="#5F5B50" stroke-width="2"/><circle cx="70" cy="70" r="60" fill="none" stroke="#8E8A7C" stroke-width="3" stroke-dasharray="2 4"/><circle cx="70" cy="70" r="48" fill="url(#t2-g)" stroke="#8A641D" stroke-width="2"/>' +
      '<text x="70" y="' + (K || l ? 82 : 92) + '" text-anchor="middle" font-size="60" font-weight="700" fill="#3A2A08">' + buchstabe + "</text>" + (K || l ? '<text x="70" y="106" text-anchor="middle" font-size="18" font-weight="700" fill="#3A2A08">' + (K ? "Kopf" : "Zahl") + "</text>" : "") + "</svg>";
  }
  function anlage() { return $("t2-wuerfel").checked ? (1 + Math.floor(Math.random() * 6) <= 3 ? "K" : "l") : Math.random() < .5 ? "K" : "l"; }
  ["t2-m1", "t2-m2"].forEach(function (id) { $(id).innerHTML = seite("?"); });
  $("t2-wirf").addEventListener("click", function () {
    var a = anlage(), b = anlage(), wuerfel = $("t2-wuerfel").checked;
    [["t2-m1", a], ["t2-m2", b]].forEach(function (p) { var m = $(p[0]); m.className = "t2-muenze"; void m.offsetWidth; m.className = "t2-muenze wirf"; setTimeout(function () { m.innerHTML = wuerfel ? seite(p[1]).replace(/Kopf/, "1–3").replace(/Zahl/, "4–6") : seite(p[1]); }, 300); });
    alle(".t2-aus > div").forEach(function (o) { o.className = o.getAttribute("data-o") === a + b ? "an" : ""; });
    $("t2-res").innerHTML = "<b>" + a + " " + b + "</b>: " + (a + b === "ll" ? "<b>langhaarig</b>" : "kurzhaarig");
  });
  /* 20 Welpen */
  var W = [], welpen = $("t2-welpen"), vor = $("t2-vor");
  function lang(liste) { return liste.filter(function (x) { return x === "ll"; }).length; }
  function vermutung() { var v = parseInt(vor.value, 10); return v >= 0 && v <= 20 ? v : null; }
  function leer() { W = []; welpen.innerHTML = ""; for (i = 1; i <= 20; i++) welpen.innerHTML += '<li><span class="leer">' + i + "</span></li>"; stand(); }
  function stand() {
    var n = W.length, l = lang(W), v = vermutung();
    ["KK", "Kl", "lK", "ll"].forEach(function (k) {
      var c = W.filter(function (x) { return x === k; }).length, s = "", j; for (j = 1; j <= c; j++) s += "I" + (j % 5 ? "" : " ");
      document.querySelector('[data-s="' + k + '"]').textContent = s; document.querySelector('[data-n="' + k + '"]').textContent = c;
    });
    $("t2-zahl").innerHTML = "<b>" + n + "</b> geworfen, <b>" + l + "</b> mit langem Fell. Anteil: <b>" + (n ? Math.round(l / n * 100) + " %" : "–") + "</b>. Abstand zur Vorhersage: <b>" + (n === 20 && v !== null ? Math.abs(l - v) : "–") + "</b>";
    $("t2-eins").disabled = $("t2-alle").disabled = v === null || n >= 20; $("t2-ab").disabled = n < 20;
    $("t2-hinweis").textContent = v === null ? "Erst Vorhersage eintragen (0 bis 20)." : n >= 20 ? "20 Welpen geworfen." : "Bereit.";
    vergleich();
  }
  function wurf() { if (W.length >= 20) return; var g = anlage() + anlage(), li = welpen.children[W.length], f = g === "ll" ? "lang" : "kurz"; W.push(g); li.className = "voll " + f; li.innerHTML = '<img src="' + FOTO + f + '.webp" alt="" width="66" height="66"><b>' + g.charAt(0) + " " + g.charAt(1) + "</b>" + f; }
  vor.addEventListener("input", stand);
  $("t2-eins").addEventListener("click", function () { wurf(); stand(); });
  $("t2-alle").addEventListener("click", function () { while (W.length < 20) wurf(); stand(); });
  $("t2-neu").addEventListener("click", leer);
  $("t2-qrauf").addEventListener("click", function () { $("t2-qr").hidden = !$("t2-qr").hidden; });
  $("t2-qrzu").addEventListener("click", function () { $("t2-qr").hidden = true; });
  /* Klassentabelle */
  var felder = alle(".t2-paare input"), saeulen = alle("#t2-saeulen g");
  function werte() { return felder.map(function (f) { return f.value === "" || isNaN(+f.value) ? null : Math.max(0, Math.min(20, parseInt(f.value, 10))); }); }
  function echte() { return werte().filter(function (v) { return v !== null; }); }
  function summe(v) { return v.reduce(function (a, b) { return a + b; }, 0); }
  function zufall(n) { var c = 0; while (n--) if (Math.random() < .25) c++; return c; }
  function vergleich() {
    var t = "", v = vermutung(), e = echte();
    if (v !== null && W.length === 20) t = "Deine Vorhersage: " + v + ", dein Ergebnis: " + lang(W) + ". ";
    if (e.length) t += "Klassenanteil: " + eins(summe(e) / e.length * 5) + " %, Modell erwartet ≈ 25 %.";
    $("t2-vergleich").textContent = t;
  }
  function klasse() {
    var v = echte(), n = v.length, s = summe(v), m = 1850 / 7324 * 100, t;
    $("t2-s").textContent = s; $("t2-sn").textContent = n ? "Summe von " + n * 20 + " Welpen" : "Summe"; $("t2-a").textContent = n ? eins(s / n * 5) + " %" : "–"; $("t2-str").textContent = n ? Math.min.apply(null, v) + "–" + Math.max.apply(null, v) : "–";
    werte().forEach(function (w, j) { var h = w === null ? 0 : 242 * Math.min(w, 12) / 12, r = saeulen[j].querySelector("rect"), z = saeulen[j].querySelector(".w"); r.setAttribute("height", h); r.setAttribute("y", 266 - h); z.textContent = w === null ? "" : w; z.setAttribute("y", h > 24 ? 266 - h + 20 : 266 - h - 6); z.style.fill = h > 24 ? "#fff" : "#16181A"; });
    t = "Mendel: " + eins(m) + " %, " + eins(Math.abs(m - 25)) + " Prozentpunkte von 25 % entfernt. ";
    $("t2-mendel").textContent = t + (n ? "Eure Klasse: " + eins(s / n * 5) + " %, " + eins(Math.abs(s / n * 5 - 25)) + " Prozentpunkte entfernt." : "Trage zuerst die Klassenergebnisse ein.");
    $("t2-pruef").innerHTML = n ? "Klasse: <b>" + s + "</b> langhaarige Welpen von <b>" + n * 20 + "</b>. H1 sagt 0 voraus: " + (s ? "passt <b>nicht</b>." : "passt.") + " H2 sagt voraus, dass langhaarige Welpen auftreten können: " + (s ? "passt." : "passt nicht.") + " Das Münzmodell setzt die Anlage voraus. Es zeigt, was H2 vorhersagt, und beweist es nicht." : "Trage zuerst ein Klassenergebnis ein.";
    vergleich();
  }
  felder.forEach(function (f) { f.addEventListener("input", klasse); });
  $("t2-ab").addEventListener("click", function () { var k = 0; while (k < 14 && felder[k].value !== "") k++; felder[k < 14 ? k : 0].value = lang(W); klasse(); $("t2-hinweis").textContent = "Eingetragen bei Paar " + (k < 14 ? k + 1 : 1) + "."; });
  $("t2-bsp").addEventListener("click", function () { felder.forEach(function (f) { f.value = zufall(20); }); klasse(); });
  $("t2-weg").addEventListener("click", function () { felder.forEach(function (f) { f.value = ""; }); klasse(); });
  /* Stichprobe */
  alle("[data-stich]").forEach(function (b) {
    b.addEventListener("click", function () {
      var N = +b.getAttribute("data-stich"), c = 0, d = "", j, teil = Math.max(1, Math.floor(N / 700));
      for (j = 1; j <= N; j++) { if (Math.random() < .25) c++; if (j % teil === 0 || j === N || j < 60) d += (d ? "L" : "M") + (66 + 1054 * (j - 1) / (N - 1)).toFixed(1) + " " + (296 - 282 * Math.min(c / j, .5) / .5).toFixed(1); }
      $("t2-linie").setAttribute("d", d); $("t2-ende").textContent = N + " Welpen";
      alle("[data-stich]").forEach(function (x) { x.className = "knopf" + (x === b ? " voll" : ""); });
      $("t2-stichtext").innerHTML = "Nach <b>" + N + "</b> Welpen: <b>" + eins(c / N * 100) + " %</b> mit langem Fell (" + c + " Welpen). Je mehr Welpen, desto näher an 25 %, aber nie garantiert genau.";
    });
  });
  /* Hypothese wählen */
  alle(".t2-folge button").forEach(function (b) { b.addEventListener("click", function () { var an = b.getAttribute("aria-pressed") === "true"; alle(".t2-folge button").forEach(function (o) { o.setAttribute("aria-pressed", "false"); }); b.setAttribute("aria-pressed", String(!an)); }); });
  leer(); klasse();
});
</script>
"""


def schreibfeld(name, hoch):
    return '<p class="t2-name">%s</p>' % name + R.schreib(name, "", hoch)


def aus(paar, f):
    return '<div data-o="%s">%s<span><b>%s %s</b>%shaarig</span></div>' % (paar, F.img("kopf-" + f, "Hund, %ses Fell" % (f if f == "kurz" else "lang")), paar[0], paar[1], f)


KI = '<p class="pr-nachweis ge-fest">Beide Fotos sind KI-Bilder.</p>'
FOLIEN = [
    titel(R.PHASE, "Der Hunde&shy;zuchtverein", "Teil 2: Vom Zuchtbuch zum Münzwurf", F.figur("dackel-kurz", "Ein Dackel mit kurzem, rotbraunem Fell sitzt auf einer Treppe.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, Logbuch Seite 4"), "Das Zuchtbuch",
          auftrag(1, "<b>Erkläre</b>, warum das Zuchtbuch allein nicht zeigt, ob die Anlage für langes Fell verloren ist.", "●●○ E–G") +
          '<p class="pr-tipp">Feld „Do Now“. Du arbeitest ohne Gespräch. Du darfst dir die Aufgabe vorlesen lassen.</p>' +
          hilfen("Begriffskarte, Logbuch Seite 1.", "Trenne, was im Zuchtbuch steht (Fell der Tiere), von dem, was in den Tieren steckt.", "Das Zuchtbuch zeigt nur das ______ der Tiere.") +
          '<details class="pr-loesung ub-kurz"><summary>Abgleich</summary><div class="t2-zwei" style="margin-top:12px"><div class="ge-text" style="font-size:23px"><h3>Das sieht man</h3>Das Fell der Tiere: kurz oder lang. Die Zahlen der Würfe.</div><div class="ge-text" style="font-size:23px"><h3>Das sieht man nicht</h3>Was in den Tieren steckt. Ob eine Anlage da ist, die das Fell nicht zeigt.</div></div></details>'),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Das Foto",
          '<div class="t2-fotos"><figure><img src="img/eltern.jpg" width="900" height="491" alt="Ein kurzhaariger Hund, steht für beide Elterntiere"><figcaption>Beide Elterntiere: kurzhaarig</figcaption></figure>'
          '<figure><img src="img/wurf.jpg" width="900" height="491" alt="Ein neuer Wurf Welpen, ein Welpe hat langes Fell"><figcaption>Der neue Wurf</figcaption></figure></div>'
          '<div class="ub-knoepfe"><button type="button" class="knopf voll" id="t2-stille">20 Sekunden Stille</button><span class="t2-still" id="t2-sek" role="timer">20</span><button type="button" class="knopf" id="t2-unter">Bildunterschriften zeigen</button></div>'
          '<p class="pr-gross" style="margin:12px 0 0">Was fällt euch auf?</p>' + KI, "pr-dunkel ge-dicht"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]).replace("</section>", '<div style="margin-top:14px">' + schreibfeld("Das fällt uns auf (Logbuch Seite 4, Abschnitt „Impuls und Frage“)", 64) + "</div></section>"),

    folie("Hypothesen", kopfzeile("Erarbeitung I", 6, "zu zweit"), "Hypothesen formulieren",
          auftrag(1, "<b>Formuliere</b> zwei Hypothesen (H1, H2) zu eurer Frage. <b>Gib</b> je eine Vorhersage an: Was passiert, wenn man zwei Welpen aus M2 (Zuchtbuch) verpaart?", "●●○ F") +
          '<div class="t2-zwei">' + "".join('<div class="ge-text"><h3>H%d</h3>%s%s</div>' % (n, schreibfeld("Hypothese %d" % n, 56), schreibfeld("Vorhersage zu H%d" % n, 48)) for n in (1, 2)) + '</div>'
          '<p class="pr-tipp">Hypothese = prüfbare Vermutung: „Wenn …, dann …“. Erweiterung: dritte Hypothese, die ein Ergebnis ausschließt.</p><div data-einzeln>' +
          hilfen("Auf das Foto. Beide Elterntiere kurzhaarig, ein Welpe langhaarig.", "Überlege zwei Erklärungen. Bei der ersten fehlt die Anlage. Bei der zweiten ist sie da, aber man sieht sie nicht.", "H1: Die Anlage für langes Fell ist ______. Dann haben alle Welpen ______ Fell.") +
          R.kurz("<b>H1:</b> Die Anlage für langes Fell ist verloren. Dann haben alle Welpen kurzes Fell. · <b>H2:</b> Die Anlage ist da, aber man sieht sie nicht. Dann können langhaarige Welpen auftreten.") + '</div>', "ge-dicht"),

    folie("Modell", kopfzeile("Modell M4", 2, "alle"), "Das Modell: Münzen statt Hunde",
          R.zwei(auftrag(1, "Jeder Welpe bekommt von jedem Elterntier eine Anlage.") + auftrag(2, "Jedes Elterntier hat zwei Anlagen und gibt davon eine weiter, zufällig.") + auftrag(3, "Anlage <b>K</b> = kurzes Fell, Anlage <b>l</b> = langes Fell.") +
                 auftrag(4, "Langes Fell zeigt ein Welpe nur, wenn er <b>zweimal l</b> hat.") + '<p class="pr-tipp" style="font-size:20px">Ein Modell ist eine vereinfachte Nachbildung, die man testen kann.</p>',
                 '<div class="ge-text" style="text-align:center"><h3>Zwei Münzen = ein Welpe</h3><p>Kopf = K, Zahl = l</p><div class="t2-muenzen"><div class="t2-muenze" id="t2-m1"></div><div class="t2-muenze" id="t2-m2"></div></div>'
                 '<div class="t2-tun" style="-webkit-justify-content:center;justify-content:center;margin:0"><button type="button" class="knopf voll" id="t2-wirf">Werfen</button><label><input type="checkbox" id="t2-wuerfel" style="width:22px;height:22px;vertical-align:-3px"> Würfel (1–3 = K, 4–6 = l)</label></div><p id="t2-res" role="status" style="min-height:32px;margin:4px 0 0;font-size:24px"></p></div>', "minmax(0,1fr) 520px") +
          '<div class="t2-aus">' + aus("KK", "kurz") + aus("Kl", "kurz") + aus("lK", "kurz") + aus("ll", "lang") + '</div>' + R.nachweis("kopf-kurz", "kopf-lang"), "ge-dicht"),

    folie("Münzwurf", kopfzeile("Erarbeitung II", 8, "zu zweit, Logbuch Seite 5"), "Münzwurf: 20 Welpen",
          auftrag(1, "<b>Leite</b> aus M4 <b>ab</b>, wie viele von 20 Welpen langes Fell haben. Schreibe die Zahl auf, bevor ihr werft. <b>Wirf</b> dann beide Münzen 20-mal. <b>Trage</b> euer Ergebnis an der Tafel ein.", "●●○ F") +
          '<div class="t2-tun"><label>Meine Vorhersage: <input id="t2-vor" type="number" min="0" max="20" inputmode="numeric"></label><button type="button" class="knopf voll" id="t2-eins" disabled>Ein Welpe</button><button type="button" class="knopf" id="t2-alle" disabled>Alle 20</button><button type="button" class="knopf" id="t2-neu">Neu</button><span class="ub-stand" id="t2-hinweis" role="status"></span></div>' +
          R.zwei('<ul class="t2-welpen" id="t2-welpen"></ul>', '<table class="t2-liste"><tr><th>Münzen</th><th>Strichliste</th><th>Anzahl</th></tr>' + "".join('<tr><td>%s</td><td data-s="%s"></td><td data-n="%s">0</td></tr>' % (n, k, k) for n, k in (("K und K", "KK"), ("K und l", "Kl"), ("l und K", "lK"), ("<b>l und l</b> (lang)", "ll"))) + '</table>', "750px minmax(0,1fr)").replace("ge-zwei", "ge-zwei t2-eng") +
          '<p id="t2-zahl" style="margin:12px 0 10px;font-size:21px"></p><div class="t2-tun" style="margin:0"><button type="button" class="knopf voll" id="t2-ab" disabled>Ergebnis in die Klassentabelle</button><button type="button" class="knopf" id="t2-qrauf">Handy-Münzwurf (QR)</button></div>' + R.nachweis("kopf-kurz", "kopf-lang") +
          '<div class="t2-qr" id="t2-qr" hidden><h3 style="margin:0 0 6px;font-size:26px">Münzwurf auf dem Handy</h3>' + qr("uebungen/b10-genetik-hundezuchtverein-muenzwurf/", "Münzwurf öffnen") + '<p style="font-size:20px">Scanne den Code mit der Kamera. Es wird nichts gespeichert oder gesendet.</p><button type="button" class="knopf" id="t2-qrzu">Schließen</button></div>', "ge-dicht"),

    folie("Klassenergebnis", kopfzeile("Auswertung", 4, "alle"), "Klassenergebnis: Welpen mit langem Fell",
          R.zwei('<div class="t2-paare">' + "".join('<label>Paar %d<input type="number" min="0" max="20" inputmode="numeric" aria-label="Paar %d, Welpen mit langem Fell"></label>' % (i, i) for i in range(1, 15)) + '</div><div class="ub-knoepfe"><button type="button" class="knopf" id="t2-bsp">Beispielklasse</button><button type="button" class="knopf" id="t2-weg">Leeren</button></div>',
                 '<div id="t2-saeulen">' + SAEULEN + '</div><div class="t2-werte"><p><b id="t2-s">0</b><span id="t2-sn">Summe</span></p><p><b id="t2-a">–</b>Anteil</p><p><b id="t2-str">–</b>Streuung</p></div>', "360px minmax(0,1fr)") +
          '<div style="height:14px"></div>' + auftrag(1, "<b>Vergleiche</b> deine Vorhersage mit deinem Ergebnis und dein Ergebnis mit der Klassensumme (Modell: ≈ 25 %, ≈ 5 von 20).", "●●○ F") + '<p id="t2-vergleich" role="status" style="margin:0 0 0 40px;font-size:20px"></p>', "ge-dicht"),

    folie("Mendel", kopfzeile("Auswertung, Mendel", 2, "alle"), "Mendel hat gezählt",
          R.zwei('<h3 style="margin:0 0 10px;font-size:26px">Gregor Mendel, Mönch in Brünn, um 1860</h3><ul class="ge-text" style="margin:0;padding:16px 22px 16px 42px;font-size:22px">' + "".join('<li style="margin-bottom:10px">%s</li>' % t for t in (
              "Damals dachte man: Die Merkmale der Eltern mischen sich.", "Mendel kreuzte Erbsen und zählte Tausende Pflanzen.", "Erste Generation: alle Erbsen rund. Zweite Generation: auch runzlige.", "Seine Erklärung: Jede Pflanze hat zwei Anlagen und gibt eine zufällig weiter. <b>Das ist euer Münzmodell.</b>")) + '</ul>',
                 F.img("erbsen", "Offene Schoten mit runden, grünen Erbsen").replace("<img", '<img style="width:100%;height:210px;object-fit:cover"') +
                 '<p class="t2-gross" style="margin-top:14px">5474 : 1850</p><p style="margin:2px 0 0;font-size:20px">runde : runzlige Erbsen (zweite Generation)</p><div class="t2-balken" data-lese-fest><span>rund</span><span>runzlig</span></div><p style="margin:0;font-size:26px"><b>1850 von 7324 ≈ 25 %</b></p>' + R.nachweis("erbsen"), "minmax(0,1fr) 540px"), "ge-dicht"),

    folie("Stichprobe", kopfzeile("Auswertung, Stichprobe", 2, "alle"), "Wie viel sagt eine Stichprobe?",
          '<div class="ub-knoepfe" style="margin-top:0">' + "".join('<button type="button" class="knopf" data-stich="%d">%s</button>' % x for x in ((20, "20 Welpen"), (100, "100"), (1000, "1000"), (7324, "7324 (Mendel)"), (10000, "10 000"))) + '</div>' + VERLAUF +
          '<p id="t2-stichtext" role="status" style="margin:8px 0 14px;font-size:21px">Gestrichelte Linie: 25 %, der Erwartungswert des Modells.</p>' +
          auftrag(1, "<b>Vergleiche</b> den Anteil bei Mendel mit eurer Klassensumme. Wer liegt näher an 25 %?", "●●○ F") + '<p id="t2-mendel" style="margin:0 0 0 40px;font-size:20px"></p>', "ge-dicht"),

    folie("Modell beurteilen", kopfzeile("Sicherung, Logbuch", 8, "allein"), "Beurteilt das Modell",
          auftrag(1, "<b>Beurteile</b>, wo das Münzmodell von einem echten Wurf abweicht. <b>Nenne</b> mindestens zwei Gründe.", "●●● F–G") +
          '<div class="t2-zwei">' + "".join('<div><h3>%s</h3><p class="t2-name" style="color:var(--color-ink)">%s</p>%s%s</div>' % (t, f, R.schreib(t, "", 92), R.kurz(h, "Hilfe")) for t, f, h in (
              ("Zufall", "Warum weichen einzelne Paare von eurer Vorhersage ab?", "Vergleiche kleinstes und größtes Ergebnis mit 5."), ("Zahlen", "Wie sicher ist ein Ergebnis aus nur 20 Würfen?", "Vergleiche 20 Welpen mit 1000 Welpen (Folie Stichprobe)."))) + '</div>' +
          auftrag("E", "<b>Erweiterung:</b> <b>Nenne</b>, was das Münzmodell weglässt, das bei echten Hunden eine Rolle spielt. <b>Entwickle</b> eine Verbesserung des Modells und <b>beurteile</b>, ob sie sich lohnt.", "●●● G–H") + R.schreib("Erweiterung", "", 56) +
          '<p class="pr-tipp">Im Logbuch gibt es ein Feld für Zufall und kleine Zahlen. Der Merksatz folgt am Stundenende.</p>', "ge-dicht"),

    folie("Transfer", kopfzeile("Transfer", 3, "allein"), "Welche Hypothese stützt das Ergebnis?",
          '<div class="t2-folge"><button type="button" aria-pressed="false"><b>H1</b>Die Anlage für langes Fell ist verloren.</button><button type="button" aria-pressed="false"><b>H2</b>Die Anlage ist da, aber man sieht sie nicht.</button></div>' +
          auftrag(1, "<b>Entscheide</b>, welche Hypothese das Ergebnis der Klasse stützt, und <b>begründe</b> in einem Satz.", "●●○ F") + R.schreib("Begründung", "Das Ergebnis stützt H …, weil …", 60) +
          '<details class="pr-loesung ub-kurz"><summary>An den Zahlen prüfen</summary><p id="t2-pruef"></p></details><div style="height:14px"></div>' +
          auftrag("E", "<b>Begründe</b>, warum das Münzmodell allein H2 nicht beweist. <b>Prüfe</b> mit der Merkkarte (Logbuch Seite 1): Was folgt daraus? Was folgt daraus nicht? Welche andere Erklärung bleibt?", "●●● G–H"), "ge-dicht"),

    folie("Merksatz", kopfzeile("Merksatz, Reflexion", 2, "alle, Logbuch Seite 5"), "Im Zuchtlabor erzeugt ihr selbst Daten",
          R.FRAGE + auftrag(1, "<b>Schreibe</b> den Merksatz zuerst selbst. <b>Vergleicht</b> danach und <b>ergänzt</b>.", "●●○ F") +
          '<div class="t2-zwei"><div>' + schreibfeld("Merksatz", 84) + '</div><div>' + schreibfeld("Ergänzt nach dem Vergleich", 84) + '</div></div>'
          '<p style="margin:0 0 8px;font-size:22px"><b>Blitzlicht</b> (bei Zeitnot nur eine Frage)</p><div class="t2-zwei"><div>' + schreibfeld("Was ist euch heute klarer geworden?", 60) + '</div><div>' + schreibfeld("Was ist noch offen?", 60) + '</div></div>'
          '<p class="ge-text" style="margin:0"><b>Ausblick:</b> Passen eure Daten aus dem Zuchtlabor zu unserer Klassensumme? Im Zuchtbuch (Teil 2) stehen 40 Welpen aus solchen Verpaarungen. Das klärt Teil 3 im Spiel.</p>'
          '<p class="pr-tipp">Spielstand-Code im Logbuch Seite 3 (Feld T1) notiert? Abgabe in der Spielstunde. Hausaufgabe: keine.</p>', "ge-dicht"),
]

R.zeige("hundezuchtverein/teil-2", "Der Hundezuchtverein, Teil 2 (Bio 10)", "Präsentation Biologie Klasse 10: Hypothesen zum langhaarigen Welpen, Münzmodell, 20 Würfe, Klassenergebnis, Mendels Zahlen und die Stichprobe.", FOLIEN, STIL, skript=SKRIPT, direkt=True)
