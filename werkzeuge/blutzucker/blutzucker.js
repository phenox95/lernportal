/* Blutzucker über einen Tag: Person wählen, essen, Sport, Insulin spritzen (ES5, Canvas) */
(function () {
  "use strict";
  function el(id) { return document.getElementById(id); }
  var C = el("bz-bild"); if (!C) return;
  var g = C.getContext("2d"), ruhig = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var MIN = 420, TEMPO = 26;                      /* 420 Minuten (7 Stunden) auf der Achse, 26 Minuten je Sekunde */

  /* --- Rechenkern: ein Schritt ist eine Minute. Blutzucker in mg/dl. */
  function neu(art) { return { art: art, G: art === "zwei" ? 135 : art === "eins" ? 115 : 90, I: art === "zwei" ? 22 : 10, X: 0, Gl: 0, m1: 0, m2: 0, l1: 0, l2: 0, dep: 0, sport: 0, sp: 0, t: 0, F: {} }; }
  function minute(z) {
    var e = z.art === "eins", w = z.art === "zwei", S = w ? 1.7e-4 : 5.2e-4, ruhe = w ? 22 : 10, ziel, ra, eg, mu, le, hi = 0.75, ni, f;
    f = 0.055 * z.m1; z.m1 -= f; ra = 0.045 * z.m2; z.m2 += f - ra;
    f = 0.022 * z.l1; z.l1 -= f; ra += 0.021 * z.l2; z.l2 += f - 0.021 * z.l2;
    ziel = e ? 10 : w ? Math.min(85, Math.max(8, 22 + 0.75 * (z.G - 135))) : Math.min(130, Math.max(2, 10 + 2.1 * (z.G - 90)));
    f = 0.022 * z.dep; z.dep -= f; z.I += 0.17 * (ziel - z.I) + f; z.X += 0.055 * (S * (z.I - ruhe) - z.X);
    z.sp += 0.08 * ((z.sport > 0 ? 1 : 0) - z.sp); if (z.sport > 0) z.sport--;
    z.Gl += 0.12 * (Math.min(1, Math.max(0, (86 - z.G) / 26)) * (e ? 0.45 : 1) - z.Gl);
    eg = 1.25 * Math.min(1.35, Math.max(0.1, 1 - (z.I - ruhe) / (w ? 90 : 45))) + 3.4 * z.Gl + z.sp * (e ? 0.9 : 1.15);
    mu = Math.max(0.05, (w ? 0.0037 : e ? 0.00435 : 0.00555) * z.G + 0.72 * z.X * z.G + z.sp * 0.021 * z.G);
    le = Math.max(0, 0.28 * z.X * z.G); ni = z.G > 180 ? 0.008 * (z.G - 180) : 0;
    z.G = Math.max(35, z.G + ra + eg - hi - mu - le - ni); z.t++;
    z.F = { muskel: mu, leber: eg - le };
  }

  var art = "gesund", Z = neu(art), K = [], M = [], halt = false, uhr = null, vorher = 0, rest = 0, breit = 0, text = el("bz-text");
  var NAME = { brot: "Brot", limo: "Limo", sport: "Sport", insulin: "Insulin" };
  var SATZ = {
    brot: "Du isst zwei Scheiben Brot. Die Stärke wird im Darm langsam zu Traubenzucker.",
    limo: "Du trinkst eine große Limo. Der Zucker ist schon frei und geht schnell ins Blut.",
    sport: "40 Minuten Sport. Die Muskeln holen Zucker auch ohne Insulin aus dem Blut.",
    insulin: "Du spritzt Insulin. Es wirkt erst nach einigen Minuten, dafür lange."
  };
  function tu(n) {
    if (n === "brot") Z.l1 += 400; else if (n === "limo") Z.m1 += 400; else if (n === "sport") Z.sport = 40; else Z.dep += 800;
    M.push([Z.t, n]); text.textContent = SATZ[n];
  }

  /* --- Zeichnen */
  var L = 86, R = 18, O = 30, U = 54, G0 = 30, G1 = 400;
  function x(t) { return L + (C.width - L - R) * Math.min(1, t / MIN); }
  function y(v) { return O + (C.height - O - U) * (1 - (Math.min(G1, Math.max(G0, v)) - G0) / (G1 - G0)); }
  function wort(t, px, py, aus, fett, farbe) { g.font = (fett ? "700 " : "") + Math.round(C.width / 900 * 23) + "px Andika,Verdana,sans-serif"; g.textAlign = aus || "left"; g.fillStyle = farbe || "#0A0F0A"; g.fillText(t, px, py); }
  function male() {
    var i, p, b = C.width / 900;
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, C.width, C.height); g.fillStyle = "#F3F5E9"; g.fillRect(0, 0, C.width, C.height);
    g.fillStyle = "#D7E6CE"; g.fillRect(L, y(140), C.width - L - R, y(70) - y(140));
    g.strokeStyle = "#9AA396"; g.lineWidth = b; g.setLineDash([5 * b, 5 * b]);
    for (i = 100; i <= G1; i += 100) { g.beginPath(); g.moveTo(L, y(i)); g.lineTo(C.width - R, y(i)); g.stroke(); wort(i + "", L - 10 * b, y(i) + 8 * b, "right"); }
    g.setLineDash([]); g.strokeStyle = "#0A0F0A"; g.lineWidth = 2 * b;
    g.beginPath(); g.moveTo(L, O); g.lineTo(L, C.height - U); g.lineTo(C.width - R, C.height - U); g.stroke();
    for (i = 0; i <= MIN; i += 60) { p = x(i); g.beginPath(); g.moveTo(p, C.height - U); g.lineTo(p, C.height - U + 7 * b); g.stroke(); wort(i / 60 + "", p, C.height - U + 30 * b, "center"); }
    wort("Stunden", C.width - R, C.height - 8 * b, "right"); wort("mg/dl", L - 10 * b, O + 46 * b, "right");
    wort("normal", C.width - R - 12 * b, y(105) + 8 * b, "right", false, "#4A6B3E");
    for (i = 0; i < M.length; i++) {
      p = x(M[i][0]); g.strokeStyle = "#1F4A8C"; g.lineWidth = 2 * b; g.setLineDash([4 * b, 4 * b]); g.beginPath(); g.moveTo(p, O); g.lineTo(p, C.height - U); g.stroke(); g.setLineDash([]);
      wort(NAME[M[i][1]], p + 6 * b, O + (18 + 26 * (i % 3)) * b, "left", true, "#1F4A8C");
    }
    g.strokeStyle = "#B3240F"; g.lineWidth = 5 * b; g.lineJoin = "round"; g.beginPath();
    for (i = 0; i < K.length; i++) { p = x(i); if (i) g.lineTo(p, y(K[i])); else g.moveTo(p, y(K[i])); }
    g.stroke();
    if (K.length) { p = x(K.length - 1); g.fillStyle = "#B3240F"; g.beginPath(); g.arc(p, y(K[K.length - 1]), 7 * b, 0, 7); g.fill(); }
  }
  function werte() {
    el("bz-g").textContent = Math.round(Z.G) + " mg/dl"; el("bz-i").textContent = Math.round(Z.I) + " Einheiten";
    el("bz-b-mu").style.width = Math.max(1, Math.min(100, Z.F.muskel / 6 * 100)) + "%";
    el("bz-b-le").style.width = Math.max(1, Math.min(100, Math.max(0, Z.F.leber) / 6 * 100)) + "%";
  }
  function schritt(n) { var i; for (i = 0; i < n && K.length <= MIN; i++) { minute(Z); K.push(Z.G); } if (K.length > MIN) halte(true); }
  function schleife(t) {
    uhr = null; var dt = Math.min(0.2, (t - vorher) / 1000 || 0); vorher = t;
    rest += dt * TEMPO; var n = Math.floor(rest); rest -= n; if (n) { schritt(n); male(); werte(); }
    if (!halt) los();
  }
  function los() { if (!uhr && !halt) uhr = requestAnimationFrame(schleife); }
  function halte(h) { halt = h; el("bz-halt").textContent = h ? "Weiter" : "Anhalten"; if (!h) { vorher = performance.now(); los(); } }
  function starte() {
    Z = neu(art); K = [Z.G]; M = []; halte(false);
    text.textContent = art === "eins" ? "Bei Typ 1 stellt der Körper kein Insulin her. Du kannst es spritzen." : art === "zwei" ? "Bei Typ 2 ist Insulin da, aber die Zellen hören schlechter darauf." : "Ein gesunder Körper hält den Zucker fast immer zwischen 70 und 140 mg/dl.";
    el("bz-ins").hidden = art !== "eins"; male(); werte();
  }
  var W = C.parentNode.querySelectorAll(".bz-wahl .knopf"), T = C.parentNode.querySelectorAll(".bz-tun .knopf[data-tu]"), i;
  for (i = 0; i < W.length; i++) W[i].addEventListener("click", function () {
    var k; art = this.getAttribute("data-art"); for (k = 0; k < W.length; k++) W[k].setAttribute("aria-pressed", W[k] === this ? "true" : "false"); starte();
  });
  for (i = 0; i < T.length; i++) T[i].addEventListener("click", function () {
    if (K.length > MIN) starte(); tu(this.getAttribute("data-tu")); if (halt) { schritt(1); male(); werte(); }
  });
  el("bz-neu").addEventListener("click", starte); el("bz-halt").addEventListener("click", function () { halte(!halt); });
  function groesse() { var b = C.clientWidth; if (!b || b === breit) return; breit = b; var d = Math.min(2, window.devicePixelRatio || 1); C.width = Math.round(b * d); C.height = Math.round(C.width * 0.62); male(); }
  window.addEventListener("resize", groesse);
  var sicht = true; if (window.IntersectionObserver) new IntersectionObserver(function (e) { sicht = e[e.length - 1].isIntersecting; if (sicht && !halt) { vorher = performance.now(); los(); } else if (uhr) { cancelAnimationFrame(uhr); uhr = null; } }).observe(C);
  starte(); groesse(); if (ruhig) halte(true);
})();
