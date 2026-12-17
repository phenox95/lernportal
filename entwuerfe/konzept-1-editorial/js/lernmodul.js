/* Lernmodul „Wettlauf der Signale“ im Entwurf 1.
   Gemeinsame Bedienlogik für Lernmodule: Schritte, Weiter/Zurück, Prüfen mit
   verständlicher Rückmeldung. Modell: 8 Abschnitte je 12,5 cm.
   Ohne Myelinscheide 1 m/s (125 ms je Abschnitt), mit Myelinscheide 100 m/s
   (1,25 ms je Abschnitt). Beschädigter Abschnitt: wie ohne Myelinscheide.
   Bewusst ES5 für ältere Board-Browser. */
(function () {
  var SCHRITTE = 5, schritt = 1, vermutung = null, gelaufen = false;
  var NS = "http://www.w3.org/2000/svg";
  var ruhig = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function $(id) { return document.getElementById(id); }
  function alle(sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); }

  /* ---------- Schritte ---------- */
  var erledigt = {};
  function zeige(n, fokus) {
    if (n < 1 || n > SCHRITTE) { return; }
    erledigt[schritt] = true;
    schritt = n;
    alle(".lm-schritt").forEach(function (s) { s.hidden = Number(s.getAttribute("data-schritt")) !== n; });
    alle(".lm-schritte button").forEach(function (b) {
      var nr = Number(b.getAttribute("data-geh"));
      if (nr === n) { b.setAttribute("aria-current", "step"); } else { b.removeAttribute("aria-current"); }
      b.classList.toggle("erledigt", !!erledigt[nr] && nr !== n);
      if (nr === n) { var leiste = document.querySelector(".lm-schritte"); leiste.scrollLeft = Math.max(0, b.parentNode.offsetLeft - 16); }
    });
    $("impuls-flaeche").hidden = n !== 1;
    $("modell-flaeche").hidden = n === 1;
    $("inhalt").classList.toggle("mit-modell", n > 1);
    $("regler-block").hidden = n !== 5;
    if (n !== 5 && schaden !== 0) { setzeSchaden(0); }
    $("stand").textContent = "Schritt " + n + " von " + SCHRITTE;
    $("zurueck").disabled = n === 1;
    $("weiter").textContent = n === SCHRITTE ? "Fertig" : "Weiter →";
    if (fokus) { $("aufgabe").focus(); window.scrollTo(0, 0); }
  }
  $("weiter").addEventListener("click", function () {
    if (schritt === 2 && !vermutung) {
      $("vermutung-hinweis").textContent = "Wähle zuerst eine Vermutung. Es gibt hier kein Richtig oder Falsch.";
      $("vermutung-hinweis").className = "lm-rueck fast";
      return;
    }
    if (schritt === SCHRITTE) { location.href = "biologie.html#k910"; return; }
    zeige(schritt + 1, true);
  });
  $("zurueck").addEventListener("click", function () { zeige(schritt - 1, true); });
  alle(".lm-schritte button").forEach(function (b) {
    b.addEventListener("click", function () { zeige(Number(b.getAttribute("data-geh")), true); });
  });

  /* ---------- Vermutung ---------- */
  var TEXT = { oben: "das obere Signal", unten: "das untere Signal", gleich: "beide gleichzeitig" };
  alle("[data-vermutung]").forEach(function (b) {
    b.addEventListener("click", function () {
      vermutung = b.getAttribute("data-vermutung");
      alle("[data-vermutung]").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      $("modell-box").classList.remove("gesperrt");
      $("start").disabled = false;
      $("vermutung-hinweis").className = "lm-hinweis";
      $("vermutung-hinweis").textContent = "Deine Vermutung: " + TEXT[vermutung] + ". Geh weiter und prüfe sie im Modell.";
    });
  });

  /* ---------- Modell zeichnen ---------- */
  var svg = $("modell"), X0 = 110, X1 = 690, ABSCHNITTE = 8, YO = 80, YU = 225;
  var breite = (X1 - X0) / ABSCHNITTE;
  function el(name, attr, eltern) {
    var e = document.createElementNS(NS, name);
    for (var k in attr) { e.setAttribute(k, attr[k]); }
    (eltern || svg).appendChild(e); return e;
  }
  function text(x, y, t, cls, anker) { var e = el("text", { x: x, y: y, "class": cls || "m-text", "text-anchor": anker || "start" }); e.textContent = t; return e; }
  [YO, YU].forEach(function (y) {
    el("circle", { cx: 70, cy: y, r: 30, "class": "m-zelle" });
    el("line", { x1: X0 - 10, y1: y, x2: X1, y2: y, "class": "m-axon" });
    el("rect", { x: X1 + 10, y: y - 26, width: 70, height: 52, "class": "m-muskel" });
  });
  text(20, 32, "ohne Myelinscheide");
  text(20, 180, "mit Myelinscheide");
  text(70, YO + 52, "Zellkörper", "m-text-klein", "middle");
  text(X1 + 45, YO + 52, "Muskel", "m-text-klein", "middle");
  text(X1 + 45, YU + 52, "Muskel", "m-text-klein", "middle");
  var myelin = [];
  for (var i = 0; i < ABSCHNITTE; i++) {
    myelin.push(el("rect", { x: X0 + i * breite + 4, y: YU - 15, width: breite - 8, height: 30, rx: 14, "class": "m-myelin" }));
  }
  text(X0 + breite, YU + 50, "↑ Schnürring", "m-text-klein", "middle");
  var spurO = el("line", { x1: X0, y1: YO, x2: X0, y2: YO, "class": "m-spur" });
  var spurU = el("polyline", { points: X0 + "," + YU, "class": "m-spur" });
  var punktO = el("circle", { cx: X0, cy: YO, r: 11, "class": "m-signal" });
  var punktU = el("circle", { cx: X0, cy: YU, r: 11, "class": "m-signal" });

  /* ---------- Schaden (Aufgabe 3) ---------- */
  var schaden = 0;
  function kaputt(i) { // beschädigte Abschnitte gleichmäßig verteilen
    if (!schaden) { return false; }
    for (var k = 0; k < schaden; k++) { if (Math.floor(k * ABSCHNITTE / schaden) === i) { return true; } }
    return false;
  }
  function setzeSchaden(n) {
    schaden = n; $("schaden").value = n;
    $("schaden-wert").textContent = n + " von 8";
    myelin.forEach(function (r, i) { r.setAttribute("class", "m-myelin" + (kaputt(i) ? " kaputt" : "")); });
    zuruecksetzen();
    $("zeit-oben").textContent = "–"; $("zeit-unten").textContent = "–";
  }
  $("schaden").addEventListener("input", function () { setzeSchaden(Number(this.value)); });

  function zeitText(ms) {
    if (ms >= 1000) { return (ms / 1000).toFixed(2).replace(".", ",") + " s"; }
    return (Math.round(ms * 100) / 100).toString().replace(".", ",") + " ms";
  }
  function echteZeit() { var k = 0; for (var i = 0; i < ABSCHNITTE; i++) { if (kaputt(i)) { k++; } } return k * 125 + (ABSCHNITTE - k) * 1.25; }

  /* ---------- Wettlauf ---------- */
  var LANGSAM = 700, SPRUNG = 120, lauf = null;
  function zuruecksetzen() {
    if (lauf) { cancelAnimationFrame(lauf); lauf = null; }
    punktO.setAttribute("cx", X0); punktU.setAttribute("cx", X0);
    spurO.setAttribute("x2", X0); spurU.setAttribute("points", X0 + "," + YU);
  }
  function posUnten(t) { // Position der unteren Kugel nach t ms Zeitlupe
    var x = X0, pts = [X0 + "," + YU];
    for (var i = 0; i < ABSCHNITTE; i++) {
      var d = kaputt(i) ? LANGSAM : SPRUNG;
      if (t >= d) { t -= d; x += breite; pts.push(x + "," + (kaputt(i) ? YU : YU)); continue; }
      x += breite * (t / d);
      // Sprung: Bogen über den Abschnitt zeichnen
      pts.push(x + "," + (kaputt(i) ? YU : YU - 28 * Math.sin(Math.PI * t / d)));
      return { x: x, y: kaputt(i) ? YU : YU - 28 * Math.sin(Math.PI * t / d), pts: pts, fertig: false };
    }
    return { x: X1, y: YU, pts: pts, fertig: true };
  }
  function dauerUnten() { var s = 0; for (var i = 0; i < ABSCHNITTE; i++) { s += kaputt(i) ? LANGSAM : SPRUNG; } return s; }
  $("start").addEventListener("click", function () {
    zuruecksetzen();
    $("zeit-oben").textContent = "…"; $("zeit-unten").textContent = "…";
    var gesamtO = ABSCHNITTE * LANGSAM, gesamtU = dauerUnten(), start = null, untenFertig = false;
    function fertigUnten() { if (!untenFertig) { untenFertig = true; $("zeit-unten").textContent = zeitText(echteZeit()); } }
    function bild(ts) {
      if (start === null) { start = ts; }
      var t = ruhig ? 1e9 : ts - start;
      var xo = X0 + (X1 - X0) * Math.min(1, t / gesamtO);
      punktO.setAttribute("cx", xo); spurO.setAttribute("x2", xo);
      var u = posUnten(t);
      punktU.setAttribute("cx", u.x); punktU.setAttribute("cy", u.y); spurU.setAttribute("points", u.pts.join(" "));
      if (u.fertig) { punktU.setAttribute("cy", YU); fertigUnten(); }
      if (t >= gesamtO) { $("zeit-oben").textContent = "1,00 s"; gelaufen = true; vergleich(); lauf = null; return; }
      lauf = requestAnimationFrame(bild);
    }
    lauf = requestAnimationFrame(bild);
  });
  function vergleich() {
    if (!vermutung || schritt !== 3) { return; }
    var p = $("vergleich"); p.hidden = false;
    if (vermutung === "unten") { p.className = "lm-rueck gut"; p.innerHTML = "<b>Deine Vermutung stimmt.</b>Das untere Signal ist etwa 100-mal schneller am Muskel."; }
    else { p.className = "lm-rueck fast"; p.innerHTML = "<b>Das Modell zeigt etwas anderes als deine Vermutung.</b>Du hast " + TEXT[vermutung] + " vermutet. Das untere Signal ist etwa 100-mal schneller am Muskel. In Schritt 4 klärst du, warum."; }
  }

  /* ---------- Aufgabe 1: Ja/Nein ---------- */
  alle(".lm-tabelle tbody tr[data-loesung] td").forEach(function (td) {
    var box = document.createElement("div"); box.className = "jn"; box.setAttribute("role", "group");
    var zeile = td.parentNode.querySelector("th").textContent;
    box.setAttribute("aria-label", zeile + " (" + (td.getAttribute("data-spalte") === "0" ? "ohne" : "mit") + " Myelinscheide)");
    ["ja", "nein"].forEach(function (w) {
      var b = document.createElement("button"); b.type = "button"; b.textContent = w; b.setAttribute("aria-pressed", "false"); b.setAttribute("data-w", w);
      b.addEventListener("click", function () {
        Array.prototype.forEach.call(box.children, function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        td.className = ""; var m = td.querySelector(".marke"); if (m) { td.removeChild(m); }
      });
      box.appendChild(b);
    });
    td.appendChild(box);
  });
  $("pruefen-1").addEventListener("click", function () {
    var richtig = 0, offen = 0, fehler = [];
    alle(".lm-tabelle tbody tr[data-loesung]").forEach(function (tr) {
      var loes = tr.getAttribute("data-loesung").split(",");
      Array.prototype.forEach.call(tr.querySelectorAll("td"), function (td, i) {
        var m = td.querySelector(".marke"); if (m) { td.removeChild(m); }
        var gew = td.querySelector('[aria-pressed="true"]');
        if (!gew) { offen++; td.className = ""; return; }
        var ok = gew.getAttribute("data-w") === loes[i];
        td.className = ok ? "ok" : "nicht";
        var marke = document.createElement("span"); marke.className = "marke"; marke.textContent = ok ? "stimmt" : "noch nicht";
        td.appendChild(marke);
        if (ok) { richtig++; } else { fehler.push(i === 0 ? "obere" : "untere"); }
      });
    });
    var r = $("rueck-1"); r.hidden = false;
    if (offen) { r.className = "lm-rueck"; r.innerHTML = "<b>Noch " + offen + " Feld" + (offen > 1 ? "er" : "") + " offen.</b>Entscheide in jeder Zeile für beide Nervenfasern."; return; }
    if (richtig === 6) { r.className = "lm-rueck gut"; r.innerHTML = "<b>Alles richtig.</b>Geh weiter zu Schritt 4 und erkläre, warum das so ist."; return; }
    var faser = fehler.indexOf("obere") >= 0 && fehler.indexOf("untere") >= 0 ? "beide Nervenfasern" : "die " + fehler[0] + " Nervenfaser";
    r.className = "lm-rueck fast";
    r.innerHTML = "<b>" + richtig + " von 6 richtig.</b>Starte den Wettlauf noch einmal und schau besonders auf " + faser + ". Ändere dann die markierten Felder.";
  });

  /* ---------- Aufgabe 3: Zeiten ---------- */
  $("pruefen-3").addEventListener("click", function () {
    var gut = 0, leer = 0;
    alle(".lm-messung input").forEach(function (inp) {
      var n = Number(inp.getAttribute("data-soll")), soll = n * 125 + (8 - n) * 1.25;
      var wert = parseFloat(inp.value.replace(",", ".").replace(/[^\d.]/g, ""));
      if (isNaN(wert)) { leer++; return; }
      if (/s\s*$/i.test(inp.value) && !/ms/i.test(inp.value)) { wert = wert * 1000; }
      if (wert < 5) { wert = wert * 1000; } // Angabe in Sekunden
      if (Math.abs(wert - soll) <= soll * 0.05) { gut++; }
    });
    var r = $("rueck-3"); r.hidden = false;
    if (leer) { r.className = "lm-rueck"; r.innerHTML = "<b>Trag alle drei Zeiten ein.</b>Stell den Regler auf 1, 2 und 4 und starte jedes Mal den Wettlauf."; return; }
    if (gut === 3) { r.className = "lm-rueck gut"; r.innerHTML = "<b>Alle drei Zeiten stimmen.</b>Je mehr Abschnitte beschädigt sind, desto länger braucht das Signal. Beantworte jetzt b)."; return; }
    r.className = "lm-rueck fast"; r.innerHTML = "<b>" + gut + " von 3 Zeiten stimmen.</b>Lies die Zeit unter „mit Myelinscheide“ ab, nachdem das Signal am Muskel ist.";
  });

  setzeSchaden(0);
  zeige(1, false);
})();
