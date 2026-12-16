/* Gemeinsame Bausteine des Atlas-Entwurfs: Lesemodus, Menü, Karte, Diagramm.
   Ohne Bibliotheken, ohne Build. Läuft auch in älterem Chrome (kein ?. und ??). */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  var PORTAL = "https://phenox95.github.io/lernportal/";
  var KEY = "atlas-lesen";
  var html = document.documentElement;

  /* ---------- Lesemodus ---------- */
  var STANDARD = { groesse: "1", zeile: "normal", schrift: "zwei", kontrast: "papier" };
  function lesen() { try { return JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { return {}; } }
  function anwenden(p) { for (var k in STANDARD) html.setAttribute("data-" + k, p[k] || STANDARD[k]); }
  anwenden(lesen());

  function el(tag, attrs, text) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    return e;
  }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function zahl(n, d) { return String(d == null ? n : n.toFixed(d)).replace(".", ","); }

  function einrichten() {
    var feld = document.getElementById("lesen-feld");
    var knopf = document.getElementById("lesen-knopf");
    if (feld && knopf) {
      knopf.addEventListener("click", function () {
        var offen = feld.classList.toggle("offen");
        knopf.setAttribute("aria-expanded", offen);
      });
      var p = lesen();
      [].forEach.call(feld.querySelectorAll("[data-pref]"), function (gruppe) {
        var key = gruppe.getAttribute("data-pref");
        [].forEach.call(gruppe.querySelectorAll("button"), function (b) {
          b.setAttribute("aria-pressed", (p[key] || STANDARD[key]) === b.value);
          b.addEventListener("click", function () {
            p[key] = b.value; anwenden(p);
            try { localStorage.setItem(KEY, JSON.stringify(p)); } catch (e) { /* privat */ }
            [].forEach.call(gruppe.querySelectorAll("button"), function (x) { x.setAttribute("aria-pressed", x === b); });
          });
        });
      });
    }
    var mk = document.getElementById("menue-knopf"), mb = document.getElementById("menue-blatt");
    if (mk && mb) mk.addEventListener("click", function () { mk.setAttribute("aria-expanded", mb.classList.toggle("offen")); });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      [feld, mb].forEach(function (x) { if (x) x.classList.remove("offen"); });
    });
  }

  /* ---------- Signaturen und Links ---------- */
  function sig(art, fach) {
    var f = fach === "Biologie" ? "bio" : fach === "Geografie" ? "geo" : "klima";
    var a = /Präsentation/.test(art) ? "praes" : /Lernmodul|Übung|Anwendung/.test(art) ? "modul" : /Simulation/.test(art) ? "sim" : /Suchsel/.test(art) ? "suchsel" : "";
    return '<span class="sig ' + f + " " + a + '" aria-hidden="true"></span>';
  }
  function formatName(art) {
    if (/Präsentation/.test(art)) return "Präsentation";
    if (/Suchsel/.test(art)) return "Suchsel";
    if (/Lernmodul/.test(art)) return "Lernmodul";
    if (/Simulation/.test(art)) return "Simulation";
    if (/Übung|Anwendung/.test(art)) return "Übung";
    if (/Arbeitsblatt/.test(art)) return "Arbeitsblatt";
    return "Materialseite";
  }
  /* Zehnerpotenz mit echtem Hochstellen (Andika hat keine hochgestellten Minuszeichen) */
  function hoch(e) { return '10<sup>' + String(e).replace('-', '\u2212') + '</sup>\u00a0m'; }
  function link(pfad) { return PORTAL + pfad; }
  function material(pfad) {
    var m = window.ATLAS.materialien;
    for (var i = 0; i < m.length; i++) if (m[i].p === pfad) return m[i];
    return null;
  }


  /* Materialliste als Inhaltsverzeichnis: Signatur, Titel, Klasse, Format, Dauer */
  function liste(ms, opt) {
    opt = opt || {};
    var max = opt.max || 999, zeilen = ms.map(function (m) {
      return '<li><a href="' + link(m.p) + '">' + sig(m.a, m.f) + '<span class="mt"><b>' + esc(m.t) + '</b>' +
        (opt.beschreibung ? '<span class="mb">' + esc(m.b) + '</span>' : "") + '</span><span class="mz">' + esc(String(m.k).replace("Klasse ", "Kl. ")) + " · " + formatName(m.a) + (m.d ? " · " + esc(m.d) : "") + '</span></a></li>';
    });
    var html = '<ul class="mliste">' + zeilen.slice(0, max).join("") + "</ul>";
    if (zeilen.length > max) html += '<details class="mehr"><summary>Alle ' + zeilen.length + ' anzeigen</summary><ul class="mliste">' + zeilen.slice(max).join("") + "</ul></details>";
    return html;
  }
  function sortiert(ms) {
    return ms.slice().sort(function (a, b) {
      var ra = a.r || "~", rb = b.r || "~", sa = /Suchsel/.test(a.a) ? 1 : 0, sb = /Suchsel/.test(b.a) ? 1 : 0;
      if (ra !== rb) return ra < rb ? -1 : 1;
      if (sa !== sb) return sa - sb;
      return (a.fo == null ? 99 : a.fo) - (b.fo == null ? 99 : b.fo) || (a.datum < b.datum ? -1 : 1);
    });
  }

  /* ---------- Weltkarte (Equal Earth, vorab projiziert) ---------- */
  function karte(svg, opt) {
    opt = opt || {};
    var K = window.ATLAS.karte, B = K.b, H = K.h, rand = opt.rand ? 22 : 0;
    svg.setAttribute("viewBox", opt.ausschnitt ? opt.ausschnitt.join(" ") : (-rand) + " " + (-rand) + " " + (B + 2 * rand) + " " + (H + 2 * rand));
    svg.setAttribute("class", "karte " + (svg.getAttribute("class") || ""));
    var defs = el("defs");
    var clip = el("clipPath", { id: (opt.id || "k") + "-clip" });
    clip.appendChild(el("path", { d: K.rahmen }));
    defs.appendChild(clip); svg.appendChild(defs);
    svg.appendChild(el("path", { d: K.rahmen, "class": "meer" }));
    var g = el("g", { "clip-path": "url(#" + (opt.id || "k") + "-clip)" });
    g.appendChild(el("path", { d: K.netz, "class": "netz" }));
    g.appendChild(el("path", { d: K.land, "class": "land" }));
    svg.appendChild(g);
    svg.appendChild(el("path", { d: K.rahmen, "class": "rahmen" }));
    if (opt.planquadrate) {
      var pq = el("g", { "aria-hidden": "true" }), sb = B / K.spalten, zh = H / K.zeilen;
      for (var s = 1; s < K.spalten; s++) pq.appendChild(el("line", { x1: s * sb, x2: s * sb, y1: -rand / 2, y2: H + rand / 2, "class": "pq-linie" }));
      for (var z = 1; z < K.zeilen; z++) pq.appendChild(el("line", { y1: z * zh, y2: z * zh, x1: -rand / 2, x2: B + rand / 2, "class": "pq-linie" }));
      if (rand) {
        for (s = 0; s < K.spalten; s++) {
          pq.appendChild(el("text", { x: s * sb + sb / 2, y: -7, "text-anchor": "middle", "class": "pq-text" }, "ABCDEFGHIJKL"[s]));
          pq.appendChild(el("text", { x: s * sb + sb / 2, y: H + 16, "text-anchor": "middle", "class": "pq-text" }, "ABCDEFGHIJKL"[s]));
        }
        for (z = 0; z < K.zeilen; z++) {
          pq.appendChild(el("text", { x: -11, y: z * zh + zh / 2 + 4, "text-anchor": "middle", "class": "pq-text" }, String(z + 1)));
          pq.appendChild(el("text", { x: B + 11, y: z * zh + zh / 2 + 4, "text-anchor": "middle", "class": "pq-text" }, String(z + 1)));
        }
      }
      svg.appendChild(pq);
    }
    return { svg: svg, el: el, B: B, H: H, s: opt.ausschnitt ? opt.ausschnitt[2] / 640 : 1 };
  }

  /* Orte als Kartenpunkte mit Namen; onWahl(ort) beim Antippen */
  function orte(k, liste, onWahl, filter) {
    var g = el("g", { "class": "orte" });
    liste.forEach(function (o) {
      if (filter && !filter(o)) return;
      var a = el("a", { href: "#ort-" + o.n, role: "button", "aria-label": o.n + ", Planquadrat " + o.pq + ", " + o.thema });
      var s = k.s;
      a.appendChild(el("circle", { cx: o.x, cy: o.y, r: 11 * s, "class": "punkt-ring", "stroke-width": s }));
      a.appendChild(el("circle", { cx: o.x, cy: o.y, r: 5.5 * s, "class": "punkt", "stroke-width": 1.5 * s }));
      var links = o.x > k.B - 130 || o.links || o.n === "Ätna";
      var tx = el("text", { x: o.x + (links ? -15 : 15) * s, y: o.y + 5 * s, "text-anchor": links ? "end" : "start", "class": "name" }, o.n);
      if (s !== 1) tx.setAttribute("style", "font-size:" + (15 * s) + "px;stroke-width:" + (4 * s) + "px");
      a.appendChild(tx);
      a.addEventListener("click", function (e) { e.preventDefault(); if (onWahl) onWahl(o, a); });
      g.appendChild(a);
    });
    k.svg.appendChild(g);
    return g;
  }

  /* ---------- Liniendiagramm ---------- */
  function linie(svg, reihen, opt) {
    var W = opt.w || 640, Hh = opt.h || 260, l = 46, r = 16, t = 14, u = 30;
    svg.setAttribute("viewBox", "0 0 " + W + " " + Hh);
    svg.setAttribute("class", "diagramm");
    var x0 = opt.x0, x1 = opt.x1, y0 = opt.y0, y1 = opt.y1;
    function X(v) { return l + (v - x0) / (x1 - x0) * (W - l - r); }
    function Y(v) { return t + (1 - (v - y0) / (y1 - y0)) * (Hh - t - u); }
    (opt.yTicks || []).forEach(function (v) {
      svg.appendChild(el("line", { x1: l, x2: W - r, y1: Y(v), y2: Y(v), "class": "hilfslinie" }));
      svg.appendChild(el("text", { x: l - 6, y: Y(v) + 4, "text-anchor": "end" }, (opt.yFormat || zahl)(v)));
    });
    (opt.xTicks || []).forEach(function (v) {
      svg.appendChild(el("text", { x: X(v), y: Hh - 8, "text-anchor": "middle" }, String(v)));
      svg.appendChild(el("line", { x1: X(v), x2: X(v), y1: Hh - u, y2: Hh - u + 5, "class": "achse" }));
    });
    svg.appendChild(el("line", { x1: l, x2: W - r, y1: Hh - u, y2: Hh - u, "class": "achse" }));
    reihen.forEach(function (rh) {
      var d = "", erst = true;
      rh.werte.forEach(function (p) { if (p[1] == null) { erst = true; return; } d += (erst ? "M" : "L") + X(p[0]).toFixed(1) + "," + Y(p[1]).toFixed(1); erst = false; });
      svg.appendChild(el("path", { d: d, "class": "kurve " + (rh.klasse || "") }));
      if (rh.ende) {
        var lp = rh.werte[rh.werte.length - 1];
        svg.appendChild(el("circle", { cx: X(lp[0]), cy: Y(lp[1]), r: 4, "class": "kurve-punkt" }));
        svg.appendChild(el("text", { x: X(lp[0]) - 8, y: Y(lp[1]) - 10, "text-anchor": "end", "class": "marke-text" }, rh.ende));
      }
    });
    if (opt.yName) svg.appendChild(el("text", { x: l, y: t - 2 + 0, "text-anchor": "start", dy: "-2" }, opt.yName));
    return { X: X, Y: Y };
  }

  /* Vorlesen (Sprachausgabe des Browsers, falls vorhanden) */
  function vorlesen(text) {
    if (!("speechSynthesis" in window)) return false;
    speechSynthesis.cancel();
    var u = new SpeechSynthesisUtterance(text); u.lang = "de-DE"; u.rate = .95;
    speechSynthesis.speak(u); return true;
  }

  window.Atlas = { el: el, esc: esc, zahl: zahl, sig: sig, formatName: formatName, link: link, material: material,
    karte: karte, orte: orte, liste: liste, sortiert: sortiert, hoch: hoch, linie: linie, vorlesen: vorlesen, einrichten: einrichten };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", einrichten); else einrichten();
})();
