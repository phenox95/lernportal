/* Entwurf 5 „Garden“: Reise zum Erdmittelpunkt. Regler = Tiefe, Bild zeigt die Schicht hell, Punkt wandert auf der Schnittkante.
   Bildpunkte der Kante aus Blender (world_to_camera_view): Oberfläche 6,46 %, Kruste/Mantel 8,33 %, Mantel/Kern 27,01 %, Kern innen 42,2 %, Mitte 50 %. */
(function () {
  "use strict";
  var r = document.getElementById("erd-tiefe");
  if (!r) return;
  var stapel = document.getElementById("erd-stapel"), kopf = document.getElementById("erd-kopf"), bohr = document.getElementById("erd-bohrung");
  var anz = document.getElementById("erd-anzeige"), hell = stapel.querySelectorAll(".erd-hell"), li = document.querySelectorAll(".erd-liste li");
  stapel.className += " js";
  // Tiefe (km), Bildhöhe (%), Temperatur (°C, Schätzwert)
  var P = [[0, 6.46, 15], [70, 8.33, 900], [2900, 27.01, 3700], [5100, 42.2, 5000], [6371, 50, 6000]];
  var NAME = ["Erdkruste", "Erdmantel", "Äußerer Kern", "Innerer Kern"], ZUST = ["fest", "fest, aber zäh", "flüssig", "fest"];
  var MITTE = [20, 1500, 4000, 5800], letzte = -1;
  function zahl(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "."); }
  function zeige() {
    var t = Number(r.value), i = 0;
    while (i < 3 && t > P[i + 1][0]) i++;
    var a = P[i], b = P[i + 1], f = (t - a[0]) / (b[0] - a[0]);
    var y = a[1] + f * (b[1] - a[1]), temp = Math.round((a[2] + f * (b[2] - a[2])) / 100) * 100;
    kopf.style.top = y + "%";
    bohr.style.height = (y - P[0][1]) + "%";
    if (i !== letzte) {
      for (var j = 0; j < hell.length; j++) hell[j].className = "erd-hell" + (j === i ? " an" : "");
      for (j = 0; j < li.length; j++) li[j].className = j === i ? "an" : "";
      letzte = i;
    }
    anz.innerHTML = '<span class="erd-km">' + zahl(t) + " km</span><b>" + NAME[i] + "</b>, " + ZUST[i] + ", etwa " + zahl(Math.max(temp, 15)) + " °C"
      + (t <= 13 ? '<span class="erd-fakt klein">Das tiefste Bohrloch der Welt ist gut 12 km tief (Kola, Russland).</span>' : "");
  }
  r.addEventListener("input", zeige);
  var nr = stapel.querySelectorAll(".mikro-nr");
  for (var k = 0; k < nr.length; k++) nr[k].addEventListener("click", function () { r.value = MITTE[Number(this.getAttribute("data-schicht")) - 1]; zeige(); });
  zeige();
})();
/* Film: hereindrehen und Schalen zerlegen. Knopf spielt ab, Regler spult selbst. Startet einmal von selbst, wenn er ins Bild kommt (nicht im Lesemodus ohne Bewegung). */
(function () {
  "use strict";
  var v = document.getElementById("erd-video");
  if (!v) return;
  var knopf = document.getElementById("erd-abspielen"), feld = document.getElementById("erd-film-regler"), r = document.getElementById("erd-film-zeit");
  var bild = document.getElementById("erd-film-bild");
  v.removeAttribute("controls"); bild.className += " js"; knopf.hidden = false; feld.hidden = false;
  function ende() { bild.className = "erd-film-bild js" + (v.duration && v.currentTime > v.duration - 0.35 ? " fertig" : ""); }
  function stand() { if (v.duration) r.value = Math.round(v.currentTime / v.duration * 1000); ende(); }
  v.addEventListener("timeupdate", stand);
  v.addEventListener("ended", function () { r.value = 1000; ende(); knopf.textContent = "Noch einmal"; });
  knopf.addEventListener("click", function () { if (v.ended || v.currentTime >= v.duration - 0.05) v.currentTime = 0; knopf.textContent = "Abspielen"; var p = v.play(); if (p && p.catch) p.catch(function () {}); });
  r.addEventListener("input", function () { v.pause(); if (v.duration) v.currentTime = r.value / 1000 * v.duration; ende(); });
  var ruhig = (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) || document.documentElement.getAttribute("data-ruhe") === "an";
  if (!ruhig && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (e) {
      if (e[0].isIntersecting) { io.disconnect(); var p = v.play(); if (p && p.catch) p.catch(function () {}); }
    }, { threshold: 0.6 });
    io.observe(v);
  }
})();
