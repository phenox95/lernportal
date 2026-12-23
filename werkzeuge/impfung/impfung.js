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
  var B = 560, HO = 440, GY = 720, GH = 210, GX = 70, GB = 676, FEST = 0, t = 0, laeuft = false, letzte = 0, FELD = [];

  /* Bilder: räumliche Zellen, Viren und Antikörper. Jedes Blatt enthält eine ganze Drehung, das Licht bleibt gleich. n Bilder, s je Zeile, b und h in Pixeln, g Breite im Modell */
  var ORT = "../../assets/garden/bilder/impfung/", BILD = {}, offen = 0, RUHIG = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches, SCHATTEN;
  var BLATT = { fremd: { n: 36, s: 6, b: 220, h: 220, g: 118 }, passt: { n: 36, s: 6, b: 220, h: 220, g: 118 }, ged: { n: 36, s: 6, b: 220, h: 220, g: 118 }, teilung: { n: 24, s: 6, b: 344, h: 215, g: 184 }, fress: { n: 48, s: 8, b: 460, h: 460, g: 218 }, rot: { n: 36, s: 6, b: 200, h: 200, g: 100 }, virus: { n: 36, s: 6, b: 128, h: 128, g: 52 }, anti: { n: 24, s: 6, b: 72, h: 72, g: 32 } };
  function laden(n, d) { var i = new Image(); offen++; i.onload = function () { if (!--offen) fertig(); }; i.src = ORT + d + ".webp"; BILD[n] = i; }
  (function () { for (var n in BLATT) laden(n, "dreh-" + n); laden("grund", "grund"); })();
  function flaeche(b, h) { var c = document.createElement("canvas"); c.width = b; c.height = h; return c; }
  function fertig() {
    var g, x; SCHATTEN = flaeche(128, 128); x = SCHATTEN.getContext("2d"); g = x.createRadialGradient(64, 64, 10, 64, 64, 63); g.addColorStop(0, "rgba(84,34,22,.46)"); g.addColorStop(.5, "rgba(84,34,22,.27)"); g.addColorStop(1, "rgba(84,34,22,0)"); x.fillStyle = g; x.fillRect(0, 0, 128, 128);
    FELD.forEach(function (f) { f.setzen(); }); zeichne(); weiter();
  }
  function gauss() { return (Math.random() + Math.random() + Math.random() - 1.5) * 1.63; }
  function sanft(u) { u = u < 0 ? 0 : u > 1 ? 1 : u; return u * u * (3 - 2 * u); }

  function feld(S, d, nr) {
    function neu(tag, a, wo) { var e = document.createElementNS(NS, tag), k; for (k in a) e.setAttribute(k, a[k]); (wo || S).appendChild(e); return e; }
    var id = "im-" + nr, i, C = el("im-blut-" + nr), cx = C.getContext("2d"), Z = [], V = [], A = [], R = [], uhr = nr * 7, ziel = {}, neuV = 0, neuA = 0, neuZ = 0;
    for (i = 0; i < 8; i++) R.push({ x: (i + zufall(i + nr * 20)) / 8 * (B + 200), y: (i * 3 % 8 + zufall(i * 3 + nr * 20)) / 8 * HO, r: .62 + .5 * zufall(i + 9), v: 6 + 10 * zufall(i + 40), w: zufall(i + 70) * 6, f: 36 * zufall(i + 90), vf: 1.5 + 2 * zufall(i + 60) });
    function koerper(art, x, y, r, k) { var o = { art: art, x: x, y: y, vx: 0, vy: 0, r: r, k: k, w: Math.random() * 6.28, vw: 0, a: 0, da: 1, ph: Math.random() * 6.28, um: 0, gr: 1, f: Math.random() * 36, vf: (Math.random() < .5 ? -1 : 1) * (1.6 + 1.6 * Math.random()) }; return o; }
    function setzen() {
      Z = [koerper("fress", 415, 300, 72, 0)]; [[70, 85, 0], [210, 375, 1], [495, 85, 2], [65, 330, 0]].forEach(function (p) { Z.push(koerper("fremd", p[0], p[1], 40, p[2])); });
      if (d.ged0) [[265, 180, 0], [140, 215, 2], [270, 300, 1], [300, 70, 0]].forEach(function (p) { Z.push(koerper("ged", p[0], p[1], 40, p[2])); }); else Z.push(koerper("passt", 235, 200, 40, 0));
      Z.forEach(function (z) { z.a = 1; }); V = []; A = []; ziele(t); for (var s = 0; s < 60; s++) schritt(.05, 1);
    }
    /* Wie viele von jeder Sorte soll es an diesem Tag geben? */
    function ziele(t) {
      var q = d.klon(t), weg = zw(t, d.ged0 ? 12 : 21, d.ged0 ? 20 : 28);
      ziel = { v: Math.round(23 * Math.max(0, d.virus(t))), a: Math.round(34 * Math.max(0, d.anti(t))), am: zw(d.anti(t), .08, .5), p: Math.round((d.ged0 ? 6 * q : 1 + 8 * q) * (1 - weg)), g: d.ged0 ? 4 : weg > .25 ? 4 : 0 };
      if (d.virus(t) > .012 && ziel.v < 2) ziel.v = 2;
    }
    function zahl(a) { return Z.filter(function (z) { return z.art === a && z.da; }); }
    function phase(u) { u = (u - .08) / .92; return u < 0 ? 0 : u > 1 ? 1 : u; }
    function treib(o, st, br, dt) { o.vx += gauss() * st * Math.sqrt(dt); o.vy += gauss() * st * Math.sqrt(dt); var f = Math.exp(-br * dt); o.vx *= f; o.vy *= f; o.x += o.vx * dt; o.y += o.vy * dt; }
    function wand(o, r, dt) { if (o.x < r) o.vx += (r - o.x) * 5 * dt; if (o.x > B - r) o.vx -= (o.x - B + r) * 5 * dt; if (o.y < r) o.vy += (r - o.y) * 5 * dt; if (o.y > HO - r) o.vy -= (o.y - HO + r) * 5 * dt; }
    function schritt(dt, eile) {
      var i, j, o, p, x, y, q, n, l; uhr += dt; neuV -= dt * eile; neuA -= dt * eile; neuZ -= dt * eile;
      /* Zellen: vermehren, umwandeln, verschwinden */
      l = zahl("passt"); n = zahl("ged");
      if (n.length < ziel.g && l.length) { o = l[0]; o.art = "ged"; o.um = 1; l.shift(); } else if (n.length > ziel.g) { o = n[n.length - 1]; if (l.length < ziel.p) { o.art = "passt"; o.um = -1; } else o.da = 0; }
      if (l.length < ziel.p && neuZ <= 0) {
        p = l.concat(n).filter(function (z) { return !z.teil && z.a > .9; }); if (p.length) { o = p[Math.floor(Math.random() * p.length)]; q = (Math.random() - .5) * .9; j = koerper("passt", o.x, o.y, 40, Math.random() < .5 ? o.k : Math.floor(Math.random() * 3)); j.w = o.w; j.a = 1; j.f = o.f; j.haupt = 1; j.teil = o.teil = .001; j.tw = q; j.mit = o; o.mit = j; Z.push(j); neuZ = .28; }
      } else if (l.length > ziel.p && neuZ <= 0) { l[l.length - 1].da = 0; neuZ = .22; }
      for (i = Z.length - 1; i >= 0; i--) { o = Z[i]; o.a += ((o.da ? 1 : 0) - o.a) * Math.min(1, dt * 2.2 * eile); if (!o.da && o.a < .03) { Z.splice(i, 1); continue; } o.um -= o.um > 0 ? Math.min(o.um, dt * .7 * eile) : Math.max(o.um, -dt * .7 * eile);
        if (o.teil) { o.teil += dt * .30 * eile; o.gr = .8; if (o.teil >= 1.12) { o.teil = 0; o.mit = null; o.haupt = 0; } } else o.gr = Math.min(1, o.gr + dt * .06 * eile);
        if (o.art !== "fress") o.r = 40 * o.gr; o.f += o.vf * dt * (o.art === "fress" ? 0 : 1); if (o.art === "fress") o.f += dt * 4;
        treib(o, o.art === "fress" ? 9 : 14, o.art === "fress" ? 1.1 : 1.5, dt); wand(o, o.r * .95, dt); o.vw += gauss() * .25 * Math.sqrt(dt); o.vw *= Math.exp(-dt); o.w += o.vw * dt; }
      /* Paare in Teilung bleiben beieinander: Abstand wie im Bild der Teilung */
      Z.forEach(function (o) { if (!o.haupt || !o.mit) return; p = o.mit; x = (o.x + p.x) / 2; y = (o.y + p.y) / 2; q = 34.4 * Math.pow(phase(o.teil), 1.25); o.x = x + Math.cos(o.tw) * q; o.y = y + Math.sin(o.tw) * q; p.x = x - Math.cos(o.tw) * q; p.y = y - Math.sin(o.tw) * q; o.vx = p.vx = (o.vx + p.vx) / 2; o.vy = p.vy = (o.vy + p.vy) / 2; });
      for (i = 0; i < Z.length; i++) for (j = 0; j < i; j++) { o = Z[i]; p = Z[j]; if (o.mit === p) continue; x = o.x - p.x; y = o.y - p.y; q = Math.sqrt(x * x + y * y) + .01; n = (o.r + p.r) * .96;  if (q < n) { q = (n - q) / q * 3.2 * dt; l = o.art === "fress" ? .25 : 1; o.vx += x * q * l; o.vy += y * q * l; l = p.art === "fress" ? .25 : 1; p.vx -= x * q * l; p.vy -= y * q * l; o.x += x * q * .25; o.y += y * q * .25; p.x -= x * q * .25 * l; p.y -= y * q * .25 * l; } }
      /* Viren: kommen vom Rand, werden markiert, wandern in die Fresszelle */
      n = V.filter(function (v) { return !v.fr; }).length;
      if (n < ziel.v && neuV <= 0) { q = Math.random() * 2 * (B + HO); x = q < B ? q : q < B + HO ? B + 20 : q < 2 * B + HO ? q - B - HO : -20; y = q < B ? -20 : q < B + HO ? q - B : q < 2 * B + HO ? HO + 20 : q - 2 * B - HO; o = koerper("virus", x, y, 19, 0); q = Math.atan2(HO / 2 - y, B / 2 - x) + gauss() * .5; o.vx = Math.cos(q) * 60; o.vy = Math.sin(q) * 60; o.h = []; o.s = Math.random(); V.push(o); neuV = .09; }
      if (n > ziel.v && neuV <= 0) { l = null; q = 1e9; V.forEach(function (v) { if (v.fr) return; x = Math.pow(v.x - Z[0].x, 2) + Math.pow(v.y - Z[0].y, 2) - v.h.length * 6e4; if (x < q) { q = x; l = v; } }); if (l) { l.fr = .001; neuV = .13; } }
      for (i = V.length - 1; i >= 0; i--) { o = V[i]; o.a += (1 - o.a) * Math.min(1, dt * 3); p = Z[0]; x = p.x - o.x; y = p.y - o.y; q = Math.sqrt(x * x + y * y) + .01;
        if (o.fr) { if (q < 66) o.fr += dt * .9 * eile; o.vx += (x / q * 150 - o.vx) * dt * 3 * eile; o.vy += (y / q * 150 - o.vy) * dt * 3 * eile; if (q < 10) { o.vx *= .8; o.vy *= .8; } if (o.fr > 1) { V.splice(i, 1); continue; } } else { treib(o, 42, 1.4, dt); wand(o, 16, dt); if (q < 82) { o.vx -= x / q * 60 * dt; o.vy -= y / q * 60 * dt; } }
        if (!o.fr) { for (j = 1; j < Z.length; j++) { p = Z[j]; x = o.x - p.x; y = o.y - p.y; q = Math.sqrt(x * x + y * y) + .1; if (q < 60) { q = (60 - q) / q * 2.2 * dt; o.vx += x * q; o.vy += y * q; } } }
        if (o.fr) { o.x += o.vx * dt; o.y += o.vy * dt; } o.vw += gauss() * .9 * Math.sqrt(dt); o.vw *= Math.exp(-dt); o.w += o.vw * dt * .5; o.f += o.vf * 1.6 * dt / (1 + 2 * o.h.length);
        for (j = 0; j < i; j++) { p = V[j]; if (p.fr || o.fr) continue; x = o.x - p.x; y = o.y - p.y; q = x * x + y * y; if (q < 1500 && q > .1) { q = (39 - Math.sqrt(q)) / 39 * 3 * dt; o.vx += x * q * 2; o.vy += y * q * 2; p.vx -= x * q * 2; p.vy -= y * q * 2; } } }
      /* Antikörper: kommen aus den passenden Zellen, treiben und haften an Viren */
      n = A.filter(function (a) { return !a.an && a.da; }).length; if (n < ziel.a && neuA <= 0) { l = zahl("passt").concat(zahl("ged")); if (l.length) { p = l[Math.floor(Math.random() * l.length)]; q = Math.random() * 6.28; o = koerper("anti", p.x + 38 * Math.cos(q), p.y + 38 * Math.sin(q), 9, Math.floor(Math.random() * 3)); o.vx = 70 * Math.cos(q); o.vy = 70 * Math.sin(q); A.push(o); neuA = .035; } }
      if (n > ziel.a && neuA <= 0) { for (j = 0; j < A.length; j++) if (!A[j].an && A[j].da) { A[j].da = 0; break; } neuA = .05; }
      V.forEach(function (v) { if (v.fr || v.s > ziel.am || v.h.length >= 4 || Math.random() > dt * 5 * eile) return; var b = null, bq = 28000, z; A.forEach(function (a) { if (a.an || !a.da) return; z = Math.pow(a.x - v.x, 2) + Math.pow(a.y - v.y, 2); if (z < bq) { bq = z; b = a; } }); if (b) { b.an = v; b.winkel = v.h.length * 1.63 + .4 + gauss() * .2; b.fest = 0; v.h.push(b); } });
      for (i = A.length - 1; i >= 0; i--) { o = A[i]; o.a += ((o.da ? 1 : 0) - o.a) * Math.min(1, dt * 3 * eile); if (!o.da && o.a < .04) { A.splice(i, 1); continue; }
        if (o.an) { if (V.indexOf(o.an) < 0) { A.splice(i, 1); continue; } o.fest = Math.min(1, o.fest + dt * 1.1); p = o.an; q = p.w + o.winkel; x = p.x + 28 * Math.cos(q); y = p.y + 28 * Math.sin(q); l = sanft(o.fest); n = 1 - Math.pow(1 - l, dt * 14); if (o.fest >= 1) n = 1; o.x += (x - o.x) * n; o.y += (y - o.y) * n; q -= 1.5708; x = Math.atan2(Math.sin(q - o.w), Math.cos(q - o.w)); o.w += x * n; o.f += (Math.round(o.f / 24) * 24 + FEST - o.f) * n; if (p.fr && p.fr > .02) o.a = Math.min(o.a, 1 - sanft(p.fr)); }
        else { o.f += o.vf * 2.2 * dt; treib(o, 60, 1.5, dt); wand(o, 10, dt); o.vw += gauss() * 1.6 * Math.sqrt(dt); o.vw *= Math.exp(-dt); o.w += o.vw * dt; } }
    }
    function male() {
      if (offen) return; var b = C.clientWidth || 700, f = Math.min(2, window.devicePixelRatio || 1), w = Math.round(Math.min(1500, b * f)), h = Math.round(w * HO / B), m = w / B; if (C.width !== w) { C.width = w; C.height = h; }
      cx.setTransform(m, 0, 0, m, 0, 0); cx.drawImage(BILD.grund, 0, 0, 1120, 700, -76, 0, 704, HO);
      /* ein Drehbild, weich überblendet mit dem nächsten */
      function figur(n, f, x, y, gr, a, fest) {
        var q = BLATT[n], i, u, w = q.g * gr, h = w * q.h / q.b; if (fest) f = Math.max(0, Math.min(q.n - 1, f)); else f = (f % q.n + q.n) % q.n; i = Math.floor(f); u = f - i;
        cx.globalAlpha = a; cx.drawImage(BILD[n], i % q.s * q.b, Math.floor(i / q.s) * q.h, q.b, q.h, x - w / 2, y - h / 2, w, h);
        if (u > .04 && !(fest && i === q.n - 1)) { i = (i + 1) % q.n; cx.globalAlpha = a * u; cx.drawImage(BILD[n], i % q.s * q.b, Math.floor(i / q.s) * q.h, q.b, q.h, x - w / 2, y - h / 2, w, h); } cx.globalAlpha = 1;
      }
      function schatten(x, y, r, a) { cx.globalAlpha = a; cx.drawImage(SCHATTEN, x - r * 1.4 + 10, y - r * 1.3 + 15, r * 2.8, r * 2.8); cx.globalAlpha = 1; }
      R.forEach(function (r) { var x = (r.x + uhr * r.v) % (B + 200) - 100, y = r.y + 10 * Math.sin(uhr * .13 + r.w); schatten(x + 4, y + 8, 34 * r.r, .45); figur("rot", r.f + uhr * r.vf, x, y, r.r, .62); });
      function fress(o) { var q = .012 * Math.sin(uhr * 1.1); figur("fress", o.f, o.x, o.y, 1 + q, 1); }
      Z.forEach(function (o) {
        var s = (.6 + .4 * sanft(o.a)) * o.gr, a = Math.min(1, o.a * 1.3), n;
        if (o.teil && o.teil < 1) { schatten(o.x, o.y, 34, .55); if (!o.haupt || o.teil > .08) return; } else schatten(o.x, o.y, o.r * s / o.gr, .8 * o.a);
        if (o.art === "fress") fress(o);
        else if (o.um) { n = o.um > 0 ? 1 - o.um : -o.um; figur("passt", o.f, o.x, o.y, s, a); figur("ged", o.f, o.x, o.y, s, a * n); } else figur(o.art, o.f, o.x, o.y, o.teil && o.teil < 1 ? 1 : s, a);
      });
      Z.forEach(function (o) { if (!o.haupt || !o.mit) return; var x = (o.x + o.mit.x) / 2, y = (o.y + o.mit.y) / 2, a = o.teil < .08 ? o.teil / .08 : o.teil > 1 ? Math.max(0, 1 - (o.teil - 1) / .12) : 1; cx.save(); cx.translate(x, y); cx.rotate(o.tw); figur("teilung", phase(o.teil) * 23, 0, 0, 1, a, 1); cx.restore(); });
      V.forEach(function (o) {
        var s = (.5 + .5 * o.a) * (o.fr ? 1 - .3 * sanft(o.fr) : 1), n = o.fr ? sanft((o.fr - .05) / .75) : 0; schatten(o.x, o.y, 21 * s, .7 * (1 - n)); figur("virus", o.f, o.x, o.y, s, o.a);
        if (n > 0) { cx.save(); cx.beginPath(); cx.arc(o.x, o.y, 28, 0, 6.2832); cx.clip(); cx.globalAlpha = 1; var q = BLATT.fress, i = (Math.floor(Z[0].f) % 48 + 48) % 48, w = q.g * (1 + .012 * Math.sin(uhr * 1.1)); cx.globalAlpha = n; cx.drawImage(BILD.fress, i % q.s * q.b, Math.floor(i / q.s) * q.h, q.b, q.h, Z[0].x - w / 2, Z[0].y - w / 2, w, w); cx.restore(); }
      });
      A.forEach(function (o) { cx.save(); cx.translate(o.x, o.y); cx.rotate(o.w); figur("anti", o.f, 0, 0, 1, o.a); cx.restore(); });
    }
    /* Kurven */
    neu("path", { d: "M" + GX + " " + (GY - GH) + "V" + GY + "H" + (GX + GB), fill: "none", stroke: T, "stroke-width": 3 });
    neu("rect", { x: GX, y: GY - GH, width: 0, height: GH, fill: "#E9C9A8", "fill-opacity": .55, "class": "im-kr" });
    for (i = 0; i <= MAX; i += 7) { neu("path", { d: "M" + (GX + i / MAX * GB) + " " + GY + "v9", stroke: T, "stroke-width": 3 }); neu("text", { x: GX + i / MAX * GB, y: GY + 42, "text-anchor": i === MAX ? "end" : "middle" }).textContent = i ? "Tag " + i : "0"; }
    var yt = neu("text", { x: 44, y: GY - 12, transform: "rotate(-90 44 " + (GY - 12) + ")" }); yt.textContent = "Menge";
    var kr = S.querySelector(".im-kr"), kv = neu("path", { fill: "none", stroke: VI, "stroke-width": 7, "stroke-dasharray": "16 11" }), ka = neu("path", { fill: "none", stroke: AK, "stroke-width": 7, "stroke-linejoin": "round" }), lin = neu("path", { stroke: T, "stroke-width": 3 }), pv = neu("circle", { r: 9, fill: VI, stroke: "#fff", "stroke-width": 2.5 }), pa = neu("circle", { r: 9, fill: AK, stroke: "#fff", "stroke-width": 2.5 });
    function gy(v) { return GY - 4 - Math.max(0, v) * (GH - 16); }
    function weg(f, bis) { var p = [], x; for (x = 0; x <= bis + .001; x += .25) p.push((GX + x / MAX * GB).toFixed(1) + " " + gy(f(x)).toFixed(1)); return "M" + p.join("L"); }
    var F = function (t) {
      var v = Math.max(0, d.virus(t)), a = Math.max(0, d.anti(t)), x = GX + t / MAX * GB; ziele(t);
      kv.setAttribute("d", weg(d.virus, t)); ka.setAttribute("d", weg(d.anti, t)); lin.setAttribute("d", "M" + x.toFixed(1) + " " + (GY - GH) + "V" + GY); pv.setAttribute("cx", x); pv.setAttribute("cy", gy(v)); pa.setAttribute("cx", x); pa.setAttribute("cy", gy(a));
      if (!d.ged0) { kr.setAttribute("x", GX + 10 / MAX * GB); kr.setAttribute("width", Math.max(0, Math.min(t, 20) - 10) / MAX * GB); }
      var X_ = "", k; for (k = 0; k < d.texte.length; k++) if (t >= d.texte[k][0]) X_ = d.texte[k][1];
      if (el(id + "-text").textContent !== X_) el(id + "-text").textContent = X_; X_ = d.krank(t); if (el(id + "-kr").textContent !== X_) { el(id + "-kr").textContent = X_; el(id + "-kr").className = X_.indexOf("krank") === 0 ? "im-krank" : ""; }
    };
    F.schritt = schritt; F.male = male; F.setzen = setzen; F.bild = C; return F;
  }
  FELD.push(feld(el("im-bild-1"), P.a, 1), feld(el("im-bild-2"), P.b, 2));
  function zeichne() { FELD.forEach(function (f) { f(t); }); el("im-t").value = t; el("im-to").textContent = Math.floor(t); if (RUHIG && !laeuft && !offen) FELD.forEach(function (f) { for (var k = 0; k < 160; k++) f.schritt(.05, 2); f.male(); }); }
  /* Eine Schleife für alles: Die Zellen treiben immer leicht, der Tag läuft nur beim Abspielen. Außer Sicht steht alles still. */
  var dran = 0; function sichtbar() { return !document.hidden && FELD.some(function (f) { var r = f.bild.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight; }); }
  function weiter() { if (!dran) { letzte = 0; dran = requestAnimationFrame(bild); } }
  function stopp() { laeuft = false; el("im-los").textContent = t > 0 && t < MAX ? "Weiter" : "Abspielen"; }
  function bild(z) {
    dran = 0; if (offen || (RUHIG && !laeuft)) return; if (!letzte) letzte = z - 33; var dt = (z - letzte) / 1000;
    if (dt < .028) { dran = requestAnimationFrame(bild); return; } letzte = z; dt = Math.min(.08, dt); if (!sichtbar() && !laeuft) return;
    if (laeuft) { t = Math.min(MAX, t + dt); zeichne(); if (t >= MAX) stopp(); }
    FELD.forEach(function (f) { f.schritt(dt / 2, laeuft ? 1.5 : 1.8); f.schritt(dt / 2, laeuft ? 1.5 : 1.8); f.male(); }); dran = requestAnimationFrame(bild);
  }
  el("im-los").addEventListener("click", function () { if (laeuft) { stopp(); return; } if (t >= MAX) t = 0; laeuft = true; this.textContent = "Anhalten"; weiter(); });
  el("im-t").addEventListener("input", function () { t = parseFloat(this.value); stopp(); zeichne(); weiter(); });
  addEventListener("scroll", weiter, { passive: true }); addEventListener("resize", function () { FELD.forEach(function (f) { f.male(); }); weiter(); }); document.addEventListener("visibilitychange", weiter);
  zeichne();
})();
