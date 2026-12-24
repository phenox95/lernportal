/* Räumliche Küstenmodelle mit bewegtem Wasser (werkzeuge/meeresspiegel).
   Bilder und Höhen je Bildpunkt kommen aus Blender: tools/kueste-modell/. Das Wasser rechnet WebGL:
   Wellen, Spiegelung des Himmels, Brechung, Farbe nach Tiefe, Schaum am Ufer. Ohne WebGL malt ein einfacher Ersatz.
   Kueste(canvas, ordner) liefert zeige(name, wasserstand, deichhoehe, eis), lage(name, hoehe) in Prozent von oben und form(name). */
(function () {
  var W = 28 * Math.PI / 180, COS = Math.cos(W), SIN = Math.sin(W), M = 0.086;
  var RAND = { delta: [-1.12, 2.75], steil: [-1.12, 4.25], polder: [-1.12, 2.65], atoll: [-1.80, 1.95], klima: [-0.5, 3.0] };
  /* Unterkante des Blocks: Darunter ist das Bild leer und wird abgeschnitten. */
  var UNTEN = { delta: -1.02, steil: -1.02, polder: -1.02, atoll: -1.66, klima: -0.5 };
  var STREIFEN = 0.24, KRONE = 315 / 900;
  /* Geschwindigkeiten in Metern je Sekunde: Meer, Becken hinter dem Deich (erst flach, dann tiefer), Ablaufen */
  var LEER = -3.6, FLACH = 0.22, TIEF = 0.75, AB = 2.5;
  var ECKEN = 'attribute vec2 p; varying vec2 uv; void main(){ uv = vec2(p.x, 1. - p.y) * .5 + vec2(.5, 0.); gl_Position = vec4(p, 0., 1.); }';
  var FARBE = [
    'precision highp float; varying vec2 uv;',
    'uniform sampler2D bild, hoehe, himmel, weiss, grenze; uniform vec2 px; uniform float L, v0, v1, zeit, krone, eis, innen, ueber, dk;',
    'const float C = ' + COS.toFixed(6) + ', S = ' + SIN.toFixed(6) + ', M = .086;',
    'vec3 lin(vec3 c){ return pow(c, vec3(2.2)); }',
    'float einzeln(vec2 q){ vec3 t = texture2D(hoehe, q).rgb * 255.; return (floor(t.r + .5) * 256. + floor(t.g + .5)) / 40. - 22.; }',
    /* Höhen selbst mitteln, damit die Uferlinie glatt ist; an Kanten nicht mischen */
    'float land(vec2 q){ vec2 a = q / px - .5, f = fract(a), b = (floor(a) + .5) * px; float h00 = einzeln(b), h10 = einzeln(b + vec2(px.x, 0.)), h01 = einzeln(b + vec2(0., px.y)), h11 = einzeln(b + px);',
    ' float lo = min(min(h00, h10), min(h01, h11)), hi = max(max(h00, h10), max(h01, h11)); if (hi - lo > 1.5) return einzeln(q); return mix(mix(h00, h10, f.x), mix(h01, h11, f.x), f.y); }',
    'float zufall(vec2 p){ p = fract(p * vec2(123.34, 345.45)); p += dot(p, p + 34.345); return fract(p.x * p.y); }',
    'float rausch(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(zufall(i), zufall(i + vec2(1., 0.)), f.x), mix(zufall(i + vec2(0., 1.)), zufall(i + vec2(1., 1.)), f.x), f.y); }',
    'float wolke(vec2 p){ return .55 * rausch(p) + .28 * rausch(p * 2.1 + 7.) + .17 * rausch(p * 4.3 + 3.); }',
    /* Wellen laufen von links auf die Küste zu */
    'float welle(vec2 p){ float t = zeit; vec2 q = p + .18 * vec2(rausch(p * 1.3 + t * .10), rausch(p * 1.7 - t * .08));',
    ' return .30 * sin(q.x * 9. + q.y * 3.1 - t * 1.5) + .22 * sin(q.x * 14. - q.y * 6.3 - t * 1.9) + .16 * sin(q.x * 21. + q.y * 13. - t * 2.4) + .9 * wolke(q * vec2(7., 12.) - vec2(t * .55, t * .1)) + .45 * wolke(q * vec2(19., 31.) - vec2(t * .9, -t * .2)); }',
    'vec3 oben(vec2 q, float hor){ float e = clamp((hor - q.y) * 1.55, 0., 1.); vec4 c = texture2D(himmel, vec2(q.x, 1. - e)); return lin(c.rgb); }',
    /* Hinter dem Deich hat das Wasser einen eigenen Stand. Läuft es über, rinnt eine Schicht die Böschung hinab (ueber: 0 bis 1). */
    'float hang(float x){ return mix(dk, -3., clamp((x - 330.) / 30., 0., 1.)); }',
    'float pegel(float x){ if (krone > 1. || x < 300.) return L; if (ueber <= 0.) return x < 315. ? L : innen; float weit = 315. + 60. * ueber, s = innen;',
    ' if (x < weit) s = max(s, hang(x) + clamp((L - dk) * .6, .10, .45) * smoothstep(weit, weit - 9., x)); return min(max(innen, s), max(L, innen)); }',
    'void main(){',
    ' float v = mix(v1, v0, uv.y), hor = (v1 - (2.7 * S + L * M * C)) / (v1 - v0);',
    ' vec3 luft = oben(uv, hor); float x = uv.x * 9.;',
    ' float xx = uv.x * 900., st = pegel(xx); bool nass = st > -90.; float sturz = krone < 1. && ueber > 0. ? clamp((L - innen) * .7, 0., 1.) * clamp((L - dk) * 6., 0., 1.) : 0.; float binnen = krone < 1. ? smoothstep(338., 400., xx) : 0.;',
    ' float z0 = v / C / M, y = (v - st * M * C) / S;',
    ' bool flaeche = z0 > st;',
    ' float h = land(uv), t = st - h;',
    ' vec4 b = texture2D(bild, uv); vec3 grund = mix(luft, lin(b.rgb), b.a);',
    ' vec3 aus = grund; float deckt = eis < 0. ? 1. : b.a;',
    ' if (nass && t > -.12) { deckt = 1.;',
    '  if (flaeche) {',
    '   vec2 p = vec2(x, y); float e = .02, w0 = welle(p); vec2 g = vec2(welle(p + vec2(e, 0.)) - w0, welle(p + vec2(0., e)) - w0) / e;',
    '   float ruhe = smoothstep(0., 1.2, t); vec3 n = normalize(vec3(-g * (.007 + .012 * ruhe), 1.));',
    '   float schwapp = .07 * sin(zeit * 1.1 + rausch(p * 2.) * 5.) + .05 * (rausch(p * 9. + zeit * .3) - .5); float tt = t + schwapp;',
    '   if (tt > 0.) {',
    '    vec2 q = uv + n.xy * vec2(.02, .035) * smoothstep(0., 2.5, tt); float h2 = land(q); if (st - h2 < .05) { q = uv; h2 = h; }',
    '    vec4 b2 = texture2D(bild, q); float a2 = b2.a; vec3 g2 = mix(vec3(.34, .31, .20), lin(b2.rgb), a2); float weg = max(0., (st - h2)) / S; weg += (1. - a2) * 14. * clamp((abs(x - 4.5) - 1.7) / 2.4, 0., 1.) * smoothstep(.9, 2.6, y);',
    '    float ka = pow(1. - abs(sin((wolke(p * 9. + zeit * .25) + wolke(p * 9. - zeit * .22 + 4.)) * 6.)), 3.); g2 *= 1. + ka * .55 * exp(-weg * .22) * smoothstep(.1, .7, weg);',
    '    vec3 T = exp(-vec3(.30, .092, .075) * weg * .42); T = mix(T, exp(-vec3(.34, .36, .46) * weg * 1.1), binnen); vec3 wasser = g2 * T + mix(vec3(.008, .064, .112), vec3(.150, .150, .105) * (.85 + .3 * wolke(p * 1.6 + zeit * .06)), binnen) * (1. - T);',
    '    vec3 d = vec3(0., C, -S), r = reflect(d, n); float f = .03 + .97 * pow(1. - clamp(dot(-d, n), 0., 1.), 5.); f = clamp(f * 1.7, 0., .8) * smoothstep(0., .5, tt);',
    '    vec3 spiegel = lin(texture2D(himmel, vec2(fract(uv.x + n.x * 1.1), 1. - clamp(r.z * 1.05 - .12, .04, .98))).rgb);',
    '    wasser = mix(wasser, spiegel, f);',
    '    float glitz = pow(clamp(dot(r, normalize(vec3(-.35, .62, .62))), 0., 1.), 260.); wasser += vec3(1., .95, .85) * glitz * .22 * ruhe;',
    '    vec2 k = px * 9.; float tm = max(tt, st + schwapp - min(min(einzeln(uv + k), einzeln(uv - k)), min(einzeln(uv + vec2(k.x, -k.y)), einzeln(uv - vec2(k.x, -k.y)))) - .25);',
    '    float ns = wolke(p * vec2(16., 22.) + vec2(-zeit * .25, zeit * .1)); float ufer = smoothstep(.34, 0., tm) * smoothstep(.25, .62, ns + .25);',
    '    float br = sin(tm * 5.2 + zeit * 1.0 + rausch(p * 1.6) * 3.5); float brandung = smoothstep(.86, 1., br) * smoothstep(1.7, .3, tm) * smoothstep(.42, .7, ns) * b.a;',
    '    float schaum = clamp(ufer * .85 + brandung * .7, 0., .92) * b.a * step(h, 90.) * (krone < 1. ? 1. - .9 * smoothstep(298., 312., xx) : 1.); wasser = mix(wasser, vec3(.86, .9, .9), schaum);',
    /* Überlaufendes Wasser: Strähnen auf der Böschung, Gischt am Fuß des Deichs */
    '    if (sturz > 0.) { float bahn = smoothstep(318., 332., xx) * smoothstep(412., 362., xx), vorn = smoothstep(315. + 62. * ueber, 306. + 60. * ueber, xx) + step(.999, ueber); float sch = rausch(vec2(x * 7. - zeit * 3.4, y * 34.)) * .55 + rausch(vec2(x * 16. - zeit * 5.5, y * 60.)) * .45;',
    '     float fuss = smoothstep(26., 0., abs(xx - 364.)); wasser = mix(wasser, vec3(.84, .89, .89), clamp(vorn, 0., 1.) * bahn * sturz * clamp(smoothstep(.30, .72, sch) * .8 + fuss * .45 * smoothstep(.2, .6, sch), 0., .92)); }',
    '    wasser = mix(wasser, mix(luft, vec3(.34, .47, .56), .55), .55 * smoothstep(1.7, 2.7, y));',
    '    aus = mix(grund, wasser, smoothstep(0., .05 + .25 * binnen, tt));',
    '   } else { aus = grund * mix(1., .78, smoothstep(-.12, 0., tt)); }',
    '  } else {',
    '   float len = (z0 - h) / S - .5; float rand = st - z0;',
    '   if (len > 0.) { vec3 T = exp(-vec3(.30, .092, .075) * len * .55) * (1. - smoothstep(7., 16., len)); T *= mix(1., .55, binnen); vec3 licht = mix(vec3(.010, .080, .135), vec3(.120, .125, .085), binnen) * (1.25 - .55 * clamp(rand / 12., 0., 1.));',
    '    float str = .5 + .5 * sin(x * 5. + rand * .35 + zeit * .4 + 2. * rausch(vec2(x * 1.5, zeit * .15))); licht *= 1. + .22 * str * exp(-rand * .22);',
    '    vec3 wasser = lin(b.rgb) * T + licht * (1. - T); wasser = mix(wasser, vec3(.45, .68, .74), .75 * smoothstep(.30, .04, rand)); aus = mix(grund, wasser, smoothstep(0., .4, len)); }',
    '  }',
    ' }',
    ' if (eis >= 0.) { vec4 e = texture2D(weiss, uv); float m = clamp((eis - texture2D(grenze, uv).r) * 28. + .5, 0., 1.); aus = mix(aus, lin(e.rgb), m * step(.01, e.a)); deckt = mix(deckt, e.a, m); }',
    ' gl_FragColor = vec4(pow(clamp(aus, 0., 1.), vec3(1. / 2.2)) * deckt, deckt);',
    '}'].join('\n');

  function bild(url, fertig, fehler) { var b = new Image(); b.onload = function () { fertig(b); }; b.onerror = fehler; b.src = url; }
  function flaeche(b, h) { var c = document.createElement('canvas'); c.width = b; c.height = h; return c; }

  function mitGL(cv) {
    var gl = null; try { gl = cv.getContext('webgl', { alpha: true, antialias: false }) || cv.getContext('experimental-webgl', { alpha: true, antialias: false }); } catch (e) {}
    if (!gl) return null;
    var g = gl.getShaderPrecisionFormat && gl.getShaderPrecisionFormat(gl.FRAGMENT_SHADER, gl.HIGH_FLOAT); if (!g || !g.precision || gl.getParameter(gl.MAX_TEXTURE_SIZE) < 2400) return null;
    var pr = gl.createProgram(), ok = true;
    [[gl.VERTEX_SHADER, ECKEN], [gl.FRAGMENT_SHADER, FARBE]].forEach(function (q) { var s = gl.createShader(q[0]); gl.shaderSource(s, q[1]); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) { ok = false; if (window.console) console.warn(gl.getShaderInfoLog(s)); } gl.attachShader(pr, s); });
    gl.linkProgram(pr); if (!ok || !gl.getProgramParameter(pr, gl.LINK_STATUS)) return null;
    gl.useProgram(pr); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
    var o = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(o); gl.vertexAttribPointer(o, 2, gl.FLOAT, false, 0, 0);
    var u = {}, tex = []; ['bild', 'hoehe', 'himmel', 'px', 'L', 'v0', 'v1', 'zeit', 'krone', 'eis', 'weiss', 'grenze', 'innen', 'ueber', 'dk'].forEach(function (n) { u[n] = gl.getUniformLocation(pr, n); });
    ['bild', 'hoehe', 'himmel', 'weiss', 'grenze'].forEach(function (n, i) { tex[i] = gl.createTexture(); gl.uniform1i(u[n], i); });
    gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
    function laden(i, b, genau) {
      gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, tex[i]); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, b); var f = genau ? gl.NEAREST : gl.LINEAR;
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, f); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, f); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    }
    return {
      himmel: function (b) { laden(2, b); },
      land: function (a) { laden(0, a.bild); laden(1, a.hoehe, true); if (a.weiss) { laden(3, a.weiss); laden(4, a.grenze); } gl.uniform2f(u.px, 1 / a.w, 1 / a.h); },
      male: function (a, name, L, dk, zeit, eis, innen, ueber) {
        var b = Math.min(a.w, Math.max(320, Math.round(cv.clientWidth * Math.min(2, window.devicePixelRatio || 1)))), h = Math.round(b * a.h / a.w);
        if (cv.width !== b || cv.height !== h) { cv.width = b; cv.height = h; } gl.viewport(0, 0, b, h);
        gl.uniform1f(u.L, L); gl.uniform1f(u.v0, RAND[name][0]); gl.uniform1f(u.v1, RAND[name][1]); gl.uniform1f(u.zeit, zeit); gl.uniform1f(u.eis, a.weiss ? eis : -1); gl.uniform1f(u.krone, name === 'polder' ? KRONE : 2); gl.uniform1f(u.innen, innen); gl.uniform1f(u.ueber, ueber); gl.uniform1f(u.dk, dk);
        gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
      },
      lebt: true
    };
  }

  /* Ersatz ohne WebGL: stehendes Wasser, Farbe nach Tiefe */
  function ohneGL(cv) {
    var x = cv.getContext('2d'), F, H, aus, E, G, B = 900;
    return {
      himmel: function () {},
      land: function (a) {
        var h = Math.round(B * a.h / a.w), c = flaeche(B, h), g = c.getContext('2d'); cv.width = B; cv.height = h;
        var v = g.createLinearGradient(0, 0, 0, h); if (!a.weiss) { v.addColorStop(0, '#7fa8d2'); v.addColorStop(0.6, '#dfe8ee'); g.fillStyle = v; g.fillRect(0, 0, B, h); } g.drawImage(a.bild, 0, 0, B, h); F = g.getImageData(0, 0, B, h).data;
        var les = function (b) { var c2 = flaeche(B, h), g2 = c2.getContext('2d'); g2.drawImage(b, 0, 0, B, h); return g2.getImageData(0, 0, B, h).data; }; E = a.weiss && les(a.weiss); G = a.weiss && les(a.grenze);
        var d = a.hoehe.getContext('2d').getImageData(0, 0, a.w, a.h).data; H = new Float32Array(B * h); aus = x.createImageData(B, h);
        for (var i = 0; i < h; i++) for (var j = 0; j < B; j++) { var q = 4 * (Math.floor((i + 0.5) * a.h / h) * a.w + Math.floor((j + 0.5) * a.w / B)); H[i * B + j] = (d[q] * 256 + d[q + 1]) / 40 - 22; }
      },
      male: function (a, name, L, dk, zeit, eis, innen, ueber) {
        var O = aus.data, h = cv.height, v0 = RAND[name][0], v1 = RAND[name][1], knick = name === 'polder' ? Math.round(KRONE * B) : B, LA = L;
        O.set(F);
        for (var i = 0; i < h; i++) {
          var z0 = (v1 - (i + 0.5) / h * (v1 - v0)) / COS / M, oben;
          for (var j = 0, n = i * B; j < B; j++, n++) {
            L = j < knick ? LA : innen; oben = z0 > L;
            var t = L - H[n]; if (t <= 0.02) continue; var d = oben ? t / SIN : (z0 - H[n]) / SIN - 0.6; if (d <= 0) continue;
            var s = oben ? 0.4 * Math.min(1, t / 0.35) : 0, k = s + (1 - s) * (1 - Math.exp(-0.13 * d)), g = 1 - Math.exp(-0.06 * d), p = 4 * n, l = oben && t < 0.3 ? 60 * (0.3 - t) / 0.3 : 0;
            O[p] = F[p] * (1 - k) + (74 - 50 * g) * k + l; O[p + 1] = F[p + 1] * (1 - k) + (150 - 62 * g) * k + l; O[p + 2] = F[p + 2] * (1 - k) + (172 - 44 * g) * k + l; O[p + 3] = 255;
          }
        }
        if (E) for (var e = 0; e < O.length; e += 4) { var m = Math.max(0, Math.min(1, (eis - G[e] / 255) * 28 + 0.5)) * (E[e + 3] > 2 ? 1 : 0); for (var c = 0; c < 4; c++) O[e + c] += (E[e + c] - O[e + c]) * m; }
        x.putImageData(aus, 0, 0);
      },
      lebt: false
    };
  }

  /* eis: 0 bis 1, nur für die Landschaft „klima“ (Schnee und Packeis, werkzeuge/energiebilanz) */
  window.Kueste = function (cv, ordner, beiFehler) {
    var maler = mitGL(cv) || ohneGL(cv), dateien = {}, ziel = null, stand = null, da = null, lauf = 0, start = 0, letzte = 0, innen = LEER, ueber = 0, gezeigt = null, eis = null, sichtbar = true, himmelDa = !maler.lebt;
    var ruhig = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    function holen(datei, fertig) {
      var s = dateien[datei]; if (s && s.b) return fertig(s);
      if (s) { s.warten.push(fertig); return; }
      s = dateien[datei] = { warten: [fertig] }; var n = 2;
      function ok() { if (--n) return; s.b = s.roh; s.warten.forEach(function (f) { f(s); }); s.warten = []; }
      function weg() { delete dateien[datei]; if (beiFehler) beiFehler(); }
      bild(ordner + datei + '.webp', function (b) { s.roh = b; ok(); }, weg);
      bild(ordner + datei + '-h.webp', function (b) { s.h = b; ok(); }, weg);
    }
    function vorbereiten(z) {
      holen(z.name, function (g) {
        function bauen(d) {
          if (z.name !== ziel.name || z.dk !== ziel.dk) return;
          var w = g.b.width, h = g.b.height, f = flaeche(w, h), q = flaeche(w, h), fx = f.getContext('2d'), qx = q.getContext('2d'), x0 = Math.round(STREIFEN * w);
          fx.drawImage(g.b, 0, 0); qx.drawImage(g.h, 0, 0);
          if (d) { fx.clearRect(x0, 0, d.b.width, h); fx.drawImage(d.b, x0, 0); qx.drawImage(d.h, x0, 0); }
          var neu = { name: z.name, dk: z.dk, w: w, h: h, bild: f, hoehe: q };
          function fertig() {
            if (z.name !== ziel.name || z.dk !== ziel.dk) return;
            da = neu; maler.land(da); cv.style.height = (RAND[z.name][1] - RAND[z.name][0]) / (RAND[z.name][1] - UNTEN[z.name]) * 100 + '%'; if (gezeigt !== z.name) { stand = null; innen = LEER; ueber = 0; } gezeigt = z.name; an();
          }
          if (z.name !== 'klima') { fertig(); return; }
          var offen = 2; ['weiss', 'grenze'].forEach(function (k) { bild(ordner + 'klima-' + k + '.webp', function (b) { neu[k] = b; if (!--offen) fertig(); }, beiFehler); });
        }
        if (z.name === 'polder') holen('deich-' + z.dk, bauen); else bauen(null);
      });
    }
    function schritt(zeit) {
      lauf = 0; if (!da || !himmelDa || !ziel) return;
      if (!start) start = zeit; if (maler.lebt && !ruhig && zeit - letzte < 30) { an(); return; }
      var dt = Math.min(0.1, (zeit - letzte) / 1000); letzte = zeit;
      if (stand === null || ruhig) stand = ziel.L; else stand = hin(stand, ziel.L, dt * (0.5 + 0.7 * Math.abs(ziel.L - stand)));
      var lauft = da.name === 'polder' && stand > da.dk, soll = lauft ? stand : LEER;
      if (ruhig) { innen = soll; ueber = lauft ? 1 : 0; }
      else { ueber = hin(ueber, lauft ? 1 : 0, dt * 0.55); if (!lauft || ueber === 1) innen = hin(innen, soll, dt * (!lauft ? AB : innen < -1.6 ? FLACH : TIEF)); }
      var we = ziel.eis - (eis === null ? ziel.eis : eis); eis = ruhig || Math.abs(we) < 0.003 ? ziel.eis : ziel.eis - we * (1 - Math.min(1, dt * 5));
      maler.male(da, da.name, stand, da.dk, ruhig ? 3 : (zeit - start) / 1000 + 3, eis, innen, ueber);
      if ((maler.lebt && !ruhig && sichtbar) || stand !== ziel.L || innen !== soll || eis !== ziel.eis) an();
    }
    function hin(a, b, w) { return Math.abs(b - a) <= w ? b : a + (b > a ? w : -w); }
    function an() { if (!lauf) lauf = requestAnimationFrame(schritt); }
    if (maler.lebt) bild(ordner + 'himmel.webp', function (b) { maler.himmel(b); himmelDa = true; an(); }, beiFehler);
    if (window.IntersectionObserver) new IntersectionObserver(function (e) { sichtbar = e[e.length - 1].isIntersecting; if (sichtbar) an(); }).observe(cv);
    window.addEventListener('resize', an);
    return {
      zeige: function (name, L, dk, e) { dk = name === 'polder' ? Math.round(dk) : 0; var neu = !ziel || ziel.name !== name || ziel.dk !== dk; ziel = { name: name, L: L, dk: dk, eis: e || 0 }; if (neu) vorbereiten(ziel); an(); },
      lage: function (name, h) { var r = RAND[name]; return (r[1] - h * M * COS) / (r[1] - UNTEN[name]) * 100; },
      form: function (name) { var r = RAND[name]; return (r[1] - UNTEN[name]) / 9 * 100; }
    };
  };
})();
