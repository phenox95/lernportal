#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 10, Genetik, Hundezuchtverein Stunde 3 „Mendels erste Regel“. Schreibt ../index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, fragenfeld, selbst, titel, folie  # noqa: E402

STIL = """
/* Anlagen: K gefüllt, l mit Rand. So sind sie auch ohne Farbe zu unterscheiden */
.al { display: inline-block; box-sizing: border-box; width: 1.9em; height: 1.9em; border: 3px solid var(--color-ink); border-radius: 50%; background: var(--color-ink); color: var(--color-paper); font-weight: 700; line-height: 1.6; text-align: center; vertical-align: middle; }
.al.l { background: var(--color-paper); color: var(--color-ink); }
.m1-weg { display: grid; grid-template-columns: 1fr 1fr 1fr 1fr; grid-gap: 18px; margin: 26px 0 30px; padding: 0; list-style: none; }
.m1-weg li { padding: 16px 20px 20px; background: var(--color-paper-2); font-size: 24px; line-height: 1.35; }
.m1-weg li.heute { background: var(--color-ink); color: var(--color-paper); }
.m1-weg b { display: block; font-size: 28px; }
.m1-weg small { display: block; margin-bottom: 26px; font-size: 18px; opacity: .8; }
.m1-paar { display: grid; grid-template-columns: 250px minmax(0, 1fr) 40px 250px minmax(0, 1fr); grid-gap: 18px; -webkit-align-items: center; align-items: center; margin: 0 0 14px; }
.m1-paar img { display: block; width: 250px; height: 180px; object-fit: cover; }
.m1-paar p { margin: 0; font-size: 22px; line-height: 1.38; }
.m1-paar p b { display: block; font-size: 26px; }
.m1-paar .mal { font-size: 40px; text-align: center; }
.m1-ab { display: grid; grid-template-columns: minmax(0, 1fr) 690px; grid-gap: 24px; -webkit-align-items: center; align-items: center; }
.m1-ab .pr-strich { grid-template-columns: repeat(4, 1fr); grid-gap: 12px; margin: 0; }
.m1-ab .pr-strich-plus { min-height: 78px; padding: 6px 10px; font-size: 19px; background: rgba(255, 255, 255, .12); color: var(--color-tinte-kopf); }
.m1-ab .pr-strich-plus b { font-size: 34px; }
.m1-ab .pr-strich-minus { right: 0; color: var(--color-tinte-kopf); }
.m1-wurf { display: -webkit-flex; display: flex; margin: 10px 0 6px; padding: 0; list-style: none; }
.m1-wurf li { width: 108px; margin-right: 10px; font-size: 18px; line-height: 1.3; text-align: center; }
.m1-wurf img { display: block; width: 108px; height: 108px; }
.pr-loesung[open] .m1-wurf li { -webkit-animation: m1-rein .4s ease-out both; animation: m1-rein .4s ease-out both; }
@-webkit-keyframes m1-rein { from { opacity: 0; -webkit-transform: translateY(14px); } to { opacity: 1; -webkit-transform: none; } }
@keyframes m1-rein { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: none; } }
.pr-dunkel .m1-zeig > summary { color: var(--color-tinte-kopf); }
.m1-eltern { display: grid; grid-template-columns: 96px minmax(0, 1fr) 30px 96px minmax(0, 1fr); grid-gap: 12px; -webkit-align-items: center; align-items: center; margin: 0 0 14px; font-size: 21px; line-height: 1.3; }
.m1-eltern img { display: block; width: 96px; height: 96px; }
.m1-karte { display: inline-block; width: 46px; height: 58px; margin: 4px 6px 0 0; border: 2px solid var(--color-ink); background: var(--color-paper); color: var(--color-ink); font-size: 30px; font-weight: 700; line-height: 54px; text-align: center; }
.m1-karte.k { background: var(--color-ink); color: var(--color-paper); }
.m1-zahlen { margin: -2px 0 14px 40px; }
.m1-zahlen button { width: 50px; min-height: 46px; margin: 0 7px 0 0; border: 2px solid var(--color-ink); border-radius: 0; background: var(--color-paper); font: inherit; font-size: 22px; color: var(--color-ink); cursor: pointer; }
.m1-zahlen button[aria-pressed="true"] { background: var(--color-ink); color: var(--color-paper); }
.m1-plaetze { display: grid; grid-template-columns: repeat(8, minmax(0, 1fr)); grid-gap: 12px; margin: 8px 0 4px; padding: 0; list-style: none; }
.m1-plaetze li { min-height: 158px; box-sizing: border-box; border: 2px dashed var(--color-rule-2); font-size: 17px; line-height: 1.35; text-align: center; color: var(--color-muted); }
.m1-plaetze li.voll { border: 0; color: var(--color-ink); -webkit-animation: m1-rein .35s ease-out both; animation: m1-rein .35s ease-out both; }
.m1-plaetze img { display: block; width: 100%; height: auto; }
.m1-plaetze .al { width: 1.7em; height: 1.7em; margin: 4px 1px 2px; font-size: 18px; line-height: 1.35; }
.m1-plaetze .leer { display: block; margin-top: 62px; }
.m1-zelle { width: 100%; height: auto; display: block; font-family: Andika, sans-serif; }
.m1-zelle .pr-s { opacity: 0; -webkit-transition: opacity .5s; transition: opacity .5s; }
.m1-zelle .pr-s.an { opacity: 1; }
.m1-zelle [data-ort] { cursor: pointer; }
.m1-zelle [data-ort].falsch circle { stroke: #B3261E; stroke-width: 6; }
.m1-schritte { margin: 0; padding: 0; list-style: none; }
.m1-schritte .pr-schritt { margin: 0 0 8px; font-size: 21px; line-height: 1.35; }
.m1-schritte .pr-frage { padding: 10px 16px; background: var(--color-ink); color: var(--color-paper); }
.m1-schritte .pr-schritt .pr-antwort { padding: 7px 14px; }
.m1-regel { margin: 12px 0 6px; padding: 6px 0; font-size: 25px; line-height: 2.2; }
.m1-regel .ub-ziel { display: inline-block; min-width: 150px; height: 48px; margin: 0 4px; vertical-align: middle; line-height: 1.3; }
.m1-regel .ub-ziel .ub-karte { width: 100%; min-height: 44px; padding: 2px 10px; text-align: center; font-weight: 700; }
.m1-wahl { margin: 0 0 10px; font-size: 21px; }
.m1-wahl span { display: inline-block; width: 86px; }
.m1-wahl button { width: 72px; min-height: 46px; margin: 0 6px 6px 0; border: 2px solid var(--color-ink); border-radius: 0; background: var(--color-paper); font: inherit; font-size: 22px; font-weight: 700; color: var(--color-ink); cursor: pointer; }
.m1-wahl button[aria-pressed="true"] { background: var(--color-ink); color: var(--color-paper); }
.m1-quad { width: 100%; border-collapse: collapse; table-layout: fixed; }
.m1-quad th, .m1-quad td { height: 98px; padding: 0; text-align: center; }
.m1-quad th { height: 58px; font-size: 21px; }
.m1-quad tr > th:first-child { width: 74px; }
.m1-quad td { border: 2px solid var(--color-ink); font-size: 18px; line-height: 1.2; }
.m1-quad td img { display: inline-block; width: 66px; height: 66px; margin-right: 12px; vertical-align: middle; }
.m1-quad td span { display: inline-block; vertical-align: middle; }
.m1-quad td b { display: block; font-size: 30px; }
.m1-begriffe { display: grid; grid-template-columns: 200px minmax(0, 1fr); grid-gap: 5px 16px; -webkit-align-items: center; align-items: center; font-size: 21px; line-height: 1.3; }
.m1-begriffe .ub-ziel { min-height: 46px; }
.m1-begriffe .ub-ziel .ub-karte { width: 100%; min-height: 42px; padding: 2px 8px; text-align: center; }
.m1-drei { display: grid; grid-template-columns: 1fr 1fr 1fr; grid-gap: 20px; margin: 14px 0 12px; }
.m1-drei h3 { margin: 0 0 8px; font-size: 24px; }
.m1-bilder { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 16px; margin: 0 0 14px; }
.m1-bilder figure { margin: 0; font-size: 20px; line-height: 1.5; }
.m1-bilder img { display: block; width: 100%; height: 268px; object-fit: cover; }
.m1-kern { margin: 12px 0 0; padding: 12px 18px; background: var(--color-paper-3); font-size: 25px; font-weight: 700; line-height: 1.35; }
.m1-hoch .pr-loesung { margin-top: 10px !important; }
html.lp-lesen-schmal .pr-folie .m1-weg, html.lp-lesen-schmal .pr-folie .m1-drei { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .m1-weg small { margin-bottom: 6px; }
html.lp-lesen-schmal .pr-folie .m1-paar { grid-template-columns: 110px minmax(0, 1fr) !important; }
html.lp-lesen-schmal .pr-folie .m1-paar img { width: 110px; height: 100px; }
html.lp-lesen-schmal .pr-folie .m1-paar .mal, html.lp-lesen-schmal .pr-folie .m1-eltern > span { grid-column: 1 / -1 !important; line-height: 1; }
html.lp-lesen-schmal .pr-folie .m1-ab { grid-template-columns: 1fr !important; }
html.lp-lesen-schmal .pr-folie .m1-plaetze { grid-template-columns: repeat(4, minmax(0, 1fr)) !important; }
html.lp-lesen-schmal .pr-folie .m1-plaetze li { min-height: 130px; font-size: 14px; }
html.lp-lesen-schmal .pr-folie .m1-wurf { -webkit-flex-wrap: wrap; flex-wrap: wrap; }
html.lp-lesen-schmal .pr-folie .m1-wurf li { width: 68px; margin: 0 6px 6px 0; }
html.lp-lesen-schmal .pr-folie .m1-wurf img { width: 68px; height: 68px; }
html.lp-lesen-schmal .pr-folie .m1-eltern { grid-template-columns: 72px minmax(0, 1fr) !important; }
html.lp-lesen-schmal .pr-folie .m1-eltern img { width: 72px; height: 72px; }
html.lp-lesen-schmal .pr-folie .m1-zahlen { margin-left: 0; }
html.lp-lesen-schmal .pr-folie .m1-zahlen button { width: 46px; margin-bottom: 7px; }
html.lp-lesen-schmal .pr-folie .m1-begriffe { grid-template-columns: 140px minmax(0, 1fr) !important; }
html.lp-lesen-schmal .pr-folie .m1-quad td img { display: block; margin: 4px auto 0; width: 52px; height: 52px; }
html.lp-lesen-schmal .pr-folie .m1-bilder img { height: 130px; }
@media (prefers-reduced-motion: reduce) { .pr-loesung[open] .m1-wurf li, .m1-plaetze li.voll { -webkit-animation: none !important; animation: none !important; } .m1-zelle .pr-s { -webkit-transition: none; transition: none; } }
"""
F = R.FOTOS
STEHT = "Die Fotos zeigen erwachsene Dackel. Sie stehen hier für die Tiere aus dem Zuchtbuch."
K, L = '<b class="al">K</b>', '<b class="al l">l</b>'


def wurf(n):
    return '<ul class="m1-wurf">' + "".join('<li style="-webkit-animation-delay:%.1fs;animation-delay:%.1fs">%s%s</li>' % (i * .15, i * .15, F.img("kopf-kurz", "Welpe %d, kurzes Fell" % (i + 1)), n) for i in range(8)) + '</ul>'


def zeig(knopf, html):
    return '<details class="pr-loesung ub-kurz m1-zeig"><summary>%s</summary><div>%s</div></details>' % (knopf, html)


def anlage(x, y, was, r=30, ort="", name=""):
    k = was == "K"
    return ('<g%s><circle cx="%d" cy="%d" r="%d" style="fill:%s;stroke:#16181A;stroke-width:3"/><text x="%d" y="%d" style="font-size:%dpx;font-weight:700;text-anchor:middle;fill:%s">%s</text></g>'
            % (' data-ort="%s" role="button" tabindex="0" aria-label="%s"' % (ort, name) if ort else "", x, y, r, "#16181A" if k else "#FBF7EE", x, y + r * .4, r * 1.15, "#FBF7EE" if k else "#16181A", was))


def weg_bild():
    """Vom Elterntier zum Welpen: Fotos, Keimzellen (Spermien- und Eizellen, nicht maßstäblich) und vier Welpen"""
    def foto(name, x, y, g, fell=""):
        return '<image href="%s" xlink:href="%s" x="%d" y="%d" width="%d" height="%d"/>' % ((R.B + name + ".webp",) * 2 + (x, y, g, g))
    t = lambda x, y, s, w=400, a="middle", g=20: '<text x="%d" y="%d" style="font-size:%dpx;font-weight:%d;text-anchor:%s;fill:#16181A">%s</text>' % (x, y, g, w, a, s)
    linie = lambda x1, y1, x2, y2: '<path d="M%d %dL%d %d" style="stroke:#6B6F68;stroke-width:3;fill:none"/>' % (x1, y1, x2, y2)
    b = '<rect width="760" height="560" style="fill:#EFEADD"/>' + t(16, 34, "P", 700, "start", 24) + t(16, 246, "Keim-", 700, "start") + t(16, 270, "zellen", 700, "start") + t(16, 452, "F1", 700, "start", 24)
    b += foto("kopf-kurz", 130, 14, 112) + t(330, 36, "Rüde, kurzes Fell") + foto("kopf-lang", 460, 14, 112) + t(662, 36, "Hündin, langes Fell")
    b += anlage(290, 84, "K", 30, "rk", "Anlage K des Rüden") + anlage(366, 84, "K", 30, "rk", "Anlage K des Rüden") + anlage(622, 84, "l", 30, "hl", "Anlage l der Hündin") + anlage(698, 84, "l", 30, "hl", "Anlage l der Hündin")
    # Keimzellen: Spermienzellen mit Schwanz, Eizellen mit Hülle
    zellen = ""
    for x, von in ((190, 290), (300, 366)):
        zellen += linie(von, 118, x, 196) + '<path d="M%d 282C%d 298 %d 306 %d 322S%d 340 %d 352" style="fill:none;stroke:#8A9AA0;stroke-width:5;stroke-linecap:round"/><ellipse cx="%d" cy="240" rx="36" ry="44" style="fill:#C9D6DA;stroke:#5E7178;stroke-width:3"/>' % (x, x - 14, x + 12, x, x - 12, x + 2, x) + anlage(x, 240, "K", 24, "kk", "Keimzelle K des Rüden")
    for x, von in ((580, 622), (698, 698)):
        zellen += linie(von, 118, x, 190) + '<circle cx="%d" cy="246" r="56" style="fill:#F2E3C9"/><circle cx="%d" cy="246" r="47" style="fill:#E9C58F;stroke:#A9773A;stroke-width:3"/>' % (x, x) + anlage(x, 246, "l", 24, "kl", "Keimzelle l der Hündin")
    zellen += t(429, 236, "Jede Keimzelle:", 700) + t(429, 262, "nur eine Anlage", 700)
    b += '<g class="pr-s" data-s="1">%s</g>' % zellen
    kreuz = ""
    welpen = ((120, 190, 580), (276, 190, 698), (432, 300, 580), (588, 300, 698))
    for x, k, l in welpen:
        kreuz += linie(k, 288, x + 50, 398) + linie(l, 304, x + 102, 398)
    for x, k, l in welpen:
        kreuz += '<rect x="%d" y="396" width="148" height="84" style="fill:#FBF7EE;stroke:#16181A;stroke-width:2"/>' % x + anlage(x + 45, 438, "K", 28, "wk", "Anlage K im Welpen") + anlage(x + 104, 438, "l", 28, "wl", "Anlage l im Welpen")
    b += '<g class="pr-s" data-s="2">%s</g>' % kreuz
    b += '<g class="pr-s" data-s="3">%s</g>' % "".join(foto("kopf-kurz", x, 484, 66) + t(x + 74, 524, "kurz", 700, "start") + '<path d="M%d 412l44 52" style="stroke:#6B6F68;stroke-width:4"/>' % (x + 82) for x, *_ in welpen)
    return '<svg class="m1-zelle" viewBox="0 0 760 560" role="group" aria-label="Oben Rüde mit den Anlagen K K und Hündin mit den Anlagen l l. Schritt für Schritt entstehen Keimzellen mit je einer Anlage, dann vier Welpen mit K und l, alle mit kurzem Fell.">%s</svg>' % b


def frage_schritte(liste):
    return '<ol class="m1-schritte">' + "".join('<li class="pr-schritt" data-s="%d" data-ok="%s"><p class="pr-frage">%s</p><p class="pr-antwort"><b>%s</b> %s</p></li>' % (i + 1, ok, f, t, a) for i, (f, ok, t, a) in enumerate(liste)) + '</ol>'


SKRIPT = """<script>
document.addEventListener("DOMContentLoaded", function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  function druecke(leiste, b) { for (var j = 0; j < leiste.children.length; j++) if (leiste.children[j].tagName === "BUTTON") leiste.children[j].setAttribute("aria-pressed", leiste.children[j] === b ? "true" : "false"); }
  var FOTO = "../../bilder/kopf-";
  /* Kartenmodell: Elter 1 = KK, Elter 2 = ll. Jede Ziehung ergibt K und l. */
  var vor = $("m1-vor"), pl = $("m1-plaetze"), erg = $("m1-erg"), pred = null, n = 0, N = 8, i;
  function text() {
    var t;
    if (!n) t = pred === null ? "Noch nichts gezogen." : "Vorhersage: " + pred + " langhaarig. Jetzt ziehen.";
    else {
      t = n + " von 8 gezogen, 0 mit langem Fell. Die Karten ergeben immer K und l.";
      if (n === N && pred !== null) t += pred === 0 ? " Deine Vorhersage 0 stimmt." : " Vorhergesagt: " + pred + ".";
    }
    erg.textContent = t;
  }
  function leer() { n = 0; pl.innerHTML = ""; for (i = 1; i <= N; i++) pl.innerHTML += '<li><span class="leer">Welpe ' + i + "</span></li>"; text(); }
  function eins() { if (n >= N) return; var s = pl.children[n++]; s.className = "voll"; s.innerHTML = '<img src="' + FOTO + 'kurz.webp" alt="" width="420" height="420"><b class="al">K</b> <b class="al l">l</b><br>kurz'; text(); }
  for (i = 0; i <= N; i++) (function (k) {
    var b = document.createElement("button"); b.type = "button"; b.textContent = k; b.setAttribute("aria-pressed", "false"); b.setAttribute("aria-label", k + " Welpen mit langem Fell");
    b.addEventListener("click", function () { pred = k; druecke(vor, b); text(); }); vor.appendChild(b);
  })(i);
  $("m1-eins").addEventListener("click", eins);
  $("m1-alle").addEventListener("click", function () { while (n < N) eins(); });
  $("m1-neu").addEventListener("click", leer);
  leer();
  /* Kreuzungsquadrat */
  var E = { a: "KK", b: "ll" };
  function quad() {
    var a = E.a.split(""), b = E.b.split(""), g = {}, p = { kurz: 0, lang: 0 }, h = "<tr><th></th>", x, y;
    function al(z) { return '<b class="al' + (z === "l" ? " l" : "") + '">' + z + "</b>"; }
    h += '<th scope="col">' + al(a[0]) + '</th><th scope="col">' + al(a[1]) + "</th></tr>";
    for (y = 0; y < 2; y++) {
      h += '<tr><th scope="row">' + al(b[y]) + "</th>";
      for (x = 0; x < 2; x++) {
        var o = a[x] === b[y] || a[x] === "K" ? a[x] + b[y] : b[y] + a[x], f = o.indexOf("K") >= 0 ? "kurz" : "lang";
        g[o] = (g[o] || 0) + 1; p[f]++;
        h += '<td><img src="' + FOTO + f + '.webp" alt="" width="66" height="66"><span><b>' + o + "</b>" + f + "</span></td>";
      }
      h += "</tr>";
    }
    $("m1-quad").innerHTML = h;
    $("m1-sum").innerHTML = "<b>Genotypen:</b> " + Object.keys(g).map(function (k) { return g[k] + "× " + k; }).join(", ") + "<br><b>Phänotypen:</b> " + (p.kurz ? p.kurz + "× kurz" : "") + (p.kurz && p.lang ? ", " : "") + (p.lang ? p.lang + "× lang" : "");
  }
  [].forEach.call(document.querySelectorAll("[data-elter] button"), function (b) {
    b.addEventListener("click", function () { E[b.parentNode.getAttribute("data-elter")] = b.textContent; druecke(b.parentNode, b); quad(); });
  });
  quad();
  /* Vom Elterntier zum Welpen: Die richtige Stelle im Bild antippen zeigt den nächsten Schritt */
  [].forEach.call(document.querySelectorAll(".m1-zelle [data-ort]"), function (o) {
    function tipp() {
      var f = document.querySelector(".m1-schritte .pr-schritt.frage"); if (!f) return;
      if (f.getAttribute("data-ok") === o.getAttribute("data-ort")) { $("pr-vor").click(); $("m1-tipp").textContent = "Richtig."; }
      else { o.setAttribute("class", "falsch"); setTimeout(function () { o.removeAttribute("class"); }, 900); $("m1-tipp").textContent = "Noch nicht. Schau genau hin und tippe eine andere Stelle an."; }
    }
    o.addEventListener("click", tipp);
    o.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); e.stopPropagation(); tipp(); } });
  });
});
</script>
"""

WEG = (("Stunde 1", "Spiel", "Das Zuchtbuch"), ("Stunde 2", "Unterricht", "Logbuch, Münzwurf, Mendel kurz"), ("Stunde 3", "Heute", "Vertiefung"), ("Stunde 4", "Unterricht", "Mendels zweite Regel"))
BEGRIFFE = (("reinerbig", "beide Anlagen gleich (KK, ll)"), ("mischerbig", "zwei verschiedene Anlagen (Kl)"), ("dominant", "setzt sich durch (K)"), ("rezessiv", "bleibt versteckt (l)"), ("Genotyp", "die Anlagen (Kl)"), ("Phänotyp", "was man sieht (kurz)"))


def luecken(satz, woerter):
    import re
    n = [0]

    def ersetze(m):
        n[0] += 1
        return R.ziel(m.group(1), "Lücke %d" % n[0])
    return '<p class="m1-regel">%s</p><div class="ub-vorrat">%s</div>' % (re.sub(r"\{(.+?)\}", ersetze, satz), "".join(R.karte(w) for w in woerter)) + R.knoepfe(True)


FOLIEN = [
    titel(R.PHASE, "Mendels erste Regel", "Der Hundezuchtverein, Stunde 3", F.figur("dackel-lang", "Ein Dackel mit langem, rotbraunem Fell liegt auf Steinplatten.", "", "pr-titel-foto")),

    folie("Überblick", kopfzeile("Stunde 3 von 4", 0, "45 Minuten"), "Vertiefung nach dem Zuchtbuch",
          '<ol class="m1-weg">' + "".join('<li%s><b>%s</b><small>%s</small>%s</li>' % (' class="heute"' if w == "Heute" else "", s, w, t) for s, w, t in WEG) + '</ol>'
          '<p class="pr-gross">Heute vertieft ihr, was ihr im Spiel und im Münzwurf begonnen habt.</p>'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Logbuch"), "Was war im Münzwurf?",
          auftrag(1, "<b>Erkläre</b>, wofür Kopf und Zahl in eurem Münzwurf-Modell stehen.", "●○○ E") + auftrag(2, "<b>Nenne</b> ein Ergebnis eures Münzwurfs.", "●○○ D") +
          '<p class="pr-tipp">Logbuch, Feld „Do Now“. Du arbeitest allein und leise. Du darfst dir die Aufgabe vorlesen lassen.</p>' +
          zeig("Abgleich", '<p><b>Kopf</b> = Anlage K (kurzes Fell). <b>Zahl</b> = Anlage l (langes Fell). Zwei Münzen = ein Welpe.</p><p>Zwei verschiedene Anlagen (K und l) ergeben ein kurzhaariges Tier: K setzt sich durch.</p>')),

    folie("Impuls", kopfzeile("Impuls", 2, "alle, erst vermuten"), "Eine Zucht, ein Wurf",
          '<div class="m1-paar">' + F.img("dackel-kurz", "Dackel mit kurzem Fell") + '<p><b>Rüde</b>aus einer Linie, die seit Generationen nur kurzhaarige Welpen hat</p><span class="mal">×</span>' +
          F.img("dackel-lang", "Dackel mit langem Fell") + '<p><b>Hündin</b>aus einer Linie, die seit Generationen nur langhaarige Welpen hat</p></div>'
          '<div class="m1-ab"><div>' + auftrag(1, "<b>Vermute</b>: Wie sehen die 8 Welpen aus? Hebt die Hand.", "●○○ D") + '</div><div class="pr-strich">' +
          "".join('<div class="pr-strich-feld"><button type="button" class="pr-strich-plus"><b>0</b>%s</button><button type="button" class="pr-strich-minus" aria-label="Strich zurück">−</button></div>' % n for n in ("alle kurz", "alle lang", "gemischt", "alle mittellang")) + '</div></div>' +
          zeig("Wurf zeigen", wurf("kurz") + '<div style="font-size:24px"><b>Wurf: 8 Welpen, alle kurzhaarig.</b></div>') + R.nachweis("dackel-kurz", "dackel-lang", "kopf-kurz", STEHT), "pr-dunkel ge-dicht"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Passt das zu unserem Münzwurf?", "Welche Frage stellt sich euch?"]),

    folie("Kartenmodell", kopfzeile("Erarbeitung I", 7, "zu zweit, mit Papierkarten oder hier"), "Prüft es mit Karten",
          '<div class="ge-zwei" style="grid-template-columns:560px minmax(0,1fr);margin-bottom:0"><div class="m1-eltern">' + F.img("kopf-kurz", "Dackel mit kurzem Fell") + '<div>Elter 1<br><b class="m1-karte k">K</b><b class="m1-karte k">K</b></div><span style="font-size:32px">×</span>' +
          F.img("kopf-lang", "Dackel mit langem Fell") + '<div>Elter 2<br><b class="m1-karte">l</b><b class="m1-karte">l</b></div></div><p class="ge-text" style="margin:0"><b>Modell M4:</b> Jeder Welpe bekommt von jedem Elterntier eine Anlage.</p></div>' +
          auftrag(1, "<b>Leite</b> mit dem Modell M4 <b>ab</b>, wie viele der 8 Welpen langes Fell haben. Tippe deine Vorhersage an.", "●●○ E–F") + '<div class="m1-zahlen" id="m1-vor" role="group" aria-label="Vorhersage: Welpen mit langem Fell"></div>' +
          auftrag(2, "<b>Ziehe</b> für jeden Welpen eine Karte von jedem Elter und <b>protokolliere</b> 8-mal.", "●○○ D–E") +
          '<div class="ub-knoepfe" style="margin-top:0"><button type="button" class="knopf voll" id="m1-eins">Welpe ziehen</button><button type="button" class="knopf" id="m1-alle">Alle 8 ziehen</button><button type="button" class="knopf" id="m1-neu">Neu beginnen</button></div>'
          '<ul class="m1-plaetze" id="m1-plaetze" aria-live="polite"></ul><p class="ub-stand" id="m1-erg" role="status">Noch nichts gezogen.</p>' + R.nachweis("kopf-kurz", "kopf-lang"), "ge-dicht"),

    folie("Abgleich", kopfzeile("Abgleich", 0, "alle"), "Das Ergebnis der Karten",
          auftrag(1, "<b>Nennt</b> euer Ergebnis und <b>vergleicht</b> es mit eurer Vorhersage. Was bedeutet das für die Anlage l?") +
          zeig("Ergebnis zeigen", wurf(K + " " + L) + '<div style="margin:6px 0 14px;font-size:24px"><b>Alle Welpen: Kl. Alle kurzhaarig. Alle gleich.</b></div>'
               '<div class="ge-zwei" style="grid-template-columns:1fr 1fr;grid-gap:20px"><div class="ge-text"><h3>Münzwurf (letzte Stunde)</h3><p>Der Zufall entscheidet, ob ein Welpe langes Fell hat.</p></div>'
               '<div class="ge-text"><h3>Kartenmodell (heute)</h3><p>Kein Zufall: Jede Ziehung ergibt K und l. Die Anlagen vermischen sich nicht: Kl ist nicht „halb kurz“.</p></div></div>' + R.nachweis("kopf-kurz")), "ge-dicht"),

    folie("Vom Elterntier zum Welpen", kopfzeile("Sicherung, Schritt für Schritt", 4, "alle, am Board antippen"), "Vom Elterntier zum Welpen",
          R.zwei(weg_bild() + R.nachweis("kopf-kurz", "kopf-lang", "Keimzellen vergrößert gezeichnet"),
                 '<p class="pr-tipp" style="margin:0 0 10px">Tippt auf den Pfeil unten rechts. Dann kommt die erste Frage.</p>' + frage_schritte((
                     ("Eine Keimzelle bekommt nur eine Anlage. Tippe auf eine Anlage, die die Hündin weitergeben kann.", "hl", "Keimzellen:", "Jedes Elterntier gibt in jede Keimzelle nur <b>eine</b> Anlage. Rüde: K. Hündin: l."),
                     ("Ein Welpe bekommt die Keimzelle K vom Rüden. Tippe an: Welche Keimzelle bekommt er von der Hündin?", "kl", "Befruchtung:", "Je eine Keimzelle vom Rüden und von der Hündin verschmelzen. Jeder Welpe bekommt K und l."),
                     ("Alle Welpen haben kurzes Fell. Tippe auf die Anlage, die sich durchsetzt.", "wk", "Merkmal:", "K setzt sich durch (<b>dominant</b>). l bleibt versteckt (<b>rezessiv</b>), ist aber nicht verloren. Alle Welpen sind gleich: <b>uniform</b>."))) +
                 '<p class="ub-stand" id="m1-tipp" role="status"></p>', "650px minmax(0,1fr)"), "ge-dicht", "data-aufbau"),

    folie("Mendels Regel", kopfzeile("Sicherung", 5, "allein, dann alle"), "Mendels erste Regel",
          R.zwei(F.img("erbsen", "Offene Schoten mit runden, grünen Erbsen", "m1-foto").replace("<img", '<img style="width:100%;height:215px;object-fit:cover"') +
                 '<div class="ge-text" style="font-size:19px"><h3>Gregor Mendel, um 1860</h3><p>Eltern: Erbsen, die immer rund sind × Erbsen, die immer runzlig sind (<b>reinerbig</b>).</p><p>Alle Kinder (F1): <b>rund</b>. Keines war halb rund.</p><p>Vertauscht man Vater und Mutter, gilt das genauso.</p></div>' + R.nachweis("erbsen"),
                 '<div data-ablegen>' + auftrag(1, "<b>Formuliere</b> die Regel zuerst in eigenen Worten im Heft.", "●●○ E–F") + auftrag(2, "<b>Ergänze</b> danach die Regel. Zwei Wörter passen nicht.", "●○○ D–E") +
                 luecken("<b>Uniformitätsregel:</b> Kreuzt man zwei {reinerbige} Eltern, die sich in einem Merkmal unterscheiden, dann sind {alle} Nachkommen der {F1} in diesem Merkmal gleich. Sie sind {uniform}.", ("F1", "mischerbige", "uniform", "reinerbige", "P", "alle")) + '</div>', "390px minmax(0,1fr)"), "ge-dicht"),

    folie("Kreuzungsquadrat", kopfzeile("Erarbeitung", 5, "ausprobieren, dann zuordnen"), "Kreuzungsquadrat und Begriffe",
          R.zwei("".join('<p class="m1-wahl" data-elter="%s" role="group" aria-label="%s"><span>%s</span>%s</p>' % (k, n, n, "".join('<button type="button" aria-pressed="%s">%s</button>' % ("true" if w == an else "false", w) for w in ("KK", "Kl", "ll"))) for k, n, an in (("a", "Elter 1", "KK"), ("b", "Elter 2", "ll"))) +
                 '<table class="m1-quad" id="m1-quad" aria-label="Kreuzungsquadrat"></table><p id="m1-sum" aria-live="polite" style="margin:12px 0 0;font-size:22px;line-height:1.4"></p>'
                 '<p class="pr-tipp">Oben: Anlagen von Elter 1. Links: Anlagen von Elter 2. Ändere die Eltern und probiere aus.</p>' + R.nachweis("kopf-kurz", "kopf-lang"),
                 '<div data-ablegen>' + auftrag(1, "<b>Ordne</b> die Begriffe zu. Infoblatt Seite 2 hilft.", "●○○ D–E") + '<div class="ub-vorrat" style="min-height:108px;margin-bottom:8px">' + "".join(R.karte(w) for w in ("Phänotyp", "rezessiv", "reinerbig", "Genotyp", "dominant", "mischerbig")) +
                 '</div><div class="m1-begriffe" data-lese-fest>' + "".join(R.ziel(b, "Begriff für: " + t) + "<span>%s</span>" % t for b, t in BEGRIFFE) + '</div>' + R.knoepfe(True) + '</div>', "500px minmax(0,1fr)"), "ge-dicht"),

    folie("Aufgaben", kopfzeile("Erarbeitung II", 10, "allein, Infoblatt Seite 3"), "Aufgaben",
          auftrag(1, "<b>Beschreibe</b> Mendels Kreuzung aus M1 in zwei Sätzen.", "●○○ E") + auftrag(2, "<b>Erkläre</b> mit dem Kreuzungsquadrat, warum alle Welpen aus KK × ll den Genotyp Kl haben.", "●●○ F") +
          auftrag(3, "<b>Bestimme</b> Genotyp und Phänotyp der F1 aus RR (rund) × rr (runzlig). Rund ist dominant.", "●●● F–G") + '<div style="margin:-2px 0 10px 40px">' + R.wahl([
              ("RR, rund", False, "Nein. RR gibt nur R, rr gibt nur r. Jeder Nachkomme bekommt R und r."), ("Rr, rund", True, "Richtig. Alle F1 sind Rr. R setzt sich durch, also sind alle rund."),
              ("Rr, runzlig", False, "Nein. Rr heißt: R ist da, R ist dominant. Dann sind die Erbsen rund."), ("rr, runzlig", False, "Nein. rr hätte kein R. Aber jeder Nachkomme bekommt ein R vom einen Elter.")]) + '</div>' +
          auftrag(5, "Wer schnell fertig ist: <b>Vergleiche</b> die Regel mit dem Münzwurf. <b>Erkläre</b>, warum der Zufall hier keine Rolle spielt.", "●●● H") +
          '<div class="m1-drei" data-einzeln>' + R.kurz("Schau auf die Folie davor, auf das Kreuzungsquadrat.", "Hilfe 1: Wohin schauen") +
          R.kurz("Schreibe über das Quadrat die Anlagen von KK und links die von ll. Schreibe in jedes Feld die zwei Anlagen, die sich treffen.", "Hilfe 2: Vorgehen") + R.kurz("In jedem Feld steht ______.", "Hilfe 3: Teilergebnis") + '</div>' +
          R.kurz("<b>1</b> Mendel kreuzte runde mit runzligen Erbsen. Alle F1 waren rund. · <b>2</b> KK gibt nur K, ll gibt nur l. In jedes Feld kommt K und l: alle Kl. · <b>3</b> F1: Rr, alle rund.", "Lösungen"), "ge-dicht"),

    folie("Transfer", kopfzeile("Transfer", 6, "zu zweit"), "Passt das zur Regel?",
          '<div class="ge-zwei" style="grid-template-columns:minmax(0,1fr) 260px;grid-gap:20px"><div class="m1-bilder"><figure><img src="../teil-2/img/eltern.jpg" width="900" height="491" alt="Ein kurzhaariger Hund, steht für beide Elterntiere"><figcaption>Beide Elterntiere: kurzhaarig</figcaption></figure>'
          '<figure><img src="../teil-2/img/wurf.jpg" width="900" height="491" alt="Ein Wurf Welpen, ein Welpe hat langes Fell"><figcaption>Im Wurf: ein langhaariger Welpe</figcaption></figure></div>'
          '<div class="ge-text" style="font-size:24px"><h3>Zuchtbuch von Frau Sommer</h3><p>Kann das ein Fehler sein?</p><p style="font-size:16px">Beide Fotos sind KI-Bilder.</p></div></div>' +
          auftrag("4a", "<b>Begründe</b>, welche Voraussetzung der ersten Regel hier nicht erfüllt ist.", "●●● F–G") + auftrag("4b", "<b>Prüfe</b> mit den drei Fragen der Merkkarte (Logbuch Seite 1), ob das ein Fehler im Zuchtbuch sein muss.", "●●● G–H") +
          '<p class="pr-hilfe"><b>Satzbaustein:</b> Die erste Regel gilt nur, wenn die Eltern … sind. Hier sind die Eltern aber …</p>', "ge-dicht"),

    folie("Sicherung", kopfzeile("Sicherung", 6, "alle"), "Was bedeutet das für das Gutachten?",
          auftrag(1, "<b>Prüfe</b> die Aussage „Der Welpe beweist, dass das Zuchtbuch falsch ist“ mit den drei Fragen.", "●●● G–H") + '<div class="m1-drei">' +
          "".join('<div><h3>%s</h3>%s%s</div>' % (f, R.schreib(f, "Eure Antwort …", 150), R.kurz(a, "Antwort zeigen")) for f, a in (("Was folgt daraus?", "Eine Anlage kann versteckt sein (H2 aus Stunde 2)."), ("Was folgt daraus nicht?", "Dass das Zuchtbuch falsch ist."), ("Welche andere Erklärung bleibt?", "Beide Eltern tragen l (Kl)."))) + '</div>' +
          R.kurz("Zwei Welpen mit gleichem Fell können verschiedene Genotypen haben: KK oder Kl.", "Kernsatz zeigen"), "ge-dicht m1-hoch"),

    folie("Merksatz", kopfzeile("Merksatz", 3, "allein, dann alle"), "Merksatz und Ausblick",
          R.FRAGE + '<div data-ablegen>' + auftrag(1, "<b>Ergänze</b> den Merksatz. Schreibe ihn ins Infoblatt (Seite 3). Ein Wort passt nicht.", "●○○ D–E") +
          luecken("Kreuzt man {reinerbige} Eltern mit verschiedenem Merkmal, sind alle Nachkommen der F1 {gleich}. Eine Anlage setzt sich durch: Sie ist {dominant}. Die andere Anlage bleibt versteckt: Sie ist {rezessiv}. Sie ist aber nicht {verloren}.", ("rezessiv", "verloren", "gleich", "dominant", "reinerbige", "gemischt")) + '</div>'
          '<p class="ge-text" style="margin:16px 0 0"><b>Ausblick:</b> Nächste Stunde: Mendels zweite Regel. Danach nutzt ihr beide Regeln im Spiel „Zuchtlabor“.</p>', "ge-dicht"),

    folie("Ich kann", kopfzeile("Reflexion", 1, "allein"), "Ich kann …",
          selbst(("Ich kann <b>beschreiben</b>, wie die F1 aussieht, wenn man zwei reinerbige Eltern kreuzt.", "Ich kann mit dem Kreuzungsquadrat <b>erklären</b>, warum alle Welpen aus KK × ll den Genotyp Kl haben.", "Ich kann <b>begründen</b>, warum ein langhaariger Welpe kein Fehler im Zuchtbuch sein muss.")) +
          '<p class="pr-tipp">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>'),
]

R.zeige("hundezuchtverein/mendel-regel-1", "Mendels erste Regel (Bio 10)", "Präsentation Biologie Klasse 10: Kurzhaar mal Langhaar, Kartenmodell, Keimzellen Schritt für Schritt, Kreuzungsquadrat und die Uniformitätsregel.", FOLIEN, STIL, skript=SKRIPT, direkt=True)
