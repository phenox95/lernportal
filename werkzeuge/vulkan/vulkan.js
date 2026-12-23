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
    h += rau(x / 15, 5) * (a === "zaeh" ? 2.2 : 1) * Math.min(1, (1 - r) * 5);
    var k = (a === "zaeh" ? 30 : 46), d = Math.abs(x - MX) / k;            /* Krater */
    if (d < 1) h -= (a === "zaeh" ? 26 : 15) * (1 - d * d) * Math.min(1, n / 1.5);
    return Math.max(h, 0);
  }
  function linie(a, n) { var p = [], x, m = masse(a, n); for (x = Math.max(6, MX - m.b); x <= Math.min(1594, MX + m.b); x += 7) p.push(x.toFixed(0) + " " + (BO - hoehe(a, n, x)).toFixed(1)); return p; }
  function flaeche(a, n) { var p = linie(a, n), m = masse(a, n); return "M" + Math.max(6, MX - m.b).toFixed(0) + " " + (BO + 3) + "L" + p.join("L") + "L" + Math.min(1594, MX + m.b).toFixed(0) + " " + (BO + 3) + "Z"; }

  /* Reihenfolge von hinten nach vorn */
  var gWolke = gruppe(), gKegel = gruppe(), gStrom = gruppe(), gSchlot = gruppe(), gVorn = gruppe(), i, k;
  var andere = neu("path", { fill: "none", stroke: T, "stroke-width": 3.5, "stroke-dasharray": "3 11", "stroke-linecap": "round" }, gWolke);
  /* Der fertige Schnitt ist ein Bild (tools/vulkan-modell/bauen.py). Der Ausschnitt deckt ihn Lage für Lage auf. */
  var BILD = "../../assets/garden/bilder/vulkan/", XL = "http://www.w3.org/1999/xlink", OBEN = { zaeh: 229, duenn: 430 }, kegel = {};
  function foto(datei, x, y, w, h, wo) { var e = neu("image", { x: x, y: y, width: w, height: h, preserveAspectRatio: "none", href: BILD + datei }, wo); e.setAttributeNS(XL, "xlink:href", BILD + datei); return e; }
  var schere = neu("path", {}, el("vu-schere")), rand = null;
  ["zaeh", "duenn"].forEach(function (a) { kegel[a] = foto(a + ".webp", 0, OBEN[a], 1600, BO - OBEN[a], neu("g", { "clip-path": "url(#vu-schere)" }, gKegel)); });
  rand = neu("path", { fill: "none", stroke: T, "stroke-width": 3, "stroke-linejoin": "round" }, gKegel);
  var kammerform = neu("path", {}, el("vu-kammer")); foto("magma.webp", 520, 700, 560, 190, neu("g", { "clip-path": "url(#vu-kammer)" }, gSchlot));
  var kammer = neu("path", { fill: "none", stroke: "#3a1a12", "stroke-width": 5 }, gSchlot);
  var rohr = neu("path", { fill: "#6B625B", stroke: T, "stroke-width": 3 }, gSchlot), saeule = neu("path", { fill: "url(#vu-magma)", stroke: "#5a1608", "stroke-width": 2.5 }, gSchlot);
  var gas = []; for (i = 0; i < 34; i++) gas.push({ s: zufall(i + 700), w: zufall(i + 740) * 2 - 1, e: neu("circle", { fill: "#FFE3A6", "fill-opacity": .55, stroke: "#FFF3D2", "stroke-width": 1, "stroke-opacity": .8 }, gSchlot) });
  var druck = []; for (i = 0; i < 6; i++) druck.push(neu("path", { fill: "none", stroke: T, "stroke-width": 5, "stroke-linecap": "round", "stroke-linejoin": "round" }, gSchlot));
  /* Ausbruch: Leinwand über der Zeichnung. Die Aschewolke ist eine berechnete Strömung in 36 Bildern (tools/vulkan-modell/rauch.py). */
  var LW = el("vu-feuer"), cx = LW.getContext("2d"), WOLKE = new Image(), WB = 360, WH = 490, uhr = 0, SPR = [];
  WOLKE.onload = function () { WB = WOLKE.width / 6; WH = WOLKE.height / 6; zeichne(); }; WOLKE.src = BILD + "rauch.webp";
  for (i = 0; i < 230; i++) SPR.push({ s: zufall(i + 150), w: (zufall(i + 90) + zufall(i + 91.5) + zufall(i + 93.7)) / 1.5 - 1, v: .45 + .55 * zufall(i + 120), g: zufall(i + 210), d: .75 + .5 * zufall(i + 260) });

  function kegelspitze(n) { return BO - hoehe(art, n, MX); }
  function schlotX(y) { return MX + 9 * Math.sin(y / 58) + 4 * Math.sin(y / 23); }
  function rohrform(y0, y1, b) { var a = [], c = [], y; for (y = y0; y < y1 + 10; y += 10) { a.push((schlotX(y) - b).toFixed(1) + " " + Math.min(y, y1).toFixed(1)); c.unshift((schlotX(y) + b).toFixed(1) + " " + Math.min(y, y1).toFixed(1)); } return "M" + a.concat(c).join("L") + "Z"; }

  /* Farbe der Glut: 1 = gelb und heiß, 0 = dunkle Kruste */
  function glut(h, a) { h = h < 0 ? 0 : h > 1 ? 1 : h; var r = Math.round(60 + 195 * zw(h, 0, .45)), g = Math.round(22 + 60 * zw(h, .12, .5) + 130 * zw(h, .5, 1)), b = Math.round(16 + 14 * h + 80 * zw(h, .8, 1)); return "rgba(" + r + "," + g + "," + b + "," + a + ")"; }
  function strom(n, seite, L, dicke, kalt, zaeh, f) {             /* Lava fließt als Zunge auf dem Hang */
    var x0 = zaeh ? 22 : 36, o = [], u = [], x, q, h, y, st = 4, lauf = f * (zaeh ? 260 : 900), k, g, d; if (L < x0 + 12) return;
    for (x = x0; x <= L; x += st) { q = (x - x0) / (L - x0); y = BO - hoehe(art, n, MX + seite * x); h = dicke * (.55 + .45 * q) * Math.sqrt(Math.max(0, 1 - Math.pow(q, 9))) * (1 + .20 * rau((x - lauf * .6) / 19, 21) + .13 * rau((x - lauf) / 8, 23)) * zw(q, 0, .05); o.push([MX + seite * x, y - h]); u.push([MX + seite * x, y + 2]); }
    if (o.length < 3) return; cx.beginPath(); cx.moveTo(u[0][0], u[0][1]); o.forEach(function (p) { cx.lineTo(p[0], p[1]); }); u.reverse().forEach(function (p) { cx.lineTo(p[0], p[1]); }); cx.closePath();
    g = cx.createLinearGradient(MX + seite * x0, 0, MX + seite * L, 0); for (k = 0; k <= 4; k++) g.addColorStop(k / 4, glut((zaeh ? .78 - .42 * k / 4 : .92 - .34 * k / 4) * (1 - kalt), 1)); cx.fillStyle = g; cx.fill();
    /* dunkle Krustenschollen, sie treiben mit dem Strom */
    cx.save(); cx.clip(); d = zaeh ? 15 : 22;
    for (k = 0; k * d < L + 40; k++) { x = (k * d + lauf * .8 + zufall(k + 60) * 9) % (L + 20); if (x < x0) continue; q = (x - x0) / (L - x0); h = Math.min(1, (zaeh ? .35 + .6 * q : .10 + .55 * q) + kalt); if (zufall(k * 3 + 17) > h + .15) continue; y = BO - hoehe(art, n, MX + seite * x) - dicke * (.35 + .5 * zufall(k + 5)); cx.beginPath(); cx.ellipse ? cx.ellipse(MX + seite * x, y, d * (.28 + .30 * h), dicke * .30, seite * (zaeh ? .55 : .12), 0, 7) : cx.arc(MX + seite * x, y, dicke * .4, 0, 7); cx.fillStyle = "rgba(52,24,20," + (.35 + .5 * h).toFixed(2) + ")"; cx.fill(); }
    cx.restore(); cx.lineWidth = 1.6; cx.strokeStyle = "rgba(40,16,12,.75)"; cx.beginPath(); o.forEach(function (p, i) { cx[i ? "lineTo" : "moveTo"](p[0], p[1]); }); cx.stroke();
  }
  function feuer(f, n, oben, zaeh) {
    var h = S.getAttribute("viewBox").split(" "), vx = +h[0], vb = +h[2], b = LW.getBoundingClientRect().width, w = Math.round(Math.min(1600, b * Math.min(2, window.devicePixelRatio || 1))), hh = Math.round(w * 900 / vb), m; if (!w) return;
    if (LW.width !== w || LW.height !== hh) { LW.width = w; LW.height = hh; } m = w / vb; cx.setTransform(1, 0, 0, 1, 0, 0); cx.clearRect(0, 0, w, hh); if (f < .46 || f > .999) return; cx.setTransform(m, 0, 0, m, -vx * m, 0);
    var lang = zw(f, .5, .80), kalt = zw(f, .82, 1), i, p, a, x, y, v, c, vy, vx2, spd, t0, an, g, r, z, k, gr, br, ho;
    if (f > .5) { var mm = masse(art, n).b, en = 1 - zw(f, .97, 1); cx.globalAlpha = en; strom(n, 1, mm * lang * (zaeh ? .44 : .97), zaeh ? 17 : 10, kalt, zaeh, f); strom(n, -1, mm * lang * (zaeh ? .36 : .80), zaeh ? 15 : 9, kalt, zaeh, f + .3); cx.globalAlpha = 1; }
    /* Wolke: zwei Bilder weich überblenden */
    if (WOLKE.complete && WOLKE.naturalWidth) {
      z = zw(f, .455, .47) * Math.min(35, Math.max(0, (f - .46) / .53 * 35)); k = Math.floor(z); v = z - k; gr = zaeh ? 2.3 : .8; br = WB * gr; ho = WH * gr; x = MX - br * 52 / 144; y = oben + (zaeh ? 34 : 14) - ho;
      for (i = 0; i < 2; i++) { a = i ? v : 1; if (k + i > 35) continue; cx.globalAlpha = a * (zaeh ? 1 : .6);  cx.drawImage(WOLKE, (k + i) % 6 * WB, Math.floor((k + i) / 6) * WH, WB, WH, x, y, br, ho); } cx.globalAlpha = 1;
    }
    /* Glut im Krater und Lavafetzen: jede Bahn ist ein Wurf, der Schweif zeigt die Geschwindigkeit */
    an = zw(f, .47, .53) * (1 - zw(f, .74, .86)); if (an > .01) { g = cx.createRadialGradient(MX, oben + 6, 2, MX, oben + 6, zaeh ? 58 : 74); g.addColorStop(0, "rgba(255,196,92," + (.85 * an).toFixed(2) + ")"); g.addColorStop(.35, "rgba(240,104,30," + (.30 * an).toFixed(2) + ")"); g.addColorStop(1, "rgba(240,104,30,0)"); cx.fillStyle = g; cx.fillRect(MX - 90, oben - 80, 180, 160); }
    cx.lineCap = "round"; vy = zaeh ? 235 : 150; gr = zaeh ? 330 : 400;
    for (i = 0; i < SPR.length; i++) {
      p = SPR[i]; if (zaeh && i > 120) break; t0 = .475 + p.s * .30; a = (f - t0) * (zaeh ? 14 : 13); if (a <= 0) continue;
      vx2 = p.w * (zaeh ? 190 : 62) * (.5 + .5 * p.g); c = vy * p.v * (zaeh ? 1.15 : 1.25); x = MX + vx2 * a; y = oben + 6 - c * a + gr * a * a / 2; if (Math.abs(x - MX) > 14 && y > BO - hoehe(art, n, x) - 1 || a > 3 || Math.abs(x - MX) <= 14 && a > .3 && y > oben + 4) continue;
      spd = -c + gr * a; r = (zaeh ? 1.6 + 4.2 * p.g * p.g : 1.4 + 2.2 * p.g); v = zaeh ? .026 : .05; cx.strokeStyle = glut(1.02 - a * (zaeh ? .55 : .50) * p.d, .95); cx.lineWidth = r * 1.7; cx.beginPath(); cx.moveTo(x - vx2 * v, y - spd * v); cx.lineTo(x, y); cx.stroke();
    }
  }
  function zeichne() {
    var n = Math.floor(t + 1e-6), f = t - n, zaeh = art === "zaeh"; if (n >= MAXN) { n = MAXN; f = 0; }
    var pDruck = zw(f, .02, .26) * (1 - zw(f, .5, .85)), steig = zw(f, .24, .48), aus = zw(f, .47, .56) * (1 - zw(f, .78, .95)), wachs = zw(f, .52, .95), jetzt = n + wachs;
    /* Lagen aufdecken */
    schere.setAttribute("d", jetzt > .02 ? flaeche(art, jetzt) : "M0 0"); kegel.zaeh.setAttribute("display", zaeh ? "inline" : "none"); kegel.duenn.setAttribute("display", zaeh ? "none" : "inline");
    rand.setAttribute("d", jetzt > .02 ? "M" + linie(art, jetzt).join("L") : "M0 0");
    /* Vergleich */
    var za = el("vu-vgl").checked && t > 0; andere.setAttribute("display", za ? "inline" : "none"); if (za) andere.setAttribute("d", "M" + linie(zaeh ? "duenn" : "zaeh", Math.max(jetzt, .05)).join("L"));
    /* Magmakammer: wird mit dem Druck größer */
    var q = 1 + .10 * pDruck, d = "", j, w, kx = 235 * q, ky = 62 * q, oben = kegelspitze(jetzt);
    for (j = 0; j <= 40; j++) { w = j / 40 * Math.PI * 2; var u = 1 + .045 * Math.sin(w * 3 + 1) + .035 * Math.sin(w * 5 + 2); d += (j ? "L" : "M") + (MX + kx * u * Math.cos(w)).toFixed(1) + " " + (795 + ky * u * Math.sin(w)).toFixed(1); }
    kammer.setAttribute("d", d + "Z"); kammerform.setAttribute("d", d + "Z");
    var ob = oben + 3, unten = 795 - ky * .93;
    rohr.setAttribute("d", rohrform(ob, unten + 4, 12)); 
    var kopf = f > 0 ? unten - (unten - ob) * (steig - zw(f, .84, 1) * .75) : unten - (unten - ob) * .25; if (f === 0 && n === 0) kopf = unten;
    if (f > 0 && n > 0) kopf = Math.min(kopf, unten - (unten - ob) * .25);
    saeule.setAttribute("d", kopf < unten - 6 ? rohrform(kopf, unten + 10, 9.5) : "");
    el("vu-magma").setAttribute("patternTransform", "translate(" + (MX - 95) + " " + (-(t * (zaeh ? 420 : 700)) % 380).toFixed(1) + ")");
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
    feuer(f, jetzt, oben, zaeh);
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
  function lauf(z) { var dt = Math.min(.1, (z - letzte) / 1000); letzte = z; t = Math.min(MAXN, t + dt / (t < 1 ? 12 : t < 2 ? 9 : 4.5)); if (t >= MAXN) { t = MAXN; zeichne(); halt(); return; } zeichne(); laeuft = requestAnimationFrame(lauf); }
  el("vu-los").addEventListener("click", function () { if (laeuft) { halt(); return; } if (t >= MAXN) t = 0; el("vu-los").textContent = "Anhalten"; letzte = performance.now(); laeuft = requestAnimationFrame(lauf); });
  el("vu-t").addEventListener("input", function () { t = parseFloat(this.value); if (laeuft) halt(); zeichne(); });
  el("vu-vgl").addEventListener("change", zeichne);
  [].forEach.call(document.querySelectorAll("input[name=vu-art]"), function (r) { r.addEventListener("change", function () { if (r.checked) { art = r.value; zeichne(); } }); });
  /* Am Handy näher heran */
  function nah() { var h = window.matchMedia && matchMedia("(max-width:40em)").matches; S.setAttribute("viewBox", h ? "220 0 1160 900" : "0 0 1600 900"); }
  nah(); window.addEventListener("resize", function () { nah(); zeichne(); }); zeichne();
})();
