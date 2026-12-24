/* Räumliche Küstenmodelle mit einstellbarem Wasserstand (werkzeuge/meeresspiegel).
   Bilder und Höhen je Bildpunkt kommen aus Blender: tools/kueste-modell/.
   Kueste(canvas, ordner) liefert zeige(name, wasserstand, deichhoehe, sofort) und lage(name, hoehe) in Prozent von oben. */
(function () {
  var W = 28 * Math.PI / 180, COS = Math.cos(W), SIN = Math.sin(W), M = 0.086;
  var RAND = { delta: [-1.12, 2.75], steil: [-1.12, 4.25], polder: [-1.12, 2.65], atoll: [-1.80, 1.95] };
  /* Unterkante des Blocks: Darunter ist das Bild leer und wird abgeschnitten. */
  var UNTEN = { delta: -1.02, steil: -1.02, polder: -1.02, atoll: -1.66 };
  var STREIFEN = 0.24, KRONE = 315 / 900;
  function bild(url, fertig, fehler) { var b = new Image(); b.onload = function () { fertig(b); }; b.onerror = fehler; b.src = url; }
  function punkte(b, unten) {
    var c = document.createElement('canvas'); c.width = b.width; c.height = b.height; var x = c.getContext('2d');
    if (unten) { var g = x.createLinearGradient(0, 0, 0, c.height); g.addColorStop(0, '#a9cbe0'); g.addColorStop(0.75, '#e6f0f2'); g.addColorStop(1, '#e6f0f2'); x.fillStyle = g; x.fillRect(0, 0, c.width, c.height); }
    x.drawImage(b, 0, 0); return x;
  }
  window.Kueste = function (cv, ordner, beiFehler) {
    var speicher = {}, ziel = null, stand = 0, gezeigt = '', lauf = 0;
    var ruhig = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    function holen(datei, fertig) {
      var s = speicher[datei]; if (s && s.b) return fertig(s);
      if (s) { s.warten.push(fertig); return; }
      s = speicher[datei] = { warten: [fertig] }; var n = 2;
      function da() { if (--n) return; s.b = s.roh; s.warten.forEach(function (f) { f(s); }); s.warten = []; }
      function weg() { delete speicher[datei]; if (beiFehler) beiFehler(); }
      bild(ordner + datei + '.webp', function (b) { s.roh = b; da(); }, weg);
      bild(ordner + datei + '-h.webp', function (b) { s.h = b; da(); }, weg);
    }
    function vorbereiten(name, dk, fertig) {
      var id = name === 'polder' ? 'polder/' + dk : name, a = speicher['/' + id]; if (a) return fertig(a);
      holen(name, function (g) {
        function bauen(d) {
          var f = punkte(g.b, true), h = punkte(g.h), w = g.b.width, hh = g.b.height, x0 = Math.round(STREIFEN * w);
          if (d) {
            var e = document.createElement('canvas'); e.width = d.b.width; e.height = hh; var ex = e.getContext('2d');
            var gr = ex.createLinearGradient(0, 0, 0, hh); gr.addColorStop(0, '#a9cbe0'); gr.addColorStop(0.75, '#e6f0f2'); gr.addColorStop(1, '#e6f0f2'); ex.fillStyle = gr; ex.fillRect(0, 0, e.width, hh);
            ex.drawImage(d.b, 0, 0); f.drawImage(e, x0, 0); h.drawImage(d.h, x0, 0);
          }
          var hd = h.getImageData(0, 0, w, hh).data, n = w * hh, H = new Float32Array(n);
          for (var i = 0; i < n; i++) { var r = hd[4 * i], q = hd[4 * i + 1]; H[i] = r > 0 && r < 255 ? r / 15 - 1 : q / 4 - 22; if (q === 255) H[i] = 99; }
          a = { w: w, h: hh, F: f.getImageData(0, 0, w, hh), H: H }; a.aus = f.createImageData(w, hh);
          /* Nur die letzte Deichhöhe behalten, sonst wächst der Speicher */
          for (var k in speicher) if (k.indexOf('/polder/') === 0) delete speicher[k];
          speicher['/' + id] = a; fertig(a);
        }
        if (name === 'polder') holen('deich-' + dk, bauen); else bauen(null);
      });
    }
    function malen(a, name, L, dk) {
      var w = a.w, hh = a.h, F = a.F.data, O = a.aus.data, H = a.H, v0 = RAND[name][0], v1 = RAND[name][1];
      var trocken = name === 'polder' && L <= dk ? Math.round(KRONE * w) : w;
      if (O.set) O.set(F);
      for (var y = 0; y < hh; y++) {
        var v = v1 - (y + 0.5) / hh * (v1 - v0), z0 = v / COS / M, oben = z0 > L, tiefe = (v - L * M * COS) / SIN, kante = !oben && L - z0 < 0.22;
        for (var x = 0, i = y * w; x < trocken; x++, i++) {
          var t = L - H[i]; if (t <= 0.02) continue;
          var p = 4 * i, d, s = 0, licht = 0;
          if (oben) {
            d = t / SIN; s = 0.42 * Math.min(1, t / 0.35);
            var xe = x / w * 9; licht = (Math.sin(xe * 7 + tiefe * 23 + 2 * Math.sin(xe * 2.3 + tiefe * 5)) + Math.sin(tiefe * 41 - xe * 5 + 1.7 * Math.sin(xe * 3.1))) * 3.5;
            if (t < 0.3) { licht += 70 * (0.3 - t) / 0.3; s = Math.max(s, 0.3); }
          } else { d = (z0 - H[i]) / SIN - 0.6; if (d <= 0) continue; if (kante) licht = 60; }
          var k = s + (1 - s) * (1 - Math.exp(-0.13 * d)), g = 1 - Math.exp(-0.06 * d);
          O[p] = F[p] * (1 - k) + (74 - 50 * g) * k + licht;
          O[p + 1] = F[p + 1] * (1 - k) + (158 - 62 * g) * k + licht;
          O[p + 2] = F[p + 2] * (1 - k) + (186 - 44 * g) * k + licht;
        }
      }
      if (cv.width !== w || cv.height !== hh) { cv.width = w; cv.height = hh; }
      cv.style.height = (RAND[name][1] - RAND[name][0]) / (RAND[name][1] - UNTEN[name]) * 100 + '%';
      cv.getContext('2d').putImageData(a.aus, 0, 0);
    }
    function schritt() {
      lauf = 0; var z = ziel, wunsch = z.name + z.dk;
      vorbereiten(z.name, z.dk, function (a) {
        if (z !== ziel) return;
        var weit = z.L - stand;
        if (z.sofort || ruhig || gezeigt !== wunsch || Math.abs(weit) < 0.03) stand = z.L; else stand += weit * 0.22 + (weit > 0 ? 0.02 : -0.02);
        gezeigt = wunsch; malen(a, z.name, stand, z.dk);
        if (stand !== z.L) an();
      });
    }
    function an() { if (!lauf) lauf = requestAnimationFrame(schritt); }
    return {
      zeige: function (name, L, dk, sofort) { ziel = { name: name, L: L, dk: name === 'polder' ? Math.round(dk) : 0, sofort: sofort }; an(); },
      lage: function (name, h) { var r = RAND[name]; return (r[1] - h * M * COS) / (r[1] - UNTEN[name]) * 100; },
      form: function (name) { var r = RAND[name]; return (r[1] - UNTEN[name]) / 9 * 100; }
    };
  };
})();
