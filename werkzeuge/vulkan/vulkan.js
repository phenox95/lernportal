/* Der Ätna: Vulkan bauen. Der Regler zählt Ausbrüche (0 bis 10). Die Nachkommastelle ist die Phase im laufenden Ausbruch.
   Jedes Bild hängt nur vom Reglerwert und der Art des Magmas ab (ES5, für ältere Boards). */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg", T = "#1d2420", MX = 800, BO = 560, MAXN = 10;
  function el(id) { return document.getElementById(id); }
  function zw(t, a, b) { t = (t - a) / (b - a); t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }
  function zufall(n) { var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
  function rau(x, s) { var i = Math.floor(x), f = x - i; f = f * f * (3 - 2 * f); return (zufall(i + s * 57) * (1 - f) + zufall(i + 1 + s * 57) * f) * 2 - 1; }
  var S = el("vu-bild"), art = "zaeh", t = 0, laeuft = 0, letzte = 0;
  function neu(tag, a, wo) { var e = document.createElementNS(NS, tag), k; for (k in a) e.setAttribute(k, a[k]); (wo || S).appendChild(e); return e; }
  function gruppe() { return neu("g", {}, el("vu-teile")); }

  /* Form des Vulkans nach n Ausbrüchen (n darf krumm sein): Höhe über dem Boden an der Stelle x */
  function masse(a, n) { return a === "zaeh" ? { h: 345 * Math.pow(n / MAXN, .72), b: 150 + 330 * Math.pow(n / MAXN, .62) } : { h: 118 * Math.pow(n / MAXN, .8), b: 250 + 500 * Math.pow(n / MAXN, .55) }; }
  function hoehe(a, n, x) {
    if (n <= 0) return 0;
    var m = masse(a, n), r = Math.abs(x - MX) / m.b; if (r >= 1) return 0;
    var h = a === "zaeh" ? m.h * (Math.pow(1 - r, 1.45) * .9 + (1 - r) * .1) : m.h * Math.pow(1 - r * r, 1.15);
    h += rau(x / 46, 3) * (a === "zaeh" ? 7 : 3) * Math.min(1, (1 - r) * 5) * Math.min(1, n);
    h += rau(x / 15 + n * 7, 5) * (a === "zaeh" ? 2.2 : 1) * Math.min(1, (1 - r) * 5);
    var k = (a === "zaeh" ? 30 : 46), d = Math.abs(x - MX) / k;            /* Krater */
    if (d < 1) h -= (a === "zaeh" ? 26 : 15) * (1 - d * d) * Math.min(1, n / 1.5);
    return Math.max(h, 0);
  }
  function linie(a, n) { var p = [], x, m = masse(a, n); for (x = Math.max(6, MX - m.b); x <= Math.min(1594, MX + m.b); x += 7) p.push(x.toFixed(0) + " " + (BO - hoehe(a, n, x)).toFixed(1)); return p; }
  function flaeche(a, n) { var p = linie(a, n), m = masse(a, n); return "M" + Math.max(6, MX - m.b).toFixed(0) + " " + (BO + 3) + "L" + p.join("L") + "L" + Math.min(1594, MX + m.b).toFixed(0) + " " + (BO + 3) + "Z"; }

  /* Reihenfolge von hinten nach vorn */
  var gWolke = gruppe(), gKegel = gruppe(), gStrom = gruppe(), gSchlot = gruppe(), gVorn = gruppe(), i, k;
  var andere = neu("path", { fill: "none", stroke: T, "stroke-width": 3.5, "stroke-dasharray": "3 11", "stroke-linecap": "round" }, gWolke);
  /* Aschewolke: Ballen mit Tuschrand, sie steigen aus dem Krater und driften nach rechts */
  var BALL = [];
  for (i = 0; i < 46; i++) BALL.push({ s: i / 46, w: zufall(i + 3) * 2 - 1, r: .7 + .6 * zufall(i + 40), e: neu("path", { stroke: "#3b3733", "stroke-width": 2.6, "stroke-linejoin": "round" }, gWolke) });
  function ballen(x, y, r, n) {
    var d = "", j, w, q, m = 9;
    for (j = 0; j <= m; j++) { w = j / m * Math.PI * 2; q = r * (.88 + .14 * zufall(n * 13 + j % m)); d += j ? "A" + (r * .42).toFixed(1) + " " + (r * .42).toFixed(1) + " 0 0 1 " + (x + q * Math.cos(w)).toFixed(1) + " " + (y + q * Math.sin(w)).toFixed(1) : "M" + (x + q * Math.cos(w)).toFixed(1) + " " + (y + q * Math.sin(w)).toFixed(1); }
    return d + "Z";
  }
  /* Lagen: je Ausbruch eine Aschelage (nur zäh) und eine Lavalage */
  var LAGE = [];
  for (i = MAXN; i > 0; i--) for (k = 1; k >= 0; k--) {
    var g = neu("g", {}, gKegel); LAGE.push({ n: i, oben: k, f: neu("path", { stroke: T, "stroke-width": 2 }, g), m: neu("path", {}, g) });
  }
  var strom = [neu("path", {}, gStrom), neu("path", {}, gStrom), neu("path", {}, gStrom), neu("path", {}, gStrom)];
  strom.forEach(function (e, j) { e.setAttribute("fill", "none"); e.setAttribute("stroke-linecap", "round"); e.setAttribute("stroke-linejoin", "round"); e.setAttribute("stroke", j < 2 ? "#7A1C0C" : "#F0661E"); });
  var kammer = neu("path", { fill: "url(#vu-glut)", stroke: T, "stroke-width": 4 }, gSchlot);
  var rohr = neu("path", { fill: "#6B625B", stroke: T, "stroke-width": 3 }, gSchlot), saeule = neu("path", { fill: "#E8561A", stroke: "#7A1C0C", "stroke-width": 2 }, gSchlot);
  var gas = []; for (i = 0; i < 34; i++) gas.push({ s: zufall(i + 700), w: zufall(i + 740) * 2 - 1, e: neu("circle", { fill: "#FFE9B0", stroke: "#7A1C0C", "stroke-width": 1.5 }, gSchlot) });
  var druck = []; for (i = 0; i < 6; i++) druck.push(neu("path", { fill: "none", stroke: T, "stroke-width": 5, "stroke-linecap": "round", "stroke-linejoin": "round" }, gSchlot));
  var brocken = []; for (i = 0; i < 26; i++) brocken.push({ w: zufall(i + 90) * 2 - 1, v: .5 + .5 * zufall(i + 120), s: zufall(i + 150), e: neu("path", { fill: "#E8561A", stroke: "#4a1208", "stroke-width": 2 }, gVorn) });

  function kegelspitze(n) { return BO - hoehe(art, n, MX); }
  function weg(n, seite, anteil) {                                 /* Lavastrom liegt auf dem Hang */
    var m = masse(art, n), L = m.b * anteil, p = [], x; if (L < 14) return "";
    for (x = 24; x <= L; x += 8) p.push((MX + seite * x).toFixed(0) + " " + (BO - hoehe(art, n, MX + seite * x) + 1).toFixed(1));
    return p.length > 1 ? "M" + p.join("L") : "";
  }
  function schlotX(y) { return MX + 9 * Math.sin(y / 58) + 4 * Math.sin(y / 23); }
  function rohrform(y0, y1, b) { var a = [], c = [], y; for (y = y0; y < y1 + 10; y += 10) { a.push((schlotX(y) - b).toFixed(1) + " " + Math.min(y, y1).toFixed(1)); c.unshift((schlotX(y) + b).toFixed(1) + " " + Math.min(y, y1).toFixed(1)); } return "M" + a.concat(c).join("L") + "Z"; }

  function zeichne() {
    var n = Math.floor(t + 1e-6), f = t - n, zaeh = art === "zaeh"; if (n >= MAXN) { n = MAXN; f = 0; }
    var pDruck = zw(f, .02, .26) * (1 - zw(f, .5, .85)), steig = zw(f, .24, .48), aus = zw(f, .47, .56) * (1 - zw(f, .78, .95)), wachs = zw(f, .52, .95), jetzt = n + wachs;
    /* Lagen */
    LAGE.forEach(function (L) {
      var st = L.oben ? L.n : (zaeh ? L.n - .5 : L.n - .55), vor = L.oben ? (zaeh ? L.n - .5 : L.n - .55) : L.n - 1, bis = Math.min(st, jetzt), da = jetzt > vor + .01;
      L.f.setAttribute("display", da ? "inline" : "none"); L.m.setAttribute("display", da ? "inline" : "none"); if (!da) return;
      var d = flaeche(art, bis), z = zufall(L.n * 3 + L.oben);
      L.f.setAttribute("d", d); L.m.setAttribute("d", d);
      if (L.oben) { L.f.setAttribute("fill", zaeh ? (z > .5 ? "#6f6460" : "#645955") : (z > .5 ? "#5d5553" : "#6a5f5b")); L.m.setAttribute("fill", "url(#vu-lava)"); }
      else { L.f.setAttribute("fill", zaeh ? (z > .5 ? "#cfae7e" : "#c39a6c") : (z > .5 ? "#7c6d66" : "#867770")); L.m.setAttribute("fill", zaeh ? "url(#vu-asche)" : "url(#vu-lava)"); }
    });
    /* Vergleich */
    var za = el("vu-vgl").checked && t > 0; andere.setAttribute("display", za ? "inline" : "none"); if (za) andere.setAttribute("d", "M" + linie(zaeh ? "duenn" : "zaeh", Math.max(jetzt, .05)).join("L"));
    /* Magmakammer: wird mit dem Druck größer */
    var q = 1 + .10 * pDruck, d = "", j, w, kx = 235 * q, ky = 62 * q, oben = kegelspitze(jetzt);
    for (j = 0; j <= 40; j++) { w = j / 40 * Math.PI * 2; var u = 1 + .045 * Math.sin(w * 3 + 1) + .035 * Math.sin(w * 5 + 2); d += (j ? "L" : "M") + (MX + kx * u * Math.cos(w)).toFixed(1) + " " + (795 + ky * u * Math.sin(w)).toFixed(1); }
    kammer.setAttribute("d", d + "Z");
    var ob = oben + 3, unten = 795 - ky * .93;
    rohr.setAttribute("d", rohrform(ob, unten + 4, 12)); 
    var kopf = f > 0 ? unten - (unten - ob) * (steig - zw(f, .84, 1) * .75) : unten - (unten - ob) * .25; if (f === 0 && n === 0) kopf = unten;
    if (f > 0 && n > 0) kopf = Math.min(kopf, unten - (unten - ob) * .25);
    saeule.setAttribute("d", kopf < unten - 6 ? rohrform(kopf, unten + 10, 9.5) : "");
    gas.forEach(function (g, i) {
      var lauf = (g.s + t * 1.4) % 1, y = unten + 40 - (unten + 40 - kopf) * lauf, inn = y < unten - 4, an = f > .02 && f < .9 && y > kopf + 6;
      g.e.setAttribute("display", an ? "inline" : "none"); if (!an) return;
      g.e.setAttribute("cx", (inn ? schlotX(y) + g.w * 5 : MX + g.w * 120 * (y - unten + 12) / 52).toFixed(1)); g.e.setAttribute("cy", y.toFixed(1)); g.e.setAttribute("r", zaeh ? 4.2 : 2.6);
    });
    /* Druckpfeile in der Kammer */
    [[-1, -.55], [-.35, -1], [.35, -1], [1, -.55], [-1, .45], [1, .45]].forEach(function (r, j) {
      var l = Math.sqrt(r[0] * r[0] + r[1] * r[1]), x0 = MX + r[0] * 118, y0 = 795 + r[1] * 22, s = 34 * pDruck, x1 = x0 + r[0] / l * s, y1 = y0 + r[1] / l * s * .75, a = Math.atan2(y1 - y0, x1 - x0), h = 11;
      druck[j].setAttribute("display", pDruck > .12 ? "inline" : "none");
      druck[j].setAttribute("d", "M" + x0 + " " + y0 + "L" + x1.toFixed(1) + " " + y1.toFixed(1) + "M" + (x1 - h * Math.cos(a - .6)).toFixed(1) + " " + (y1 - h * Math.sin(a - .6)).toFixed(1) + "L" + x1.toFixed(1) + " " + y1.toFixed(1) + "L" + (x1 - h * Math.cos(a + .6)).toFixed(1) + " " + (y1 - h * Math.sin(a + .6)).toFixed(1));
    });
    /* Lavaströme */
    var lang = zw(f, .5, .78) * (zaeh ? .42 : .97), weg_ = f > .5 && f < .985, kalt = zw(f, .8, .98);
    [[0, 1, 1], [1, -1, .8], [2, 1, 1], [3, -1, .8]].forEach(function (z) {
      var e = strom[z[0]]; e.setAttribute("display", weg_ ? "inline" : "none"); if (!weg_) return;
      e.setAttribute("d", weg(jetzt, z[1], lang * z[2])); e.setAttribute("stroke-width", (z[0] < 2 ? (zaeh ? 17 : 12) : (zaeh ? 11 : 7)) * (1 - .3 * kalt)); if (z[0] > 1) e.setAttribute("stroke", kalt > .6 ? "#8a3a24" : kalt > .25 ? "#C24A1C" : "#F0661E");
    });
    /* Wolke und Brocken */
    var stark = zaeh ? 1 : .24, decke = 90;
    BALL.forEach(function (b, i) {
      var alter = (f - .48 - b.s * .26) / .40, an = alter > 0 && alter < 1 && (zaeh || i % 4 === 0); b.e.setAttribute("display", an ? "inline" : "none"); if (!an) return;
      var h = Math.pow(alter, .6), ho = zaeh ? (oben - decke) : 110, y = oben - 6 - h * ho, br = zaeh ? 20 + h * h * 235 : 10 + 24 * h, x = MX + b.w * br + (zaeh ? 210 : 60) * Math.pow(alter, 2.2), r = (zaeh ? 21 + 72 * h : 9 + 14 * h) * b.r;
      b.e.setAttribute("d", ballen(x, Math.max(y, r + 8), r, i)); var g = Math.round((zaeh ? 118 : 200) + 62 * (zaeh ? alter : .6) + 22 * b.w); g = Math.min(g, 236); b.e.setAttribute("fill", "rgb(" + g + "," + (g - 6) + "," + (g - 14) + ")"); b.e.setAttribute("opacity", (1 - zw(alter, .72, 1)).toFixed(2));
    });
    brocken.forEach(function (b, i) {
      var a = (f - .48 - b.s * .24) / .14, an = a > 0 && a < 1 && (zaeh || i < 16); b.e.setAttribute("display", an ? "inline" : "none"); if (!an) return;
      var w = b.w * (zaeh ? 250 : 74) * b.v, ho = (zaeh ? 210 : 100) * b.v, x = MX + w * a, y = oben + 4 - 4 * ho * a * (1 - a) + a * a * (BO - hoehe(art, jetzt, MX + w) - oben), r = zaeh ? 5 + 6 * b.s : 4 + 3 * b.s;
      b.e.setAttribute("d", "M" + (x - r).toFixed(1) + " " + y.toFixed(1) + "L" + (x - r * .3).toFixed(1) + " " + (y - r).toFixed(1) + "L" + (x + r).toFixed(1) + " " + (y - r * .4).toFixed(1) + "L" + (x + r * .7).toFixed(1) + " " + (y + r * .8).toFixed(1) + "L" + (x - r * .5).toFixed(1) + " " + (y + r * .9).toFixed(1) + "Z");
    });
    /* Texte */
    var kopfz, satz;
    if (t === 0) { kopfz = "Vor dem ersten Ausbruch"; satz = "Unter dem flachen Boden sammelt sich Magma. Starte den ersten Ausbruch."; }
    else if (f === 0) { kopfz = "Nach " + n + (n === 1 ? " Ausbruch" : " Ausbrüchen"); satz = n === MAXN ? (zaeh ? "Ein steiler Schichtvulkan ist entstanden. Er besteht aus Lava und Asche." : "Ein flacher Schildvulkan ist entstanden. Er besteht fast nur aus Lava.") : "Der Vulkan ruht."; }
    else {
      kopfz = "Ausbruch " + (n + 1) + " von " + MAXN;
      satz = f < .26 ? "Magma sammelt sich in der Magmakammer. Der Druck steigt." : f < .48 ? (zaeh ? "Das zähe Magma steigt langsam im Schlot auf. Das Gas kann kaum entweichen." : "Das dünne Magma steigt im Schlot auf. Das Gas kann leicht entweichen.") : f < .8 ? (zaeh ? "Das Gas reißt das Magma in Stücke. Asche fliegt hoch, die Lava fließt nur ein kurzes Stück." : "Der Vulkan bricht ruhig aus. Die Lava fließt schnell und weit.") : (zaeh ? "Asche und Lava kühlen ab. Eine neue Lage liegt auf dem Vulkan." : "Die Lava kühlt ab. Eine neue, dünne Lage liegt auf dem Vulkan.");
    }
    if (el("vu-kopf").textContent !== kopfz) el("vu-kopf").textContent = kopfz;
    if (el("vu-text").textContent !== satz) el("vu-text").textContent = satz;
    var m = masse(art, jetzt); el("vu-to").textContent = n; el("vu-t").value = t;
    var gr = Math.round(Math.atan(m.h / m.b) * 180 / Math.PI);
    el("vu-h").textContent = jetzt < .05 ? "flach" : gr + " Grad"; el("vu-b").textContent = jetzt < .05 ? "kein Vulkan" : (2 * m.b / m.h).toFixed(jetzt < 1 ? 0 : 1).replace(".", ",") + "-mal so breit wie hoch";
    el("vu-aus").textContent = zaeh ? "Lava und Asche" : "fast nur Lava";
  }
  function halt() { if (laeuft) cancelAnimationFrame(laeuft); laeuft = 0; el("vu-los").textContent = t > 0 && t < MAXN ? "Weiter" : "Abspielen"; }
  function lauf(z) { var dt = Math.min(.1, (z - letzte) / 1000); letzte = z; t = Math.min(MAXN, t + dt / (t < 1 ? 9 : t < 2 ? 6 : 2.6)); if (t >= MAXN) { t = MAXN; zeichne(); halt(); return; } zeichne(); laeuft = requestAnimationFrame(lauf); }
  el("vu-los").addEventListener("click", function () { if (laeuft) { halt(); return; } if (t >= MAXN) t = 0; el("vu-los").textContent = "Anhalten"; letzte = performance.now(); laeuft = requestAnimationFrame(lauf); });
  el("vu-t").addEventListener("input", function () { t = parseFloat(this.value); if (laeuft) halt(); zeichne(); });
  el("vu-vgl").addEventListener("change", zeichne);
  [].forEach.call(document.querySelectorAll("input[name=vu-art]"), function (r) { r.addEventListener("change", function () { if (r.checked) { art = r.value; zeichne(); } }); });
  /* Am Handy näher heran */
  function nah() { var h = window.matchMedia && matchMedia("(max-width:40em)").matches; S.setAttribute("viewBox", h ? "220 0 1160 900" : "0 0 1600 900"); }
  nah(); window.addEventListener("resize", nah); zeichne();
})();
