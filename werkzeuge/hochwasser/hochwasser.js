/* Hochwasser an der Spree: Wie aus Regen eine Welle wird.
   Lauf und Hoehen: daten/spree-lauf.json (Natural Earth + Copernicus DEM GLO-30, tools/spree-modell/lauf.py)
   Modell: Jeder Abschnitt sammelt Regen (Abflussbeiwert aus Boden und Versiegelung).
   Das Wasser laeuft als Welle flussabwaerts: Verzoegerung aus Laenge und Geschwindigkeit,
   Abflachung durch Rueckhalt (Speicher). Talsperre und Spreewald halten zusaetzlich zurueck.
   Alle Zahlen sind gerundet, das Ergebnis ist eine Groessenordnung, keine Vorhersage. */
(function () {
  function el(id) { return document.getElementById(id); }
  var KARTE = el("hw-karte"), KURVE = el("hw-kurve");
  if (!KARTE || !KURVE) return;
  var gk = KARTE.getContext("2d"), gq = KURVE.getContext("2d");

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
    { id: "luebben", name: "Lübben (hinter dem Spreewald)", km: 152, mq: 19, bett: 0.75 },
    { id: "koepenick", name: "Berlin-Köpenick", km: 266, mq: 32, bett: 0.95 },
    { id: "mitte", name: "Berlin-Mitte", km: 282, mq: 22, bett: 0.95 }
  ];

  var lauf = null, Q = null, pegelId = "koepenick", stunde = 0, laeuft = false, uhr = 0;
  var regen = 60, siegel = 10, talsperre = 17, spreewald = 1;

  /* ---------- Rechnen ---------- */
  function leer() { return new Float64Array(STD); }

  function speicher(a, k) {                 /* linearer Speicher: dehnt und flacht die Welle ab */
    var y = leer(), v = 0, i, c = 1 / Math.max(1, k);
    for (i = 0; i < STD; i++) { v += (a[i] - v) * c; y[i] = v; }
    return y;
  }
  function schiebe(a, std) {                /* reine Verzoegerung */
    var y = leer(), s = Math.round(std), i;
    for (i = 0; i < STD; i++) { var j2 = i - s; y[i] = j2 < 0 ? 0 : a[Math.min(j2, STD - 1)]; }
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
      q = plus(schiebe(speicher(q, lz * 0.4), lz * 0.6), eigen);
      if (ab.name === "Spreewald") {
        /* Binnendelta: breite Wiesen und viele Arme halten das Wasser. Umflutkanal leitet vorbei. */
        q = speicher(q, spreewald ? 110 : 18);
      }
      if (ab.name === "Bergland") q = damm(q, talsperre);
      /* Stand an jedem Pegel in diesem Abschnitt merken */
      for (j = 0; j < PEGEL.length; j++) {
        if (PEGEL[j].km > ab.km0 && PEGEL[j].km <= ab.km1 + 0.5) {
          var teil = laufzeit(ab, PEGEL[j].km, ab.km1);
          stand.push({ id: PEGEL[j].id, reihe: schiebe(q, -teil) });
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

  var BAND = ["#B9C2A8", "#E3DCC3", "#A9C29F", "#D5DBE3", "#E3C0B8"];       /* Farben der Abschnitte, gleich in modell.css */
  function abschnittAn(km) { for (var i = 0; i < ABS.length; i++) if (km < ABS[i].km1) return i; return ABS.length - 1; }

  function maleKarte() {
    var W = KARTE.width, H = KARTE.height, i;
    gk.fillStyle = HELL; gk.fillRect(0, 0, W, H);
    if (!lauf) return;
    var p = lauf.punkte, lo0 = 1e9, lo1 = -1e9, la0 = 1e9, la1 = -1e9;
    for (i = 0; i < p.length; i++) { lo0 = Math.min(lo0, p[i][0]); lo1 = Math.max(lo1, p[i][0]); la0 = Math.min(la0, p[i][1]); la1 = Math.max(la1, p[i][1]); }
    var rand = 34, kx = (W - 2 * rand) / (lo1 - lo0), ky = (H - 2 * rand - 40) / (la1 - la0), k = Math.min(kx, ky);
    function X(lo) { return rand + (lo - lo0) * k + (W - 2 * rand - (lo1 - lo0) * k) / 2; }
    function Y(la) { return H - rand - 40 - (la - la0) * k; }
    /* Breites Band als Untergrund: Farbe des Flussabschnitts, wie in der Legende */
    for (i = 0; i < p.length - 1; i++) {
      gk.strokeStyle = BAND[abschnittAn(i * lauf.schritt_km)];
      gk.lineWidth = 20; gk.lineCap = "round";
      gk.beginPath(); gk.moveTo(X(p[i][0]), Y(p[i][1])); gk.lineTo(X(p[i + 1][0]), Y(p[i + 1][1])); gk.stroke();
    }
    /* Fluss: Dicke und Farbe nach dem Abfluss zur gewaehlten Stunde */
    for (i = 0; i < p.length - 1; i++) {
      var km = i * lauf.schritt_km, w = welleAn(km, stunde);
      gk.strokeStyle = w > 0.8 ? ROT : (w > 0.3 ? "#8C6FA0" : BLAU);
      gk.lineWidth = 2.5 + 9 * Math.max(0, Math.min(1, w / 1.4));
      gk.beginPath(); gk.moveTo(X(p[i][0]), Y(p[i][1])); gk.lineTo(X(p[i + 1][0]), Y(p[i + 1][1])); gk.stroke();
    }
    /* Orte */
    gk.font = "14px Andika, Verdana, sans-serif"; gk.textBaseline = "middle";
    for (i = 0; i < lauf.orte.length; i++) {
      var o = lauf.orte[i], q = p[o.nr];
      gk.fillStyle = FG;
      gk.beginPath(); gk.arc(X(q[0]), Y(q[1]), 4.5, 0, 6.2832); gk.fill();
      var links = q[0] > 13.9;
      gk.textAlign = links ? "right" : "left";
      gk.fillText(o.name + ", " + Math.round(lauf.hoehe[o.nr]) + " m", X(q[0]) + (links ? -16 : 16), Y(q[1]));
    }
    gk.textAlign = "left";
    gk.fillStyle = FG; gk.font = "16px Andika, Verdana, sans-serif";
    gk.fillText(tagtext(stunde), 16, H - 46);
    /* Erklaerung der Dicke */
    gk.font = "13px Andika, Verdana, sans-serif";
    gk.fillStyle = BLAU; gk.fillRect(16, H - 30, 26, 5);
    gk.fillStyle = FG; gk.fillText("normaler Wasserstand", 48, H - 26);
    gk.fillStyle = ROT; gk.fillRect(196, H - 33, 26, 11);
    gk.fillStyle = FG; gk.fillText("Hochwasser: je dicker, desto höher", 228, H - 26);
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
    var l = 62, r = 16, o = 18, u = 34, max = 0;
    for (i = 0; i < STD; i++) max = Math.max(max, d.q[i] + d.mq);
    max = Math.max(max * 1.15, pg.mq * 3);
    function X(t) { return l + (W - l - r) * t / (STD - 1); }
    function Y(q) { return H - u - (H - u - o) * q / max; }
    /* Gitter */
    gq.strokeStyle = "rgba(31,58,46,.18)"; gq.lineWidth = 1;
    gq.font = "13px Andika, Verdana, sans-serif"; gq.fillStyle = FG; gq.textBaseline = "middle";
    var schritt = max > 400 ? 100 : (max > 160 ? 50 : 20);
    for (i = 0; i <= max; i += schritt) {
      gq.beginPath(); gq.moveTo(l, Y(i)); gq.lineTo(W - r, Y(i)); gq.stroke();
      gq.textAlign = "right"; gq.fillText(i + "", l - 8, Y(i));
    }
    gq.textAlign = "center";
    for (i = 0; i < 30; i += 5) { gq.fillText("Tag " + (i + 1), X(i * 24), H - 14); }
    /* Mittelwasser */
    gq.setLineDash([6, 5]); gq.strokeStyle = BLAU; gq.lineWidth = 2;
    gq.beginPath(); gq.moveTo(l, Y(pg.mq)); gq.lineTo(W - r, Y(pg.mq)); gq.stroke();
    gq.setLineDash([]);
    gq.textAlign = "left"; gq.fillStyle = BLAU;
    gq.fillText("normaler Abfluss etwa " + pg.mq + " m³/s", l + 8, Y(pg.mq) - 12);
    /* Ganglinie */
    gq.strokeStyle = FG; gq.lineWidth = 2.6; gq.beginPath();
    for (i = 0; i < STD; i++) { var x = X(i), y = Y(d.q[i] + d.mq); if (i === 0) gq.moveTo(x, y); else gq.lineTo(x, y); }
    gq.stroke();
    /* Regenbalken */
    gq.fillStyle = "rgba(72,120,180,.35)";
    gq.fillRect(X(0), o, X(REGEN_STD) - X(0), H - u - o);
    gq.fillStyle = FG; gq.textAlign = "left"; gq.font = "13px Andika, Verdana, sans-serif";
    gq.fillText(regen + " mm Regen", X(0) + 4, o + 12);
    /* gewaehlte Stunde */
    gq.strokeStyle = ROT; gq.lineWidth = 2;
    gq.beginPath(); gq.moveTo(X(stunde), o); gq.lineTo(X(stunde), H - u); gq.stroke();
    gq.fillStyle = FG; gq.textAlign = "right"; gq.font = "14px Andika, Verdana, sans-serif";
    gq.fillText("Abfluss in m³/s", W - r, o + 10);
  }

  function text() {
    var pg = pegel(), s = spitze(pg.id), tage = s.t / 24, hoehe = stand(pg.id, s.t);
    var jetzt = Q[pg.id].q[stunde] + pg.mq, jetztH = stand(pg.id, stunde);
    var t = "<b>" + pg.name + "</b><br>";
    t += "Jetzt (" + tagtext(stunde) + "): " + komma(jetzt, 0) + " m³/s, Wasserstand " + komma(jetztH, 2) + " m über normal.<br>";
    t += "Höchster Stand: " + komma(s.q, 0) + " m³/s am Tag " + (Math.floor(tage) + 1) + ", also " + komma(tage, 1) + " Tage nach dem Beginn des Regens. Das Wasser steht dann " + komma(hoehe, 2) + " m höher als sonst.";
    if (hoehe > 1.5) t += "<br><b>Beim Höchststand tritt die Spree über die Ufer.</b> Uferwege, Wiesen und Keller stehen unter Wasser.";
    else if (hoehe > 0.8) t += "<br>Beim Höchststand stehen die Wiesen am Ufer unter Wasser.";
    el("hw-text").innerHTML = t;
  }

  function neu() { rechne(); maleKarte(); maleKurve(); text(); }

  /* ---------- Bedienung ---------- */
  function regler(id, f) {
    var e = el(id); if (!e) return;
    e.addEventListener("input", function () { f(parseFloat(e.value)); neu(); });
  }
  regler("hw-regen", function (v) { regen = v; el("hw-regen-wert").textContent = v + " mm"; });
  regler("hw-siegel", function (v) { siegel = v; el("hw-siegel-wert").textContent = v + " %"; });
  regler("hw-talsperre", function (v) { talsperre = v; el("hw-talsperre-wert").textContent = komma(v, 0) + " Mio. m³"; });
  regler("hw-zeit", function (v) { stunde = Math.round(v); el("hw-zeit-wert").textContent = tagtext(stunde); });

  var knoepfe = document.querySelectorAll("[data-wald]");
  for (var i = 0; i < knoepfe.length; i++) (function (b) {
    b.addEventListener("click", function () {
      spreewald = b.getAttribute("data-wald") === "natur" ? 1 : 0;
      for (var j = 0; j < knoepfe.length; j++) knoepfe[j].setAttribute("aria-pressed", knoepfe[j] === b ? "true" : "false");
      neu();
    });
  })(knoepfe[i]);
  var wahl = el("hw-pegel");
  if (wahl) wahl.addEventListener("change", function () { pegelId = wahl.value; neu(); });

  function stopp() { laeuft = false; clearInterval(uhr); el("hw-ab").textContent = "Welle abspielen"; }
  el("hw-ab").addEventListener("click", function () {
    if (laeuft) { stopp(); return; }
    laeuft = true; el("hw-ab").textContent = "Anhalten";
    if (stunde >= STD - 2) stunde = 0;
    uhr = setInterval(function () {
      stunde += 4;
      if (stunde >= STD - 1) { stunde = STD - 1; stopp(); }
      el("hw-zeit").value = stunde; el("hw-zeit-wert").textContent = tagtext(stunde); neu();
    }, 60);
  });
  el("hw-neu").addEventListener("click", function () {
    stopp();
    regen = 60; siegel = 10; talsperre = 17; spreewald = 1; stunde = 0;
    el("hw-regen").value = 60; el("hw-regen-wert").textContent = "60 mm";
    el("hw-siegel").value = 10; el("hw-siegel-wert").textContent = "10 %";
    el("hw-talsperre").value = 17; el("hw-talsperre-wert").textContent = "17 Mio. m³";
    el("hw-zeit").value = 0; el("hw-zeit-wert").textContent = tagtext(0);
    for (var j = 0; j < knoepfe.length; j++) knoepfe[j].setAttribute("aria-pressed", knoepfe[j].getAttribute("data-wald") === "natur" ? "true" : "false");
    neu();
  });

  var anfrage = new XMLHttpRequest();
  anfrage.open("GET", "../../daten/spree-lauf.json", true);
  anfrage.onload = function () {
    if (anfrage.status >= 200 && anfrage.status < 300) {
      lauf = JSON.parse(anfrage.responseText);
      neu();
    }
  };
  anfrage.send();
})();
