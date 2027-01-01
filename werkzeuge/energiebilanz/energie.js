/* Energiebilanz der Erde: rechnet Jahr für Jahr und zeigt Licht und Wärme als Teilchen vor der Landschaft aus Blender (kueste.js).
   Rechnung: Überschuss N = F - lambda * T. Er erwärmt Land und oberes Meer (8,2 W a/m²K) und langsam das tiefe Meer (109 W a/m²K, Austausch 0,67 W/m²K).
   F aus CO2: 5,67 * ln(CO2 / 280), das sind 3,93 W/m² je Verdopplung. lambda = 1,31 mit Verstärkung (3 Grad je Verdopplung), 3,2 ohne. */
(function () {
  var D = window.ENERGIEDATEN, cv = document.getElementById('en-licht'); if (!cv || !D) return;
  function $(i) { return document.getElementById(i); }
  function komma(x, n) { var s = x.toFixed(n === undefined ? 1 : n).replace('.', ',').replace('-', '−'); return /^−0(,0*)?$/.test(s) ? s.slice(1) : s; }
  function plus(x, n) { return (x > 0.049 ? '+' : '') + komma(x, n); }
  var SIG = 5.670374e-8, BASIS = 13.7, C1 = 8.2, C2 = 109, G = 0.67, B = 900, H = 620;
  var land = window.Kueste($('en-land'), '../../assets/garden/bilder/kueste/');
  var modus = 'probe', pfad = 'weiter', zeit = 0, laeuft = false, vermutung = null, E = null, ruhig = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---- Rechnung ---- */
  function eingabe() { return { co2: +$('en-co2').value, a: +$('en-a').value / 100, s: +$('en-s').value, v: $('en-v').checked }; }
  function co2im(j) { if (j <= 2025) return D.co2[j - 1750]; var d = j - 2025, h = D.co2[275]; return pfad === 'weiter' ? h + 2.6 * d : pfad === 'gleich' ? h : h - 1 * d; }
  function rechne() {
    var x = eingabe(), lam = x.v ? 1.31 : 3.2, t = 0, d = 0, n, i, k, f, r = { t: [], n: [], c: [], j0: modus === 'probe' ? 0 : 1850, j1: modus === 'probe' ? 200 : 2100, a: modus === 'probe' ? x.a : 0.3, s: modus === 'probe' ? x.s : 1361 };
    function kraft(c) { return 5.67 * Math.log(c / (modus === 'probe' ? 280 : D.co2[0])) + r.s * (1 - r.a) / 4 - 1361 * 0.7 / 4; }
    for (i = modus === 'probe' ? 0 : 1750; i <= r.j1; i++) {
      var c = modus === 'probe' ? x.co2 : co2im(i); f = kraft(c);
      if (i >= r.j0) { r.t.push(t); r.n.push(f - lam * t); r.c.push(c); }
      for (k = 0; k < 10; k++) { n = f - lam * t; var aus = G * (t - d); t += (n - aus) / C1 / 10; d += aus / C2 / 10; }
    }
    if (modus === 'echt') { var m = 0; for (i = 0; i <= 50; i++) m += r.t[i] / 51; r.null = m; } else r.null = 0;
    E = r;
  }
  function jetzt() {
    var i = Math.min(E.t.length - 1, Math.floor(zeit)), f = zeit - i, j = Math.min(E.t.length - 1, i + 1), t = E.t[i] + (E.t[j] - E.t[i]) * f, n = E.n[i] + (E.n[j] - E.n[i]) * f;
    var ein = E.s / 4, weg = ein * E.a, raus = ein - weg - n, boden = SIG * Math.pow(BASIS + 273.15 + t, 4);
    return { t: t, n: n, c: E.c[i], ein: ein, weg: weg, raus: raus, boden: boden, gegen: boden - raus };
  }

  /* ---- Landschaft mit Licht und Wärme ---- */
  var x = cv.getContext('2d'), uhr = 0, teil = [];
  function zufall(i) { var s = Math.sin(i * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); }
  function weglinie(p) { var l = [0], i; for (i = 1; i < p.length; i++) l.push(l[i - 1] + Math.sqrt(Math.pow(p[i][0] - p[i - 1][0], 2) + Math.pow(p[i][1] - p[i - 1][1], 2))); return { p: p, l: l, g: l[l.length - 1] }; }
  function punkt(w, s) { for (var i = 1; i < w.l.length - 1 && w.l[i] < s; i++); var a = w.p[i - 1], b = w.p[i], q = (s - w.l[i - 1]) / (w.l[i] - w.l[i - 1]), dx = b[0] - a[0], dy = b[1] - a[1], g = Math.sqrt(dx * dx + dy * dy); return [a[0] + dx * q, a[1] + dy * q, dx / g, dy / g]; }
  var WEG = {
    ein: weglinie([[70, -10], [205, 490]]), weg: weglinie([[232, 490], [345, -10]]), boden: weglinie([[455, 470], [455, 212]]),
    raus: weglinie([[455, 205], [455, -10]]),
    gegen: weglinie([[492, 214], [520, 190], [556, 184], [588, 200], [600, 234], [600, 470]])
  };
  function strom(w, watt, farbe, tempo, schein, nr) {
    var br = watt * 0.2, n = Math.round(w.g * watt / 2200), i, wellig = tempo < 0;
    tempo = Math.abs(tempo);
    x.lineCap = 'round'; x.lineJoin = 'round'; x.beginPath(); w.p.forEach(function (p, k) { x[k ? 'lineTo' : 'moveTo'](p[0], p[1]); }); x.lineWidth = br + 12; x.strokeStyle = schein; x.stroke();
    for (i = 0; i < n; i++) {
      var s = (((i + 0.6 * zufall(i + nr * 91)) / n * w.g) + uhr * tempo) % w.g, q = punkt(w, s), v = (zufall(i * 3 + nr * 57) - 0.5) * br + (wellig ? 3 * Math.sin(s * 0.09 + i) : 0), px = q[0] - q[3] * v, py = q[1] + q[2] * v;
      if (wellig) { x.beginPath(); x.arc(px, py, 4.6, 0, 7); x.fillStyle = farbe; x.fill(); }
      else { x.beginPath(); x.moveTo(px - q[2] * 9, py - q[3] * 9); x.lineTo(px + q[2] * 9, py + q[3] * 9); x.lineWidth = 4.5; x.strokeStyle = farbe; x.stroke(); }
    }
    /* Spitze */
    var e = punkt(w, w.g - (w.p[w.p.length - 1][1] < 0 ? 34 : 2)), b = br / 2 + 13; x.beginPath(); x.moveTo(e[0] + e[2] * 22, e[1] + e[3] * 22); x.lineTo(e[0] - e[3] * b, e[1] + e[2] * b); x.lineTo(e[0] + e[3] * b, e[1] - e[2] * b); x.closePath(); x.fillStyle = farbe; x.strokeStyle = 'rgba(20,35,27,.55)'; x.lineWidth = 1.5; x.fill(); x.stroke();
  }
  function schrift(gr, fett) { var k = gross(); x.font = (fett ? '700 ' : '') + Math.round(gr * k) + 'px Andika, Verdana, sans-serif'; return Math.round(gr * k); }
  function gross() { var b = cv.clientWidth || 700; return Math.max(1, Math.min(1.75, 700 / b)); }
  function text(t, px, py, gr, wo, farbe) { schrift(gr, true); x.textAlign = wo || 'left'; x.lineWidth = 5; x.lineJoin = 'round'; x.strokeStyle = 'rgba(12,24,20,.85)'; x.strokeText(t, px, py); x.fillStyle = farbe || '#fff'; x.fillText(t, px, py); }
  function nummer(nr, px, py) { var r = 15 * gross(); x.beginPath(); x.arc(px, py, r, 0, 7); x.fillStyle = '#fff'; x.fill(); x.lineWidth = 2; x.strokeStyle = '#1A2B24'; x.stroke(); x.fillStyle = '#1A2B24'; var g = schrift(19, true); x.textAlign = 'center'; x.fillText(nr, px, py + g * 0.36); }
  function male() {
    var d = Math.min(2, window.devicePixelRatio || 1), b = Math.round((cv.clientWidth || 700) * d), h = Math.round(b * H / B); if (cv.width !== b) { cv.width = b; cv.height = h; }
    x.setTransform(b / B, 0, 0, b / B, 0, 0); x.clearRect(0, 0, B, H);
    var w = jetzt(), dunst = Math.max(0.06, Math.min(0.62, 0.2 + 0.2 * Math.log(w.c / 280) / Math.LN2)), v = x.createLinearGradient(0, 140, 0, 275);
    v.addColorStop(0, 'rgba(255,150,80,0)'); v.addColorStop(0.5, 'rgba(255,140,70,' + dunst + ')'); v.addColorStop(1, 'rgba(255,150,80,0)'); x.fillStyle = v; x.fillRect(0, 140, B, 135);
    /* CO2-Teilchen: eines je 10 ppm */
    for (var i = 0, n = Math.round(w.c / 10); i < n; i++) { var cx = (zufall(i + 500) * B + uhr * 6 * (zufall(i + 900) - 0.5)) % B, cy = 165 + 85 * zufall(i + 700); if (cx < 0) cx += B; x.fillStyle = '#E9EFE9'; x.beginPath(); x.arc(cx - 5, cy, 3, 0, 7); x.arc(cx + 5, cy, 3, 0, 7); x.fill(); x.fillStyle = '#2B2F2C'; x.beginPath(); x.arc(cx, cy, 3.4, 0, 7); x.fill(); }
    strom(WEG.ein, w.ein, '#FFD23F', 190, 'rgba(255,205,60,.32)', 1); strom(WEG.weg, w.weg, '#FFF0B0', 190, 'rgba(255,240,176,.24)', 2);
    strom(WEG.boden, w.boden, '#FF5A3C', -95, 'rgba(210,50,30,.30)', 3); strom(WEG.gegen, w.gegen, '#FF8A5C', -95, 'rgba(220,80,40,.30)', 4); strom(WEG.raus, w.raus, '#FF5A3C', -95, 'rgba(210,50,30,.30)', 5);
    nummer('1', 118, 168); nummer('2', 305, 168); nummer('3', 455, 352); nummer('4', 600, 352); nummer('5', 455, 96);
    /* Überschuss: sinkt ins Meer oder kommt heraus. Stark vergrößert */
    if (Math.abs(w.n) > 0.1) {
      var m = Math.min(46, Math.round(Math.abs(w.n) * 8) + 2), rein = w.n > 0;
      for (i = 0; i < m; i++) { var q = (zufall(i + 40) + uhr * 0.28) % 1; if (!rein) q = 1 - q; x.globalAlpha = Math.min(1, 4 * q * (1 - q) + 0.15); x.fillStyle = rein ? '#FF6A2B' : '#7FD0FF'; x.beginPath(); x.arc(28 + 300 * zufall(i + 60) + 4 * Math.sin(uhr * 2 + i), 500 + 105 * q, 7, 0, 7); x.fill(); x.lineWidth = 1.5; x.strokeStyle = '#fff'; x.stroke(); }
      x.globalAlpha = 1; text(plus(w.n) + ' W/m²', 30, 606, 25, 'left', rein ? '#FFD9C4' : '#D3F0FF');
    }
    text('Weltall', 762, 38, 21, 'right'); text('Treibhausgase', 762, 142, 21, 'right');
    /* Thermometer */
    var tx = 838, to = 60, tu = 330, lo = 4, hi = 24, T = BASIS + w.t, ty = function (g) { return tu - (Math.max(lo - 0.5, Math.min(hi, g)) - lo) / (hi - lo) * (tu - to); };
    x.fillStyle = 'rgba(12,24,20,.62)'; x.fillRect(tx - 62, to - 34, 110, tu - to + 92); x.lineCap = 'round'; x.lineWidth = 22; x.strokeStyle = '#EEF3EA'; x.beginPath(); x.moveTo(tx + 14, to); x.lineTo(tx + 14, tu + 6); x.stroke();
    x.lineWidth = 12; x.strokeStyle = '#D6331F'; x.beginPath(); x.moveTo(tx + 14, ty(T)); x.lineTo(tx + 14, tu + 10); x.stroke(); x.beginPath(); x.arc(tx + 14, tu + 16, 17, 0, 7); x.fillStyle = '#D6331F'; x.fill(); x.lineWidth = 3; x.strokeStyle = '#EEF3EA'; x.stroke();
    var gr = schrift(17); x.textAlign = 'right'; x.fillStyle = '#fff'; for (i = lo; i <= hi; i += 4) { x.fillText(i + '°', tx - 14, ty(i) + gr * 0.35); x.fillRect(tx - 9, ty(i) - 1, 10, 2); }
    x.fillStyle = '#FFD23F'; x.fillRect(tx - 9, ty(BASIS) - 1.5, 34, 3); /* Ausgangswert */
  }
  function schein() { var w = jetzt(); land.zeige('klima', 0, 0, Math.max(0.08, Math.min(0.92, 0.375 + (E.a - 0.3) * 9 - w.t * 0.035))); }

  /* ---- Kurve ---- */
  var ku = $('en-kurve'), y = ku.getContext('2d'), K = null;
  function kurve() {
    var d = Math.min(2, window.devicePixelRatio || 1), b = ku.clientWidth || 700, h = ku.clientHeight || 160; ku.width = b * d; ku.height = h * d; y.setTransform(d, 0, 0, d, 0, 0); y.clearRect(0, 0, b, h);
    var gr = 15, x0 = 48, x1 = b - 14, y0 = 24, y1 = h - 26, alle = E.t.map(function (t) { return t - E.null; }), hi = Math.max.apply(null, alle.concat(vermutung === null ? [1] : [1, vermutung])), lo = Math.min.apply(null, alle.concat(vermutung === null ? [0] : [0, vermutung]));
    if (modus === 'echt') { hi = Math.max(hi, 1.5); lo = -0.5; } var st = hi - lo > 9 ? 4 : hi - lo > 4.5 ? 2 : hi - lo > 2.4 ? 1 : 0.5; hi = Math.ceil(hi / st) * st; lo = Math.floor(lo / st) * st; if (modus === 'probe') { if (hi < 4) hi = 4; if (lo > -4) lo = lo < 0 ? -4 : 0; if (eingabe().a > 0.3 || eingabe().s < 1361) lo = Math.min(lo, -4); st = Math.max(st, hi - lo > 6 ? 2 : 1); }
    K = { x0: x0, x1: x1, y0: y0, y1: y1, lo: lo, hi: hi }; function X(i) { return x0 + i / (E.t.length - 1) * (x1 - x0); } function Y(t) { return y1 - (t - lo) / (hi - lo) * (y1 - y0); }
    y.font = gr + 'px Andika, Verdana, sans-serif'; y.lineWidth = 1; y.textAlign = 'right';
    for (var t = lo; t <= hi + 0.001; t += st) { y.strokeStyle = Math.abs(t) < 0.01 ? '#1A2B24' : '#CDD5BF'; y.beginPath(); y.moveTo(x0, Y(t)); y.lineTo(x1, Y(t)); y.stroke(); y.fillStyle = '#1A2B24'; y.fillText(plus(t, st < 1 ? 1 : 0) + '°', x0 - 6, Y(t) + 5); }
    y.textAlign = 'center'; var js = modus === 'probe' ? b < 480 ? [0, 50, 100, 200] : [0, 50, 100, 150, 200] : b < 480 ? [1850, 1950, 2050] : [1850, 1900, 1950, 2000, 2050, 2100]; js.forEach(function (j) { y.textAlign = j === E.j1 ? 'right' : 'center'; y.fillText(j + (modus === 'probe' && j === 200 ? ' Jahre' : ''), X(j - E.j0), h - 7); });
    y.textAlign = 'left'; y.font = '700 15px Andika, Verdana, sans-serif'; y.fillText(modus === 'probe' ? 'So viel wärmer oder kälter wird es' : 'Wärmer als 1850 bis 1900', x0, 15);
    if (modus === 'echt') { y.fillStyle = 'rgba(210,220,196,.55)'; y.fillRect(X(175), y0, x1 - X(175), y1 - y0); y.fillStyle = '#1F4A8C'; D.temp.forEach(function (v, i) { if (i > zeit) return; y.beginPath(); y.arc(X(i), Y(v), b < 480 ? 1.8 : 2.6, 0, 7); y.fill(); }); }
    y.strokeStyle = '#C22F1B'; y.lineWidth = 3.5; y.lineJoin = 'round'; y.beginPath(); y.moveTo(X(0), Y(alle[0])); for (var i = 1; i <= Math.floor(zeit); i++) y.lineTo(X(i), Y(alle[i])); y.stroke(); var e = Math.floor(zeit); y.fillStyle = '#C22F1B'; y.beginPath(); y.arc(X(e), Y(alle[e]), 6, 0, 7); y.fill();
    if (modus === 'probe' && vermutung !== null) { y.setLineDash([7, 5]); y.strokeStyle = '#1F4A8C'; y.lineWidth = 2.5; y.beginPath(); y.moveTo(x0, Y(vermutung)); y.lineTo(x1, Y(vermutung)); y.stroke(); y.setLineDash([]); y.textAlign = 'right'; var tt = 'Deine Vermutung: ' + plus(vermutung) + ' °C', ob = Y(vermutung) - y0 > 22 && (alle[200] <= vermutung || y1 - Y(vermutung) < 22); y.lineWidth = 5; y.strokeStyle = '#FBFCF4'; y.strokeText(tt, x1, Y(vermutung) + (ob ? -7 : 18)); y.fillStyle = '#1F4A8C'; y.fillText(tt, x1, Y(vermutung) + (ob ? -7 : 18)); }
  }
  function rate(e) { if (modus !== 'probe' || !K) return; var r = ku.getBoundingClientRect(), v = K.lo + (K.y1 - (e.clientY - r.top)) / (K.y1 - K.y0) * (K.hi - K.lo); vermutung = Math.round(Math.max(-9, Math.min(12, v)) * 10) / 10; worte(); kurve(); }
  var haelt = false;
  ku.addEventListener('pointerdown', function (e) { if (modus !== 'probe') { stopp(); springe(e); haelt = true; return; } if (zeit > 0) return; haelt = true; rate(e); }); ku.addEventListener('pointermove', function (e) { if (haelt) modus === 'probe' ? rate(e) : springe(e); });
  ['pointerup', 'pointercancel', 'pointerleave'].forEach(function (n) { ku.addEventListener(n, function () { haelt = false; }); });
  function springe(e) { var r = ku.getBoundingClientRect(); zeit = Math.round(Math.max(0, Math.min(1, (e.clientX - r.left - K.x0) / (K.x1 - K.x0))) * (E.t.length - 1)); zeige(); }

  /* ---- Texte ---- */
  function worte() {
    var w = jetzt(), e = eingabe(), i = Math.floor(zeit), ende = i >= E.t.length - 1;
    $('en-w1').textContent = komma(w.ein, 0) + ' W/m²'; $('en-w2').textContent = komma(w.weg, 0) + ' W/m²'; $('en-w3').textContent = komma(w.boden, 0) + ' W/m²'; $('en-w4').textContent = komma(w.gegen, 0) + ' W/m²'; $('en-w5').textContent = komma(w.raus, 0) + ' W/m²';
    var kam = w.ein - w.weg, m = 60; $('en-rein').textContent = komma(kam) + ' W/m²'; $('en-raus').textContent = komma(w.raus) + ' W/m²';
    /* Balken ab 200 W/m², damit man den Unterschied sieht */
    $('en-b1').style.width = Math.max(1, (kam - 200) / m * 100) + '%'; $('en-b2').style.width = Math.max(1, (w.raus - 200) / m * 100) + '%';
    $('en-grad').textContent = komma(BASIS + w.t - E.null) + ' °C';
    $('en-co2-wert').textContent = e.co2 + ' ppm'; $('en-a-wert').textContent = komma(e.a * 100, e.a * 1000 % 10 ? 1 : 0) + ' %'; $('en-s-wert').textContent = e.s + ' W/m²';
    $('en-zeit-wert').textContent = modus === 'probe' ? 'nach ' + i + (i === 1 ? ' Jahr' : ' Jahren') : 'Jahr ' + (1850 + i);
    var s, neu = e.co2 !== 280 || e.a !== 0.3 || e.s !== 1361;
    if (modus === 'probe') {
      if (!neu) s = '<b>Gleichgewicht:</b> Es geht so viel Energie weg, wie ankommt. Die Temperatur bleibt gleich. Verändere einen Regler.';
      else if (zeit < 1) s = (w.n > 0.1 ? 'Es bleiben <b>' + komma(w.n) + ' W/m²</b> auf der Erde. ' : 'Es fehlen <b>' + komma(-w.n) + ' W/m²</b>. ') + (vermutung === null ? '<b>Vermute:</b> Wie viel Grad wärmer oder kälter wird es in 200 Jahren? Tippe in die Kurve.' : 'Lass jetzt die Zeit laufen.');
      else if (!ende) s = w.n > 0.1 ? 'Es kommt mehr Energie an, als weggeht. Meer und Land werden wärmer. Eine wärmere Erde gibt mehr Wärme ab. Der Überschuss wird kleiner.' : w.n < -0.1 ? 'Es geht mehr Energie weg, als ankommt. Meer und Land werden kälter. Eine kältere Erde gibt weniger Wärme ab. Der Verlust wird kleiner.' : 'Ankommen und Weggehen sind fast gleich.';
      else s = 'Nach 200 Jahren ist es <b>' + komma(Math.abs(w.t)) + ' °C ' + (w.t > 0 ? 'wärmer' : 'kälter') + '</b>. ' + (vermutung === null ? '' : 'Du hast ' + plus(vermutung) + ' °C vermutet. ') + (Math.abs(w.n) > 0.25 ? 'Das tiefe Meer ändert sich noch weiter. Es braucht viele Hundert Jahre.' : 'Jetzt ist fast wieder Gleichgewicht.');
    } else {
      var t = w.t - E.null, j = 1850 + i, mess = j <= 2025 ? D.temp[i] : null;
      s = '<b>' + j + ':</b> ' + komma(w.c, 0) + ' ppm CO₂. Das Modell rechnet ' + plus(t) + ' °C. ' + (mess !== null ? 'Gemessen sind ' + plus(mess) + ' °C.' : 'Das ist keine Vorhersage. Es kommt darauf an, wie viel CO₂ wir ausstoßen.');
      if (j === 2025) s += ' Es bleiben ' + komma(w.n) + ' W/m² auf der Erde.';
    }
    $('en-text').innerHTML = s;
  }
  function zeige() { $('en-zeit').max = E.t.length - 1; $('en-zeit').value = Math.floor(zeit); worte(); kurve(); schein(); if (ruhig || !E) male(); }
  function neu(behalte) { stopp(); rechne(); zeit = behalte ? Math.min(zeit, E.t.length - 1) : 0; zeige(); male(); }
  function stopp() { laeuft = false; $('en-ab').textContent = 'Zeit laufen lassen'; }

  /* ---- Ablauf ---- */
  var letzte = 0, sichtbar = true, alt = -1;
  function takt(t) {
    var dt = Math.min(0.05, (t - letzte) / 1000 || 0); letzte = t; requestAnimationFrame(takt); if (!sichtbar && !laeuft) return;
    if (!ruhig) uhr += dt;
    if (laeuft) { zeit = Math.min(E.t.length - 1, zeit + dt * (modus === 'probe' ? 200 / 12 : 250 / 15)); if (Math.floor(zeit) !== alt) { alt = Math.floor(zeit); $('en-zeit').value = alt; worte(); kurve(); schein(); } if (zeit >= E.t.length - 1) stopp(); }
    if (!ruhig || laeuft) male();
  }
  if (window.IntersectionObserver) new IntersectionObserver(function (e) { sichtbar = e[e.length - 1].isIntersecting; }).observe(cv);
  $('en-ab').addEventListener('click', function () { if (laeuft) { stopp(); return; } if (zeit >= E.t.length - 1) zeit = 0; laeuft = true; this.textContent = 'Anhalten'; });
  $('en-zeit').addEventListener('input', function () { stopp(); zeit = +this.value; zeige(); });
  ['en-co2', 'en-a', 'en-s'].forEach(function (i) { $(i).addEventListener('input', function () { vermutung = null; neu(); }); });
  $('en-v').addEventListener('change', function () { neu(modus === 'echt'); });
  function setze(c, a, s) { $('en-co2').value = c; $('en-a').value = a; $('en-s').value = s; vermutung = null; neu(); }
  $('en-r1').addEventListener('click', function () { setze(280, 30, 1361); }); $('en-r2').addEventListener('click', function () { setze(560, 30, 1361); }); $('en-r3').addEventListener('click', function () { setze(280, 32, 1361); });
  function druck(a, w) { [].forEach.call(document.querySelectorAll('[' + a + ']'), function (b) { b.setAttribute('aria-pressed', String(b.getAttribute(a) === w)); }); }
  function wechsle() { druck('data-modus', modus); druck('data-pfad', pfad); [].forEach.call(document.querySelectorAll('[data-nur]'), function (e) { e.hidden = e.getAttribute('data-nur') !== modus; }); }
  [].forEach.call(document.querySelectorAll('[data-modus]'), function (b) { b.addEventListener('click', function () { modus = b.getAttribute('data-modus'); vermutung = null; wechsle(); neu(); if (modus === 'echt') { zeit = 175; zeige(); } }); });
  [].forEach.call(document.querySelectorAll('[data-pfad]'), function (b) { b.addEventListener('click', function () { pfad = b.getAttribute('data-pfad'); wechsle(); rechne(); stopp(); if (zeit < 175) zeit = 175; zeige(); laeuft = !ruhig; if (ruhig) { zeit = 250; zeige(); } else { if (zeit >= 250) zeit = 175; $('en-ab').textContent = 'Anhalten'; } }); });
  var warte; window.addEventListener('resize', function () { clearTimeout(warte); warte = setTimeout(function () { kurve(); male(); }, 80); });
  wechsle(); neu(); if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { kurve(); male(); }); requestAnimationFrame(takt);
})();
