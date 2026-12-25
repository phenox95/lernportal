/* Enzym-Werkstatt: Wie schnell arbeitet ein Enzym bei Temperatur und pH?
   Einfaches Modell:
     Tempo = Grundtempo * f(Temperatur) * f(pH) * Anteil heiler Enzyme
     f(Temperatur) steigt mit der Waerme (RGT-Regel), f(pH) ist eine Glocke um den besten Wert.
     Ueber der Grenztemperatur gehen Enzyme kaputt und kommen nicht zurueck (Denaturierung).
   Die Zahlen sind gerundete Werte aus Schulbuechern, keine Messwerte. */
(function () {
  function el(id) { return document.getElementById(id); }
  var C = el("ez-bild"); if (!C) return;
  var g = C.getContext("2d");
  var ENZ = {
    amylase: { name: "Amylase", ort: "im Speichel, also im Mund", popt: 7.0, pbr: 1.6, grenz: 50, tempo: 1.0, stoff: "Stärke", teil: "Malzzucker" },
    pepsin: { name: "Pepsin", ort: "im Magen", popt: 2.0, pbr: 1.2, grenz: 52, tempo: 1.0, stoff: "Eiweiß", teil: "kurze Eiweißstücke" },
    protease: { name: "Protease", ort: "im Waschmittel", popt: 9.5, pbr: 2.0, grenz: 72, tempo: .85, stoff: "Eiweißfleck", teil: "lösliche Stücke" }
  };
  var art = "amylase", T = 37, pH = 7, heil = 1, rest = 100, zeit = 0, uhr = null, lauf = false;
  var VERLAUF = [];

  function fT(t) { return Math.pow(2, (t - 37) / 10); }              /* RGT-Regel: je 10 Grad doppelt so schnell */
  function fP(p) { var e = ENZ[art]; var d = (p - e.popt) / e.pbr; return Math.exp(-d * d); }
  function kaputt(t) { var e = ENZ[art]; return t <= e.grenz ? 0 : Math.min(1, (t - e.grenz) / 9) * 1.6; }
  function fH(t) { var g0 = ENZ[art].grenz; return t <= g0 ? 1 : Math.max(0, 1 - (t - g0) / 8); }   /* bei Hitze passt die Form nicht mehr */
  function tempoBei(t) { return 15 * ENZ[art].tempo * fT(t) * fP(pH) * fH(t); }
  function tempo() { return tempoBei(T) * heil; }

  function schritt(dt) {                                   /* dt in Minuten */
    var k = kaputt(T); if (k > 0) heil = Math.max(0, heil - k * dt * .5);
    rest = Math.max(0, rest - tempo() * dt * rest / 100);
    zeit += dt; VERLAUF.push([zeit, rest]);
    if (rest < .5 || zeit > 20) halt();
  }
  function halt() { lauf = false; if (uhr) { cancelAnimationFrame(uhr); uhr = null; } el("ez-start").textContent = "Start"; }

  function kurve() {                                       /* Tempo über der Temperatur, bei diesem pH */
    var P = [], t;
    for (t = 0; t <= 80; t += 1) {
      P.push([t, tempoBei(t)]);
    }
    return P;
  }
  function male() {
    var W = C.width, H = C.height, i, p, x, y;
    g.clearRect(0, 0, W, H); g.fillStyle = "#F3F5E9"; g.fillRect(0, 0, W, H);
    var l = W * .12, r = W * .97, o = H * .07, u = H * .55;                 /* oben: Kurve */
    var P = kurve(), mx = 0;
    for (i = 0; i < P.length; i++) mx = Math.max(mx, P[i][1]);
    mx = Math.max(mx, 8);
    g.strokeStyle = "#6B7268"; g.lineWidth = Math.max(1, W / 700);
    g.beginPath(); g.moveTo(l, o); g.lineTo(l, u); g.lineTo(r, u); g.stroke();
    g.font = Math.round(W / 46) + "px Andika,Verdana,sans-serif"; g.fillStyle = "#0A0F0A"; g.textAlign = "center";
    for (i = 0; i <= 80; i += 20) { x = l + (r - l) * i / 80; g.fillText(i + "", x, u + H * .055); }
    g.fillText("Temperatur in Grad Celsius", (l + r) / 2, u + H * .105);
    g.save(); g.translate(l - W * .055, (o + u) / 2); g.rotate(-Math.PI / 2); g.fillText("Tempo", 0, 0); g.restore();
    g.strokeStyle = "#A3240F"; g.lineWidth = Math.max(2, W / 380); g.beginPath();
    for (i = 0; i < P.length; i++) {
      x = l + (r - l) * P[i][0] / 80; y = u - (u - o) * P[i][1] / mx;
      if (i) g.lineTo(x, y); else g.moveTo(x, y);
    }
    g.stroke();
    x = l + (r - l) * T / 80; y = u - (u - o) * Math.min(mx, tempoBei(T)) / mx;
    g.setLineDash([4, 4]); g.strokeStyle = "#1F4A8C"; g.lineWidth = Math.max(1, W / 700);
    g.beginPath(); g.moveTo(x, u); g.lineTo(x, o); g.stroke(); g.setLineDash([]);
    g.fillStyle = "#1F4A8C"; g.beginPath(); g.arc(x, y, Math.max(3, W / 170), 0, 6.3); g.fill();
    /* unten: wie viel Stoff ist noch da */
    var b0 = H * .735, bh = H * .125;
    g.fillStyle = "#0A0F0A"; g.textAlign = "left"; g.fillText(ENZ[art].stoff + " im Glas", l, b0 - H * .035);
    g.fillStyle = "#D8DCCB"; g.fillRect(l, b0, r - l, bh);
    g.fillStyle = "#3C6B2F"; g.fillRect(l, b0, (r - l) * rest / 100, bh);
    g.strokeStyle = "#6B7268"; g.lineWidth = 1; g.strokeRect(l, b0, r - l, bh);
    g.fillStyle = "#0A0F0A"; g.fillText(Math.round(rest) + " Prozent übrig", l, b0 + bh + H * .055);
    g.textAlign = "right"; g.fillText("heile Enzyme: " + Math.round(heil * 100) + " Prozent", r, b0 + bh + H * .055);
  }
  function text() {
    var e = ENZ[art], s = "";
    s = "<b>" + e.name + "</b> arbeitet " + e.ort + ". Bester pH-Wert: " + (e.popt + "").replace(".", ",") + ".";
    s += "<br><b>Noch da:</b> " + Math.round(rest) + " Prozent " + e.stoff + ".";
    s += "<br><b>Tempo jetzt:</b> " + (tempo() < .2 ? "fast null" : (Math.round(tempo() * 10) / 10 + "").replace(".", ",") + " Teile je Minute");
    if (heil < .99) s += "<br><b>Kaputt:</b> " + Math.round((1 - heil) * 100) + " Prozent der Enzyme haben ihre Form verloren. Sie arbeiten nicht mehr, auch wenn es wieder kühler wird.";
    if (T > e.grenz) s += "<br>Über " + e.grenz + " Grad geht die Form des Enzyms kaputt.";
    else if (fP(pH) < .3) s += "<br>Bei diesem pH-Wert passt der Stoff kaum noch in das aktive Zentrum.";
    el("ez-text").innerHTML = s;
  }
  function neu() { halt(); heil = 1; rest = 100; zeit = 0; VERLAUF = []; male(); text(); }

  var vorher = 0;
  function schleife(ts) {
    uhr = null; var dt = Math.min(.12, (ts - vorher) / 1000 || 0) * 2.2; vorher = ts;
    schritt(dt); male(); text();
    if (lauf) uhr = requestAnimationFrame(schleife);
  }
  el("ez-start").addEventListener("click", function () {
    if (lauf) { halt(); return; }
    if (rest < .5) neu();
    lauf = true; this.textContent = "Anhalten"; vorher = performance.now(); uhr = requestAnimationFrame(schleife);
  });
  el("ez-neu").addEventListener("click", neu);
  el("ez-t").addEventListener("input", function () { T = +this.value; el("ez-tz").textContent = T + " °C"; male(); text(); });
  el("ez-p").addEventListener("input", function () { pH = +this.value / 10; el("ez-pz").textContent = (pH + "").replace(".", ","); male(); text(); });
  var kn = document.querySelectorAll("[data-enzym]"), i;
  for (i = 0; i < kn.length; i++) (function (b) {
    b.addEventListener("click", function () {
      art = b.getAttribute("data-enzym"); var j;
      for (j = 0; j < kn.length; j++) kn[j].setAttribute("aria-pressed", kn[j] === b ? "true" : "false");
      neu();
    });
  })(kn[i]);
  function groesse() { var b = C.clientWidth; if (!b) return; var d = Math.min(2, window.devicePixelRatio || 1); C.width = Math.round(b * d); C.height = Math.round(C.width * .72); male(); }
  window.addEventListener("resize", groesse); groesse(); text();
})();
