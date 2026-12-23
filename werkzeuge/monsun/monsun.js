/* Monsun: Karte von Südasien mit Monatsregler (0 = Anfang Januar bis 12 = Ende Dezember).
   Wind, Regen, Hoch und Tief hängen nur vom Monat ab. Wind und Regen kommen aus Messreihen (wetter.js), die Pfeile laufen mit der Strömung (ES5, für ältere Boards). */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg", T = "#1d2420", K = document.getElementById("mo-karte"), i, j;
  function el(id) { return document.getElementById(id); }
  function zw(t, a, b) { t = (t - a) / (b - a); t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }
  function zufall(n) { var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
  function neu(tag, a, wo) { var e = document.createElementNS(NS, tag), k; for (k in a) e.setAttribute(k, a[k]); wo.appendChild(e); return e; }
  var NAME = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"];
  var REGEN = [1, 0, 1, 0, 16, 506, 769, 472, 356, 82, 9, 3];                       /* Mumbai-Colaba 1991 bis 2020, gerundet */
  var LAND = [14, 18, 23, 29, 33, 33, 31, 30, 30, 26, 21, 16], MEER = [26, 26, 27, 29, 30, 29, 28, 27, 28, 28, 28, 27];
  /* Kartenmaße: 1600 x 1665 Einheiten, 1 Einheit = 2,3125 km, Mitte bei 80 Grad Ost und 20 Grad Nord */
  var F = 1600 / 3700, B = 1600, H = 1665;
  var t = .5, uhr = 0, laeuft = false, letzte = 0, ruhig = window.matchMedia && matchMedia("(prefers-reduced-motion:reduce)").matches;

  function sommer(t) { return zw(t, 4.4, 5.6) * (1 - zw(t, 8.7, 10)); }              /* 0 bis 1 */
  function winter(t) { return 1 - zw(t, 2, 3.8) + zw(t, 9.7, 11); }
  /* Wetterdaten: ERA5, Mittel 1990 bis 2019, 24 Halbmonate (wetter.js) */
  var D = window.MONSUN_WETTER, RB = D.rb, RH = D.rh, WB = D.wb, WH = D.wh;
  function bytes(s) { var r = atob(s), a = new Uint8Array(r.length), i; for (i = 0; i < r.length; i++) a[i] = r.charCodeAt(i); return a; }
  var DR = bytes(D.r), DU = bytes(D.u), DV = bytes(D.v), R = new Float32Array(RB * RH), U = new Float32Array(WB * WH), V = new Float32Array(WB * WH), feldT = -1;
  /* Felder für den Zeitpunkt t zwischen zwei Halbmonaten mischen */
  function felder() {
    if (feldT === t) return; feldT = t;
    var q = t * 2 - .5, a = Math.floor(q), f = q - a, A = (a + 24) % 24, C = (a + 25) % 24, i, x, y, n = RB * RH, m = WB * WH;
    for (i = 0; i < n; i++) { x = DR[A * n + i] / 255; y = DR[C * n + i] / 255; R[i] = 60 * (x * x * (1 - f) + y * y * f); }
    for (i = 0; i < m; i++) { U[i] = ((DU[A * m + i] * (1 - f) + DU[C * m + i] * f) - 128) / 8; V[i] = -((DV[A * m + i] * (1 - f) + DV[C * m + i] * f) - 128) / 8; }
    regenbild();
  }
  function feld(F, b, h, x, y) {
    x = x / B * b - .5; y = y / H * h - .5; x = x < 0 ? 0 : x > b - 1.001 ? b - 1.001 : x; y = y < 0 ? 0 : y > h - 1.001 ? h - 1.001 : y;
    var i = x | 0, j = y | 0, u = x - i, v = y - j, k = j * b + i; return (F[k] * (1 - u) + F[k + 1] * u) * (1 - v) + (F[k + b] * (1 - u) + F[k + b + 1] * u) * v;
  }
  /* Himmel: Wolken aus Rauschen, die mit dem gemessenen Wind ziehen. Wo mehr Regen fällt, sind sie dichter (WebGL). */
  var HC = el("mo-himmel"), gl = null, P, uZ, tFeld, tRau, FP = new Uint8Array(RB * RH * 4), warm = 0;
  try { gl = HC.getContext("webgl", { alpha: true, premultipliedAlpha: true, preserveDrawingBuffer: false }) || HC.getContext("experimental-webgl"); } catch (e) { gl = null; }
  function schluessel(typ, q) { var h = gl.createShader(typ); gl.shaderSource(h, q); gl.compileShader(h); return gl.getShaderParameter(h, gl.COMPILE_STATUS) ? h : null; }
  function textur(n, b, h, d, art, wdh) {
    var x = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + n); gl.bindTexture(gl.TEXTURE_2D, x); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, wdh ? gl.REPEAT : gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, wdh ? gl.REPEAT : gl.CLAMP_TO_EDGE);
    if (d) gl.texImage2D(gl.TEXTURE_2D, 0, art, b, h, 0, art, gl.UNSIGNED_BYTE, d); return x;
  }
  function himmelbau() {
    var vs = schluessel(gl.VERTEX_SHADER, "attribute vec2 a;varying vec2 q;void main(){q=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}");
    var fs = schluessel(gl.FRAGMENT_SHADER, [
      "precision highp float;varying vec2 q;uniform sampler2D F,N;uniform float z;",
      "float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*texture2D(N,p).r;p=p*2.03+vec2(.37,.11);a*=.5;}return s*1.032;}",
      /* zwei Phasen überblenden, damit die Wolken endlos mit dem Wind ziehen */
      "float wo(vec2 p,vec2 w,float skal){float r=z*.085;float a=fract(r),b=fract(r+.5);float g=abs(a*2.-1.);",
      "vec2 v=w*.115;return mix(fb((p-v*a)*skal+floor(r)*vec2(.31,.17)),fb((p-v*b)*skal+floor(r+.5)*vec2(.23,.41)+.5),g);}",
      "void main(){vec4 f=texture2D(F,q);float re=f.r*f.r*40.;vec2 w=(f.gb*255.-128.)/60.;",
      "float n=wo(q,w,2.1),m=wo(q+vec2(-.007,-.009),w,2.1),k=wo(q,w,6.3);n=n*.78+k*.22;",
      "float dichte=smoothstep(.6,10.,re);float sch=mix(.86,.335,dichte);",
      "float c=smoothstep(sch,sch+.20,n)*smoothstep(.25,2.2,re);float cs=smoothstep(sch,sch+.26,m*.78+k*.22)*smoothstep(.25,2.2,re);",
      /* Licht von links oben: Rand hell, dichte Mitte grau und blau */
      "float li=clamp(.80+(n-m)*5.5,0.,1.);float dick=smoothstep(sch+.08,sch+.42,n)*dichte;",
      "vec3 far=mix(vec3(.985,.99,1.),vec3(.36,.45,.57),dick*.92)*mix(.80,1.05,li);",
      "float al=c*mix(.62,.86,dichte);float veil=smoothstep(2.5,20.,re)*.40;",
      "vec3 vf=vec3(.13,.27,.47);float sa=cs*.20;",
      "vec4 o=vec4(vf*veil,veil);o=vec4(vec3(.05,.09,.16)*sa,sa)+o*(1.-sa);o=vec4(far*al,al)+o*(1.-al);gl_FragColor=o;}"].join("\n"));
    if (!vs || !fs) return false;
    P = gl.createProgram(); gl.attachShader(P, vs); gl.attachShader(P, fs); gl.linkProgram(P); if (!gl.getProgramParameter(P, gl.LINK_STATUS)) return false; gl.useProgram(P);
    var bu = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, bu); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW); var at = gl.getAttribLocation(P, "a"); gl.enableVertexAttribArray(at); gl.vertexAttribPointer(at, 2, gl.FLOAT, false, 0, 0);
    uZ = gl.getUniformLocation(P, "z"); gl.uniform1i(gl.getUniformLocation(P, "F"), 0); gl.uniform1i(gl.getUniformLocation(P, "N"), 1);
    /* kachelbares Rauschen */
    var n = 256, d = new Uint8Array(n * n), g = 16, i, j, x, y, u, v, r = function (a, b) { return zufall((a % g) + (b % g) * g + 3000); };
    for (j = 0; j < n; j++) for (i = 0; i < n; i++) { x = i / n * g; y = j / n * g; u = x - (x | 0); v = y - (y | 0); u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); x |= 0; y |= 0; d[j * n + i] = 255 * ((r(x, y) * (1 - u) + r(x + 1, y) * u) * (1 - v) + (r(x, y + 1) * (1 - u) + r(x + 1, y + 1) * u) * v); }
    tFeld = textur(0, RB, RH, null, gl.RGBA, false); tRau = textur(1, n, n, d, gl.LUMINANCE, true); return true;
  }
  if (gl && !himmelbau()) gl = null;
  HC.addEventListener("webglcontextlost", function (e) { e.preventDefault(); gl = null; HC.style.display = "none"; RI = rx.createImageData(RB, RH); regenbild(); });
  /* Ohne WebGL: eine ruhige blaue Regenfläche */
  var RC = document.createElement("canvas"), rx, RI; RC.width = RB; RC.height = RH; rx = RC.getContext("2d"); RI = rx.createImageData(RB, RH); if (!gl) HC.style.display = "none";
  function regenbild() {
    var i, j, p, r, a, k, x, y;
    if (gl) {
      for (j = 0; j < RH; j++) for (i = 0; i < RB; i++) { k = (j * RB + i) * 4; x = (i + .5) / RB * B; y = (j + .5) / RH * H; FP[k] = Math.min(255, Math.sqrt(R[k / 4] / 40) * 255); FP[k + 1] = 128 + feld(U, WB, WH, x, y) * 8; FP[k + 2] = 128 + feld(V, WB, WH, x, y) * 8; FP[k + 3] = 255; }
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tFeld); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, RB, RH, 0, gl.RGBA, gl.UNSIGNED_BYTE, FP); return;
    }
    for (i = 0, p = RI.data; i < R.length; i++) { r = R[i]; a = r < 1.5 ? 0 : Math.min(1, Math.sqrt((r - 1.5) / 24)); k = i * 4; p[k] = 74 - 52 * a; p[k + 1] = 128 - 72 * a; p[k + 2] = 178 - 58 * a; p[k + 3] = 205 * Math.min(1, a * 1.15); }
    rx.putImageData(RI, 0, 0);
  }
  function halton(n, b) { var f = 1, r = 0; while (n > 0) { f /= b; r += f * (n % b); n = Math.floor(n / b); } return r; }
  /* Regen: feine Fäden unter den dichtesten Wolken */
  var TR = []; for (i = 1; i <= 1100; i++) TR.push({ x: halton(i, 2) * B, y: halton(i, 3) * H, s: zufall(i), z: zufall(i + 5000) });
  /* Windlinien: viele feine Spuren und wenige große Pfeile. Jede folgt der Strömung ein Stück und blendet weich ein und aus. */
  var PF = [], FEIN = 520, GROSS = 34; for (i = 1; i <= FEIN + GROSS; i++) PF.push({ n: i, gross: i > FEIN, z: zufall(i + 900), d: i > FEIN ? 6.5 + zufall(i + 300) * 2 : 4.2 + zufall(i + 300) * 3, lauf: -1, w: null });
  var CV = el("mo-wetter"), cx = CV.getContext("2d"), breit = 0, SCH = 30, stufe = 0;
  function masse(neu) {
    var b = K.getBoundingClientRect().width, w = Math.round(Math.min(1600, b * Math.min(2, window.devicePixelRatio || 1))), g = Math.min([900, 560, 360, 260][stufe], w);
    if (w && (w !== CV.width || neu === true)) { CV.width = w; CV.height = Math.round(w * H / B); HC.width = g; HC.height = Math.round(g * H / B); } breit = b;
  }
  masse(); window.addEventListener("resize", function () { masse(); malen(); });
  function bahn(p, m, versatz) {                                    /* Weg eines Teilchens: Punkte in gleichen Zeitschritten */
    var n = (p.gross ? (p.n - FEIN) : p.n) + m * (p.gross ? 37 : 523), x = (halton(n % 9973 + 1, 2) * 1.1 - .05) * B, y = (halton(n % 9973 + 1, 3) * 1.1 - .05) * H, o = [x, y], j, dt = p.gross ? 3.0 : 2.6, u, v, a, b;
    for (j = 0; j < SCH * 2; j++) { u = feld(U, WB, WH, x, y); v = feld(V, WB, WH, x, y); a = feld(U, WB, WH, x + u * dt / 2, y + v * dt / 2); b = feld(V, WB, WH, x + u * dt / 2, y + v * dt / 2); x += a * dt; y += b * dt; o.push(x, y); }
    return o;
  }
  function malen() {
    felder(); if (!CV.width) return;
    if (gl) { gl.viewport(0, 0, HC.width, HC.height); gl.uniform1f(uZ, (ruhig ? 3 : uhr) + 40); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); }
    var k = breit < 560 ? 1.7 : 1, i, j, p, q, m, o, a, e, st, si, x, y, dx, dy, l, w, nx, ny, li, re, fe = k > 1 || stufe > 1 ? 200 : FEIN, gr = k > 1 ? 15 : GROSS;
    cx.setTransform(CV.width / B, 0, 0, CV.width / B, 0, 0); cx.clearRect(0, 0, B, H); if (!gl) { cx.imageSmoothingEnabled = true; cx.drawImage(RC, 0, 0, B, H); }
    cx.lineCap = "round"; cx.lineJoin = "round"; cx.strokeStyle = "#0F2F55"; cx.lineWidth = 1.5 * k; cx.globalAlpha = .42; cx.beginPath();
    for (i = 0; i < TR.length / (k > 1 ? 2.4 : 1); i++) { p = TR[i]; if (feld(R, RB, RH, p.x, p.y) < 5 + p.s * 22) continue; q = ruhig ? .5 : (p.z + uhr * (1.3 + p.s * .5)) % 1; x = p.x - q * 12 * k; y = p.y + q * 44 * k; cx.moveTo(x, y); cx.lineTo(x - 5 * k, y + 19 * k); }
    cx.stroke();
    for (i = 0; i < PF.length; i++) {
      p = PF[i]; if (p.gross ? i - FEIN >= gr : i >= fe) continue;
      q = p.z + uhr / p.d; m = Math.floor(q); q = ruhig ? .6 : q - m;
      if (p.lauf !== m || p.t !== feldT) { p.lauf = m; p.t = feldT; p.w = bahn(p, m); }
      o = p.w; var laenge = p.gross ? 24 : 16, kopf = q * (SCH * 2 - 1), schw = Math.max(0, kopf - laenge); if (kopf - schw < 2) continue;
      function an(f) { var g = Math.min(SCH * 2 - 1, Math.floor(f)), h = f - g; return [o[g * 2] * (1 - h) + o[g * 2 + 2] * h, o[g * 2 + 1] * (1 - h) + o[g * 2 + 3] * h]; }
      e = an(kopf); a = an(Math.max(0, kopf - 1.2)); dx = (e[0] - a[0]) / 1.2; dy = (e[1] - a[1]) / 1.2; st = Math.sqrt(dx * dx + dy * dy); if (st < (p.gross ? 3 : 1.6)) continue;
      si = zw(q, 0, .22) * (1 - zw(q, .80, 1)) * Math.min(1, (st - 1.6) / 4);
      if (!p.gross) {
        /* feine Spur: hinten dünn und durchsichtig, vorn kräftig */
        for (j = 0; j < 4; j++) { cx.beginPath(); x = an(schw + (kopf - schw) * j / 4); cx.moveTo(x[0], x[1]); for (l = 1; l <= 4; l++) { x = an(schw + (kopf - schw) * (j + l / 4) / 4); cx.lineTo(x[0], x[1]); } cx.globalAlpha = si * (.10 + .17 * j); cx.lineWidth = (1.1 + .45 * j) * k; cx.strokeStyle = "#12283A"; cx.stroke(); }
      } else {
        /* großer Pfeil: läuft hinten spitz aus */
        li = []; re = []; var bw = (4.2 + Math.min(5, st * .16)) * k, kl = bw * 4.4, nK = 14, weg = 0, vor = e, pk = [e];
        for (j = 1; j <= nK; j++) { x = an(kopf - (kopf - schw) * j / nK); weg += Math.sqrt((x[0] - vor[0]) * (x[0] - vor[0]) + (x[1] - vor[1]) * (x[1] - vor[1])); vor = x; pk.push(x); }
        if (weg < kl * 1.7) continue;
        var s2 = 0, hx = 0, hy = 0, da = false;
        for (j = 1; j <= nK; j++) {
          nx = pk[j - 1][0] - pk[j][0]; ny = pk[j - 1][1] - pk[j][1]; l = Math.sqrt(nx * nx + ny * ny) || 1; s2 += l; if (s2 < kl * .8) continue; nx /= l; ny /= l;
          w = bw * (1 - (s2 - kl * .8) / (weg - kl * .8) * .96); if (!da) { da = true; hx = nx; hy = ny; a = pk[j]; re.push([a[0] - ny * bw * 2.5 - nx * bw * .9, a[1] + nx * bw * 2.5 - ny * bw * .9]); li.push([a[0] + ny * bw * 2.5 - nx * bw * .9, a[1] - nx * bw * 2.5 - ny * bw * .9]); }
          li.push([pk[j][0] + ny * w, pk[j][1] - nx * w]); re.push([pk[j][0] - ny * w, pk[j][1] + nx * w]);
        }
        if (li.length < 3) continue;
        cx.beginPath(); cx.moveTo(e[0], e[1]); for (j = 0; j < li.length; j++) cx.lineTo(li[j][0], li[j][1]); for (j = re.length - 1; j >= 0; j--) cx.lineTo(re[j][0], re[j][1]); cx.closePath();
        cx.globalAlpha = si; cx.strokeStyle = "rgba(255,255,255,.92)"; cx.lineWidth = 5 * k; cx.stroke(); cx.fillStyle = "#12283A"; cx.fill();
      }
    }
    cx.globalAlpha = 1;
  }
  function wert(L) { var q = t - .5, a = Math.floor(q), f = q - a; return L[(a + 12) % 12] * (1 - f) + L[(a + 13) % 12] * f; }
  /* Balken für Mumbai */
  var gB = el("mo-balken"), BA = [];
  for (i = 0; i < 12; i++) { var bh = Math.max(2, REGEN[i] * .3); BA.push(neu("rect", { x: 66 + i * 43, y: 262 - bh, width: 31, height: bh, stroke: T, "stroke-width": 2 }, gB)); neu("text", { x: 81.5 + i * 43, y: 294, "text-anchor": "middle" }, gB).textContent = NAME[i].charAt(0); }

  function zeichne() {
    var m = Math.min(11, Math.floor(t)), s = sommer(t), w = winter(t), l = Math.round(wert(LAND)), me = Math.round(wert(MEER)), x;
    if (t === 0 || t === 12) { l = 15; me = 27; }
    el("mo-gruen").style.opacity = ((zw(t, 5.2, 7) * (1 - .55 * zw(t, 9.6, 11.8)) + .45 * (1 - zw(t, 0, 2.6))).toFixed(2));
    el("mo-sw").setAttribute("opacity", s.toFixed(2)); el("mo-wi").setAttribute("opacity", w.toFixed(2));
    BA.forEach(function (b, i) { b.setAttribute("fill", i === m ? "#123F73" : "#9CC3D8"); });
    if (s > .5) x = t < 6 ? "Das Land ist heiß. Über dem Land liegt ein Tief. Feuchte Luft weht vom Meer zum Land. Der Regen zieht von Süden nach Norden." : "Sommermonsun: Der Wind kommt aus Südwesten vom Meer. Er bringt viel Regen.";
    else if (w > .5) x = "Wintermonsun: Das Land ist kühler als das Meer. Über dem Land liegt ein Hoch. Trockene Luft weht zum Meer.";
    else if (t < 6) x = "Das Land heizt sich auf. Der Wind ist schwach. Alle warten auf den Regen.";
    else x = "Das Land kühlt ab. Der Regen zieht sich nach Süden zurück. Der Wind dreht sich.";
    if (el("mo-text").textContent !== x) el("mo-text").textContent = x;
    if (el("mo-monat").textContent !== NAME[m]) el("mo-monat").textContent = NAME[m];
    el("mo-to").textContent = NAME[m]; el("mo-land").textContent = l + " °C"; el("mo-meer").textContent = me + " °C"; el("mo-mm").textContent = REGEN[m] + " mm"; el("mo-t").value = t; malen();
  }
  /* Langsame Geräte: Himmel gröber rechnen, dann weniger feine Linien */
  var lang = 0, zahl = 0;
  function takt(dt) { lang += dt; if (++zahl < 24) return; if (lang / zahl > .062 && stufe < 3) { stufe++; masse(true); } lang = zahl = 0; }
  function bild(z) {
    if (z - letzte < 30) { requestAnimationFrame(bild); return; }      /* höchstens 30 Bilder je Sekunde */
    var dt = Math.min(.1, (z - letzte) / 1000); letzte = z; uhr += dt; if (sichtbar) takt(dt);
    if (laeuft) { t += dt * .55; if (t >= 12) { t = 12; stopp(); } zeichne(); }
    else if (!ruhig && sichtbar) malen();
    requestAnimationFrame(bild);
  }
  var sichtbar = true; if (window.IntersectionObserver) new IntersectionObserver(function (e) { sichtbar = e[e.length - 1].isIntersecting; }).observe(K);
  function stopp() { laeuft = false; el("mo-los").textContent = "Abspielen"; }
  el("mo-los").addEventListener("click", function () { if (laeuft) { stopp(); return; } if (t >= 12) t = 0; laeuft = true; this.textContent = "Anhalten"; });
  el("mo-t").addEventListener("input", function () { t = parseFloat(this.value); stopp(); zeichne(); });
  zeichne(); requestAnimationFrame(function (z) { letzte = z; bild(z); });
})();
