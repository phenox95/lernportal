/* Der Blutkreislauf: Anstrengung wählen oder eine Blutzelle von Station zu Station begleiten (ES5, Canvas) */
(function () {
  "use strict";
  var ORT = "../../assets/garden/bilder/herz/", TAKTE = 12;
  function el(id) { return document.getElementById(id); }
  var C = el("he-bild"), g = C.getContext("2d"), ruhig = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  /* Werte in Milliliter pro Minute: Ruhe, leichte und sehr starke Anstrengung (OpenStax, Anatomy and Physiology, Kapitel 20.4) */
  var WERT = { gesamt: [5800, 9500, 17500], puls: [75, 105, 185], gehirn: [750, 750, 750], bauch: [2000, 1500, 1000], nieren: [1100, 900, 600], muskel: [1200, 4500, 12500] };
  var ORGAN = [["gehirn", "Gehirn", 558, 168], ["bauch", "Leber und Darm", 692, 100], ["nieren", "Nieren", 826, 170], ["muskel", "Muskeln", 938, 250]];
  var kraft = 0, zeit = 0, B = {}, fehlen = 0, grund = null, breit = 0, dichte = 1, uhr = null, vorher = 0, station = -1, ziel = 0, ort = 0;
  function wert(n) { var w = WERT[n], x = kraft / 50; return x <= 1 ? w[0] + (w[1] - w[0]) * x : w[1] + (w[2] - w[1]) * (x - 1); }
  function zahl(x, n) { return x.toFixed(n).replace(".", ","); }

  /* Wege als Punktfolgen, gleichmäßig unterteilt */
  function kurve(P) {
    var L = [], i, k, a, b, c, d, t, n = P.length, x, y;
    for (i = 0; i < n - 1; i++) {
      a = P[Math.max(i - 1, 0)]; b = P[i]; c = P[i + 1]; d = P[Math.min(i + 2, n - 1)];
      for (k = 0; k < 24; k++) {
        t = k / 24;
        x = 0.5 * (2 * b[0] + (c[0] - a[0]) * t + (2 * a[0] - 5 * b[0] + 4 * c[0] - d[0]) * t * t + (3 * b[0] - a[0] - 3 * c[0] + d[0]) * t * t * t);
        y = 0.5 * (2 * b[1] + (c[1] - a[1]) * t + (2 * a[1] - 5 * b[1] + 4 * c[1] - d[1]) * t * t + (3 * b[1] - a[1] - 3 * c[1] + d[1]) * t * t * t);
        L.push([x, y]);
      }
    }
    L.push(P[n - 1]); L.s = [0]; for (i = 1; i < L.length; i++) L.s.push(L.s[i - 1] + Math.sqrt(Math.pow(L[i][0] - L[i - 1][0], 2) + Math.pow(L[i][1] - L[i - 1][1], 2)));
    L.lang = L.s[L.length - 1]; return L;
  }
  function punkt(L, s) {
    var a = 0, b = L.length - 1, m, f, q; s = Math.max(0, Math.min(L.lang - 0.01, s));
    while (b - a > 1) { m = (a + b) >> 1; if (L.s[m] <= s) a = m; else b = m; }
    f = (s - L.s[a]) / (L.s[b] - L.s[a] || 1); q = [L[a][0] + (L[b][0] - L[a][0]) * f, L[a][1] + (L[b][1] - L[a][1]) * f, L[b][0] - L[a][0], L[b][1] - L[a][1]];
    m = Math.sqrt(q[2] * q[2] + q[3] * q[3]) || 1; q[2] /= m; q[3] /= m; return q;
  }
  var AORTA = [[452, 320], [462, 262], [510, 226], [640, 216], [780, 228], [822, 290], [822, 420]], LUNGE_HIN = [[480, 340], [476, 296], [420, 268], [300, 250], [246, 210], [250, 140], [322, 120]], LUNGE_HER = [[678, 120], [738, 136], [748, 210], [700, 290], [610, 314], [534, 312]];
  var S = {}, KAP = {};
  S.hin = kurve(LUNGE_HIN); S.her = kurve(LUNGE_HER);
  ORGAN.forEach(function (o) {
    var y = o[2];
    S["a-" + o[0]] = kurve(AORTA.concat([[822, (420 + y - 40) / 2], [822, y - 40], [800, y - 4], [640, y]]));
    S["v-" + o[0]] = kurve([[360, y], [200, y - 4], [178, y - 40], [178, (y - 40 + 400) / 2], [178, 400], [205, 362], [300, 352], [405, 366]]);
    KAP[o[0]] = netz(360, 640, y, o[0] === "muskel" ? 34 : 44, 6, true);
  });
  KAP.lunge = netz(322, 678, 120, 74, 9, false);
  S.vorhofR = kurve([[405, 366], [428, 378], [444, 421], [466, 450], [482, 425], [480, 340]]);
  S.vorhofL = kurve([[534, 312], [512, 332], [513, 369], [530, 416], [504, 392], [472, 357], [452, 320]]);
  function netz(x0, x1, y, h, n, rueck) {
    var K = [], i, f, z;
    for (i = 0; i < n; i++) {
      f = n > 1 ? i / (n - 1) * 2 - 1 : 0; z = (i % 2 ? 1 : -1) * h * 0.13;
      K.push([[x0, y], [x0 + (x1 - x0) * 0.16, y + f * h * 0.7], [x0 + (x1 - x0) * 0.34, y + f * h + z], [x0 + (x1 - x0) * 0.5, y + f * h - z], [x0 + (x1 - x0) * 0.66, y + f * h + z], [x0 + (x1 - x0) * 0.84, y + f * h * 0.7], [x1, y]]);
      if (rueck) K[i].reverse(); K[i] = kurve(K[i]);
    }
    return K;
  }

  /* Adern zeichnen: dunkler Rand, Farbe, Lichtkante */
  function strich(c, L, b, f) { var i; c.beginPath(); c.moveTo(L[0][0], L[0][1]); for (i = 1; i < L.length; i++) c.lineTo(L[i][0], L[i][1]); c.lineWidth = b; c.strokeStyle = f; c.stroke(); }
  var ROT = ["#7A1712", "#C9372B", "#E9766A"], BLAU = ["#14274F", "#2F5DA8", "#7FA3DB"];
  function ader(c, L, b, F, rand) { if (rand) strich(c, L, b + 12, "#F3F5E9"); strich(c, L, b, F[0]); strich(c, L, b - 5, F[1]); c.save(); c.translate(-b * 0.17, -b * 0.17); c.globalAlpha = 0.55; strich(c, L, b * 0.16, F[2]); c.restore(); }
  function dick(n) { return 12 + 30 * Math.sqrt(wert(n) / 12500); }
  function bild(c, n, x, y, b, dreh) { var i = B[n]; if (!i) return; c.save(); c.translate(x, y); if (dreh) c.rotate(dreh); c.drawImage(i, -b / 2, -b * i.height / i.width / 2, b, b * i.height / i.width); c.restore(); }
  function hinten() {
    var c, f, i, fett = Math.max(27, 15.5 * 760 / (C.clientWidth || 600));
    if (!grund) grund = document.createElement("canvas");
    grund.width = C.width; grund.height = C.height; c = grund.getContext("2d"); c.setTransform(C.width / 760, 0, 0, C.width / 760, -130 * C.width / 760, 0); c.lineCap = "round"; c.lineJoin = "round";
    bild(c, "lunge", 500, 112, 262);
    ORGAN.forEach(function (o) { if (o[0] === "muskel") bild(c, "muskel", 500, o[2], 42, Math.PI / 2); else bild(c, o[0], 500, o[2], o[3]); });
    function haar(K, b, links) { f = c.createLinearGradient(330, 0, 670, 0); f.addColorStop(0.25, links ? "#2F5DA8" : "#2F5DA8"); f.addColorStop(0.5, "#7C3A78"); f.addColorStop(0.75, "#C9372B"); K.forEach(function (L) { strich(c, L, b + 3, "rgba(250,248,240,.55)"); strich(c, L, b, f); }); }
    haar(KAP.lunge, 6); ORGAN.forEach(function (o) { haar(KAP[o[0]], 3 + 5 * Math.sqrt(wert(o[0]) / 12500)); });
    ORGAN.forEach(function (o) { var y = o[2], b = dick(o[0]); ader(c, S["v-" + o[0]].slice(0, 42), b, BLAU); ader(c, S["a-" + o[0]].slice(-42), b, ROT); });
    ader(c, S["v-muskel"].slice(48), 38, BLAU); ader(c, S.her, 36, ROT); ader(c, S.hin, 36, BLAU);
    ader(c, kurve(AORTA), 38, ROT, true); ader(c, S["a-muskel"].slice(120, -48), 38, ROT);
    c.font = "700 " + fett + "px Andika,Verdana,sans-serif"; c.fillStyle = "#0A0F0A"; c.strokeStyle = "#F3F5E9"; c.lineWidth = fett * 0.3;
    function wort(t, x, y, w) { c.textAlign = w || "left"; c.strokeText(t, x, y); c.fillText(t, x, y); }
    ORGAN.forEach(function (o) { wort(o[1], 206, o[2] - 26 - (dick(o[0]) - 20) / 2); }); wort("Lunge", 262, 60); wort("Herz", 262, 440);
  }

  /* Blutzellen: jede läuft Herz, Lunge, Herz, Organ und zurück */
  var Z = [], TEIL = ["vorhofR", "hin", "lunge", "her", "vorhofL", "a", "organ", "v"];
  function weg(z) { var n = TEIL[z.t]; return n === "lunge" ? KAP.lunge[z.k % KAP.lunge.length] : n === "organ" ? KAP[z.o][z.k % KAP[z.o].length] : n === "a" || n === "v" ? S[n + "-" + z.o] : S[n]; }
  function waehle() { var s = 0, r, i; ORGAN.forEach(function (o) { s += wert(o[0]); }); r = Math.random() * s; for (i = 0; i < 4; i++) { r -= wert(ORGAN[i][0]); if (r <= 0) return ORGAN[i][0]; } return "muskel"; }
  function start() {
    var i, z, l, r; Z = [];
    for (i = 0; i < 300; i++) {
      z = { o: waehle(), k: Math.floor(Math.random() * 99), q: Math.random() * 2 - 1, d: Math.random() * 16, w: Math.random() * 6 }; z.t = 0; for (r = 0, l = 0; l < 8; l++) { z.t = l; r += weg(z).lang / tempo(l); } r *= Math.random(); z.t = 0;
      for (l = weg(z).lang / tempo(z.t); r > l; l = weg(z).lang / tempo(z.t)) { r -= l; z.t = (z.t + 1) % 8; } z.s = r * tempo(z.t); Z.push(z);
    }
  }
  function tempo(t) { return t === 2 || t === 6 ? 0.42 : t === 0 || t === 4 ? 0.6 : 1; }
  function blau(z) { var t = z.t; return t < 2 || t === 7 || (t === 2 && z.s < weg(z).lang / 2) || (t === 6 && z.s > weg(z).lang / 2); }
  function zelle(z, gross) {
    var L = weg(z), p = punkt(L, z.s), haar = z.t === 2 || z.t === 6, b = haar ? 0 : (z.t === 5 || z.t === 7) && p[1] > 500 && p[0] > 192 && p[0] < 808 ? Math.max(0, dick(z.o) / 2 - 10) : 9, r = gross || (haar ? 8 : 10.5), n = Math.floor(z.d + z.s * 0.03) % 16, i = B.zellen; if (z.t === 0 || z.t === 4) b = 6 + 16 * Math.sin(Math.PI * Math.min(1, z.s / L.lang * 1.15));
    if (!i) return; g.save(); g.translate(p[0] - p[3] * z.q * b, p[1] + p[2] * z.q * b); g.rotate(z.w + z.s * 0.006); g.drawImage(i, n * 48, blau(z) ? 0 : 48, 48, 48, -r * 1.15, -r * 1.15, r * 2.3, r * 2.3); g.restore();
  }
  /* Herzbild im Takt: 12 Bilder je Schlag */
  function herz() { var i = B.takt, n = Math.floor((zeit * wert("puls") / 60 * (station >= 0 ? 0.4 : 1)) % 1 * TAKTE); if (i) g.drawImage(i, (n % 4) * 420, Math.floor(n / 4) * 440, 420, 440, 500 - 126, 377 - 134, 252, 264); }

  /* Stationen einer Blutzelle */
  var STATION = [
    [0, 0.25, "Rechter Vorhof", "Das Blut kommt aus dem Körper. Es enthält wenig Sauerstoff und viel Kohlenstoffdioxid."],
    [0, 0.72, "Rechte Kammer", "Die rechte Kammer zieht sich zusammen. Sie drückt das Blut zur Lunge."],
    [1, 0.6, "Lungenarterie", "Diese Arterie führt sauerstoffarmes Blut vom Herzen weg zur Lunge."],
    [2, 0.5, "Lunge", "In den Haaradern gibt das Blut Kohlenstoffdioxid ab. Es nimmt Sauerstoff auf."],
    [3, 0.45, "Lungenvene", "Das Blut ist jetzt reich an Sauerstoff. Es fließt zurück zum Herzen."],
    [4, 0.2, "Linker Vorhof", "Das Blut kommt aus der Lunge. Durch die Segelklappe fließt es in die linke Kammer."],
    [4, 0.6, "Linke Kammer", "Hier ist der Muskel am dicksten. Er drückt das Blut in den ganzen Körper."],
    [5, 0.36, "Aorta", "Die Aorta ist die größte Arterie. Von ihr zweigen die Adern zu den Organen ab."],
    [6, 0.5, "Muskel", "In den Haaradern gibt das Blut Sauerstoff an die Zellen ab. Es nimmt Kohlenstoffdioxid auf."],
    [7, 0.6, "Hohlvene", "Das Blut fließt zurück zum rechten Vorhof. Die Runde beginnt von vorn."]];
  var F = { o: "muskel", k: 2, q: 0, d: 3, w: 0, t: 0, s: 0 };
  function lage(i) { var st = STATION[i % 10], n, x = Math.floor(i / 10) * 8 + st[0]; F.t = st[0]; n = weg(F).lang; return x + st[1] + 0 * n; }
  function setze(x) { F.t = Math.floor(x) % 8; F.s = (x % 1) * weg(F).lang; }

  function male(dt) {
    var i, z, p, v = 92 * wert("gesamt") / 5800, l; zeit += dt;
    if (station >= 0) { i = lage(ziel); if (ort < i) { l = Math.max(0.35, Math.min(1.1, (i - ort) * 1.6)); ort = Math.min(i, ort + dt * l); } setze(ort); v *= 0.35; }
    var schub = 0.55 + 0.9 * Math.pow(Math.max(0, Math.sin((zeit * wert("puls") / 60 * (station >= 0 ? 0.4 : 1) - 0.22) * 2 * Math.PI)), 1.5);
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, C.width, C.height); if (grund) g.drawImage(grund, 0, 0); g.setTransform(C.width / 760, 0, 0, C.width / 760, -130 * C.width / 760, 0);
    herz();
    if (station >= 0) g.globalAlpha = 0.45;
    for (i = 0; i < Z.length; i++) {
      z = Z[i]; z.s += dt * v * tempo(z.t) * (z.t === 5 || z.t === 1 ? schub * 1.05 : 1); l = weg(z).lang;
      if (z.s > l) { z.s -= l; z.t = (z.t + 1) % 8; if (z.t === 0) z.o = waehle(); z.s = Math.min(z.s, weg(z).lang - 1); }
      zelle(z);
    }
    g.globalAlpha = 1;
    if (station >= 0) { p = punkt(weg(F), F.s); g.beginPath(); g.arc(p[0], p[1], 34, 0, 7); g.lineWidth = 12; g.strokeStyle = "#F3F5E9"; g.stroke(); g.lineWidth = 6; g.strokeStyle = "#0A0F0A"; g.stroke(); zelle(F, 23); }
  }
  function schleife(t) { uhr = null; var dt = Math.min(0.05, (t - vorher) / 1000 || 0); vorher = t; if (sicht) { male(dt); los(); } }
  function los() { if (!uhr && (!ruhig || (station >= 0 && ort < lage(ziel)))) uhr = requestAnimationFrame(schleife); }
  var sicht = true; if (window.IntersectionObserver) new IntersectionObserver(function (e) { sicht = e[e.length - 1].isIntersecting; if (sicht) { vorher = performance.now(); los(); } }).observe(C);

  function groesse() { var b = C.clientWidth; if (!b) return; dichte = Math.min(2, window.devicePixelRatio || 1); breit = b; C.width = Math.round(b * dichte); C.height = Math.round(C.width / 0.76); hinten(); male(0); }
  function werte() {
    var ges = wert("gesamt"), p = wert("puls"), t = kraft < 12 ? "Ruhe" : kraft < 38 ? "langsames Gehen" : kraft < 65 ? "leichte Anstrengung, zum Beispiel schnelles Gehen" : kraft < 88 ? "starke Anstrengung, zum Beispiel Dauerlauf" : "sehr starke Anstrengung, zum Beispiel Sprint";
    el("he-ko").textContent = t; el("he-k").setAttribute("aria-valuetext", t);
    el("he-puls").textContent = Math.round(p); el("he-schlag").textContent = Math.round(ges / p) + " ml"; el("he-min").textContent = zahl(ges / 1000, 1) + " l"; el("he-runde").textContent = "etwa " + Math.round(5000 / ges * 60) + " Sekunden";
    ORGAN.forEach(function (o) { var w = wert(o[0]); el("he-" + o[0]).textContent = zahl(w / 1000, 1) + " l"; el("he-b-" + o[0]).style.width = Math.max(1, w / 12500 * 100) + "%"; });
  }
  var warte = null;
  el("he-k").addEventListener("input", function () { kraft = +this.value; if (station >= 0) ende(); werte(); if (!warte) warte = setTimeout(function () { warte = null; hinten(); if (ruhig) male(0); }, 60); });
  function ende() { station = -1; el("he-text").innerHTML = "Wähle, wie stark sich der Körper anstrengt. Oder begleite eine Blutzelle auf ihrem Weg."; el("he-weiter").textContent = "Blutzelle begleiten"; el("he-ende").hidden = true; if (ruhig) male(0); }
  el("he-weiter").addEventListener("click", function () {
    if (station < 0) { station = 0; ziel = 0; ort = lage(0); } else { ziel++; station = ziel % 10; }
    var s = STATION[station]; el("he-text").innerHTML = "<b>" + (station + 1) + ". " + s[2] + ":</b> " + s[3]; this.textContent = "Nächste Station"; el("he-ende").hidden = false; vorher = performance.now(); if (ruhig) { ort = lage(ziel); male(0); } else los();
  });
  el("he-ende").addEventListener("click", ende);
  window.addEventListener("resize", function () { if (C.clientWidth !== breit) groesse(); });
  ["lunge", "gehirn", "bauch", "nieren", "muskel", "takt", "zellen"].forEach(function (n) { var i = new Image(); fehlen++; i.onload = function () { B[n] = i; if (!--fehlen) { groesse(); los(); } }; i.src = ORT + n + ".webp"; });
  werte(); start(); groesse(); if (document.fonts && document.fonts.ready) document.fonts.ready.then(groesse);
})();
