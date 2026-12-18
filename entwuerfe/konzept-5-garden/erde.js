/* Entwurf 5 „Garden“: Reise zum Erdmittelpunkt.
   Film (Blender, 204 Bilder, 24 B/s): hereindrehen, 5 Schalen nebeneinander (Namen 4,85 bis 5,7 s), wieder zusammen. Das letzte Bild
   ist die geöffnete Erde. Darauf liegen die Bohrbilder (gleiche Kamera): Tiefenregler, Schicht leuchtet, Bohrkopf auf der Schnittkante.
   Kante (world_to_camera_view): Oberfläche 9,6 %, Kruste/oberer Mantel 11,27 %, 660 km 13,95 %, Mantel/Kern 28,33 %, Kern innen 42,56 %, Mitte 50 %. */
(function () {
  "use strict";
  var v = document.getElementById("erd-video");
  if (!v) return;
  var bild = document.getElementById("erd-film-bild"), steuer = document.getElementById("erd-film-steuer");
  var knopf = document.getElementById("erd-abspielen"), zeit = document.getElementById("erd-film-zeit");
  var r = document.getElementById("erd-tiefe"), anz = document.getElementById("erd-anzeige");
  var kopf = document.getElementById("erd-kopf"), bohr = document.getElementById("erd-bohrung");
  var hell = bild.querySelectorAll(".erd-hell"), li = document.querySelectorAll(".erd-liste li");
  var thermo = document.getElementById("erd-thermo"), thermoFeld = document.getElementById("erd-thermo-feld");
  v.removeAttribute("controls"); steuer.hidden = false; thermoFeld.hidden = false;
  var basis = "erd-film-bild js", modus = "";

  function setze(m) { modus = m; bild.className = basis + (m ? " " + m : ""); }
  function filmStand() {
    var t = v.currentTime;
    if (v.duration) zeit.value = Math.round(t / v.duration * 1000);
    if (t >= 4.85 && t <= 5.7) setze("namen");
    else if (v.duration && t >= v.duration - 0.45) setze("bohren");
    else setze("");
  }
  v.addEventListener("timeupdate", filmStand);
  v.addEventListener("seeked", filmStand);
  v.addEventListener("ended", function () { setze("bohren"); knopf.textContent = "Noch einmal"; });
  knopf.addEventListener("click", function () {
    if (v.ended || (v.duration && v.currentTime >= v.duration - 0.05)) v.currentTime = 0;
    knopf.textContent = "Abspielen"; setze("");
    var p = v.play(); if (p && p.catch) p.catch(function () {});
  });
  zeit.addEventListener("input", function () { v.pause(); if (v.duration) v.currentTime = zeit.value / 1000 * v.duration; filmStand(); });

  // Bohren
  var P = [[0, 9.6, 15], [70, 11.27, 900], [660, 13.95, 1600], [2900, 28.33, 3700], [5100, 42.56, 5000], [6371, 50, 6000]];
  var NAME = ["Erdkruste", "Oberer Mantel", "Unterer Mantel", "Äußerer Kern", "Innerer Kern"], ZUST = ["fest", "fest, in Teilen zähflüssig", "fest", "flüssig", "fest"];
  var MITTE = [20, 350, 1800, 4000, 5800], letzte = -1;
  function zahl(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "."); }
  function bohre() {
    if (modus !== "bohren") { v.pause(); if (v.duration) v.currentTime = v.duration; setze("bohren"); }
    var t = Number(r.value), i = 0;
    while (i < P.length - 2 && t > P[i + 1][0]) i++;
    var a = P[i], b = P[i + 1], f = (t - a[0]) / (b[0] - a[0]);
    var y = a[1] + f * (b[1] - a[1]), temp = Math.max(15, Math.round((a[2] + f * (b[2] - a[2])) / 100) * 100);
    kopf.style.top = y + "%"; bohr.style.height = (y - P[0][1]) + "%";
    var s = Math.max(0.02, temp / 6000);
    thermo.style.webkitTransform = "scaleX(" + s + ")"; thermo.style.transform = "scaleX(" + s + ")";
    if (i !== letzte) {
      for (var j = 0; j < hell.length; j++) hell[j].className = "erd-hell" + (j === i + 1 ? " an" : "");
      for (j = 0; j < li.length; j++) li[j].className = j === i ? "an" : "";
      letzte = i;
    }
    anz.innerHTML = '<span class="erd-km">' + zahl(t) + " km</span><b>" + NAME[i] + "</b>, " + ZUST[i] + ", etwa " + zahl(temp) + " °C"
      + (t <= 13 ? '<span class="erd-fakt klein">Das tiefste Bohrloch der Welt ist gut 12 km tief (Kola, Russland).</span>' : "");
  }
  r.addEventListener("input", bohre);
  var nr = bild.querySelectorAll(".mikro-nr");
  for (var k = 0; k < nr.length; k++) nr[k].addEventListener("click", function () { r.value = MITTE[Number(this.getAttribute("data-schicht")) - 1]; bohre(); });
  setze("");

  var ruhig = (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) || document.documentElement.getAttribute("data-ruhe") === "an";
  if (ruhig) { v.addEventListener("loadedmetadata", function () { v.currentTime = v.duration; setze("bohren"); }); }
  else if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (e) {
      if (e[0].isIntersecting) { io.disconnect(); if (modus !== "bohren") { var p = v.play(); if (p && p.catch) p.catch(function () {}); } }
    }, { threshold: 0.6 });
    io.observe(v);
  }
})();
