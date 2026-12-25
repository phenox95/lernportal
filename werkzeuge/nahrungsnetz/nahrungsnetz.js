/* Nahrungsnetz einer Wiese am Waldrand: Art antippen, Art verschwinden lassen (ES5, Canvas) */
(function () {
  "use strict";
  function el(id) { return document.getElementById(id); }
  var C = el("nn-bild"); if (!C) return;
  var g = C.getContext("2d"), ORT = "../../assets/garden/bilder/nahrungsnetz/";
  /* Arten: Schlüssel, Name, Spalte, Reihe (0 unten), Art des Lebewesens */
  var A = [
    ["gras", "Gras", 0.5, 0, "pflanze"], ["brennnessel", "Brennnessel", 2.1, 0, "pflanze"], ["eiche", "Eiche", 3.8, 0, "pflanze"], ["pilz", "Hallimasch", 5.3, 0, "zersetzer"],
    ["heuschrecke", "Heuschrecke", 0.2, 1, "tier"], ["reh", "Reh", 1.4, 1, "tier"], ["raupe", "Raupe", 2.6, 1, "tier"], ["blattlaus", "Blattlaus", 3.7, 1, "tier"], ["regenwurm", "Regenwurm", 5.3, 1, "zersetzer"],
    ["maus", "Feldmaus", 0.9, 2, "tier"], ["spinne", "Kreuzspinne", 2.3, 2, "tier"], ["marienkaefer", "Marienkäfer", 3.6, 2, "tier"], ["igel", "Igel", 4.9, 2, "tier"],
    ["fuchs", "Rotfuchs", 1.8, 3, "tier"], ["meise", "Blaumeise", 3.2, 3, "tier"], ["bussard", "Mäusebussard", 4.6, 3, "tier"]];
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
  var B = {}, fehlen = 0, breit = 0, gewaehlt = null, weg = {}, lauf = 0, uhr = null, vorher = 0;

  /* --- Modell: Jede Art hat einen Bestand von 100. Beim Start ist alles im Gleichgewicht. */
  var N = {}, N0 = {}, FRISST = {}, FEINDE = {}, i, k;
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
  function start() { N = {}; for (var i = 0; i < A.length; i++) N[A[i][0]] = 100; N0 = {}; weg = {}; lauf = 0; }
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

  /* --- Zeichnen */
  var SP = 6.4, RE = 4, M = { l: 0.5, r: 0.5, o: 0.45, u: 0.5 };
  function px(s) { return (M.l + s) / (SP + M.l + M.r) * C.width; }
  function py(z) { return C.height - (M.u + z) / (RE - 1 + M.o + M.u) * C.height; }
  function rad() { return C.width / (SP + 1) * 0.34; }
  function pfeil(x1, y1, x2, y2, stark, f) {
    var dx = x2 - x1, dy = y2 - y1, l = Math.sqrt(dx * dx + dy * dy), q = rad() + 3; if (!l) return;
    dx /= l; dy /= l; x1 += dx * q; y1 += dy * q; x2 -= dx * q; y2 -= dy * q;
    g.strokeStyle = f; g.lineWidth = stark; g.beginPath(); g.moveTo(x1, y1); g.lineTo(x2, y2); g.stroke();
    var s = stark * 2.6; g.fillStyle = f; g.beginPath(); g.moveTo(x2, y2); g.lineTo(x2 - dx * s - dy * s * 0.55, y2 - dy * s + dx * s * 0.55); g.lineTo(x2 - dx * s + dy * s * 0.55, y2 - dy * s - dx * s * 0.55); g.closePath(); g.fill();
  }
  function wort(t, x, y, aus, fett, farbe, gr) { g.font = (fett ? "700 " : "") + Math.round(C.width / 900 * (gr || 20)) + "px Andika,Verdana,sans-serif"; g.textAlign = aus || "center"; g.fillStyle = farbe || "#0A0F0A"; g.fillText(t, x, y); }
  function male() {
    var i, s, x, y, ra = rad(), q, f;
    g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = "#F3F5E9"; g.fillRect(0, 0, C.width, C.height);
    for (i = 0; i < P.length; i++) {
      var be = art(P[i][0]), ra_ = art(P[i][1]); if (!be || !ra_) continue;
      q = gewaehlt && (P[i][0] === gewaehlt || P[i][1] === gewaehlt);
      f = weg[P[i][0]] || weg[P[i][1]] ? "#C9CCC2" : q ? "#B3240F" : "#7E8C74";
      pfeil(px(be[2]), py(be[3]), px(ra_[2]), py(ra_[3]), (q ? 3.4 : 2) * C.width / 900, f);
    }
    for (i = 0; i < A.length; i++) {
      s = A[i]; x = px(s[2]); y = py(s[3]); var bild = B[s[0]], tot = weg[s[0]];
      g.save(); g.beginPath(); g.arc(x, y, ra, 0, 7); g.closePath(); g.clip();
      if (bild) g.drawImage(bild, x - ra, y - ra, ra * 2, ra * 2); else { g.fillStyle = "#D7DACF"; g.fill(); }
      if (tot) { g.fillStyle = "rgba(243,245,233,.72)"; g.fillRect(x - ra, y - ra, ra * 2, ra * 2); }
      g.restore();
      g.lineWidth = (gewaehlt === s[0] ? 6 : 3) * C.width / 900; g.strokeStyle = tot ? "#9AA396" : gewaehlt === s[0] ? "#B3240F" : s[4] === "pflanze" ? "#3C6B2F" : s[4] === "zersetzer" ? "#6B4A1F" : "#1F4A8C";
      g.beginPath(); g.arc(x, y, ra, 0, 7); g.stroke();
      if (N0[s[0]] !== undefined && !tot) {               /* Veränderung als Balken */
        var v = N[s[0]] / 100, b = ra * 1.5, h = ra * 0.22, w2 = Math.max(-1, Math.min(1, (v - 1))) * b / 2;
        g.fillStyle = "#E6E8DE"; g.fillRect(x - b / 2, y + ra + h * 0.5, b, h); g.fillStyle = w2 < 0 ? "#B3240F" : "#2F6B2F";
        g.fillRect(x + (w2 < 0 ? w2 : 0), y + ra + h * 0.5, Math.abs(w2), h); g.fillStyle = "#0A0F0A"; g.fillRect(x - 1, y + ra + h * 0.5, 2, h);
      }
      wort(s[1], x, y - ra - 6 * C.width / 900, "center", gewaehlt === s[0], tot ? "#6E7468" : "#0A0F0A");
    }
    wort("Der Pfeil zeigt, wohin die Nahrung geht: von der Beute zum Fresser.", C.width / 2, C.height - 6 * C.width / 900, "center", false, "#4A5147", 17);
  }
  function klick(ev) {
    var b = C.getBoundingClientRect(), mx = (ev.clientX - b.left) / b.width * C.width, my = (ev.clientY - b.top) / b.height * C.height, i, s, ra = rad();
    for (i = 0; i < A.length; i++) { s = A[i]; if (Math.pow(mx - px(s[2]), 2) + Math.pow(my - py(s[3]), 2) < ra * ra) { waehle(s[0]); return; } }
    gewaehlt = null; zeige(); male();
  }
  function liste(L) { var n = [], i; for (i = 0; i < L.length; i++) n.push(art(L[i])[1]); return n.join(", "); }
  function zeige() {
    var t = "Tippe ein Tier oder eine Pflanze an. Dann siehst du, wer wen frisst.";
    if (gewaehlt) {
      t = "<b>" + art(gewaehlt)[1] + ":</b> " + TEXT[gewaehlt];
      if (FRISST[gewaehlt].length) t += "<br><b>Frisst:</b> " + liste(FRISST[gewaehlt]);
      if (FEINDE[gewaehlt].length) t += "<br><b>Wird gefressen von:</b> " + liste(FEINDE[gewaehlt]);
    }
    el("nn-text").innerHTML = t; el("nn-weg").hidden = !gewaehlt;
    if (gewaehlt) el("nn-weg").textContent = (weg[gewaehlt] ? "" : art(gewaehlt)[1] + " verschwinden lassen");
  }
  function waehle(k) { gewaehlt = k; zeige(); male(); }
  function folge() {
    var i, k, v, auf = [], ab = [], tot = [];
    for (i = 0; i < A.length; i++) {
      k = A[i][0]; if (weg[k]) continue; v = N[k] / 100;
      if (N[k] === 0) tot.push(art(k)[1]); else if (v > 1.25) auf.push(art(k)[1] + " (mal " + (Math.round(v * 10) / 10 + "").replace(".", ",") + ")");
      else if (v < 0.8) ab.push(art(k)[1] + " (auf " + Math.round(v * 100) + " Prozent)");
    }
    var t = "<b>Nach " + Math.round(lauf) + " Jahren ohne " + liste(Object.keys(weg)) + ":</b>";
    t += auf.length ? "<br><b>Mehr geworden:</b> " + auf.join(", ") : "";
    t += ab.length ? "<br><b>Weniger geworden:</b> " + ab.join(", ") : "";
    t += tot.length ? "<br><b>Ganz verschwunden:</b> " + tot.join(", ") : "";
    if (!auf.length && !ab.length && !tot.length) t += "<br>Bisher ändert sich wenig.";
    el("nn-text").innerHTML = t;
  }
  function schleife(t) {
    uhr = null; var dt = Math.min(0.06, (t - vorher) / 1000 || 0); vorher = t; var i;
    for (i = 0; i < 6; i++) schritt(dt * 0.9);
    male(); folge();
    if (lauf < 30) uhr = requestAnimationFrame(schleife); else el("nn-neu").hidden = false;
  }
  el("nn-weg").addEventListener("click", function () {
    if (!gewaehlt) return; weg[gewaehlt] = true; N[gewaehlt] = 0; N0 = {}; var i;
    for (i = 0; i < A.length; i++) N0[A[i][0]] = 100;
    lauf = 0; gewaehlt = null; this.hidden = true; el("nn-neu").hidden = true; vorher = performance.now(); if (!uhr) uhr = requestAnimationFrame(schleife);
  });
  el("nn-neu").addEventListener("click", function () { if (uhr) { cancelAnimationFrame(uhr); uhr = null; } start(); gewaehlt = null; this.hidden = true; zeige(); male(); });
  C.addEventListener("click", klick);
  C.addEventListener("keydown", function (ev) {
    var i = A.length, j; if (ev.key !== "Enter" && ev.key !== " " && ev.key !== "ArrowRight" && ev.key !== "ArrowLeft") return; ev.preventDefault();
    for (j = 0; j < A.length; j++) if (A[j][0] === gewaehlt) i = j;
    waehle(A[(i + (ev.key === "ArrowLeft" ? A.length - 1 : 1)) % A.length][0]);
  });
  function groesse() { var b = C.clientWidth; if (!b || b === breit) return; breit = b; var d = Math.min(2, window.devicePixelRatio || 1); C.width = Math.round(b * d); C.height = Math.round(C.width * 0.78); male(); }
  window.addEventListener("resize", groesse);
  for (i = 0; i < A.length; i++) (function (k) { var im = new Image(); fehlen++; im.onload = function () { B[k] = im; if (!--fehlen) { groesse(); male(); } }; im.onerror = function () { if (!--fehlen) { groesse(); male(); } }; im.src = ORT + k + ".webp"; })(A[i][0]);
  zeige(); groesse();
})();
