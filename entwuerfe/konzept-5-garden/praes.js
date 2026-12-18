/* Präsentation im Garden-Stil: Folien 1280 × 720, auf das Board skaliert.
   Weiter: Pfeiltasten, Bild-Tasten (Presenter), Leertaste, Wischen, Pfeil-Knöpfe.
   Aufbau-Folien (data-aufbau) gehen erst ihre Schritte durch. Eingaben bleiben auf diesem Gerät (localStorage). */
(function () {
  "use strict";
  var stage = document.getElementById("pr-stage"), folien = stage.querySelectorAll(".pr-folie");
  var nummer = document.getElementById("pr-nummer"), balken = document.getElementById("pr-fortschritt"), uhr = document.getElementById("pr-uhr");
  var ruhig = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var SPEICHER = "garden-praes-allergie", nr = 0, daten = {};
  try { daten = JSON.parse(localStorage.getItem(SPEICHER) || "{}") || {}; } catch (x) { daten = {}; }
  function sichern() { try { localStorage.setItem(SPEICHER, JSON.stringify(daten)); } catch (x) {} }
  function tf(el, w) { el.style.webkitTransform = w; el.style.transform = w; }

  function skalieren() {
    var leiste = 72, s = Math.min(window.innerWidth / 1280, (window.innerHeight - leiste) / 720);
    var x = (window.innerWidth - 1280 * s) / 2, y = Math.max(0, (window.innerHeight - leiste - 720 * s) / 2);
    tf(stage, "translate(" + x + "px," + y + "px) scale(" + s + ")");
  }
  window.addEventListener("resize", skalieren);
  skalieren();

  /* ---------- Folienwechsel ---------- */
  function zeige(n) {
    if (n < 0 || n >= folien.length) return;
    folien[nr].className = folien[nr].className.replace(/ an\b/g, "");
    nr = n;
    folien[nr].className += " an";
    nummer.textContent = (nr + 1) + " von " + folien.length;
    tf(balken, "scaleX(" + ((nr + 1) / folien.length) + ")");
    if (folien[nr].hasAttribute("data-film")) film(folien[nr]);
    if (folien[nr].querySelector("[data-leitfrage]")) leitfrageZeigen();
    try { history.replaceState(null, "", "#" + (nr + 1)); } catch (x) {}
  }
  for (var a = 0; a < folien.length; a++) if (folien[a].hasAttribute("data-aufbau")) folien[a].setAttribute("data-takt", "0");
  function taktVon(f) { return Number(f.getAttribute("data-takt") || 0); }
  function weiter() {
    var f = folien[nr];
    if (f.hasAttribute("data-aufbau")) { var t = taktVon(f); if (t < f.querySelectorAll(".pr-schritt").length * 2) { setzeTakt(f, t + 1); return; } }
    zeige(nr + 1);
  }
  function zurueck() {
    var f = folien[nr];
    if (f.hasAttribute("data-aufbau")) { var t = taktVon(f); if (t > 0) { setzeTakt(f, t - 1); return; } }
    zeige(nr - 1);
  }
  function setzeTakt(f, t) {
    f.setAttribute("data-takt", String(t));
    var schritte = f.querySelectorAll(".pr-schritt");
    for (var i = 0; i < schritte.length; i++) {
      var an = t >= 2 * i + 2, frage = t === 2 * i + 1;
      schritte[i].className = "pr-schritt" + (an ? " an" : (frage ? " frage" : ""));
      var g = f.querySelector('.pr-s[data-s="' + (i + 1) + '"]');
      if (g) g.setAttribute("class", g.getAttribute("class").replace(/ an\b/g, "") + (an ? " an" : ""));
    }
    f.setAttribute("data-stand", String(Math.floor(t / 2)));
  }
  document.getElementById("pr-vor").addEventListener("click", weiter);
  document.getElementById("pr-zur").addEventListener("click", zurueck);
  document.addEventListener("keydown", function (ev) {
    var z = ev.target;
    if (z && (z.tagName === "INPUT" || z.isContentEditable)) return;
    var k = ev.key;
    if ((k === " " || k === "Spacebar") && z && (z.tagName === "BUTTON" || z.tagName === "SUMMARY" || z.tagName === "A")) return;
    if (k === "ArrowRight" || k === "PageDown" || k === " " || k === "Spacebar") { ev.preventDefault(); weiter(); }
    else if (k === "ArrowLeft" || k === "PageUp") { ev.preventDefault(); zurueck(); }
  });
  var x0 = null;
  stage.addEventListener("touchstart", function (ev) { x0 = ev.touches[0].clientX; }, { passive: true });
  stage.addEventListener("touchend", function (ev) {
    if (x0 === null) return; var dx = ev.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 80) { if (dx < 0) weiter(); else zurueck(); }
  });

  /* ---------- Uhr: Minutenangabe antippen ---------- */
  var tick = null;
  function uhrStart(min) {
    clearInterval(tick); var ende = Date.now() + min * 60000;
    function z() {
      var r = Math.max(0, Math.round((ende - Date.now()) / 1000));
      uhr.textContent = Math.floor(r / 60) + ":" + ("0" + (r % 60)).slice(-2);
      uhr.className = "pr-uhr" + (r === 0 ? " um" : "");
      if (r === 0) clearInterval(tick);
    }
    z(); tick = setInterval(z, 1000);
  }
  var zeiten = document.querySelectorAll(".pr-zeit");
  for (var i = 0; i < zeiten.length; i++) zeiten[i].addEventListener("click", function () { uhrStart(Number(this.getAttribute("data-min"))); });

  /* ---------- Impulsfilm: Pollen fliegen, Zähler läuft, Balken wachsen ---------- */
  function film(f) {
    var z = f.querySelector("[data-zaehler]"), bis = Number(z.getAttribute("data-bis"));
    f.className = f.className.replace(/ pr-film-an\b/g, "");
    if (ruhig) { z.textContent = bis; return; }
    void f.offsetWidth;
    f.className += " pr-film-an";
    var t0 = null;
    function schritt(t) {
      if (t0 === null) t0 = t;
      var p = Math.min(1, Math.max(0, (t - t0 - 300) / 4500));
      z.textContent = Math.round(bis * (1 - Math.pow(1 - p, 3)));
      if (p < 1 && f.className.indexOf(" an") >= 0) requestAnimationFrame(schritt);
    }
    if (window.requestAnimationFrame) requestAnimationFrame(schritt); else z.textContent = bis;
  }
  var neu = document.querySelector("[data-film-neu]");
  if (neu) neu.addEventListener("click", function () { film(document.querySelector("[data-film]")); });

  /* ---------- Fragenfeld ---------- */
  var feld = document.querySelector("[data-fragenfeld]");
  if (feld) {
    var imp = feld.querySelector("[data-impulse]"), impulse = imp.getAttribute("data-impulse").split("|"), ii = 0;
    feld.querySelector("[data-impuls-weiter]").addEventListener("click", function () { ii = (ii + 1) % impulse.length; imp.textContent = impulse[ii]; });
    var liste = feld.querySelector("[data-fragen]"), form = feld.querySelector("[data-frage-form]"), ein = form.querySelector("input");
    daten.fragen = daten.fragen || [];
    function malen() {
      liste.innerHTML = "";
      for (var i = 0; i < daten.fragen.length; i++) {
        var li = document.createElement("li"), b = document.createElement("button");
        b.type = "button"; b.textContent = daten.fragen[i]; b.setAttribute("aria-pressed", daten.leitfrage === daten.fragen[i] ? "true" : "false");
        b.addEventListener("click", function () { daten.leitfrage = this.textContent; sichern(); malen(); });
        li.appendChild(b); liste.appendChild(li);
      }
    }
    form.addEventListener("submit", function (ev) {
      ev.preventDefault(); var t = ein.value.trim(); if (!t) return;
      daten.fragen.push(t); if (daten.fragen.length === 1) daten.leitfrage = t; ein.value = ""; sichern(); malen();
    });
    malen();
  }
  function leitfrageZeigen() { var el = document.querySelector("[data-leitfrage]"); if (daten.leitfrage) el.textContent = daten.leitfrage; }

  /* ---------- Strichliste und Selbsteinschätzung ---------- */
  var felder = document.querySelectorAll(".pr-strich-feld");
  for (i = 0; i < felder.length; i++) (function (f) {
    var b = f.querySelector("b");
    f.querySelector(".pr-strich-plus").addEventListener("click", function () { b.textContent = Number(b.textContent) + 1; });
    f.querySelector(".pr-strich-minus").addEventListener("click", function () { b.textContent = Math.max(0, Number(b.textContent) - 1); });
  })(felder[i]);
  var gruppen = document.querySelectorAll(".pr-selbst-wahl");
  for (i = 0; i < gruppen.length; i++) (function (g) {
    var k = g.querySelectorAll("button");
    for (var j = 0; j < k.length; j++) k[j].addEventListener("click", function () { for (var m = 0; m < k.length; m++) k[m].setAttribute("aria-pressed", k[m] === this ? "true" : "false"); });
  })(gruppen[i]);

  // Beschriften: Wort antippen, dann das Feld. Ein volles Feld antippen leert es.
  var bs = document.querySelector("[data-beschriften]");
  if (bs) {
    var woerter = bs.querySelectorAll(".pr-bs-wort"), bsFelder = bs.querySelectorAll(".pr-bs-feld"), gewaehlt = null;
    function wortKnopf(w) { for (var q = 0; q < woerter.length; q++) if (woerter[q].getAttribute("data-wort") === w) return woerter[q]; return null; }
    function wahl(b) {
      gewaehlt = (gewaehlt === b) ? null : b;
      for (var q = 0; q < woerter.length; q++) woerter[q].setAttribute("aria-pressed", woerter[q] === gewaehlt ? "true" : "false");
    }
    for (i = 0; i < woerter.length; i++) woerter[i].addEventListener("click", function () { wahl(this); });
    for (i = 0; i < bsFelder.length; i++) bsFelder[i].addEventListener("click", function () {
      var nr = this.parentNode.querySelector(".pr-bs-nr").textContent, alt = this.getAttribute("data-ist");
      this.parentNode.querySelector(".pr-bs-check").textContent = ""; this.parentNode.querySelector(".pr-bs-check").className = "pr-bs-check";
      if (alt) { var ab = wortKnopf(alt); if (ab) ab.disabled = false; this.removeAttribute("data-ist"); this.innerHTML = "&nbsp;"; this.setAttribute("aria-label", "Feld " + nr + ", noch leer"); }
      if (gewaehlt) {
        var w = gewaehlt.getAttribute("data-wort");
        this.setAttribute("data-ist", w); this.textContent = w; this.setAttribute("aria-label", "Feld " + nr + ": " + w);
        gewaehlt.disabled = true; wahl(gewaehlt);
      }
    });
    bs.querySelector("[data-bs-pruefen]").addEventListener("click", function () {
      for (var q = 0; q < bsFelder.length; q++) {
        var ist = bsFelder[q].getAttribute("data-ist"), c = bsFelder[q].parentNode.querySelector(".pr-bs-check");
        if (!ist) { c.textContent = ""; c.className = "pr-bs-check"; continue; }
        var ok = ist === bsFelder[q].getAttribute("data-wort");
        c.textContent = ok ? "✓ richtig" : "✗ noch nicht"; c.className = "pr-bs-check " + (ok ? "richtig" : "falsch");
      }
    });
    var sp = bs.querySelector("[data-bs-speicher]");
    sp.addEventListener("click", function () {
      var box = bs.querySelector(".pr-bs-speicher"), weg = box.className.indexOf("weg") < 0;
      box.className = "pr-bs-speicher" + (weg ? " weg" : "");
      this.textContent = weg ? "Wortspeicher zeigen" : "Wortspeicher ausblenden";
      if (weg) gewaehlt = null;
    });
  }

  var start = Number((location.hash || "").slice(1)) - 1;
  folien[0].className += " an"; nr = 0;
  zeige(start > 0 && start < folien.length ? start : 0);
})();
