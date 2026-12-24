/* Garden (Portal-Fassung aus Entwurf 5, geschrieben von tools/garden-uebernehmen.py): nachgebaute Labor-Werkzeuge (Vorlagen in labor/ im echten Portal).
   Eine Datei für alle vier Seiten; jedes Werkzeug startet nur, wenn seine Elemente da sind.
   Eingaben (data-merken) bleiben nur auf diesem Gerät. ES5 für alte Tafeln. */
(function () {
  "use strict";
  /* Portal-Fassung: Pfade relativ zu diesem Skript (assets/garden/) */
  var BASIS = (document.currentScript && document.currentScript.src || "").replace(/[^\/]*$/, "");
  var NS = "http://www.w3.org/2000/svg";
  var main = document.querySelector("[data-werkzeug]");
  if (!main) return;
  var SCHLUESSEL = "garden-werkzeug-" + main.getAttribute("data-werkzeug");
  function $(id) { return document.getElementById(id); }
  function lesen() { try { return JSON.parse(localStorage.getItem(SCHLUESSEL)) || {}; } catch (x) { return {}; } }
  function speichern(f) { try { var s = lesen(); f(s); localStorage.setItem(SCHLUESSEL, JSON.stringify(s)); } catch (x) {} }
  function el(name, at, txt) { var x = document.createElementNS(NS, name); for (var k in at) x.setAttribute(k, at[k]); if (txt != null) x.textContent = txt; return x; }
  function leeren(x) { while (x.firstChild) x.removeChild(x.firstChild); }
  function komma(x, n) { var f = Math.pow(10, n || 0); return String(Math.round(x * f) / f).replace(".", ","); }

  /* Eingaben merken */
  var stand = lesen();
  [].forEach.call(document.querySelectorAll("[data-merken]"), function (t) {
    if (stand.felder && stand.felder[t.id] != null) t.value = stand.felder[t.id];
    t.addEventListener("input", function () { speichern(function (s) { s.felder = s.felder || {}; s.felder[t.id] = t.value; }); });
  });

  /* 1 Reaktionstest */
  (function () {
    var feld = $("rt-feld"); if (!feld) return;
    var status = $("rt-status"), svg = $("rt-diagramm"), vermutung = $("rt-vermutung"), MAX = 10;
    var zustand = "ruhe", timer = null, t0 = 0, werte = (lesen().werte || []).slice(0, MAX);
    var jetzt = window.performance && performance.now ? function () { return performance.now(); } : function () { return Date.now(); };
    function mittel() { var s = 0; werte.forEach(function (w) { s += w; }); return s / werte.length; }
    function median() { var s = werte.slice().sort(function (a, b) { return a - b; }), n = s.length; return n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2; }
    function zeichnen() {
      leeren(svg);
      var v = parseFloat(vermutung.value), oben = 600;
      werte.forEach(function (w) { if (w > oben) oben = w; });
      if (v > oben) oben = v;
      oben = Math.ceil(oben / 100) * 100;
      var F = window.gardenFlaeche(svg, function (b) { return Math.max(250, Math.min(360, b * 0.57)); }), L = 48, R = F.b - 8, T = 12, B = F.h - 46, bw = (R - L) / MAX, schritt = oben > 1000 ? 500 : 100;
      function y(ms) { return B - ms / oben * (B - T); }
      for (var g = 0; g <= oben; g += schritt) {
        svg.appendChild(el("line", { x1: L, x2: R, y1: y(g), y2: y(g), "class": "wz-g-gitter" }));
        svg.appendChild(el("text", { x: L - 6, y: y(g) + 4, "text-anchor": "end", "class": "wz-g-achse" }, String(g)));
      }
      for (var i = 0; i < MAX; i++) {
        svg.appendChild(el("text", { x: L + bw * i + bw / 2, y: B + 18, "text-anchor": "middle", "class": "wz-g-achse" }, String(i + 1)));
        if (i < werte.length) svg.appendChild(el("rect", { x: L + bw * i + 5, y: y(werte[i]), width: bw - 10, height: B - y(werte[i]), "class": "wz-g-balken" }));
      }
      svg.appendChild(el("text", { x: R, y: B + 38, "text-anchor": "end", "class": "wz-g-achse" }, "Versuch"));
      if (werte.length) svg.appendChild(el("line", { x1: L, x2: R, y1: y(mittel()), y2: y(mittel()), "class": "wz-g-linie gruen" }));
      if (v > 0) svg.appendChild(el("line", { x1: L, x2: R, y1: y(v), y2: y(v), "class": "wz-g-linie rot-strich" }));
    }
    function zahlen() {
      var n = werte.length;
      $("rt-mw").textContent = n ? Math.round(mittel()) + " ms" : "noch offen";
      $("rt-md").textContent = n ? Math.round(median()) + " ms" : "noch offen";
      $("rt-mn").textContent = n ? Math.round(Math.min.apply(null, werte)) + " ms" : "noch offen";
      zeichnen();
    }
    var wegSvg = $("rt-weg");
    function weg(kl) { if (wegSvg) wegSvg.setAttribute("class", kl); }
    function feldText(kl, txt) { feld.className = "wz-g-feld" + (kl ? " " + kl : ""); feld.textContent = txt; }
    function merkeWerte() { speichern(function (s) { s.werte = werte; }); }
    function druecken() {
      var t = jetzt();
      if (zustand === "ruhe") {
        if (werte.length >= MAX) { status.textContent = "Du hast schon 10 Versuche. Tippe auf Neu beginnen für eine neue Messreihe."; return; }
        zustand = "warte"; feldText("warte", "Warte …"); status.textContent = "Noch nicht tippen.";
        weg("");
        timer = setTimeout(function () { zustand = "los"; feldText("los", "JETZT"); weg("sieht"); t0 = jetzt(); }, 1500 + Math.random() * 3500);
      } else if (zustand === "warte") {
        clearTimeout(timer); zustand = "ruhe"; feldText("", "Zu früh. Tippe für einen neuen Versuch.");
        status.textContent = "Zu früh getippt. Der Versuch zählt nicht.";
      } else if (zustand === "los") {
        var d = t - t0; werte.push(d); zustand = "ruhe"; weg("sieht lauf");
        feldText("", Math.round(d) + " ms" + (werte.length >= MAX ? ". Fertig: 10 Versuche." : ". Tippe für den nächsten Versuch."));
        status.textContent = werte.length + " von 10 Versuchen."; zahlen(); merkeWerte();
      }
    }
    feld.addEventListener("pointerdown", function (e) { e.preventDefault(); druecken(); });
    feld.addEventListener("keydown", function (e) { if (e.key === " " || e.key === "Enter") { e.preventDefault(); druecken(); } });
    $("rt-neu").addEventListener("click", function () { clearTimeout(timer); werte = []; zustand = "ruhe"; feldText("", "Tippe hier, um zu starten"); status.textContent = "Neu begonnen."; zahlen(); merkeWerte(); });
    $("rt-kopieren").addEventListener("click", function () {
      var tx = werte.map(Math.round).join(", ");
      if (!tx) { status.textContent = "Es gibt noch keine Werte."; return; }
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(tx).then(function () { status.textContent = "Kopiert: " + tx; }, function () { status.textContent = "Deine Werte: " + tx; });
      else status.textContent = "Deine Werte: " + tx;
    });
    vermutung.addEventListener("input", zeichnen);
    zahlen(); window.gardenBreite(svg, zeichnen);
  })();

  /* 2 Räuber und Beute: vereinfachtes Lotka-Volterra-Modell, gleiche Gleichungen wie im Portal */
  (function () {
    var svg = $("rb-diagramm"); if (!svg) return;
    var knopf = $("rb-start"), laeuft = false, timer = null, B, R, hist, LAENGE = 600;
    function wert(k) { return parseFloat($("rb-" + k).value); }
    function stufe(k) {
      var x = $("rb-" + k), a = parseFloat(x.min), b = parseFloat(x.max), p = (parseFloat(x.value) - a) / (b - a);
      return p < 0.34 ? "wenig" : p < 0.67 ? "mittel" : "viel";
    }
    function ausgeben() { ["a", "f", "s"].forEach(function (k) { $("rb-" + k + "-w").textContent = "(" + stufe(k) + ")"; }); }
    function schritt() {
      var a = wert("a"), f = wert("f"), s = wert("s"), dt = 0.02;
      for (var i = 0; i < 3; i++) {
        var dB = (a * B - f * B * R) * dt, dR = (f * 0.8 * B * R - s * R) * dt;
        B = Math.max(0.001, B + dB); R = Math.max(0.001, R + dR);
      }
      hist.push([B, R]); if (hist.length > LAENGE) hist.shift();
    }
    function zeichnen() {
      leeren(svg);
      var F = window.gardenFlaeche(svg, function (b) { return Math.max(230, Math.min(320, b * 0.46)); }), L = 14, Rr = F.b - 6, T = 14, U = F.h - 30, mx = 3;
      svg.appendChild(el("line", { x1: L, x2: Rr, y1: U, y2: U, "class": "wz-g-achslinie" }));
      svg.appendChild(el("line", { x1: L, x2: L, y1: T, y2: U, "class": "wz-g-achslinie" }));
      svg.appendChild(el("text", { x: Rr, y: U + 22, "text-anchor": "end", "class": "wz-g-achse" }, "Zeit"));
      svg.appendChild(el("text", { x: L + 6, y: T + 10, "class": "wz-g-achse" }, "Anzahl"));
      [0, 1].forEach(function (k) {
        var pkt = hist.map(function (h, i) {
          return (L + i / (LAENGE - 1) * (Rr - L)).toFixed(1) + "," + (U - Math.min(h[k], mx) / mx * (U - T)).toFixed(1);
        }).join(" ");
        svg.appendChild(el("polyline", { points: pkt, "class": "wz-g-kurve " + (k ? "rot-strich" : "gruen") }));
      });
      var letzt = hist[hist.length - 1], xe = L + (hist.length - 1) / (LAENGE - 1) * (Rr - L);
      if (hist.length > 1) {
        svg.appendChild(el("text", { x: Math.min(xe + 6, Rr - 50), y: U - Math.min(letzt[0], mx) / mx * (U - T) - 8, "class": "wz-g-name" }, "Hasen"));
        svg.appendChild(el("text", { x: Math.min(xe + 6, Rr - 50), y: U - Math.min(letzt[1], mx) / mx * (U - T) + 18, "class": "wz-g-name" }, "Füchse"));
      }
    }
    /* Tierfotos auf der Wiese (tools/wiese/): Größe und Ort folgen der Kamera des Bildes. e = Entfernung in m, darunter Bodenlinie und Höhe von 1 m als Anteil der Bildhöhe. */
    var tierG = $("rb-tiere"), slotsH = [], slotsF = [], zufall = 7, WB = 640, WH = 260;
    var KAM = [[10, 0.957, 0.222], [14, 0.754, 0.161], [20, 0.600, 0.114], [30, 0.480, 0.077]];
    var ART = [["hase-1", 230 / 300, 0.72], ["hase-3", 244 / 300, 0.70], ["hase-2", 289 / 230, 0.56], ["fuchs", 527 / 260, 0.74]];
    function rnd() { zufall = (zufall * 9301 + 49297) % 233280; return zufall / 233280; }
    function streuen(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
    (function () {
      if (!tierG) return;
      var alle = [], reihen = [27, 21.5, 17.5, 14.4, 12.1, 10.4];
      /* 6 Reihen mit je 6 Plätzen: 4 Hasen und 2 Füchse, versetzt */
      reihen.forEach(function (e, z) {
        for (var i = 0; i < 6; i++) alle.push({ e: e * (0.97 + rnd() * 0.06), x: (i + 0.5 + (z % 2 ? 0.22 : -0.18) + (rnd() - 0.5) * 0.3) * WB / 6, fuchs: (i + z * 2) % 3 === 1 });
      });
      alle.sort(function (a, b) { return b.e - a.e; });
      alle.forEach(function (t, n) {
        var k = 0; while (k < KAM.length - 2 && t.e > KAM[k + 1][0]) k++;
        var q = (1 / t.e - 1 / KAM[k][0]) / (1 / KAM[k + 1][0] - 1 / KAM[k][0]), y = (KAM[k][1] + (KAM[k + 1][1] - KAM[k][1]) * q) * WH, m = (KAM[k][2] + (KAM[k + 1][2] - KAM[k][2]) * q) * WH;
        var a = t.fuchs ? ART[3] : ART[n % 5 === 4 ? 2 : n % 2], h = m * a[2] * 1.25, w = h * a[1], x = Math.max(w / 2 + 2, Math.min(WB - w / 2 - 2, t.x));
        var g = el("g", { "class": "rb-tier", transform: "translate(" + x.toFixed(1) + " " + y.toFixed(1) + ")" + (rnd() < 0.5 ? " scale(-1 1)" : "") });
        g.appendChild(el("ellipse", { cx: 0, cy: -h * 0.05, rx: w * 0.36, ry: h * 0.06, "class": "rb-schatten" }));
        var b = el("image", { x: (-w / 2).toFixed(1), y: (-h).toFixed(1), width: w.toFixed(1), height: h.toFixed(1) }), u = BASIS + "bilder/wiese/" + a[0] + ".webp";
        b.setAttributeNS("http://www.w3.org/1999/xlink", "xlink:href", u); b.setAttribute("href", u); g.appendChild(b); tierG.appendChild(g); (t.fuchs ? slotsF : slotsH).push(g);
      });
      streuen(slotsH); streuen(slotsF);
    })();
    function wort(x) { return x < 0.4 ? "sehr wenige" : x < 1 ? "wenige" : x < 1.8 ? "mittel viele" : "viele"; }
    function tiere() {
      if (!tierG) return;
      var letzt = hist[hist.length - 1];
      function zeige(slots, x) { var n = Math.round(Math.min(x, 3) / 3 * slots.length); slots.forEach(function (g, i) { g.setAttribute("class", "rb-tier" + (i < n ? " da" : "")); }); }
      zeige(slotsH, letzt[0]); zeige(slotsF, letzt[1]);
      $("rb-zahlen").textContent = "Hasen: " + wort(letzt[0]) + ". Füchse: " + wort(letzt[1]) + ".";
    }
    function stopp() { laeuft = false; clearInterval(timer); knopf.textContent = "Start"; }
    function zurueck() { stopp(); B = 1.2; R = 0.5; hist = [[B, R]]; zeichnen(); tiere(); }
    knopf.addEventListener("click", function () {
      if (laeuft) { stopp(); return; }
      if (hist.length >= LAENGE) { B = 1.2; R = 0.5; hist = [[B, R]]; }
      laeuft = true; knopf.textContent = "Pause";
      var takt = 0;
      timer = setInterval(function () { schritt(); zeichnen(); if (++takt % 4 === 0) tiere(); if (hist.length >= LAENGE) { tiere(); stopp(); } }, 30);
    });
    $("rb-zurueck").addEventListener("click", zurueck);
    ["a", "f", "s"].forEach(function (k) { $("rb-" + k).addEventListener("input", ausgeben); });
    ausgeben(); zurueck(); window.gardenBreite(svg, zeichnen);
  })();

  /* 3 Klimadiagramm: Regel 10 °C entsprechen 20 mm */
  (function () {
    var svg = $("kd-diagramm"); if (!svg) return;
    var M = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"];
    /* Mittel 1991 bis 2020 aus daten/klimaorte.json (tools/klimadaten.py), Berlin fest, damit das Diagramm sofort da ist */
    var BO = "Berlin-Dahlem", BT = [0.9, 2.0, 5.1, 10.0, 14.1, 17.3, 19.5, 19.1, 14.8, 9.9, 5.1, 1.9], BN = [47, 36, 41, 29, 54, 59, 77, 62, 46, 45, 42, 46];
    var felder = document.querySelectorAll(".wz-g-kd"), ort = $("kd-ort"), ausw = $("kd-ausw"), kn = $("kd-kennwerte");
    function lies(k) {
      var r = [];
      [].forEach.call(felder, function (f) { if (f.getAttribute("data-k") === k) { var v = parseFloat(f.value.replace(",", ".")); r[+f.getAttribute("data-i")] = isFinite(v) ? v : null; } });
      return r;
    }
    function setze(t, n, name) {
      [].forEach.call(felder, function (f) { var a = f.getAttribute("data-k") === "t" ? t : n, v = a[+f.getAttribute("data-i")]; f.value = v == null ? "" : String(v).replace(".", ","); });
      ort.value = name; merken(); zeichnen();
    }
    function merken() { speichern(function (s) { s.kd = { t: lies("t"), n: lies("n"), ort: ort.value }; }); }
    function kennwerte(T, N) {
      var mt = 0, sn = 0; T.forEach(function (x) { mt += x; }); N.forEach(function (x) { sn += x; }); mt /= 12;
      function idx(a, f) { return a.indexOf(f.apply(null, a)); }
      var wi = idx(T, Math.max), ki = idx(T, Math.min), ni = idx(N, Math.max), ti = idx(N, Math.min);
      return "Jahresmitteltemperatur: " + komma(mt, 1) + " °C. Jahresniederschlag: " + komma(sn) + " mm. Wärmster Monat: " + M[wi] + " (" + komma(T[wi], 1) + " °C). Kältester Monat: " + M[ki] + " (" + komma(T[ki], 1) + " °C). Am meisten Niederschlag: " + M[ni] + " (" + komma(N[ni]) + " mm). Am wenigsten Niederschlag: " + M[ti] + " (" + komma(N[ti]) + " mm).";
    }
    function zeichnen() {
      leeren(svg);
      var T = lies("t"), N = lies("n"), alle = T.concat(N).every(function (x) { return x !== null && x !== undefined; });
      var tw = T.filter(function (x) { return x != null; }), nw = N.filter(function (x) { return x != null; });
      var tmax = Math.max(30, Math.ceil(Math.max.apply(null, tw.concat([0])) / 10) * 10);
      var nmax = Math.max.apply(null, nw.concat([0]));
      /* über 100 mm gestauchte Skala wie im Atlas: ein Kästchen sind dann 100 mm statt 20 mm */
      function hoch(n) { return n <= 100 ? n / 2 : 50 + (n - 100) / 10; }
      tmax = Math.max(tmax, Math.ceil(hoch(nmax) / 10) * 10);
      var tmin = Math.min(0, Math.floor(Math.min.apply(null, tw.concat([0])) / 10) * 10);
      var F = window.gardenFlaeche(svg, function (b) { return Math.max(360, Math.min(560, b * 0.6)); }), eng = F.b < 480, X0 = 38, X1 = F.b - 40, Y0 = 32, Y1 = F.h - 88;
      function Y(t) { return Y1 - (t - tmin) / (tmax - tmin) * (Y1 - Y0); }
      function Xm(i) { return X0 + (i + 0.5) * (X1 - X0) / 12; }
      for (var t = tmin; t <= tmax; t += 10) {
        svg.appendChild(el("line", { x1: X0, x2: X1, y1: Y(t), y2: Y(t), "class": "wz-g-gitter" }));
        svg.appendChild(el("text", { x: X0 - 8, y: Y(t) + 5, "text-anchor": "end", "class": "wz-g-achse warm" }, String(t)));
        if (t >= 0) svg.appendChild(el("text", { x: X1 + 8, y: Y(t) + 5, "class": "wz-g-achse kalt" }, String(t <= 50 ? t * 2 : 100 + (t - 50) * 10)));
      }
      svg.appendChild(el("text", { x: X0 - 8, y: 18, "text-anchor": "end", "class": "wz-g-achse warm stark" }, "°C"));
      svg.appendChild(el("text", { x: X1 + 8, y: 18, "class": "wz-g-achse kalt stark" }, "mm"));
      N.forEach(function (n, i) { if (n == null) return; var bs = Math.min(44, (X1 - X0) / 12 * 0.68), g = Math.min(n, 100) / 2; svg.appendChild(el("rect", { x: Xm(i) - bs / 2, y: Y(g), width: bs, height: Y(0) - Y(g), "class": "wz-g-saeule" })); if (n > 100) svg.appendChild(el("rect", { x: Xm(i) - bs / 2, y: Y(hoch(n)), width: bs, height: Y(50) - Y(hoch(n)), "class": "wz-g-saeule viel" })); });
      var pkt = [];
      T.forEach(function (v, i) { if (v != null) pkt.push(Xm(i).toFixed(1) + "," + Y(v).toFixed(1)); });
      if (pkt.length > 1) svg.appendChild(el("polyline", { points: pkt.join(" "), "class": "wz-g-temp" }));
      T.forEach(function (v, i) { if (v != null) svg.appendChild(el("circle", { cx: Xm(i), cy: Y(v), r: 4.5, "class": "wz-g-temp-punkt" })); });
      M.forEach(function (m, i) { svg.appendChild(el("text", { x: Xm(i), y: Y1 + 22, "text-anchor": "middle", "class": "wz-g-achse" }, eng ? m.charAt(0) : m)); });
      var defs = el("defs", {});
      var ph = el("pattern", { id: "kd-humid", width: 6, height: 6, patternUnits: "userSpaceOnUse" }); ph.appendChild(el("rect", { width: 6, height: 6, "class": "kd-muster-grund" })); ph.appendChild(el("line", { x1: 0, y1: 0, x2: 0, y2: 6, "class": "kd-strich-kalt" })); defs.appendChild(ph);
      var pa = el("pattern", { id: "kd-arid", width: 6, height: 6, patternUnits: "userSpaceOnUse" }); pa.appendChild(el("rect", { width: 6, height: 6, "class": "kd-muster-grund" })); pa.appendChild(el("circle", { cx: 3, cy: 3, r: 1.3, "class": "kd-punkt-warm" })); defs.appendChild(pa);
      svg.insertBefore(defs, svg.firstChild);
      N.forEach(function (n, i) {
        var tt = T[i]; if (n == null || tt == null) return;
        var feucht = n / 2 >= tt, w = (X1 - X0) / 12;
        svg.appendChild(el("rect", { x: X0 + i * w + 1, y: Y1 + 32, width: w - 2, height: 14, fill: "url(#kd-" + (feucht ? "humid" : "arid") + ")", "class": "kd-band" }));
      });

      svg.appendChild(el("line", { x1: X0, x2: X1, y1: Y(0), y2: Y(0), "class": "wz-g-achslinie" }));
      svg.appendChild(el("text", { x: F.b / 2, y: F.h - 12, "text-anchor": "middle", "class": "wz-g-titel-svg" }, ort.value || "Ort"));
      if (!ausw.hidden) ausw.textContent = alle ? kennwerte(T, N) : "Trage zuerst alle 24 Werte ein.";
    }
    [].forEach.call(felder, function (f) { f.addEventListener("input", function () { merken(); zeichnen(); }); });
    ort.addEventListener("input", function () { merken(); zeichnen(); });
    var wahl = $("kd-wahl"), ORTE = [{ ort: BO, t: BT, n: BN }];
    function liste() { leeren(wahl); wahl.appendChild(new Option("Ort wählen …", "")); ORTE.forEach(function (o, i) { wahl.appendChild(new Option(o.ort, String(i))); }); }
    liste();
    wahl.addEventListener("change", function () { var o = ORTE[+wahl.value]; if (wahl.value !== "" && o) setze(o.t, o.n, o.ort); });
    if (window.fetch) fetch(BASIS + "../../daten/klimaorte.json").then(function (r) { return r.json(); }).then(function (d) { ORTE = d.orte; liste(); }).catch(function () {});
    $("kd-leer").addEventListener("click", function () { var l = [null, null, null, null, null, null, null, null, null, null, null, null]; setze(l, l, ""); wahl.value = ""; ort.focus(); });
    kn.addEventListener("click", function () {
      var auf = ausw.hidden; ausw.hidden = !auf; kn.setAttribute("aria-expanded", auf ? "true" : "false");
      kn.textContent = auf ? "Kennwerte verbergen" : "Kennwerte prüfen"; zeichnen();
    });
    var kd = lesen().kd;
    if (kd && kd.ort !== "Berlin (Beispielwerte)") setze(kd.t, kd.n, kd.ort); else setze(BT, BN, BO);
    window.gardenBreite(svg, zeichnen);
  })();

  /* 4 Karte ohne Karte: Stufen 1 bis 3, Mindeststärke, Tiefe; Punkt antippen zeigt Daten */
  (function () {
    var svg = $("eb-karte"); if (!svg) return;
    var gruppe = $("eb-punkte"), info = $("eb-info"), beben = [], mag = 4.5, tiefe = false, gewaehlt = null;
    function X(lon) { return (lon + 180) / 360 * 720; }
    function Y(lat) { return (90 - lat) / 180 * 360; }
    function klasse(d) { return d < 70 ? "flach" : d < 300 ? "mittel" : "tief"; }
    function zeichnen() {
      leeren(gruppe); var n = 0;
      beben.forEach(function (b, i) {
        if (b[2] < mag) return; n++;
        var c = el("circle", { cx: X(b[0]).toFixed(1), cy: Y(b[1]).toFixed(1), r: (2 + (b[2] - 4.5) * 2.2).toFixed(1), "class": "eb-punkt" + (tiefe ? " " + klasse(b[3]) : "") + (i === gewaehlt ? " gewaehlt" : "") });
        gruppe.appendChild(c);
      });
      $("eb-zahl").textContent = n + " Erdbeben zu sehen.";
      var ring = $("eb-ring"), gb = gewaehlt !== null && beben[gewaehlt] && beben[gewaehlt][2] >= mag ? beben[gewaehlt] : null;
      ring.setAttribute("cx", gb ? X(gb[0]).toFixed(1) : -20); ring.setAttribute("cy", gb ? Y(gb[1]).toFixed(1) : -20);
      ring.setAttribute("r", gb ? (2 + (gb[2] - 4.5) * 2.2 + 5).toFixed(1) : 0);
    }
    function richtung(x, plus, minus) { return komma(Math.abs(x), 1) + " °" + (x < 0 ? minus : plus); }
    svg.addEventListener("click", function (e) {
      var r = svg.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * 720, v = svg.viewBox.baseVal, y = v.y + (e.clientY - r.top) / r.height * v.height, best = null, bd = 12 * 12;
      beben.forEach(function (b, i) { if (b[2] < mag) return; var dx = X(b[0]) - x, dy = Y(b[1]) - y, d = dx * dx + dy * dy; if (d < bd) { bd = d; best = i; } });
      if (best === null) return;
      gewaehlt = best; var b = beben[best];
      info.textContent = "Stärke " + komma(b[2], 1) + ", Tiefe " + b[3] + " km (" + klasse(b[3]) + "), am " + b[4].split("-").reverse().join(".") + ". Lage: " + richtung(b[1], "N", "S") + ", " + richtung(b[0], "O", "W") + ".";
      zeichnen();
    });
    [].forEach.call(document.querySelectorAll("[data-st]"), function (k) {
      k.addEventListener("click", function () {
        var st = +k.getAttribute("data-st");
        [].forEach.call(document.querySelectorAll("[data-st]"), function (x) { x.setAttribute("aria-pressed", x === k ? "true" : "false"); });
        svg.setAttribute("data-stufe", st);
      });
    });
    svg.setAttribute("data-stufe", "0");
    $("eb-mag").addEventListener("input", function (e) { mag = parseFloat(e.target.value); $("eb-mag-w").textContent = komma(mag, 1); gewaehlt = null; zeichnen(); });
    var tk = $("eb-tiefe");
    tk.addEventListener("click", function () { tiefe = !tiefe; tk.setAttribute("aria-pressed", tiefe ? "true" : "false"); $("eb-leg").hidden = !tiefe; zeichnen(); });
    var x = new XMLHttpRequest();
    x.open("GET", BASIS + "../../daten/erdbeben.json");
    x.onload = function () { try { beben = JSON.parse(x.responseText).beben; zeichnen(); } catch (err) { info.textContent = "Die Erdbebendaten konnten nicht gelesen werden."; } };
    x.onerror = function () { info.textContent = "Die Erdbebendaten konnten nicht geladen werden."; };
    x.send();
  })();
})();
