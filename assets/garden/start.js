/* Entwurf 5 „Garden“: Startseite. Suche beim Tippen, Zuletzt geöffnet, Impuls der Woche nach Datum.
   Vorlage: initHome, initZuletzt und initImpuls in assets/js/app.js des Portals. Sendet nichts. ES5 für alte Tafeln. */
(function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  function esc(t) { var d = document.createElement("div"); d.textContent = t == null ? "" : String(t); return d.innerHTML; }
  function falten(t) { return String(t || "").toLowerCase().replace(/ä/g, "a").replace(/ö/g, "o").replace(/ü/g, "u").replace(/ß/g, "ss"); }

  /* ---------- Suche ---------- */
  var I = window.START_INDEX || [], q = $("q"), box = $("sx-treffer");
  I.forEach(function (x) { x.f2 = falten(x.x + " " + x.t); });
  var FAKTEN = /fake|mythos|mythen|stimmt|fakten|desinformation|falschmeldung|lüge|luge|quelle|glaub|gerücht|geruecht/i;
  function suchen() {
    var roh = q.value.replace(/^\s+|\s+$/g, "");
    if (!roh) { box.hidden = true; box.innerHTML = ""; return; }
    var teile = falten(roh).split(/\s+/), kl = /(?:klasse|kl\.?)\s*(\d+)/i.exec(roh);
    var treffer = I.filter(function (x) {
      if (kl && x.k.indexOf(kl[1]) < 0) return false;
      return teile.every(function (w) { return /^(klasse|kl\.?|\d+)$/.test(w) && kl ? true : x.f2.indexOf(w) >= 0; });
    });
    treffer.sort(function (a, b) { var s = falten(roh); return (falten(a.t).indexOf(s) < 0) - (falten(b.t).indexOf(s) < 0); });
    var h = "";
    if (FAKTEN.test(roh)) h += '<li><a href="fakten/"><b>Fakten-Check: Stimmt das wirklich?</b><span class="klein neben">Mythen prüfen, Quellen prüfen, Gespräche führen</span></a></li>';
    h += treffer.slice(0, 7).map(function (x) {
      return '<li><a href="' + esc(x.h) + '"><b>' + esc(x.t) + '</b><span class="klein neben">' + esc(x.a + " · " + x.f + " · " + x.k) + "</span></a></li>";
    }).join("");
    box.innerHTML = h
      ? '<ul>' + h + '</ul>' + (treffer.length > 7 ? '<p class="klein"><a href="alle/?q=' + encodeURIComponent(roh) + '">Alle ' + treffer.length + ' Treffer zeigen</a></p>' : "")
      : '<p class="klein">Dazu gibt es noch kein Material. Versuche ein anderes Wort.</p>';
    box.hidden = false;
  }
  if (q && box) {
    q.addEventListener("input", suchen);
    q.addEventListener("keydown", function (e) { if ((e.key === "Escape" || e.key === "Esc") && q.value) { q.value = ""; suchen(); } });
  }

  /* ---------- Zuletzt geöffnet (garden.js merkt die Seiten) ---------- */
  var zb = $("sx-zuletzt"), zl = $("sx-zuletzt-liste"), KEY = "garden.zuletzt";
  function zuletzt() {
    var l = [];
    try { l = JSON.parse(localStorage.getItem(KEY) || "[]") || []; } catch (x) { l = []; }
    l = l.filter(function (x) { return x && x.u && x.t; }).slice(0, 3);
    if (!l.length) { zb.hidden = true; return; }
    zl.innerHTML = l.map(function (x) { return '<li><a href="' + esc(x.u) + '">' + esc(x.t) + "</a></li>"; }).join("");
    zb.hidden = false;
  }
  if (zb) {
    zuletzt();
    $("sx-leeren").addEventListener("click", function () { try { localStorage.removeItem(KEY); } catch (x) {} zb.hidden = true; if (q) q.focus(); });
  }

  /* ---------- Impuls der Woche: es gilt der letzte Eintrag, dessen Datum erreicht ist (Vorschau ?impuls=JJJJ-MM-TT) ---------- */
  var W = window.START_IMPULSE || [], ziel = $("sx-impuls");
  if (ziel && W.length) {
    var p = /[?&]impuls=(\d{4}-\d{2}-\d{2})/.exec(location.search), d = new Date();
    var heute = p ? p[1] : d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2);
    var w = null;
    W.forEach(function (x) { if (!x.ab || x.ab <= heute) w = x; });
    if (!w) w = W[0];
    var jetzt = ziel.querySelector(".sx-frage");
    if (w && (!jetzt || jetzt.textContent !== w.q)) {
      var mit = w.ti.length > 1 && (w.e || w.m.length);
      ziel.className = "rahmen sx-impuls" + (w.b ? "" : " ohne-bild");
      ziel.innerHTML =
        (w.b ? '<figure class="sx-i-bild"><img src="' + esc(w.b) + '" width="1000" height="563" alt="' + esc(w.alt) + '"><figcaption class="sx-i-quelle">' + esc(w.src) + "</figcaption></figure>" : "") +
        '<div class="sx-i-text"><p class="sx-label">Frage der Woche' + (w.k ? ", " + esc(w.k) : "") + '</p><h2 id="h-impuls" class="sx-frage">' + esc(w.q) + "</h2>" +
        (mit ? '<div role="group" aria-labelledby="sx-tf"><p class="sx-i-tf" id="sx-tf">' + esc(w.tf || "Was vermutest du?") + '</p><ul class="sx-i-tipps">' + w.ti.map(function (t) {
          return '<li><button type="button" class="sx-i-tipp" aria-pressed="false" aria-controls="sx-i-auf"><span>' + esc(t) + '</span></button></li>'; }).join("") + "</ul></div>" : "") +
        '<div class="sx-i-auf" id="sx-i-auf" tabindex="-1"' + (mit ? " hidden" : "") + '>' + (w.e ? "<p>" + esc(w.e) + "</p>" : "") +
        w.m.map(function (m) { return '<p><a class="sx-i-weiter" href="' + esc(m.h) + '">Zur Stunde: ' + esc(m.t) + "</a></p>"; }).join("") +
        "</div></div>";
      /* Antippen: Wahl markieren und die Erklärung zeigen. Nichts wird gespeichert oder gesendet. */
      var tipps = ziel.querySelectorAll(".sx-i-tipp"), auf = $("sx-i-auf");
      Array.prototype.forEach.call(tipps, function (b) {
        b.addEventListener("click", function () {
          Array.prototype.forEach.call(tipps, function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
          auf.hidden = false;
        });
      });
    }
  }
})();
