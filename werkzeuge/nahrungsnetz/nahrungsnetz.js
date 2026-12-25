/* Nahrungsnetz einer Wiese am Waldrand: Arten antippen, entfernen, vermuten und 30 Jahre zuschauen (ES5, Canvas) */
(function () {
  "use strict";
  function el(id) { return document.getElementById(id); }
  var C = el("nn-bild"); if (!C) return;
  var g = C.getContext("2d"), ORT = "../../assets/garden/bilder/nahrungsnetz/";
  /* Arten: Schlüssel, Name, Spalte, Reihe (0 unten), Art des Lebewesens */
  var A = [
    ["gras", "Gras", 0.5, 0, "pflanze"], ["brennnessel", "Brennnessel", 2.1, 0, "pflanze"], ["eiche", "Eiche", 3.8, 0, "pflanze"], ["pilz", "Hallimasch", 5.3, 0, "zersetzer"],
    ["heuschrecke", "Heuschrecke", 0.2, 1, "tier"], ["reh", "Reh", 1.55, 1, "tier"], ["raupe", "Raupe", 2.8, 1, "tier"], ["blattlaus", "Blattlaus", 4.0, 1, "tier"], ["regenwurm", "Regenwurm", 5.35, 1, "zersetzer"],
    ["maus", "Feldmaus", 0.7, 2, "tier"], ["spinne", "Kreuzspinne", 2.15, 2, "tier"], ["marienkaefer", "Marienkäfer", 3.65, 2, "tier"], ["igel", "Igel", 5.0, 2, "tier"],
    ["fuchs", "Rotfuchs", 1.3, 3, "tier"], ["meise", "Blaumeise", 3.0, 3, "tier"], ["bussard", "Mäusebussard", 4.8, 3, "tier"]];
  /* Wer frisst wen: [Beute, Räuber] */
  var P = [["gras", "heuschrecke"], ["gras", "reh"], ["gras", "maus"], ["brennnessel", "reh"], ["brennnessel", "raupe"], ["brennnessel", "blattlaus"],
    ["eiche", "raupe"], ["eiche", "blattlaus"], ["eiche", "regenwurm"], ["eiche", "pilz"],
    ["blattlaus", "marienkaefer"], ["blattlaus", "spinne"], ["heuschrecke", "spinne"], ["heuschrecke", "igel"], ["heuschrecke", "bussard"],
    ["raupe", "meise"], ["raupe", "igel"], ["spinne", "meise"], ["blattlaus", "meise"], ["regenwurm", "igel"], ["regenwurm", "bussard"],
    ["maus", "fuchs"], ["maus", "bussard"], ["igel", "fuchs"]];
  var TEXT = {
    gras: "Gras wächst mit Licht, Wasser und Kohlenstoffdioxid. Es ist ein Produzent.",
    brennnessel: "Die Brennnessel ist ein Produzent. Viele Raupen fressen nur an ihr.",
    eiche: "Eine alte Eiche ernährt Hunderte Arten: Blätter, Eicheln und totes Holz.",
    pilz: "Der Hallimasch zersetzt totes Holz. So kommen die Stoffe zurück in den Boden.",
    regenwurm: "Der Regenwurm frisst totes Laub. Er ist ein Zersetzer und selbst Beute.",
    heuschrecke: "Die Heuschrecke frisst Gras. Sie ist ein Pflanzenfresser.",
    reh: "Das Reh frisst Gras, Kräuter und junge Blätter. In diesem Netz hat es keinen Feind. In Brandenburg jagt es der Wolf.",
    raupe: "Raupen fressen Blätter. Das Foto zeigt Raupen vom Tagpfauenauge, sie fressen Brennnesseln. Andere Raupen leben an der Eiche.",
    blattlaus: "Blattläuse saugen Saft aus Pflanzen. Sie vermehren sich sehr schnell.",
    maus: "Die Feldmaus frisst Gräser, Kräuter und Samen. Sie ist die wichtigste Beute im Netz.",
    spinne: "Die Kreuzspinne fängt Insekten im Netz. Sie ist ein Fleischfresser.",
    marienkaefer: "Ein Marienkäfer frisst am Tag bis zu 50 Blattläuse.",
    igel: "Der Igel frisst Würmer, Raupen und Insekten.",
    fuchs: "Der Rotfuchs frisst vor allem Mäuse. Er steht am Ende der Nahrungskette.",
    meise: "Die Blaumeise füttert ihre Jungen fast nur mit Raupen.",
    bussard: "Der Mäusebussard sucht Mäuse, Würmer und Insekten auf offenen Flächen."
  };
  var weg = {}, lauf = 0;

  /* --- Modell: Jede Art hat einen Bestand von 100. Beim Start ist alles im Gleichgewicht. */
  var N = {}, FRISST = {}, FEINDE = {}, i, k;
  for (i = 0; i < A.length; i++) { FRISST[A[i][0]] = []; FEINDE[A[i][0]] = []; }
  for (i = 0; i < P.length; i++) { FRISST[P[i][1]].push(P[i][0]); FEINDE[P[i][0]].push(P[i][1]); }
  var e = 0.55, r = 2.4, K = 160, D = 0.7, TEIL = 0.6, AR = {}, sterb = {}, dicht = {}, eile = {}, UMSATZ = 2;
  function art(k) { for (var i = 0; i < A.length; i++) if (A[i][0] === k) return A[i]; }
  /* Gleichgewicht: Jede Art startet bei 100 und bleibt dort, solange nichts fehlt.
     Dazu wird der Nahrungsfluss von unten nach oben verteilt: Was eine Art gewinnt,
     geht zum Teil an ihre Fresser (TEIL), der Rest ist Sterben. Ein Stueck davon
     haengt von der eigenen Dichte ab (Platz, Reviere, Krankheiten), das daempft die Ketten. */
  function gleich() {
    var gewinn = {}, fertig = {}, i, k, s, offen = true, j, teil;
    for (i = 0; i < A.length; i++) { AR[A[i][0]] = {}; gewinn[A[i][0]] = 0; }
    while (offen) {
      offen = false;
      for (i = 0; i < A.length; i++) {
        k = A[i][0]; if (fertig[k]) continue;
        for (j = 0; j < FRISST[k].length; j++) if (!fertig[FRISST[k][j]]) break;
        if (j < FRISST[k].length) { offen = true; continue; }   /* erst die Beute, dann der Fresser */
        if (art(k)[4] === "pflanze") gewinn[k] = r * 100 * (1 - 100 / K);
        else { gewinn[k] = 0; for (j = 0; j < FRISST[k].length; j++) gewinn[k] += e * (AR[k][FRISST[k][j]] || 0) * 10000; }
        fertig[k] = true;
        /* Was von dieser Art weggefressen wird, auf ihre Fresser verteilen */
        if (FEINDE[k].length) {
          teil = (art(k)[4] === "pflanze" ? gewinn[k] : TEIL * gewinn[k]) / FEINDE[k].length;
          for (j = 0; j < FEINDE[k].length; j++) AR[FEINDE[k][j]][k] = teil / 10000;
        }
      }
    }
    for (i = 0; i < A.length; i++) {
      k = A[i][0];
      /* Tempo: Jede Tierart erneuert ihren Bestand gleich schnell (UMSATZ mal im Jahr). Ohne das
         wuerden Tiere weit oben im Netz jahrzehntelang ohne Nahrung ueberleben. Das Gleichgewicht aendert sich nicht. */
      eile[k] = art(k)[4] === "pflanze" ? 1 : UMSATZ * 100 / gewinn[k];
      if (art(k)[4] === "pflanze") { sterb[k] = 0; dicht[k] = 0; continue; }
      s = (FEINDE[k].length ? (1 - TEIL) : 1) * gewinn[k];     /* Rest: Sterben */
      sterb[k] = (1 - D) * s / 100; dicht[k] = D * s / 10000;
    }
  }
  gleich();
  function start() { N = {}; for (var i = 0; i < A.length; i++) N[A[i][0]] = 100; weg = {}; lauf = 0; }
  start();
  function schritt(dt) {
    var neu = {}, i, j, k, x, zu, ab;
    for (i = 0; i < A.length; i++) {
      k = A[i][0]; x = N[k];
      if (weg[k]) { neu[k] = 0; continue; }
      zu = 0; ab = dicht[k] * x * x;
      if (art(k)[4] === "pflanze") zu = r * x * (1 - x / K);
      else for (j = 0; j < FRISST[k].length; j++) zu += e * AR[k][FRISST[k][j]] * N[FRISST[k][j]] * x;
      for (j = 0; j < FEINDE[k].length; j++) ab += AR[FEINDE[k][j]][k] * N[FEINDE[k][j]] * x;
      neu[k] = Math.max(0, x + dt * eile[k] * (zu - ab - sterb[k] * x));
      if (neu[k] < 0.8) neu[k] = 0;
      if (neu[k] > 400) neu[k] = 400;
    }
    N = neu; lauf += dt;
  }

  /* --- 30 Jahre vorausrechnen, dann abspielen oder mit dem Regler ansehen */
  var JAHRE = 30, BAND = [], jahr = 0, ziel = null;
  var VIELE = { gras: "Gras", brennnessel: "Brennnesseln", eiche: "Nahrung an der Eiche", pilz: "Pilze", heuschrecke: "Heuschrecken", reh: "Rehe", raupe: "Raupen", blattlaus: "Blattläuse", regenwurm: "Regenwürmer", maus: "Feldmäuse", spinne: "Spinnen", marienkaefer: "Marienkäfer", igel: "Igel", fuchs: "Füchse", meise: "Blaumeisen", bussard: "Bussarde" };
  function fehlende() { return Object.keys(weg).filter(function (k) { return weg[k]; }); }
  function vorrechnen() {
    var i, j, w = fehlende(); start(); for (i = 0; i < w.length; i++) { weg[w[i]] = true; N[w[i]] = 0; }
    BAND = [N]; for (i = 0; i < 120; i++) { for (j = 0; j < 25; j++) schritt(.01); BAND.push(N); }
    ziel = N; N = BAND[0];
  }
  function beiJahr(j) { var x = j / JAHRE * 120, a = Math.min(119, Math.floor(x)), f = x - a, i, k, n = {}; for (i = 0; i < A.length; i++) { k = A[i][0]; n[k] = BAND[a][k] * (1 - f) + BAND[a + 1][k] * f; } return n; }
  /* Warum aendert sich eine Art? Vergleicht am Ende, was sich staerker geaendert hat: die Nahrung oder die Feinde. */
  function grund(k) {
    var f = 0, d = 0, i, q, b, bn = 0, x = null, xn = 0, auf = ziel[k] > 100;
    for (i = 0; i < FRISST[k].length; i++) { q = FRISST[k][i]; b = AR[k][q] * (ziel[q] - 100) * e; f += b; if ((auf ? b : -b) > bn) { bn = auf ? b : -b; x = q; } }
    var y = null; for (i = 0; i < FEINDE[k].length; i++) { q = FEINDE[k][i]; b = AR[q][k] * (ziel[q] - 100); d += b; if ((auf ? -b : b) > xn) { xn = auf ? -b : b; y = q; } }
    if (auf) return f > -d ? "findet mehr " + (x ? VIELE[x] : "Nahrung") : y ? "wird seltener gefressen: " + (weg[y] ? "keine " : "weniger ") + VIELE[y] : "";
    return -f > d ? "findet " + (x && (weg[x] || !ziel[x]) ? "keine " : "weniger ") + (x ? VIELE[x] : "Nahrung") : y ? "wird öfter gefressen: mehr " + VIELE[y] : "";
  }

  /* --- Zeichnen */
  var B = {}, breit = 0, gewaehlt = null, uhr = null, vorher = 0, laeuft = false, puls = 0, frage = null, RUHIG = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var SP = 6.1, RE = 4, M = { l: 0.55, r: 0.55, o: 0.6, u: 0.55 };
  function px(s) { return (M.l + s - .1) / (SP - .4 + M.l + M.r) * C.width; }
  function py(z) { return C.height - (M.u + z) / (RE - 1 + M.o + M.u) * C.height; }
  function rad() { return C.width / (SP + 1) * 0.35; }
  function gr(k) { return rad() * Math.max(.42, Math.min(1.5, Math.sqrt(N[k] / 100))); }          /* Flaeche des Kreises = Bestand */
  function pfeil(a, b, stark, f, punkte) {
    var x1 = px(a[2]), y1 = py(a[3]), x2 = px(b[2]), y2 = py(b[3]), dx = x2 - x1, dy = y2 - y1, l = Math.sqrt(dx * dx + dy * dy), q1 = gr(a[0]) + 3, q2 = gr(b[0]) + 4, i, t, s; dx /= l; dy /= l; x1 += dx * q1; y1 += dy * q1; x2 -= dx * q2; y2 -= dy * q2;
    s = Math.max(7 * C.width / 900, stark * 2.6); g.strokeStyle = f; g.lineWidth = stark; g.beginPath(); g.moveTo(x1, y1); g.lineTo(x2 - dx * s * .8, y2 - dy * s * .8); g.stroke();
    g.fillStyle = f; g.beginPath(); g.moveTo(x2, y2); g.lineTo(x2 - dx * s - dy * s * 0.55, y2 - dy * s + dx * s * 0.55); g.lineTo(x2 - dx * s + dy * s * 0.55, y2 - dy * s - dx * s * 0.55); g.closePath(); g.fill();
    for (i = 0; i < punkte; i++) { t = (puls * .22 + i / punkte + a[2] * .37) % 1; g.beginPath(); g.arc(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, 3.6 * C.width / 900, 0, 7); g.fill(); }
  }
  function wort(t, x, y, fett, farbe) { var f = C.width / C.clientWidth || 1, h = Math.max(12.5 * f, C.width / 46), w; g.font = (fett ? "700 " : "") + Math.round(h) + "px Andika,Verdana,sans-serif"; g.textAlign = "center"; w = g.measureText(t).width; x = Math.max(w / 2 + 2, Math.min(C.width - w / 2 - 2, x)); g.fillStyle = "rgba(243,245,233,.86)"; g.fillRect(x - w / 2 - 3 * f, y - h * .95, w + 6 * f, h * 1.25); g.fillStyle = farbe || "#0A0F0A"; g.fillText(t, x, y); }
  function male() {
    var i, s, x, y, ra, q, f, a, b, tot, W = C.width / 900, v;
    g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = "#F3F5E9"; g.fillRect(0, 0, C.width, C.height);
    for (i = 0; i < P.length; i++) {
      a = art(P[i][0]); b = art(P[i][1]); q = gewaehlt && (P[i][0] === gewaehlt || P[i][1] === gewaehlt); tot = !N[a[0]] || !N[b[0]]; v = Math.sqrt(N[a[0]] * N[b[0]]) / 100;
      f = tot ? "#D8DACF" : q ? (P[i][1] === gewaehlt ? "#2F6B2F" : "#B3240F") : gewaehlt ? "#B9C0AF" : "#7E8C74"; pfeil(a, b, (tot ? 1.2 : Math.max(1.2, Math.min(5, 2.1 * v)) + (q ? 1.2 : 0)) * W, f, tot || RUHIG ? 0 : Math.max(1, Math.min(5, Math.round(2 * v))));
    }
    for (i = 0; i < A.length; i++) {
      s = A[i]; x = px(s[2]); y = py(s[3]); ra = gr(s[0]); tot = !N[s[0]];
      if (Math.abs(N[s[0]] - 100) > 4) { g.setLineDash([4 * W, 4 * W]); g.lineWidth = 1.5 * W; g.strokeStyle = "#5E6A56"; g.beginPath(); g.arc(x, y, rad(), 0, 7); g.stroke(); g.setLineDash([]); }   /* gestrichelt: so gross war der Bestand am Anfang */
      g.save(); g.beginPath(); g.arc(x, y, ra, 0, 7); g.clip(); if (B[s[0]]) g.drawImage(B[s[0]], x - ra, y - ra, ra * 2, ra * 2); else { g.fillStyle = "#D7DACF"; g.fill(); } if (tot) { g.fillStyle = "rgba(243,245,233,.7)"; g.fillRect(x - ra, y - ra, ra * 2, ra * 2); } g.restore();
      g.lineWidth = (gewaehlt === s[0] ? 6 : 3.4) * W; g.strokeStyle = tot ? "#8A9285" : gewaehlt === s[0] ? "#0A0F0A" : s[4] === "pflanze" ? "#3C6B2F" : s[4] === "zersetzer" ? "#6B4A1F" : "#1F4A8C"; g.beginPath(); g.arc(x, y, ra, 0, 7); g.stroke();
      if (tot) { g.strokeStyle = "#A3240F"; g.lineWidth = 4 * W; g.beginPath(); g.moveTo(x - ra * .7, y - ra * .7); g.lineTo(x + ra * .7, y + ra * .7); g.moveTo(x + ra * .7, y - ra * .7); g.lineTo(x - ra * .7, y + ra * .7); g.stroke(); }
      v = N[s[0]]; wort(s[1] + (tot || C.clientWidth < 440 ? "" : v > 112 ? " ▲" : v < 89 ? " ▼" : ""), x, y - Math.max(ra, rad() * .72) - 7 * W, gewaehlt === s[0], tot ? "#6A7064" : v > 112 ? "#1F5B22" : v < 89 ? "#A3240F" : "#0A0F0A");
    }
  }
  function nach(ev) { var b = C.getBoundingClientRect(), mx = (ev.clientX - b.left) / b.width * C.width, my = (ev.clientY - b.top) / b.height * C.height, i, s, d, best = null, bd = rad() * 1.35; for (i = 0; i < A.length; i++) { s = A[i]; d = Math.sqrt(Math.pow(mx - px(s[2]), 2) + Math.pow(my - py(s[3]), 2)); if (d < bd) { bd = d; best = s[0]; } } return best; }
  /* --- Texte und Knoepfe */
  function liste(L) { var n = [], i; for (i = 0; i < L.length; i++) n.push(art(L[i])[1]); return n.join(", "); }
  function gross(t) { return t.charAt(0).toUpperCase() + t.slice(1); }
  function karte() {
    var k = gewaehlt; el("nn-karte").hidden = !k; el("nn-tipp").hidden = !!k || fehlende().length > 0; if (!k) return;
    el("nn-foto").src = ORT + k + ".webp"; el("nn-name").textContent = art(k)[1]; el("nn-info").textContent = TEXT[k];
    el("nn-frisst").innerHTML = (FRISST[k].length ? "<b class='nn-g'>Frisst:</b> " + liste(FRISST[k]) + "<br>" : "") + (FEINDE[k].length ? "<b class='nn-r'>Wird gefressen von:</b> " + liste(FEINDE[k]) : "<b>Kein Feind in diesem Netz</b>");
    el("nn-weg").textContent = weg[k] ? "Zurückholen" : "Entfernen";
  }
  function prozent(v) { return v === 0 ? "ausgestorben" : v >= 195 ? "mal " + (Math.round(v / 10) / 10 + "").replace(".", ",") : (v > 100 ? "+" : "−") + Math.abs(Math.round(v - 100)) + " %"; }
  function folgen() {
    var w = fehlende(), i, k, L = [], h = "", v;
    el("nn-folge").hidden = !w.length || !!frage; el("nn-zeitfeld").hidden = !w.length || !!frage; el("nn-legende").hidden = !!w.length; el("nn-neu").hidden = !w.length; if (!w.length) return;
    el("nn-was").textContent = "Ohne " + liste(w); el("nn-jahr").textContent = Math.round(jahr) + (Math.round(jahr) === 1 ? " Jahr" : " Jahre");
    for (i = 0; i < A.length; i++) { k = A[i][0]; if (!weg[k] && (Math.abs(ziel[k] - 100) >= 12)) L.push(k); }
    L.sort(function (a, b) { return Math.abs(ziel[b] - 100) - Math.abs(ziel[a] - 100); });
    for (i = 0; i < L.length && i < 8; i++) { k = L[i]; v = N[k]; h += "<li><button type='button' data-art='" + k + "'><b>" + art(k)[1] + "</b><span class='" + (v > 104 ? "nn-g" : v < 96 ? "nn-r" : "") + "'>" + (v > 104 ? "▲ " : v < 96 ? "▼ " : "") + (Math.abs(v - 100) < 4 ? "gleich" : prozent(v)) + "</span><i>" + (jahr > 4 ? grund(k) : "") + "</i></button></li>"; }
    el("nn-liste").innerHTML = h || "<li>Bei den anderen Arten ändert sich wenig.</li>"; el("nn-rest").textContent = L.length > 8 ? "Dazu ändern sich noch " + (L.length - 8) + " Arten: " + liste(L.slice(8)) + "." : "";
  }
  /* --- Erst vermuten: drei Arten, die mit der entfernten Art zu tun haben */
  function stelleFrage() {
    var w = fehlende(), L = [], i, k, h = ""; frage = null; if (!w.length || !el("nn-raten").checked) return;
    for (i = 0; i < A.length; i++) { k = A[i][0]; if (!weg[k] && Math.abs(ziel[k] - 100) >= 15) L.push(k); }
    L.sort(function (a, b) { return Math.abs(ziel[b] - 100) - Math.abs(ziel[a] - 100); }); var auf = L.filter(function (k) { return ziel[k] > 100; }), ab = L.filter(function (k) { return ziel[k] < 100; });
    L = [ab[0], auf[0], ab[1], auf[1], ab[2]].filter(function (k) { return k; }).slice(0, 3); if (!L.length) return; L.sort(function (a, b) { return a < b ? -1 : 1; });
    frage = { L: L, A: {} };
    for (i = 0; i < L.length; i++) h += "<li><span><b>" + art(L[i])[1] + "</b></span><button type='button' class='knopf' data-rate='" + L[i] + "' data-w='1' aria-pressed='false'>wird mehr</button><button type='button' class='knopf' data-rate='" + L[i] + "' data-w='-1' aria-pressed='false'>wird weniger</button></li>";
    el("nn-fragen").innerHTML = h;
  }
  function zeigeFrage() { el("nn-frage").hidden = !frage; if (frage) el("nn-fragekopf").textContent = "Vermute: Was passiert ohne " + liste(fehlende()) + "?"; }
  function urteil() {
    var i, k, r = 0, h = [], ok; if (!frage) return; for (i = 0; i < frage.L.length; i++) { k = frage.L[i]; if (!frage.A[k]) continue; ok = (ziel[k] > 100) === (frage.A[k] > 0); r += ok; h.push((ok ? "✓ " : "✗ ") + art(k)[1]); }
    el("nn-urteil").innerHTML = h.length ? "<b>Deine Vermutung:</b> " + r + " von " + h.length + " richtig (" + h.join(", ") + ")" : "";
  }
  function alles() { karte(); zeigeFrage(); folgen(); el("nn-zeit").value = Math.round(jahr * 10); male(); }
  function geaendert() { jahr = 0; laeuft = false; el("nn-urteil").innerHTML = ""; if (fehlende().length) { vorrechnen(); stelleFrage(); if (!frage) los(); } else { start(); frage = null; } alles(); }
  function los() { if (jahr >= JAHRE) jahr = 0; laeuft = true; el("nn-ab").textContent = "Anhalten"; }
  function halt() { laeuft = false; el("nn-ab").textContent = "Abspielen"; }
  function schalte(k) { if (weg[k]) delete weg[k]; else weg[k] = true; gewaehlt = null; geaendert(); }
  function schleife(t) {
    var dt = Math.min(.1, (t - vorher) / 1000 || 0); vorher = t; uhr = requestAnimationFrame(schleife);
    if (document.hidden) return; puls += dt; if (laeuft) { jahr = Math.min(JAHRE, jahr + dt * 4.5); N = beiJahr(jahr); folgen(); el("nn-zeit").value = Math.round(jahr * 10); if (jahr >= JAHRE) halt(); male(); } else if (!RUHIG) { var b = C.getBoundingClientRect(); if (b.bottom > 0 && b.top < window.innerHeight) male(); }
  }
  C.addEventListener("click", function (ev) { gewaehlt = nach(ev); alles(); });
  C.addEventListener("keydown", function (ev) {
    var i = -1, j; for (j = 0; j < A.length; j++) if (A[j][0] === gewaehlt) i = j;
    if (ev.key === "ArrowRight" || ev.key === "ArrowLeft") { ev.preventDefault(); gewaehlt = A[(i + (ev.key === "ArrowLeft" ? A.length - 1 : 1) + (i < 0 && ev.key === "ArrowLeft" ? 1 : 0)) % A.length][0]; alles(); }
    else if ((ev.key === "Enter" || ev.key === "Delete") && gewaehlt) { ev.preventDefault(); schalte(gewaehlt); }
  });
  el("nn-weg").addEventListener("click", function () { if (gewaehlt) schalte(gewaehlt); });
  el("nn-neu").addEventListener("click", function () { weg = {}; gewaehlt = null; geaendert(); });
  var FALL = { gift: ["heuschrecke", "raupe", "blattlaus", "marienkaefer"], eiche: ["eiche"], fuchs: ["fuchs"], rasen: ["brennnessel", "eiche"] }, fk = document.querySelectorAll("[data-fall]"), i;
  for (i = 0; i < fk.length; i++) fk[i].addEventListener("click", function () { var L = FALL[this.getAttribute("data-fall")], j; weg = {}; for (j = 0; j < L.length; j++) weg[L[j]] = true; gewaehlt = null; geaendert(); });
  el("nn-fragen").addEventListener("click", function (ev) { var b = ev.target, k = b.getAttribute && b.getAttribute("data-rate"), n, j; if (!k) return; frage.A[k] = +b.getAttribute("data-w"); n = b.parentNode.querySelectorAll("button"); for (j = 0; j < n.length; j++) n[j].setAttribute("aria-pressed", n[j] === b ? "true" : "false"); });
  el("nn-los").addEventListener("click", function () { urteil(); frage = null; los(); alles(); });
  el("nn-liste").addEventListener("click", function (ev) { var b = ev.target; while (b && b !== this && !(b.getAttribute && b.getAttribute("data-art"))) b = b.parentNode; if (b && b !== this) { gewaehlt = b.getAttribute("data-art"); alles(); } });
  el("nn-ab").addEventListener("click", function () { if (laeuft) halt(); else los(); });
  el("nn-zeit").addEventListener("input", function () { halt(); jahr = +this.value / 10; N = beiJahr(jahr); alles(); });
  function groesse() { var b = C.clientWidth; if (!b || b === breit) return; breit = b; var d = Math.min(2, window.devicePixelRatio || 1); C.width = Math.round(b * d); C.height = Math.round(C.width * 0.8); male(); }
  window.addEventListener("resize", groesse);
  for (i = 0; i < A.length; i++) (function (k) { var im = new Image(); im.onload = function () { B[k] = im; male(); }; im.src = ORT + k + ".webp"; })(A[i][0]);
  groesse(); alles(); uhr = requestAnimationFrame(schleife);
})();
