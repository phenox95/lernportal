/* Stadtklima Berlin: ein heisser Tag kuehlt ab, und man kann die Stadt mit dem Finger umbauen (ES5, Canvas).
   Karte: daten.js (ESA WorldCover 10 m, Anteile je 200-Meter-Feld), Satellitenbild Sentinel-2.
   Modell: Jede Bodenart hat einen Abstand zur Wiese im Umland, um 14 Uhr und um 4 Uhr nachts. Die Abstaende sind
   gerundet nach der Klimaanalyse 2022 im Umweltatlas Berlin. Ein Feld mischt seine Bodenarten,
   danach verteilt sich die Waerme auf die Nachbarschaft (Weichzeichner). Dazwischen: gleitender Uebergang (Annahme). */
(function () {
  "use strict";
  function el(id) { return document.getElementById(id); }
  var C = el("sk-bild"), K = el("sk-kurve"), D = window.STADTKLIMA_BERLIN; if (!C || !K || !D) return;
  var g = C.getContext("2d"), q = K.getContext("2d"), B = D.b, H = D.h, R = D.rand, N = B * H, STUNDEN = 14;
  /* Reihenfolge ueberall: 0 Baeume, 1 bebaut, 2 Wasser, 3 Wiese */
  var TAG = [-3, 3, -4, 0], NACHT = [2, 4.7, 5.5, 0];
  var NAME = ["Wald", "Häuser und Asphalt", "See", "Wiese"], FARBE = ["#2F6B2B", "#A6382A", "#2A62A0", "#8A7A1C"];
  var start = [], feld = [], i, k, neu = new Int8Array(N), ALT = {}, JETZT = {}, zeit = 0, werkzeug = -1, sicht = "warm", uhr = null, vorher = 0;
  var BUDGET = 1000, verbraucht = 0, mess = null, zieht = false, letzt = null, zeiger = null, sat = new Image(), satDa = false;   /* 1000 Felder = 40 km2 */
  for (k = 0; k < 4; k++) start.push(new Float32Array(N));
  for (i = 0; i < N; i++) { var s = 0; for (k = 0; k < 3; k++) { var v = parseInt(D.d.charAt(i * 3 + k), 16) / 15; start[k][i] = v; s += v; } if (s > 1) for (k = 0; k < 3; k++) start[k][i] /= s; start[3][i] = Math.max(0, 1 - s); }
  function kopie() { feld = []; for (var k = 0; k < 4; k++) feld.push(new Float32Array(start[k])); neu = new Int8Array(N); verbraucht = 0; }

  /* ---- Rechnen */
  function weich(a, r) {
    var t = new Float32Array(N), u = new Float32Array(N), i, j, k, s, n;
    for (j = 0; j < H; j++) for (i = 0; i < B; i++) { s = 0; n = 0; for (k = Math.max(0, i - r); k <= Math.min(B - 1, i + r); k++) { s += a[j * B + k]; n++; } t[j * B + i] = s / n; }
    for (j = 0; j < H; j++) for (i = 0; i < B; i++) { s = 0; n = 0; for (k = Math.max(0, j - r); k <= Math.min(H - 1, j + r); k++) { s += t[k * B + i]; n++; } u[j * B + i] = s / n; }
    return u;
  }
  function karte(w) { var a = new Float32Array(N), i; for (i = 0; i < N; i++) a[i] = w[0] * feld[0][i] + w[1] * feld[1][i] + w[2] * feld[2][i]; return weich(weich(a, 2), 1); }
  function rechne() { JETZT = { t: karte(TAG), n: karte(NACHT) }; }
  function abend(h, k) { return (1 - Math.exp(-h / k)) / (1 - Math.exp(-STUNDEN / k)); }
  function wiese(h) { return 30 - 16 * abend(h, 5.5); }                       /* Beispiel: 30 Grad am Nachmittag, 14 Grad vor Sonnenaufgang */
  function abstand(t, n, h) { return t + (n - t) * abend(h, 4.5); }
  function grad(M, i, h) { return wiese(h) + abstand(M.t[i], M.n[i], h); }
  function komma(x) { return (Math.round(x * 10) / 10).toFixed(1).replace(".", ",").replace("-", "−"); }
  function uhrzeit(h) { var m = Math.round((14 + h) * 4) * 15, st = Math.floor(m / 60) % 24, mi = m % 60; return st + (mi ? "." + mi : "") + " Uhr"; }

  /* ---- Karte */
  var klein = document.createElement("canvas"); klein.width = B; klein.height = H; var kg = klein.getContext("2d"), bild = kg.createImageData(B, H);
  var maske = document.createElement("canvas"); maske.width = B; maske.height = H; var mg = maske.getContext("2d"), umbau = document.createElement("canvas"), tmp = document.createElement("canvas");
  var STUFE = [[-4, 38, 84, 160], [-2, 122, 170, 208], [0, 246, 240, 214], [2.2, 240, 170, 96], [4, 206, 66, 40], [5.5, 120, 14, 26]];
  function ton(x) { var a, b, f, i; if (x <= -4) return STUFE[0].slice(1); for (i = 1; i < STUFE.length; i++) if (x <= STUFE[i][0]) { a = STUFE[i - 1]; b = STUFE[i]; f = (x - a[0]) / (b[0] - a[0]); return [a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f, a[3] + (b[3] - a[3]) * f]; } return STUFE[STUFE.length - 1].slice(1); }
  var PROBE = [[395, 897, 74], [630, 700, 110], [1480, 1040, 80], [842, 892, 52]], MUSTER = [];   /* echte Stuecke Wald, Stadt, See, Wiese aus dem Satellitenbild */
  function muster() {                                                        /* gespiegelt, damit keine Kanten entstehen */
    for (var k = 0; k < 4; k++) { var p = PROBE[k], n = p[2], c = document.createElement("canvas"), x = c.getContext("2d"), a, b; c.width = c.height = n * 2; for (a = 0; a < 2; a++) for (b = 0; b < 2; b++) { x.save(); x.translate(a ? 2 * n : 0, b ? 2 * n : 0); x.scale(a ? -1 : 1, b ? -1 : 1); x.drawImage(sat, p[0] - n / 2, p[1] - n / 2, n, n, 0, 0, n, n); x.restore(); } MUSTER[k] = c; }
  }
  var rand = document.createElement("canvas");
  function flaeche(z, k) {                                                    /* gemalte Felder als Form: k = Bodenart, -1 = alle */
    var d = mg.createImageData(B, H), da = false, i, t = z.getContext("2d");
    for (i = 0; i < N; i++) if (neu[i] && (k < 0 || neu[i] === k + 1)) { d.data[i * 4 + 3] = 255; da = true; }
    t.globalCompositeOperation = "source-over"; t.clearRect(0, 0, z.width, z.height); if (!da) return null;
    mg.putImageData(d, 0, 0); t.drawImage(maske, 0, 0, z.width, z.height); t.globalCompositeOperation = "source-in"; return t;
  }
  function maleUmbau() {                                                      /* umbau = Fuellung mit echtem Muster, rand = Umriss in der Farbe der Bodenart */
    var k, i, w, u = umbau.getContext("2d"), o = rand.getContext("2d"), t, W = C.width;
    umbau.width = tmp.width = rand.width = W; umbau.height = tmp.height = rand.height = C.height;
    function ring(dicke) { for (i = 0; i < 12; i++) { w = i / 12 * 6.2832; o.drawImage(tmp, Math.cos(w) * dicke, Math.sin(w) * dicke); } }
    for (k = 0; k < 4; k++) if ((t = flaeche(tmp, k))) { t.fillStyle = "#FFFFFF"; t.fillRect(0, 0, W, C.height); ring(W / 130); }
    for (k = 0; k < 4; k++) if ((t = flaeche(tmp, k))) { t.fillStyle = FARBE[k]; t.fillRect(0, 0, W, C.height); ring(W / 260); }
    if (flaeche(tmp, -1)) { o.globalCompositeOperation = "destination-out"; o.drawImage(tmp, 0, 0); o.globalCompositeOperation = "source-over"; }
    for (k = 0; k < 4; k++) if ((t = flaeche(tmp, k))) {
      t.fillStyle = FARBE[k]; t.fillRect(0, 0, W, C.height);
      if (MUSTER[k]) { t.save(); t.scale(W / 1824, W / 1824); t.globalAlpha = .78; t.fillStyle = t.createPattern(MUSTER[k], "repeat"); t.fillRect(0, 0, 1824, 1504); t.restore(); }
      u.drawImage(tmp, 0, 0);
    }
  }
  var ORTE = [["Mitte", 13.405, 52.520], ["Grunewald", 13.225, 52.478], ["Tempelhofer Feld", 13.402, 52.4745], ["Müggelsee", 13.650, 52.438], ["Spandau", 13.200, 52.536], ["Marzahn", 13.565, 52.545], ["Köpenick", 13.578, 52.445], ["Tegeler See", 13.262, 52.580], ["Felder im Umland", 13.61, 52.628]];
  function ox(l) { return (l - R[0]) / (R[2] - R[0]) * C.width; } function oy(b) { return (R[3] - b) / (R[3] - R[1]) * C.height; }
  function schild(t, x, y, fett, hell) {
    var gr = Math.max(13 * (C.width / C.clientWidth || 1), C.width / 52), w; g.font = (fett ? "700 " : "") + Math.round(gr) + "px Andika,Verdana,sans-serif"; w = g.measureText(t).width;
    x = Math.min(x, C.width - w - gr); g.textAlign = "left"; g.textBaseline = "middle"; g.fillStyle = hell ? "#FBFCF6" : "rgba(251,252,246,.84)"; g.fillRect(x - gr * .3, y - gr * .72, w + gr * .6, gr * 1.44); g.fillStyle = "#0A1A10"; g.fillText(t, x, y + gr * .05); g.textBaseline = "alphabetic"; return gr;
  }
  function male() {
    var W = C.width, HH = C.height, i, c, x, y, d = bild.data;
    g.globalAlpha = 1; if (satDa) { g.drawImage(sat, 0, 0, W, HH); } else { g.fillStyle = "#DDE0D3"; g.fillRect(0, 0, W, HH); }
    if (sicht === "warm") {
      for (i = 0; i < N; i++) { c = ton(abstand(JETZT.t[i], JETZT.n[i], zeit)); d[i * 4] = c[0]; d[i * 4 + 1] = c[1]; d[i * 4 + 2] = c[2]; d[i * 4 + 3] = 255; }
      kg.putImageData(bild, 0, 0); g.imageSmoothingEnabled = true; g.globalAlpha = .74; g.drawImage(klein, 0, 0, W, HH); g.globalAlpha = 1;
    }
    g.globalAlpha = sicht === "warm" ? .72 : 1; g.drawImage(umbau, 0, 0); g.globalAlpha = 1; g.drawImage(rand, 0, 0);
    if (zeiger && werkzeug >= 0) { x = (zeiger.i + .5) / B * W; y = (zeiger.j + .5) / H * HH; g.strokeStyle = "#FFF"; g.lineWidth = W / 150; g.beginPath(); g.arc(x, y, W * 3.5 / B, 0, 6.3); g.stroke(); g.strokeStyle = FARBE[werkzeug]; g.lineWidth = W / 300; g.stroke(); }
    var nur = C.clientWidth < 420;
    for (i = 0; i < ORTE.length; i++) { if (nur && i > 3) break; x = ox(ORTE[i][1]); y = oy(ORTE[i][2]); if (mess && Math.abs((mess.i + .5) / B * W - x) < W * .2 && Math.abs((mess.j + .5) / H * HH - y) < HH * .06) continue; g.fillStyle = "#0A1A10"; g.strokeStyle = "#FBFCF6"; g.lineWidth = W / 500; g.beginPath(); g.arc(x, y, W / 190, 0, 6.3); g.fill(); g.stroke(); schild(ORTE[i][0], x + W / 60, y); }
    if (mess) {
      i = mess.j * B + mess.i; x = (mess.i + .5) / B * W; y = (mess.j + .5) / H * HH; g.strokeStyle = "#0A1A10"; g.lineWidth = W / 220; g.beginPath(); g.arc(x, y, W / 60, 0, 6.3); g.stroke(); g.strokeStyle = "#FFF"; g.lineWidth = W / 500; g.beginPath(); g.arc(x, y, W / 60, 0, 6.3); g.stroke();
      schild(komma(grad(JETZT, i, zeit)) + " °C", x + W / 45, y > HH * .1 ? y - HH / 28 : y + HH / 28, true, true);
    }
  }
  /* ---- Kurven: So kuehlt jede Bodenart ab */
  function maleKurve() {
    var W = K.width, HH = K.height, f = W / K.clientWidth || 1, l = 40 * f, r = 12 * f, o = 14 * f, u = 28 * f, k, h, y, enden = [];
    function X(h) { return l + (W - l - r) * h / STUNDEN; } function Y(t) { return HH - u - (HH - u - o) * (t - 12) / 23; }
    q.fillStyle = "#F3F5E9"; q.fillRect(0, 0, W, HH); q.font = Math.round(14 * f) + "px Andika,Verdana,sans-serif"; q.lineWidth = f;
    for (h = 15; h <= 35; h += 5) { q.strokeStyle = "#D3D8C6"; q.beginPath(); q.moveTo(l, Y(h)); q.lineTo(W - r, Y(h)); q.stroke(); q.fillStyle = "#33402F"; q.textAlign = "right"; q.fillText(h + "°", l - 6 * f, Y(h) + 5 * f); }
    q.textAlign = "center"; for (h = 0; h <= 14; h += K.clientWidth < 420 ? 7 : 2) q.fillText((14 + h) % 24 + (h ? "" : " Uhr"), X(h) + (h ? h === 14 ? -6 * f : 0 : 12 * f), HH - 8 * f);
    for (k = 0; k < 4; k++) {
      q.strokeStyle = FARBE[k]; q.lineWidth = 3 * f; q.setLineDash(k === 3 ? [7 * f, 4 * f] : []); q.beginPath();
      for (h = 0; h <= STUNDEN; h += .25) { y = Y(wiese(h) + abstand(TAG[k], NACHT[k], h)); if (h) q.lineTo(X(h), y); else q.moveTo(X(h), y); } q.stroke(); q.setLineDash([]);
      y = Y(wiese(zeit) + abstand(TAG[k], NACHT[k], zeit)); q.fillStyle = FARBE[k]; q.beginPath(); q.arc(X(zeit), y, 5 * f, 0, 6.3); q.fill();
    }
    q.strokeStyle = "#0A1A10"; q.lineWidth = f; q.beginPath(); q.moveTo(X(zeit), o); q.lineTo(X(zeit), HH - u); q.stroke();
    for (k = 0; k < 4; k++) el("sk-w" + k).textContent = Math.round(wiese(zeit) + abstand(TAG[k], NACHT[k], zeit)) + " °C";
  }
  /* ---- Texte */
  function text() {
    var t, i, m, a, b, k, z = [];
    el("sk-zeit-wert").textContent = uhrzeit(zeit);
    if (mess) {
      i = mess.j * B + mess.i; m = abstand(JETZT.t[i], JETZT.n[i], zeit);
      for (k = 0; k < 4; k++) if (feld[k][i] > .15) z.push([feld[k][i], Math.round(feld[k][i] * 100) + " % " + NAME[k]]);
      z.sort(function (a, b) { return b[0] - a[0]; }); for (k = 0; k < z.length; k++) z[k] = z[k][1];
      t = "<b>Hier sind es " + komma(grad(JETZT, i, zeit)) + " °C.</b> Das ist " + (Math.abs(m) < .3 ? "etwa so warm wie" : komma(Math.abs(m)) + " Grad " + (m < 0 ? "kühler als" : "wärmer als")) + " eine Wiese im Umland. Am Boden: " + z.join(", ") + ".";
    } else t = werkzeug < 0 ? "<b>Tippe auf die Karte.</b> Dann misst du dort die Temperatur." : "<b>Ziehe mit dem Finger oder der Maus über die Karte.</b> So malst du: " + NAME[werkzeug] + ".";
    if (werkzeug >= 0 && verbraucht >= BUDGET) t = "<b>Deine Fläche ist aufgebraucht.</b> Drücke „Von vorn“, dann kannst du neu malen.";
    el("sk-text").innerHTML = t;
    var n = 0, s = [0, 0, 0, 0]; for (i = 0; i < N; i++) if (neu[i]) { n++; s[0] += ALT.t[i]; s[1] += JETZT.t[i]; s[2] += ALT.n[i]; s[3] += JETZT.n[i]; }
    el("sk-folge").hidden = !n; el("sk-rest").textContent = komma((BUDGET - verbraucht) * .04) + " km²"; el("sk-balken").style.width = (100 - verbraucht / BUDGET * 100) + "%";
    if (n) { a = wiese(0); b = wiese(STUNDEN); el("sk-t0").textContent = komma(a + s[0] / n) + " °C"; el("sk-t1").textContent = komma(a + s[1] / n) + " °C"; el("sk-n0").textContent = komma(b + s[2] / n) + " °C"; el("sk-n1").textContent = komma(b + s[3] / n) + " °C"; diff("sk-td", (s[1] - s[0]) / n); diff("sk-nd", (s[3] - s[2]) / n); }
  }
  function diff(id, x) { var e = el(id); x = Math.round(x * 10) / 10; e.textContent = x ? komma(Math.abs(x)) + " Grad " + (x < 0 ? "kühler" : "wärmer") : "gleich"; e.className = x < 0 ? "sk-kalt" : x > 0 ? "sk-heiss" : ""; }
  function alles() { male(); maleKurve(); text(); }
  /* ---- Bauen */
  function setze(i, j, art) { if (i < 0 || j < 0 || i >= B || j >= H) return false; var n = j * B + i, k; if (neu[n] === art + 1) return false; if (!neu[n]) { if (verbraucht >= BUDGET) return false; verbraucht++; } neu[n] = art + 1; for (k = 0; k < 4; k++) feld[k][n] = k === art ? 1 : 0; return true; }
  function kreis(ci, cj, r, art) { var a, b, etwas = false; for (b = -r; b <= r; b++) for (a = -r; a <= r; a++) if (a * a + b * b <= r * r + 1) etwas = setze(ci + a, cj + b, art) || etwas; return etwas; }
  function ort(ev) { var b = C.getBoundingClientRect(); return { i: Math.max(0, Math.min(B - 1, Math.floor((ev.clientX - b.left) / b.width * B))), j: Math.max(0, Math.min(H - 1, Math.floor((ev.clientY - b.top) / b.height * H))) }; }
  function strich(p) { var n = letzt ? Math.max(Math.abs(p.i - letzt.i), Math.abs(p.j - letzt.j), 1) : 1, a, etwas = false; for (a = 1; a <= n; a++) etwas = kreis(Math.round(letzt ? letzt.i + (p.i - letzt.i) * a / n : p.i), Math.round(letzt ? letzt.j + (p.j - letzt.j) * a / n : p.j), 3, werkzeug) || etwas; letzt = p; mess = p; if (etwas) { rechne(); maleUmbau(); } alles(); }
  C.addEventListener("pointerdown", function (ev) { var p = ort(ev); if (werkzeug < 0) { mess = p; alles(); return; } zieht = true; letzt = null; try { C.setPointerCapture(ev.pointerId); } catch (e) { } strich(p); });
  C.addEventListener("pointermove", function (ev) { if (werkzeug < 0) return; zeiger = ort(ev); if (zieht) strich(zeiger); else male(); });
  C.addEventListener("pointerleave", function () { zeiger = null; male(); });
  function los() { zieht = false; letzt = null; } C.addEventListener("pointerup", los); C.addEventListener("pointercancel", los);
  C.addEventListener("keydown", function (ev) {                              /* mit der Tastatur messen und bauen */
    var r = { ArrowLeft: [-3, 0], ArrowRight: [3, 0], ArrowUp: [0, -3], ArrowDown: [0, 3] }[ev.key]; if (!mess) mess = { i: 107, j: 87 };
    if (r) { ev.preventDefault(); mess = { i: Math.max(0, Math.min(B - 1, mess.i + r[0])), j: Math.max(0, Math.min(H - 1, mess.j + r[1])) }; alles(); }
    else if ((ev.key === "Enter" || ev.key === " ") && werkzeug >= 0) { ev.preventDefault(); letzt = null; strich(mess); letzt = null; }
  });
  function gruppe(sel, tun) { var L = document.querySelectorAll(sel), i; for (i = 0; i < L.length; i++) (function (b) { b.addEventListener("click", function () { for (var j = 0; j < L.length; j++) L[j].setAttribute("aria-pressed", L[j] === b ? "true" : "false"); tun(b); }); })(L[i]); }
  gruppe("[data-pinsel]", function (b) { werkzeug = +b.getAttribute("data-pinsel"); C.style.touchAction = werkzeug < 0 ? "auto" : "none"; C.style.cursor = werkzeug < 0 ? "crosshair" : "none"; zeiger = null; if (werkzeug >= 0) mess = null; alles(); });
  gruppe("[data-sicht]", function (b) { sicht = b.getAttribute("data-sicht"); el("sk-leiste").style.visibility = sicht === "warm" ? "visible" : "hidden"; male(); });
  var BEISPIEL = { feld: [106, 112, 6, 1, 1.25], wald: [96, 96, 8, 0, 1], see: [120, 98, 8, 2, 1] };
  var bb = document.querySelectorAll("[data-beispiel]");
  for (i = 0; i < bb.length; i++) bb[i].addEventListener("click", function () { var e = BEISPIEL[this.getAttribute("data-beispiel")]; kopie(); kreis(e[0], e[1], e[2], e[3]); if (e[4] > 1) kreis(e[0] + 2, e[1], e[2], e[3]); mess = { i: e[0], j: e[1] }; rechne(); maleUmbau(); alles(); });
  el("sk-neu").addEventListener("click", function () { kopie(); mess = null; rechne(); maleUmbau(); alles(); });
  el("sk-zeit").addEventListener("input", function () { halt(); zeit = +this.value / 4; alles(); });
  function halt() { if (uhr) cancelAnimationFrame(uhr); uhr = null; el("sk-ab").textContent = "Abend abspielen"; }
  function lauf(t) { var dt = Math.min(.1, (t - vorher) / 1000); vorher = t; zeit = Math.min(STUNDEN, zeit + dt * 1.75); el("sk-zeit").value = Math.round(zeit * 4); alles(); if (zeit < STUNDEN) uhr = requestAnimationFrame(lauf); else halt(); }
  el("sk-ab").addEventListener("click", function () { if (uhr) { halt(); return; } if (zeit >= STUNDEN) zeit = 0; this.textContent = "Anhalten"; vorher = performance.now(); uhr = requestAnimationFrame(lauf); });
  function groesse() { var d = Math.min(2, window.devicePixelRatio || 1), w = C.clientWidth, x = K.clientWidth; if (!w || !x) return; C.width = Math.round(w * d); C.height = Math.round(w * d * H / B); K.width = Math.round(x * d); K.height = Math.round(K.clientHeight * d); maleUmbau(); alles(); }
  window.addEventListener("resize", groesse);
  kopie(); rechne(); ALT = JETZT; sat.onload = function () { satDa = true; muster(); groesse(); }; sat.src = "../../assets/garden/bilder/stadtklima/berlin.webp"; groesse();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(alles);
})();
