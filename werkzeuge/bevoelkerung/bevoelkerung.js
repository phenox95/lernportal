/* Alterspyramiden: echte Daten und eine eigene Vorausberechnung.
   Daten: World Population Prospects 2019 (UN), daten/bevoelkerung.json, Werte in Tausend.
   1950 bis 2020 gemessen und geschaetzt, ab 2025 Vorausberechnung der UN (mittlere Variante).
   Eigene Rechnung: Die Ueberlebensraten je Altersgruppe und die Geburten je Frau werden aus den
   echten Zahlen abgelesen. Mit den Reglern aendern die SuS Kinderzahl und Zuwanderung. */
(function () {
  function el(id) { return document.getElementById(id); }
  var C = el("bv-bild"); if (!C) return;
  var g = C.getContext("2d");
  var D = null, land = "Deutschland", vergleich = "", jahrNr = 14, modus = "echt";
  var kinder = 1.6, zuwanderung = 0, laeuft = false, uhr = 0;
  var eigen = null, grundKinder = 1.6;

  function jahr() { return D.jahre[jahrNr]; }
  function reihe(name, s, i) {                 /* Altersaufbau eines Landes in einem Jahr */
    var d = D.daten[name][s], a = [], k;
    for (k = 0; k < d.length; k++) a.push(d[k][i]);
    return a;
  }
  function summe(a) { var s = 0, i; for (i = 0; i < a.length; i++) s += a[i]; return s; }

  /* ---------- eigene Vorausberechnung ---------- */
  function frauen1549(f) { var s = 0, k; for (k = 3; k <= 9; k++) s += f[k]; return s; }
  function jeFrau(t) { return (D.daten[land].M[0][t + 1] + D.daten[land].F[0][t + 1]) / frauen1549(reihe(land, "F", t)); }
  function raten() {
    /* Ueberlebensrate je Altersgruppe aus den echten Zahlen: Wie viele der Gruppe k
       sind fuenf Jahre spaeter in Gruppe k+1? Mittel ueber die Jahre 2020 bis 2050. */
    var i0 = D.jahre.indexOf(2020), n = D.alter.length, s = { M: [], F: [] }, x, k, t, z, w;
    for (x in s) {
      for (k = 0; k < n; k++) {
        z = 0; w = 0;
        for (t = i0; t < i0 + 6; t++) {
          var vor = D.daten[land][x][k][t], nach = D.daten[land][x][Math.min(k + 1, n - 1)][t + 1];
          /* Die letzte Gruppe (100+) ist offen: Sie sammelt die 95- bis 99-Jaehrigen UND die, die schon 100 waren.
             Beide bekommen deshalb denselben Anteil, sonst wuerden Menschen doppelt gezaehlt. */
          if (k >= n - 2) vor = D.daten[land][x][n - 2][t] + D.daten[land][x][n - 1][t];
          if (vor > 0) { z += Math.min(1.25, nach / vor); w++; }
        }
        s[x].push(w ? z / w : 0.9);
      }
    }
    /* Kinder unter 5 je Frau zwischen 15 und 49, aus dem UN-Lauf abgelesen: heute und am Ende */
    return { s: s, b: jeFrau(i0), ende: jeFrau(D.jahre.length - 2) };
  }
  function rechne() {
    var i0 = D.jahre.indexOf(2020), r = raten(), n = D.alter.length;
    var m = reihe(land, "M", i0), f = reihe(land, "F", i0), i, k;
    var reihen = [{ M: m.slice(), F: f.slice() }];
    for (i = i0; i < D.jahre.length - 1; i++) {
      var m2 = [], f2 = [], x;
      for (k = 0; k < n; k++) { m2.push(0); f2.push(0); }
      for (k = 0; k < n; k++) {
        var ziel = Math.min(k + 1, n - 1);
        m2[ziel] += m[k] * r.s.M[k];
        f2[ziel] += f[k] * r.s.F[k];
      }
      /* Geburten: Kinderzahl je Frau wird mit dem Regler geaendert (Faustformel 7 Gruppen) */
      var geburten = frauen1549(f) * r.b * (kinder / grundKinder);
      m2[0] = geburten * 0.513; f2[0] = geburten * 0.487;      /* etwas mehr Jungen als Maedchen */
      /* zusaetzliche Zuwanderung in fuenf Jahren, verteilt auf die jungen Erwachsenen.
         Die Wanderung, mit der die UN rechnet, steckt schon in den Ueberlebensraten. */
      var zu = zuwanderung * 5, teil = [0.10, 0.26, 0.26, 0.20, 0.12, 0.06];
      for (k = 0; k < teil.length; k++) { m2[3 + k] += zu * teil[k] * 0.55; f2[3 + k] += zu * teil[k] * 0.45; }
      m = m2; f = f2;
      reihen.push({ M: m.slice(), F: f.slice() });
    }
    eigen = { i0: i0, reihen: reihen };
  }
  function stand(name, i) {
    if (modus === "eigen" && name === land && i >= eigen.i0) return eigen.reihen[i - eigen.i0];
    return { M: reihe(name, "M", i), F: reihe(name, "F", i) };
  }

  /* ---------- Zeichnen ---------- */
  var FG = "#1F3A2E", HELL = "#F3F5E9", MANN = "#4878B4", FRAU = "#B4645A", GRAU = "rgba(31,58,46,.35)";
  function komma(x, n) { return x.toFixed(n).replace(".", ","); }
  function male() {
    var W = C.width, H = C.height, n = D.alter.length, i;
    g.fillStyle = HELL; g.fillRect(0, 0, W, H);
    var a = stand(land, jahrNr), ges = summe(a.M) + summe(a.F);
    var b = vergleich ? stand(vergleich, jahrNr) : null, gesB = b ? summe(b.M) + summe(b.F) : 1;
    /* Massstab: groesster Anteil in Prozent, auch beim Vergleichsland */
    var max = 0;
    for (i = 0; i < n; i++) {
      max = Math.max(max, a.M[i] / ges, a.F[i] / ges);
      if (b) max = Math.max(max, b.M[i] / gesB, b.F[i] / gesB);
    }
    max = Math.max(max * 1.05, 0.02);
    var mitte = W / 2, rand = 40, oben = 56, unten = 46;
    var halb = mitte - rand - 34, hoch = (H - oben - unten) / n;
    function X(anteil, links) { return mitte + (links ? -1 : 1) * (28 + anteil / max * (halb - 28)); }
    function Y(k) { return H - unten - (k + 1) * hoch; }
    /* Balken */
    for (i = 0; i < n; i++) {
      var y = Y(i), h = hoch - 1.5;
      g.fillStyle = MANN; g.fillRect(X(a.M[i] / ges, true), y, mitte - 28 - X(a.M[i] / ges, true), h);
      g.fillStyle = FRAU; g.fillRect(mitte + 28, y, X(a.F[i] / ges, false) - mitte - 28, h);
      if (b) {
        g.strokeStyle = FG; g.lineWidth = 1.6; g.setLineDash([3, 3]);
        g.strokeRect(X(b.M[i] / gesB, true), y, mitte - 28 - X(b.M[i] / gesB, true), h);
        g.strokeRect(mitte + 28, y, X(b.F[i] / gesB, false) - mitte - 28, h);
        g.setLineDash([]);
      }
    }
    /* Beschriftung der Altersgruppen */
    g.font = (hoch > 15 ? 13 : 11) + "px Andika, Verdana, sans-serif";
    g.fillStyle = FG; g.textAlign = "center"; g.textBaseline = "middle";
    for (i = 0; i < n; i += (hoch > 15 ? 1 : 2)) g.fillText(D.alter[i], mitte, Y(i) + hoch / 2);
    /* Kopf */
    g.font = "20px Andika, Verdana, sans-serif"; g.textAlign = "center";
    var kopf = land + " " + jahr() + (jahr() > 2020 ? (modus === "eigen" ? " (selbst gerechnet)" : " (Vorausberechnung)") : "");
    g.fillText(kopf, mitte, 22);
    g.font = "15px Andika, Verdana, sans-serif";
    g.fillStyle = MANN; g.textAlign = "right"; g.fillText("Männer", mitte - 36, 44);
    g.fillStyle = FRAU; g.textAlign = "left"; g.fillText("Frauen", mitte + 36, 44);
    if (b) { g.fillStyle = FG; g.textAlign = "center"; g.fillText("gestrichelt: " + vergleich, mitte, H - 14); }
    else {
      g.fillStyle = FG; g.textAlign = "center";
      g.fillText("Ein Balken ist der Anteil dieser Altersgruppe an allen Menschen des Landes.", mitte, H - 14);
    }
    /* Massstabsbalken */
    g.font = "13px Andika, Verdana, sans-serif"; g.textAlign = "left"; g.fillStyle = FG;
    var ein = 0.01 / max * (halb - 28);
    g.fillRect(mitte + 28, H - unten + 10, ein, 4);
    g.fillText("1 %", mitte + 32 + ein, H - unten + 14);
  }
  function text() {
    var a = stand(land, jahrNr), i, ges = summe(a.M) + summe(a.F), u15 = 0, ue65 = 0, mitte = 0;
    for (i = 0; i < 3; i++) u15 += a.M[i] + a.F[i];
    for (i = 13; i < D.alter.length; i++) ue65 += a.M[i] + a.F[i];
    var arbeit = ges - u15 - ue65, lauf = 0;
    for (i = 0; i < D.alter.length; i++) {
      var gr = a.M[i] + a.F[i];
      if (lauf + gr >= ges / 2) { mitte = i * 5 + (gr > 0 ? 5 * (ges / 2 - lauf) / gr : 2.5); break; }
      lauf += gr;
    }
    var t = "<b>" + land + " " + jahr() + "</b><br>";
    t += "Menschen: " + komma(ges / 1000, 1) + " Millionen.<br>";
    t += "Unter 15 Jahren: " + komma(100 * u15 / ges, 1) + " %. 65 Jahre und älter: " + komma(100 * ue65 / ges, 1) + " %.<br>";
    t += "Auf 100 Menschen im Alter von 15 bis 64 kommen " + Math.round(100 * ue65 / arbeit) + " Menschen ab 65.<br>";
    t += "Die Hälfte der Menschen ist jünger als etwa " + komma(mitte, 0) + " Jahre.";
    if (jahr() > 2020) t += "<br><i>" + (modus === "eigen" ? "Das hast du selbst gerechnet." : "Das ist eine Vorausberechnung der UN von 2019, keine Messung.") + "</i>";
    el("bv-text").innerHTML = t;
  }
  function neu() { if (modus === "eigen") rechne(); male(); text(); }

  /* ---------- Bedienung ---------- */
  function regler(id, f) { var e = el(id); if (e) e.addEventListener("input", function () { f(parseFloat(e.value)); neu(); }); }
  regler("bv-jahr", function (v) { jahrNr = Math.round(v); el("bv-jahr-wert").textContent = D ? jahr() + "" : ""; });
  regler("bv-kinder", function (v) { kinder = v; el("bv-kinder-wert").textContent = komma(v, 1); });
  regler("bv-zu", function (v) { zuwanderung = v; el("bv-zu-wert").textContent = (v ? Math.round(v) + " 000" : "0") + " je Jahr"; });

  function setzeLand(name) {
    land = name;
    var r = raten(), i0 = D.jahre.indexOf(2020);
    grundKinder = r.b * 7;                       /* Faustformel: sieben Altersgruppen zwischen 15 und 49 */
    kinder = Math.round(grundKinder * 10) / 10;
    el("bv-kinder").value = kinder; el("bv-kinder-wert").textContent = komma(kinder, 1);
    el("bv-grund").textContent = komma(grundKinder, 1); el("bv-ende").textContent = komma(r.ende * 7, 1);
    /* In die ganze Welt kann niemand zuwandern */
    var welt = name === "Welt"; el("bv-zu").disabled = welt;
    if (welt) { zuwanderung = 0; el("bv-zu").value = 0; el("bv-zu-wert").textContent = "0 je Jahr"; }
  }
  el("bv-land").addEventListener("change", function () { setzeLand(this.value); neu(); });
  el("bv-vergleich").addEventListener("change", function () { vergleich = this.value; neu(); });
  var knoepfe = document.querySelectorAll("[data-modus]");
  for (var i = 0; i < knoepfe.length; i++) (function (b) {
    b.addEventListener("click", function () {
      modus = b.getAttribute("data-modus");
      for (var j = 0; j < knoepfe.length; j++) knoepfe[j].setAttribute("aria-pressed", knoepfe[j] === b ? "true" : "false");
      el("bv-eigen").hidden = modus !== "eigen";
      if (modus === "eigen" && jahr() < 2025) { jahrNr = D.jahre.indexOf(2050); el("bv-jahr").value = jahrNr; el("bv-jahr-wert").textContent = jahr(); }
      neu();
    });
  })(knoepfe[i]);
  function stopp() { laeuft = false; clearInterval(uhr); el("bv-ab").textContent = "Jahre abspielen"; }
  el("bv-ab").addEventListener("click", function () {
    if (laeuft) { stopp(); return; }
    laeuft = true; el("bv-ab").textContent = "Anhalten";
    if (jahrNr >= D.jahre.length - 1) jahrNr = 0;
    uhr = setInterval(function () {
      jahrNr++;
      if (jahrNr >= D.jahre.length - 1) { jahrNr = D.jahre.length - 1; stopp(); }
      el("bv-jahr").value = jahrNr; el("bv-jahr-wert").textContent = jahr(); neu();
    }, 420);
  });

  var anfrage = new XMLHttpRequest();
  anfrage.open("GET", "../../daten/bevoelkerung.json", true);
  anfrage.onload = function () {
    if (anfrage.status < 200 || anfrage.status >= 300) return;
    D = JSON.parse(anfrage.responseText);
    var w = el("bv-land"), v = el("bv-vergleich"), i, o;
    for (i = 0; i < D.laender.length; i++) {
      o = document.createElement("option"); o.value = D.laender[i]; o.textContent = D.laender[i];
      if (D.laender[i] === land) o.selected = true;
      w.appendChild(o);
      o = document.createElement("option"); o.value = D.laender[i]; o.textContent = D.laender[i];
      v.appendChild(o);
    }
    el("bv-jahr").max = D.jahre.length - 1;
    jahrNr = D.jahre.indexOf(2020);
    el("bv-jahr").value = jahrNr; el("bv-jahr-wert").textContent = jahr();
    setzeLand(land);
    neu();
  };
  anfrage.send();
})();
