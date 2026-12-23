/* Monsun: Karte von Südasien mit Monatsregler (0 = Anfang Januar bis 12 = Ende Dezember).
   Wind, Regen, Hoch und Tief hängen nur vom Monat ab. Die Pfeile wandern dazu ständig weiter (ES5, für ältere Boards). */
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
  function lon(x) { return 80 + (x / F - 1950) / 105; } function lat(y) { return 20 + (1900 - y / F) / 111; }
  var t = .5, uhr = 0, laeuft = false, letzte = 0, ruhig = window.matchMedia && matchMedia("(prefers-reduced-motion:reduce)").matches;

  function sommer(t) { return zw(t, 4.4, 5.6) * (1 - zw(t, 8.7, 10)); }              /* 0 bis 1 */
  function winter(t) { return 1 - zw(t, 2, 3.8) + zw(t, 9.7, 11); }
  /* Windrichtung und Stärke am Ort (Bildkoordinaten, y zeigt nach unten) */
  function wind(x, y, s, w) {
    var la = lat(y), lo = lon(x), u, v, uw, vw;
    /* Sommer: aus Südwesten über das Meer, in der Bucht nach Norden, in der Gangesebene nach Nordwesten */
    u = 1; v = -.62; if (la < 6) { v = -.75; u = .85; }
    var bucht = zw(lo, 83, 90) * zw(la, 13, 21); u = u * (1 - bucht) + (-.1) * bucht; v = v * (1 - bucht) - 1 * bucht;
    var gang = zw(la, 23, 25.5) * zw(lo, 73, 79); u = u * (1 - gang) - 1 * gang; v = v * (1 - gang) - .42 * gang;
    /* Winter: aus Nordosten; in der Gangesebene erst nach Südosten */
    uw = -1; vw = .62; var g2 = zw(la, 22.5, 25.5); uw = uw * (1 - g2) + .8 * g2; vw = vw * (1 - g2) + .55 * g2;
    var berg = 1 - zw(la, 27.5 - (lo - 80) * .12 + (lo < 77 ? (77 - lo) * 1.0 : 0), 29.8 - (lo - 80) * .12 + (lo < 77 ? (77 - lo) * 1.1 : 0));
    return [(u * s + uw * w * .8), (v * s + vw * w * .8), berg];
  }
  var gR = el("mo-regen"), gW = el("mo-wind");
  /* Regen: schräge Striche. Der Regen kommt Anfang Juni im Süden an und erreicht bis Juli den Nordwesten. */
  var TROPF = [];
  for (j = 0; j < 34; j++) for (i = 0; i < 32; i++) {
    var x = 25 + i * 50 + zufall(j * 40 + i) * 34, y = 25 + j * 50 + zufall(j * 40 + i + 900) * 34, la = lat(y), lo = lon(x), an, ab, st;
    var bergN = 27.9 - (lo - 80) * .22 + (lo < 79 ? (79 - lo) * .95 : 0), wueste = lo < 73.5 && la > 24;
    if (la > bergN || lo < 67.5 && la > 21 || wueste || lo > 97 && la < 14) continue;
    an = 5 + Math.max(0, (la - 8) * .043 + (78 - lo) * .02 * (la > 18 ? 1.6 : 0)) + (lo > 88 ? -.15 : 0); ab = 9.6 - Math.max(0, (la - 14) * .055) - (lo < 76 ? .15 : 0);
    st = .34; if (lo > 72 && lo < 75.6 && la > 9 && la < 21 && lo < 77.8 - (la - 8) * .37 + .5) st = 1;     /* Westküste vor den Westghats */
    else if (lo > 88 && la > 20) st = .95; else if (la > bergN - 2.2) st = .75; else if (lo > 80 && la > 17) st = .6; else if (lo > 75.4 && lo < 80 && la < 19 && la > 9) st = .16; else if (lo < 72) st = .22; else if (la < 8) st = .3;
    if (zufall(j * 40 + i + 77) > st) continue;
    TROPF.push({ an: an, ab: ab, z: zufall(i * 31 + j * 7), e: neu("path", { d: "M" + x.toFixed(0) + " " + y.toFixed(0) + "l-9 25", stroke: "#123F73", "stroke-width": 5.5, "stroke-linecap": "round" }, gR) });
  }
  /* Windpfeile: Startplätze im Raster, jeder wandert ein Stück mit dem Wind und fängt dann neu an */
  var PF = [], n = 0;
  for (j = 0; j < 8; j++) for (i = 0; i < 6; i++) { PF.push({ x: 150 + i * 262 + (j % 2) * 120, y: 130 + j * 200, z: zufall(n + 5), hell: neu("path", { fill: "none", stroke: "#fff", "stroke-width": 17, "stroke-linecap": "round", "stroke-linejoin": "round", "stroke-opacity": .8 }, gW), e: neu("path", { fill: "none", stroke: T, "stroke-width": 7, "stroke-linecap": "round", "stroke-linejoin": "round" }, gW) }); n++; }

  function pfeile() {
    var s = sommer(t), w = winter(t), k = K.getBoundingClientRect().width < 560 ? 1.5 : 1;
    PF.forEach(function (p, nr) {
      var q = (p.z + uhr * .16) % 1, x = p.x, y = p.y, o = [], m, v = wind(x, y, s, w), st = Math.sqrt(v[0] * v[0] + v[1] * v[1]);
      var l = 105 * Math.min(1.15, st) * (k > 1 ? 1.25 : 1), weg = (q - .5) * 170 * Math.min(1, st + .2), schr, a, b;
      if (k > 1 && nr % 2) st = 0;
      /* erst zum Startpunkt laufen, dann den Pfeil als kurze Stromlinie zeichnen */
      schr = weg / 6; for (m = 0; m < 6; m++) { a = wind(x, y, s, w); b = Math.sqrt(a[0] * a[0] + a[1] * a[1]) || 1; x += a[0] / b * schr; y += a[1] / b * schr; }
      for (m = 0; m <= 7; m++) { o.push([x, y]); a = wind(x, y, s, w); b = Math.sqrt(a[0] * a[0] + a[1] * a[1]) || 1; x += a[0] / b * l / 7; y += a[1] / b * l / 7; }
      var berg = Math.min(wind(o[0][0], o[0][1], s, w)[2], wind(o[7][0], o[7][1], s, w)[2]), sicht = Math.sin(Math.PI * q) * Math.min(1, st * 1.6) * berg; if (st < .12 || x < 20 || x > B - 20 || y < 20 || y > H - 20) sicht = 0; if (ruhig) sicht = sicht > 0 ? 1 : 0;
      p.e.setAttribute("opacity", Math.min(1, sicht * 1.5).toFixed(2)); p.hell.setAttribute("opacity", Math.min(1, sicht * 1.5).toFixed(2)); if (!sicht) return;
      var d = "M" + o.map(function (c) { return c[0].toFixed(1) + " " + c[1].toFixed(1); }).join("L"), r = Math.atan2(o[7][1] - o[6][1], o[7][0] - o[6][0]), h = Math.min(26 * k, l * .4);
      d += "M" + (o[7][0] - h * Math.cos(r - .55)).toFixed(1) + " " + (o[7][1] - h * Math.sin(r - .55)).toFixed(1) + "L" + o[7][0].toFixed(1) + " " + o[7][1].toFixed(1) + "L" + (o[7][0] - h * Math.cos(r + .55)).toFixed(1) + " " + (o[7][1] - h * Math.sin(r + .55)).toFixed(1);
      p.e.setAttribute("d", d); p.hell.setAttribute("d", d); p.e.setAttribute("stroke-width", 7 * k); p.hell.setAttribute("stroke-width", 17 * k);
    });
  }
  function wert(L) { var q = t - .5, a = Math.floor(q), f = q - a; return L[(a + 12) % 12] * (1 - f) + L[(a + 13) % 12] * f; }
  /* Balken für Mumbai */
  var gB = el("mo-balken"), BA = [];
  for (i = 0; i < 12; i++) { var bh = Math.max(2, REGEN[i] * .3); BA.push(neu("rect", { x: 66 + i * 43, y: 262 - bh, width: 31, height: bh, stroke: T, "stroke-width": 2 }, gB)); neu("text", { x: 81.5 + i * 43, y: 294, "text-anchor": "middle" }, gB).textContent = NAME[i].charAt(0); }

  function zeichne() {
    var m = Math.min(11, Math.floor(t)), s = sommer(t), w = winter(t), l = Math.round(wert(LAND)), me = Math.round(wert(MEER)), x;
    if (t === 0 || t === 12) { l = 15; me = 27; }
    el("mo-gruen").setAttribute("opacity", (zw(t, 5.2, 7) * (1 - .55 * zw(t, 9.6, 11.8)) + .45 * (1 - zw(t, 0, 2.6))).toFixed(2));
    TROPF.forEach(function (r) { var an = t > r.an + r.z * .12 && t < r.ab - r.z * .25; r.e.setAttribute("display", an ? "inline" : "none"); });
    el("mo-sw").setAttribute("opacity", s.toFixed(2)); el("mo-wi").setAttribute("opacity", w.toFixed(2));
    BA.forEach(function (b, i) { b.setAttribute("fill", i === m ? "#123F73" : "#9CC3D8"); });
    if (s > .5) x = t < 6 ? "Das Land ist heiß. Über dem Land liegt ein Tief. Feuchte Luft weht vom Meer zum Land. Der Regen zieht von Süden nach Norden." : "Sommermonsun: Der Wind kommt aus Südwesten vom Meer. Er bringt viel Regen.";
    else if (w > .5) x = "Wintermonsun: Das Land ist kühler als das Meer. Über dem Land liegt ein Hoch. Trockene Luft weht zum Meer.";
    else if (t < 6) x = "Das Land heizt sich auf. Der Wind ist schwach. Alle warten auf den Regen.";
    else x = "Das Land kühlt ab. Der Regen zieht sich nach Süden zurück. Der Wind dreht sich.";
    if (el("mo-text").textContent !== x) el("mo-text").textContent = x;
    if (el("mo-monat").textContent !== NAME[m]) el("mo-monat").textContent = NAME[m];
    el("mo-to").textContent = NAME[m]; el("mo-land").textContent = l + " °C"; el("mo-meer").textContent = me + " °C"; el("mo-mm").textContent = REGEN[m] + " mm"; el("mo-t").value = t; pfeile();
  }
  function bild(z) {
    var dt = Math.min(.1, (z - letzte) / 1000); letzte = z; uhr += dt;
    if (laeuft) { t += dt * .75; if (t >= 12) { t = 12; stopp(); } zeichne(); }
    else if (!ruhig && sichtbar) pfeile();
    requestAnimationFrame(bild);
  }
  var sichtbar = true; if (window.IntersectionObserver) new IntersectionObserver(function (e) { sichtbar = e[e.length - 1].isIntersecting; }).observe(K);
  function stopp() { laeuft = false; el("mo-los").textContent = "Abspielen"; }
  el("mo-los").addEventListener("click", function () { if (laeuft) { stopp(); return; } if (t >= 12) t = 0; laeuft = true; this.textContent = "Anhalten"; });
  el("mo-t").addEventListener("input", function () { t = parseFloat(this.value); stopp(); zeichne(); });
  zeichne(); requestAnimationFrame(function (z) { letzte = z; bild(z); });
})();
