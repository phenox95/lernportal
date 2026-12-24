#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 10, Genetik, Hundezuchtverein Stunde 4 „Mendels zweite Regel“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, wort, fragenfeld, selbst, titel, folie  # noqa: E402

STIL = """
/* Wurf: Welpen kommen nacheinander. Grundzustand = alle da */
.me-wurf { display: -webkit-flex; display: flex; margin: 0 0 14px; padding: 0; list-style: none; }
.me-wurf li { min-width: 0; -webkit-flex: 1 1 0; flex: 1 1 0; margin-left: 10px; text-align: center; font-size: 19px; line-height: 1.5; }
.me-wurf li:first-child { margin-left: 0; }
.me-wurf img { display: block; width: 100%; height: auto; }
.pr-film-an .me-wurf li { -webkit-animation: me-rein .5s ease-out both; animation: me-rein .5s ease-out both; }
@-webkit-keyframes me-rein { from { opacity: 0; -webkit-transform: translateY(16px); } to { opacity: 1; -webkit-transform: none; } }
@keyframes me-rein { from { opacity: 0; transform: translateY(16px); } to { opacity: 1; transform: none; } }
.me-zitate { display: grid; grid-template-columns: 3fr 2fr; grid-gap: 20px; margin: 0 0 14px; }
.me-zitate .ge-text { font-size: 22px; }
.me-abst { display: grid; grid-template-columns: 250px minmax(0, 1fr); grid-gap: 24px; -webkit-align-items: center; align-items: center; }
.me-abst .pr-strich { margin: 0; }
.me-abst .pr-strich-plus { min-height: 84px; padding: 8px 16px; font-size: 22px; background: rgba(255, 255, 255, .12); color: var(--color-tinte-kopf); }
.me-abst .pr-strich-plus b { font-size: 36px; }
.me-abst .pr-strich-minus { color: var(--color-tinte-kopf); }
.me-quadrat { border-collapse: separate; border-spacing: 8px; }
.me-quadrat td, .me-quadrat th { padding: 0; font-size: 19px; font-weight: 400; text-align: center; color: var(--color-muted); }
.me-quadrat .ub-ziel { display: -webkit-flex; display: flex; -webkit-align-items: center; align-items: center; -webkit-justify-content: center; justify-content: center; width: 128px; height: 72px; }
.me-quadrat .keim .ub-ziel { width: 92px; margin: 0 auto; }
.me-ueb .ub-karte { font-size: 28px; padding: 4px 18px; }
.me-ueb .ub-vorrat { min-height: 116px; }
.me-verh { margin: 0 0 14px; font-size: 26px; line-height: 2.5; }
.me-verh .ub-ziel { display: inline-block; vertical-align: middle; width: 68px; height: 58px; text-align: center; }
.me-verh .ub-karte { padding: 3px 18px; line-height: 1.4; }
.me-sim { display: grid; grid-template-columns: minmax(0, 1fr) 400px; grid-gap: 28px; }
.me-eltern { display: -webkit-flex; display: flex; -webkit-align-items: center; align-items: center; margin: 0 0 8px; font-size: 18px; line-height: 1.3; }
.me-eltern img { display: block; width: 84px; height: 84px; }
.me-eltern b { margin: 0 14px 0 10px; font-size: 28px; }
.me-zahlen button { width: 50px; min-height: 46px; margin: 0 7px 0 0; border: 2px solid var(--color-ink); border-radius: 0; background: var(--color-paper); font: inherit; font-size: 22px; color: var(--color-ink); cursor: pointer; }
.me-zahlen button[aria-pressed="true"] { background: var(--color-ink); color: var(--color-paper); }
.me-klein { display: -webkit-flex; display: flex; min-height: 128px; margin: 8px 0 0; padding: 0; list-style: none; }
.me-klein li { width: 74px; margin-right: 8px; font-size: 16px; line-height: 1.25; text-align: center; }
.me-klein li b { display: block; font-size: 20px; color: var(--color-ink); }
.me-klein img { display: block; width: 74px; height: 74px; }
.me-klein .leer { height: 70px; border: 2px dashed var(--color-rule-2); }
.me-klein li.neu { -webkit-animation: me-rein .4s ease-out both; animation: me-rein .4s ease-out both; }
.me-balken { display: grid; grid-template-columns: 78px minmax(0, 1fr) 52px; grid-gap: 10px; -webkit-align-items: center; align-items: center; margin: 6px 0; font-size: 20px; }
.me-balken i { display: block; height: 26px; width: 0; box-sizing: border-box; background: #16181A; -webkit-transition: width .4s ease; transition: width .4s ease; }
@media (max-width: 40em) { .me-wurf li { margin-left: 4px; font-size: 12px; } }
.me-balken i.w { background: #FBF7EE; border: 2px solid var(--color-ink); }
.me-gen { display: grid; grid-template-columns: 250px 34px 250px 34px minmax(0, 1fr); -webkit-align-items: center; align-items: center; }
.me-gen > div { padding: 8px 10px; background: var(--color-paper-2); font-size: 21px; line-height: 1.35; text-align: center; min-height: 176px; box-sizing: border-box; }
.me-gen b.t { display: block; font-size: 26px; color: var(--color-ink); }
.me-gen > span { text-align: center; font-size: 30px; color: var(--color-accent); }
.me-gen img { width: 74px; height: 74px; margin: 6px 3px 0; display: inline-block; }
.me-gen .pr-schritt.an { display: block; }
.me-gen > .pr-schritt { font-size: 21px; margin: 0; }
.me-er1 .pr-auftrag { font-size: 20px; margin-bottom: 7px; }
.me-er1 .pr-loesung > p { font-size: 17px; line-height: 1.32; padding: 8px 12px; }
.me-regel + .me-regel { margin-top: 12px !important; }
.me-regel { margin: 12px 0 0; padding: 10px 18px; background: var(--color-paper-3); font-size: 23px; line-height: 1.35; }
.me-hilfen { display: grid; grid-template-columns: 1fr 1fr 1fr; grid-gap: 18px; }
.me-hilfen .pr-loesung { margin-top: 6px !important; }
@media (prefers-reduced-motion: reduce) { .me-wurf li, .me-klein li.neu { -webkit-animation: none !important; animation: none !important; } .me-balken i { -webkit-transition: none; transition: none; } }
"""
FARBEN = {"s": ("welpe-schwarz", "schwarz"), "w": ("welpe-weiss", "weiß")}


def welpe(f, i):
    b, t = FARBEN[f]
    return '<li style="-webkit-animation-delay:%.2fs;animation-delay:%.2fs">%s%s</li>' % (1 + i * .45, 1 + i * .45, R.FOTOS.img(b, "Welpe, " + t), t)


def bluete(f):
    return R.FOTOS.img("erbse-violett" if f == "v" else "erbse-weiss", "Erbsenblüte, " + ("violett" if f == "v" else "weiß"))


QUADRAT = ('<table class="me-quadrat" aria-label="Kreuzungsquadrat zum Ausfüllen"><tr><th></th><th scope="col">Spermienzelle</th><th scope="col">Spermienzelle</th></tr>'
           '<tr class="keim"><th></th><td>' + R.ziel("A", "Spermienzelle 1") + '</td><td>' + R.ziel("a", "Spermienzelle 2") + '</td></tr>'
           '<tr><td class="keim">' + R.ziel("A", "Eizelle 1") + '</td><td>' + R.ziel("AA", "Feld oben links") + '</td><td>' + R.ziel("Aa", "Feld oben rechts") + '</td></tr>'
           '<tr><td class="keim">' + R.ziel("a", "Eizelle 2") + '</td><td>' + R.ziel("Aa", "Feld unten links") + '</td><td>' + R.ziel("aa", "Feld unten rechts") + '</td></tr></table>')


def kleine(n):
    return R.ziel(n, "Zahl im Verhältnis")


SKRIPT = """<script>
/* Simulation Aa × Aa: Jeder Welpe bekommt von jedem Elterntier zufällig A oder a */
document.addEventListener("DOMContentLoaded", function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  var vor = $("me-vor"), wurf = $("me-wurf"), erg = $("me-erg"), pred = null, S = 0, W = 0, reihe = [], k, i;
  function zieh() { var a = Math.random() < .5 ? "A" : "a", b = Math.random() < .5 ? "A" : "a"; return a === "a" && b === "A" ? "Aa" : a + b; }
  function leer() { wurf.innerHTML = ""; for (i = 0; i < 8; i++) wurf.innerHTML += '<li><div class="leer"></div></li>'; }
  function stat() {
    var n = S + W; $("me-ns").textContent = S; $("me-nw").textContent = W;
    $("me-bs").style.width = (n ? S / n * 100 : 0) + "%"; $("me-bw").style.width = (n ? W / n * 100 : 0) + "%";
    $("me-anteil").textContent = n ? "schwarz : weiß ≈ " + (W ? (S / W).toFixed(1).replace(".", ",") : "–") + " : 1" : "–";
    $("me-reihe").textContent = reihe.length ? reihe.slice(-6).join(" · ") : "–";
  }
  function text(t) { erg.textContent = t || (pred === null ? "Noch kein Wurf." : "Vermutung: " + pred + " von 8 weiß. Jetzt einen Wurf geboren werden lassen."); }
  for (k = 0; k <= 8; k++) (function (k) {
    var b = document.createElement("button"); b.type = "button"; b.textContent = k; b.setAttribute("aria-pressed", "false"); b.setAttribute("aria-label", k + " weiße Welpen");
    b.addEventListener("click", function () { pred = k; for (var j = 0; j < vor.children.length; j++) vor.children[j].setAttribute("aria-pressed", vor.children[j] === b ? "true" : "false"); text(); });
    vor.appendChild(b);
  })(k);
  $("me-eins").addEventListener("click", function () {
    var s = 0, w = 0, h = "";
    for (i = 0; i < 8; i++) {
      var g = zieh(), weiss = g === "aa"; if (weiss) w++; else s++;
      h += '<li class="neu" style="-webkit-animation-delay:' + i * .12 + 's;animation-delay:' + i * .12 + 's"><img src="../../../bilder/welpe-' + (weiss ? "weiss" : "schwarz") + '.webp" alt="" width="74" height="74"><b>' + g + "</b>" + (weiss ? "weiß" : "schwarz") + "</li>";
    }
    wurf.innerHTML = h; S += s; W += w; reihe.push(s + " : " + w); stat();
    text("Dieser Wurf: " + s + " schwarz, " + w + " weiß." + (pred !== null ? (w === pred ? " Genau wie vermutet." : " Vermutet waren " + pred + " weiße.") : "") + (s === 6 && w === 2 ? " Wie bei Jana." : ""));
  });
  $("me-hundert").addEventListener("click", function () {
    var s = 0, w = 0; for (i = 0; i < 100; i++) if (zieh() === "aa") w++; else s++;
    S += s; W += w; stat(); text("100 Welpen dazu: " + s + " schwarz, " + w + " weiß. Je mehr Welpen, desto näher an 3 : 1.");
  });
  $("me-neu").addEventListener("click", function () { S = W = 0; reihe = []; leer(); stat(); text(); });
  leer(); stat();
});
</script>
"""

FOLIEN = [
    titel(R.PHASE, "Mendels zweite Regel", "Der Hundezuchtverein, Stunde 4", R.FOTOS.figur("labradore", "Ein schwarzer und ein weißer junger Labrador beschnuppern sich auf einer Wiese.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Richtig oder falsch?",
          '<p class="pr-tipp" style="margin:0 0 6px;font-size:21px">Schreibe ins Heft: A richtig oder falsch, B …, C …, D … Danach gleichen wir hier ab.</p>' + R.aussagen([
              ("A · Die Eltern in der P-Generation sind reinerbig.", True, "Richtig: Beide Elterntiere haben zwei gleiche Anlagen (KK und ll)."),
              ("B · In der F1 sehen alle Nachkommen gleich aus.", True, "Richtig: Das ist die 1. Regel (uniform)."),
              ("C · Alle Nachkommen der F1 sind reinerbig.", False, "Falsch: Die F1 ist mischerbig (Kl). Sie hat zwei verschiedene Anlagen."),
              ("D · Die versteckte Anlage geht in der F1 verloren.", False, "Falsch: Die Anlage l ist in der F1 noch da. Man sieht sie nur nicht.")], False), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Janas nächster Wurf",
          '<div class="me-zitate"><div class="ge-text"><p><b>Züchterin Jana</b><br>„Ich habe zwei schwarze Welpen aus meinem ersten Wurf gekreuzt. Im neuen Wurf sind 6 schwarze und 2 weiße Welpen. Weiß kann gar nicht mehr vorkommen, alle Eltern sind schwarz.“</p></div>'
          '<div class="ge-text"><p><b>Züchter Tom</b><br>„Doch. Das habe ich erwartet.“</p><button type="button" class="knopf" data-film-neu style="margin:0">Wurf noch einmal ansehen</button></div></div>'
          '<ul class="me-wurf" aria-label="Janas neuer Wurf">' + "".join(welpe(f, i) for i, f in enumerate("ssswssws")) + '</ul>'
          '<div class="me-abst"><p class="pr-gross" style="margin:0;font-size:26px"><b>Wer hat recht?</b><br>Stimmt ab.</p><div class="pr-strich">' +
          "".join('<div class="pr-strich-feld"><button type="button" class="pr-strich-plus"><b>0</b>%s</button><button type="button" class="pr-strich-minus" aria-label="Strich zurück">−</button></div>' % n for n in ("Jana", "Tom", "weiß nicht")) + '</div></div>' +
          R.nachweis("welpe-schwarz", "welpe-weiss", "Vereinfachtes Modell: ein Merkmal, schwarz ist dominant. Echtes Hundefell wird von mehreren Genen bestimmt."), "pr-dunkel ge-dicht", "data-film"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch an Janas Wurf?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 12, "allein, dann zu zweit, Arbeitsblatt"), "Mendels Erbsen in der F2",
          R.zwei('<p class="pr-tipp" style="margin:0 0 10px;font-size:21px;color:var(--color-ink)"><b>Lies</b> Buch S. 118 ab „MENDEL vermutete“ und Abb. 03 und 04. Markiere je Absatz 1–2 Schlüsselwörter.</p>' +
                 auftrag(1, "<b>Erstelle</b> das Kreuzungsquadrat für die F1-Pflanzen (Aa × Aa). Trage zuerst die Geschlechtszellen ein, dann die vier Kombinationen. (A = violett, a = weiß)", "●●○ F") +
                 auftrag(2, "<b>Gib</b> das Verhältnis der Genotypen und der Phänotypen in der F2 <b>an</b>.", "●●○ F") +
                 auftrag(3, "<b>Erkläre</b>, weshalb in der F2 wieder weiße Blüten auftreten, obwohl die F1 nur violett blühte.", "●●○ F") +
                 auftrag(4, "Wer schnell fertig ist: <b>Erstelle</b> das Kreuzungsquadrat für Janas Welpen (A = schwarz, a = weiß) und <b>begründe</b>, ob Janas Wurf dazu passt.", "●●● G"),
                 '<div style="display:grid;grid-template-columns:1fr 1fr;grid-gap:10px">' + bluete("v") .replace("<img", '<img style="width:100%;height:auto"') + bluete("w").replace("<img", '<img style="width:100%;height:auto"') + '</div><p class="pr-tipp">Blüten der Erbse, violett und weiß</p>' + R.nachweis("erbse-violett", "erbse-weiss"), "minmax(0,1fr) 340px") +
          '<div class="me-hilfen">' + R.kurz("Al-lel · ho-mo-zy-got · he-te-ro-zy-got · Ge-schlechts-zel-le · Kreu-zungs-qua-drat · do-mi-nant · re-zes-siv", "Hilfe 1: Wörter") +
          R.kurz("Eine Pflanze Aa bildet zwei Sorten Geschlechtszellen: A und a. Schreibe A und a über das Quadrat und A und a links daneben. In jedes Feld kommen die zwei Allele, die sich treffen.", "Hilfe 2: Vorgehen") +
          R.kurz("Jede Geschlechtszelle enthält nur ein Allel. · Weiß tritt wieder auf, weil zwei Geschlechtszellen mit a zusammentreffen können: aa.", "Hilfe 3: Satzbausteine") + '</div>', "ge-dicht me-er1"),

    folie("Sicherung 1", kopfzeile("Sicherung, Aufgaben 1 und 2", 4, "alle, ziehen oder antippen"), "Das Kreuzungsquadrat Aa × Aa",
          R.FRAGE.replace("-12px", "-8px") + R.zwei('<div data-ablegen class="me-ueb">' + QUADRAT + '<p class="pr-tipp" style="margin:2px 0 0;font-size:18px">Links: Eizellen. Das dominante Allel A steht immer zuerst.</p><div class="ub-vorrat" style="min-height:62px">' +
                 "".join(R.karte(x) for x in ("Aa", "a", "AA", "A", "aa", "a", "Aa", "A")) + '</div>' + R.knoepfe(True) + '</div>',
                 '<div data-ablegen class="me-ueb"><p class="me-verh"><b>Genotypen</b><br>AA : Aa : aa = ' + kleine("1") + " : " + kleine("2") + " : " + kleine("1") + '<br><b>Phänotypen</b><br>violett : weiß = ' + kleine("3") + " : " + kleine("1") + '</p>'
                 '<div class="ub-vorrat" style="min-height:62px">' + "".join(R.karte(x) for x in "213411") + '</div>' + R.knoepfe(True) + '</div>', "590px minmax(0,1fr)"), "ge-dicht"),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 6, "zu zweit, dann alle"), "Janas Wurf im Modell",
          '<div class="me-sim"><div><div class="me-eltern">' + R.FOTOS.img("welpe-schwarz", "Schwarzer Hund") + '<b>Aa</b><b>×</b>' + R.FOTOS.img("welpe-schwarz", "Schwarzer Hund") + '<b>Aa</b><span>Jeder Welpe bekommt von jedem Elterntier zufällig A oder a, wie beim Münzwurf aus Stunde 2.</span></div>' +
          auftrag(1, "<b>Vermute</b>: Wie viele von 8 Welpen sind weiß?", "●○○ E") + '<div class="me-zahlen" id="me-vor" role="group" aria-label="Vermutung: weiße Welpen von 8" style="margin:-4px 0 10px 40px"></div>' +
          auftrag(2, "<b>Vergleiche</b> fünf Würfe mit deiner Vermutung und mit Janas Wurf.", "●●○ F") +
          '<div class="ub-knoepfe" style="margin-top:0"><button type="button" class="knopf voll" id="me-eins">Wurf mit 8 Welpen</button><button type="button" class="knopf" id="me-hundert">100 Welpen auf einmal</button><button type="button" class="knopf" id="me-neu">Neu beginnen</button></div>'
          '<ul class="me-klein" id="me-wurf"></ul><p class="ub-stand" id="me-erg" role="status">Noch kein Wurf.</p></div>'
          '<div class="ge-text"><h3>Alle Welpen bisher</h3><div class="me-balken" data-lese-fest><span>schwarz</span><i id="me-bs"></i><b id="me-ns">0</b></div><div class="me-balken" data-lese-fest><span>weiß</span><i class="w" id="me-bw"></i><b id="me-nw">0</b></div>'
          '<p style="font-size:23px"><b id="me-anteil">–</b></p><p>Würfe bisher (schwarz : weiß):<br><span id="me-reihe">–</span></p><p style="font-size:16px">Simuliert mit Zufallszahlen auf diesem Gerät.</p>' +
          auftrag(3, "<b>Begründe</b>, warum ein einzelner Wurf von 3 : 1 abweichen kann und Janas 6 : 2 trotzdem zur Regel passt.", "●●● G") + '</div></div>' + R.nachweis("welpe-schwarz", "welpe-weiss"), "ge-dicht"),

    folie("Sicherung 2", kopfzeile("Sicherung", 4, "alle, ins Heft"), "Von P bis F2",
          '<div class="me-gen"><div><b class="t">P</b>AA × aa<br>' + bluete("v") + bluete("w") + '<br>violett × weiß</div><span>→</span>'
          '<div class="pr-schritt" data-s="1"><b class="t">F1</b>Aa<br>' + bluete("v") + '<br>alle violett</div><span>→</span>'
          '<div class="pr-schritt" data-s="3"><b class="t">F2 (F1 × F1)</b>AA · Aa · Aa · aa<br>' + bluete("v") * 3 + bluete("w") + '<br>3 violett : 1 weiß</div></div>'
          '<p class="me-regel pr-schritt" data-s="2"><b>1. Regel (P → F1):</b> Die Nachkommen sind einheitlich (uniform).</p>'
          '<p class="me-regel pr-schritt" data-s="4"><b>2. Regel (F1 × F1 → F2):</b> Die Nachkommen spalten auf. Phänotypen 3 : 1, Genotypen 1 : 2 : 1.</p>'
          '<p class="me-regel pr-schritt" data-s="5"><b>Janas Welpen</b> sind mischerbig (Aa). Sie tragen die Anlage für weiß. <b>Tom hat recht:</b> Weiße Welpen sind zu erwarten, etwa 1 von 4. Ein einzelner Wurf kann davon abweichen.</p>'
          + R.nachweis("erbse-violett", "erbse-weiss", "Vermutet vor jedem Schritt, was als Nächstes kommt."), "ge-dicht", "data-aufbau data-einfach"),

    folie("Exit-Ticket", kopfzeile("Exit-Ticket", 3, "allein, ins Heft"), "Die 2. Regel in einem Satz",
          auftrag(1, "<b>Formuliere</b> die 2. Regel in einem Satz mit „<b>Wenn …, dann …</b>“. Benutze die Wörter:", "●●○ F") + wort(["F1", "untereinander kreuzen", "F2", "3 : 1"]) +
          R.schreib("Die 2. Regel mit Wenn und dann", "Wenn man …, dann …", 84) + '<div style="height:18px"></div>' +
          selbst(("Ich kann ein Kreuzungsquadrat für Aa × Aa <b>erstellen</b>.", "Ich kann <b>erklären</b>, warum in der F2 das rezessive Merkmal wieder auftritt.")) + '<p class="pr-tipp">Das ist nur für dich.</p>', "ge-dicht"),
]

R.zeige("hundezuchtverein/mendel-regel-2", "Mendels zweite Regel (Bio 10)", "Präsentation Biologie Klasse 10: Janas Wurf mit weißen Welpen, Kreuzungsquadrat Aa × Aa, Wurf-Simulation und die 2. Regel.", FOLIEN, STIL, skript=SKRIPT)
