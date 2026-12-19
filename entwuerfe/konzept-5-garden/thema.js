/* Entwurf 5 „Garden“: Themenseite Klimawandel (Prototyp)
   Teilchenmodell zum Treibhauseffekt. Sonnenlicht (gelb) fliegt durch die Luft und erwärmt die Erde.
   Die Erde sendet Wärme (rot) nach oben. Trifft ein Wärmeteilchen auf ein Gasmolekül, wird es aufgenommen
   und in eine zufällige Richtung wieder abgegeben: etwa die Hälfte geht zur Erde zurück.
   „Früher“ hat 5 Moleküle, „Mehr Treibhausgase“ 12. Die Zahlen entstehen im Modell, sie sind kein Messwert.
   Bei „Ohne Bewegung“ und prefers-reduced-motion bleibt das ruhige Schema mit Pfeilen. */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  var wurzel = document.getElementById("treib");
  if (!wurzel) return;
  var svg = document.getElementById("treib-svg");
  
  var texte = wurzel.querySelectorAll("p.modus-text");
  var gase = svg.querySelectorAll(".gas");
  var gT = document.getElementById("treib-teilchen"), statisch = document.getElementById("treib-statisch");
  var zaehler = document.getElementById("treib-zaehler"), zRaus = document.getElementById("z-raus"), zRueck = document.getElementById("z-rueck"), zText = document.getElementById("z-text");
  var legStat = document.getElementById("leg-stat"), legSim = document.getElementById("leg-sim"), steuer = document.getElementById("treib-steuer"), pause = document.getElementById("treib-pause");
  var schritte = wurzel.querySelectorAll("#treib-schritte li"), sperre = 0;
  function zeige(n) {
    var jetzt = Date.now();
    if (jetzt < sperre) return;
    sperre = jetzt + 1800;
    for (var s = 0; s < schritte.length; s++) schritte[s].className = schritte[s].getAttribute("data-s") === String(n) ? "aktiv" : "";
  }
  var bildtext = document.getElementById("treib-bildtext");
  function ruhig() {
    var an = document.documentElement.getAttribute("data-ruhe") === "an";
    var mq = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    return an || mq;
  }
  var modus = "wenig", sim = false, pausiert = false;

  /* ---- Regler ---------------------------------------------------------- */
  var regler = document.getElementById("treib-regler");
  var thermo = document.getElementById("treib-thermo"), fuell = document.getElementById("thermo-fuell"), thermoText = document.getElementById("thermo-text");
  var anzahl = 5, temp = 0.15, tempZiel = 0.15;
  function setze(n) {
    anzahl = n;
    modus = n >= 8 ? "mehr" : "wenig";
    svg.setAttribute("class", modus === "mehr" ? "mehr-modus" : "wenig-modus");
    for (var k = 0; k < texte.length; k++) texte[k].hidden = texte[k].getAttribute("data-modus") !== modus;
    tempZiel = 0.15 + 0.7 * (n - 5) / 7; if (tempZiel < 0.1) tempZiel = 0.1;
    for (var g = 0; g < gase.length; g++) gase[g].style.display = g < n ? "inline" : "none";
    zuruecksetzen();
    zeigeTemp();
  }
  function zeigeTemp() {
    fuell.style.transform = "scaleX(" + temp.toFixed(3) + ")";
    thermoText.textContent = temp < 0.2 ? "wie früher" : (temp < 0.5 ? "etwas wärmer" : "deutlich wärmer");
  }
  regler.addEventListener("input", function () { setze(parseInt(regler.value, 10)); });

  /* ---- Modell ---------------------------------------------------------- */
  var teilchen = [], nSonne = 0, raus = 0, rueck = 0, verlauf = [], zeitSonne = 0, letzte = null, pulse = [];
  var BAND_UNTEN = 150, BAND_OBEN = 98, ERDE = 243, WELTALL = 6;
  function neu(klasse, r) {
    var c = document.createElementNS(NS, "circle");
    c.setAttribute("class", klasse); c.setAttribute("r", r); gT.appendChild(c);
    return c;
  }
  function zuruecksetzen() {
    while (gT.firstChild) gT.removeChild(gT.firstChild);
    teilchen = []; pulse = []; raus = 0; rueck = 0; verlauf = []; zeitSonne = 0;
    for (var g = 0; g < gase.length; g++) gase[g].firstChild.setAttribute("r", "5.5");
    anzeige();
  }
  function aktiveGase() {
    var l = [];
    for (var g = 0; g < gase.length; g++) {
      if (g < anzahl) l.push(gase[g]);
    }
    return l;
  }
  function anzeige() {
    zRaus.textContent = raus; zRueck.textContent = rueck;
    var n = verlauf.length, r = 0;
    for (var v = 0; v < n; v++) r += verlauf[v];
    zText.textContent = n >= 20 ? "Von 10 Wärmeteilchen gehen etwa " + Math.round(10 * r / n) + " ins Weltall." : "";
  }
  function startSonne() {
    var ziel = 120 + Math.random() * 230;
    var p = { typ: "sonne", x: 78, y: 58, ax: 78, ay: 58, bx: ziel, by: ERDE, v: 150, el: neu("p-sonne", 3.6), gesehen: [] };
    teilchen.push(p); zeige(1);
  }
  function startWaerme(x, y, aufwaerts, winkelMax) {
    if (y >= ERDE) zeige(2);
    var w = (Math.random() * 2 - 1) * winkelMax * Math.PI / 180;
    var ry = aufwaerts ? WELTALL : ERDE;
    var dy = ry - y, dx = Math.tan(w) * Math.abs(dy);
    var bx = Math.max(6, Math.min(394, x + dx));
    teilchen.push({ typ: aufwaerts ? "hoch" : "runter", x: x, y: y, ax: x, ay: y, bx: bx, by: ry, v: 85, el: neu("p-warm", 2.8), gesehen: [] });
  }
  function schritt(t) {
    if (!sim) return;
    if (letzte === null) letzte = t;
    var dt = Math.min(0.05, (t - letzte) / 1000); letzte = t;
    if (pausiert) { requestAnimationFrame(schritt); return; }
    zeitSonne += dt;
    temp += (tempZiel - temp) * Math.min(1, dt * 0.35); zeigeTemp();
    if (zeitSonne > 0.7 && teilchen.length < 70) { zeitSonne = 0; startSonne(); }
    var gl = aktiveGase();
    for (var i = teilchen.length - 1; i >= 0; i--) {
      var p = teilchen[i];
      var dx = p.bx - p.ax, dy = p.by - p.ay, laenge = Math.sqrt(dx * dx + dy * dy) || 1;
      var schritt_ = p.v * dt;
      p.x += dx / laenge * schritt_; p.y += dy / laenge * schritt_;
      var fertig = (dy < 0 ? p.y <= p.by : p.y >= p.by);
      if (p.typ !== "sonne" && p.y < BAND_UNTEN && p.y > BAND_OBEN - 20) {
        var hit = null;
        for (var g = 0; g < gl.length; g++) {
          if (p.gesehen.indexOf(g) >= 0) continue;
          var ddx = parseFloat(gl[g].getAttribute("data-x")) - p.x, ddy = parseFloat(gl[g].getAttribute("data-y")) - p.y;
          if (ddx * ddx + ddy * ddy < 324) { p.gesehen.push(g); if (Math.random() < 0.9) { hit = gl[g]; break; } }
        }
        if (hit) {
          zeige(3); pulse.push({ g: hit, t: 0, ausgesendet: false, mx: parseFloat(hit.getAttribute("data-x")), my: parseFloat(hit.getAttribute("data-y")) });
          gT.removeChild(p.el); teilchen.splice(i, 1); continue;
        }
      }
      if (fertig) {
        gT.removeChild(p.el); teilchen.splice(i, 1);
        if (p.typ === "sonne") { startWaerme(p.bx, ERDE, true, 22); }
        else if (p.typ === "hoch") { raus++; verlauf.push(1); if (verlauf.length > 40) verlauf.shift(); anzeige(); }
        else { rueck++; verlauf.push(0); if (verlauf.length > 40) verlauf.shift(); anzeige(); startWaerme(p.bx, ERDE, true, 22); }
        continue;
      }
      p.el.setAttribute("cx", p.x.toFixed(1)); p.el.setAttribute("cy", p.y.toFixed(1));
    }
    for (var q = pulse.length - 1; q >= 0; q--) {
      var u = pulse[q]; u.t += dt;
      var r = 5.5 + 3 * Math.sin(Math.min(1, u.t / 0.7) * Math.PI);
      u.g.firstChild.setAttribute("r", r.toFixed(1));
      u.g.firstChild.setAttribute("class", u.t < 0.7 ? "heiss" : "");
      if (!u.ausgesendet && u.t > 0.45) {
        u.ausgesendet = true;
        startWaerme(u.mx, u.my, Math.random() < 0.5, 60);
      }
      if (u.t >= 0.7) { u.g.firstChild.setAttribute("r", "5.5"); u.g.firstChild.setAttribute("class", ""); pulse.splice(q, 1); }
    }
    requestAnimationFrame(schritt);
  }
  function starten() {
    sim = true; letzte = null;
    statisch.setAttribute("display", "none"); legStat.hidden = true; legSim.hidden = false;
    zaehler.hidden = false; steuer.hidden = false; thermo.hidden = false;
    bildtext.textContent = "Modell mit einzelnen Teilchen, nicht maßstäblich. Die Zahlen entstehen im Modell und sind kein Messwert. Quelle: eigene Darstellung.";
    zuruecksetzen();
    requestAnimationFrame(schritt);
  }
  pause.addEventListener("click", function () { pausiert = !pausiert; pause.textContent = pausiert ? "Weiter" : "Pause"; });
  setze(5);
  if (!ruhig() && window.requestAnimationFrame) starten();
})();
