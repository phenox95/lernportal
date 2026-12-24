/* Stadtklima Berlin: Wie warm wird eine Sommernacht?
   Karte: ESA WorldCover 10 m (2021), zu 400-Meter-Feldern zusammengefasst.
   Modell: Jedes Feld hat einen Grundwert, wie stark es sich nachts haelt.
   Waerme verteilt sich, deshalb wird ueber die Nachbarschaft gemittelt (Weichzeichner).
   Die Werte sind gerundete Erfahrungswerte aus Messungen in Staedten, keine Messreihe. */
(function () {
  function el(id) { return document.getElementById(id); }
  var C = el("sk-bild"); if (!C) return;
  var g = C.getContext("2d");
  var GRUND = { 1: -0.8, 2: 0.0, 3: 4.2, 4: 1.0, 5: -1.2 };     /* Kelvin ueber dem Umland */
  var NAME = { 1: "Wald und Bäume", 2: "Wiese, Acker, Park", 3: "bebaut und versiegelt", 4: "offener Boden", 5: "Wasser" };
  var FARBE = { 1: "#3C6B2F", 2: "#A8BC6E", 3: "#B4645A", 4: "#C8BFA0", 5: "#4878B4" };
  var B = 0, H = 0, feld = null, start = null, werkzeug = 0, budget = 20, rest = 20, zeigt = "temp";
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
    for (i = 0; i < a.length; i++) a[i] = GRUND[feld[i]] || 0;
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
      if (waerme[i] > 3) hoch++;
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
        var t = Math.max(0, Math.min(1, (waerme[v] + 1.5) / 6));
        var r = Math.round(60 + 170 * t), gr = Math.round(110 - 60 * t), b = Math.round(150 - 110 * t);
        g.fillStyle = "rgb(" + r + "," + gr + "," + b + ")";
      }
      g.fillRect(Math.floor(i * sx), Math.floor(j * sy), Math.ceil(sx), Math.ceil(sy));
    }
    if (zeigt === "temp") skala(W, HH);
    if (zeigt === "temp") {                                      /* Wasser bleibt sichtbar */
      for (j = 0; j < H; j++) for (i = 0; i < B; i++) if (feld[j * B + i] === 5) {
        g.fillStyle = "rgba(60,110,190,.55)"; g.fillRect(Math.floor(i * sx), Math.floor(j * sy), Math.ceil(sx), Math.ceil(sy));
      }
    }
  }
  function skala(W, HH) {                                        /* Farbleiste mit Zahlen, damit nicht nur die Farbe zaehlt */
    var x0 = W * .03, y0 = HH * .80, b = W * .32, h = HH * .045, i, t;
    for (i = 0; i < 60; i++) {
      t = i / 59;
      g.fillStyle = "rgb(" + Math.round(60 + 170 * t) + "," + Math.round(110 - 60 * t) + "," + Math.round(150 - 110 * t) + ")";
      g.fillRect(x0 + b * i / 60, y0, b / 60 + 1, h);
    }
    g.strokeStyle = "#2A2F28"; g.lineWidth = 1; g.strokeRect(x0, y0, b, h);
    g.fillStyle = "#1A1F18"; g.font = Math.round(Math.max(10, W / 64)) + "px Andika,Verdana,sans-serif";
    g.textAlign = "left"; g.fillText("kühler", x0, y0 - h * .35);
    g.textAlign = "right"; g.fillText("wärmer als das Umland", x0 + b, y0 - h * .35);
    g.textAlign = "center";
    for (i = 0; i <= 3; i++) {
      var grad = -1.5 + i * 2;                                    /* -1,5 / 0,5 / 2,5 / 4,5 Grad */
      g.fillText((grad + "").replace(".", ",") + " °C", x0 + b * (grad + 1.5) / 6, y0 + h + HH * .045);
    }
  }
  function text() {
    var w = stadt();
    var s = "<b>Sommernacht:</b> Die bebauten Viertel sind im Mittel " + komma(w[0], 2) + " Grad wärmer als das Umland.";
    s += "<br><b>Wärmste Stelle:</b> " + komma(w[2], 2) + " Grad über dem Umland.";
    s += "<br><b>Besonders warm</b> (mehr als 3 Grad über dem Umland): " + w[1] + " Felder. Ein Feld ist 400 mal 400 Meter groß.";
    var v = viertel();
    if (v) s += "<br><b>In deinem Viertel</b> (die geänderten Felder und 1 Kilometer drumherum): jetzt " + komma(v[0], 2) + " Grad, vorher " + komma(v[1], 2) + " Grad.";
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
