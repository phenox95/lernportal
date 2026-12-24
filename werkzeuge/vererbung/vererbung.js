/* Wuerfle eine Eizelle: 23 Chromosomen, Zufall bei der Verteilung und beim Austausch.
   Laengen: echte Werte des menschlichen Erbguts (GRCh38, Ensembl).
   Austausch (Crossing-over): je Chromosom mindestens einer, im Mittel etwa einer je
   100 Millionen Basen. Das ist eine gerundete Regel, keine Messung an einer Zelle. */
(function () {
  function el(id) { return document.getElementById(id); }
  var C = el("vb-bild"); if (!C) return;
  var g = C.getContext("2d");
  /* Name, Laenge in Millionen Basen (GRCh38) */
  var CH = [["1", 249.0], ["2", 242.2], ["3", 198.3], ["4", 190.2], ["5", 181.5], ["6", 170.8],
            ["7", 159.3], ["8", 145.1], ["9", 138.4], ["10", 133.8], ["11", 135.1], ["12", 133.3],
            ["13", 114.4], ["14", 107.0], ["15", 102.0], ["16", 90.3], ["17", 83.3], ["18", 80.4],
            ["19", 58.6], ["20", 64.4], ["21", 46.7], ["22", 50.8], ["X", 156.0]];
  var MUT = "#C14030", VAT = "#3358B0";
  var zelle = null, zahl = 0, letzte = null, vergleich = null;

  function wuerfeln() {
    var a = [], i, j, L, n, pos, start, teile, von;
    for (i = 0; i < CH.length; i++) {
      L = CH[i][1];
      von = Math.random() < .5 ? 0 : 1;                 /* Zufall: mütterlich oder väterlich zuerst */
      /* Zahl der Austausche: einer ist Pflicht, dazu im Mittel etwa einer je 110 Millionen Basen */
      n = 1; var rest = L / 110;
      while (rest > 0 && n < 4) { if (Math.random() < Math.min(rest, 1)) n++; rest -= 1; }
      pos = [];
      for (j = 0; j < n; j++) pos.push(Math.random() * L);
      pos.sort(function (x, y) { return x - y; });
      teile = []; start = 0;
      for (j = 0; j < pos.length; j++) { teile.push([start, pos[j], (von + j) % 2]); start = pos[j]; }
      teile.push([start, L, (von + pos.length) % 2]);
      a.push(teile);
    }
    return a;
  }
  function anteil(z, wer) {                              /* wie viel Prozent kommt von der Mutter */
    var g1 = 0, s = 0, i, j, t;
    for (i = 0; i < z.length; i++) for (j = 0; j < z[i].length; j++) {
      t = z[i][j]; s += t[1] - t[0]; if (t[2] === wer) g1 += t[1] - t[0];
    }
    return g1 / s;
  }
  function gleich(a, b) {                                /* Anteil, der in beiden Eizellen gleich ist */
    var s = 0, gl = 0, i, x, y, p, q, bis;
    for (i = 0; i < a.length; i++) {
      x = a[i]; y = b[i]; p = 0; q = 0;
      var kante = [];
      for (var j = 0; j < x.length; j++) kante.push(x[j][1]);
      for (var k = 0; k < y.length; k++) kante.push(y[k][1]);
      kante.sort(function (u, v) { return u - v; });
      var start = 0;
      for (var m = 0; m < kante.length; m++) {
        bis = kante[m]; if (bis <= start) continue;
        var mi = (start + bis) / 2;
        var wx = 0, wy = 0;
        for (var n1 = 0; n1 < x.length; n1++) if (mi >= x[n1][0] && mi < x[n1][1]) wx = x[n1][2];
        for (var n2 = 0; n2 < y.length; n2++) if (mi >= y[n2][0] && mi < y[n2][1]) wy = y[n2][2];
        s += bis - start; if (wx === wy) gl += bis - start;
        start = bis;
      }
    }
    return gl / s;
  }
  function male() {
    var W = C.width, H = C.height, i, j, t;
    g.fillStyle = "#F3F5E9"; g.fillRect(0, 0, W, H);
    if (!zelle) {
      g.fillStyle = "#4A5048"; g.font = Math.round(W / 30) + "px Andika,Verdana,sans-serif"; g.textAlign = "center";
      g.fillText("Drücke „Eizelle würfeln“.", W / 2, H / 2);
      return;
    }
    var reihen = vergleich ? 2 : 1, rh = H / reihen, bilder = vergleich ? [zelle, vergleich] : [zelle];
    for (var b = 0; b < bilder.length; b++) {
      var z = bilder[b], o = b * rh + rh * .10, hh = rh * .72;
      var sp = W / CH.length, bw = sp * .52, mx = CH[0][1];
      g.font = Math.round(Math.max(9, W / 70)) + "px Andika,Verdana,sans-serif"; g.textAlign = "center";
      for (i = 0; i < CH.length; i++) {
        var x = sp * (i + .5), hmax = hh * CH[i][1] / mx;
        for (j = 0; j < z[i].length; j++) {
          t = z[i][j];
          g.fillStyle = t[2] === 0 ? MUT : VAT;
          g.fillRect(x - bw / 2, o + hh - hmax + hh * 0 + (hmax * t[0] / CH[i][1]), bw, hmax * (t[1] - t[0]) / CH[i][1]);
        }
        g.strokeStyle = "#4A5048"; g.lineWidth = 1; g.strokeRect(x - bw / 2, o + hh - hmax, bw, hmax);
        g.fillStyle = "#0A0F0A"; g.fillText(CH[i][0], x, o + hh + rh * .16);
      }
      g.textAlign = "left"; g.font = Math.round(Math.max(10, W / 58)) + "px Andika,Verdana,sans-serif";
      g.fillText((b === 0 ? "Eizelle 1" : "Eizelle 2") + ": " + Math.round(anteil(z, 0) * 100) + " Prozent von der Mutter", 4, o - rh * .02);
    }
  }
  function text() {
    var s;
    if (!zelle) { el("vb-text").innerHTML = "Jede Eizelle bekommt von jedem Paar ein Chromosom. Welches, das entscheidet der Zufall."; return; }
    s = "<b>Eizelle " + zahl + ".</b> Allein durch die Verteilung der 23 Paare gibt es 2 hoch 23 = 8.388.608 verschiedene Eizellen. Mit dem Austausch von Stücken sind es praktisch unendlich viele.";
    if (vergleich) s += "<br><b>Vergleich:</b> Die beiden Eizellen stimmen in " + Math.round(gleich(zelle, vergleich) * 100) + " Prozent des Erbguts überein. Genau deshalb sind Geschwister ähnlich, aber nicht gleich.";
    el("vb-text").innerHTML = s;
  }
  el("vb-neu").addEventListener("click", function () { zelle = wuerfeln(); zahl++; vergleich = null; male(); text(); el("vb-zwei").disabled = false; });
  el("vb-zwei").addEventListener("click", function () { if (!zelle) return; vergleich = wuerfeln(); zahl++; male(); text(); });
  el("vb-leer").addEventListener("click", function () { zelle = null; vergleich = null; zahl = 0; el("vb-zwei").disabled = true; male(); text(); });
  function groesse() { var b = C.clientWidth; if (!b) return; var d = Math.min(2, window.devicePixelRatio || 1); C.width = Math.round(b * d); C.height = Math.round(C.width * .62); male(); }
  window.addEventListener("resize", groesse); groesse(); text();
})();
