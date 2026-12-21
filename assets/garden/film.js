/* Entwurf 5 „Garden“: Blender-Filme mit Namen (Jahreszeiten, Plattentektonik, Synapse).
   Jede <figure class="bfilm"> hat ein Video und Namen (.bfilm-name) mit data-von und data-bis in Sekunden.
   Ein Name ist zu sehen, solange die Filmzeit dazwischen liegt. Ohne data-bis bleibt er bis zum Ende.
   Abspielen, Regler zum selbst Steuern. Startet einmal, wenn der Film ins Bild kommt.
   Bei „Ohne Bewegung“ oder prefers-reduced-motion: kein Start, der Film steht auf dem Endbild.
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
    v.removeAttribute("controls"); steuer.hidden = false;
    bild.className += " js";

    function zeige() {
      var t = v.currentTime, ende = v.duration && t >= v.duration - 0.05;
      if (v.duration) zeit.value = Math.round(t / v.duration * 1000);
      for (var j = 0; j < namen.length; j++) {
        var an = (t >= von[j] && t <= bis[j]) || (ende && bis[j] > 1e8);
        namen[j].className = "bfilm-name" + (an ? " an" : "");
      }
      if (stand) stand.textContent = (Math.round(t * 10) / 10).toFixed(1).replace(".", ",") + " s";
    }
    v.addEventListener("timeupdate", zeige);
    v.addEventListener("seeked", zeige);
    v.addEventListener("ended", function () { knopf.textContent = "Noch einmal"; zeige(); });
    v.addEventListener("pause", function () { if (!v.ended) knopf.textContent = "Weiter"; });
    v.addEventListener("play", function () { knopf.textContent = "Anhalten"; });
    knopf.addEventListener("click", function () {
      if (!v.paused && !v.ended) { v.pause(); return; }
      if (v.ended || (v.duration && v.currentTime >= v.duration - 0.05)) v.currentTime = 0;
      spiele(v);
    });
    zeit.addEventListener("input", function () { v.pause(); if (v.duration) v.currentTime = zeit.value / 1000 * v.duration; zeige(); });

    if (ruhig) {
      if (fig.getAttribute("data-ende")) v.poster = fig.getAttribute("data-ende");
      v.preload = "auto";
      v.addEventListener("loadedmetadata", function () { v.currentTime = Math.max(0, v.duration - 0.02); zeige(); });
      knopf.textContent = "Abspielen";
    } else if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (e) {
        if (e[0].isIntersecting) { io.disconnect(); spiele(v); }
      }, { threshold: 0.6 });
      io.observe(v);
    }
    zeige();
  }
  for (var k = 0; k < filme.length; k++) einrichten(filme[k]);
})();
