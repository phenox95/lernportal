/* Hochwasser an der Spree: Wie aus Regen eine Welle wird.
   Lauf und Hoehen: lauf.js (Natural Earth + Copernicus DEM GLO-30, tools/spree-modell/lauf.py)
   Modell: Jeder Abschnitt sammelt Regen (Abflussbeiwert aus Boden und Versiegelung).
   Das Wasser laeuft als Welle flussabwaerts: Verzoegerung aus Laenge und Geschwindigkeit,
   Abflachung durch Rueckhalt (Speicher). Talsperre und Spreewald halten zusaetzlich zurueck.
   Ufer: 29 gerechnete Bilder je Ufer, alle 10 cm Wasserstand eins (tools/spree-modell/ufer.py).
   Alle Zahlen sind gerundet, das Ergebnis ist eine Groessenordnung, keine Vorhersage. */
(function () {
  function el(id) { return document.getElementById(id); }
  var KARTE = el("hw-karte"), KURVE = el("hw-kurve"), UFER = el("hw-ufer");
  if (!KARTE || !KURVE || !UFER || typeof SPREE_LAUF === "undefined") return;
  var gk = KARTE.getContext("2d"), gq = KURVE.getContext("2d"), gu = UFER.getContext("2d");

  var STD = 24 * 30;           /* 30 Tage, Schritt 1 Stunde */
  var REGEN_STD = 36;          /* so lange faellt der Regen */
  var WELLE = 1.5;             /* die Hochwasserwelle laeuft schneller als das Wasser selbst */
  /* Abschnitte: Flaeche in km2 (geschaetzt, Summe rund 10 100 km2 wie veroeffentlicht),
     v = mittlere Fliessgeschwindigkeit in m/s (veroeffentlichte Werte fuer die Spree),
     boden = Anteil des Regens, der vom unversiegelten Boden abfliesst (Sandboden haelt viel zurueck),
     sammeln = Stunden, die das Wasser braucht, bis es aus der Flaeche im Fluss ankommt. */
  var ABS = [
    { name: "Bergland", km0: 0, km1: 84, flaeche: 2000, v: 0.50, boden: 0.14, sammeln: 110 },
    { name: "Lausitz", km0: 84, km1: 108, flaeche: 1800, v: 0.30, boden: 0.07, sammeln: 210 },
    { name: "Spreewald", km0: 108, km1: 152, flaeche: 1500, v: 0.12, boden: 0.06, sammeln: 250 },
    { name: "Mittlere Spree", km0: 152, km1: 266, flaeche: 3300, v: 0.17, boden: 0.07, sammeln: 230 },
    { name: "Berlin", km0: 266, km1: 297, flaeche: 1500, v: 0.09, boden: 0.10, sammeln: 90 }
  ];
  /* Pegel: km am Lauf, mittlerer Abfluss MQ in m3/s.
     Berlin-Mitte (Muehlendamm) 22 m3/s ist gemessen, die anderen sind aus der
     Einzugsgebietsflaeche hochgerechnet (Sophienwerder 38 m3/s bei 10 100 km2). */
  var PEGEL = [
    { id: "cottbus", name: "Cottbus", km: 108, mq: 14, bett: 0.75 },
    { id: "luebben", name: "Lübben", km: 152, mq: 19, bett: 0.75 },
    { id: "koepenick", name: "Berlin-Köpenick", km: 266, mq: 32, bett: 0.95 },
    { id: "mitte", name: "Berlin-Mitte", km: 282, mq: 22, bett: 0.95 }
  ];

  var lauf = SPREE_LAUF, Q = null, pegelId = "koepenick", stunde = 0, laeuft = false, uhr = 0;
  var regen = 120, siegel = 10, talsperre = 17, spreewald = 1;

  /* ---------- Rechnen ---------- */
  function leer() { return new Float64Array(STD); }

  function speicher(a, k) {                 /* linearer Speicher: dehnt und flacht die Welle ab */
    var y = leer(), v = 0, i, c = 1 / Math.max(1, k);
    for (i = 0; i < STD; i++) { v += (a[i] - v) * c; y[i] = v; }
    return y;
  }
  function schiebe(a, std) {                /* reine Verzoegerung */
    var y = leer(), s = Math.round(std), i;
    for (i = 0; i < STD; i++) { var j2 = i - s; y[i] = j2 < 0 ? 0 : (j2 < STD ? a[j2] : a[STD - 1] * Math.pow(a[STD - 1] / Math.max(1e-9, a[STD - 25]), (j2 - STD + 1) / 24)); }
    return y;
  }
  function plus(a, b) { var y = leer(), i; for (i = 0; i < STD; i++) y[i] = a[i] + b[i]; return y; }

  function zufluss(ab) {                    /* Regen eines Abschnitts als Zufluss in m3/s */
    /* versiegelte Flaeche: fast alles fliesst ab; unversiegelte: nur der Bodenanteil */
    var s = siegel / 100, beiwert = ab.boden * (1 - s) + 0.80 * s;
    var menge = ab.flaeche * 1e6 * (regen / 1000) * beiwert;    /* m3 */
    var a = leer(), i, q = menge / (REGEN_STD * 3600);
    for (i = 0; i < REGEN_STD; i++) a[i] = q;
    /* Das Wasser sickert und laeuft erst nach und nach zusammen (zwei Speicher hintereinander) */
    return speicher(speicher(a, ab.sammeln * 0.5), ab.sammeln * 0.5);
  }
  function laufzeit(ab, km0, km1) {         /* Stunden fuer die Welle zwischen zwei Kilometern */
    return (km1 - km0) * 1000 / (ab.v * WELLE) / 3600;
  }
  function damm(a, frei) {                  /* Talsperre: haelt die Spitze zurueck, bis der Raum voll ist */
    if (frei <= 0) return a;
    var y = leer(), v = frei * 1e6, grenz = 45, i, ab2;
    for (i = 0; i < STD; i++) {
      ab2 = a[i];
      if (ab2 > grenz && v > 0) { var w = Math.min((ab2 - grenz) * 3600, v); v -= w; ab2 -= w / 3600; }
      else if (ab2 <= grenz && v < frei * 1e6) {                 /* danach langsam ablassen */
        var z = Math.min((frei * 1e6 - v), 12 * 3600);
        v += z; ab2 += z / 3600;
      }
      y[i] = ab2;
    }
    return y;
  }

  function rechne() {
    var i, j, q = leer(), stand = [];
    for (i = 0; i < ABS.length; i++) {
      var ab = ABS[i], lz = laufzeit(ab, ab.km0, ab.km1);
      /* Wasser aus dem Abschnitt selbst: sammelt sich, laeuft dann los */
      var eigen = schiebe(zufluss(ab), lz * 0.4);
      /* Wasser von oben: wird verzoegert und abgeflacht */
      var oben = schiebe(speicher(q, lz * 0.4), lz * 0.6);
      q = plus(oben, eigen);
      if (ab.name === "Spreewald") {
        /* Binnendelta: breite Wiesen und viele Arme halten das Wasser. Umflutkanal leitet vorbei. */
        q = speicher(q, spreewald ? 110 : 18);
      }
      if (ab.name === "Bergland") q = damm(q, talsperre);
      /* Stand an jedem Pegel in diesem Abschnitt merken */
      for (j = 0; j < PEGEL.length; j++) {
        if (PEGEL[j].km > ab.km0 && PEGEL[j].km <= ab.km1 + 0.5) {
          /* Pegel mitten im Abschnitt (Berlin-Mitte): nur das Wasser von oben ist dort frueher als am Ende */
          var teil = laufzeit(ab, PEGEL[j].km, ab.km1);
          stand.push({ id: PEGEL[j].id, reihe: teil < 1 ? q : plus(schiebe(oben, -teil), eigen) });
        }
      }
    }
    Q = {};
    for (i = 0; i < PEGEL.length; i++) {
      var r = null;
      for (j = 0; j < stand.length; j++) if (stand[j].id === PEGEL[i].id) r = stand[j].reihe;
      Q[PEGEL[i].id] = { q: r || q, mq: PEGEL[i].mq, bett: PEGEL[i].bett };
    }
  }
  function pegel() { for (var i = 0; i < PEGEL.length; i++) if (PEGEL[i].id === pegelId) return PEGEL[i]; return PEGEL[0]; }
  function stand(id, t) {
    t = Math.max(0, Math.min(STD - 1, Math.round(t)));                   /* Wasserstand ueber Mittelwasser in Metern.
    Faustformel: der Stand waechst mit der Wurzel aus dem Abfluss. bett beschreibt, wie eng das Bett ist. */
    var d = Q[id], x = Math.max(0.05, (d.q[t] + d.mq) / d.mq);
    return d.bett * (Math.sqrt(x) - 1);
  }
  function spitze(id) {
    var d = Q[id], m = -1, k = 0, i;
    for (i = 0; i < STD; i++) if (d.q[i] > m) { m = d.q[i]; k = i; }
    return { q: m + d.mq, t: k };
  }

  /* ---------- Zeichnen ---------- */
  var FG = "#1F3A2E", HELL = "#F3F5E9", BLAU = "#4878B4", ROT = "#B4645A";
  function komma(x, n) { return x.toFixed(n).replace(".", ","); }
  function tagtext(t) { var d = Math.floor(t / 24), h = t % 24; return "Tag " + (d + 1) + ", " + h + " Uhr"; }

  var SCHRIFT = "px Andika, Verdana, sans-serif";
  function schrift(g, t, x, y, gr, fett) {  /* Text mit hellem Rand, auf dem Satellitenbild lesbar */
    g.font = (fett ? "bold " : "") + gr + SCHRIFT; g.lineJoin = "round";
    g.strokeStyle = "rgba(250,251,244,.94)"; g.lineWidth = gr * 0.34; g.strokeText(t, x, y);
    g.fillStyle = FG; g.fillText(t, x, y);
  }
  function gross(c, soll) { return Math.max(1, Math.min(2, soll / (c.clientWidth || soll))); }   /* auf kleinen Bildern groessere Schrift */
  function regnet() { return stunde > 0 && stunde < REGEN_STD; }
  function maleRegen(g, W, H, n, l) {       /* Striche, solange es regnet; mehr Regen, mehr Striche */
    var i, m = Math.round(n * regen / 60);
    g.strokeStyle = "rgba(38,84,140,.5)"; g.lineWidth = W / 420; g.beginPath();
    for (i = 0; i < m; i++) {
      var a = Math.sin((i + 1) * 127.1 + stunde * 3.7) * 43758.5453, b = Math.sin((i + 1) * 311.7 + stunde * 1.3) * 24634.6345;
      var x = (a - Math.floor(a)) * W * 1.05, y = (b - Math.floor(b)) * H;
      g.moveTo(x, y); g.lineTo(x - l * 0.22, y + l);
    }
    g.stroke();
  }

  /* ---------- Ufer: gerechnete Bilder, das Wasser steigt von Bild zu Bild ---------- */
  var STUFEN = 29, BILDER = { wiese: [], kai: [] };
  function art() { return pegelId === "mitte" ? "kai" : "wiese"; }
  function hole(a, n) {
    n = Math.max(0, Math.min(STUFEN - 1, n));
    var b = BILDER[a][n];
    if (!b) {
      b = BILDER[a][n] = new Image();
      b.onload = function () { if (a === art()) maleUfer(); };
      b.src = "../../assets/garden/bilder/hochwasser/" + a + "-" + (n < 10 ? "0" : "") + n + ".webp";
    }
    return b;
  }
  function fertig(b) { return b.complete && b.naturalWidth > 0; }
  function vorladen() { var i, a = art(), m = Math.ceil(stand(pegelId, spitze(pegelId).t) * 10) + 1; for (i = 0; i <= m; i++) hole(a, i); }
  function maleUfer() {
    if (!Q) return;
    var W = UFER.width, H = UFER.height, h = stand(pegelId, stunde), x = Math.max(0, Math.min(STUFEN - 1, h * 10)), n = Math.floor(x), a = art();
    var u = hole(a, n), o = hole(a, n + 1), i;
    if (!fertig(u)) {                        /* noch nicht da: naechstes fertiges Bild nehmen */
      for (i = n; i >= 0 && !(BILDER[a][i] && fertig(BILDER[a][i])); i--);
      if (i < 0) { gu.fillStyle = HELL; gu.fillRect(0, 0, W, H); return; }
      u = BILDER[a][i];
    }
    gu.globalAlpha = 1; gu.drawImage(u, 0, 0, W, H);
    if (fertig(o) && x > n) { gu.globalAlpha = x - n; gu.drawImage(o, 0, 0, W, H); gu.globalAlpha = 1; }
    if (regnet()) maleRegen(gu, W, H, 150, 46);
    gu.textAlign = "left"; gu.textBaseline = "alphabetic";
    var f = gross(UFER, 560);
    schrift(gu, pegel().name, 28, 24 + 32 * f, 32 * f, true);
    schrift(gu, tagtext(stunde) + (regnet() ? ", es regnet" : ""), 28, 24 + 74 * f, 26 * f);
    schrift(gu, Math.abs(h) < 0.005 ? "normaler Wasserstand" : komma(h, 2) + " m über normal", 28, 24 + 112 * f, 26 * f, h > 0.8);
  }
  function folge(id, h) {                   /* Was das Wasser an diesem Ufer anrichtet, passend zum Bild */
    if (id === "mitte") return h > 2.3 ? "Die Straße steht unter Wasser. Wasser läuft in die Keller." : h > 2.05 ? "Das Wasser läuft über die obere Kaimauer auf die Straße." : h > 0.8 ? "Der Uferweg steht unter Wasser. Die hohe Mauer schützt die Straße." : h > 0.3 ? "Das Wasser steigt an der Kaimauer." : "Das Wasser bleibt im Fluss.";
    return h > 1.85 ? "Das Wasser steht an der Haustür." : h > 1.6 ? "Wasser läuft in den Keller." : h > 1.2 ? "Der Weg steht unter Wasser. Der Keller ist in Gefahr." : h > 0.8 ? "Das Wasser läuft auf die Uferwiese." : h > 0.3 ? "Das Wasser steigt am Ufer hoch." : "Das Wasser bleibt im Fluss.";
  }

  /* ---------- Karte: Satellitenbild mit Relief ---------- */
  var GRUND = new Image(), LO0 = 13.15, LO1 = 15.0, LA0 = 51.02, LA1 = 52.66;       /* Rand des Kartenbilds */
  function KX(lo) { return (lo - LO0) / (LO1 - LO0) * KARTE.width; }
  function KY(la) { return (LA1 - la) / (LA1 - LA0) * KARTE.height; }
  GRUND.onload = function () { maleKarte(); };
  GRUND.src = "../../assets/garden/bilder/hochwasser/spree.webp";
  var KURZ = { "Oberlauf im Lausitzer Bergland": "Bergland", "Talsperre Spremberg": "Talsperre", "Spreewald (Lübbenau)": "Spreewald", "Berlin-Köpenick": "Köpenick" };

  function maleKarte() {
    var W = KARTE.width, H = KARTE.height, i, p = lauf.punkte;
    if (!Q) return;
    gk.fillStyle = HELL; gk.fillRect(0, 0, W, H);
    if (fertig(GRUND)) { gk.drawImage(GRUND, 0, 0, W, H); gk.fillStyle = "rgba(243,245,233,.34)"; gk.fillRect(0, 0, W, H); }
    if (regnet()) maleRegen(gk, W, H, 260, 44);
    /* Fluss: Dicke und Farbe nach dem Wasserstand zur gewaehlten Stunde, zuerst der helle Rand */
    gk.lineCap = "round";
    for (var runde = 0; runde < 2; runde++) for (i = 0; i < p.length - 1; i++) {
      var w = welleAn(i * lauf.schritt_km, stunde) * Math.min(1, stunde / REGEN_STD), d = 9 + 30 * Math.max(0, Math.min(1, w / 1.5));
      gk.strokeStyle = runde ? (w > 0.8 ? "#C8402F" : (w > 0.3 ? "#7B4FA3" : "#1F5FB0")) : "rgba(250,251,244,.95)";
      gk.lineWidth = runde ? d : d + 9;
      gk.beginPath(); gk.moveTo(KX(p[i][0]), KY(p[i][1])); gk.lineTo(KX(p[i + 1][0]), KY(p[i + 1][1])); gk.stroke();
    }
    gk.textBaseline = "middle"; var f = gross(KARTE, 270);
    for (i = 0; i < lauf.orte.length; i++) {
      var o = lauf.orte[i], q = p[o.nr], x = KX(q[0]), y = KY(q[1]), an = o.name === pegel().name, wahl = false, j;
      for (j = 0; j < PEGEL.length; j++) if (PEGEL[j].name === o.name) wahl = true;
      gk.fillStyle = wahl ? "#FFFFFF" : FG; gk.strokeStyle = FG; gk.lineWidth = an ? 9 : 5;
      gk.beginPath(); gk.arc(x, y, an ? 19 : (wahl ? 14 : 8), 0, 6.2832); gk.fill(); gk.stroke();
      var links = q[0] > 14.2; gk.textAlign = links ? "right" : "left";
      schrift(gk, (KURZ[o.name] || o.name) + ", " + Math.round(lauf.hoehe[o.nr]) + " m", x + (links ? -34 : o.name === "Berlin-Köpenick" ? -40 : 34), y + (o.name === "Berlin-Mitte" ? -34 : 0) + (o.name === "Berlin-Köpenick" ? 46 : 0) + (o.name === "Lübben" ? -8 : 0), 36 * f, an);
    }
    gk.textAlign = "left";
  }
  function zeitKm(a, b) {                   /* Stunden, die die Welle von Kilometer a bis b braucht */
    var s = 0, i;
    for (i = 0; i < ABS.length; i++) {
      var o = Math.max(a, ABS[i].km0), p = Math.min(b, ABS[i].km1);
      if (p > o) s += laufzeit(ABS[i], o, p);
    }
    return s;
  }
  function welleAn(km, t) {                 /* Wasserstand in Metern an einem Kilometer des Laufs.
    Zwischen zwei Pegeln wird nicht nur der Ort, sondern auch die Zeit verschoben:
    weiter oben ist die Welle frueher da, weiter unten spaeter. */
    var a = null, b = null, i;
    for (i = 0; i < PEGEL.length; i++) {
      if (PEGEL[i].km <= km) a = PEGEL[i];
      if (PEGEL[i].km >= km && !b) b = PEGEL[i];
    }
    if (!a) return stand(b.id, t + zeitKm(km, b.km));
    if (!b) return stand(a.id, t - zeitKm(a.km, km));
    if (a === b) return stand(a.id, t);
    var T = zeitKm(a.km, b.km), f = (km - a.km) / (b.km - a.km);
    return stand(a.id, t - f * T) * (1 - f) + stand(b.id, t + (1 - f) * T) * f;
  }

  function maleKurve() {
    var W = KURVE.width, H = KURVE.height, pg = pegel(), d = Q[pg.id], i;
    gq.fillStyle = HELL; gq.fillRect(0, 0, W, H);
    var f = gross(KURVE, 560), l = 62 * f, r = 16, o = 18 * f, u = 32 * f, max = 0, F = Math.round(20 * f) + "px Andika, Verdana, sans-serif"; gq.lineJoin = "round";
    for (i = 0; i < STD; i++) max = Math.max(max, d.q[i] + d.mq);
    max = Math.max(max * 1.15, pg.mq * 3);
    function X(t) { return l + (W - l - r) * t / (STD - 1); }
    function Y(q) { return H - u - (H - u - o) * q / max; }
    /* Gitter */
    gq.strokeStyle = "rgba(31,58,46,.18)"; gq.lineWidth = 1;
    gq.font = F; gq.fillStyle = FG; gq.textBaseline = "middle";
    var schritt = max > 400 ? 200 : (max > 160 ? 100 : 40);
    for (i = 0; i <= max; i += schritt) {
      gq.beginPath(); gq.moveTo(l, Y(i)); gq.lineTo(W - r, Y(i)); gq.stroke();
      gq.textAlign = "right"; gq.fillText(i + "", l - 8, Y(i));
    }
    gq.textAlign = "center";
    for (i = 0; i < 30; i += f > 1.3 ? 10 : 5) { gq.fillText("Tag " + (i + 1), Math.max(X(i * 24), 40), H - 12 * f); }
    /* Mittelwasser */
    gq.setLineDash([6, 5]); gq.strokeStyle = BLAU; gq.lineWidth = 2;
    gq.beginPath(); gq.moveTo(l, Y(pg.mq)); gq.lineTo(W - r, Y(pg.mq)); gq.stroke();
    gq.setLineDash([]);
    gq.textAlign = "left"; gq.fillStyle = BLAU;
    gq.fillText("normal: " + pg.mq + " m³/s", X(24 * 21), Y(pg.mq) + (Y(pg.mq) > H - u - 26 * f ? -13 * f : 15 * f));
    /* Ganglinie */
    gq.strokeStyle = FG; gq.lineWidth = 2.6; gq.beginPath();
    for (i = 0; i < STD; i++) { var x = X(i), y = Y(d.q[i] + d.mq); if (i === 0) gq.moveTo(x, y); else gq.lineTo(x, y); }
    gq.stroke();
    /* Regenbalken */
    gq.fillStyle = "rgba(72,120,180,.35)";
    gq.fillRect(X(0), o, X(REGEN_STD) - X(0), H - u - o);
    gq.fillStyle = FG; gq.textAlign = "left"; gq.font = F;
    gq.fillText(regen + " mm Regen", X(REGEN_STD) + 8, o + 6);
    /* gewaehlte Stunde */
    gq.strokeStyle = ROT; gq.lineWidth = 2;
    gq.beginPath(); gq.moveTo(X(stunde), o); gq.lineTo(X(stunde), H - u); gq.stroke();
    gq.fillStyle = FG; gq.textAlign = "right"; gq.font = F;
    gq.fillText(pg.name + ": Abfluss in m³/s", W - r, o + 6);
  }

  function text() {
    var pg = pegel(), s = spitze(pg.id), tag = Math.floor(s.t / 24) + 1, hoch = stand(pg.id, s.t);
    el("hw-text").innerHTML = "<b>Jetzt:</b> " + folge(pg.id, stand(pg.id, stunde)) + " Der Abfluss ist " + komma(Q[pg.id].q[stunde] + pg.mq, 0) + " m³/s.";
    el("hw-spitze").innerHTML = "<b>Höchster Stand in " + pg.name + ":</b> Tag " + tag + ", " + komma(s.q, 0) + " m³/s, " + komma(hoch, 2) + " m über normal. " + folge(pg.id, hoch);
  }

  function zeige() { maleUfer(); maleKarte(); maleKurve(); text(); }
  function neu() { rechne(); vorladen(); zeige(); }
  function setzeZeit(t) { stunde = Math.max(0, Math.min(STD - 1, Math.round(t))); el("hw-zeit").value = stunde; el("hw-zeit-wert").textContent = tagtext(stunde); zeige(); }

  /* ---------- Bedienung ---------- */
  function regler(id, f) {
    var e = el(id); if (!e) return;
    e.addEventListener("input", function () { f(parseFloat(e.value)); neu(); });
  }
  regler("hw-regen", function (v) { regen = v; el("hw-regen-wert").textContent = v + " mm"; });
  regler("hw-siegel", function (v) { siegel = v; el("hw-siegel-wert").textContent = v + " %"; });
  regler("hw-talsperre", function (v) { talsperre = v; el("hw-talsperre-wert").textContent = komma(v, 0) + " Mio. m³"; });
  el("hw-zeit").addEventListener("input", function () { stopp(); setzeZeit(parseFloat(el("hw-zeit").value)); });

  var knoepfe = document.querySelectorAll("[data-wald]");
  for (var i = 0; i < knoepfe.length; i++) (function (b) {
    b.addEventListener("click", function () {
      spreewald = b.getAttribute("data-wald") === "natur" ? 1 : 0;
      for (var j = 0; j < knoepfe.length; j++) knoepfe[j].setAttribute("aria-pressed", knoepfe[j] === b ? "true" : "false");
      neu();
    });
  })(knoepfe[i]);
  var orte = document.querySelectorAll("[data-ort]");
  function waehle(id) {
    pegelId = id;
    for (var j = 0; j < orte.length; j++) orte[j].setAttribute("aria-pressed", orte[j].getAttribute("data-ort") === id ? "true" : "false");
    vorladen(); zeige();
  }
  for (i = 0; i < orte.length; i++) orte[i].addEventListener("click", function () { waehle(this.getAttribute("data-ort")); });
  KARTE.addEventListener("click", function (e) {                /* Ort auf der Karte antippen */
    var r = KARTE.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * KARTE.width, y = (e.clientY - r.top) / r.height * KARTE.height, best = 1e9, id = null, j, k;
    for (j = 0; j < lauf.orte.length; j++) for (k = 0; k < PEGEL.length; k++) if (PEGEL[k].name === lauf.orte[j].name) {
      var q = lauf.punkte[lauf.orte[j].nr], dx = KX(q[0]) - x, dy = KY(q[1]) - y, d = Math.sqrt(dx * dx + dy * dy);
      if (d < best) { best = d; id = PEGEL[k].id; }
    }
    if (best < 130) waehle(id);
  });
  KURVE.addEventListener("click", function (e) {                /* Zeit in der Kurve antippen */
    var r = KURVE.getBoundingClientRect(); stopp();
    setzeZeit(((e.clientX - r.left) / r.width * KURVE.width - 62 * gross(KURVE, 560)) / (KURVE.width - 16 - 62 * gross(KURVE, 560)) * (STD - 1));
  });

  function stopp() { laeuft = false; clearInterval(uhr); el("hw-ab").textContent = "Welle abspielen"; }
  el("hw-ab").addEventListener("click", function () {
    if (laeuft) { stopp(); return; }
    laeuft = true; el("hw-ab").textContent = "Anhalten";
    if (stunde >= STD - 2) stunde = 0;
    uhr = setInterval(function () {
      setzeZeit(stunde + 3);
      if (stunde >= STD - 1) stopp();
    }, 60);
  });
  el("hw-neu").addEventListener("click", function () {
    stopp();
    regen = 120; siegel = 10; talsperre = 17; spreewald = 1; stunde = 0;
    el("hw-regen").value = 120; el("hw-regen-wert").textContent = "120 mm";
    el("hw-siegel").value = 10; el("hw-siegel-wert").textContent = "10 %";
    el("hw-talsperre").value = 17; el("hw-talsperre-wert").textContent = "17 Mio. m³";
    el("hw-zeit").value = 0; el("hw-zeit-wert").textContent = tagtext(0);
    for (var j = 0; j < knoepfe.length; j++) knoepfe[j].setAttribute("aria-pressed", knoepfe[j].getAttribute("data-wald") === "natur" ? "true" : "false");
    neu();
  });

  window.addEventListener("resize", zeige);
  neu();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(zeige);
})();
