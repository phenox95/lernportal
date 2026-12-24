/* Schulhof mit Stab, Schatten und Sonnenbahn (werkzeuge/schatten).
   Blick von Norden nach Süden wie in tools/schatten-modell/hof.py: u = -Osten, v = Höhe * cos(25°) - Norden * sin(25°). */
(function () {
  var R = Math.PI / 180, C = Math.cos(25 * R), S = Math.sin(25 * R), STAB = 0.8, BAHN = 3.1, RAND = 3.5;
  window.Schattenhof = function (cv, bildUrl) {
    var g = cv.getContext('2d'), B = 1600, H = 1040, f = 200, hof = new Image(), letzte = null;
    cv.width = B; cv.height = H;
    hof.onload = function () { if (letzte) male(letzte); }; hof.src = bildUrl;
    function P(o, n, z) { return [B / 2 - o * f, (3.3 - (z * C - n * S)) * f]; }
    function amHimmel(s) { var h = s.h * R, a = s.az * R; return P(BAHN * Math.cos(h) * Math.sin(a), BAHN * Math.cos(h) * Math.cos(a), BAHN * Math.sin(h)); }
    function mische(a, b, t) { return 'rgb(' + a.map(function (x, i) { return Math.round(x + (b[i] - x) * t); }).join(',') + ')'; }
    function text(t, x, y, px, farbe, fett) { g.font = (fett ? '700 ' : '') + px + 'px Andika, Verdana, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = farbe; g.fillText(t, x, y); }
    function bahn(punkte, farbe, breite, strich) {
      g.beginPath(); var an = false;
      punkte.forEach(function (s) { if (s.h < 0) { an = false; return; } var p = amHimmel(s); if (an) g.lineTo(p[0], p[1]); else g.moveTo(p[0], p[1]); an = true; });
      g.strokeStyle = farbe; g.lineWidth = breite; g.setLineDash(strich || []); g.stroke(); g.setLineDash([]);
    }
    /* d: {sonne:{h,az}, heute:[{h,az,min}], juni:[…], dezember:[…]} */
    function male(d) {
      letzte = d; var h = d.sonne.h, tag = Math.max(0, Math.min(1, (h + 6) / 14)), warm = h > -6 && h < 12 ? 1 - Math.abs(h - 3) / 9 : 0;
      var v = g.createLinearGradient(0, 0, 0, H * 0.75);
      v.addColorStop(0, mische([18, 28, 54], [120, 176, 218], tag)); v.addColorStop(1, mische([46, 58, 88], warm > 0 ? [246, 214, 176] : [226, 238, 244], tag));
      g.fillStyle = v; g.fillRect(0, 0, B, H);
      if (hof.width) {
        g.drawImage(hof, 0, 0, B, H);
        if (tag < 1 || h < 12) { g.save(); g.beginPath(); var m = P(0, 0, 0); g.ellipse(m[0], m[1], 3.56 * f, 3.56 * f * S, 0, 0, 7); g.rect(m[0] - 3.56 * f, m[1], 7.12 * f, H); g.clip(); g.globalCompositeOperation = 'source-atop'; g.fillStyle = 'rgba(16,24,48,' + (0.62 * (1 - tag) + 0.1 * Math.max(0, 1 - h / 12) * tag).toFixed(3) + ')'; g.beginPath(); g.ellipse(m[0], m[1], 3.56 * f, 3.56 * f * S, 0, 0, 7); g.fill(); g.restore(); }
      }
      [['S', 0, -3.13], ['N', 0, 3.13], ['O', 3.13, 0], ['W', -3.13, 0]].forEach(function (q) { var p = P(q[1], q[2], 0); g.fillStyle = 'rgba(255,255,255,.92)'; g.beginPath(); g.arc(p[0], p[1], 30, 0, 7); g.fill(); text(q[0], p[0], p[1] + 2, 36, '#1a2b24', true); });
      var hell = tag > 0.6;
      bahn(d.dezember, hell ? '#1F5F96' : '#9CC7EC', 4, [6, 14]); bahn(d.juni, hell ? '#A33B17' : '#F3B08F', 4, [6, 14]);
      bahn(d.heute, '#8a5a00', 13); bahn(d.heute, '#FFD24A', 8);
      d.heute.forEach(function (s) { if (s.h > 0 && s.min % 180 === 0) { var p = amHimmel(s); g.fillStyle = '#8a5a00'; g.beginPath(); g.arc(p[0], p[1], 9, 0, 7); g.fill(); } });
      var a = d.sonne.az * R, fuss = P(0, 0, 0), kopf = P(0, 0, STAB);
      if (h > 0.5) {
        var l = STAB / Math.tan(h * R), le = Math.min(l, RAND), o = -Math.sin(a), n = -Math.cos(a), q = 0.035, z = P(o * le, n * le, 0), sp = amHimmel(d.sonne);
        var e1 = P(n * q, -o * q, 0), e2 = P(-n * q, o * q, 0), e3 = P(o * le - n * q, n * le + o * q, 0), e4 = P(o * le + n * q, n * le - o * q, 0);
        g.fillStyle = 'rgba(14,20,30,' + (0.45 + 0.25 * Math.min(1, h / 30)).toFixed(2) + ')'; g.beginPath(); g.moveTo(e1[0], e1[1]); g.lineTo(e2[0], e2[1]); g.lineTo(e3[0], e3[1]); g.lineTo(e4[0], e4[1]); g.closePath(); g.fill();
        g.beginPath(); g.moveTo(sp[0], sp[1]); g.lineTo(kopf[0], kopf[1]); if (l <= RAND) g.lineTo(z[0], z[1]); g.strokeStyle = 'rgba(255,214,90,.95)'; g.lineWidth = 4; g.setLineDash([16, 12]); g.stroke(); g.setLineDash([]);
        var s = g.createRadialGradient(sp[0], sp[1], 20, sp[0], sp[1], 120); s.addColorStop(0, 'rgba(255,236,150,.9)'); s.addColorStop(1, 'rgba(255,236,150,0)'); g.fillStyle = s; g.beginPath(); g.arc(sp[0], sp[1], 120, 0, 7); g.fill();
        g.fillStyle = '#FFE27A'; g.strokeStyle = '#E8A400'; g.lineWidth = 5; g.beginPath(); g.arc(sp[0], sp[1], 38, 0, 7); g.fill(); g.stroke();
      }
      /* Uhrzeiten außen an der Bahn, nicht unter der Sonne */
      d.heute.forEach(function (s) {
        if (s.h <= 0 || s.min % 180) return;
        var p = amHimmel(s), q = amHimmel(d.sonne), m = P(0, 0, 0.6), x = p[0] - m[0], y = p[1] - m[1], l = Math.sqrt(x * x + y * y), tx = p[0] + x / l * 70, ty = p[1] + y / l * 40;
        if (h > 0 && Math.abs(p[0] - q[0]) < 60 && Math.abs(p[1] - q[1]) < 60) return;
        g.font = '700 34px Andika, Verdana, sans-serif'; g.lineWidth = 8; g.lineJoin = 'round'; g.strokeStyle = 'rgba(255,255,255,.85)'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.strokeText(s.min / 60 + ' Uhr', tx, ty); text(s.min / 60 + ' Uhr', tx, ty, 34, '#1a2b24', true);
      });
      /* Stab: Holz mit heller Seite zur Sonne */
      g.fillStyle = 'rgba(14,20,30,.35)'; g.beginPath(); g.ellipse(fuss[0], fuss[1], 15, 7, 0, 0, 7); g.fill();
      var w = g.createLinearGradient(fuss[0] - 8, 0, fuss[0] + 8, 0), links = Math.sin(a) > 0; w.addColorStop(0, links ? '#E9C48D' : '#8A5F33'); w.addColorStop(0.5, '#BF8F56'); w.addColorStop(1, links ? '#8A5F33' : '#E9C48D');
      g.fillStyle = w; g.fillRect(fuss[0] - 8, kopf[1], 16, fuss[1] - kopf[1]); g.fillStyle = '#C8372D'; g.fillRect(fuss[0] - 8, kopf[1], 16, 26); g.beginPath(); g.ellipse(fuss[0], kopf[1], 8, 4, 0, 0, 7); g.fill();
    }
    return { male: male };
  };
})();
