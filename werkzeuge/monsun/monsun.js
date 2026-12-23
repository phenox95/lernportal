/* Monsun: Karte von Südasien mit Monatsregler (0 = Anfang Januar bis 12 = Ende Dezember).
   Wind, Regen, Hoch und Tief hängen nur vom Monat ab. Wind und Regen kommen aus Messreihen (wetter.js), die Pfeile laufen mit der Strömung (ES5, für ältere Boards). */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg", T = "#1d2420", K = document.getElementById("mo-karte"), i, j;
  function el(id) { return document.getElementById(id); }
  function zw(t, a, b) { t = (t - a) / (b - a); t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }
  function zufall(n) { var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
  function neu(tag, a, wo) { var e = document.createElementNS(NS, tag), k; for (k in a) e.setAttribute(k, a[k]); wo.appendChild(e); return e; }
  var NAME = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"];
  var REGEN = [1, 0, 1, 0, 16, 506, 769, 472, 356, 82, 9, 3];                       /* Mumbai-Colaba 1991 bis 2020, gerundet */
  var LAND = [14, 18, 23, 29, 33, 33, 31, 30, 30, 26, 21, 16], MEER = [26, 26, 27, 29, 30, 29, 28, 27, 28, 28, 28, 27];
  /* Kartenmaße: 1600 x 1665 Einheiten, 1 Einheit = 2,3125 km, Mitte bei 80 Grad Ost und 20 Grad Nord */
  var F = 1600 / 3700, B = 1600, H = 1665;
  var t = .5, uhr = 0, laeuft = false, letzte = 0, ruhig = window.matchMedia && matchMedia("(prefers-reduced-motion:reduce)").matches;

  function sommer(t) { return zw(t, 4.4, 5.6) * (1 - zw(t, 8.7, 10)); }              /* 0 bis 1 */
  function winter(t) { return 1 - zw(t, 2, 3.8) + zw(t, 9.7, 11); }
  /* Wetterdaten: ERA5, Mittel 1990 bis 2019, 24 Halbmonate (wetter.js) */
  var D = window.MONSUN_WETTER, RB = D.rb, RH = D.rh, WB = D.wb, WH = D.wh;
  function bytes(s) { var r = atob(s), a = new Uint8Array(r.length), i; for (i = 0; i < r.length; i++) a[i] = r.charCodeAt(i); return a; }
  var DR = bytes(D.r), DU = bytes(D.u), DV = bytes(D.v), R = new Float32Array(RB * RH), U = new Float32Array(WB * WH), V = new Float32Array(WB * WH), feldT = -1;
  /* Felder für den Zeitpunkt t zwischen zwei Halbmonaten mischen */
  function felder() {
    if (feldT === t) return; feldT = t;
    var q = t * 2 - .5, a = Math.floor(q), f = q - a, A = (a + 24) % 24, C = (a + 25) % 24, i, x, y, n = RB * RH, m = WB * WH;
    for (i = 0; i < n; i++) { x = DR[A * n + i] / 255; y = DR[C * n + i] / 255; R[i] = 60 * (x * x * (1 - f) + y * y * f); }
    for (i = 0; i < m; i++) { U[i] = ((DU[A * m + i] * (1 - f) + DU[C * m + i] * f) - 128) / 8; V[i] = -((DV[A * m + i] * (1 - f) + DV[C * m + i] * f) - 128) / 8; }
    regenbild();
  }
  function feld(F, b, h, x, y) {
    x = x / B * b - .5; y = y / H * h - .5; x = x < 0 ? 0 : x > b - 1.001 ? b - 1.001 : x; y = y < 0 ? 0 : y > h - 1.001 ? h - 1.001 : y;
    var i = x | 0, j = y | 0, u = x - i, v = y - j, k = j * b + i; return (F[k] * (1 - u) + F[k + 1] * u) * (1 - v) + (F[k + b] * (1 - u) + F[k + b + 1] * u) * v;
  }
  /* Regenfläche: je mehr Regen am Tag, desto dunkler das Blau */
  var RC = document.createElement("canvas"), rx, RI; RC.width = RB; RC.height = RH; rx = RC.getContext("2d"); RI = rx.createImageData(RB, RH);
  function regenbild() {
    for (var i = 0, p = RI.data, r, a, k; i < R.length; i++) { r = R[i]; a = r < 1.5 ? 0 : Math.min(1, Math.sqrt((r - 1.5) / 24)); k = i * 4; p[k] = 74 - 52 * a; p[k + 1] = 128 - 72 * a; p[k + 2] = 178 - 58 * a; p[k + 3] = 205 * Math.min(1, a * 1.15); }
    rx.putImageData(RI, 0, 0);
  }
  function halton(n, b) { var f = 1, r = 0; while (n > 0) { f /= b; r += f * (n % b); n = Math.floor(n / b); } return r; }
  var TR = [], PF = []; for (i = 1; i <= 1500; i++) TR.push({ x: halton(i, 2) * B, y: halton(i, 3) * H, s: zufall(i), z: zufall(i + 5000) });
  for (i = 1; i <= 210; i++) PF.push({ n: i, z: zufall(i + 900), d: 2.6 + zufall(i + 300) * 1.6, lauf: -1, x: 0, y: 0 });
  var CV = el("mo-wetter"), cx = CV.getContext("2d"), breit = 0;
  function masse() { var b = K.getBoundingClientRect().width, w = Math.round(Math.min(1600, b * Math.min(2, window.devicePixelRatio || 1))); if (w && w !== CV.width) { CV.width = w; CV.height = Math.round(w * H / B); } breit = b; }
  masse(); window.addEventListener("resize", function () { masse(); malen(); });
  function malen() {
    felder(); if (!CV.width) return;
    var k = breit < 560 ? 1.75 : 1, i, p, r, q, x, y, u, v, st, m, o, ax, ay, n, si, l, h, w;
    cx.setTransform(CV.width / B, 0, 0, CV.width / B, 0, 0); cx.clearRect(0, 0, B, H); cx.imageSmoothingEnabled = true; if ("imageSmoothingQuality" in cx) cx.imageSmoothingQuality = "high";
    cx.drawImage(RC, 0, 0, B, H);
    /* Regentropfen: wo mehr Regen fällt, sind mehr Striche */
    cx.lineCap = "round"; cx.strokeStyle = "rgba(255,255,255,.85)"; cx.lineWidth = 3 * k; cx.beginPath();
    for (i = 0; i < TR.length / (k > 1 ? 2 : 1); i++) { p = TR[i]; r = feld(R, RB, RH, p.x, p.y); if (r < 3 + p.s * 26) continue; q = ruhig ? .5 : (p.z + uhr * 1.5) % 1; x = p.x - q * 9 * k; y = p.y + q * 26 * k; cx.moveTo(x, y); cx.lineTo(x - 4 * k, y + 12 * k); }
    cx.stroke();
    /* Wind: jeder Pfeil folgt der Strömung, je stärker der Wind, desto länger und schneller */
    cx.lineJoin = "round";
    for (i = 0; i < PF.length / (k > 1 ? 3 : 1); i++) {
      p = PF[i]; q = (p.z + uhr / p.d) % 1; m = Math.floor(p.z + uhr / p.d);
      if (p.lauf !== m) { p.lauf = m; n = p.n + m * 211; p.x = halton(n % 7919 + 1, 2) * B; p.y = halton(n % 7919 + 1, 3) * H; }
      x = p.x; y = p.y; if (ruhig) q = .5;
      /* vom Startpunkt aus mit dem Wind laufen */
      for (m = 0; m < 5; m++) { u = feld(U, WB, WH, x, y); v = feld(V, WB, WH, x, y); x += u * q * 9; y += v * q * 9; }
      o = [[x, y]]; ax = x; ay = y; l = 3.1 * k;
      for (m = 0; m < 9; m++) { u = feld(U, WB, WH, ax, ay); v = feld(V, WB, WH, ax, ay); ax -= u * l; ay -= v * l; o.push([ax, ay]); }
      u = feld(U, WB, WH, x, y); v = feld(V, WB, WH, x, y); st = Math.sqrt(u * u + v * v); if (st < .7) continue;
      si = Math.min(1, 3.2 * Math.sin(Math.PI * q)) * Math.min(1, (st - .7) / 1.2); if (si < .03) continue;
      w = (2.6 + Math.min(3.4, st * .42)) * k; h = (10 + Math.min(12, st * 1.6)) * k; u /= st; v /= st;
      cx.globalAlpha = si; cx.beginPath(); cx.moveTo(o[9][0], o[9][1]); for (m = 8; m >= 0; m--) cx.lineTo(o[m][0], o[m][1]);
      cx.moveTo(x - u * h - v * h * .6, y - v * h + u * h * .6); cx.lineTo(x, y); cx.lineTo(x - u * h + v * h * .6, y - v * h - u * h * .6);
      cx.strokeStyle = "rgba(255,255,255,.8)"; cx.lineWidth = w * 2.5; cx.stroke(); cx.strokeStyle = T; cx.lineWidth = w; cx.stroke();
    }
    cx.globalAlpha = 1;
  }
  function wert(L) { var q = t - .5, a = Math.floor(q), f = q - a; return L[(a + 12) % 12] * (1 - f) + L[(a + 13) % 12] * f; }
  /* Balken für Mumbai */
  var gB = el("mo-balken"), BA = [];
  for (i = 0; i < 12; i++) { var bh = Math.max(2, REGEN[i] * .3); BA.push(neu("rect", { x: 66 + i * 43, y: 262 - bh, width: 31, height: bh, stroke: T, "stroke-width": 2 }, gB)); neu("text", { x: 81.5 + i * 43, y: 294, "text-anchor": "middle" }, gB).textContent = NAME[i].charAt(0); }

  function zeichne() {
    var m = Math.min(11, Math.floor(t)), s = sommer(t), w = winter(t), l = Math.round(wert(LAND)), me = Math.round(wert(MEER)), x;
    if (t === 0 || t === 12) { l = 15; me = 27; }
    el("mo-gruen").style.opacity = ((zw(t, 5.2, 7) * (1 - .55 * zw(t, 9.6, 11.8)) + .45 * (1 - zw(t, 0, 2.6))).toFixed(2));
    el("mo-sw").setAttribute("opacity", s.toFixed(2)); el("mo-wi").setAttribute("opacity", w.toFixed(2));
    BA.forEach(function (b, i) { b.setAttribute("fill", i === m ? "#123F73" : "#9CC3D8"); });
    if (s > .5) x = t < 6 ? "Das Land ist heiß. Über dem Land liegt ein Tief. Feuchte Luft weht vom Meer zum Land. Der Regen zieht von Süden nach Norden." : "Sommermonsun: Der Wind kommt aus Südwesten vom Meer. Er bringt viel Regen.";
    else if (w > .5) x = "Wintermonsun: Das Land ist kühler als das Meer. Über dem Land liegt ein Hoch. Trockene Luft weht zum Meer.";
    else if (t < 6) x = "Das Land heizt sich auf. Der Wind ist schwach. Alle warten auf den Regen.";
    else x = "Das Land kühlt ab. Der Regen zieht sich nach Süden zurück. Der Wind dreht sich.";
    if (el("mo-text").textContent !== x) el("mo-text").textContent = x;
    if (el("mo-monat").textContent !== NAME[m]) el("mo-monat").textContent = NAME[m];
    el("mo-to").textContent = NAME[m]; el("mo-land").textContent = l + " °C"; el("mo-meer").textContent = me + " °C"; el("mo-mm").textContent = REGEN[m] + " mm"; el("mo-t").value = t; malen();
  }
  function bild(z) {
    var dt = Math.min(.1, (z - letzte) / 1000); letzte = z; uhr += dt;
    if (laeuft) { t += dt * .75; if (t >= 12) { t = 12; stopp(); } zeichne(); }
    else if (!ruhig && sichtbar) malen();
    requestAnimationFrame(bild);
  }
  var sichtbar = true; if (window.IntersectionObserver) new IntersectionObserver(function (e) { sichtbar = e[e.length - 1].isIntersecting; }).observe(K);
  function stopp() { laeuft = false; el("mo-los").textContent = "Abspielen"; }
  el("mo-los").addEventListener("click", function () { if (laeuft) { stopp(); return; } if (t >= 12) t = 0; laeuft = true; this.textContent = "Anhalten"; });
  el("mo-t").addEventListener("input", function () { t = parseFloat(this.value); stopp(); zeichne(); });
  zeichne(); requestAnimationFrame(function (z) { letzte = z; bild(z); });
})();
