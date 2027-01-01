/* Lehrkraft-Begleitansicht: Phasen wechseln, Zeit messen, Folien mit und ohne Lösung zeigen.
   Diese Datei ist öffentlich und enthält keine Inhalte einer Stunde. Sie läuft erst nach dem Entschlüsseln.
   Im <head> ohne defer laden, damit die Darstellung (Hell/Dunkel, Schriftgröße) vor dem ersten Zeichnen steht. */
(function () {
  "use strict";
  var LESEN = "garden.lesen", W = document.documentElement;
  function lesen() { try { return JSON.parse(localStorage.getItem(LESEN) || "{}") || {}; } catch (e) { return {}; } }
  (function () { var p = lesen(); Object.keys(p).forEach(function (k) { if (/^[a-z]+$/.test(k)) W.setAttribute("data-" + k, p[k]); }); })();

  function alle(s, w) { return Array.prototype.slice.call((w || document).querySelectorAll(s)); }
  function zeit(s) { var a = Math.abs(s), m = Math.floor(a / 60), r = a % 60; return (s < 0 ? "+" : "") + (m < 10 ? "0" : "") + m + ":" + (r < 10 ? "0" : "") + r; }

  function los() {
    alle("[data-darstellung]").forEach(function (k) {
      function text() { k.textContent = W.getAttribute("data-theme") === "dunkel" ? "Helle Darstellung" : "Dunkle Darstellung"; }
      k.addEventListener("click", function () {
        var p = lesen(); p.theme = W.getAttribute("data-theme") === "dunkel" ? "papier" : "dunkel";
        W.setAttribute("data-theme", p.theme);
        try { localStorage.setItem(LESEN, JSON.stringify(p)); } catch (e) { /* ohne Speicher */ }
        text();
      });
      text();
    });

    var teile = alle(".lb-teil"); if (!teile.length) return;
    var el = function (i) { return document.getElementById(i); };
    var liste = el("lb-liste"), wahl = el("lb-wahl"), rest = el("lb-rest"), start = el("lb-start"), neu = el("lb-neu"), gesamt = el("lb-gesamt");
    var plan = gesamt.getAttribute("data-plan"), eintraege = alle("button", liste);
    /* Zeiten über die Uhr messen: Das iPad bremst Zähler, wenn der Bildschirm ruht. */
    var jetzt = 0, laeuft = false, seit = 0, inPhase = 0, insgesamt = 0, takt = null;

    function lauf() { return laeuft ? (Date.now() - seit) / 1000 : 0; }
    function malen() {
      var min = +teile[jetzt].getAttribute("data-min") || 0, r = Math.round(min * 60 - inPhase - lauf());
      rest.textContent = jetzt ? zeit(r) : "––:––"; rest.classList.toggle("ueber", jetzt > 0 && r < 0);
      gesamt.textContent = zeit(Math.round(insgesamt + lauf())) + " von " + plan + " Min.";
      start.textContent = laeuft ? "Pause" : insgesamt || inPhase ? "Weiter" : "Start";
    }
    function halten() { var l = lauf(); inPhase += l; insgesamt += l; seit = Date.now(); }
    function wach() { try { if (navigator.wakeLock) navigator.wakeLock.request("screen").catch(function () {}); } catch (e) { /* ohne Sperre */ } }
    function klapp(auf) { liste.hidden = !auf; wahl.setAttribute("aria-expanded", auf ? "true" : "false"); }
    function zeige(i, still) {
      if (i < 0 || i >= teile.length) return;
      halten(); inPhase = 0; jetzt = i;
      teile.forEach(function (t, j) { t.classList.toggle("an", j === i); });
      eintraege.forEach(function (b, j) { b.setAttribute("aria-current", j === i ? "true" : "false"); });
      wahl.textContent = (i ? i + " von " + (teile.length - 1) + " · " : "") + teile[i].getAttribute("data-name");
      el("lb-vor").disabled = i === 0; el("lb-nach").disabled = i === teile.length - 1;
      klapp(false); malen();
      if (!still) { window.scrollTo(0, 0); try { history.replaceState(null, "", i ? "#" + i : location.pathname); } catch (e) { /* egal */ } }
    }
    start.addEventListener("click", function () {
      if (laeuft) { halten(); laeuft = false; clearInterval(takt); malen(); return; }
      if (!jetzt) zeige(1);
      laeuft = true; seit = Date.now(); takt = setInterval(malen, 500); wach(); malen();
    });
    neu.addEventListener("click", function () { halten(); inPhase = 0; malen(); });
    el("lb-vor").addEventListener("click", function () { zeige(jetzt - 1); });
    el("lb-nach").addEventListener("click", function () { zeige(jetzt + 1); });
    alle("[data-weiter]").forEach(function (b) { b.addEventListener("click", function () { zeige(jetzt + 1); }); });
    eintraege.forEach(function (b, i) { b.addEventListener("click", function () { zeige(i); }); });
    wahl.addEventListener("click", function () { klapp(liste.hidden); });
    document.addEventListener("click", function (e) { if (!liste.hidden && !liste.contains(e.target) && e.target !== wahl) klapp(false); });
    document.addEventListener("visibilitychange", function () { if (laeuft && !document.hidden) { wach(); malen(); } });
    window.addEventListener("hashchange", function () { var n = parseInt(location.hash.slice(1), 10) || 0; if (n !== jetzt) zeige(n); });

    /* Folien: Reiter je Folie, Knopf „Mit Lösungen“, Tippen aufs Bild vergrößert */
    alle(".lb-folien").forEach(function (g) {
      var f = alle(".lb-folie", g), r = alle(".lb-reiter button", g);
      r.forEach(function (b, i) { b.addEventListener("click", function () {
        f.forEach(function (x, j) { x.hidden = j !== i; }); r.forEach(function (x, j) { x.setAttribute("aria-pressed", j === i ? "true" : "false"); });
      }); });
      f.forEach(function (x) {
        var k = x.querySelector("[data-loesung]");
        if (k) k.addEventListener("click", function () { k.setAttribute("aria-pressed", x.classList.toggle("offen") ? "true" : "false"); });
        var b = x.querySelector(".bild");
        b.addEventListener("click", function () {
          var im = alle("img", b), q = im[x.classList.contains("offen") && im[1] ? 1 : 0], d = document.createElement("button"), n = document.createElement("img");
          d.type = "button"; d.className = "lb-gross"; d.setAttribute("aria-label", "Bild schließen"); n.src = q.src; n.alt = q.alt; d.appendChild(n);
          function zu() { d.remove(); document.removeEventListener("keydown", esc); b.focus(); }
          function esc(e) { if (e.key === "Escape") zu(); }
          d.addEventListener("click", zu); document.addEventListener("keydown", esc); document.body.appendChild(d); d.focus();
        });
      });
    });
    var h = parseInt(location.hash.slice(1), 10) || 0;
    zeige(h < teile.length ? h : 0, true);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", los); else los();
})();
