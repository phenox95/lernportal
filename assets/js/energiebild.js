/* Braucht kueste.js. Landschaft mit Schnee und Eis, dazu Pfeile für Sonnenlicht und Wärme (werkzeuge/energiebilanz).
   Energiebild(huelle, ordner).zeige({albedo, rueckhalt, sonne, zurueck, boden, durch, gegen}): Werte in W/m². Pfeilbreite = Energie. */
(function () {
  var B = 900, H = 620, PX = 0.135, NS = 'http://www.w3.org/2000/svg';
  window.Energiebild = function (h, ordner) {
    var cv = h.querySelector('canvas'), sv = h.querySelector('svg'), land = Kueste(cv, ordner);
    function el(t, a, w) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); (w || sv).appendChild(e); return e; }
    /* Gerader Pfeil von (x1,y1) nach (x2,y2), Breite nach Energie, Spitze eingeschlossen */
    function pfeil(x1, y1, x2, y2, watt, farbe, nr, wo) {
      if (watt < 1) return;
      var w = Math.max(3, watt * PX), l = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), sp = Math.min(l * 0.5, 14 + w * 0.6), kopf = w / 2 + 9, win = Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI;
      var g = el('g', { transform: 'translate(' + x1 + ' ' + y1 + ') rotate(' + win + ')' });
      el('path', { d: 'M0 ' + -w / 2 + 'H' + (l - sp) + 'V' + -kopf + 'L' + l + ' 0L' + (l - sp) + ' ' + kopf + 'V' + w / 2 + 'H0Z', fill: farbe, 'fill-opacity': 0.88, stroke: '#fff', 'stroke-opacity': 0.75, 'stroke-width': 1.5 }, g);
      el('path', { d: 'M0 0H' + (l - sp * 0.5), 'class': 'eb-fluss', fill: 'none', stroke: '#fff', 'stroke-width': Math.min(6, w * 0.4), 'stroke-linecap': 'round', 'stroke-dasharray': '1 27' }, g);
      var q = wo === undefined ? 0.45 : wo, nx = x1 + (x2 - x1) * q, ny = y1 + (y2 - y1) * q;
      el('circle', { cx: nx, cy: ny, r: 17, fill: '#fff', stroke: '#1a2b24', 'stroke-width': 2 }); el('text', { x: nx, y: ny + 8, 'text-anchor': 'middle', 'font-size': 23, 'font-weight': 700, fill: '#1a2b24' }).textContent = nr;
    }
    return {
      zeige: function (w) {
        land.zeige('klima', 0, 0, (w.albedo - 0.15) / 0.4); sv.textContent = '';
        var d = el('defs', {}), v = el('linearGradient', { id: 'eb-h', x1: 0, y1: 0, x2: 0, y2: 1 }, d);
        [[0, '#ff9d5c', 0], [0.5, '#ff8a4c', 1], [1, '#ff9d5c', 0]].forEach(function (s) { el('stop', { offset: s[0], 'stop-color': s[1], 'stop-opacity': s[2] }, v); });
        el('rect', { x: 0, y: 150, width: B, height: 110, fill: 'url(#eb-h)', 'fill-opacity': 0.12 + (w.rueckhalt - 0.5) / 0.45 * 0.6 });
        var klein = (sv.clientWidth || 900) < 560; /* Handy: größere Schrift */
        var gelb = '#F2B705', hell = '#FBE38A', rot = '#C8372D', y = 510;
        pfeil(96, 0, 196, y - 40, w.sonne, gelb, 1, 0.42);
        pfeil(222, y - 40, 318, 0, w.zurueck, hell, 2, 0.5);
        pfeil(430, y - 60, 430, 215, w.boden, rot, 3, 0.42);
        pfeil(560, 200, 560, y - 70, w.gegen, rot, 4, 0.42);
        pfeil(430, 178, 430, 0, w.durch + w.gegen, rot, 5, 0.5);
        el('text', { x: 886, y: 212, 'text-anchor': 'end', 'font-size': klein ? 32 : 21, 'font-weight': 700, fill: '#fff', stroke: '#1a2b24', 'stroke-width': 4, 'paint-order': 'stroke' }).textContent = klein ? 'Treibhausgase' : 'Treibhausgase in der Luft';
        el('text', { x: 886, y: 34, 'text-anchor': 'end', 'font-size': klein ? 32 : 21, 'font-weight': 700, fill: '#fff' }).textContent = 'Weltall';
      }
    };
  };
})();
