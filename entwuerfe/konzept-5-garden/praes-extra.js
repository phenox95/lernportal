/* Garden-Entwurf: zwei Werkzeuge aus dem Portal für die Präsentationen, angepasst an #pr-stage und .pr-folie (.an = sichtbar).
   Vorlage: assets/js/referent.js und assets/js/fotofolie.js im Portal. Beide laufen nur im Browser, nichts wird gesendet.
   Start aus „Weitere Werkzeuge“ (praes-werkzeuge.js) oder per Taste: R Referentenansicht, F Foto in die Folie.

   Referentenansicht: Ein zweites Fenster (Laptop) zeigt die nächste Folie, Phase, geplante Minuten, Sozialform und eine Uhr.
   Hinweise für die Lehrkraft stehen NICHT im öffentlichen Portal. Darum zeigt das Fenster nur, was auf der Folie steht,
   und data-notes nur dann, wenn eine Seite sie ausnahmsweise mitbringt. Beide Fenster sprechen über BroadcastChannel.
   Hält zusätzlich den Bildschirm wach (Screen Wake Lock), solange die Präsentation sichtbar ist. */
(function () {
  "use strict";
  var KANAL = "lp-referent:" + location.pathname;
  var ref = /[?&]referent=1/.test(location.search);
  var vorschau = /[?&]vorschau=1/.test(location.search);
  var bc = null;
  try { bc = new BroadcastChannel(KANAL); } catch (e) { bc = null; }

  function folien(doc) { return [].slice.call(doc.querySelectorAll("#pr-stage .pr-folie")); }
  function aktuell(doc) { var f = folien(doc); for (var i = 0; i < f.length; i++) if (f[i].classList.contains("an")) return i; return 0; }
  function taste(doc, key) { doc.dispatchEvent(new KeyboardEvent("keydown", { key: key, bubbles: true, cancelable: true })); }
  function frei(e) {
    var t = e.target || {};
    return !e.ctrlKey && !e.metaKey && !e.altKey && !/INPUT|TEXTAREA|SELECT/.test(t.tagName || "") && !t.isContentEditable;
  }

  /* ---------- Vorschau im Lehrerfenster: nur die Folie, keine Werkzeuge ---------- */
  if (vorschau) {
    var st = document.createElement("style");
    st.textContent = ".lp-pr-dock,.lp-pr-panel,.lp-pr-mini,.pr-leiste,.lp-ff-auf{display:none!important}";
    document.head.appendChild(st);
    return;
  }

  /* ---------- Beamer-Fenster ---------- */
  function beamer() {
    if (window.top !== window) return;
    var letzte = -1;
    function melden() {
      var i = aktuell(document);
      if (i === letzte) return;
      letzte = i;
      if (bc) bc.postMessage({ t: "folie", i: i, n: folien(document).length });
    }
    var buehne = document.getElementById("pr-stage");
    if (buehne) new MutationObserver(melden).observe(buehne, { subtree: true, attributes: true, attributeFilter: ["class"] });
    setInterval(melden, 1000);
    melden();
    if (bc) bc.onmessage = function (m) {
      var d = m.data || {};
      if (d.t === "taste" && /^(ArrowRight|ArrowLeft)$/.test(d.key)) taste(document, d.key);
      if (d.t === "frage") { letzte = -1; melden(); }
    };
    document.addEventListener("keydown", function (e) { if ((e.key === "r" || e.key === "R") && frei(e)) oeffnen(); });
    wach();
  }
  function oeffnen() {
    var u = location.href.split("#")[0].replace(/[?&](referent|vorschau)=1/g, "");
    u += (u.indexOf("?") < 0 ? "?" : "&") + "referent=1";
    window.open(u, "lp-referent", "width=1100,height=720");
  }
  function wach() {
    function holen() {
      if (!navigator.wakeLock || document.visibilityState !== "visible") return;
      navigator.wakeLock.request("screen").catch(function () { /* nicht erlaubt */ });
    }
    document.addEventListener("visibilitychange", function () { if (document.visibilityState === "visible") holen(); });
    holen();
  }

  /* ---------- Lehrerfenster ---------- */
  function lehrer() {
    var basis = location.href.split("#")[0].replace(/[?&]referent=1/, "");
    var quelle = folien(document).map(function (f) { return f.cloneNode(true); });
    document.title = "Referent: " + document.title;
    document.body.className = "";
    document.body.removeAttribute("style");
    var css = document.createElement("style");
    css.textContent =
      "html,body{margin:0;height:100%;overflow:hidden;background:var(--ink,#072311);color:#fff;font-family:var(--font-body,Andika,sans-serif)}" +
      "#rf{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);grid-template-rows:auto 1fr;gap:16px;height:100%;padding:16px;box-sizing:border-box}" +
      "#rf header{grid-column:1/3;display:flex;gap:12px;align-items:center;flex-wrap:wrap;border-bottom:2px solid rgba(255,255,255,.25);padding-bottom:12px}" +
      "#rf .z{font-family:var(--font-display,serif);font-size:28px;font-weight:600;margin-right:auto}" +
      "#rf .u{font-size:28px;font-weight:700;font-variant-numeric:tabular-nums;min-width:4.5ch}" +
      "#rf button{font:700 20px var(--font-body,Andika,sans-serif);border:0;border-radius:0;padding:10px 22px;min-height:48px;background:#fff;color:var(--ink,#072311);cursor:pointer}" +
      "#rf button.s{background:transparent;color:#fff;box-shadow:inset 0 0 0 2px rgba(255,255,255,.6)}" +
      "#rf button:focus-visible{outline:3px solid var(--color-focus,#F4D03F);outline-offset:2px}" +
      "#rf .vor{aspect-ratio:16/9;align-self:start;background:#000;position:relative;overflow:hidden;min-height:0}" +
      "#rf .vor iframe{position:absolute;left:0;top:0;width:1280px;height:720px;border:0;transform-origin:0 0;pointer-events:none}" +
      "#rf .vor span{position:absolute;left:0;bottom:0;background:var(--ink,#072311);padding:4px 12px;font-size:16px;z-index:2}" +
      "#rf .no{background:rgba(255,255,255,.08);border-top:4px solid #fff;padding:18px 22px;overflow:auto;font-size:24px;line-height:1.45}" +
      "#rf .no h2{margin:0 0 6px;font:600 30px var(--font-display,serif);color:#fff}" +
      "#rf .no dl{margin:14px 0 0;display:grid;grid-template-columns:auto 1fr;gap:6px 16px}#rf .no dt{opacity:.75}#rf .no dd{margin:0;font-weight:700}" +
      "#rf .no .hinweis{margin-top:16px;padding-top:12px;border-top:1px solid rgba(255,255,255,.3)}" +
      "#rf .leer{opacity:.7}";
    document.head.appendChild(css);
    document.body.innerHTML =
      '<div id="rf"><header><span class="z" id="rfz">Folie – von –</span>' +
      '<button class="s" id="rfb" type="button" aria-label="Zur vorherigen Folie">Zurück</button>' +
      '<button id="rfw" type="button" aria-label="Zur nächsten Folie">Weiter</button>' +
      '<span class="u" id="rfu" aria-label="Laufzeit">00:00</span>' +
      '<button class="s" id="rfr" type="button">Uhr auf null</button></header>' +
      '<div class="vor" id="rfv"><span>Nächste Folie</span><iframe id="rfi" title="Vorschau der nächsten Folie"></iframe></div>' +
      '<div class="no" id="rfn" aria-live="polite"><p class="leer">Warte auf das Beamer-Fenster …</p></div></div>';
    var fr = document.getElementById("rfi"), vor = document.getElementById("rfv"), no = document.getElementById("rfn"), zeile = document.getElementById("rfz");
    fr.src = basis + (basis.indexOf("?") < 0 ? "?" : "&") + "vorschau=1";
    var n = 0, bereit = false;
    function skala() { fr.style.transform = "scale(" + Math.min(vor.clientWidth / 1280, vor.clientHeight / 720) + ")"; }
    addEventListener("resize", skala); skala();
    function vorschauAuf(ziel) {
      var d; try { d = fr.contentDocument; } catch (e) { return; }
      if (!d || !d.querySelector(".pr-folie")) return;
      var f = folien(d), schritte = 0, i = aktuell(d);
      while (i !== ziel && schritte++ < f.length * 4) { taste(d, i < ziel ? "ArrowRight" : "ArrowLeft"); var j = aktuell(d); if (j === i && schritte > f.length * 3) break; i = j; }
    }
    function text(el) { return el ? el.textContent.replace(/\s+/g, " ").trim() : ""; }
    function zeigen(i, gesamt) {
      n = gesamt || n;
      zeile.textContent = "Folie " + (i + 1) + " von " + n;
      vorschauAuf(Math.min(i + 1, n - 1));
      var fo = quelle[i];
      no.textContent = "";
      if (!fo) { no.innerHTML = '<p class="leer">Folie nicht gefunden.</p>'; return; }
      var h = document.createElement("h2"); h.textContent = text(fo.querySelector("h1,h2")) || fo.getAttribute("aria-label") || ""; no.appendChild(h);
      var ph = fo.querySelector(".pr-phase"), dl = document.createElement("dl");
      function zeile2(a, b) { if (!b) return; var dt = document.createElement("dt"), dd = document.createElement("dd"); dt.textContent = a; dd.textContent = b; dl.appendChild(dt); dl.appendChild(dd); }
      if (ph) {
        zeile2("Phase", text(ph.querySelector("span")));
        var z = ph.querySelector(".pr-zeit"); zeile2("Geplant", z && z.getAttribute("data-min") ? z.getAttribute("data-min") + " Min." : "");
        zeile2("Sozialform", text(ph.querySelector(".pr-form")));
      }
      var auf = fo.querySelectorAll(".pr-auftrag"); zeile2("Aufträge", auf.length ? String(auf.length) : "");
      if (dl.children.length) no.appendChild(dl);
      var notiz = fo.getAttribute("data-notes");
      if (notiz) { var p = document.createElement("p"); p.className = "hinweis"; p.textContent = notiz; no.appendChild(p); }
    }
    if (bc) bc.onmessage = function (m) { var d = m.data || {}; if (d.t === "folie") { bereit = true; zeigen(d.i, d.n); } };
    var frage = setInterval(function () { if (bereit) clearInterval(frage); else if (bc) bc.postMessage({ t: "frage" }); }, 400);
    function schick(k) { if (bc) bc.postMessage({ t: "taste", key: k }); }
    document.getElementById("rfw").onclick = function () { schick("ArrowRight"); };
    document.getElementById("rfb").onclick = function () { schick("ArrowLeft"); };
    document.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight" || e.key === " " || e.key === "PageDown") { e.preventDefault(); schick("ArrowRight"); }
      else if (e.key === "ArrowLeft" || e.key === "PageUp") { e.preventDefault(); schick("ArrowLeft"); }
    });
    var t0 = Date.now();
    document.getElementById("rfr").onclick = function () { t0 = Date.now(); };
    setInterval(function () { var s = Math.floor((Date.now() - t0) / 1000); document.getElementById("rfu").textContent = ("0" + Math.floor(s / 60)).slice(-2) + ":" + ("0" + s % 60).slice(-2); }, 500);
    setTimeout(function () { if (!bereit) no.innerHTML = '<p class="leer">Kein Beamer-Fenster gefunden. Öffne die Präsentation in einem zweiten Fenster mit derselben Adresse.</p>'; }, 3000);
  }

  /* ---------- Foto in die Folie (Taste F) ---------- */
  function fotoFolie() {
    if (window.top !== window) return;
    var fotos = [], idx = -1, drehung = 0, zoom = 1, NS = "lp-ff";
    var css = document.createElement("style");
    css.textContent =
      "#" + NS + "{position:fixed;inset:0;z-index:2500;background:rgba(7,35,17,.95);display:none;align-items:center;justify-content:center;overflow:hidden}" +
      "#" + NS + ".an{display:flex}" +
      "#" + NS + " img{max-width:100%;max-height:100%;object-fit:contain;transform-origin:center;transition:transform .15s;touch-action:manipulation;cursor:zoom-in}" +
      "#" + NS + " .leiste{position:absolute;left:50%;transform:translateX(-50%);bottom:max(14px,env(safe-area-inset-bottom,0px));display:flex;gap:8px;flex-wrap:wrap;justify-content:center;z-index:2}" +
      "#" + NS + " button{font:700 18px var(--font-body,Andika,sans-serif);min-height:48px;min-width:48px;padding:8px 18px;border:0;border-radius:0;background:var(--color-paper,#F3F5E9);color:var(--ink,#072311);cursor:pointer}" +
      "#" + NS + " button.s{background:transparent;color:#fff;box-shadow:inset 0 0 0 2px rgba(255,255,255,.6)}" +
      "#" + NS + " button:focus-visible{outline:3px solid var(--color-focus,#F4D03F);outline-offset:2px}" +
      "#" + NS + " .zahl{position:absolute;left:0;top:0;color:#fff;font:700 16px var(--font-body,Andika,sans-serif);background:var(--ink,#072311);padding:6px 12px}";
    document.head.appendChild(css);
    var wurzel = document.createElement("div");
    wurzel.id = NS; wurzel.setAttribute("role", "dialog"); wurzel.setAttribute("aria-label", "Foto");
    wurzel.innerHTML = '<span class="zahl" aria-live="polite"></span><img alt="Eigenes Foto auf der Folie"><div class="leiste">' +
      '<button type="button" class="s" data-a="vor" aria-label="Vorheriges Foto">&#9664;</button>' +
      '<button type="button" class="s" data-a="dreh">Drehen</button>' +
      '<button type="button" class="s" data-a="zoom" aria-label="Vergrößern">Zoom 1x</button>' +
      '<button type="button" class="s" data-a="neu">Weiteres Foto</button>' +
      '<button type="button" class="s" data-a="nach" aria-label="Nächstes Foto">&#9654;</button>' +
      '<button type="button" data-a="zu">Schließen</button></div>';
    document.body.appendChild(wurzel);
    var bild = wurzel.querySelector("img"), zahl = wurzel.querySelector(".zahl"), zoomKn = wurzel.querySelector("[data-a=zoom]");
    var eingabe = document.createElement("input");
    eingabe.type = "file"; eingabe.accept = "image/*"; eingabe.multiple = true; eingabe.hidden = true;
    document.body.appendChild(eingabe);
    function anwenden() { bild.style.transform = "rotate(" + drehung + "deg) scale(" + zoom + ")"; zoomKn.textContent = "Zoom " + zoom + "x"; }
    function zeigen(i) {
      if (!fotos.length) return;
      idx = (i + fotos.length) % fotos.length; drehung = 0; zoom = 1;
      bild.src = fotos[idx]; anwenden();
      zahl.textContent = "Foto " + (idx + 1) + " von " + fotos.length;
      wurzel.classList.add("an");
      wurzel.querySelector("[data-a=zu]").focus();
    }
    function zu() { wurzel.classList.remove("an"); }
    function hinzu(dateien) {
      var n = 0;
      [].forEach.call(dateien, function (f) { if (f && /^image\//.test(f.type)) { fotos.push(URL.createObjectURL(f)); n++; } });
      if (n) zeigen(fotos.length - n);
    }
    function oeffnen() { if (fotos.length) zeigen(idx < 0 ? 0 : idx); else eingabe.click(); }
    wurzel.addEventListener("click", function (e) {
      if (e.target === bild) { zoom = zoom >= 3 ? 1 : zoom + 1; anwenden(); return; }
      var a = e.target.getAttribute && e.target.getAttribute("data-a");
      if (a === "zu") zu();
      else if (a === "dreh") { drehung = (drehung + 90) % 360; anwenden(); }
      else if (a === "zoom") { zoom = zoom >= 3 ? 1 : zoom + 1; anwenden(); }
      else if (a === "neu") eingabe.click();
      else if (a === "vor") zeigen(idx - 1);
      else if (a === "nach") zeigen(idx + 1);
    });
    eingabe.addEventListener("change", function () { hinzu(eingabe.files); eingabe.value = ""; });
    document.addEventListener("paste", function (e) {
      var dt = e.clipboardData, t = e.target; if (!dt || (t && (t.isContentEditable || /INPUT|TEXTAREA/.test(t.tagName)))) return;
      var dateien = []; [].forEach.call(dt.items || [], function (it) { if (it.kind === "file" && /^image\//.test(it.type)) dateien.push(it.getAsFile()); });
      if (dateien.length) { e.preventDefault(); hinzu(dateien); }
    });
    ["dragover", "drop"].forEach(function (ev) {
      document.addEventListener(ev, function (e) {
        if (!e.dataTransfer || ![].some.call(e.dataTransfer.types || [], function (t) { return t === "Files"; })) return;
        e.preventDefault(); if (ev === "drop") hinzu(e.dataTransfer.files);
      });
    });
    document.addEventListener("keydown", function (e) {
      if (!frei(e)) return;
      var offen = wurzel.classList.contains("an");
      if (e.key === "Escape" && offen) { zu(); e.stopPropagation(); }
      else if ((e.key === "f" || e.key === "F") && !offen) oeffnen();
      else if (offen && (e.key === "ArrowRight" || e.key === "ArrowLeft")) { e.stopPropagation(); e.preventDefault(); zeigen(idx + (e.key === "ArrowRight" ? 1 : -1)); }
    }, true);
    window.LPFotoFolie = { oeffnen: oeffnen, hinzu: hinzu, zu: zu };
  }

  window.LPReferent = { oeffnen: oeffnen };
  function start() { if (ref) lehrer(); else { beamer(); fotoFolie(); } }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
