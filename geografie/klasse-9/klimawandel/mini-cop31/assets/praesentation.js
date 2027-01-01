/* Mini-COP31: Rollen ziehen, Phasenuhr, Abstimmungstafel mit QR-Leser, Kriterien. Folien: ../quelle/praesentation.py, Rollen: rollen.js. ES5.
   Ergebnis-Codes der Gruppen (Handyseite ../rolle/): {t:"cop31",r:1-4,a1:"jne",a2:"jne"}, je ein Buchstabe für Variante A, B, C (j, n, e oder -).
   Präsidentschaft: {t:"cop31",r:5,k:[Satz zu Antrag 1, Satz zu Antrag 2]} */
(function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  function jede(liste, f) { Array.prototype.forEach.call(liste, f); }
  function kl(el, name, an) { if (an) el.classList.add(name); else el.classList.remove(name); }
  var R = window.COP_ROLLEN;

  /* Rolle ziehen: jede Rolle einmal, dann von vorn */
  var topf = [], gruppe = 0;
  $("co-ziehe").addEventListener("click", function () {
    if (!topf.length) { topf = [1, 2, 3, 4, 5, 6]; gruppe = 0; }
    var r = topf.splice(Math.floor(Math.random() * topf.length), 1)[0];
    gruppe++;
    $("co-zug").innerHTML = "Gruppe " + gruppe + " zieht: <b>" + r + " " + R[r].n + "</b>" + (topf.length ? "" : " (letzte Rolle)");
    jede(document.querySelectorAll("[data-rolle]"), function (k) { kl(k, "dran", k.getAttribute("data-rolle") === String(r)); });
  });

  /* Phasenuhr */
  var PH = [["Eröffnung", 6, "Jede Gruppe stellt ihre Position vor: 1 Minute. Die Umweltorganisation hält ihr Statement."],
    ["Verhandlung", 10, "2 Botschafter gehen zu anderen Gruppen. 2 bleiben am Tisch. Die Präsidentschaft sammelt Kompromisse."],
    ["Abstimmung", 5, "Jede Gruppe trägt ihre Stimmen auf der Handyseite ein und zeigt den Code. Oder Handzeichen. Ein Antrag gilt, wenn niemand Nein sagt. Trage das Ergebnis in Aufgabe 4 ein."],
    ["Nachbesprechung", 3, "Wer hat sich durchgesetzt? Warum?"]];
  var nr = 0, rest = PH[0][1] * 60, ende = 0, uhr = null, ton = null, kasten = $("co-phasen");
  kasten.innerHTML = PH.map(function (p, i) { return '<button type="button" data-i="' + i + '"><b>' + (i + 1) + "</b><span>" + p[0] + "</span><span>" + p[1] + " Min.</span></button>"; }).join("");
  function piep() {
    try {
      [0, .35, .7].forEach(function (t) {
        var o = ton.createOscillator(), g = ton.createGain();
        o.frequency.value = 660; g.gain.value = .15; o.connect(g); g.connect(ton.destination);
        o.start(ton.currentTime + t); o.stop(ton.currentTime + t + .2);
      });
    } catch (x) {}
  }
  function zeichne() {
    var s = Math.max(0, Math.ceil(rest));
    $("co-uhr").textContent = ("0" + Math.floor(s / 60)).slice(-2) + ":" + ("0" + s % 60).slice(-2);
    kl($("co-uhr"), "aus", s === 0);
    jede(kasten.children, function (b, i) { kl(b, "fertig", i < nr); if (i === nr) b.setAttribute("aria-current", "step"); else b.removeAttribute("aria-current"); });
    $("co-text").textContent = PH[nr][2];
    $("co-go").textContent = uhr ? "Pause" : "Start";
  }
  function halt() { clearInterval(uhr); uhr = null; }
  function phase(i) { halt(); nr = Math.max(0, Math.min(PH.length - 1, i)); rest = PH[nr][1] * 60; zeichne(); }
  $("co-go").addEventListener("click", function () {
    if (uhr) halt();
    else {
      if (rest <= 0) rest = PH[nr][1] * 60;
      try { ton = ton || new (window.AudioContext || window.webkitAudioContext)(); if (ton.resume) ton.resume(); } catch (x) {}
      ende = Date.now() + rest * 1000;
      uhr = setInterval(function () { rest = (ende - Date.now()) / 1000; if (rest <= 0) { rest = 0; halt(); piep(); } zeichne(); }, 250);
    }
    zeichne();
  });
  $("co-weiter").addEventListener("click", function () { phase(nr + 1); });
  $("co-anfang").addEventListener("click", function () { phase(0); });
  jede(kasten.children, function (b, i) { b.addEventListener("click", function () { phase(i); }); });
  phase(0);

  /* Abstimmungstafel */
  var G = ["Europäische Union", "Ölförderland", "Inselstaat", "Schwellenland"], WORT = { "": "–", ja: "Ja", nein: "Nein", enth: "Enth." }, FOLGE = ["", "ja", "nein", "enth"];
  var NAME = { 1: "Antrag 1: Kohle, Öl und Gas", 2: "Antrag 2: Geld für Klimaschutz" }, T = { 1: { v: "A", s: {} }, 2: { v: "A", s: {} } }, praes = false;
  function stimmen(a, v) { return T[a].s[v] = T[a].s[v] || ["", "", "", ""]; }
  function tafel() {
    $("co-tafel").innerHTML = [1, 2].map(function (a) {
      var st = stimmen(a, T[a].v), leer = st.filter(function (x) { return !x; }).length, nein = G.filter(function (g, i) { return st[i] === "nein"; });
      var art = nein.length ? "nein" : leer ? "" : "ja";
      var text = nein.length ? "Nicht angenommen.<small>Nein von: " + nein.join(", ") + ". Ein Nein genügt.</small>" : leer ? "Es fehlen noch " + leer + " Stimme" + (leer === 1 ? "" : "n") + "." : "Angenommen im Konsens.<small>Kein Nein.</small>";
      return '<div class="co-antrag"><h3>' + NAME[a] + '</h3><div class="co-varianten ub-raster-3">' + ["A", "B", "C"].map(function (v) { return '<button type="button" data-a="' + a + '" data-variante="' + v + '" aria-pressed="' + (T[a].v === v) + '">Variante ' + v + "</button>"; }).join("") +
        '</div><div class="co-stimmen">' + G.map(function (g, i) { return '<button type="button" data-a="' + a + '" data-g="' + i + '" data-v="' + st[i] + '"><span>' + g + "</span><b>" + WORT[st[i]] + "</b></button>"; }).join("") +
        '</div><p class="co-ohne">Am Tisch, aber ohne Stimme: Präsidentschaft (leitet' + (praes ? ", Code gelesen" : "") + ') und Umweltorganisation (Beobachter)</p><p class="co-urteil ' + art + '" aria-live="polite">' + text + "</p></div>";
    }).join("");
  }
  $("co-tafel").addEventListener("click", function (e) {
    var b = e.target; while (b && b !== this && b.tagName !== "BUTTON") b = b.parentNode;
    if (!b || b === this) return;
    var a = b.getAttribute("data-a"), g = b.getAttribute("data-g"), st, wer = g === null ? '[data-variante="' + b.getAttribute("data-variante") + '"]' : '[data-g="' + g + '"]';
    if (g === null) T[a].v = b.getAttribute("data-variante");
    else { st = stimmen(a, T[a].v); st[+g] = FOLGE[(FOLGE.indexOf(st[+g]) + 1) % FOLGE.length]; }
    tafel(); $("co-tafel").querySelector('[data-a="' + a + '"]' + wer).focus();
  });
  tafel();

  /* Ergebnis-Codes der Gruppen mit der Kamera lesen (jsQR) */
  var strom = null, takt = null, flaeche = document.createElement("canvas"), cx = flaeche.getContext("2d", { willReadFrequently: true }), zuletzt = {}, STIMME = { j: "ja", n: "nein", e: "enth" };
  function sage(t) { $("co-stand").textContent = t; }
  function annehmen(text) {
    var o;
    try { o = JSON.parse(text); } catch (x) { return ""; }
    if (!o || o.t !== "cop31" || !R[o.r]) return "";
    if (o.r <= 4) {
      if (!/^[jne-]{3}$/.test(o.a1 || "") || !/^[jne-]{3}$/.test(o.a2 || "")) return "";
      [1, 2].forEach(function (a) { ["A", "B", "C"].forEach(function (v, i) { stimmen(a, v)[o.r - 1] = STIMME[o["a" + a].charAt(i)] || ""; }); });
      tafel(); return "Gruppe " + o.r + " (" + R[o.r].n + ") eingelesen";
    }
    if (o.r === 5 && Array.isArray(o.k)) {
      $("co-komp-text").innerHTML = "";
      o.k.slice(0, 2).forEach(function (x, i) { if (!x) return; var p = document.createElement("p"); p.textContent = "Antrag " + (i + 1) + ": " + String(x).slice(0, 140); $("co-komp-text").appendChild(p); });
      $("co-komp-auf").hidden = false; praes = true; tafel(); return "Kompromiss-Sätze der Präsidentschaft eingelesen (Knopf „Kompromisse anzeigen“)";
    }
    return "";
  }
  window.copAnnehmen = annehmen;
  function lies() {
    var v = $("co-video"), d, c, m;
    if (!v.videoWidth || !window.jsQR) return;
    flaeche.width = v.videoWidth; flaeche.height = v.videoHeight; cx.drawImage(v, 0, 0);
    d = cx.getImageData(0, 0, flaeche.width, flaeche.height); c = window.jsQR(d.data, d.width, d.height, { inversionAttempts: "dontInvert" });
    if (!c || (zuletzt[c.data] && Date.now() - zuletzt[c.data] < 4000)) return;
    m = annehmen(c.data); if (m) { zuletzt[c.data] = Date.now(); sage(m); }
  }
  function kameraAus() {
    clearInterval(takt);
    if (strom) { strom.getTracks().forEach(function (t) { t.stop(); }); strom = null; }
    $("co-kamera").hidden = true; $("co-scan").textContent = "Ergebnisse einscannen";
  }
  function leserLaden(f) {
    if (window.jsQR) { f(); return; }
    var s = document.createElement("script"); s.src = document.body.getAttribute("data-root") + "assets/js/vendor/jsQR.js"; s.onload = f;
    s.onerror = function () { sage("Der QR-Leser konnte nicht geladen werden."); }; document.head.appendChild(s);
  }
  $("co-scan").addEventListener("click", function () {
    if (strom) { kameraAus(); return; }
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) { sage("Kein Kamerazugriff (nur über die Portal-Adresse mit https). Tippe die Stimmen selbst ein."); return; }
    leserLaden(function () {
      navigator.mediaDevices.getUserMedia({ video: { facingMode: "environment" }, audio: false }).then(function (s) {
        if (!$("co-abstimmung").classList.contains("an") && !document.documentElement.classList.contains("lp-lesen")) { s.getTracks().forEach(function (t) { t.stop(); }); return; }
        strom = s; $("co-video").srcObject = s; $("co-kamera").hidden = false; $("co-video").play();
        $("co-scan").textContent = "Kamera stoppen"; sage("Gruppen zeigen den Ergebnis-Code vor der Kamera."); takt = setInterval(lies, 300);
      }, function () { sage("Die Kamera wurde nicht freigegeben. Tippe die Stimmen selbst ein."); });
    });
  });
  $("co-komp-auf").addEventListener("click", function () { $("co-komp").hidden = !$("co-komp").hidden; });
  $("co-komp-zu").addEventListener("click", function () { $("co-komp").hidden = true; });
  window.addEventListener("pagehide", kameraAus);
  /* Folie verlassen: Kamera aus, Fenster zu */
  if (window.MutationObserver) new MutationObserver(function () {
    if ($("co-abstimmung").classList.contains("an") || document.documentElement.classList.contains("lp-lesen")) return;
    if (strom) kameraAus(); $("co-komp").hidden = true;
  }).observe($("co-abstimmung"), { attributes: true, attributeFilter: ["class"] });

  /* Kriterien: Ja, Teils, Nein zählen */
  jede($("co-krit").querySelectorAll(".ub-jn"), function (g) {
    jede(g.children, function (b) {
      b.addEventListener("click", function () {
        jede(g.children, function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        var n = { j: 0, t: 0, n: 0 }, an = $("co-krit").querySelectorAll('[aria-pressed="true"]');
        jede(an, function (x) { n[x.getAttribute("data-w")]++; });
        if (an.length === 3) $("co-waage").innerHTML = "Ja " + n.j + " · Teils " + n.t + " · Nein " + n.n + ". Das ist kein Ergebnis, sondern Material für dein Urteil. <b>Begründe</b>, welches Kriterium für dich am meisten zählt.";
      });
    });
  });
})();
