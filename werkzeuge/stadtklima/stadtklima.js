/* Stadtklima Berlin: Wie warm wird ein Sommertag und eine Sommernacht?
   Karte: ESA WorldCover 10 m (2021), zu 400-Meter-Feldern zusammengefasst.
   Modell: Jedes Feld hat einen Grundwert fuer 4 Uhr nachts und einen fuer 14 Uhr.
   Waerme verteilt sich, deshalb wird ueber die Nachbarschaft gemittelt (Weichzeichner).
   Die Werte sind gerundet nach der Klimaanalyse 2022 im Umweltatlas Berlin (Karte 04.10.2):
   nachts Wiesen am kaeltesten, Wald milder, dichte Stadt warm, ueber grossen Seen am waermsten,
   am Tag Wiese und Asphalt heiss, Wald und vor allem Wasser kuehler. */
(function () {
  function el(id) { return document.getElementById(id); }
  var C = el("sk-bild"); if (!C) return;
  var g = C.getContext("2d");
  var GRUND = {                                                  /* Kelvin ueber einer Wiese im Umland */
    nacht: { 1: 2.0, 2: 0.0, 3: 4.5, 4: 1.0, 5: 5.5 },
    tag: { 1: -3.0, 2: 0.0, 3: 0.5, 4: 0.5, 5: -4.0 }
  };
  var SKALA = { nacht: [0, 5], tag: [-4, 1] };                   /* Grad an den Enden der Farbleiste */
  var zeit = "nacht";
  var NAME = { 1: "Wald und Bäume", 2: "Wiese, Acker, Park", 3: "bebaut und versiegelt", 4: "offener Boden", 5: "Wasser" };
  var FARBE = { 1: "#3C6B2F", 2: "#A8BC6E", 3: "#B4645A", 4: "#C8BFA0", 5: "#4878B4" };
  var RAND = [13.088, 52.338, 13.761, 52.676], B = 0, H = 0, feld = null, start = null, werkzeug = 0, budget = 20, rest = 20, zeigt = "temp";
  var anfang = null, geaendert = null;   /* Vergleich mit dem Anfang */

  function blur(a, r) {                                          /* zweimal Kastenfilter, getrennt nach x und y */
    var i, j, k, s, n, t = new Float32Array(a.length), u = new Float32Array(a.length);
    for (j = 0; j < H; j++) for (i = 0; i < B; i++) {
      s = 0; n = 0;
      for (k = -r; k <= r; k++) { var x = i + k; if (x >= 0 && x < B) { s += a[j * B + x]; n++; } }
      t[j * B + i] = s / n;
    }
    for (j = 0; j < H; j++) for (i = 0; i < B; i++) {
      s = 0; n = 0;
      for (k = -r; k <= r; k++) { var y = j + k; if (y >= 0 && y < H) { s += t[y * B + i]; n++; } }
      u[j * B + i] = s / n;
    }
    return u;
  }
  var waerme = null;
  function rechne() {
    var a = new Float32Array(B * H), i;
    for (i = 0; i < a.length; i++) a[i] = GRUND[zeit][feld[i]] || 0;
    waerme = blur(blur(a, 3), 2);
  }
  function viertel() {                                     /* Mittel dort, wo etwas geaendert wurde, plus 1 Kilometer drumherum */
    var i, j, k, u, w, nah = new Uint8Array(B * H), s = 0, s0 = 0, n = 0;
    for (j = 0; j < H; j++) for (i = 0; i < B; i++) if (geaendert[j * B + i]) {
      for (w = -3; w <= 3; w++) for (u = -3; u <= 3; u++) {
        var x = i + u, y = j + w;
        if (x >= 0 && y >= 0 && x < B && y < H) nah[y * B + x] = 1;
      }
    }
    for (k = 0; k < nah.length; k++) if (nah[k]) { s += waerme[k]; s0 += anfang[k]; n++; }
    return n ? [s / n, s0 / n, n] : null;
  }
  function stadt() {                                             /* Mittel ueber die bebauten Felder */
    var s = 0, n = 0, i, hoch = 0, max = -99;
    for (i = 0; i < feld.length; i++) {
      if (start[i] === 3) { s += waerme[i]; n++; }
      if (waerme[i] > 3.5) hoch++;
      if (waerme[i] > max) max = waerme[i];
    }
    return [n ? s / n : 0, hoch, max];
  }
  function komma(x, n) { return x.toFixed(n).replace(".", ","); }
  function male() {
    var W = C.width, HH = C.height, sx = W / B, sy = HH / H, i, j, v;
    g.fillStyle = "#F3F5E9"; g.fillRect(0, 0, W, HH);
    for (j = 0; j < H; j++) for (i = 0; i < B; i++) {
      v = j * B + i;
      if (zeigt === "land") g.fillStyle = FARBE[feld[v]];
      else {
        g.fillStyle = ton((waerme[v] - SKALA[zeit][0]) / (SKALA[zeit][1] - SKALA[zeit][0]));
      }
      g.fillRect(Math.floor(i * sx), Math.floor(j * sy), Math.ceil(sx), Math.ceil(sy));
    }
    if (zeigt === "temp") skala(W, HH);
    orte(W, HH);
  }
  function ton(t) {                                              /* von Blau ueber Hell nach Rot */
    t = Math.max(0, Math.min(1, t));
    var A = t < .5 ? [58, 104, 160] : [240, 226, 190], E = t < .5 ? [240, 226, 190] : [190, 48, 32], f = t < .5 ? t * 2 : t * 2 - 1;
    return "rgb(" + Math.round(A[0] + (E[0] - A[0]) * f) + "," + Math.round(A[1] + (E[1] - A[1]) * f) + "," + Math.round(A[2] + (E[2] - A[2]) * f) + ")";
  }
  var ORTE = [["Mitte", 13.405, 52.520], ["Grunewald", 13.235, 52.478], ["Tempelhofer Feld", 13.402, 52.474], ["Müggelsee", 13.650, 52.438], ["Spandau", 13.200, 52.536]];
  function orte(W, HH) {                                         /* Namen zur Orientierung */
    var i, x, y, w;
    g.font = Math.round(Math.max(11, W / 62)) + "px Andika,Verdana,sans-serif"; g.textAlign = "left"; g.textBaseline = "middle";
    for (i = 0; i < ORTE.length; i++) {
      x = (ORTE[i][1] - RAND[0]) / (RAND[2] - RAND[0]) * W; y = (RAND[3] - ORTE[i][2]) / (RAND[3] - RAND[1]) * HH;
      w = g.measureText(ORTE[i][0]).width;
      g.fillStyle = "rgba(255,255,255,.8)"; g.fillRect(x + W * .008, y - W * .013, w + W * .012, W * .026);
      g.fillStyle = "#1A1F18"; g.beginPath(); g.arc(x, y, Math.max(2.5, W / 260), 0, 6.3); g.fill();
      g.fillText(ORTE[i][0], x + W * .014, y);
    }
    g.textBaseline = "alphabetic";
  }
  function skala(W, HH) {                                        /* Farbleiste mit Zahlen, damit nicht nur die Farbe zaehlt */
    var x0 = W * .03, y0 = HH * .80, b = W * .32, h = HH * .045, i, t;
    g.fillStyle = "rgba(255,255,255,.88)"; g.fillRect(x0 - W * .02, y0 - HH * .085, b + W * .05, h + HH * .15);
    for (i = 0; i < 60; i++) {
      t = i / 59; g.fillStyle = ton(t);
      g.fillRect(x0 + b * i / 60, y0, b / 60 + 1, h);
    }
    g.strokeStyle = "#2A2F28"; g.lineWidth = 1; g.strokeRect(x0, y0, b, h);
    g.fillStyle = "#1A1F18"; g.font = Math.round(Math.max(10, W / 64)) + "px Andika,Verdana,sans-serif";
    g.textAlign = "left"; g.fillText("kühler", x0, y0 - h * .35);
    g.textAlign = "right"; g.fillText("wärmer", x0 + b, y0 - h * .35);
    g.textAlign = "center";
    for (i = 0; i <= 5; i++) {
      var grad = SKALA[zeit][0] + i;
      g.fillText((grad > 0 ? "+" : grad < 0 ? "−" : "") + Math.abs(grad) + (i === 5 ? " °" : ""), x0 + b * i / 5, y0 + h + HH * .045);
    }
  }
  function text() {
    var w = stadt();
    function plus(x) { var r = Math.round(x * 10) / 10; return (r > 0 ? "+" : r < 0 ? "−" : "") + komma(Math.abs(r), 1); }
    function gegen(x) { return komma(Math.abs(x), 1) + " Grad " + (x < 0 ? "kühler" : "wärmer") + " als eine Wiese im Umland"; }
    var s = "<b>" + (zeit === "nacht" ? "Nachts um 4 Uhr" : "Am Tag um 14 Uhr") + ":</b> Die bebauten Viertel sind im Mittel " + gegen(w[0]) + ".";
    if (zeit === "nacht") s += "<br><b>Besonders warm</b> (mehr als 3,5 Grad wärmer als die Wiese): " + w[1] + " Felder. Ein Feld ist 400 mal 400 Meter groß.";
    var v = viertel();
    if (v) s += "<br><b>In deinem Viertel</b> (die geänderten Felder und 1 Kilometer drumherum): jetzt " + plus(v[0]) + " Grad, vorher " + plus(v[1]) + " Grad.";
    s += "<br><b>Übrig:</b> " + rest + " von " + budget + " Pinselstrichen. Ein Strich ändert 3 mal 3 Felder.";
    el("sk-text").innerHTML = s;
  }
  function setze(ev) {
    if (!werkzeug || rest <= 0) return;
    var b = C.getBoundingClientRect();
    var i = Math.floor((ev.clientX - b.left) / b.width * B), j = Math.floor((ev.clientY - b.top) / b.height * H);
    if (i < 0 || j < 0 || i >= B || j >= H) return;
    var u, w, x, y, etwas = false;
    for (w = -1; w <= 1; w++) for (u = -1; u <= 1; u++) {    /* ein Pinselstrich sind 3 mal 3 Felder, also 1,2 mal 1,2 Kilometer */
      x = i + u; y = j + w;
      if (x < 0 || y < 0 || x >= B || y >= H) continue;
      if (feld[y * B + x] !== werkzeug) { feld[y * B + x] = werkzeug; etwas = true; }
      geaendert[y * B + x] = 1;
    }
    if (!etwas) return;
    rest--; rechne(); male(); text();
  }
  C.addEventListener("click", setze);
  var kn = document.querySelectorAll("[data-pinsel]"), i;
  for (i = 0; i < kn.length; i++) (function (b) {
    b.addEventListener("click", function () {
      werkzeug = +b.getAttribute("data-pinsel");
      for (var j = 0; j < kn.length; j++) kn[j].setAttribute("aria-pressed", kn[j] === b ? "true" : "false");
    });
  })(kn[i]);
  var za = document.querySelectorAll("[data-zeigt]");
  for (i = 0; i < za.length; i++) (function (b) {
    b.addEventListener("click", function () {
      zeigt = b.getAttribute("data-zeigt");
      for (var j = 0; j < za.length; j++) za[j].setAttribute("aria-pressed", za[j] === b ? "true" : "false");
      male();
    });
  })(za[i]);
  var zt = document.querySelectorAll("[data-zeit]");
  for (i = 0; i < zt.length; i++) (function (b) {
    b.addEventListener("click", function () {
      zeit = b.getAttribute("data-zeit");
      for (var j = 0; j < zt.length; j++) zt[j].setAttribute("aria-pressed", zt[j] === b ? "true" : "false");
      var jetzt = feld; feld = start; rechne(); anfang = waerme; feld = jetzt; rechne(); male(); text();
    });
  })(zt[i]);
  el("sk-neu").addEventListener("click", function () { feld = start.slice(); geaendert = new Uint8Array(B * H); rest = budget; rechne(); male(); text(); });

  function groesse() { var b = C.clientWidth; if (!b || !feld) return; var d = Math.min(2, window.devicePixelRatio || 1); C.width = Math.round(b * d); C.height = Math.round(C.width * H / B); male(); }
  window.addEventListener("resize", groesse);
  var q = new XMLHttpRequest();
  q.open("GET", "../../daten/stadtklima-berlin.json", true);
  q.onload = function () {
    var d = JSON.parse(q.responseText), i;
    B = d.b; H = d.h; start = new Uint8Array(B * H);
    for (i = 0; i < start.length; i++) start[i] = +d.d.charAt(i);
    feld = start.slice(); geaendert = new Uint8Array(B * H); rechne(); anfang = waerme; rechne(); groesse(); male(); text();
  };
  q.send();
})();
