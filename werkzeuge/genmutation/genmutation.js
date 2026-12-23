/* Genmutation: Basen im Anfang des Hämoglobin-Gens tauschen, löschen oder einfügen und sehen, was sich am Protein ändert (ES5). */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg", T = "#1d2420", i;
  function el(id) { return document.getElementById(id); }
  function zw(t, a, b) { t = (t - a) / (b - a); t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }
  function zufall(n) { var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
  /* Strang, den die Zelle abliest (Beta-Kette, Tripletts 1 bis 7 wie in der Stunde, danach geht das Gen weiter) */
  var ORIG = "CACGTGGACTGAGGACTCCTC", WEITER = "TTCAGACGGCAATGACGG", N = 7, folge = ORIG, rest = WEITER, wo = 16, art = "original";
  var PAAR = { A: "U", T: "A", G: "C", C: "G" }, REIHE = "UCAG";
  var TAB = "Phe Phe Leu Leu Ser Ser Ser Ser Tyr Tyr Stopp Stopp Cys Cys Stopp Trp Leu Leu Leu Leu Pro Pro Pro Pro His His Gln Gln Arg Arg Arg Arg Ile Ile Ile Met Thr Thr Thr Thr Asn Asn Lys Lys Ser Ser Arg Arg Val Val Val Val Ala Ala Ala Ala Asp Asp Glu Glu Gly Gly Gly Gly".split(" ");
  var NAME = { Phe: "Phenylalanin", Leu: "Leucin", Ser: "Serin", Tyr: "Tyrosin", Cys: "Cystein", Trp: "Tryptophan", Pro: "Prolin", His: "Histidin", Gln: "Glutamin", Arg: "Arginin", Ile: "Isoleucin", Met: "Methionin", Thr: "Threonin", Asn: "Asparagin", Lys: "Lysin", Val: "Valin", Ala: "Alanin", Asp: "Asparaginsäure", Glu: "Glutaminsäure", Gly: "Glycin" };
  var MEIDET = { Phe: 1, Leu: 1, Ile: 1, Met: 1, Val: 1, Ala: 1, Trp: 1, Pro: 1, Cys: 1, Gly: 1 };
  function saeure(tr) { var a = 0, k; for (k = 0; k < 3; k++) a = a * 4 + REIHE.indexOf(PAAR[tr.charAt(k)]); return TAB[a]; }
  function kette(f) { var o = [], k, s; for (k = 0; k < N; k++) { s = saeure(f.substr(k * 3, 3)); o.push(s); if (s === "Stopp") break; } return o; }
  var K0 = kette(ORIG), DNA = el("ge-dna"), knopf = [], perle = [];
  /* Tripletts als Knöpfe aufbauen */
  for (i = 0; i < N; i++) {
    var g = document.createElement("div"), z = document.createElement("div"), p = document.createElement("div"), k;
    g.className = "ge-triplett"; z.className = "ge-basen"; p.className = "ge-saeure";
    for (k = 0; k < 3; k++) { var b = document.createElement("button"); b.type = "button"; b.setAttribute("data-i", i * 3 + k); z.appendChild(b); knopf.push(b); }
    g.appendChild(z); g.appendChild(p); DNA.appendChild(g); perle.push(p);
  }
  DNA.addEventListener("click", function (e) { var b = e.target; while (b && b !== DNA && !b.getAttribute("data-i")) b = b.parentNode; if (b && b !== DNA) { wo = +b.getAttribute("data-i"); zeichne(); } });
  function tue(was) {
    if (was === "neu") { folge = ORIG; rest = WEITER; art = "original"; zeichne(); return; }
    var alles = folge + rest;
    if (was === "weg") { alles = alles.slice(0, wo) + alles.slice(wo + 1); art = "raster"; }
    else if (was === "rein") { alles = alles.slice(0, wo) + "A" + alles.slice(wo); art = "raster"; }
    else { alles = alles.slice(0, wo) + was + alles.slice(wo + 1); if (art !== "raster") art = "tausch"; }
    folge = alles.slice(0, N * 3); rest = alles.slice(N * 3) + (was === "weg" ? "G" : ""); if (folge === ORIG) { art = "original"; rest = WEITER; } zeichne();
  }
  [].forEach.call(document.querySelectorAll("[data-tue]"), function (b) { b.addEventListener("click", function () { tue(b.getAttribute("data-tue")); }); });

  /* Bild: Hämoglobin und rote Blutzelle */
  var S = el("ge-bild"), HB = [], REI = 6, SPA = 9; function neu(tag, a, wo_) { var e = document.createElementNS(NS, tag), k; for (k in a) e.setAttribute(k, a[k]); (wo_ || S).appendChild(e); return e; }
  var zelle = neu("path", { fill: "#D9705A", stroke: T, "stroke-width": 5, "stroke-linejoin": "round" }), delle = neu("path", { fill: "#C75A46", stroke: "#8d3324", "stroke-width": 2.5 });
  for (i = 0; i < 36; i++) {
    var gr = neu("g", {}); [[-9, -9, "#F0C7A6"], [9, -9, "#A93C2C"], [-9, 9, "#A93C2C"], [9, 9, "#F0C7A6"]].forEach(function (c) { neu("circle", { cx: c[0], cy: c[1], r: 11, fill: c[2], stroke: T, "stroke-width": 2.2 }, gr); }); neu("circle", { cx: 17, cy: -11, r: 5.5, fill: "#FFD23C", stroke: T, "stroke-width": 1.8, "class": "ge-gelb" }, gr);
    HB.push({ e: gr, w: zufall(i + 11) * 6.28, r: Math.sqrt((i + .5) / 36), z: zufall(i + 60), re: i % 3, sp: Math.floor(i / 3) });
  }
  function umriss(q) {                                              /* q = 0 rund, q = 1 Sichel */
    var d = "", k, w, x, y, x2, y2, u; for (k = 0; k <= 72; k++) {
      w = k / 72 * Math.PI * 2; x = 268 * Math.cos(w); y = 226 * Math.sin(w);
      u = Math.cos(w); x2 = 372 * u; y2 = Math.sin(w) * 98 * Math.pow(Math.max(0, 1 - u * u * .93), .35) + 150 * u * u - 62; d += (k ? "L" : "M") + (x * (1 - q) + x2 * q).toFixed(1) + " " + (y * (1 - q) + y2 * q).toFixed(1);
    } return d + "Z";
  }
  var ziel = 0, ist = 0;
  function malen() {
    var q = ist, b = HB.length; zelle.setAttribute("d", umriss(q)); delle.setAttribute("d", umriss(q)); delle.setAttribute("transform", "scale(" + (.62 - .10 * q) + ")"); delle.setAttribute("opacity", (1 - q).toFixed(2));
    HB.forEach(function (h) {
      var x = 232 * h.r * Math.cos(h.w * 1 + h.r * 19), y = 190 * h.r * Math.sin(h.w * 1 + h.r * 19), re = h.re - 1, u = (h.sp - 5.5) / 5.5 * (re ? .68 : .76), xx = 372 * u, yy = 150 * u * u - 62 + 5 + re * 47 * Math.pow(1 - u * u, .35), r0 = h.z * 360, r1 = Math.atan(2 * 150 * u / 372) * 57.3;
      h.e.setAttribute("transform", "translate(" + (x * (1 - q) + xx * q).toFixed(1) + " " + (y * (1 - q) + yy * q).toFixed(1) + ") rotate(" + (r0 * (1 - q) + r1 * q).toFixed(1) + ")");
    });
  }
  var lauf = 0; function gleiten() { var d = ziel - ist; if (Math.abs(d) < .004) { ist = ziel; malen(); lauf = 0; return; } ist += d * .09; malen(); lauf = requestAnimationFrame(gleiten); }

  function zeichne() {
    var ke = kette(folge), k, neu_ = 0, erste = -1, stopp = ke[ke.length - 1] === "Stopp", x, folgeText;
    knopf.forEach(function (b, j) {
      var c = folge.charAt(j), an = c !== ORIG.charAt(j); b.textContent = c; b.className = "ge-b ge-" + c + (an ? " ge-neu" : ""); b.setAttribute("aria-pressed", String(j === wo));
      b.setAttribute("aria-label", "Triplett " + (Math.floor(j / 3) + 1) + ", Base " + c + (an ? ", geändert" : ""));
    });
    for (k = 0; k < N; k++) {
      var s = ke[k], anders = s !== K0[k]; if (anders) { neu_++; if (erste < 0) erste = k; }
      perle[k].innerHTML = s ? "<b>" + s + "</b><span>" + (NAME[s] || "Hier endet die Kette") + "</span>" : "<b>–</b><span>fehlt</span>"; perle[k].className = "ge-saeure " + (!s || s === "Stopp" ? "ge-stopp" : MEIDET[s] ? "ge-meidet" : "ge-mag") + (anders ? " ge-neu" : "");
    }
    el("ge-wo").textContent = "Triplett " + (Math.floor(wo / 3) + 1) + ", Base " + (wo % 3 + 1) + " (" + folge.charAt(wo) + ")";
    /* Was ist am Protein anders? */
    if (art === "original") x = "Das ist das Original. Tippe eine Base an und tausche sie.";
    else if (stopp) x = "Triplett " + ke.length + " bedeutet jetzt Stopp. Die Kette bricht ab. Das Protein ist viel zu kurz.";
    else if (neu_ === 0) x = "Die DNA ist anders, das Protein ist gleich. Mehrere Tripletts stehen für dieselbe Aminosäure.";
    else if (art === "raster") x = "Ab Triplett " + (erste + 1) + " wird falsch gelesen. Fast alle Aminosäuren danach sind anders.";
    else x = neu_ === 1 ? "1 Aminosäure ist anders: Statt " + NAME[K0[erste]] + " steht jetzt " + NAME[ke[erste]] + "." : neu_ + " Aminosäuren sind anders.";
    if (el("ge-text").textContent !== x) el("ge-text").textContent = x;
    /* Was weiß man über die Folge? */
    var f6 = folge.slice(0, 15) + "|" + folge.slice(18), o6 = ORIG.slice(0, 15) + "|" + ORIG.slice(18), nur6 = neu_ === 1 && erste === 5 && art === "tausch", a6 = ke[5], sichel = nur6 && a6 === "Val", o2 = +el("ge-o2").value;
    if (art === "original" || !stopp && neu_ === 0) folgeText = "Gesund: Die Blutzellen sind rund und biegsam.";
    else if (sichel) folgeText = o2 < 45 ? "Wenig Sauerstoff: Die Hämoglobine haften aneinander und bilden lange Fasern. Die Zelle wird zur Sichel." : "Viel Sauerstoff: Die Zelle ist noch rund. Schiebe den Regler auf „wenig“.";
    else if (nur6 && a6 === "Lys") folgeText = "Bekannt als Hämoglobin C: Sind beide Allele betroffen, entsteht eine leichte Blutarmut. Sichelzellen entstehen nicht.";
    else if (nur6 && a6 === "Ala") folgeText = "Diese Mutation ist selten. Bei Menschen mit 1 betroffenen Allel fand man bisher keine Sichelzellen.";
    else if (stopp || art === "raster") folgeText = "Es entsteht kein brauchbares Hämoglobin aus diesem Gen. Sind beide Allele betroffen, führt das zu schwerer Blutarmut.";
    else folgeText = "Das Modell weiß nicht, ob diese Änderung krank macht. Das muss man untersuchen.";
    if (el("ge-folge").textContent !== folgeText) el("ge-folge").textContent = folgeText;
    var bild = art === "original" || !stopp && neu_ === 0 || sichel; el("ge-leer").setAttribute("display", bild ? "none" : "inline"); 
    HB.forEach(function (h) { h.e.setAttribute("display", bild ? "inline" : "none"); h.e.lastChild.setAttribute("display", sichel ? "inline" : "none"); }); zelle.setAttribute("opacity", bild ? 1 : .25); if (!bild) delle.setAttribute("display", "none"); else delle.removeAttribute("display");
    el("ge-o2o").textContent = o2 < 45 ? "wenig" : o2 > 65 ? "viel" : "mittel"; el("ge-o2").disabled = !bild;
    ziel = sichel ? 1 - zw(o2, 12, 62) : 0; if (!lauf) lauf = requestAnimationFrame(gleiten);
  }
  el("ge-o2").addEventListener("input", zeichne); malen(); zeichne();
})();
