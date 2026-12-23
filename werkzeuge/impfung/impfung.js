/* Impfung: erster und zweiter Kontakt mit dem Masernvirus nebeneinander. Alles hängt nur vom Tag ab (0 bis 28), ES5. */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg", T = "#1d2420", MAX = 28, VI = "#C24F36", AK = "#2F6AA8";
  function el(id) { return document.getElementById(id); }
  function zw(t, a, b) { t = (t - a) / (b - a); t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }
  function zufall(n) { var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
  /* Verläufe von 0 bis 1 */
  var P = {
    a: { virus: function (t) { return .03 + .97 * zw(t, 2, 12) - zw(t, 12.5, 20); }, anti: function (t) { return .78 * zw(t, 9, 21) - .10 * zw(t, 23, 40); }, klon: function (t) { return zw(t, 4, 13); }, ged0: 0,
      krank: function (t) { return t >= 10 && t < 20 ? (t < 14 ? "krank: Fieber und Husten" : "krank: Fieber und Ausschlag") : t >= 20 ? "wird wieder gesund" : "keine Beschwerden"; },
      texte: [[0, "Viren gelangen in den Körper. Keine Gedächtniszelle kennt sie."], [2, "Die Viren vermehren sich. Nur wenige Abwehrzellen passen zum Virus."], [5, "Eine passende Abwehrzelle hat das Virus erkannt. Sie teilt sich, aber das dauert."], [9.5, "Erst jetzt kommen die ersten Antikörper. Es sind schon sehr viele Viren da."], [13.5, "Viele Antikörper haften an den Viren. Fresszellen räumen sie weg."], [19.5, "Die Viren sind weg. Einige Zellen bleiben als Gedächtniszellen im Körper."]] },
    b: { virus: function (t) { return .03 + .17 * zw(t, 1.5, 4) - .2 * zw(t, 4.2, 8); }, anti: function (t) { return .10 + .87 * zw(t, 2.5, 9) - .16 * zw(t, 13, 34); }, klon: function (t) { return zw(t, .8, 5); }, ged0: 4,
      krank: function () { return "keine Beschwerden"; },
      texte: [[0, "Viren gelangen in den Körper. Gedächtniszellen aus der Impfung sind schon da."], [1, "Gedächtniszellen erkennen das Virus sofort. Sie teilen sich schnell."], [3.5, "Schon nach wenigen Tagen gibt es sehr viele Antikörper."], [7, "Die Viren sind weg, bevor die Person krank wird."], [12, "Die Antikörper bleiben noch lange im Blut. Auch Gedächtniszellen bleiben."]] }
  };
  var B = 760, HO = 430, GY = 720, GH = 210, GX = 70, GB = 676, t = 0, laeuft = false, letzte = 0, FELD = [];

  function feld(S, d, nr) {
    function neu(tag, a, wo) { var e = document.createElementNS(NS, tag), k; for (k in a) e.setAttribute(k, a[k]); (wo || S).appendChild(e); return e; }
    var id = "im-" + nr, i, k, defs = neu("defs", {}), cp = neu("clipPath", { id: id }, defs); neu("rect", { x: 3, y: 3, width: B - 6, height: HO - 6 }, cp);
    neu("rect", { x: 3, y: 3, width: B - 6, height: HO - 6, fill: "#FBF6EA" }); var G = neu("g", { "clip-path": "url(#" + id + ")" });
    /* Plätze: Raster mit Zufall, damit sich nichts stark überdeckt */
    function platz(n, s) { return [zufall(n * 3 + s), zufall(n * 7 + s + 50)]; }
    /* Abwehrzellen: große runde Zellen mit Kern */
    function zelle(x, y, r, farbe, kern, s) {
      var g = neu("g", {}, G), dd = "", j, w, q; for (j = 0; j <= 26; j++) { w = j / 26 * 6.2832; q = r * (1 + .035 * Math.sin(w * 3 + s) + .025 * Math.sin(w * 5 + s * 2)); dd += (j ? "L" : "M") + (q * Math.cos(w)).toFixed(1) + " " + (q * Math.sin(w)).toFixed(1); }
      neu("path", { d: dd + "Z", fill: farbe, stroke: T, "stroke-width": 2.6, "stroke-linejoin": "round" }, g); neu("ellipse", { cx: r * .1, cy: -r * .05, rx: r * .62, ry: r * .56, fill: kern, stroke: T, "stroke-width": 1.6 }, g);
      for (j = 0; j < 7; j++) neu("circle", { cx: r * (.1 + .42 * (zufall(s * 9 + j) - .5) * 1.7), cy: r * (-.05 + .4 * (zufall(s * 5 + j + 20) - .5) * 1.7), r: r * .07, fill: T, "fill-opacity": .38 }, g); return g;
    }
    var fremd = []; [[110, 90], [330, 340], [660, 330], [560, 80], [90, 350]].forEach(function (p, j) { var g = zelle(0, 0, 37, "#E4DFD6", "#B9B2A8", j + 1), w; for (k = 0; k < 9; k++) { w = k / 9 * 6.28; neu("path", { d: "M" + (37 * Math.cos(w)) + " " + (37 * Math.sin(w)) + "L" + (47 * Math.cos(w)) + " " + (47 * Math.sin(w)), stroke: "#6e6a62", "stroke-width": 3.5 }, g); } fremd.push({ e: g, x: p[0], y: p[1] }); });
    function passend(ring, s) { var g = zelle(0, 0, 33, ring ? "#B9D3EA" : "#CFE0EF", ring ? "#5F8FC0" : "#8FB2D3", s), k, w; if (ring) neu("circle", { r: 42, fill: "none", stroke: AK, "stroke-width": 5 }, g); for (k = 0; k < 8; k++) { w = k / 8 * 6.28 + .2; var a = ring ? 42 : 33, c = Math.cos(w), q = Math.sin(w); neu("path", { d: "M" + a * c + " " + a * q + "L" + (a + 8) * c + " " + (a + 8) * q + "L" + ((a + 14) * c - 5 * q) + " " + ((a + 14) * q + 5 * c) + "M" + (a + 8) * c + " " + (a + 8) * q + "L" + ((a + 14) * c + 5 * q) + " " + ((a + 14) * q - 5 * c), stroke: AK, "stroke-width": 3.2, fill: "none", "stroke-linecap": "round" }, g); } return g; }
    var KL = [], ORT = [[380, 200], [470, 250], [300, 250], [390, 110], [480, 150], [280, 150], [210, 210], [560, 220], [400, 300], [210, 300], [540, 320], [640, 190], [130, 220], [240, 60]], GED = [0, 3, 6, 7]; 
    ORT.forEach(function (o, j) { KL.push({ x: o[0], y: o[1], n: passend(false, j + 11), g: passend(true, j + 31), von: j ? ORT[(j - 1) >> 1] : o, ged: GED.indexOf(j) >= 0 }); });
    /* Viren und Antikörper */
    var VIR = [], ANT = []; for (i = 0; i < 40; i++) { var g = neu("g", {}, G), w; for (k = 0; k < 10; k++) { w = k / 10 * 6.2832; neu("path", { d: "M" + (12 * Math.cos(w)).toFixed(1) + " " + (12 * Math.sin(w)).toFixed(1) + "L" + (19 * Math.cos(w)).toFixed(1) + " " + (19 * Math.sin(w)).toFixed(1), stroke: VI, "stroke-width": 5, "stroke-linecap": "round" }, g); } neu("circle", { r: 12.5, fill: "#DDCB9A", stroke: T, "stroke-width": 2 }, g); neu("path", { d: "M-6 -2q4 -5 7 0t6 1M-5 4q4 -3 9 0", fill: "none", stroke: VI, "stroke-width": 2 }, g);
      var h = neu("g", {}, g); for (k = 0; k < 3; k++) { w = k * 2.1 + zufall(i); y_(h, 27 * Math.cos(w), 27 * Math.sin(w), w * 57.3 + 90, 1); } VIR.push({ e: g, h: h, p: platz(i, 5 + nr * 90), s: (i + .5) / 40, w: zufall(i + 500) }); }
    function y_(wo, x, y, r, dick) { return neu("path", { d: "M0 13V1L-8 -9M0 1L8 -9", transform: "translate(" + x.toFixed(1) + " " + y.toFixed(1) + ") rotate(" + (r + 180).toFixed(0) + ")", fill: "none", stroke: AK, "stroke-width": dick ? 4.5 : 5, "stroke-linecap": "round", "stroke-linejoin": "round" }, wo); }
    for (i = 0; i < 52; i++) { var ga = neu("g", {}, G); y_(ga, 0, 0, 0); ANT.push({ e: ga, p: platz(i, 300 + nr * 90), s: (i + .5) / 52, w: zufall(i + 800) }); }
    neu("rect", { x: 3, y: 3, width: B - 6, height: HO - 6, fill: "none", stroke: T, "stroke-width": 3 });
    /* Kurven */
    neu("path", { d: "M" + GX + " " + (GY - GH) + "V" + GY + "H" + (GX + GB), fill: "none", stroke: T, "stroke-width": 3 });
    neu("rect", { x: GX, y: GY - GH, width: 0, height: GH, fill: "#E9C9A8", "fill-opacity": .55, "class": "im-kr" });
    for (i = 0; i <= MAX; i += 7) { neu("path", { d: "M" + (GX + i / MAX * GB) + " " + GY + "v9", stroke: T, "stroke-width": 3 }); neu("text", { x: GX + i / MAX * GB, y: GY + 42, "text-anchor": i === MAX ? "end" : "middle" }).textContent = i ? "Tag " + i : "0"; }
    var yt = neu("text", { x: 44, y: GY - 12, transform: "rotate(-90 44 " + (GY - 12) + ")" }); yt.textContent = "Menge";
    var kr = S.querySelector(".im-kr"), kv = neu("path", { fill: "none", stroke: VI, "stroke-width": 7, "stroke-dasharray": "16 11" }), ka = neu("path", { fill: "none", stroke: AK, "stroke-width": 7, "stroke-linejoin": "round" }), lin = neu("path", { stroke: T, "stroke-width": 3 }), pv = neu("circle", { r: 9, fill: VI, stroke: "#fff", "stroke-width": 2.5 }), pa = neu("circle", { r: 9, fill: AK, stroke: "#fff", "stroke-width": 2.5 });
    function gy(v) { return GY - 4 - Math.max(0, v) * (GH - 16); }
    function weg(f, bis) { var p = [], x; for (x = 0; x <= bis + .001; x += .25) p.push((GX + x / MAX * GB).toFixed(1) + " " + gy(f(x)).toFixed(1)); return "M" + p.join("L"); }
    return function (t) {
      var v = Math.max(0, d.virus(t)), a = Math.max(0, d.anti(t)), q = d.klon(t), am = zw(a, .08, .5), n = d.ged0 + (KL.length - d.ged0) * q, weg_ = zw(t, d.ged0 ? 12 : 21, d.ged0 ? 20 : 28), x = GX + t / MAX * GB;
      if (!d.ged0) n = 1 + (KL.length - 1) * q;
      fremd.forEach(function (f, j) { f.e.setAttribute("transform", "translate(" + (f.x + 9 * Math.sin(t * .5 + j)).toFixed(1) + " " + (f.y + 8 * Math.cos(t * .43 + j * 2)).toFixed(1) + ")"); });
      KL.forEach(function (c, j) {
        var ord = d.ged0 ? GED.indexOf(j) >= 0 ? GED.indexOf(j) : 4 + KL.filter(function (z, m) { return m < j && !z.ged; }).length : j, da = Math.min(1, Math.max(0, n - ord)), ged = c.ged && (d.ged0 && (ord < 2 || q < .15 + .1 * ord) || weg_ > .25), fort = c.ged ? 1 : 1 - weg_, u = da * da * (3 - 2 * da), o = d.ged0 ? KL[GED[j % 4]] : { x: c.von[0], y: c.von[1] };
        var X = o.x + (c.x - o.x) * u + 7 * Math.sin(t * .6 + j * 1.3), Y = o.y + (c.y - o.y) * u + 7 * Math.cos(t * .5 + j), tr = "translate(" + X.toFixed(1) + " " + Y.toFixed(1) + ") scale(" + (.55 + .45 * u).toFixed(2) + ")";
        c.n.setAttribute("display", da > .02 && !ged && fort > .02 ? "inline" : "none"); c.g.setAttribute("display", da > .02 && ged ? "inline" : "none"); c.n.setAttribute("opacity", fort.toFixed(2)); c.n.setAttribute("transform", tr); c.g.setAttribute("transform", tr);
      });
      VIR.forEach(function (o, i) { var an = v > .012 && o.s < Math.max(v, .07), dr = t * .9; o.e.setAttribute("display", an ? "inline" : "none"); if (!an) return; o.e.setAttribute("transform", "translate(" + (26 + o.p[0] * (B - 52) + 13 * Math.sin(dr + i)).toFixed(1) + " " + (26 + o.p[1] * (HO - 52) + 12 * Math.cos(dr * .8 + i * 2)).toFixed(1) + ") rotate(" + (t * 14 + i * 40).toFixed(0) + ")"); o.h.setAttribute("display", o.w < am ? "inline" : "none"); });
      ANT.forEach(function (o, i) { var an = o.s < a * .96 && a > .02; o.e.setAttribute("display", an ? "inline" : "none"); if (an) o.e.setAttribute("transform", "translate(" + (18 + o.p[0] * (B - 36) + 12 * Math.sin(t * 1.1 + i * 3)).toFixed(1) + " " + (20 + o.p[1] * (HO - 40) + 12 * Math.cos(t + i)).toFixed(1) + ") rotate(" + (o.w * 360 + t * 12).toFixed(0) + ")"); });
      kv.setAttribute("d", weg(d.virus, t)); ka.setAttribute("d", weg(d.anti, t)); lin.setAttribute("d", "M" + x.toFixed(1) + " " + (GY - GH) + "V" + GY); pv.setAttribute("cx", x); pv.setAttribute("cy", gy(v)); pa.setAttribute("cx", x); pa.setAttribute("cy", gy(a));
      if (!d.ged0) { kr.setAttribute("x", GX + 10 / MAX * GB); kr.setAttribute("width", Math.max(0, Math.min(t, 20) - 10) / MAX * GB); }
      var X_ = "", k; for (k = 0; k < d.texte.length; k++) if (t >= d.texte[k][0]) X_ = d.texte[k][1];
      if (el(id + "-text").textContent !== X_) el(id + "-text").textContent = X_; X_ = d.krank(t); if (el(id + "-kr").textContent !== X_) { el(id + "-kr").textContent = X_; el(id + "-kr").className = X_.indexOf("krank") === 0 ? "im-krank" : ""; }
    };
  }
  FELD.push(feld(el("im-bild-1"), P.a, 1), feld(el("im-bild-2"), P.b, 2));
  function zeichne() { FELD.forEach(function (f) { f(t); }); el("im-t").value = t; el("im-to").textContent = Math.floor(t); }
  function stopp() { laeuft = false; el("im-los").textContent = t > 0 && t < MAX ? "Weiter" : "Abspielen"; }
  function bild(z) { if (!laeuft) return; t = Math.min(MAX, t + Math.min(.1, (z - letzte) / 1000) * 1.15); letzte = z; zeichne(); if (t >= MAX) stopp(); else requestAnimationFrame(bild); }
  el("im-los").addEventListener("click", function () { if (laeuft) { stopp(); return; } if (t >= MAX) t = 0; laeuft = true; this.textContent = "Anhalten"; letzte = performance.now(); requestAnimationFrame(bild); });
  el("im-t").addEventListener("input", function () { t = parseFloat(this.value); stopp(); zeichne(); });
  zeichne();
})();
