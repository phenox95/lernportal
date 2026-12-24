/* Die Synapse: Ablauf im Schnitt. Jedes Teil hat zu jedem Zeitpunkt t (0 bis 100) einen festen Platz,
   darum lässt sich der Ablauf mit dem Regler vor und zurück schieben (ES5, für ältere Boards). */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg", T = "#1d2420";
  function zw(t, a, b) { t = (t - a) / (b - a); t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }
  function mix(a, b, q) { return a + (b - a) * q; }
  function zufall(n) { var x = Math.sin(n * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); }

  var START = [[668, 232], [716, 318], [655, 398], [720, 476], [660, 560], [702, 650]], R = 34, WAND = 900, ZELLE = 1080, NOETIG = 3;
  var TOR = [290, 450, 610, 720], i, k;

  /* Fremde Stoffe: Was ist bekannt (ohne die Lösung zu verraten), was sieht man, was kommt in der nächsten Zelle an? */
  var FAELLE = {
    ohne: { info: "So arbeitet die Synapse normal. Vergleiche die anderen Fälle damit." },
    botox: { info: "Botox ist ein starkes Gift aus Bakterien. Ärztinnen und Ärzte spritzen winzige Mengen in verkrampfte Muskeln. Der Muskel wird dann für einige Monate schlaff.",
      texte: [[1, "Ein elektrisches Signal kommt am Endknöpfchen an."], [20, "Bläschen wandern zur Membran."], [36, "Die Bläschen öffnen sich nicht. Der Spalt bleibt leer."], [70, "Kein Rezeptor ist besetzt. Es entsteht kein neues Signal."]], neu: "nein" },
    curare: { info: "Curare ist ein Pfeilgift aus Südamerika. Ein getroffenes Tier kann seine Muskeln nicht mehr bewegen.",
      texte: [[1, "Ein elektrisches Signal kommt am Endknöpfchen an."], [20, "Bläschen wandern zur Membran und verschmelzen mit ihr."], [43, "Transmitter wandern durch den Spalt."], [60, "Die Rezeptoren sind schon belegt. Die Transmitter können nicht andocken."], [70, "Es entsteht kein neues Signal."], [84, "Transporter holen die Transmitter zurück."]], neu: "nein" },
    nikotin: { info: "Nikotin steckt in Zigaretten, in vielen Vapes und in Nikotinbeuteln. Beim Rauchen ist es nach 10 bis 20 Sekunden im Gehirn. Es macht schnell abhängig.",
      texte: [[1, "Im Axon kommt kein Signal an. Die Bläschen bleiben geschlossen."], [20, "Nikotin gelangt in den Spalt."], [58, "Nikotin dockt an Rezeptoren an, als wäre es ein Transmitter."], [70, "In der nächsten Zelle entsteht ein Signal."], [86, "Die Transporter holen das Nikotin nicht zurück."]], neu: "ja, auch ohne Signal im Axon" },
    kokain: { info: "Kokain ist eine verbotene Droge. Es putscht auf und macht schnell abhängig. Es kann einen Herzinfarkt auslösen.",
      texte: [[1, "Ein elektrisches Signal kommt am Endknöpfchen an."], [20, "Bläschen wandern zur Membran und verschmelzen mit ihr."], [43, "Transmitter wandern durch den Spalt."], [60, "Transmitter docken an Rezeptoren an."], [70, "In der nächsten Zelle entsteht ein neues Signal."], [84, "Die Transporter sind verstopft. Die Transmitter bleiben im Spalt, das Signal geht weiter."]], neu: "ja, und es dauert länger" }
  };

  function modell(W) {
  function $(k) { return W.querySelector("." + k); }
  var G = $("sy-teile"), fall = "ohne";
  function neu(art, a) { var e = document.createElementNS(NS, art); for (var k in a) e.setAttribute(k, a[k]); G.appendChild(e); return e; }
  var licht = neu("ellipse", { rx: 120, ry: 62, fill: "url(#sy-schein)" });
  var licht2 = neu("ellipse", { rx: 210, ry: 300, fill: "url(#sy-schein)" });
  /* Transporter in der Membran */
  TOR.forEach(function (y) {
    neu("path", { d: "M872 " + (y - 15) + "Q889 " + (y - 21) + " 909 " + (y - 15) + "L904 " + (y - 4) + "L877 " + (y - 4) + "ZM872 " + (y + 15) + "Q889 " + (y + 21) + " 909 " + (y + 15) + "L904 " + (y + 4) + "L877 " + (y + 4) + "Z", fill: "#4E9A5B", stroke: T, "stroke-width": 2.4, "stroke-linejoin": "round" });
  });
  /* Rezeptoren: je zwei für ein Bläschen */
  var REZ = [];
  for (i = 0; i < 6; i++) for (k = -1; k < 2; k += 2) {
    var ry = 250 + 80 * i + 20 * k;
    REZ.push({ y: ry, e: neu("path", { d: "M1112 " + (ry - 15) + "L1062 " + (ry - 15) + "Q1050 " + (ry - 14) + " 1050 " + (ry - 7) + "Q1064 " + (ry - 7) + " 1064 " + ry + "Q1064 " + (ry + 7) + " 1050 " + (ry + 7) + "Q1050 " + (ry + 14) + " 1062 " + (ry + 15) + "L1112 " + (ry + 15) + "Z", stroke: T, "stroke-width": 2.4, "stroke-linejoin": "round" }) });
  }
  /* Bläschen */
  var BL = START.map(function (s, n) {
    return { s: s, y: 250 + 80 * n, luecke: neu("path", { fill: "#E9E2F2" }), hof: neu("path", { fill: "#E9E2F2" }), rand: neu("path", { fill: "none", stroke: "#B9A9D6", "stroke-width": 8 }), a: neu("path", { fill: "none", stroke: T, "stroke-width": 2.6 }), b: neu("path", { fill: "none", stroke: T, "stroke-width": 1.3 }) };
  });
  var TM = [];
  for (i = 0; i < 6; i++) for (k = 0; k < 6; k++) TM.push({ b: i, k: k, z: zufall(i * 6 + k + 1), w: zufall(i * 6 + k + 77), e: neu("circle", { r: 5.6, fill: "#E2A21B", stroke: "#6b4700", "stroke-width": 1.8 }) });

  /* Der fremde Stoff: dunkle Quadrate */
  var STOFF = [];
  for (i = 0; i < 12; i++) STOFF.push({ z: zufall(i + 301), w: zufall(i + 351), e: neu("rect", { x: -9, y: -9, width: 18, height: 18, fill: "#6E1F4B", stroke: "#fff", "stroke-width": 2 }) });
  function stoffe(t) {
    STOFF.forEach(function (s, j) {
      var x, y, da = true, q;
      if (fall === "botox") { da = j < 6; x = 872; y = 250 + 80 * j; }
      else if (fall === "curare") { x = 1050; y = REZ[j].y; }
      else if (fall === "kokain") { da = j < 4; x = 913; y = TOR[j]; }
      else if (fall === "nikotin") { q = zw(t, 18 + s.z * 14, 44 + s.z * 16); x = mix(960 + s.w * 60, 1050, q * q); y = mix(-80 - s.z * 60, REZ[j].y, q); da = y > 36; }
      else da = false;
      s.e.setAttribute("display", da ? "inline" : "none");
      if (da) s.e.setAttribute("transform", "translate(" + x.toFixed(1) + " " + y.toFixed(1) + ")" + (fall === "kokain" ? " scale(1.5)" : fall === "botox" ? " scale(1.25)" : ""));
    });
  }

  function bogen(x, y, r, auf) {                                /* Kreis mit Öffnung nach rechts, auf = halber Winkel */
    if (auf < 0.02) return "M" + (x + r) + " " + y + "A" + r + " " + r + " 0 1 1 " + (x - r) + " " + y + "A" + r + " " + r + " 0 1 1 " + (x + r) + " " + y;
    var c = r * Math.cos(auf), s = r * Math.sin(auf); return "M" + (x + c) + " " + (y + s) + "A" + r + " " + r + " 0 1 1 " + (x + c) + " " + (y - s);
  }

  function zeichne() {
    var t = +$("sy-zeit").value, zahl = $("sy-zahl"), F = FAELLE[fall], bleibt = fall === "kokain", n = fall === "nikotin" ? 0 : zahl ? +zahl.value : 6;
    var neuesSignal = F.texte ? F.neu !== "nein" : n >= NOETIG;
    /* 1 Signal im Axon */
    var q = zw(t, 0, 18); licht.setAttribute("cx", mix(-140, 560, q)); licht.setAttribute("cy", 452); licht.setAttribute("rx", mix(170, 300, zw(t, 10, 18))); licht.setAttribute("ry", mix(84, 330, zw(t, 10, 18)));
    licht.setAttribute("fill-opacity", t <= 0 || fall === "nikotin" ? 0 : 1 - zw(t, 18, 27));
    /* 5 neues Signal */
    q = t < 86 || !(bleibt || fall === "nikotin") ? zw(t, 70, 86) : zw(t, 86, 112); licht2.setAttribute("cx", mix(1150, 1760, q)); licht2.setAttribute("cy", 450); licht2.setAttribute("fill-opacity", !neuesSignal || t <= 69 ? 0 : bleibt || fall === "nikotin" ? (t < 86 ? zw(t, 69, 73) * (1 - zw(t, 83, 86)) : zw(t, 86, 89)) : zw(t, 69, 73) * (1 - zw(t, 83, 87)));

    BL.forEach(function (b, j) {
      var an = j < n, w = an ? zw(t, 20 + j, 34 + j) : 0, zu = an && !bleibt ? zw(t, 90, 99) : 0, auf = an && fall !== "botox" ? zw(t, 35 + j * 0.6, 42 + j * 0.6) * (bleibt ? 1 : 1 - zw(t, 86, 92)) : 0;
      if (zu) w = 1 - zu;
      var x = mix(b.s[0], WAND - R - (fall === "botox" ? 40 : 13), w), y = mix(b.s[1], b.y, w), of = auf * 0.56;
      b.x = x; b.cy = y;
      b.hof.setAttribute("d", bogen(x, y, R - 7, 0)); b.rand.setAttribute("d", bogen(x, y, R - 4, of)); b.a.setAttribute("d", bogen(x, y, R, of)); b.b.setAttribute("d", bogen(x, y, R - 8, of * 1.25));
      var h = 17 * auf; b.luecke.setAttribute("d", auf > 0.25 ? "M" + (x + 14) + " " + (y - h) + "L" + (WAND + 4) + " " + (y - h) + "L" + (WAND + 4) + " " + (y + h) + "L" + (x + 14) + " " + (y + h) + "Z" : "");
    });

    var besetzt = [];
    TM.forEach(function (m, idx) {
      var b = BL[m.b], w0 = m.k * 1.05, rr = m.k ? 14 : 0, x = b.x + rr * Math.cos(w0), y = b.cy + rr * Math.sin(w0);
      if (m.b < n && fall !== "botox") {
        var los = 41 + m.b * 0.6 + m.z * 6, dock = m.k < 2, frei = fall !== "curare", zy = dock ? REZ[m.b * 2 + m.k].y : 235 + m.w * 430, zx = dock ? (frei ? 1052 : 1024 - m.z * 40) : mix(945, 1030, m.z);
        var hin = zw(t, los, los + 17), quer = Math.sin(hin * Math.PI) * (m.w - 0.5) * 60;
        if (hin > 0) { var p1 = Math.min(1, hin * 3), p2 = Math.max(0, (hin - 0.33) / 0.67); x = mix(mix(x, WAND + 14, p1), zx, p2); y = mix(mix(y, b.y, p1), zy, p2) + quer * p2 * (1 - p2) * 3; }
        if (dock && frei && hin > 0.98 && (bleibt || t < 82)) besetzt[m.b * 2 + m.k] = 1;
        var ab = 82 + m.w * 5, weg = bleibt ? 0 : zw(t, ab, ab + 9);
        if (weg > 0) { var tor = TOR.reduce(function (a, c) { return Math.abs(c - zy) < Math.abs(a - zy) ? c : a; }), r1 = Math.min(1, weg * 1.5), r2 = Math.max(0, (weg - 0.66) / 0.34); x = mix(mix(zx, 925, r1), 850, r2); y = mix(zy, tor, r1); }
        if (t >= 97 && !bleibt) { var h2 = zw(t, 97, 100); x = mix(x, b.x + rr * Math.cos(w0), h2); y = mix(y, b.cy + rr * Math.sin(w0), h2); }
      }
      m.e.setAttribute("cx", x.toFixed(1)); m.e.setAttribute("cy", y.toFixed(1));
    });
    if (fall === "nikotin") STOFF.forEach(function (s, j) { if (t > 60 + s.z * 2) besetzt[j] = 1; });
    stoffe(t);
    REZ.forEach(function (r, j) { r.e.setAttribute("fill", besetzt[j] ? "#1F4E8C" : "#7FA9D6"); });

    var s = t < 1 ? 0 : t < 20 ? 1 : t < 43 ? 2 : t < 60 ? 3 : t < 70 ? 4 : t < 86 ? 5 : 6, X;
    if (!n && s > 1) X = "Kein Bläschen öffnet sich. Es kommen keine Transmitter in den Spalt.";
    else X = ["Drücke auf „Abspielen“ oder schiebe den Regler.", "Ein elektrisches Signal kommt am Endknöpfchen an.", "Bläschen wandern zur Membran und verschmelzen mit ihr.", "Transmitter wandern durch den Spalt.", "Transmitter docken an Rezeptoren an.",
      neuesSignal ? "In der nächsten Zelle entsteht ein neues elektrisches Signal." : "Zu wenige Rezeptoren sind besetzt. Es entsteht kein neues Signal.", "Transporter holen die Transmitter zurück."][s];
    if (F.texte) { X = t < 1 ? X : ""; F.texte.forEach(function (z) { if (t >= z[0]) X = z[1]; }); }
    if ($("sy-text").textContent !== X) $("sy-text").textContent = X;
    $("sy-schritt").textContent = !s ? "Start" : F.texte ? "Mit " + fall.charAt(0).toUpperCase() + fall.slice(1) : "Schritt " + s + " von 6";
    if (zahl) $("sy-o").textContent = n + " von 6"; $("sy-neu").textContent = t < 70 ? "noch nicht" : bleibt && t < 84 ? "ja" : F.neu || (neuesSignal ? "ja" : "nein");
  }

  /* Schmaler Bildschirm: nur den Bereich um den Spalt zeigen, sonst sind die Transmitter zu klein */
  var schmal = window.matchMedia ? window.matchMedia("(max-width:40em)") : null;
  function ausschnitt() {
    var nah = !!(schmal && schmal.matches);
    $("au-modell").setAttribute("viewBox", nah ? "560 40 724 864" : "0 0 1600 960");
    $("au-modell").setAttribute("class", nah ? "au-modell nah" : "au-modell");
    $("sy-nah").style.display = nah ? "" : "none"; $("sy-weit").style.display = nah ? "none" : "";
  }
  ausschnitt(); window.addEventListener("resize", ausschnitt);

  var laeuft = null, vor = 0;
  function stopp() { laeuft = null; $("sy-los").textContent = "Abspielen"; }
  function bild(z) {
    if (!laeuft) return;
    var e = $("sy-zeit"), neuT = +e.value + Math.min(100, z - (vor || z)) / 130; 
    if (neuT - +e.value < 0.5 && neuT < 100) { requestAnimationFrame(bild); if (!vor) vor = z; return; }
    vor = z; e.value = neuT; zeichne(); if (neuT >= 100) stopp(); else requestAnimationFrame(bild);
  }
  $("sy-los").addEventListener("click", function () {
    if (laeuft) { stopp(); return; }
    if (+$("sy-zeit").value >= 100) $("sy-zeit").value = 0;
    laeuft = true; vor = 0; this.textContent = "Anhalten"; requestAnimationFrame(bild);
  });
  ["input", "change"].forEach(function (a) { $("sy-zeit").addEventListener(a, function () { stopp(); zeichne(); }); if ($("sy-zahl")) $("sy-zahl").addEventListener(a, zeichne); });
  zeichne();
  return function (neuerFall) { fall = neuerFall; stopp(); $("sy-zeit").value = 0; zeichne(); };
  }

  /* Zweites Modell: Kopie des ersten, mit Stoffen statt mit dem Regler für die Bläschen */
  var eins = document.getElementById("sy-1"), zwei = document.getElementById("sy-2");
  zwei.innerHTML = eins.innerHTML.replace(/id="sy-zeit"/, 'id="sy-zeit2"').replace(/for="sy-zeit"/, 'for="sy-zeit2"').replace(/<defs>[\s\S]*?<\/defs>/, "").replace(/<label for="sy-zahl">[\s\S]*?<\/label>\s*<input[^>]*>/, '<p class="sy-legende"><span class="sy-quadrat"></span>der fremde Stoff</p>');
  modell(eins);
  var setze = modell(zwei), info = document.getElementById("sy-fallinfo"), wahl = [].slice.call(document.getElementsByName("sy-fall"));
  function waehle() { wahl.forEach(function (w) { if (w.checked) { info.textContent = FAELLE[w.value].info; zwei.querySelector(".sy-legende").style.visibility = w.value === "ohne" ? "hidden" : ""; setze(w.value); } }); }
  wahl.forEach(function (w) { w.addEventListener("change", waehle); });
  waehle();
})();
