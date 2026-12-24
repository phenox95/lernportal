/* Alarm für Tokio: Erdbebenwellen auf der Karte. Alles hängt nur von Ort und Sekunde ab,
   darum lässt sich der Ablauf vor und zurück schieben (ES5, für ältere Boards). Karte: 2 Einheiten = 1 km,
   sichtbar ist der Ausschnitt von OBEN bis UNTEN. */
(function () {
  "use strict";
  function $(i) { return document.getElementById(i); }
  var NS = "http://www.w3.org/2000/svg", K = $("eb-karte"), O = JSON.parse(K.getAttribute("data-orte"));
  var VP = 7, VS = 4, TIEFE = 20, RECHNEN = 5, OBEN = 330, UNTEN = 1500, TOKIO = { x: O.tokio[0], y: O.tokio[1] }, ort = {}, w = {};
  function neu(eltern, art, a) { var e = document.createElementNS(NS, art), k; for (k in a) e.setAttribute(k, a[k]); eltern.appendChild(e); return e; }

  var INFO = {
    "2011": "11. März 2011: Das stärkste Beben, das je in Japan gemessen wurde. Es lag vor der Küste und löste einen Tsunami aus.",
    "2024": "1. Januar 2024: Ein starkes Beben trifft die Halbinsel Noto an der Westküste.",
    "1923": "1. September 1923: Ein Beben ganz nah bei Tokio zerstört große Teile der Stadt. Ein Frühwarnsystem gab es noch nicht. Hier siehst du, was es heute leisten könnte.",
    selbst: "Tippe auf die Karte oder zieh den Stern. Dort bebt die Erde."
  };
  var TATEN = [["unter einen festen Tisch kriechen", 5], ["den Herd ausschalten und in Deckung gehen", 10], ["mit dem Aufzug halten und aussteigen", 20], ["einen Schnellzug stark abbremsen", 60]];

  /* Messstationen */
  var ST = K.getAttribute("data-st").split(" ").map(function (s) { var p = s.split(","), x = +p[0], y = +p[1]; return { x: x, y: y, e: neu($("eb-st"), "path", { d: "M" + x + " " + (y - 13) + "l13 23h-26z", stroke: "#1d2420", "stroke-width": 3, "stroke-linejoin": "round" }) }; });
  var W = $("eb-wellen"), flaeche = neu(W, "circle", { fill: "#C8321C", "fill-opacity": 0.2 }), sRand = neu(W, "circle", { fill: "none", stroke: "#fff", "stroke-width": 20, "stroke-opacity": 0.75 }), sRing = neu(W, "circle", { fill: "none", stroke: "#B3240F", "stroke-width": 12 }),
    pRand = neu(W, "circle", { fill: "none", stroke: "#fff", "stroke-width": 11, "stroke-opacity": 0.75 }), pRing = neu(W, "circle", { fill: "none", stroke: "#123F73", "stroke-width": 5, "stroke-dasharray": "22 12" });
  var OB = $("eb-oben"), stadt = neu(OB, "g", {}), hof = neu(stadt, "circle", { cx: TOKIO.x, cy: TOKIO.y, r: 44, fill: "none", "stroke-width": 12 }), punkt = neu(stadt, "circle", { cx: TOKIO.x, cy: TOKIO.y, r: 17, stroke: "#fff", "stroke-width": 6 });
  neu(stadt, "text", { x: TOKIO.x - 60, y: TOKIO.y + 92, "class": "eb-tokio" }).textContent = "Tokio";
  var stern = neu(OB, "g", { tabindex: 0, role: "button", "class": "eb-stern", "aria-label": "Erdbeben. Mit den Pfeiltasten verschieben." });
  var sternInnen = neu(stern, "g", {}); neu(sternInnen, "circle", { r: 62, fill: "transparent" });
  (function () { var d = "", i, r, a; for (i = 0; i < 16; i++) { r = i % 2 ? 15 : 38; a = i * Math.PI / 8; d += (i ? "L" : "M") + (r * Math.sin(a)).toFixed(1) + " " + (-r * Math.cos(a)).toFixed(1); } neu(sternInnen, "path", { d: d + "Z", fill: "#E03A1A", stroke: "#fff", "stroke-width": 5, "stroke-linejoin": "round", "paint-order": "stroke" }); })();

  function lauf(x, y) { var a = (x - ort.x) / 2, b = (y - ort.y) / 2; return Math.sqrt(a * a + b * b + TIEFE * TIEFE); }
  function sek(n) { return n + (n === 1 ? " Sekunde" : " Sekunden"); }
  function rechne() {
    var a = (TOKIO.x - ort.x) / 2, b = (TOKIO.y - ort.y) / 2, r = lauf(TOKIO.x, TOKIO.y);
    ST.forEach(function (s) { s.t = lauf(s.x, s.y) / VP; });
    w.erste = Infinity; w.zweite = Infinity;
    ST.forEach(function (s) { if (s.t < w.erste) { w.zweite = w.erste; w.erste = s.t; } else if (s.t < w.zweite) w.zweite = s.t; });
    w.km = Math.round(Math.sqrt(a * a + b * b)); w.alarm = Math.round(w.zweite + RECHNEN); w.p = r / VP; w.s = Math.round(r / VS); w.warn = Math.max(0, w.s - w.alarm);
    $("eb-t").max = w.ende = w.s + 14;
    $("eb-d").textContent = w.km + " km"; $("eb-a").textContent = sek(w.alarm); $("eb-sw").textContent = sek(w.s);
    $("eb-warn").textContent = w.warn ? sek(w.warn) : "keine";
    $("eb-taten").innerHTML = "";
    TATEN.forEach(function (z) { var li = document.createElement("li"), ja = w.warn >= z[1]; li.className = ja ? "ja" : "nein"; li.textContent = z[0]; var i = document.createElement("span"); i.textContent = (ja ? "reicht" : "reicht nicht") + ", braucht etwa " + z[1] + " Sekunden"; li.appendChild(i); $("eb-taten").appendChild(li); });
    stern.setAttribute("transform", "translate(" + ort.x + " " + ort.y + ")");
    [flaeche, sRand, sRing, pRand, pRing].forEach(function (c) { c.setAttribute("cx", ort.x); c.setAttribute("cy", ort.y); });
  }
  function ring(t, v) { var q = v * t; return q > TIEFE ? 2 * Math.sqrt(q * q - TIEFE * TIEFE) : 0; }
  function zeichne() {
    var t = +$("eb-t").value, p = ring(t, VP), s = ring(t, VS), da = t >= w.s, alarm = t >= w.alarm, X;
    [pRing, pRand].forEach(function (c) { c.setAttribute("r", p); c.setAttribute("display", p ? "inline" : "none"); });
    [sRing, sRand, flaeche].forEach(function (c) { c.setAttribute("r", s); c.setAttribute("display", s ? "inline" : "none"); });
    ST.forEach(function (q) { q.e.setAttribute("fill", t >= q.t ? "#FFC800" : "#fff"); });
    punkt.setAttribute("fill", da ? "#B3240F" : "#1d2420"); hof.setAttribute("stroke", da ? "#B3240F" : "#E08A00"); hof.setAttribute("display", alarm || da ? "inline" : "none");
    var z = da && t < w.ende ? 7 : t >= w.p && t < w.ende ? 1.5 : 0; stadt.setAttribute("transform", "translate(" + (z * Math.sin(t * 23)).toFixed(1) + " " + (z * Math.cos(t * 31)).toFixed(1) + ")");
    if (t <= 0) X = "Drücke auf „Abspielen“ oder schiebe den Regler.";
    else if (da) X = w.warn ? "Die starke Welle ist in Tokio. Jetzt bebt alles heftig." : "Die starke Welle ist schon in Tokio. Der Alarm kommt zu spät.";
    else if (alarm) X = t >= w.p ? "Alarm in Tokio! Die schnelle Welle ist da, es ruckelt leicht. Die starke Welle kommt noch." : "Alarm in Tokio! Die Handys klingeln. Die Wellen sind noch unterwegs.";
    else if (t >= w.p) X = "Die schnelle Welle ist in Tokio, es ruckelt leicht.";
    else if (t >= w.erste) X = "Die ersten Stationen spüren die schnelle Welle. Der Computer rechnet.";
    else X = "Das Gestein bricht. Zwei Wellen laufen los.";
    if ($("eb-text").textContent !== X) $("eb-text").textContent = X;
    $("eb-to").textContent = Math.floor(t);
  }

  /* Am Handy ist die Karte klein: Stern und Tokio größer zeichnen */
  function groesse() { var g = K.getBoundingClientRect().width < 560 ? 2 : 1; sternInnen.setAttribute("transform", "scale(" + g + ")"); punkt.setAttribute("r", 17 * (g > 1 ? 1.7 : 1)); hof.setAttribute("r", 44 * (g > 1 ? 1.5 : 1)); }
  groesse(); window.addEventListener("resize", groesse);

  var laeuft = false, start = 0, von = 0;
  function stopp() { laeuft = false; $("eb-los").textContent = "Abspielen"; }
  function bild(z) {
    if (!laeuft) return;
    if (!start) start = z;
    var t = von + (z - start) / 1000 * ($("eb-echt").checked ? 1 : w.ende / 9);
    $("eb-t").value = Math.min(t, w.ende); zeichne();
    if (t >= w.ende) stopp(); else requestAnimationFrame(bild);
  }
  $("eb-los").addEventListener("click", function () {
    if (laeuft) { stopp(); return; }
    if (+$("eb-t").value >= w.ende) $("eb-t").value = 0;
    von = +$("eb-t").value; start = 0; laeuft = true; this.textContent = "Anhalten"; requestAnimationFrame(bild);
  });
  $("eb-echt").addEventListener("change", function () { von = +$("eb-t").value; start = 0; });
  ["input", "change"].forEach(function (a) { $("eb-t").addEventListener(a, function () { stopp(); zeichne(); }); });

  var wahl = [].slice.call(document.getElementsByName("eb-fall"));
  function setze(x, y, fall) {
    ort.x = Math.max(20, Math.min(1780, Math.round(x))); ort.y = Math.max(OBEN + 20, Math.min(UNTEN - 20, Math.round(y)));
    wahl.forEach(function (r) { r.checked = r.value === fall; });
    if ($("eb-info").textContent !== INFO[fall]) $("eb-info").textContent = INFO[fall];
    stopp(); rechne(); $("eb-t").value = 0; zeichne();
  }
  wahl.forEach(function (r) { r.addEventListener("change", function () { var o = O["b" + r.value]; if (o) setze(o[0], o[1], r.value); else setze(ort.x, ort.y, "selbst"); }); });
  function stelle(e) { var b = K.getBoundingClientRect(), q = e.touches && e.touches[0] || e; return [(q.clientX - b.left) / b.width * 1800, OBEN + (q.clientY - b.top) / b.height * (UNTEN - OBEN)]; }
  var zieht = false;
  K.addEventListener("click", function (e) { var p = stelle(e); setze(p[0], p[1], "selbst"); });
  function an(e) { zieht = true; if (e.cancelable) e.preventDefault(); }
  function mit(e) { if (!zieht) return; if (e.cancelable) e.preventDefault(); var p = stelle(e); setze(p[0], p[1], "selbst"); }
  function aus() { zieht = false; }
  stern.addEventListener("mousedown", an); document.addEventListener("mousemove", mit); document.addEventListener("mouseup", aus);
  stern.addEventListener("touchstart", an, { passive: false }); stern.addEventListener("touchmove", mit, { passive: false }); stern.addEventListener("touchend", aus); stern.addEventListener("touchcancel", aus);
  stern.addEventListener("keydown", function (e) { var r = { ArrowLeft: [-20, 0], ArrowRight: [20, 0], ArrowUp: [0, -20], ArrowDown: [0, 20] }[e.key]; if (r) { e.preventDefault(); setze(ort.x + r[0], ort.y + r[1], "selbst"); } });
  setze(O.b2011[0], O.b2011[1], "2011");
})();
