/* Entwurf 5 „Garden“: Biologie-Seite (Prototyp)
   1. Größenlineal: Punkte der Skala wählen eine von 7 Stufen. Ohne JavaScript stehen alle Stufen untereinander.
   2. Mitose: Chromosomen, Zellform, Kern und Spindelfasern werden von einer Phase zur nächsten
      per requestAnimationFrame verschoben (setAttribute, keine neuen CSS-Funktionen, läuft auf älteren Boards).
   Bei „Ohne Bewegung“ (data-ruhe="an") oder prefers-reduced-motion springt die Zeichnung ohne Übergang.
   Sendet nichts, speichert nichts. */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  function $(id) { return document.getElementById(id); }
  function ruhig() {
    var an = document.documentElement.getAttribute("data-ruhe") === "an";
    var mq = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    return an || mq;
  }

  /* ---- Größenlineal ---------------------------------------------------- */
  (function () {
    var wurzel = $("lineal");
    if (!wurzel) return;
    var wert = $("lineal-wert"), marke = $("lineal-marke");
    var stufen = wurzel.querySelectorAll(".stufe"), punkte = wurzel.querySelectorAll(".punkt");
    var zu = $("lineal-zurueck"), weiter = $("lineal-weiter"), schritte = $("lineal-schritte");
    var n = stufen.length;
    var achse = wurzel.querySelector(".achse-log");
    var jetzt = 0;
    function setzeMarke(i) {
      var px = parseFloat(punkte[i].style.left) / 100 * achse.offsetWidth;
      var t = "translateX(" + px.toFixed(1) + "px)";
      marke.style.webkitTransform = t; marke.style.transform = t;
    }
    window.addEventListener("resize", function () { setzeMarke(jetzt); });
    function zeige(i) {
      i = Math.max(0, Math.min(n - 1, i));
      for (var k = 0; k < n; k++) {
        stufen[k].className = "stufe" + (k === i ? " aktiv" : "");
        punkte[k].className = "punkt" + (k === i ? " aktiv" : "");
        punkte[k].setAttribute("aria-pressed", k === i ? "true" : "false");
      }
      setzeMarke(i);
      jetzt = i;
      var name = stufen[i].querySelector("h3").textContent;
      wert.textContent = (i + 1) + " von " + n + ": " + name;
      zu.disabled = i === 0; weiter.disabled = i === n - 1;
    }
    wurzel.className += " js";
    schritte.hidden = false;
    for (var q = 0; q < n; q++) (function (k) { punkte[k].addEventListener("click", function () { zeige(k); }); })(q);
    zu.addEventListener("click", function () { zeige(jetzt - 1); });
    weiter.addEventListener("click", function () { zeige(jetzt + 1); });
    zeige(0);
  })();

  /* ---- Mitose ---------------------------------------------------------- */
  (function () {
    var svg = $("mitose-svg");
    if (!svg) return;
    var zelle = $("m-zelle"), kern = $("m-kern-g"), kA = $("m-kern-a"), kB = $("m-kern-b"), nuk = $("m-nukleolus");
    var gF = $("m-faser"), gC = $("m-chrom");
    var LR = [40, 130], RR = [360, 130];
    var FAKTOR = [1, 1, 0.7, 0.7];      /* 2 lange und 2 kurze Chromosomen */
    var PTS = 11;                        /* Stützpunkte je Chromatid */

    /* Zustand je Phase: 0-11 vier Chromosomen (x, y, Drehung), dann
       12 sep, 13 len, 14 dicke, 15 deckkraft, 16 kern, 17 kleine Kerne, 18 spindel,
       19 pinch, 20 rx, 21 bend, 22 wob (Wellen der dünnen Fäden) */
    var PH = [
      [182, 116, 20, 214, 122, -30, 190, 146, 70, 214, 104, -60, 2.5, 56, 2.2, 0.85, 1, 0, 0, 0, 150, 0, 6],
      [182, 116, 20, 214, 122, -30, 190, 146, 70, 214, 104, -60, 4, 36, 5.5, 1, 0.45, 0, 0.35, 0, 150, 0, 1.5],
      [200, 66, 90, 200, 108, 90, 200, 150, 90, 200, 192, 90, 4, 34, 6, 1, 0, 0, 1, 0, 150, 0, 0],
      [200, 66, 90, 200, 108, 90, 200, 150, 90, 200, 192, 90, 40, 30, 6, 1, 0, 0, 1, 0.12, 160, 16, 0],
      [200, 102, 90, 200, 122, 90, 200, 142, 90, 200, 162, 90, 82, 14, 4.5, 1, 0, 0.9, 0.35, 0.55, 172, 5, 1.5],
      [200, 102, 90, 200, 122, 90, 200, 142, 90, 200, 162, 90, 82, 22, 3, 0.85, 0, 1, 0, 1, 176, 0, 4]
    ];
    var NCH = 8;
    /* Verzögerung und Anteil der Übergangszeit je Zahl: Kern und Fasern zuerst, Chromosomen danach, Einschnürung zuletzt */
    var VER = {}, k0;
    for (k0 = 0; k0 < 12; k0++) VER[k0] = [0.12, 0.88];
    VER[12] = [0.2, 0.8]; VER[13] = [0.1, 0.6]; VER[14] = [0.1, 0.6]; VER[15] = [0, 0.7];
    VER[16] = [0, 0.55]; VER[17] = [0.45, 0.55]; VER[18] = [0.05, 0.6]; VER[19] = [0.3, 0.7]; VER[20] = [0.3, 0.7]; VER[21] = [0.3, 0.7]; VER[22] = [0.1, 0.7];

    function el(name, klasse, eltern) {
      var x = document.createElementNS(NS, name);
      if (klasse) x.setAttribute("class", klasse);
      eltern.appendChild(x);
      return x;
    }
    var fasern = [], umriss = [], linien = [], zentro = [], i;
    for (i = 0; i < NCH; i++) fasern.push(el("line", "", gF));
    for (i = 0; i < NCH; i++) umriss.push(el("polyline", "m-umriss", gC));
    for (i = 0; i < NCH; i++) linien.push(el("polyline", "m-c" + Math.floor(i / 2), gC));
    for (i = 0; i < NCH; i++) zentro.push(el("circle", "m-zentro", gC));
    for (i = 0; i < NCH; i++) { zentro[i].setAttribute("r", "3"); }

    function umriss_pfad(rx, ry, p) {
      var d = "", t, steps = 72, th, x, h;
      for (t = 0; t <= steps * 2; t++) {
        th = Math.PI * t / steps;
        var uneben = 1 + 0.014 * Math.sin(3 * th + 0.6) + 0.008 * Math.sin(5 * th);
        x = -rx * Math.cos(th) * uneben; h = ry * Math.sin(th) * uneben;
        h = h * (1 - p * 0.94 * Math.exp(-(x / 46) * (x / 46)));
        d += (t === 0 ? "M" : "L") + (200 + x).toFixed(1) + " " + (130 + h).toFixed(1);
      }
      return d + "Z";
    }

    function zeichne(s) {
      var sep = s[12], len = s[13], dick = s[14], op = s[15], bend = s[21], wob = s[22];
      var d = umriss_pfad(s[20], 105, s[19]);
      zelle.setAttribute("d", d);
      kern.setAttribute("opacity", s[16].toFixed(2));
      nuk.setAttribute("opacity", Math.max(0, (s[16] * 2 - 1)).toFixed(2));
      kA.setAttribute("opacity", s[17].toFixed(2)); kB.setAttribute("opacity", s[17].toFixed(2));
      gF.setAttribute("opacity", s[18].toFixed(2));
      for (var c = 0; c < 4; c++) {
        var cx = s[c * 3], cy = s[c * 3 + 1], w = s[c * 3 + 2] * Math.PI / 180;
        var ux = Math.cos(w), uy = Math.sin(w), nx = -uy, ny = ux;
        var L = len * FAKTOR[c];
        for (var h3 = 0; h3 < 2; h3++) {
          var sg = h3 === 0 ? 1 : -1;
          var mx = cx + nx * sep * sg, my = cy + ny * sep * sg;
          var pts = "", q;
          for (q = 0; q < PTS; q++) {
            var u = -1 + (2 * q) / (PTS - 1);
            var tr = Math.abs(u) * bend;
            var wv = wob * Math.sin(u * 5 + c * 1.7 + h3 * 0.9) * (1 - Math.abs(u) * 0.3);
            var px = mx + ux * u * L / 2 - nx * sg * tr + nx * wv;
            var py = my + uy * u * L / 2 - ny * sg * tr + ny * wv;
            pts += px.toFixed(1) + "," + py.toFixed(1) + " ";
          }
          var k = c * 2 + h3;
          umriss[k].setAttribute("points", pts); linien[k].setAttribute("points", pts);
          umriss[k].setAttribute("stroke-width", (dick + 2.6).toFixed(1)); linien[k].setAttribute("stroke-width", dick.toFixed(1));
          umriss[k].setAttribute("opacity", (op * (dick > 3 ? 1 : 0)).toFixed(2)); linien[k].setAttribute("opacity", op.toFixed(2));
          zentro[k].setAttribute("cx", mx.toFixed(1)); zentro[k].setAttribute("cy", my.toFixed(1));
          zentro[k].setAttribute("opacity", Math.max(0, Math.min(1, (dick - 3.5) / 2) * op).toFixed(2));
          var pl = h3 === 0 ? LR : RR;
          var fa = fasern[k];
          fa.setAttribute("x1", pl[0]); fa.setAttribute("y1", pl[1]); fa.setAttribute("x2", mx.toFixed(1)); fa.setAttribute("y2", my.toFixed(1));
        }
      }
    }

    var aktuell = PH[0].slice(), phase = 0, anim = null, spiel = null;
    var knoepfe = document.querySelectorAll("#phasenliste .phase");
    var texte = document.querySelectorAll("#phasentexte > li");
    var abspielen = $("m-abspielen"), zurueck = $("m-zurueck"), weiter = $("m-weiter");

    function setzeText(i) {
      for (var k = 0; k < texte.length; k++) {
        texte[k].className = k === i ? "aktiv" : "";
        knoepfe[k].className = "phase" + (k === i ? " aktiv" : "");
        if (k === i) knoepfe[k].setAttribute("aria-current", "step"); else knoepfe[k].removeAttribute("aria-current");
      }
      zurueck.disabled = i === 0; weiter.disabled = i === PH.length - 1;
      var nr = document.querySelectorAll(".mikro-nr");
      for (var z = 0; z < nr.length; z++) nr[z].className = "mikro-nr" + (parseInt(nr[z].getAttribute("data-phase"), 10) === i ? " aktiv" : "");
    }
    var marken = svg.querySelectorAll(".marken");
    function versteckeMarken() { for (var m = 0; m < marken.length; m++) marken[m].setAttribute("class", "marken"); }
    function zeigeMarken(i) { if (marken[i]) marken[i].setAttribute("class", "marken an"); }
    function gehe(i, dauer) {
      i = Math.max(0, Math.min(PH.length - 1, i));
      phase = i; setzeText(i); versteckeMarken();
      var von = aktuell.slice(), nach = PH[i];
      if (anim) { cancelAnimationFrame(anim); anim = null; }
      if (ruhig() || dauer === 0 || !window.requestAnimationFrame) { aktuell = nach.slice(); zeichne(aktuell); zeigeMarken(i); return; }
      var t0 = null;
      function schritt(t) {
        if (t0 === null) t0 = t;
        var q = Math.min(1, (t - t0) / (dauer || 700));
        for (var k = 0; k < nach.length; k++) {
          var v = VER[k] || [0, 1];
          var qq = Math.max(0, Math.min(1, (q - v[0]) / v[1]));
          var e = qq < 0.5 ? 8 * qq * qq * qq * qq : 1 - Math.pow(-2 * qq + 2, 4) / 2;
          aktuell[k] = von[k] + (nach[k] - von[k]) * e;
        }
        zeichne(aktuell);
        if (q < 1) anim = requestAnimationFrame(schritt); else { anim = null; zeigeMarken(i); }
      }
      anim = requestAnimationFrame(schritt);
    }
    function stopp() {
      if (spiel) { clearTimeout(spiel); spiel = null; }
      abspielen.textContent = "Abspielen";
    }
    function lauf() {
      if (phase >= PH.length - 1) { stopp(); return; }
      spiel = setTimeout(function () { gehe(phase + 1, 1500); lauf(); }, 3600);
    }

    document.getElementById("phasenliste").hidden = false;
    document.getElementById("steuerung").hidden = false;
    for (i = 0; i < knoepfe.length; i++) (function (k) { knoepfe[k].addEventListener("click", function () { stopp(); gehe(k); }); })(i);
    zurueck.addEventListener("click", function () { stopp(); gehe(phase - 1); });
    weiter.addEventListener("click", function () { stopp(); gehe(phase + 1); });
    abspielen.addEventListener("click", function () {
      if (spiel) { stopp(); return; }
      if (phase >= PH.length - 1) gehe(0, 0);
      abspielen.textContent = "Anhalten";
      spiel = setTimeout(function () { gehe(phase + 1, 1500); lauf(); }, 300);
    });
    var wurzel = $("mitose"); wurzel.className += " js";
    zeichne(aktuell); setzeText(0); zeigeMarken(0);
  })();
})();
