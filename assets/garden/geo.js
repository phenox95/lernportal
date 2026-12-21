/* Entwurf 5 „Garden“: Geografie-Seite (Prototyp)
   1. Klimastreifen: Regler „Bis Jahr“ blendet Streifen ein, „Abspielen“ läuft die Jahre ab.
   2. Insel: Regler „Meeresspiegel steigt um“ zeigt überflutetes Land (Muster plus Farbe), den Wasserstand im
      Schnitt und für jeden Ort „Trocken“ oder „Überflutet“ (als Text, nicht nur als Farbe).
   Ohne JavaScript sind alle Streifen sichtbar und die Karte zeigt den heutigen Meeresspiegel.
   Bei „Ohne Bewegung“ (data-ruhe="an") und prefers-reduced-motion springt „Abspielen“ ans Ende. */
(function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  function ruhig() {
    var an = document.documentElement.getAttribute("data-ruhe") === "an";
    var mq = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    return an || mq;
  }
  function komma(x, n) { return x.toFixed(n).replace(".", ","); }

  /* ---- Klimastreifen ---------------------------------------------------- */
  (function () {
    var svg = $("klima-svg");
    if (!svg) return;
    var regler = $("klima-jahr"), wert = $("klima-wert"), box = $("klima-regler"), marke = $("klima-marke"), spiel = $("klima-spiel");
    var rects = svg.querySelectorAll("rect");
    var erstes = parseInt(regler.min, 10), letztes = parseInt(regler.max, 10);
    var lauf = null;
    function zeige(jahr) {
      jahr = Math.max(erstes, Math.min(letztes, Math.round(jahr)));
      for (var i = 0; i < rects.length; i++) {
        var j = parseInt(rects[i].getAttribute("data-j"), 10);
        rects[i].setAttribute("opacity", j <= jahr ? "1" : "0");
      }
      regler.value = jahr;
      var r = rects[jahr - erstes], w = parseFloat(r.getAttribute("data-w"));
      wert.textContent = jahr + ": " + (w >= 0 ? "+" : "−") + komma(Math.abs(w), 2) + " °C gegenüber dem Mittel 1951 bis 1980";
      var px = (jahr - erstes + 0.5) / rects.length * svg.getBoundingClientRect().width;
      var t = "translateX(" + px.toFixed(1) + "px)";
      marke.style.webkitTransform = t; marke.style.transform = t;
    }
    function stopp() { if (lauf) { cancelAnimationFrame(lauf); lauf = null; } spiel.textContent = "Abspielen"; }
    function spielen() {
      if (lauf) { stopp(); return; }
      if (ruhig()) { zeige(letztes); return; }
      var start = parseInt(regler.value, 10) >= letztes ? erstes : parseInt(regler.value, 10);
      var t0 = null, dauer = 7000 * (letztes - start) / (letztes - erstes) + 300;
      spiel.textContent = "Anhalten";
      function schritt(t) {
        if (t0 === null) t0 = t;
        var q = Math.min(1, (t - t0) / dauer);
        zeige(start + (letztes - start) * q);
        if (q < 1) lauf = requestAnimationFrame(schritt); else { lauf = null; spiel.textContent = "Abspielen"; }
      }
      lauf = requestAnimationFrame(schritt);
    }
    box.hidden = false; marke.hidden = false;
    regler.addEventListener("input", function () { stopp(); zeige(parseInt(regler.value, 10)); });
    spiel.addEventListener("click", spielen);
    window.addEventListener("resize", function () { zeige(parseInt(regler.value, 10)); });
    zeige(letztes);
  })();

  /* ---- Insel und Meeresspiegel ----------------------------------------- */
  (function () {
    var svg = $("insel-svg");
    if (!svg || !window.GEO) return;
    var regler = $("pegel-regler"), wert = $("pegel-wert"), box = $("pegel"), anteil = $("pegel-anteil");
    var flut = svg.querySelectorAll(".flut"), orte = document.querySelectorAll("#orte li");
    var wasser = $("profil-wasser"), linie = $("profil-linie");
    var stufen = window.GEO.pegel;          /* 0, 1, 2, 5, 10, 20 m */
    var GRUND = 72, F = 0.4;                /* Profil: Grundlinie, Einheiten je m */
    function zeige(i) {
      var s = stufen[i];
      for (var k = 0; k < flut.length; k++) flut[k].setAttribute("class", "flut" + (parseInt(flut[k].getAttribute("data-s"), 10) === s ? " an" : ""));
      wert.textContent = s === 0 ? "0 m (heute)" : s + " m";
      var a = window.GEO.anteil[String(s)];
      anteil.textContent = s === 0 ? "Das Land ist heute trocken." : "Etwa " + komma(a, 0) + " von 100 Teilen des heutigen Landes sind überflutet.";
      for (var o = 0; o < orte.length; o++) {
        var h = parseFloat(orte[o].getAttribute("data-h"));
        var unter = h <= s;
        orte[o].className = unter ? "unter" : "";
        orte[o].querySelector(".stand").textContent = unter ? "Überflutet." : "Trocken.";
      }
      var y = GRUND - F * s;
      wasser.setAttribute("y", y.toFixed(1)); wasser.setAttribute("height", (F * s).toFixed(1));
      linie.setAttribute("y1", y.toFixed(1)); linie.setAttribute("y2", y.toFixed(1));
    }
    box.hidden = false;
    regler.addEventListener("input", function () { zeige(parseInt(regler.value, 10)); });
    zeige(0);
  })();
})();
