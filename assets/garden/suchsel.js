/* Garden (Portal-Fassung aus Entwurf 5, geschrieben von tools/garden-uebernehmen.py): Suchsel. Vorlage: assets/js/suchsel.js im echten Portal.
   Übersicht und Spiel auf einer Seite. Auswahl über #s-<id>.
   Bedienung: ziehen, oder ersten und letzten Buchstaben antippen, oder Pfeiltasten und Enter.
   Gefunden wird mit Zeichen (✓) und Text markiert, nie nur mit Farbe. Gespeichert wird nur auf diesem Gerät.
   ES5, keine Pfeilfunktionen (alte Tafeln). */
(function () {
  "use strict";
  var daten = JSON.parse(document.getElementById("su-daten").textContent);
  var SCHLUESSEL = "garden-suchsel";
  var $ = function (id) { return document.getElementById(id); };
  var spiel = $("su-spiel"), gitter = $("su-gitter"), liste = $("su-woerter"), rm = $("su-rm"), zaehler = $("su-zaehler");
  var schreib = $("su-schreib");
  var akt = null, zeilen = [], N = 0, M = 0, zellen = [], woerter = [], gefunden = 0, anker = null, tipp = null, ziehen = null, fokus = [0, 0];

  function neu(tag, kl, txt) { var x = document.createElement(tag); if (kl) x.className = kl; if (txt != null) x.textContent = txt; return x; }
  function hat(x, k) { return (" " + x.className + " ").indexOf(" " + k + " ") >= 0; }
  function dazu(x, k) { if (!hat(x, k)) x.className += " " + k; }
  function weg(x, k) { x.className = (" " + x.className + " ").replace(" " + k + " ", " ").replace(/^\s+|\s+$/g, ""); }
  function naechste(t, k) { while (t && t !== document) { if (t.className && hat(t, k)) return t; t = t.parentNode; } return null; }
  function lesen() { try { return JSON.parse(localStorage.getItem(SCHLUESSEL)) || {}; } catch (x) { return {}; } }
  function merken(f) { try { var s = lesen(); f(s); localStorage.setItem(SCHLUESSEL, JSON.stringify(s)); } catch (x) {} }
  function finde(id) { for (var i = 0; i < daten.length; i++) if (daten[i].id === id) return daten[i]; return null; }
  function meldung(t, art) { rm.textContent = t; rm.className = "lm-g-rm" + (art ? " " + art : ""); }
  function zaehlerText() { zaehler.textContent = gefunden + " von " + woerter.length + " Wörtern gefunden"; }

  /* Fach-Filter */
  var fk = document.querySelectorAll(".su-g-fknopf"), gruppen = document.querySelectorAll(".su-g-fach");
  [].forEach.call(fk, function (b) {
    b.addEventListener("click", function () {
      var f = b.getAttribute("data-f"), n = 0;
      [].forEach.call(fk, function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      [].forEach.call(gruppen, function (g) { var an = !f || g.getAttribute("data-fach") === f; g.hidden = !an; if (an) n += g.querySelectorAll(".su-g-wahl").length; });
      $("su-zahl").textContent = n + " Suchsel";
    });
  });

  function linie(a, b) {
    var dr = b[0] - a[0], dc = b[1] - a[1], out = [], k, s;
    if (Math.abs(dr) >= Math.abs(dc)) { s = dr < 0 ? -1 : 1; for (k = 0; k <= Math.abs(dr); k++) out.push([a[0] + s * k, a[1]]); }
    else { s = dc < 0 ? -1 : 1; for (k = 0; k <= Math.abs(dc); k++) out.push([a[0], a[1] + s * k]); }
    return out;
  }
  function buchstaben(l) { return l.map(function (p) { return zeilen[p[0]].charAt(p[1]); }).join(""); }
  function alleZellen(f) { for (var i = 0; i < N; i++) for (var j = 0; j < M; j++) f(zellen[i][j]); }
  function loescheVorschau() { alleZellen(function (z) { weg(z, "wahl"); weg(z, "anker"); }); }
  function vorschau(a, b) {
    loescheVorschau(); if (!a) return;
    dazu(zellen[a[0]][a[1]], "anker");
    if (b) linie(a, b).forEach(function (p) { dazu(zellen[p[0]][p[1]], "wahl"); });
  }
  function loescheTipp() { if (tipp) { weg(zellen[tipp[0]][tipp[1]], "tipp"); tipp = null; } }

  function markiere(w, l, still) {
    w.zellen = l;
    l.forEach(function (p) {
      var z = zellen[p[0]][p[1]]; dazu(z, "ok");
      if (z.getAttribute("aria-label").indexOf("gefunden") < 0) z.setAttribute("aria-label", z.getAttribute("aria-label") + ", gefunden");
    });
    dazu(w.li, "gefunden"); w.box.textContent = "✓"; w.sr.textContent = w.text + ", gefunden";
    gefunden++; zaehlerText();
    if (!still) merken(function (s) { s.gefunden = s.gefunden || {}; var g = s.gefunden[akt.id] || []; g.push([w.wort, l[0], l[l.length - 1]]); s.gefunden[akt.id] = g; });
  }

  function pruefe(a, b) {
    loescheVorschau(); anker = null; loescheTipp();
    var l = linie(a, b);
    if (l.length < 2) { meldung("Ziehe bis zum letzten Buchstaben des Wortes."); return; }
    var s = buchstaben(l), r = s.split("").reverse().join(""), t = null;
    woerter.forEach(function (w) { if (!t && (w.wort === s || w.wort === r)) t = w; });
    if (!t) { meldung("✗ Das ist kein Wort aus der Liste. Versuche es noch einmal.", "falsch"); return; }
    if (t.zellen) { meldung("Das Wort „" + t.text + "“ hast du schon gefunden."); return; }
    markiere(t, l);
    if (gefunden === woerter.length) meldung("✓ Geschafft! Du hast alle " + woerter.length + " Wörter gefunden.", "richtig");
    else meldung("✓ Gefunden: " + t.text + ". Noch " + (woerter.length - gefunden) + " offen.", "richtig");
  }

  function pos(z) { return [+z.getAttribute("data-r"), +z.getAttribute("data-c")]; }
  function zelleAus(e) { var t = naechste(document.elementFromPoint(e.clientX, e.clientY), "su-g-zelle"); return t && gitter.contains(t) ? pos(t) : null; }
  function setzeFokus(p, echt) { zellen[fokus[0]][fokus[1]].tabIndex = -1; fokus = p; zellen[p[0]][p[1]].tabIndex = 0; if (echt) zellen[p[0]][p[1]].focus(); }
  function tippe(p, tastatur) {
    loescheTipp();
    if (!anker) { anker = p; vorschau(anker, null); meldung("Start gesetzt: Zeile " + (p[0] + 1) + ", Spalte " + (p[1] + 1) + (tastatur ? ". Gehe zum letzten Buchstaben und drücke Enter." : ". Tippe jetzt den letzten Buchstaben an.")); }
    else if (anker[0] === p[0] && anker[1] === p[1]) { anker = null; vorschau(null); meldung("Start aufgehoben."); }
    else pruefe(anker, p);
  }

  function bewegt(e) {
    if (!ziehen) return; var p = zelleAus(e); if (!p) return;
    if (p[0] !== ziehen.ende[0] || p[1] !== ziehen.ende[1]) {
      ziehen.ende = p;
      if (p[0] !== ziehen.start[0] || p[1] !== ziehen.start[1]) { ziehen.bewegt = true; anker = null; vorschau(ziehen.start, p); }
    }
  }
  function ende() { document.removeEventListener("pointermove", bewegt); document.removeEventListener("pointerup", los); document.removeEventListener("pointercancel", abbruch); }
  function los(e) {
    var z = ziehen; ende(); ziehen = null; if (!z) return;
    var p = zelleAus(e) || z.ende; setzeFokus(z.start, false);
    if (z.bewegt && (p[0] !== z.start[0] || p[1] !== z.start[1])) { pruefe(z.start, p); return; }
    tippe(z.start, false);
  }
  function abbruch() { ende(); ziehen = null; if (!anker) vorschau(null); }
  gitter.addEventListener("pointerdown", function (e) {
    if (e.button != null && e.button > 0) return;
    var p = zelleAus(e); if (!p) return;
    e.preventDefault(); loescheTipp();
    ziehen = { start: p, ende: p, bewegt: false };
    if (!anker) vorschau(p, null);
    document.addEventListener("pointermove", bewegt); document.addEventListener("pointerup", los); document.addEventListener("pointercancel", abbruch);
  });
  gitter.addEventListener("click", function (e) {
    if (e.detail !== 0) return;
    var t = naechste(e.target, "su-g-zelle"); if (t) tippe(pos(t), true);
  });
  gitter.addEventListener("keydown", function (e) {
    var t = naechste(e.target, "su-g-zelle"); if (!t) return;
    var r = pos(t)[0], c = pos(t)[1], p = null, k = e.key;
    if (k === "ArrowRight") p = [r, Math.min(M - 1, c + 1)];
    else if (k === "ArrowLeft") p = [r, Math.max(0, c - 1)];
    else if (k === "ArrowDown") p = [Math.min(N - 1, r + 1), c];
    else if (k === "ArrowUp") p = [Math.max(0, r - 1), c];
    else if (k === "Escape" && anker) { anker = null; vorschau(null); meldung("Start aufgehoben."); return; }
    if (!p) return;
    e.preventDefault(); setzeFokus(p, true); if (anker) vorschau(anker, p);
  });

  function suche(wort) {
    for (var r = 0; r < N; r++) for (var c = 0; c < M; c++) {
      if (c + wort.length <= M && zeilen[r].substr(c, wort.length) === wort) return { p: [r, c], richtung: "waagerecht" };
      if (r + wort.length <= N) { var s = ""; for (var k = 0; k < wort.length; k++) s += zeilen[r + k].charAt(c); if (s === wort) return { p: [r, c], richtung: "senkrecht" }; }
    }
    return null;
  }
  $("su-tipp").addEventListener("click", function () {
    loescheTipp(); anker = null; loescheVorschau();
    var offen = woerter.filter(function (w) { return !w.zellen && suche(w.wort); });
    if (!offen.length) { meldung(gefunden === woerter.length ? "Du hast schon alle Wörter gefunden." : "Für die übrigen Wörter gibt es keinen Tipp."); return; }
    var w = offen[Math.floor(Math.random() * offen.length)], s = suche(w.wort);
    tipp = s.p; dazu(zellen[s.p[0]][s.p[1]], "tipp");
    meldung("Tipp: Ein Wort mit " + w.wort.length + " Buchstaben beginnt beim markierten Buchstaben in Zeile " + (s.p[0] + 1) + ", Spalte " + (s.p[1] + 1) + ". Es steht " + s.richtung + ".");
  });
  $("su-neu").addEventListener("click", function () {
    merken(function (s) { if (s.gefunden) delete s.gefunden[akt.id]; });
    zeigen(akt.id, false); meldung("Alles zurückgesetzt. Viel Erfolg!");
  });
  schreib.addEventListener("input", function () { merken(function (s) { s.text = s.text || {}; s.text[akt.id] = schreib.value; }); });

  function zeigen(id, springen) {
    var d = finde(id); if (!d) return;
    akt = d; zeilen = d.gitter.split("|"); N = zeilen.length; M = zeilen[0].length;
    gefunden = 0; anker = null; tipp = null; fokus = [0, 0];
    spiel.hidden = false;
    $("su-titel").textContent = d.titel;
    $("su-ort").textContent = d.fach + ", " + d.klasse + (d.reihe && d.reihe !== "Suchsel" ? ", Thema " + d.reihe : "");
    $("su-a1").innerHTML = "";
    var b1 = neu("b", null, "Suche"); $("su-a1").appendChild(b1);
    $("su-a1").appendChild(document.createTextNode(" die " + d.woerter.length + " Fachbegriffe aus der Wortliste im Gitter und markiere sie."));
    $("su-a2").innerHTML = ""; $("su-a2").appendChild(neu("b", null, d.op)); $("su-a2").appendChild(document.createTextNode(" " + d.auftrag));
    $("su-n2").textContent = ["●○○", "●●○", "●●●"][d.stufe - 1]; $("su-n2").title = "Niveau " + ["Mindest", "Regel", "Erweiterung"][d.stufe - 1];
    var h = $("su-hilfe"); h.innerHTML = "";
    if (d.hilfe.length) {
      var box = neu("div", "lm-g-hilfe"); box.appendChild(neu("p", "lm-g-hilfe-titel", "Satzbausteine"));
      var ul = neu("ul"); d.hilfe.forEach(function (x) { ul.appendChild(neu("li", null, x)); }); box.appendChild(ul); h.appendChild(box);
    }
    $("su-pdf").href = d.pdf;
    var st = lesen(); schreib.value = (st.text && st.text[d.id]) || "";

    /* Gitter */
    gitter.innerHTML = ""; zellen = [];
    gitter.setAttribute("aria-label", "Buchstabengitter mit " + N + " Zeilen und " + M + " Spalten");
    for (var r = 0; r < N; r++) {
      var zeile = neu("div", "su-g-zeile"); zeile.setAttribute("role", "row"); zellen[r] = []; zeile.style.gridTemplateColumns = "repeat(" + M + ", minmax(0, 1fr))";
      for (var c = 0; c < M; c++) {
        var z = neu("button", "su-g-zelle", zeilen[r].charAt(c)); z.type = "button";
        z.setAttribute("role", "gridcell"); z.setAttribute("data-r", r); z.setAttribute("data-c", c);
        z.setAttribute("aria-label", zeilen[r].charAt(c) + ", Zeile " + (r + 1) + ", Spalte " + (c + 1));
        z.tabIndex = (r === 0 && c === 0) ? 0 : -1; zeile.appendChild(z); zellen[r][c] = z;
      }
      gitter.appendChild(zeile);
    }
    /* Wortliste mit Kästchen und Silben */
    liste.innerHTML = "";
    woerter = d.woerter.map(function (w) {
      var li = neu("li"), box = neu("span", "su-g-box"), sicht = neu("span", null, w[1]), text = w[1].replace(/-/g, ""), sr = neu("span", "vh", text + ", noch offen");
      box.setAttribute("aria-hidden", "true"); sicht.setAttribute("aria-hidden", "true");
      li.appendChild(box); li.appendChild(sicht); li.appendChild(sr); liste.appendChild(li);
      return { wort: w[0], text: text, li: li, box: box, sr: sr, zellen: null };
    });
    zaehlerText(); meldung("");
    (st.gefunden && st.gefunden[d.id] || []).forEach(function (g) {
      woerter.forEach(function (w) { if (w.wort === g[0] && !w.zellen) markiere(w, linie(g[1], g[2]), true); });
    });
    [].forEach.call(document.querySelectorAll(".su-g-wahl"), function (a) { if (a.getAttribute("data-id") === d.id) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
    merken(function (s) { s.zuletzt = d.id; });
    if (springen) { spiel.scrollIntoView(); $("su-titel").focus(); }
  }

  function ausHash(springen) { var m = /^#s-(.+)$/.exec(location.hash); if (m && finde(m[1])) { zeigen(m[1], springen); return true; } return false; }
  window.addEventListener("hashchange", function () { ausHash(true); });
  if (!ausHash(true)) { var z = lesen().zuletzt; if (z && finde(z)) zeigen(z, false); }
})();
