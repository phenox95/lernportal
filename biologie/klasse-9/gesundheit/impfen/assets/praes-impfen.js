/* Lernportal – Spiel, Labor, Simulation, Schätzung, Sammler, Blitzlicht und Rollenkarten für die drei Impfen-Präsentationen.
   Folien: ../../quelle/impfen.py, Rollentexte: rollen.js. ES5, ohne Bibliothek. Jeder Teil läuft nur, wenn er auf der Seite steht. */
(function () {
  "use strict";
  function alle(s, r) { return [].slice.call((r || document).querySelectorAll(s)); }
  function eins(s, r) { return (r || document).querySelector(s); }
  function neu(tag, klasse, text) { var e = document.createElement(tag); if (klasse) e.className = klasse; if (text !== undefined) e.textContent = text; return e; }
  function punkt(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "."); }
  function komma(n) { return n.toFixed(1).replace(".", ","); }
  function mische(a) { for (var i = a.length - 1, j, t; i > 0; i--) { j = Math.floor(Math.random() * (i + 1)); t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  alle(".im-regler").forEach(function (r) { r.addEventListener("touchstart", function (e) { e.stopPropagation(); }); });

  /* Impuls: Wörter antippen und markieren */
  alle("[data-woerter]").forEach(function (el) {
    var teile = el.textContent.split(" "); el.textContent = "";
    teile.forEach(function (w, i) {
      var s = neu("span", "im-wort", w);
      s.addEventListener("click", function () { s.classList.toggle("an"); });
      el.appendChild(s); if (i < teile.length - 1) el.appendChild(document.createTextNode(" "));
    });
  });

  /* Rollenkarten, Materialpool und Beispiel aus rollen.js */
  alle("[data-im-karte]").forEach(function (el) {
    var k = el.getAttribute("data-im-karte"), c = k === "pool" ? window.impfPoolKarte() : k === "beispiel" ? window.impfBeispielKarte() : window.impfRolleKarte(k.charAt(0), k.length > 1);
    if (c) el.innerHTML = c.html;
  });

  /* Spiel „Der Ausbruch“: 4 Reihen mit 5 Feldern */
  alle("[data-ausbruch]").forEach(function (root) {
    var FELD = { "1": ["GGNGGNGUGUGGUUNGGGUG", 7], "2": ["GGGGGGUGGGGGNGGGGGGG", 6] },
      gitter = eins(".im-gitter", root), wahl = alle("[data-feld]", root), zufall = eins(".im-zufall", root), regler = eins(".im-regler", root), melde = eins(".im-melde", root),
      weiter = eins(".im-weiter", root), film = eins(".im-film", root), art = "1", typ = [], krank = [], start = -1, runde = 0, aus = false, uhr = 0;
    function nachbarn(i) { var r = Math.floor(i / 5), c = i % 5, n = []; if (r > 0) n.push(i - 5); if (r < 3) n.push(i + 5); if (c > 0) n.push(i - 1); if (c < 4) n.push(i + 1); return n; }
    function halt() { clearInterval(uhr); uhr = 0; film.textContent = "Abspielen"; }
    function mal() {
      var e = 0, n = 0;
      gitter.innerHTML = "";
      typ.forEach(function (t, i) {
        var ist = krank[i] >= 0, b = neu("button", "im-feld " + t + (ist ? " krank" : "") + (ist && krank[i] === runde && runde ? " frisch" : ""));
        b.type = "button"; b.appendChild(neu("small", "", String.fromCharCode(65 + Math.floor(i / 5)) + (i % 5 + 1))); b.appendChild(neu("b", "", t));
        if (ist) { b.appendChild(neu("i", "", krank[i] ? krank[i] : "Start")); e++; if (t === "N") n++; }
        b.addEventListener("click", function () { if (i === start) return; typ[i] = t === "G" ? "U" : t === "U" ? "N" : "G"; zurueck(); });
        gitter.appendChild(b);
      });
      eins(".im-e", root).textContent = e; eins(".im-r", root).textContent = runde; eins(".im-n", root).textContent = n;
      melde.textContent = start < 0 ? "Keine ungeimpfte Person: Es gibt keinen Ausbruch." : aus ? "Stopp: In dieser Runde ist niemand neu erkrankt." : "";
      weiter.disabled = film.disabled = aus || start < 0;
    }
    function zurueck() { krank = typ.map(function () { return -1; }); runde = 0; aus = false; if (start >= 0) krank[start] = 0; halt(); mal(); }
    function lade() {
      if (FELD[art]) { typ = FELD[art][0].split(""); start = FELD[art][1]; }
      else {
        var g = Math.round(regler.value / 5), rest = 20 - g, n = Math.min(Math.floor(rest / 4), Math.max(rest - 1, 0)), u = [], i;
        typ = []; for (i = 0; i < 20; i++) typ.push(i < g ? "G" : i < g + n ? "N" : "U");
        mische(typ); typ.forEach(function (t, k) { if (t === "U") u.push(k); });
        start = u.length ? u[Math.floor(Math.random() * u.length)] : -1;
      }
      zurueck();
    }
    function schritt() {
      if (aus || start < 0) return;
      var dazu = [];
      krank.forEach(function (v, i) { if (v === runde) nachbarn(i).forEach(function (k) { if (typ[k] !== "G" && krank[k] < 0 && dazu.indexOf(k) < 0) dazu.push(k); }); });
      if (dazu.length) { runde++; dazu.forEach(function (k) { krank[k] = runde; }); } else { aus = true; halt(); }
      mal();
    }
    weiter.addEventListener("click", schritt);
    film.addEventListener("click", function () { if (uhr) { halt(); return; } film.textContent = "Pause"; uhr = setInterval(schritt, 900); schritt(); });
    eins(".im-zurueck", root).addEventListener("click", zurueck);
    wahl.forEach(function (b) {
      b.addEventListener("click", function () { art = b.getAttribute("data-feld"); wahl.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); }); zufall.style.visibility = art === "r" ? "visible" : "hidden"; lade(); });
    });
    regler.addEventListener("input", function () { eins(".im-quote", root).textContent = regler.value; lade(); });
    eins(".im-mischen", root).addEventListener("click", lade);
    lade();
  });

  /* Ausbruch in einer Gruppe mit 100 Menschen: quote in Prozent, jede Person wählt k zufällige Kontakte */
  var N = 100;
  function ausbruch(quote, k) {
    var geimpft = [], krank = [], netz = [], offen = [], i, c, o, s, zahl = 0, reihe = [];
    for (i = 0; i < N; i++) { geimpft.push(i < quote); netz.push([]); krank.push(false); }
    mische(geimpft);
    for (i = 0; i < N; i++) for (c = 0; c < k; c++) { o = Math.floor(Math.random() * (N - 1)); if (o >= i) o++; netz[i].push(o); netz[o].push(i); }
    for (i = 0; i < N; i++) if (!geimpft[i]) offen.push(i);
    if (offen.length) { s = offen[Math.floor(Math.random() * offen.length)]; krank[s] = true; zahl = 1; reihe = [s]; }
    function weiter(y) { if (!geimpft[y] && !krank[y]) { krank[y] = true; zahl++; reihe.push(y); } }
    while (reihe.length) netz[reihe.shift()].forEach(weiter);
    return { geimpft: geimpft, krank: krank, zahl: zahl };
  }
  function schnitt(quote, k) { var s = 0, i; for (i = 0; i < 100; i++) s += ausbruch(quote, k).zahl; return s / 100; }
  function punkte(ziel, r) { ziel.innerHTML = ""; for (var i = 0; i < N; i++) ziel.appendChild(neu("i", r.geimpft[i] ? "" : r.krank[i] ? "K" : "U")); }

  alle("[data-labor]").forEach(function (root) {
    var q = eins(".im-lq", root), k = eins(".im-lk", root);
    function mal() {
      var r = ausbruch(+q.value, +k.value);
      eins(".im-lqw", root).textContent = q.value; eins(".im-lkw", root).textContent = k.value;
      punkte(eins(".im-punkte", root), r); eins(".im-l1", root).textContent = r.zahl; eins(".im-l2", root).textContent = komma(schnitt(+q.value, +k.value));
    }
    q.addEventListener("input", mal); k.addEventListener("input", mal); eins(".im-los", root).addEventListener("click", mal); mal();
  });

  alle("[data-im-vergleich]").forEach(function (root) {
    function mal() { alle("[data-quote]", root).forEach(function (f) { var quote = +f.getAttribute("data-quote"), r = ausbruch(quote, 18); punkte(eins(".im-punkte", f), r); eins(".im-l1", f).textContent = r.zahl; eins(".im-l2", f).textContent = komma(schnitt(quote, 18)); }); }
    eins(".im-los", root).addEventListener("click", mal); mal();
  });

  /* Schätzfrage: Säulen erscheinen erst nach dem Auflösen */
  alle("[data-im-schaetzen]").forEach(function (root) {
    var r = eins(".im-regler", root), echt = 5412;
    r.addEventListener("input", function () { eins(".im-wert", root).textContent = punkt(r.value); });
    eins(".im-los", root).addEventListener("click", function () {
      var ich = +r.value, W = [ich, 2289, echt], max = Math.max(ich, echt);
      alle(".im-saeule", root).forEach(function (s, i) { var h = Math.max(3, W[i] / max * 210); s.setAttribute("height", h); s.setAttribute("y", 270 - h); });
      alle(".im-zahl", root).forEach(function (t, i) { t.textContent = punkt(W[i]); t.setAttribute("y", 258 - Math.max(3, W[i] / max * 210)); });
      eins(".im-auf", root).style.visibility = "visible";
      eins(".im-melde", root).innerHTML = (Math.abs(ich - echt) <= 500 ? "Sehr nah dran! Es sind <b>5.412</b> Fälle. Das ist " : ich < echt ? "Es sind mehr: <b>5.412</b> Fälle. Das ist " : "Es sind weniger: <b>5.412</b> Fälle. Das ist trotzdem ") + "der höchste Wert seit 1991.";
    });
  });

  /* Argumente der Klasse sammeln, Zustimmung zählen, das stärkste steht oben */
  alle("[data-argumente]").forEach(function (root) {
    var ein = eins("input", root), kasten = eins(".im-liste", root), L = [];
    function mal() {
      kasten.innerHTML = "";
      L.slice().sort(function (a, b) { return b.n - a.n || a.nr - b.nr; }).forEach(function (x) {
        var z = neu("p", "im-arg"), b = neu("button", "", "✓ " + x.n);
        b.type = "button"; b.setAttribute("aria-label", "Zustimmen, bisher " + x.n); b.addEventListener("click", function () { x.n++; mal(); });
        z.appendChild(neu("span", "", x.t)); z.appendChild(b); kasten.appendChild(z);
      });
    }
    function dazu() { var t = ein.value.replace(/^\s+|\s+$/g, ""); if (!t) return; L.push({ t: t, n: 0, nr: L.length }); ein.value = ""; mal(); }
    ein.addEventListener("keydown", function (e) { e.stopPropagation(); if (e.key === "Enter") dazu(); });
    eins(".im-dazu", root).addEventListener("click", dazu);
  });

  /* Blitzlicht: gleiche Namen zählen gemeinsam (Doppelstunde: Folie 1 und 2) */
  var STAND = {}, BLITZ = alle("[data-blitz]");
  function blitz(name) {
    var S = STAND[name], max = Math.max(1, S[0], S[1], S[2]);
    BLITZ.forEach(function (root) {
      if (root.getAttribute("data-blitz") !== name) return;
      alle(".im-bz", root).forEach(function (f, i) { eins("b", f).textContent = S[i]; eins("i", f).style.height = Math.max(4, S[i] / max * 170) + "px"; });
    });
  }
  BLITZ.forEach(function (root) {
    var name = root.getAttribute("data-blitz"); STAND[name] = STAND[name] || [0, 0, 0];
    alle(".im-bz", root).forEach(function (f, i) {
      eins(".im-plus", f).addEventListener("click", function () { STAND[name][i]++; blitz(name); });
      eins(".im-minus", f).addEventListener("click", function () { STAND[name][i] = Math.max(0, STAND[name][i] - 1); blitz(name); });
    });
    blitz(name);
  });

  /* Exit-Ticket: Rückmeldung, wenn alles abgehakt ist */
  alle("[data-im-fertig]").forEach(function (root) {
    root.addEventListener("click", function () { eins(".im-geschafft", root).style.visibility = alle(".ub-haken", root).every(function (b) { return b.getAttribute("aria-pressed") === "true"; }) ? "visible" : "hidden"; });
  });
})();
