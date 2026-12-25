/* Entwurf 5 „Garden“: Blender-Filme mit Namen (Jahreszeiten, Plattentektonik, Synapse).
   Jede <figure class="bfilm"> hat ein Video und Namen (.bfilm-name) mit data-von und data-bis in Sekunden.
   Ein Name ist zu sehen, solange die Filmzeit dazwischen liegt. Ohne data-bis bleibt er bis zum Ende.
   Abspielen, Regler zum selbst Steuern. Startet einmal, wenn der Film ins Bild kommt.
   Bei „Ohne Bewegung“ oder prefers-reduced-motion: kein Start, der Film steht auf dem Endbild.
   data-bahn="Sekunde,x,y;…" (x und y in Prozent): Der Name wandert mit, wenn sich das Bild bewegt.
   data-start="nein": Der Film startet nicht von allein.
   data-ton am <figure>: Der Film hat Ton. Er startet stumm, ein Knopf schaltet den Ton an.
   .bfilm-stufen mit Knöpfen data-sprung="Sekunde": springt zu einer Stelle und hält dort an.
   .bfilm-mass data-mass="Sekunde,log10(Meter);…": zeigt, wie breit das Bild in Wirklichkeit ist.
   ES5, läuft auch im alten Chrome der Tafel. */
(function () {
  "use strict";
  var filme = document.querySelectorAll(".bfilm");
  if (!filme.length) return;
  var ruhig = (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) ||
    document.documentElement.getAttribute("data-ruhe") === "an";

  function spiele(v) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }

  function einrichten(fig) {
    var v = fig.querySelector("video"), bild = fig.querySelector(".bfilm-bild");
    var steuer = fig.querySelector(".bfilm-steuer"), knopf = steuer.querySelector("button"), zeit = steuer.querySelector("input");
    var namen = fig.querySelectorAll(".bfilm-name"), stand = fig.querySelector(".bfilm-stand");
    var von = [], bis = [];
    for (var i = 0; i < namen.length; i++) {
      von.push(Number(namen[i].getAttribute("data-von")) || 0);
      bis.push(namen[i].getAttribute("data-bis") ? Number(namen[i].getAttribute("data-bis")) : 1e9);
    }
    var bahnen = [], wandert = false;
    for (var b = 0; b < namen.length; b++) {
      var roh = namen[b].getAttribute("data-bahn"), punkte = null;
      if (roh) {
        punkte = roh.split(";"); wandert = true;
        for (var c = 0; c < punkte.length; c++) punkte[c] = punkte[c].split(",").map(Number);
      }
      bahnen.push(punkte);
    }
    function lege(el, bahn, t) {
      var n = 0;
      while (n < bahn.length - 2 && t > bahn[n + 1][0]) n++;
      var p = bahn[n], q = bahn[n + 1] || p, a = q[0] > p[0] ? Math.min(1, Math.max(0, (t - p[0]) / (q[0] - p[0]))) : 0;
      el.style.left = (p[1] + (q[1] - p[1]) * a).toFixed(2) + "%";
      el.style.top = (p[2] + (q[2] - p[2]) * a).toFixed(2) + "%";
    }
    var massEl = fig.querySelector(".bfilm-mass"), mass = [];
    if (massEl) {
      mass = massEl.getAttribute("data-mass").split(";");
      for (var g = 0; g < mass.length; g++) mass[g] = mass[g].split(",").map(Number);
      massEl.hidden = false; wandert = true;
    }
    // Zahl mit 1 gültigen Ziffer und passender Einheit, zum Beispiel "0,05 mm"
    function laenge(m) {
      var e = m >= 1 ? [1, "m"] : m >= 0.01 ? [0.01, "cm"] : m >= 9.5e-7 ? [0.001, "mm"] : [1e-9, "nm"], w = m / e[0];
      var st = Math.pow(10, Math.floor(Math.log(w) / Math.LN10 + 1e-9)), r = Math.round(w / st) * st;
      return String(Number(r.toPrecision(1))).replace(".", ",") + " " + e[1];
    }
    function messe(t) {
      var n = 0;
      while (n < mass.length - 2 && t > mass[n + 1][0]) n++;
      var p = mass[n], q = mass[n + 1], a = Math.min(1, Math.max(0, (t - p[0]) / (q[0] - p[0])));
      var text = "Bildbreite: etwa " + laenge(Math.pow(10, p[1] + (q[1] - p[1]) * a));
      if (massEl.textContent !== text) massEl.textContent = text;
    }
    /* Namen am Bildrand: Passt der Kasten nicht ins Bild (schmaler Film am iPad), klappt er auf die andere
       Seite oder rückt nach innen. Liegt der Punkt selbst außerhalb, ist der Name aus. */
    var seite = [], rand = [];
    for (var e = 0; e < namen.length; e++) seite.push(namen[e].getAttribute("data-seite") || "mitte");
    function setze(el, wert, dx) {
      if (el.getAttribute("data-seite") !== wert) el.setAttribute("data-seite", wert);
      el.querySelector("b").style.marginLeft = dx ? Math.round(dx) + "px" : "";
    }
    function passeEin(j) {
      var el = namen[j], b = el.querySelector("b"), breit = bild.clientWidth;
      if (!b || !breit) return;
      var x = parseFloat(el.style.left) / 100 * breit, r = rand[j];
      if (!r || r[2] !== breit) {
        setze(el, seite[j], 0);
        var punkt = el.getBoundingClientRect().left, k = b.getBoundingClientRect();
        r = rand[j] = [k.left - punkt, k.right - punkt, breit];
      }
      var links = x + r[0], rechts = x + r[1], halb = (r[1] - r[0]) / 2;
      if (links >= 0 && rechts <= breit) { setze(el, seite[j], 0); return; }
      if (seite[j] === "links" || seite[j] === "rechts") {
        if (x - r[1] >= 0 && x - r[0] <= breit) { setze(el, seite[j] === "links" ? "rechts" : "links", 0); return; }
        links = x - halb; rechts = x + halb;
        setze(el, parseFloat(el.style.top) / 100 * bild.clientHeight < 60 ? "unten" : "oben", links < 0 ? -links : Math.min(0, breit - rechts));
        return;
      }
      setze(el, seite[j], links < 0 ? -links : breit - rechts);
    }
    function imBild(el) {
      var x = parseFloat(el.style.left), y = parseFloat(el.style.top);
      return !(x < 0 || x > 100 || y < 0 || y > 100);
    }
    v.removeAttribute("controls"); steuer.hidden = false;
    bild.className += " js";

    function zeige() {
      var t = v.currentTime, ende = v.duration && t >= v.duration - 0.05;
      if (v.duration) zeit.value = Math.round(t / v.duration * 1000);
      for (var j = 0; j < namen.length; j++) {
        var an = (t >= von[j] && t <= bis[j]) || (ende && bis[j] > 1e8);
        if (an && bahnen[j]) lege(namen[j], bahnen[j], t);
        if (an) { an = imBild(namen[j]); if (an) passeEin(j); } else rand[j] = null;
        namen[j].className = "bfilm-name" + (an ? " an" : "");
      }
      if (massEl) messe(t);
      if (stand) stand.textContent = (Math.round(t * 10) / 10).toFixed(1).replace(".", ",") + " s";
    }
    v.addEventListener("timeupdate", zeige);
    v.addEventListener("seeked", zeige);
    v.addEventListener("ended", function () { knopf.textContent = "Noch einmal"; zeige(); });
    v.addEventListener("pause", function () { if (!v.ended) knopf.textContent = "Weiter"; });
    v.addEventListener("play", function () { knopf.textContent = "Anhalten"; if (wandert) laufend(); });
    // timeupdate kommt nur etwa viermal je Sekunde, wandernde Namen brauchen jedes Bild
    function laufend() { if (v.paused || v.ended) return; zeige(); window.requestAnimationFrame(laufend); }
    if (fig.getAttribute("data-ton") !== null) {
      v.muted = true;
      var ton = document.createElement("button");
      ton.type = "button"; ton.className = "knopf bfilm-ton"; ton.textContent = "Ton an";
      ton.addEventListener("click", function () { v.muted = !v.muted; ton.textContent = v.muted ? "Ton an" : "Ton aus"; });
      knopf.parentNode.insertBefore(ton, knopf.nextSibling);
    }
    knopf.addEventListener("click", function () {
      if (!v.paused && !v.ended) { v.pause(); return; }
      if (v.ended || (v.duration && v.currentTime >= v.duration - 0.05)) v.currentTime = 0;
      spiele(v);
    });
    zeit.addEventListener("input", function () { v.pause(); if (v.duration) v.currentTime = zeit.value / 1000 * v.duration; zeige(); });

    var stufen = fig.querySelector(".bfilm-stufen");
    if (stufen) {
      stufen.hidden = false;
      stufen.addEventListener("click", function (e) {
        var s = e.target.getAttribute && e.target.getAttribute("data-sprung");
        if (s === null || !v.duration) return;
        v.pause(); v.currentTime = Math.min(Number(s), v.duration - 0.03); zeige();
      });
    }

    if (ruhig) {
      if (fig.getAttribute("data-ende")) v.poster = fig.getAttribute("data-ende");
      v.preload = "auto";
      v.addEventListener("loadedmetadata", function () { v.currentTime = Math.max(0, v.duration - 0.02); zeige(); });
      knopf.textContent = "Abspielen";
    } else if (fig.getAttribute("data-start") !== "nein" && "IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (e) {
        if (e[0].isIntersecting) { io.disconnect(); spiele(v); }
      }, { threshold: 0.6 });
      io.observe(v);
    }
    window.addEventListener("resize", zeige);
    zeige();
  }
  for (var k = 0; k < filme.length; k++) einrichten(filme[k]);
})();
