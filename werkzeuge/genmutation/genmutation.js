/* Genmutation: Basen im Anfang des Hämoglobin-Gens tauschen, löschen oder einfügen und sehen, was sich am Protein ändert (ES5). */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg", T = "#1d2420", i;
  function el(id) { return document.getElementById(id); }
  function zw(t, a, b) { t = (t - a) / (b - a); t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }
  function zufall(n) { var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
  /* Strang, den die Zelle abliest (Beta-Kette, Tripletts 1 bis 7 wie in der Stunde, danach geht das Gen weiter) */
  var ORIG = "CACGTGGACTGAGGACTCCTC", WEITER = "TTCAGACGGCAATGACGG", N = 7, folge = ORIG, rest = WEITER, wo = 16, art = "original";
  var PAAR = { A: "U", T: "A", G: "C", C: "G" }, REIHE = "UCAG";
  var TAB = "Phe Phe Leu Leu Ser Ser Ser Ser Tyr Tyr Stopp Stopp Cys Cys Stopp Trp Leu Leu Leu Leu Pro Pro Pro Pro His His Gln Gln Arg Arg Arg Arg Ile Ile Ile Met Thr Thr Thr Thr Asn Asn Lys Lys Ser Ser Arg Arg Val Val Val Val Ala Ala Ala Ala Asp Asp Glu Glu Gly Gly Gly Gly".split(" ");
  var NAME = { Phe: "Phenylalanin", Leu: "Leucin", Ser: "Serin", Tyr: "Tyrosin", Cys: "Cystein", Trp: "Tryptophan", Pro: "Prolin", His: "Histidin", Gln: "Glutamin", Arg: "Arginin", Ile: "Isoleucin", Met: "Methionin", Thr: "Threonin", Asn: "Asparagin", Lys: "Lysin", Val: "Valin", Ala: "Alanin", Asp: "Asparaginsäure", Glu: "Glutaminsäure", Gly: "Glycin" };
  var MEIDET = { Phe: 1, Leu: 1, Ile: 1, Met: 1, Val: 1, Ala: 1, Trp: 1, Pro: 1, Cys: 1, Gly: 1 };
  function saeure(tr) { var a = 0, k; for (k = 0; k < 3; k++) a = a * 4 + REIHE.indexOf(PAAR[tr.charAt(k)]); return TAB[a]; }
  function kette(f) { var o = [], k, s; for (k = 0; k < N; k++) { s = saeure(f.substr(k * 3, 3)); o.push(s); if (s === "Stopp") break; } return o; }
  var K0 = kette(ORIG), DNA = el("ge-dna"), knopf = [], perle = [];
  /* Tripletts als Knöpfe aufbauen */
  for (i = 0; i < N; i++) {
    var g = document.createElement("div"), z = document.createElement("div"), p = document.createElement("div"), k;
    g.className = "ge-triplett"; z.className = "ge-basen"; p.className = "ge-saeure";
    for (k = 0; k < 3; k++) { var b = document.createElement("button"); b.type = "button"; b.setAttribute("data-i", i * 3 + k); z.appendChild(b); knopf.push(b); }
    g.appendChild(z); g.appendChild(p); DNA.appendChild(g); perle.push(p);
  }
  DNA.addEventListener("click", function (e) { var b = e.target; while (b && b !== DNA && !b.getAttribute("data-i")) b = b.parentNode; if (b && b !== DNA) { wo = +b.getAttribute("data-i"); zeichne(); } });
  function tue(was) {
    if (was === "neu") { folge = ORIG; rest = WEITER; art = "original"; zeichne(); return; }
    var alles = folge + rest;
    if (was === "weg") { alles = alles.slice(0, wo) + alles.slice(wo + 1); art = "raster"; }
    else if (was === "rein") { alles = alles.slice(0, wo) + "A" + alles.slice(wo); art = "raster"; }
    else { alles = alles.slice(0, wo) + was + alles.slice(wo + 1); if (art !== "raster") art = "tausch"; }
    folge = alles.slice(0, N * 3); rest = alles.slice(N * 3) + (was === "weg" ? "G" : ""); if (folge === ORIG) { art = "original"; rest = WEITER; } zeichne();
  }
  [].forEach.call(document.querySelectorAll("[data-tue]"), function (b) { b.addEventListener("click", function () { tue(b.getAttribute("data-tue")); }); });

  /* Bild: links rote Blutzellen in einer engen Ader, rechts der Blick in eine Zelle. Alles treibt ständig ein wenig. */
  var ORT = "../../assets/garden/bilder/genmutation/", C = el("ge-blut"), cx = C.getContext("2d"), B = 1000, H = 560, offen = 2, uhr = 0, ziel = 0, ist = 0, o2 = 100, sichel = false, blass = 0, WAND = null;
  var RUHIG = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches, LX = 772, LY = 286, LR = 214, VB = 640, ZE = [], HB = [], O2 = [], zellen = new Image(), hbs = new Image();
  function da() { if (!--offen) { for (var k = 0; k < 240; k++) schritt(.04); male(); weiter(); } }
  zellen.onload = da; hbs.onload = da; zellen.src = ORT + "zellen.webp"; hbs.src = ORT + "hb.webp";
  function gauss() { return (Math.random() + Math.random() + Math.random() - 1.5) * 1.63; }
  function halb(x) { return 212 - 142 * Math.exp(-Math.pow((x - 420) / 105, 2)); }                    /* halbe Weite der Ader, in der Mitte eng */
  for (i = 0; i < 13; i++) ZE.push({ x: -40 + i * 53, y: (zufall(i + 3) - .5) * 240, vx: 0, vy: 0, w: zufall(i + 30) * 6.28, vw: (zufall(i + 50) - .5) * .5, s: zufall(i + 70) * 16, vs: (zufall(i + 80) - .5) * 2.2, q: 0, tr: .5 + zufall(i + 90), a: 1 });
  var REI = [-122, -86, -18, 18, 86, 122]; (function () {                                            /* Plätze in den Fasern: Reihen aus versetzten Paaren */
    var n = 0; REI.forEach(function (y, r) { var br = Math.sqrt(Math.max(0, 190 * 190 - y * y)) - 12, m = Math.floor(2 * br / 35), k; for (k = 0; k < m; k++) { var x = (k - (m - 1) / 2) * 35 + (r % 2 ? 8 : -8); HB.push({ fx: x, fy: y + 6 * Math.sin(x * .03 + Math.floor(r / 2)), x: 0, y: 0, vx: 0, vy: 0, w: zufall(n) * 6.28, vw: 0, b: Math.floor(zufall(n + 40) * 6), tr: zufall(n + 90), q: 0 }); n++; } });
    HB.forEach(function (h, j) { var r = 185 * Math.sqrt((j + .5) / HB.length), w = j * 2.4; h.x = r * Math.cos(w); h.y = r * Math.sin(w); });
    for (n = 0; n < 34; n++) { var w = zufall(n + 200) * 6.28, r = 190 * Math.sqrt(zufall(n + 300)); O2.push({ x: r * Math.cos(w), y: r * Math.sin(w), vx: 0, vy: 0, w: w, a: 0, s: (n + .5) / 34 }); }
  })();
  function schritt(dt) {
    var i, j, a, b, x, y, q, n, l, h; uhr += dt; ist += (ziel - ist) * Math.min(1, dt * 1.6);
    ZE.forEach(function (z) {
      z.q += Math.max(-dt * .5, Math.min(dt * .5, ist - z.q)) * z.tr; h = halb(z.x); y = z.y / h; q = 46 * (212 / h) * (1 - .75 * y * y) * (1 - .62 * z.q); if (z.q > .5) { x = Math.exp(-Math.pow((z.x - 385) / 62, 2)); q *= 1 - x * (.90 + .10 * Math.sin(uhr * .7 + z.tr * 9)); }
      z.vx += (q - z.vx) * dt * 2.6; z.vy += gauss() * 7 * Math.sqrt(dt); z.vy *= Math.exp(-dt * 1.4); l = 34 * (1 - .15 * z.q); n = h - l; if (n < 12) n = 12; if (Math.abs(z.y) > n) z.vy -= (Math.abs(z.y) - n) * (z.y > 0 ? 1 : -1) * 7 * dt;
      z.x += z.vx * dt; z.y += z.vy * dt; z.w += (z.vw * (1 - .7 * z.q) + y * -.25) * dt; z.s = (z.s + z.vs * (1 - .85 * z.q) * dt + 16) % 16;
      if (z.x > VB + 70) { l = true; ZE.forEach(function (o) { if (o.x < -5) l = false; }); if (l) { z.x = -70; z.y = (Math.random() - .5) * 260; z.vx = 40; } else z.x = VB + 71; }
    });
    for (i = 0; i < ZE.length; i++) for (j = 0; j < i; j++) { a = ZE[i]; b = ZE[j]; if (a.x > VB + 60 || b.x > VB + 60) continue; x = a.x - b.x; y = a.y - b.y; q = Math.sqrt(x * x + y * y) + .1; n = 66; if (q < n) { q = (n - q) / q * 5 * dt; a.vx += x * q; a.vy += y * q; b.vx -= x * q; b.vy -= y * q; a.x += x * q * .10; a.y += y * q * .16; b.x -= x * q * .10; b.y -= y * q * .16; } }
    HB.forEach(function (h) {
      h.q += ((ist > .10 + .55 * h.tr ? 1 : 0) - h.q) * Math.min(1, dt * 1.5); l = h.q; var k = 1 - l; h.vx += gauss() * (52 * k + 5) * Math.sqrt(dt); h.vy += gauss() * (52 * k + 5) * Math.sqrt(dt); h.vx += (h.fx - h.x) * 7 * l * dt; h.vy += (h.fy - h.y) * 7 * l * dt; q = Math.exp(-dt * (1.5 + 3.4 * l)); h.vx *= q; h.vy *= q; h.x += h.vx * dt; h.y += h.vy * dt;
      q = Math.sqrt(h.x * h.x + h.y * h.y); if (q > 192) { h.vx -= h.x / q * (q - 192) * 9 * dt; h.vy -= h.y / q * (q - 192) * 9 * dt; } h.vw += gauss() * 1.1 * k * Math.sqrt(dt); h.vw *= Math.exp(-dt * 1.2); h.w += h.vw * dt; x = Math.atan2(Math.sin(-h.w), Math.cos(-h.w)); h.w += x * l * Math.min(1, dt * 3);
    });
    for (i = 0; i < HB.length; i++) for (j = 0; j < i; j++) { a = HB[i]; b = HB[j]; if (a.q > .5 && b.q > .5) continue; x = a.x - b.x; y = a.y - b.y; q = x * x + y * y; if (q < 1225 && q > .1) { q = Math.sqrt(q); q = (35 - q) / q * 5 * dt; a.vx += x * q; a.vy += y * q; b.vx -= x * q; b.vy -= y * q; } }
    O2.forEach(function (o) { o.a += ((o.s < o2 / 100 ? 1 : 0) - o.a) * Math.min(1, dt * 2); o.vx += gauss() * 95 * Math.sqrt(dt); o.vy += gauss() * 95 * Math.sqrt(dt); o.vx *= Math.exp(-dt * 1.3); o.vy *= Math.exp(-dt * 1.3); o.x += o.vx * dt; o.y += o.vy * dt; o.w += dt * 1.5; q = Math.sqrt(o.x * o.x + o.y * o.y); if (q > 200) { o.vx -= o.x / q * (q - 200) * 12 * dt; o.vy -= o.y / q * (q - 200) * 12 * dt; } });
  }
  function ader(c, m) {                                         /* Wand der Ader mit flachen Zellen, nur einmal gemalt */
    var x, k, s, g; c.setTransform(m, 0, 0, m, 0, 0); g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#E3A58E"); g.addColorStop(.5, "#F0C6AE"); g.addColorStop(1, "#DD9C85"); c.fillStyle = g; c.fillRect(0, 0, B, H);
    for (k = 0; k < 260; k++) { x = zufall(k + 400) * B; var y = zufall(k + 700) * H; c.strokeStyle = k % 3 ? "rgba(170,92,74,.20)" : "rgba(255,238,224,.35)"; c.lineWidth = 1 + 2 * zufall(k + 900); c.beginPath(); c.moveTo(x, y); c.bezierCurveTo(x + 30, y + 8 * Math.sin(k), x + 60, y - 8 * Math.sin(k * 2), x + 95, y + 5 * Math.sin(k * 3)); c.stroke(); }
    function rand(d) { c.beginPath(); for (x = -10; x <= B + 10; x += 6) c.lineTo(x, H / 2 - halb(x) - d - 3 * Math.sin(x * .05)); for (x = B + 10; x >= -10; x -= 6) c.lineTo(x, H / 2 + halb(x) + d + 3 * Math.sin(x * .045 + 1)); c.closePath(); }
    rand(26); c.fillStyle = "#C97762"; c.fill(); rand(22); c.fillStyle = "#EDB59D"; c.fill(); rand(4); c.fillStyle = "#A9503F"; c.fill(); rand(0); g = c.createLinearGradient(0, H / 2 - 210, 0, H / 2 + 210); g.addColorStop(0, "#F3D9B4"); g.addColorStop(.25, "#FBEFD6"); g.addColorStop(.75, "#FBEFD6"); g.addColorStop(1, "#F0D2AB"); c.fillStyle = g; c.fill();
    for (k = 0; k < 10; k++) for (s = -1; s < 2; s += 2) { x = 30 + k * 72 + (s > 0 ? 30 : 0); y = H / 2 + s * (halb(x) + 12); c.save(); c.translate(x, y); c.rotate(Math.atan2(s * (halb(x + 5) - halb(x - 5)), 10)); c.scale(1, .33); c.beginPath(); c.arc(0, 0, 19, 0, 6.3); c.restore(); c.fillStyle = "#8E5A86"; c.fill(); }
  }
  function male() {
    if (offen > 0) return; var b = C.clientWidth || 800, f = Math.min(2, window.devicePixelRatio || 1), w = Math.round(Math.min(1600, b * f)), h = Math.round(w * H / B), m = w / B, k; if (C.width !== w || !WAND) { C.width = w; C.height = h; WAND = document.createElement("canvas"); WAND.width = w; WAND.height = h; ader(WAND.getContext("2d"), m); }
    cx.setTransform(1, 0, 0, 1, 0, 0); cx.globalAlpha = 1; cx.drawImage(WAND, 0, 0); cx.setTransform(m, 0, 0, m, 0, 0); var kraft = 1 - .78 * blass;
    ZE.forEach(function (z) { cx.save(); cx.translate(z.x + 5, H / 2 + z.y + 9); cx.rotate(z.w); cx.scale(1, .8); cx.globalAlpha = .13 * kraft; cx.fillStyle = "#5a2010"; cx.beginPath(); cx.arc(0, 0, 38 - 8 * z.q, 0, 6.3); cx.fill(); cx.restore();
      cx.save(); cx.translate(z.x, H / 2 + z.y); cx.rotate(z.w); var e = 1 + .35 * (1 - z.q) * Math.exp(-Math.pow((z.x - 420) / 80, 2)); cx.rotate(-z.w); cx.scale(e, 1 / Math.sqrt(e)); cx.rotate(z.w); var r = z.q * 8, r0 = Math.min(7, Math.floor(r)), n = r - r0, s0 = Math.floor(z.s) % 16, sn = z.s - Math.floor(z.s), G = 140;
      function teil(rr, ss, al) { if (al < .02) return; cx.globalAlpha = al * kraft; cx.drawImage(zellen, ss * 128, rr * 128, 128, 128, -G / 2, -G / 2, G, G); }
      teil(r0, s0, 1); teil(r0, (s0 + 1) % 16, sn); if (n > .02) { teil(r0 + 1, s0, n); teil(r0 + 1, (s0 + 1) % 16, n * sn); } cx.restore(); });
    /* Lupe: Blick in eine Zelle */
    cx.save(); cx.globalAlpha = 1; cx.shadowColor = "rgba(70,20,10,.45)"; cx.shadowBlur = 26 * m; cx.shadowOffsetY = 7 * m; cx.fillStyle = "#F7E3D6"; cx.beginPath(); cx.arc(LX, LY, LR, 0, 6.3); cx.fill(); cx.restore(); cx.save(); cx.beginPath(); cx.arc(LX, LY, LR, 0, 6.3); cx.clip();
    var g = cx.createRadialGradient(LX, LY, 40, LX, LY, LR); g.addColorStop(0, "#F9DDD0"); g.addColorStop(1, "#E3A898"); cx.fillStyle = g; cx.fillRect(LX - LR, LY - LR, 2 * LR, 2 * LR);
    HB.forEach(function (h) { cx.save(); cx.translate(LX + h.x, LY + h.y); cx.globalAlpha = .16 * (1 - blass); cx.fillStyle = "#4a1508"; cx.beginPath(); cx.arc(3, 5, 20, 0, 6.3); cx.fill(); cx.globalAlpha = 1 - blass; cx.rotate(h.w); cx.drawImage(hbs, h.b * 112, sichel ? 112 : 0, 112, 112, -22, -22, 44, 44); cx.restore(); });
    O2.forEach(function (o) { if (o.a < .03) return; cx.save(); cx.translate(LX + o.x, LY + o.y); cx.rotate(o.w); cx.globalAlpha = o.a * (1 - blass); cx.fillStyle = "#2F6FB2"; cx.strokeStyle = "#143a63"; cx.lineWidth = 1.2; cx.beginPath(); cx.arc(4, 0, 5, 0, 6.3); cx.stroke(); cx.fill(); cx.beginPath(); cx.arc(-4, 0, 5, 0, 6.3); cx.stroke(); cx.fill(); cx.restore(); });
    cx.restore(); cx.globalAlpha = 1; cx.strokeStyle = T; cx.lineWidth = 5; cx.beginPath(); cx.arc(LX, LY, LR, 0, 6.3); cx.stroke();
  }
  var dran = 0, letzte = 0; function sichtbar() { var r = C.getBoundingClientRect(); return !document.hidden && r.bottom > 0 && r.top < innerHeight; }
  function weiter() { if (!dran && !RUHIG) { letzte = 0; dran = requestAnimationFrame(bild); } }
  function bild(z) { dran = 0; if (offen > 0 || !sichtbar()) return; if (!letzte) letzte = z - 33; var dt = (z - letzte) / 1000; if (dt >= .028) { letzte = z; dt = Math.min(.08, dt); blass += ((leer ? 1 : 0) - blass) * Math.min(1, dt * 3); schritt(dt / 2); schritt(dt / 2); male(); } dran = requestAnimationFrame(bild); }
  var leer = false; addEventListener("scroll", weiter, { passive: true }); addEventListener("resize", function () { WAND = null; male(); weiter(); }); document.addEventListener("visibilitychange", weiter);

  function zeichne() {
    var ke = kette(folge), k, neu_ = 0, erste = -1, stopp = ke[ke.length - 1] === "Stopp", x, folgeText;
    knopf.forEach(function (b, j) {
      var c = folge.charAt(j), an = c !== ORIG.charAt(j); b.textContent = c; b.className = "ge-b ge-" + c + (an ? " ge-neu" : ""); b.setAttribute("aria-pressed", String(j === wo));
      b.setAttribute("aria-label", "Triplett " + (Math.floor(j / 3) + 1) + ", Base " + c + (an ? ", geändert" : ""));
    });
    for (k = 0; k < N; k++) {
      var s = ke[k], anders = s !== K0[k]; if (anders) { neu_++; if (erste < 0) erste = k; }
      perle[k].innerHTML = s ? "<b>" + s + "</b><span>" + (NAME[s] || "Hier endet die Kette") + "</span>" : "<b>–</b><span>fehlt</span>"; perle[k].className = "ge-saeure " + (!s || s === "Stopp" ? "ge-stopp" : MEIDET[s] ? "ge-meidet" : "ge-mag") + (anders ? " ge-neu" : "");
    }
    el("ge-wo").textContent = "Triplett " + (Math.floor(wo / 3) + 1) + ", Base " + (wo % 3 + 1) + " (" + folge.charAt(wo) + ")";
    /* Was ist am Protein anders? */
    if (art === "original") x = "Das ist das Original. Tippe eine Base an und tausche sie.";
    else if (stopp) x = "Triplett " + ke.length + " bedeutet jetzt Stopp. Die Kette bricht ab. Das Protein ist viel zu kurz.";
    else if (neu_ === 0) x = "Die DNA ist anders, das Protein ist gleich. Mehrere Tripletts stehen für dieselbe Aminosäure.";
    else if (art === "raster") x = "Ab Triplett " + (erste + 1) + " wird falsch gelesen. Fast alle Aminosäuren danach sind anders.";
    else x = neu_ === 1 ? "1 Aminosäure ist anders: Statt " + NAME[K0[erste]] + " steht jetzt " + NAME[ke[erste]] + "." : neu_ + " Aminosäuren sind anders.";
    if (el("ge-text").textContent !== x) el("ge-text").textContent = x;
    /* Was weiß man über die Folge? */
    o2 = +el("ge-o2").value; var f6 = folge.slice(0, 15) + "|" + folge.slice(18), o6 = ORIG.slice(0, 15) + "|" + ORIG.slice(18), nur6 = neu_ === 1 && erste === 5 && art === "tausch", a6 = ke[5], sichelt = nur6 && a6 === "Val";
    if (art === "original" || !stopp && neu_ === 0) folgeText = "Gesund: Die Blutzellen sind rund und biegsam.";
    else if (sichelt) folgeText = o2 < 45 ? "Wenig Sauerstoff: Die Hämoglobine haften aneinander und bilden lange Fasern. Die Zelle wird zur Sichel. Sie ist steif und kann enge Adern verstopfen." : "Viel Sauerstoff: Die Zelle ist noch rund. Schiebe den Regler auf „wenig“.";
    else if (nur6 && a6 === "Lys") folgeText = "Bekannt als Hämoglobin C: Sind beide Allele betroffen, entsteht eine leichte Blutarmut. Sichelzellen entstehen nicht.";
    else if (nur6 && a6 === "Ala") folgeText = "Diese Mutation ist selten. Bei Menschen mit 1 betroffenen Allel fand man bisher keine Sichelzellen.";
    else if (stopp || art === "raster") folgeText = "Es entsteht kein brauchbares Hämoglobin aus diesem Gen. Sind beide Allele betroffen, führt das zu schwerer Blutarmut.";
    else folgeText = "Das Modell weiß nicht, ob diese Änderung krank macht. Das muss man untersuchen.";
    if (el("ge-folge").textContent !== folgeText) el("ge-folge").textContent = folgeText;
    var gut = art === "original" || !stopp && neu_ === 0 || sichelt; leer = !gut; sichel = sichelt; el("ge-leer").style.display = gut ? "none" : "block";
    el("ge-o2o").textContent = o2 < 45 ? "wenig" : o2 > 65 ? "viel" : "mittel"; el("ge-o2").disabled = !gut;
    ziel = sichelt ? 1 - zw(o2, 12, 62) : 0; if (RUHIG && offen < 1) { ist = ziel; blass = leer ? 1 : 0; for (k = 0; k < 220; k++) schritt(.04); male(); } weiter();
  }
  el("ge-o2").addEventListener("input", zeichne); zeichne();
})();
