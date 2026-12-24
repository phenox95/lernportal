/* Lernportal – Übungen auf Folien der Garden-Präsentationen (tools/praes_garden.py: seite(..., ueben=True)). ES5, ohne Bibliothek.
   [data-ablegen]    Karten .ub-karte[data-w] aus .ub-vorrat auf Ziele .ub-ziel[data-ok="a|b"] ziehen oder antippen. Ziel mit data-viele nimmt mehrere Karten.
                     Knöpfe .ub-pruefen, .ub-neu, .ub-loesen (freiwillig), Rückmeldung .ub-stand
   [data-wahlfrage]  Eine Frage, mehrere Knöpfe button[data-fb], richtig ist data-richtig, Rückmeldung .ub-stand
   [data-jn]         Aussagen .ub-aussage[data-a="ja|nein"] mit zwei Knöpfen, nach dem Prüfen erscheint .ub-grund
   [data-aufdeck]    .ub-deck antippen zeigt oder versteckt die Lösung, Knöpfe .ub-alle und .ub-neu
   [data-stammbaum]  Zeichnet window.HZ_SB[Name] mit assets/js/stammbaum.js; data-fragen="ja": Genotypen antippen, .ub-pruefen und .ub-neu im selben Abschnitt [data-stammbaum-box] */
(function () {
  "use strict";
  function alle(s, r) { return [].slice.call((r || document).querySelectorAll(s)); }
  function kl(el, name, an) { if (an) el.classList.add(name); else el.classList.remove(name); }
  function stand(root, text, gut) { var s = root.querySelector(".ub-stand"); if (!s) return; s.textContent = text; s.className = "ub-stand" + (text ? (gut ? " richtig" : " falsch") : ""); }
  function knopf(root, name, f) { alle(name, root).forEach(function (b) { b.addEventListener("click", f); }); }
  function ueber(el, name, grenze) { while (el && el !== grenze) { if (el.classList && el.classList.contains(name)) return el; el = el.parentNode; } return null; }
  function tf(el, w) { el.style.webkitTransform = w; el.style.transform = w; }

  alle("[data-ablegen]").forEach(function (root) {
    var vorrat = root.querySelector(".ub-vorrat"), karten = alle(".ub-karte", root), ziele = alle(".ub-ziel", root), wahl = null, gezogen = false;
    function weg() { ziele.forEach(function (z) { kl(z, "richtig", false); kl(z, "falsch", false); }); karten.forEach(function (k) { kl(k, "richtig", false); kl(k, "falsch", false); }); stand(root, ""); }
    function waehle(k) { wahl = wahl === k ? null : k; karten.forEach(function (x) { x.setAttribute("aria-pressed", x === wahl ? "true" : "false"); }); }
    function lege(k, z) {
      if (!z.hasAttribute("data-viele")) alle(".ub-karte", z).forEach(function (a) { if (a !== k) vorrat.appendChild(a); });
      z.appendChild(k); if (wahl) waehle(wahl); weg();
    }
    function heim(k) { vorrat.appendChild(k); if (wahl) waehle(wahl); weg(); }
    function passt(z, k) { return z.getAttribute("data-ok").split("|").indexOf(k.getAttribute("data-w")) >= 0; }
    karten.forEach(function (k) {
      var x, y, id = null, weit = false, faktor = 1;
      k.setAttribute("aria-pressed", "false");
      k.addEventListener("touchstart", function (e) { e.stopPropagation(); });
      if (window.PointerEvent) {
        k.addEventListener("pointerdown", function (e) { id = e.pointerId; x = e.clientX; y = e.clientY; weit = gezogen = false; faktor = k.getBoundingClientRect().width / k.offsetWidth || 1; try { k.setPointerCapture(id); } catch (f) {} });
        k.addEventListener("pointermove", function (e) {
          if (id !== e.pointerId) return;
          var dx = e.clientX - x, dy = e.clientY - y;
          if (Math.abs(dx) + Math.abs(dy) > 10) weit = true;
          if (weit) { tf(k, "translate(" + dx / faktor + "px," + dy / faktor + "px)"); kl(k, "zieht", true); }
        });
        k.addEventListener("pointerup", function (e) {
          if (id !== e.pointerId) return;
          id = null; tf(k, ""); kl(k, "zieht", false); if (!weit) return;
          gezogen = true; k.style.pointerEvents = "none";
          var z = ueber(document.elementFromPoint(e.clientX, e.clientY), "ub-ziel", root); k.style.pointerEvents = "";
          if (z && root.contains(z)) lege(k, z); else heim(k);
          setTimeout(function () { gezogen = false; }, 60);
        });
        k.addEventListener("pointercancel", function () { id = null; tf(k, ""); kl(k, "zieht", false); });
      }
      k.addEventListener("click", function (e) {
        e.stopPropagation(); if (gezogen) { gezogen = false; return; }
        var z = ueber(k.parentNode, "ub-ziel", root);
        if (wahl && wahl !== k && z) { lege(wahl, z); return; }
        if (z) { heim(k); return; }
        waehle(k);
      });
    });
    ziele.forEach(function (z) {
      z.addEventListener("click", function () { if (wahl) lege(wahl, z); });
      z.addEventListener("keydown", function (e) { if ((e.key === "Enter" || e.key === " ") && e.target === z) { e.preventDefault(); e.stopPropagation(); if (wahl) lege(wahl, z); } });
    });
    function pruefen() {
      var ok = 0, gesamt = 0;
      ziele.forEach(function (z) {
        var hier = alle(".ub-karte", z);
        if (z.hasAttribute("data-viele")) { hier.forEach(function (k) { var r = passt(z, k); kl(k, "richtig", r); kl(k, "falsch", !r); if (r) ok++; }); return; }
        var r = hier.length === 1 && passt(z, hier[0]); gesamt++; if (r) ok++; kl(z, "richtig", r); kl(z, "falsch", !r);
      });
      if (!gesamt) gesamt = karten.length;
      stand(root, ok === gesamt ? "Alles richtig." : ok + " von " + gesamt + " richtig.", ok === gesamt);
    }
    knopf(root, ".ub-pruefen", pruefen);
    knopf(root, ".ub-neu", function () { karten.forEach(function (k) { vorrat.appendChild(k); }); if (wahl) waehle(wahl); weg(); });
    knopf(root, ".ub-loesen", function () {
      karten.forEach(function (k) { vorrat.appendChild(k); });
      ziele.forEach(function (z) { karten.some(function (k) { if (k.parentNode !== vorrat || !passt(z, k)) return false; z.appendChild(k); return !z.hasAttribute("data-viele"); }); });
      pruefen();
    });
  });

  alle("[data-wahlfrage]").forEach(function (root) {
    var k = alle("button", root);
    k.forEach(function (b) {
      b.setAttribute("aria-pressed", "false");
      b.addEventListener("click", function () {
        k.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        var r = b.hasAttribute("data-richtig"), t = b.getAttribute("data-fb") || "";
        stand(root, r ? ("Richtig. " + t) : (t || "Noch nicht."), r);
      });
    });
  });

  alle("[data-jn]").forEach(function (root) {
    var z = alle(".ub-aussage", root);
    function setze(a, w) { alle("button", a).forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-w") === w ? "true" : "false"); }); a.setAttribute("data-ist", w || ""); }
    function weg() { z.forEach(function (a) { kl(a, "richtig", false); kl(a, "falsch", false); }); stand(root, ""); }
    function pruefen() { var ok = 0; z.forEach(function (a) { var r = a.getAttribute("data-ist") === a.getAttribute("data-a"); kl(a, "richtig", r); kl(a, "falsch", !r); if (r) ok++; }); stand(root, ok === z.length ? "Alles richtig." : ok + " von " + z.length + " richtig.", ok === z.length); }
    z.forEach(function (a) { alle("button", a).forEach(function (b) { b.addEventListener("click", function () { setze(a, b.getAttribute("data-w")); weg(); }); }); });
    knopf(root, ".ub-pruefen", pruefen);
    knopf(root, ".ub-neu", function () { z.forEach(function (a) { setze(a, ""); }); weg(); });
    knopf(root, ".ub-loesen", function () { z.forEach(function (a) { setze(a, a.getAttribute("data-a")); }); pruefen(); });
  });

  alle("[data-aufdeck]").forEach(function (root) {
    var d = alle(".ub-deck", root);
    function auf(e, an) { kl(e, "offen", an); e.setAttribute("aria-expanded", an ? "true" : "false"); }
    d.forEach(function (e) { e.addEventListener("click", function () { auf(e, !e.classList.contains("offen")); }); });
    knopf(root, ".ub-alle", function () { d.forEach(function (e) { auf(e, true); }); });
    knopf(root, ".ub-neu", function () { d.forEach(function (e) { auf(e, false); }); });
  });

  if (window.LPStammbaum && window.HZ_SB) alle("[data-stammbaum]").forEach(function (h) {
    var s = window.LPStammbaum.render(h, window.HZ_SB[h.getAttribute("data-stammbaum")], { ask: h.getAttribute("data-fragen") === "ja" }), box = ueber(h, "ub-stammbox", document);
    alle('[tabindex="0"]', h).forEach(function (g) { g.addEventListener("keydown", function (e) { if (e.key === " " || e.key === "Enter") e.stopPropagation(); }); });
    if (!box) return;
    knopf(box, ".ub-sb-pruefen", function () { var r = s.check(); stand(box.querySelector(".ub-sb"), r.ok === r.total ? "Alles richtig." : r.ok + " von " + r.total + " richtig. Prüfe die gestrichelten Symbole.", r.ok === r.total); });
    knopf(box, ".ub-sb-neu", function () { s.reset(); stand(box.querySelector(".ub-sb"), ""); });
  });
})();
