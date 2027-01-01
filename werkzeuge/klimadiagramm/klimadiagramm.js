/* Klimadiagramm: ansehen, selbst zeichnen, Ort raten, eigene Werte.
   Messwerte: orte.js. Karten je Monat: bilder/welt-01.webp bis welt-12.webp (tools/klimadiagramm-karten.py).
   Regel im Diagramm: 10 °C entsprechen 20 mm. Über 100 mm ist die Skala gestaucht. */
(function () {
  var O = window.KLIMAORTE, svg = document.getElementById('kl-dia'); if (!svg || !O) return;
  var NS = 'http://www.w3.org/2000/svg';
  var K = ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez'];
  var LANG = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'];
  var SATZ = {
    spitzbergen: 'Insel im Nordmeer. Im Winter geht die Sonne hier fast vier Monate lang nicht auf.',
    jakutsk: 'Stadt in Sibirien. In der Tiefe bleibt der Boden das ganze Jahr gefroren.',
    berlin: 'Flaches Land mit Wäldern und Seen. Das Foto zeigt den Tiergarten im Mai.',
    newyork: 'Großstadt an der Ostküste der USA. Das Foto zeigt den Central Park im Frühling.',
    malaga: 'Hafenstadt am Mittelmeer. Das Foto zeigt die Berge hinter der Stadt Anfang September.',
    tamanrasset: 'Stadt mitten in der Sahara, 1362 m über dem Meer.',
    cayenne: 'Stadt an der Küste von Südamerika. Dahinter beginnt der Regenwald.',
    darwin: 'Hafenstadt im Norden von Australien. Das Foto zeigt das Land östlich der Stadt.',
    alice: 'Stadt in der Mitte von Australien, weit weg vom Meer.',
    perth: 'Großstadt im Südwesten von Australien. Das Foto zeigt den Wald östlich der Stadt.'
  };
  var FOTO = {
    spitzbergen: 'Bernt Rostad, CC BY 2.0', jakutsk: 'Ilya Varlamov, CC BY-SA 3.0. Bergland nordöstlich der Stadt', berlin: 'Daderot, gemeinfrei', newyork: 'Christian David, CC BY-SA 4.0',
    malaga: 'Juan Pablo Olmo, CC BY 2.0', tamanrasset: 'Joachim Himmeröder, CC BY-SA 2.0 DE', cayenne: 'Jonathan Rochet, CC BY-SA 4.0. Saül, im Landesinneren', darwin: 'Dietmar Rabich, CC BY-SA 4.0. Kakadu-Nationalpark', alice: 'ogwen, CC BY-SA 3.0', perth: 'Gnangarra, CC BY 2.5 AU'
  };
  function $(i) { return document.getElementById(i); }
  function komma(x, n) { return x.toFixed(n === undefined ? 1 : n).replace('.', ',').replace('-', '−'); }
  function ort(id) { return O.filter(function (o) { return o.id === id; })[0]; }
  function leer() { var a = []; for (var i = 0; i < 12; i++) a.push(null); return a; }
  function da(a) { return a.filter(function (x) { return x !== null; }); }

  var modus = 'ansehen', wahl = ort('berlin'), neben = null, monat = 6, bis = 12, laeuft = 0, zieh = null, F = null;
  var Z = { n: leer(), t: leer(), gutN: leer(), gutT: leer() }, stift = 'n';
  var E = { ort: '', n: leer(), t: leer(), lage: null };
  try { var alt = JSON.parse(localStorage.getItem('klimadiagramm-eigen')); if (alt && alt.n && alt.t && alt.n.length === 12 && alt.t.length === 12) E = alt; } catch (e) {}
  var R = { reihe: [], nr: 0, falsch: [], gefunden: false, punkte: 0 };

  /* ---- Diagramm ---- */
  function el(t, a, txt, wo) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); if (txt !== undefined) e.textContent = txt; (wo || svg).appendChild(e); return e; }
  function hoch(n) { return n <= 100 ? n / 2 : 50 + (n - 100) / 10; }        /* mm in Kästchenhöhe, gemessen in °C */
  function zurueck(h) { return h <= 50 ? h * 2 : 100 + (h - 50) * 10; }
  function bereich(T, N, luft) {
    var t = da(T), n = da(N).map(hoch), o = Math.max.apply(null, t.concat(n, [0])), u = Math.min.apply(null, t.concat([0]));
    return luft ? { o: Math.max(50, Math.ceil(o / 10) * 10 + 10), u: Math.min(-10, Math.floor(u / 10) * 10 - 10) } : { o: Math.max(30, Math.ceil(o / 10) * 10), u: Math.floor(u / 10) * 10 };
  }
  function werte() { return modus === 'zeichnen' ? Z : modus === 'eigen' ? E : modus === 'raten' ? R.reihe[R.nr] : wahl; }
  function flaeche() {
    var w = werte(), T = modus === 'zeichnen' ? wahl.t : w.t, N = modus === 'zeichnen' ? wahl.n : w.n;
    if (neben && modus === 'ansehen') { T = T.concat(neben.t); N = N.concat(neben.n); }
    var b = Math.max(300, svg.clientWidth || 700), h = Math.max(220, svg.clientHeight || b / 1.42), eng = b < 480, r = zieh ? F.r : bereich(T, N, modus === 'eigen');
    var f = { b: b, h: h, eng: eng, r: r, x0: eng ? 34 : 46, x1: b - (eng ? 36 : 50), y0: 34, y1: h - (eng ? 52 : 62) };
    f.y = function (t) { return f.y1 - (t - r.u) / (r.o - r.u) * (f.y1 - f.y0); };
    f.x = function (i) { return f.x0 + (i + 0.5) * (f.x1 - f.x0) / 12; };
    return f;
  }
  function saeule(x, br, n, kl, g) {
    var h = hoch(n); if (n <= 0) return;
    var u = Math.min(h, 50); el('rect', { x: x, y: F.y(u), width: br, height: F.y(0) - F.y(u), 'class': 'kl-saeule ' + kl }, undefined, g);
    if (h > 50) el('rect', { x: x, y: F.y(h), width: br, height: Math.max(1, F.y(50) - F.y(h) - 2), 'class': 'kl-saeule kl-viel ' + kl }, undefined, g);
  }
  function linie(T, kl, g) {
    var teile = [], akt = [];
    T.forEach(function (v, i) { if (v === null) { if (akt.length > 1) teile.push(akt); akt = []; } else akt.push(F.x(i).toFixed(1) + ',' + F.y(v).toFixed(1)); });
    if (akt.length > 1) teile.push(akt);
    teile.forEach(function (p) { if (kl === 'kl-temp') el('polyline', { points: p.join(' '), 'class': 'kl-hof' }, undefined, g); el('polyline', { points: p.join(' '), 'class': kl }, undefined, g); });
  }
  function zeichne() {
    svg.textContent = ''; F = flaeche(); svg.setAttribute('viewBox', '0 0 ' + F.b + ' ' + F.h);
    var w = werte(), T = w.t.slice(), N = w.n.slice(), sp = (F.x1 - F.x0) / 12, br = Math.min(44, sp * 0.7), i, t;
    var malen = modus === 'zeichnen' || modus === 'eigen';
    /* beim Abspielen wachsen die Monate nacheinander */
    if (bis < 12) for (i = 0; i < 12; i++) { if (i > bis) { T[i] = N[i] = null; } else if (i > bis - 1) { N[i] = N[i] * (bis - i + 1); if (bis - i < 0) T[i] = null; } }
    /* Monat hervorheben */
    el('rect', { x: F.x0 + monat * sp, y: F.y0 - 6, width: sp, height: F.y1 - F.y0 + (F.eng ? 28 : 32), 'class': 'kl-monat' });
    for (t = F.r.u; t <= F.r.o; t += 10) {
      el('line', { x1: F.x0, x2: F.x1, y1: F.y(t), y2: F.y(t), 'class': t === 50 ? 'kl-gitter kl-stufe' : 'kl-gitter' });
      if (t <= 50) el('text', { x: F.x0 - 7, y: F.y(t) + 5, 'text-anchor': 'end', 'class': 'kl-achse kl-warm' }, String(t).replace('-', '−'));
      if (t >= 0) el('text', { x: F.x1 + 7, y: F.y(t) + 5, 'class': 'kl-achse kl-kalt' }, String(zurueck(t)));
    }
    el('text', { x: F.x0 - 7, y: 18, 'text-anchor': 'end', 'class': 'kl-achse kl-warm kl-kopf' }, '°C');
    el('text', { x: F.x1 + 7, y: 18, 'class': 'kl-achse kl-kalt kl-kopf' }, 'mm');
    for (i = 0; i < 12; i++) if (N[i] !== null) saeule(F.x(i) - br / 2, br, N[i], modus === 'zeichnen' && !Z.gutN[i] ? 'kl-offen' : '');
    if (neben && modus === 'ansehen') neben.n.forEach(function (n, j) { if (n > 0) el('rect', { x: F.x(j) - br / 2 - 2, y: F.y(hoch(n)), width: br + 4, height: F.y(0) - F.y(hoch(n)), 'class': 'kl-neben' }); });
    el('line', { x1: F.x0, x2: F.x1, y1: F.y(0), y2: F.y(0), 'class': 'kl-null' });
    if (neben && modus === 'ansehen') linie(neben.t, 'kl-neben kl-neben-t');
    linie(T, 'kl-temp');
    for (i = 0; i < 12; i++) if (T[i] !== null) el('circle', { cx: F.x(i), cy: F.y(T[i]), r: malen ? 7 : 5, 'class': 'kl-punkt' + (modus === 'zeichnen' && !Z.gutT[i] ? ' kl-offen' : '') });
    for (i = 0; i < 12; i++) el('text', { x: F.x(i), y: F.y1 + 19, 'text-anchor': 'middle', 'class': 'kl-name' + (i === monat ? ' kl-jetzt' : '') }, F.eng ? K[i].charAt(0) : K[i]);
    /* feucht oder trocken */
    for (i = 0; i < 12; i++) if (T[i] !== null && w.n[i] !== null && !(modus === 'zeichnen' && !(Z.gutN[i] && Z.gutT[i]))) {
      var tr = w.n[i] < 2 * w.t[i]; el('rect', { x: F.x0 + i * sp + 1, y: F.y1 + (F.eng ? 28 : 32), width: sp - 2, height: F.eng ? 18 : 22, 'class': tr ? 'kl-trocken' : 'kl-feucht' });
    }
    var folge = null; /* zusammenhängende Monate beschriften */
    for (i = 0; i <= 12; i++) {
      var a = i < 12 && T[i] !== null && w.n[i] !== null && !(modus === 'zeichnen' && !(Z.gutN[i] && Z.gutT[i])) ? (w.n[i] < 2 * w.t[i] ? 'arid' : 'humid') : null;
      if (folge && folge.a !== a) { var bb = (i - folge.i) * sp; if (bb > 46) el('text', { x: F.x0 + folge.i * sp + bb / 2, y: F.y1 + (F.eng ? 42 : 48), 'text-anchor': 'middle', 'class': 'kl-lage' }, folge.a); folge = null; }
      if (a && !folge) folge = { a: a, i: i };
    }
    /* großer Wert beim Ziehen und feine Zielhilfe */
    if (zieh && zieh.wert !== null) {
      var y = F.y(zieh.s === 'n' ? hoch(zieh.wert) : zieh.wert), txt = zieh.s === 'n' ? komma(zieh.wert, 0) + ' mm' : komma(zieh.wert) + ' °C', bx = Math.max(F.x0 + 44, Math.min(F.x1 - 44, F.x(zieh.i))), by = Math.max(24, y - 30);
      el('line', { x1: F.x0, x2: F.x1, y1: y, y2: y, 'class': 'kl-hilfe ' + (zieh.s === 'n' ? 'kl-kalt' : 'kl-warm') });
      el('rect', { x: bx - 46, y: by - 19, width: 92, height: 28, rx: 4, 'class': 'kl-schild' }); el('text', { x: bx, y: by + 2, 'text-anchor': 'middle', 'class': 'kl-schildtext' }, txt);
    }
    svg.setAttribute('class', 'kl-dia' + (malen ? ' kl-malen' : ''));
  }

  /* ---- Karte ---- */
  var karte = $('kl-karte'), vorn = $('kl-welt-a'), hinten = $('kl-welt-b'), bildMonat = -1, punkte = {};
  function karteMonat(m) {
    if (m === bildMonat) return; bildMonat = m; var q = 'bilder/welt-' + (m < 9 ? '0' : '') + (m + 1) + '.webp', neu = hinten;
    neu.onload = function () { if (bildMonat !== m) return; neu.style.opacity = 1; vorn.style.opacity = 0; hinten = vorn; vorn = neu; }; neu.src = q;
    $('kl-kartentext').textContent = 'So sieht die Erde im ' + LANG[m] + ' aus.';
  }
  function xy(l) { return [(l[1] + 180) / 3.6, (85 - l[0]) / 1.45]; }
  O.forEach(function (o) {
    var b = document.createElement('button'), p = xy(o.lage); b.type = 'button'; b.className = 'kl-ort' + (o.lage[1] > 120 && o.id !== 'perth' ? ' kl-links' : ''); b.style.left = p[0] + '%'; b.style.top = p[1] + '%';
    b.innerHTML = '<i></i><span>' + o.ort.replace('-Dahlem', '') + '</span>'; b.setAttribute('aria-label', o.ort + ' wählen'); karte.appendChild(b); punkte[o.id] = b;
    b.addEventListener('click', function (e) { if (e.detail === 0) waehle(o); });
  });
  var eigen = document.createElement('div'); eigen.className = 'kl-ort kl-eigen'; eigen.innerHTML = '<i></i>'; karte.appendChild(eigen);
  karte.addEventListener('click', function (e) {
    if (e.detail === 0) return;
    var r = karte.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top, best = null, d = 45;
    if (modus === 'eigen') { E.lage = [85 - y / r.height * 145, x / r.width * 360 - 180]; merken(); alles(); return; }
    O.forEach(function (o) { var p = xy(o.lage), q = Math.sqrt(Math.pow(p[0] / 100 * r.width - x, 2) + Math.pow(p[1] / 100 * r.height - y, 2)); if (q < d) { d = q; best = o; } });
    if (best) waehle(best);
  });
  function waehle(o) { if (modus === 'raten') return tippe(o); if (modus === 'eigen') return; halt(); if (o !== wahl) { wahl = o; if (neben === o) { neben = null; $('kl-neben').value = ''; } frisch(); } $('kl-kenn').hidden = true; $('kl-kenn-knopf').setAttribute('aria-expanded', 'false'); alles(); }

  /* ---- Texte rechts ---- */
  function lage(o) { return o.land + ', ' + Math.round(Math.abs(o.lage[0])) + '° ' + (o.lage[0] < 0 ? 'Süd' : 'Nord') + ', ' + String(o.lage[2]) + ' m über dem Meer'; }
  function kenn(T, N) {
    var mt = 0, sn = 0, tr = 0; T.forEach(function (x, i) { mt += x; sn += N[i]; if (N[i] < 2 * x) tr++; });
    var a = Math.max.apply(null, T), b = Math.min.apply(null, T), c = Math.max.apply(null, N);
    return [['Mittlere Temperatur im Jahr', komma(mt / 12) + ' °C'], ['Niederschlag im ganzen Jahr', komma(sn, 0) + ' mm'], ['Wärmster Monat', LANG[T.indexOf(a)] + ', ' + komma(a) + ' °C'], ['Kältester Monat', LANG[T.indexOf(b)] + ', ' + komma(b) + ' °C'], ['Unterschied dazwischen', komma(a - b) + ' °C'], ['Meister Niederschlag', LANG[N.indexOf(c)] + ', ' + komma(c, 0) + ' mm'], ['Trockene Monate (arid)', String(tr)]];
  }
  function zeile(b, m) { return b.map(function (z) { return '<tr><th scope="row">' + z[0] + '</th><td>' + z[1] + '</td></tr>'; }).join(''); }
  function monatstext(o) { var n = o.n[monat], t = o.t[monat], tr = n < 2 * t; return '<b>' + LANG[monat] + ':</b> ' + komma(t) + ' °C und ' + n + ' mm. ' + (tr ? 'Die Linie liegt über der Säule. Der Monat ist trocken (arid).' : 'Die Säule reicht über die Linie. Der Monat ist feucht (humid).'); }
  function foto(o) {
    $('kl-foto').hidden = !o; if (!o) return; var b = $('kl-foto-bild'), q = 'bilder/' + o.id + '.webp';
    if (b.getAttribute('src') !== q) { b.src = q; b.alt = 'Landschaft bei ' + o.ort; } $('kl-ortname').textContent = o.ort; $('kl-lage').textContent = lage(o); $('kl-satz').textContent = SATZ[o.id]; $('kl-quelle').textContent = 'Foto: ' + FOTO[o.id];
  }
  function tabelle() {
    var h = '', i, m;
    function zelle(i) {
      if (modus === 'zeichnen') return '<th scope="row"' + (i === monat ? ' class="kl-jetzt"' : '') + '>' + K[i] + '</th><td class="' + (Z.gutN[i] ? 'kl-ok' : stift === 'n' ? 'kl-dran' : '') + '">' + wahl.n[i] + '</td><td class="' + (Z.gutT[i] ? 'kl-ok' : stift === 't' ? 'kl-dran' : '') + '">' + komma(wahl.t[i]) + '</td>';
      return '<th scope="row">' + K[i] + '</th><td><input type="text" inputmode="decimal" data-w="n" data-i="' + i + '" aria-label="Niederschlag ' + LANG[i] + ' in mm"></td><td><input type="text" inputmode="text" data-w="t" data-i="' + i + '" aria-label="Temperatur ' + LANG[i] + ' in Grad Celsius"></td>';
    }
    for (i = 0; i < 6; i++) h += '<tr>' + zelle(i) + zelle(i + 6) + '</tr>';
    $('kl-tab-koerper').innerHTML = '<tr><th></th><td>mm</td><td>°C</td><th></th><td>mm</td><td>°C</td></tr>' + h;
    if (modus === 'eigen') { fuelle(); [].forEach.call($('kl-tab-koerper').querySelectorAll('input'), function (f) { f.addEventListener('input', function () { var v = parseFloat(f.value.replace(',', '.').replace('−', '-')), w = f.getAttribute('data-w'), k = +f.getAttribute('data-i'); if (isFinite(v)) { v = w === 'n' ? Math.max(0, Math.min(1000, v)) : Math.max(-60, Math.min(50, v)); } else v = null; E[w][k] = v; monat = k; merken(); zeichne(); regler(); eigenText(); }); }); }
  }
  function fuelle() { [].forEach.call($('kl-tab-koerper').querySelectorAll('input'), function (f) { var v = E[f.getAttribute('data-w')][+f.getAttribute('data-i')]; f.value = v === null ? '' : String(v).replace('.', ','); }); }
  function merken() { try { localStorage.setItem('klimadiagramm-eigen', JSON.stringify(E)); } catch (e) {} }
  function eigenText() {
    var voll = da(E.n).length === 12 && da(E.t).length === 12;
    $('kl-meldung').innerHTML = voll ? 'Dein Diagramm ist fertig. ' + (E.lage ? '' : 'Tippe auf die Karte: Wo liegt dein Ort?') : 'Suche einen Ort im Atlas. Trage die Werte ein oder ziehe sie im Diagramm. ' + (E.lage ? '' : 'Tippe auf die Karte, wo der Ort liegt.');
    $('kl-kenn').hidden = !voll; if (voll) $('kl-kenn-koerper').innerHTML = zeile(kenn(E.t, E.n));
  }
  function regler() { $('kl-zeit').value = monat; $('kl-zeit-wert').textContent = LANG[monat]; karteMonat(monat); }

  /* ---- Selbst zeichnen ---- */
  function frisch() { Z = { n: leer(), t: leer(), gutN: leer(), gutT: leer() }; stift = 'n'; if (modus === 'zeichnen') { monat = 0; meldeStift(); } }
  function offen(g) { for (var i = 0; i < 12; i++) if (!g[i]) return i; return -1; }
  function meldeStift(vor) {
    var m = offen(stift === 'n' ? Z.gutN : Z.gutT), s = vor || '';
    if (offen(Z.gutN) < 0 && offen(Z.gutT) < 0) s += '<b>Fertig.</b> Du hast das Klimadiagramm von ' + wahl.ort + ' gezeichnet. Unten steht, welche Monate feucht (humid) und welche trocken (arid) sind.';
    else if (m >= 0) { monat = m; s += '<b>' + LANG[m] + ':</b> ' + (stift === 'n' ? 'Ziehe die Säule auf ' + wahl.n[m] + ' mm. Lies rechts ab.' : 'Setze den Punkt auf ' + komma(wahl.t[m]) + ' °C. Lies links ab.'); }
    $('kl-meldung').innerHTML = s;
  }
  function stifte() { [].forEach.call(document.querySelectorAll('[data-stift]'), function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-stift') === stift)); }); }
  function pruefe(i, s, v) {
    var ziel = s === 'n' ? wahl.n[i] : wahl.t[i], fein = s === 'n' ? (ziel > 100 ? 15 : 4) : 1.2, gut = s === 'n' ? Z.gutN : Z.gutT;
    if (Math.abs(v - ziel) <= fein) {
      gut[i] = 1; Z[s][i] = ziel; var vor = 'Stimmt. ';
      if (offen(gut) < 0 && offen(s === 'n' ? Z.gutT : Z.gutN) >= 0) { stift = s === 'n' ? 't' : 'n'; vor = s === 'n' ? 'Alle Säulen stehen. Jetzt kommt die Linie für die Temperatur. ' : 'Die Linie ist fertig. Jetzt kommen die Säulen. '; }
      meldeStift(vor);
    } else { gut[i] = null; monat = i; $('kl-meldung').innerHTML = '<b>' + LANG[i] + ':</b> ' + (s === 'n' ? 'Deine Säule steht bei ' + komma(v, 0) + ' mm. Gesucht sind ' + ziel + ' mm.' : 'Dein Punkt steht bei ' + komma(v) + ' °C. Gesucht sind ' + komma(ziel) + ' °C.') + ' Ziehe weiter nach ' + (v > ziel ? 'unten' : 'oben') + '.'; }
  }
  function stelle(e) {
    var r = svg.getBoundingClientRect(), x = (e.clientX - r.left) * F.b / r.width, y = (e.clientY - r.top) * F.h / r.height, t = F.r.u + (F.y1 - y) / (F.y1 - F.y0) * (F.r.o - F.r.u);
    t = Math.max(F.r.u, Math.min(F.r.o, t)); return { i: Math.max(0, Math.min(11, Math.floor((x - F.x0) / (F.x1 - F.x0) * 12))), v: stift === 'n' ? Math.max(0, Math.round(zurueck(Math.max(0, t)))) : Math.round(t * 2) / 2 };
  }
  svg.addEventListener('pointerdown', function (e) {
    var p = stelle(e); if (modus === 'ansehen' || modus === 'raten') { halt(); monat = p.i; alles(); return; }
    if (modus === 'zeichnen' && (stift === 'n' ? Z.gutN : Z.gutT)[p.i]) return;
    zieh = { i: p.i, s: stift, wert: p.v, id: e.pointerId }; try { svg.setPointerCapture(e.pointerId); } catch (f) {}
    werte()[stift][p.i] = p.v; monat = p.i; zeichne(); regler(); e.preventDefault();
  });
  svg.addEventListener('pointermove', function (e) { if (!zieh || e.pointerId !== zieh.id) return; var v = stelle(e).v; if (v === zieh.wert) return; zieh.wert = v; werte()[zieh.s][zieh.i] = v; zeichne(); });
  function los(e) { if (!zieh || e.pointerId !== zieh.id) return; var z = zieh; zieh = null; if (modus === 'zeichnen') pruefe(z.i, z.s, z.wert); else { merken(); fuelle(); } alles(true); }
  svg.addEventListener('pointerup', los); svg.addEventListener('pointercancel', los);
  /* Tastatur: links/rechts Monat, oben/unten Wert, Enter prüft */
  svg.addEventListener('keydown', function (e) {
    var k = e.key; if (['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'Enter'].indexOf(k) < 0) return; e.preventDefault(); halt();
    if (k === 'ArrowLeft' || k === 'ArrowRight') { monat = (monat + (k === 'ArrowLeft' ? 11 : 1)) % 12; alles(true); return; }
    if (modus !== 'zeichnen' && modus !== 'eigen') return; var w = werte(), v = w[stift][monat] || 0;
    if (modus === 'zeichnen' && (stift === 'n' ? Z.gutN : Z.gutT)[monat]) return;
    if (k === 'Enter') { if (modus === 'zeichnen') pruefe(monat, stift, v); } else { v += (k === 'ArrowUp' ? 1 : -1) * (stift === 'n' ? (v > 100 ? 10 : 2) : 0.5); if (stift === 'n') v = Math.max(0, v); w[stift][monat] = v; if (modus === 'eigen') { merken(); fuelle(); } else $('kl-meldung').innerHTML = '<b>' + LANG[monat] + ':</b> ' + (stift === 'n' ? komma(v, 0) + ' mm' : komma(v) + ' °C') + '. Drücke Enter zum Prüfen.'; }
    alles(true);
  });

  /* ---- Ort raten ---- */
  function mischen() { var a = O.slice(), i, j, h; for (i = a.length - 1; i > 0; i--) { j = Math.floor(Math.random() * (i + 1)); h = a[i]; a[i] = a[j]; a[j] = h; } R = { reihe: a, nr: 0, falsch: [], gefunden: false, punkte: 0 }; }
  function tipp(o, z) {
    function warm(q) { return q.t.indexOf(Math.max.apply(null, q.t)); } function sum(q) { return q.n.reduce(function (a, b) { return a + b; }, 0); } function sp(q) { return Math.max.apply(null, q.t) - Math.min.apply(null, q.t); }
    var so = o.lage[0] < 0, sz = z.lage[0] < 0, tm = Math.min.apply(null, z.t), om = Math.min.apply(null, o.t);
    if (so !== sz && sp(z) > 8 && sp(o) > 8) return 'Schau auf die Linie: Im Diagramm ist der ' + LANG[warm(z)] + ' am wärmsten. In ' + o.ort + ' ist es der ' + LANG[warm(o)] + '. Auf der Südhalbkugel ist Sommer, wenn bei uns Winter ist.';
    if (Math.abs(om - tm) > 8) return 'Schau auf den kältesten Monat: Im Diagramm hat er ' + komma(tm) + ' °C. In ' + o.ort + ' ist es im kältesten Monat ' + (om > tm ? 'viel wärmer.' : 'viel kälter.');
    if (Math.max(sum(o), sum(z)) > 1.5 * Math.min(sum(o), sum(z))) return 'Schau auf die Säulen: In ' + o.ort + ' fällt im Jahr viel ' + (sum(o) > sum(z) ? 'mehr' : 'weniger') + ' Niederschlag.';
    var a = Math.max.apply(null, z.t), b = Math.max.apply(null, o.t); if (Math.abs(a - b) > 4) return 'Schau auf den wärmsten Monat: Im Diagramm hat er ' + komma(a) + ' °C. In ' + o.ort + ' sind es ' + komma(b) + ' °C.';
    return 'Schau, in welchen Monaten der meiste Niederschlag fällt. In ' + o.ort + ' ist es anders verteilt.';
  }
  function tippe(o) {
    var z = R.reihe[R.nr]; if (R.gefunden || R.falsch.indexOf(o.id) >= 0) return;
    if (o === z) { R.gefunden = true; if (!R.falsch.length) R.punkte++; $('kl-meldung').innerHTML = '<b>Richtig: ' + z.ort + '.</b> ' + (R.falsch.length ? '' : 'Gleich beim ersten Versuch. '); }
    else { R.falsch.push(o.id); if (R.falsch.length >= 4) { R.gefunden = true; $('kl-meldung').innerHTML = '<b>Es ist ' + z.ort + '.</b> ' + monatstext(z); } else $('kl-meldung').innerHTML = '<b>Nicht ' + o.ort + '.</b> ' + tipp(o, z); }
    alles(true);
  }
  function frage() { $('kl-meldung').innerHTML = '<b>Diagramm ' + (R.nr + 1) + ' von 10:</b> Welcher Ort ist das? Achte auf die Linie, die Säulen und die Monate. Tippe den Ort auf der Karte an.'; }

  /* ---- alles anzeigen ---- */
  function alles(still) {
    zeichne(); regler(); stifte();
    var m = modus, z = m === 'raten' ? R.reihe[R.nr] : null;
    [].forEach.call(document.querySelectorAll('[data-modus]'), function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-modus') === m)); });
    [].forEach.call(document.querySelectorAll('[data-nur]'), function (e) { e.hidden = e.getAttribute('data-nur').split(' ').indexOf(m) < 0; });
    var fertig = m === 'zeichnen' && offen(Z.gutN) < 0 && offen(Z.gutT) < 0, me = $('kl-meldung');
    /* Beim Zeichnen steht der Auftrag direkt über dem Diagramm */
    if (m === 'zeichnen' && me.parentNode !== svg.parentNode) svg.parentNode.insertBefore(me, svg); else if (m !== 'zeichnen' && me.parentNode === svg.parentNode) $('kl-foto').parentNode.insertBefore(me, $('kl-foto'));
    $('kl-titel').textContent = m === 'raten' ? (R.gefunden ? z.ort : 'Welcher Ort?') : m === 'eigen' ? (E.ort || 'Dein Ort') : wahl.ort;
    foto(m === 'raten' ? (R.gefunden ? z : null) : m === 'ansehen' ? wahl : fertig ? wahl : null);
    if (fertig) document.querySelector('.kl-tab').hidden = true;
    if (m === 'ansehen') { $('kl-meldung').innerHTML = monatstext(wahl); $('kl-kenn-koerper').innerHTML = zeile(kenn(wahl.t, wahl.n)); }
    if (m === 'zeichnen' || (m === 'eigen' && !still)) tabelle();
    if (m === 'eigen') { eigenText(); $('kl-eigen-name').value = E.ort; } else if (m !== 'ansehen') $('kl-kenn').hidden = true;
    if (m === 'raten') { $('kl-weiter').hidden = !R.gefunden; $('kl-weiter').textContent = R.nr < 9 ? 'Nächstes Diagramm' : 'Noch einmal von vorn'; $('kl-punkte').textContent = 'Beim ersten Versuch richtig: ' + R.punkte; }
    O.forEach(function (o) { var b = punkte[o.id], k = 'kl-ort' + (/kl-links/.test(b.className) ? ' kl-links' : ''); if (m === 'raten') { if (R.falsch.indexOf(o.id) >= 0) k += ' kl-falsch'; if (R.gefunden && o === z) k += ' kl-an'; } else if (m !== 'eigen' && o === wahl) k += ' kl-an'; b.className = k; b.hidden = m === 'eigen'; });
    eigen.hidden = !(m === 'eigen' && E.lage); if (m === 'eigen' && E.lage) { var p = xy(E.lage); eigen.style.left = p[0] + '%'; eigen.style.top = p[1] + '%'; }
  }
  function halt() { if (laeuft) cancelAnimationFrame(laeuft); laeuft = 0; bis = 12; $('kl-ab').textContent = 'Jahr abspielen'; }
  function spiele() {
    if (laeuft) { halt(); alles(); return; }
    var t0 = null; $('kl-ab').textContent = 'Anhalten';
    laeuft = requestAnimationFrame(function s(t) {
      if (t0 === null) t0 = t; var p = (t - t0) / 1100; if (p >= 12) { halt(); monat = 11; alles(); return; }
      bis = p; var m = Math.min(11, Math.floor(p)); if (m !== monat) { monat = m; alles(); } else zeichne(); laeuft = requestAnimationFrame(s);
    });
  }
  $('kl-ab').addEventListener('click', spiele);
  $('kl-zeit').addEventListener('input', function () { halt(); monat = +this.value; alles(true); });
  [].forEach.call(document.querySelectorAll('[data-modus]'), function (b) { b.addEventListener('click', function () { halt(); modus = b.getAttribute('data-modus'); $('kl-kenn').hidden = true; $('kl-kenn-knopf').setAttribute('aria-expanded', 'false'); if (modus === 'zeichnen') frisch(); if (modus === 'raten') { mischen(); frage(); } if (modus === 'ansehen') monat = 6; if (modus === 'eigen') stift = 'n'; alles(); }); });
  [].forEach.call(document.querySelectorAll('[data-stift]'), function (b) { b.addEventListener('click', function () { stift = b.getAttribute('data-stift'); if (modus === 'zeichnen') meldeStift(); alles(true); }); });
  $('kl-neu').addEventListener('click', function () { if (modus === 'eigen') { E = { ort: '', n: leer(), t: leer(), lage: null }; merken(); } else frisch(); alles(); });
  $('kl-weiter').addEventListener('click', function () { if (R.nr >= 9) mischen(); else { R.nr++; R.falsch = []; R.gefunden = false; } frage(); alles(); });
  $('kl-kenn-knopf').addEventListener('click', function () { var k = $('kl-kenn'); k.hidden = !k.hidden; this.setAttribute('aria-expanded', String(!k.hidden)); });
  $('kl-eigen-name').addEventListener('input', function () { E.ort = this.value; merken(); $('kl-titel').textContent = E.ort || 'Dein Ort'; });
  var nw = $('kl-neben'); O.forEach(function (o) { var p = document.createElement('option'); p.value = o.id; p.textContent = o.ort; nw.appendChild(p); });
  nw.addEventListener('change', function () { neben = ort(nw.value) || null; if (neben === wahl) { neben = null; nw.value = ''; } alles(); });
  var warte; window.addEventListener('resize', function () { clearTimeout(warte); warte = setTimeout(zeichne, 80); });
  alles(); if (document.fonts && document.fonts.ready) document.fonts.ready.then(zeichne);
})();
