/* Lernportal – kleine Animationen für Impulse in Präsentationen („Impulsfilm“).
   Gehört zu stunde.js (Folien mit Klasse "on"). Fachinhalte und Bewegungen stehen im HTML/CSS der Stunde, hier nur der Ablauf.

   <div data-film> … </div>
     Bekommt die Klasse "spielt", sobald seine Folie gezeigt wird (Klasse "on"), und verliert sie beim Verlassen.
     Die CSS-Animationen der Stunde hängen an ".spielt" (animation-fill-mode: both).
     Ohne "spielt" muss das CSS den Endzustand zeigen: so sehen Leseansicht, Druck und
     „Bewegung reduzieren“ (prefers-reduced-motion) das fertige Bild.
   <button data-film-neu> im selben data-film: spielt die Animation noch einmal ab.
   <span data-zaehler data-bis="0.4" data-stellen="2" data-start="600" data-dauer="4000">0,40</span>
     Zählt beim Abspielen gleichmäßig von 0 bis data-bis (Komma, data-stellen Nachkommastellen),
     beginnt nach data-start ms und dauert data-dauer ms. Im HTML steht der Endwert.
     Mit data-von="2.5" zählt er ab diesem Wert (auch abwärts, z. B. data-von="100" data-bis="99.94").
   <section class="slide" data-film data-folge> (Standard für jede Impulsfolie, Muster: Allergie-Stunde)
     Auftritt in Folge: Die Inhalte der Folie erscheinen beim Zeigen nacheinander (Bild zuerst, dann Texte, Zahlen, Aussagen).
     Teile sind die Kinder unter Phasenschild, Titel und Minutenangabe. Gibt es nur einen Rahmen (z. B. .split oder .grid2)
     ohne eigenes data-Attribut, zählen dessen Kinder. Eigene Reihenfolge: data-teil="1", "2" … an den Teilen.
     Die Folge dauert höchstens etwa 4 Sekunden. Lösungskästen (.lsg-box, .lz-box) und ausgeblendete Teile bleiben außen vor.
     Ohne "spielt" (Leseansicht, Druck, prefers-reduced-motion) steht das Endbild. Aussehen: Block „Bewegung“ in praesentation-design.css. */
(function () {
  "use strict";
  var ruhig = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function zahl(z, wert) {
    var st = +z.getAttribute("data-stellen") || 0;
    z.textContent = wert.toFixed(st).replace(".", ",");
  }
  function zaehlen(film) {
    [].forEach.call(film.querySelectorAll("[data-zaehler]"), function (z) {
      var von = +z.getAttribute("data-von") || 0, bis = +z.getAttribute("data-bis") || 0, start = +z.getAttribute("data-start") || 0, dauer = +z.getAttribute("data-dauer") || 1000;
      var lauf = (z._lauf || 0) + 1, t0 = null; z._lauf = lauf;
      zahl(z, von);
      function tick(t) {
        if (z._lauf !== lauf) return;              // neu gestartet oder angehalten
        if (t0 === null) t0 = t;
        var p = Math.min(1, Math.max(0, (t - t0 - start) / dauer));
        zahl(z, von + (bis - von) * p);
        if (p < 1) requestAnimationFrame(tick);
      }
      requestAnimationFrame(tick);
    });
  }
  function stopp(film) {
    film.classList.remove("spielt");
    [].forEach.call(film.querySelectorAll("[data-zaehler]"), function (z) {
      z._lauf = (z._lauf || 0) + 1; zahl(z, +z.getAttribute("data-bis") || 0);
    });
  }
  function spielen(film) {
    if (ruhig || document.documentElement.classList.contains("lp-lesen")) { stopp(film); return; }
    film.classList.remove("spielt");
    void film.offsetWidth;                          // Neustart der CSS-Animation erzwingen
    film.classList.add("spielt");
    zaehlen(film);
  }

  /* Auftritt in Folge: Teile bestimmen und Verzögerung (--lp-d) setzen */
  var KOPF = /^(H1|H2|SCRIPT|STYLE|TEMPLATE)$/, AUSSEN = ["phase", "badge", "lsg-box", "lz-box", "hidden", "hide", "tp-frage", "qfb", "fb"];
  function zaehlt(e) {
    if (KOPF.test(e.tagName) || e.hidden) return false;
    for (var i = 0; i < AUSSEN.length; i++) if (e.classList.contains(AUSSEN[i])) return false;
    return true;
  }
  function eigeneDaten(e) {
    for (var i = 0; i < e.attributes.length; i++) if (/^data-/.test(e.attributes[i].name)) return true;
    return false;
  }
  function teile(film) {
    var t = [].filter.call(film.children, zaehlt), tiefe = 0;
    while (t.length === 1 && tiefe < 2 && !eigeneDaten(t[0])) {
      var k = [].filter.call(t[0].children, zaehlt);
      if (k.length < 2) break;
      t = k; tiefe++;
    }
    return t;
  }
  function folge(film) {
    var t = teile(film);
    if (t.some(function (e) { return e.hasAttribute("data-teil"); }))
      t.sort(function (a, b) { return (+a.getAttribute("data-teil") || 99) - (+b.getAttribute("data-teil") || 99); });
    var abstand = t.length > 1 ? Math.min(0.9, 3.2 / (t.length - 1)) : 0;
    t.forEach(function (e, i) { e.classList.add("lp-auftritt"); e.style.setProperty("--lp-d", (0.3 + i * abstand).toFixed(2) + "s"); });
  }
  [].forEach.call(document.querySelectorAll("[data-film][data-folge]"), folge);

  [].forEach.call(document.querySelectorAll("[data-film]"), function (film) {
    var folie = film.closest(".slide");
    var knopf = film.querySelector("[data-film-neu]");
    if (knopf) {
      if (ruhig) knopf.hidden = true;
      knopf.addEventListener("click", function () { spielen(film); });
    }
    if (!folie) { spielen(film); return; }
    var war = folie.classList.contains("on");
    if (war) spielen(film);
    new MutationObserver(function () {
      var ist = folie.classList.contains("on");
      if (ist && !war) spielen(film); else if (!ist && war) stopp(film);
      war = ist;
    }).observe(folie, { attributes: true, attributeFilter: ["class"] });
  });
})();
