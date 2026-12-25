/* Präsentation im Garden-Stil: Folien 1280 × 720, auf das Board skaliert.
   Weiter: Pfeiltasten, Bild-Tasten (Presenter), Leertaste, Wischen, Pfeil-Knöpfe.
   Aufbau-Folien (data-aufbau) gehen erst ihre Schritte durch. Eingaben bleiben auf diesem Gerät (localStorage). */
(function () {
  "use strict";
  var stage = document.getElementById("pr-stage"), folien = stage.querySelectorAll(".pr-folie");
  var nummer = document.getElementById("pr-nummer"), balken = document.getElementById("pr-fortschritt");
  var ruhig = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var SPEICHER = document.body.getAttribute("data-speicher") || "garden-praes-allergie", nr = 0, daten = {};
  try { daten = JSON.parse(localStorage.getItem(SPEICHER) || "{}") || {}; } catch (x) { daten = {}; }
  function sichern() { try { localStorage.setItem(SPEICHER, JSON.stringify(daten)); } catch (x) {} }
  function tf(el, w) { el.style.webkitTransform = w; el.style.transform = w; }

  function skalieren() {
    var leiste = 72, s = Math.min(window.innerWidth / 1280, (window.innerHeight - leiste) / 720);
    var x = (window.innerWidth - 1280 * s) / 2, y = Math.max(0, (window.innerHeight - leiste - 720 * s) / 2);
    /* Rechts liegt die Werkzeugleiste (56 px): die Folie rückt nach links, wenn der Rand nicht reicht */
    if (window.innerWidth >= 900 && x < 56) x = Math.max(0, window.innerWidth - 1280 * s - 56);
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
  /* data-einfach: ein Tipp je Schritt (Tabelle, Kette). Sonst erst die Frage, dann die Antwort. */
  function taktEnde(f) {
    if (!f.hasAttribute("data-einfach")) return f.querySelectorAll(".pr-schritt").length * 2;
    var g = f.querySelectorAll(".pr-schritt, .pr-s"), m = 0;
    for (var i = 0; i < g.length; i++) m = Math.max(m, Number(g[i].getAttribute("data-s")));
    return m;
  }
  function weiter() {
    var f = folien[nr];
    if (f.hasAttribute("data-aufbau")) { var t = taktVon(f); if (t < taktEnde(f)) { setzeTakt(f, t + 1); return; } }
    zeige(nr + 1);
  }
  function zurueck() {
    var f = folien[nr];
    if (f.hasAttribute("data-aufbau")) { var t = taktVon(f); if (t > 0) { setzeTakt(f, t - 1); return; } }
    zeige(nr - 1);
  }
  function setzeTakt(f, t) {
    f.setAttribute("data-takt", String(t));
    if (f.hasAttribute("data-einfach")) {
      var g1 = f.querySelectorAll(".pr-schritt, .pr-s");
      for (var j = 0; j < g1.length; j++) g1[j].setAttribute("class", g1[j].getAttribute("class").replace(/ an\b/g, "") + (t >= Number(g1[j].getAttribute("data-s")) ? " an" : ""));
      f.setAttribute("data-stand", String(t));
      return;
    }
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
  stage.addEventListener("touchstart", function (ev) { x0 = ev.target && ev.target.type === "range" ? null : ev.touches[0].clientX; }, { passive: true });
  stage.addEventListener("touchend", function (ev) {
    if (x0 === null) return; var dx = ev.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 80) { if (dx < 0) weiter(); else zurueck(); }
  });

  /* Uhr: Die Minutenangaben startet der Timer der Werkzeugleiste (praes-werkzeuge.js). */
  var i;

  /* ---------- Impulsfilm: Pollen fliegen, Zähler läuft, Balken wachsen ---------- */
  function film(f) {
    var zs = f.querySelectorAll("[data-zaehler]");
    f.className = f.className.replace(/ pr-film-an\b/g, "");
    if (ruhig) { for (var q = 0; q < zs.length; q++) zs[q].textContent = zs[q].getAttribute("data-bis").replace(".", ","); return; }
    void f.offsetWidth;
    f.className += " pr-film-an";
    if (!zs.length) return;
    var t0 = null, laenge = 0;
    for (var w = 0; w < zs.length; w++) laenge = Math.max(laenge, Number(zs[w].getAttribute("data-dauer") || 2500));
    /* data-stellen: Nachkommastellen; data-dauer: Millisekunden, dann läuft der Zähler gleichmäßig (Stoppuhr) */
    function zaehlen(z, ms) {
      var d = z.getAttribute("data-dauer"), p = Math.min(1, Math.max(0, ms / Number(d || 2500)));
      z.textContent = (Number(z.getAttribute("data-bis")) * (d ? p : 1 - Math.pow(1 - p, 3))).toFixed(Number(z.getAttribute("data-stellen") || 0)).replace(".", ",");
    }
    function schritt(t) {
      if (t0 === null) t0 = t;
      for (var q = 0; q < zs.length; q++) zaehlen(zs[q], t - t0 - 300);
      if (t - t0 < laenge + 400 && f.className.indexOf(" an") >= 0) requestAnimationFrame(schritt);
    }
    if (window.requestAnimationFrame) requestAnimationFrame(schritt); else for (var r = 0; r < zs.length; r++) zs[r].textContent = zs[r].getAttribute("data-bis").replace(".", ",");
  }
  var neu = document.querySelectorAll("[data-film-neu]");
  for (i = 0; i < neu.length; i++) neu[i].addEventListener("click", function () { film(folien[nr]); });

  /* ---------- Fragenfeld ---------- (mehrere je Präsentation möglich, zum Beispiel Teil 1 und Teil 2: jedes sammelt eigene Fragen) */
  function fragenfeld(feld, k) {
    var imp = feld.querySelector("[data-impulse]"), impulse = imp.getAttribute("data-impulse").split("|"), ii = 0, F = "fragen" + (k || ""), L = "leitfrage" + (k || "");
    feld.querySelector("[data-impuls-weiter]").addEventListener("click", function () { ii = (ii + 1) % impulse.length; imp.textContent = impulse[ii]; });
    var liste = feld.querySelector("[data-fragen]"), form = feld.querySelector("[data-frage-form]"), ein = form.querySelector("input");
    daten[F] = daten[F] || [];
    function waehle(t) { daten[L] = t; daten.leitfrage = t; }
    function malen() {
      liste.innerHTML = "";
      for (var i = 0; i < daten[F].length; i++) {
        var li = document.createElement("li"), b = document.createElement("button");
        b.type = "button"; b.textContent = daten[F][i]; b.setAttribute("aria-pressed", daten[L] === daten[F][i] ? "true" : "false");
        b.addEventListener("click", function () { waehle(this.textContent); sichern(); malen(); });
        li.appendChild(b); liste.appendChild(li);
      }
    }
    form.addEventListener("submit", function (ev) {
      ev.preventDefault(); var t = ein.value.trim(); if (!t) return;
      daten[F].push(t); if (daten[F].length === 1) waehle(t); ein.value = ""; sichern(); malen();
    });
    malen();
  }
  var fragenfelder = document.querySelectorAll("[data-fragenfeld]");
  for (i = 0; i < fragenfelder.length; i++) fragenfeld(fragenfelder[i], i);
  function leitfrageZeigen() { var el = document.querySelectorAll("[data-leitfrage]"); for (var q = 0; q < el.length; q++) if (daten.leitfrage) el[q].textContent = daten.leitfrage; }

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

  /* ---------- Aufdecken: Feld antippen zeigt die Lösung (Tabelle, Lücken, Quellen) ---------- */
  var decks = document.querySelectorAll("[data-aufdecken]");
  for (i = 0; i < decks.length; i++) decks[i].addEventListener("click", function () {
    var auf = this.getAttribute("aria-expanded") !== "true";
    this.setAttribute("aria-expanded", auf ? "true" : "false");
  });

  /* ---------- Schätzen: Stimmen zählen, dann auflösen ---------- */
  var schaetz = document.querySelectorAll("[data-schaetzen]");
  for (i = 0; i < schaetz.length; i++) (function (box) {
    var st = box.querySelectorAll(".pr-stimme");
    for (var j = 0; j < st.length; j++) st[j].addEventListener("click", function () { var b = this.querySelector("b"); b.textContent = Number(b.textContent) + 1; });
    var auf = box.querySelector("[data-aufloesen]");
    auf.addEventListener("click", function () {
      var offen = box.className.indexOf(" offen") < 0;
      box.className = box.className.replace(/ offen\b/g, "") + (offen ? " offen" : "");
      this.textContent = offen ? "Wieder verdecken" : "Auflösen";
      if (offen) film(box.parentNode);
    });
  })(schaetz[i]);

  /* ---------- Zuordnen: Aussage antippen, dann die Quelle. Prüfen zeigt ✓ und ✗ ---------- */
  var zo = document.querySelector("[data-zuordnen]");
  if (zo) {
    var zoGew = null, zoKarten = zo.querySelectorAll(".pr-zo-karte"), zoZiele = zo.querySelectorAll(".pr-zo-ziel"), zoStand = zo.querySelector(".pr-zo-stand");
    function zoWahl(k) {
      zoGew = (zoGew === k) ? null : k;
      for (var q = 0; q < zoKarten.length; q++) zoKarten[q].setAttribute("aria-pressed", zoKarten[q] === zoGew ? "true" : "false");
    }
    for (i = 0; i < zoKarten.length; i++) zoKarten[i].addEventListener("click", function () { zoWahl(this); });
    for (i = 0; i < zoZiele.length; i++) zoZiele[i].querySelector(".pr-zo-kopf").addEventListener("click", function () {
      if (!zoGew) { zoStand.textContent = "Tippe zuerst eine Aussage an."; return; }
      var li = document.createElement("li"); li.appendChild(zoGew);
      zoGew.className = "pr-zo-karte"; this.parentNode.querySelector(".pr-zo-liste").appendChild(li);
      zoWahl(zoGew); zoStand.textContent = "";
    });
    zo.querySelector("[data-zo-pruefen]").addEventListener("click", function () {
      var ok = 0, platz = 0;
      for (var q = 0; q < zoKarten.length; q++) {
        var z = zoKarten[q].parentNode.parentNode.parentNode;
        if (!z.getAttribute || !z.getAttribute("data-name")) { zoKarten[q].className = "pr-zo-karte"; continue; }
        platz++;
        var r = z.getAttribute("data-name") === zoKarten[q].getAttribute("data-ziel");
        if (r) ok++;
        zoKarten[q].className = "pr-zo-karte " + (r ? "richtig" : "falsch");
      }
      zoStand.textContent = ok + " von " + zoKarten.length + " richtig" + (platz < zoKarten.length ? ", " + (zoKarten.length - platz) + " noch offen." : ".");
    });
  }

  /* ---------- Modell „Ein Tag im Stromnetz“ (Zahlen wie im Portal, gerundete Beispielwerte) ---------- */
  var netz = document.querySelector("[data-netz]");
  if (netz) {
    var V = [45, 43, 42, 42, 43, 46, 52, 58, 62, 64, 65, 66, 66, 65, 64, 63, 64, 67, 70, 69, 65, 58, 52, 48, 45];
    var nzSonne = function (h) { return h > 6 && h < 20 ? 55 * Math.sin(Math.PI * (h - 6) / 14) : 0; };
    var nzWind = function (h) { return 22 + 4 * Math.sin(2 * Math.PI * h / 24); };
    var nzVerb = function (h) { var k = Math.floor(h), f = h - k; return k >= 24 ? V[24] : V[k] + (V[k + 1] - V[k]) * f; };
    var stand = [], L = 35;
    for (var k = 0; k <= 96; k++) { var hh = k / 4, d0 = nzSonne(hh) + nzWind(hh) - nzVerb(hh); if (d0 > 0) L += Math.min(d0, 8) * 0.45; else if (hh >= 17) L -= Math.min(-d0, 8) * 0.38; L = Math.max(5, Math.min(95, L)); stand.push(L); }
    var nzWahl = netz.querySelectorAll(".nz-wahl button"), nzSt = netz.querySelector(".nz-status");
    for (i = 0; i < nzWahl.length; i++) nzWahl[i].addEventListener("click", function () {
      for (var q = 0; q < nzWahl.length; q++) nzWahl[q].setAttribute("aria-pressed", nzWahl[q] === this ? "true" : "false");
      netz.className = netz.className.replace(/ nz-offen\b/g, "") + " nz-offen";
      nzSt.textContent = "Vermutung: " + this.textContent + ". Jetzt prüfen.";
    });
    var nzR = document.getElementById("nz-h"), nzO = document.getElementById("nz-ho"), nzCur = document.getElementById("nz-cur"),
        nzWert = document.getElementById("nz-wert"), nzPumpe = document.getElementById("nz-pumpe"), nzWasser = document.getElementById("nz-wasser");
    var nzZeig = function (h) {
      var e = nzSonne(h) + nzWind(h), v = nzVerb(h), d = e - v, x = 50 + h * 22.5;
      nzCur.setAttribute("x1", x); nzCur.setAttribute("x2", x);
      nzO.textContent = (Math.floor(h) < 10 ? "0" : "") + Math.floor(h) + ":" + (h % 1 ? "30" : "00") + " Uhr";
      nzWert.innerHTML = "Wind und Sonne: <b>" + Math.round(e) + " GW</b><br>Verbrauch: <b>" + Math.round(v) + " GW</b><br>" + (d >= 0 ? "Überschuss: <b>" + Math.round(d) + " GW</b>" : "Lücke: <b>" + Math.round(-d) + " GW</b>");
      var hoehe = stand[Math.round(h * 4)] * 0.96; nzWasser.setAttribute("y", 108 - hoehe); nzWasser.setAttribute("height", hoehe);
      nzPumpe.textContent = d > 0 ? "▲ Pumpe läuft: Wasser wird hochgepumpt." : (h >= 17 ? "▼ Turbine läuft: Wasser fließt runter. Den Rest liefern andere Kraftwerke." : "Lücke: Andere Kraftwerke und Stromimporte liefern.");
      nzPumpe.className = "nz-pumpe " + (d > 0 ? "hoch" : (h >= 17 ? "runter" : ""));
    };
    nzR.addEventListener("input", function () { nzZeig(Number(nzR.value)); });
    nzZeig(Number(nzR.value));
    var nzPlay = document.getElementById("nz-play"), nzRaf = null;
    nzPlay.addEventListener("click", function () {
      if (nzRaf) { cancelAnimationFrame(nzRaf); nzRaf = null; nzPlay.textContent = "Tag abspielen"; return; }
      if (ruhig || !window.requestAnimationFrame) { nzR.value = 18; nzZeig(18); return; }
      var t0 = null; nzPlay.textContent = "Anhalten";
      var lauf = function (t) {
        if (t0 === null) t0 = t;
        var h = Math.round(Math.min(24, (t - t0) / 8000 * 24) * 2) / 2;
        nzR.value = h; nzZeig(h);
        if (h < 24) nzRaf = requestAnimationFrame(lauf); else { nzRaf = null; nzPlay.textContent = "Tag abspielen"; }
      };
      nzRaf = requestAnimationFrame(lauf);
    });
  }

  /* ---------- QR-Code (qrcode.js, MIT) ---------- */
  var qrs = document.querySelectorAll("[data-qr]");
  for (i = 0; i < qrs.length; i++) {
    if (!window.qrcode) break;
    try { var qq = window.qrcode(0, "M"); qq.addData(qrs[i].getAttribute("data-qr")); qq.make(); qrs[i].innerHTML = qq.createSvgTag({ cellSize: 8, margin: 2, scalable: true }); } catch (x) {}
  }

  var start = Number((location.hash || "").slice(1)) - 1;
  folien[0].className += " an"; nr = 0;
  zeige(start > 0 && start < folien.length ? start : 0);
})();
