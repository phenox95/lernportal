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
    function zeige(i) {
      i = Math.max(0, Math.min(n - 1, i));
      for (var k = 0; k < n; k++) {
        stufen[k].className = "stufe" + (k === i ? " aktiv" : "");
        punkte[k].className = "punkt" + (k === i ? " aktiv" : "");
        punkte[k].setAttribute("aria-pressed", k === i ? "true" : "false");
      }
      marke.style.left = punkte[i].style.left;
      jetzt = i;
      var name = stufen[i].querySelector("h3").textContent;
      wert.textContent = (i + 1) + " von " + n + ": " + name;
      zu.disabled = i === 0; weiter.disabled = i === n - 1;
    }
    wurzel.className += " js";
    var jetzt = 0;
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
    var zelle = $("m-zelle"), kern = $("m-kern"), kA = $("m-kern-a"), kB = $("m-kern-b");
    var gF = $("m-faser"), gC = $("m-chrom");
    var LR = [40, 130], RR = [360, 130];

    /* Zustand je Phase: 4 Chromosomen (x, y, Drehung), dann
       sep (Abstand der Chromatiden), len, dicke, deckkraft, kern, kleineKerne, spindel, pinch, rx */
    var PH = [
      [172, 108, 20, 222, 118, -30, 186, 156, 70, 226, 92, -60, 3, 36, 2, 0.55, 1, 0, 0, 0, 150],
      [172, 108, 20, 222, 118, -30, 186, 156, 70, 226, 92, -60, 3, 28, 5, 1, 0.45, 0, 0.35, 0, 150],
      [200, 78, 90, 200, 112, 90, 200, 146, 90, 200, 180, 90, 3, 28, 5, 1, 0, 0, 1, 0, 150],
      [200, 78, 90, 200, 112, 90, 200, 146, 90, 200, 180, 90, 40, 28, 5, 1, 0, 0, 1, 0.12, 160],
      [200, 100, 90, 200, 120, 90, 200, 140, 90, 200, 160, 90, 82, 14, 5, 1, 0, 0.9, 0.35, 0.55, 172],
      [200, 100, 90, 200, 120, 90, 200, 140, 90, 200, 160, 90, 82, 14, 3, 0.6, 0, 1, 0, 1, 176]
    ];
    var NCH = 8;
    var linien = [], fasern = [], i;
    for (i = 0; i < NCH; i++) {
      var l = document.createElementNS(NS, "line"); l.setAttribute("stroke-linecap", "round"); gC.appendChild(l); linien.push(l);
      var f = document.createElementNS(NS, "line"); gF.appendChild(f); fasern.push(f);
    }
    function zeichne(s) {
      var sep = s[12], len = s[13], dick = s[14], op = s[15];
      var rx = s[20], ry = 105, p = s[19];
      var d = "", t, steps = 60, th, x, h;
      for (t = 0; t <= steps * 2; t++) {
        th = Math.PI * t / steps;
        x = -rx * Math.cos(th); h = ry * Math.sin(th);
        h = h * (1 - p * 0.94 * Math.exp(-(x / 46) * (x / 46)));
        d += (t === 0 ? "M" : "L") + (200 + x).toFixed(1) + " " + (130 + h).toFixed(1);
      }
      zelle.setAttribute("d", d + "Z");
      kern.setAttribute("opacity", s[16].toFixed(2));
      kA.setAttribute("opacity", s[17].toFixed(2)); kB.setAttribute("opacity", s[17].toFixed(2));
      gF.setAttribute("opacity", s[18].toFixed(2));
      for (var c = 0; c < 4; c++) {
        var cx = s[c * 3], cy = s[c * 3 + 1], w = s[c * 3 + 2] * Math.PI / 180;
        var ux = Math.cos(w), uy = Math.sin(w), nx = -uy, ny = ux;
        for (var h3 = 0; h3 < 2; h3++) {
          var sg = h3 === 0 ? -1 : 1;
          var mx = cx + nx * sep * sg, my = cy + ny * sep * sg;
          var li = linien[c * 2 + h3];
          li.setAttribute("x1", (mx - ux * len / 2).toFixed(1)); li.setAttribute("y1", (my - uy * len / 2).toFixed(1));
          li.setAttribute("x2", (mx + ux * len / 2).toFixed(1)); li.setAttribute("y2", (my + uy * len / 2).toFixed(1));
          li.setAttribute("stroke-width", dick.toFixed(1)); li.setAttribute("opacity", op.toFixed(2));
          var pol = h3 === 0 ? LR : RR;
          var fa = fasern[c * 2 + h3];
          fa.setAttribute("x1", pol[0]); fa.setAttribute("y1", pol[1]); fa.setAttribute("x2", mx.toFixed(1)); fa.setAttribute("y2", my.toFixed(1));
        }
      }
    }

    var aktuell = PH[0].slice(), phase = 0, anim = null, spiel = null;
    var knoepfe = document.querySelectorAll("#phasenliste .phase");
    var texte = document.querySelectorAll("#phasentexte li");
    var abspielen = $("m-abspielen"), zurueck = $("m-zurueck"), weiter = $("m-weiter");

    function setzeText(i) {
      for (var k = 0; k < texte.length; k++) {
        texte[k].className = k === i ? "aktiv" : "";
        knoepfe[k].className = "phase" + (k === i ? " aktiv" : "");
        if (k === i) knoepfe[k].setAttribute("aria-current", "step"); else knoepfe[k].removeAttribute("aria-current");
      }
      zurueck.disabled = i === 0; weiter.disabled = i === PH.length - 1;
    }
    function gehe(i, dauer) {
      i = Math.max(0, Math.min(PH.length - 1, i));
      phase = i; setzeText(i);
      var von = aktuell.slice(), nach = PH[i];
      if (anim) { cancelAnimationFrame(anim); anim = null; }
      if (ruhig() || dauer === 0 || !window.requestAnimationFrame) { aktuell = nach.slice(); zeichne(aktuell); return; }
      var t0 = null;
      function schritt(t) {
        if (t0 === null) t0 = t;
        var q = Math.min(1, (t - t0) / (dauer || 900));
        var e = q < 0.5 ? 2 * q * q : 1 - Math.pow(-2 * q + 2, 2) / 2;
        for (var k = 0; k < nach.length; k++) aktuell[k] = von[k] + (nach[k] - von[k]) * e;
        zeichne(aktuell);
        if (q < 1) anim = requestAnimationFrame(schritt); else anim = null;
      }
      anim = requestAnimationFrame(schritt);
    }
    function stopp() {
      if (spiel) { clearTimeout(spiel); spiel = null; }
      abspielen.textContent = "Abspielen";
    }
    function lauf() {
      if (phase >= PH.length - 1) { stopp(); return; }
      spiel = setTimeout(function () { gehe(phase + 1); lauf(); }, 2600);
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
      spiel = setTimeout(function () { gehe(phase + 1); lauf(); }, 400);
    });
    var wurzel = $("mitose"); wurzel.className += " js";
    zeichne(aktuell); setzeText(0);
  })();
})();
