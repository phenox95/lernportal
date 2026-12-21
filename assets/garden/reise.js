/* Entwurf 5 „Garden“: Scroll-Reise durch die Größen (Biologie).
   Ein hoher Bereich, darin eine feste Bühne. Die Scrollposition bestimmt, welche der 7 Szenen zu sehen ist.
   Bewegt werden nur transform und opacity. Ohne JavaScript stehen alle Szenen untereinander.
   Bei „Ohne Bewegung“ und prefers-reduced-motion wechseln die Szenen ohne Zoom. */
(function () {
  "use strict";
  var wurzel = document.getElementById("reise");
  if (!wurzel) return;
  var spur = document.getElementById("reise-spur");
  var szenen = wurzel.querySelectorAll(".reise-szene");
  var zahl = document.getElementById("reise-zahl"), schritt = document.getElementById("reise-schritt");
  var N = szenen.length, zeichnungen = [];
  for (var q = 0; q < N; q++) zeichnungen.push(szenen[q].querySelector(".reise-zeich"));
  var ZAHLEN = ["10⁰ m", "10⁻² m", "10⁻⁴ m", "10⁻⁵ m", "10⁻⁶ m", "10⁻⁷ m", "10⁻⁹ m"];
  var wartet = false, aktiv = -1;
  function ruhig() {
    var an = document.documentElement.getAttribute("data-ruhe") === "an";
    var mq = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    return an || mq;
  }
  function zeichne() {
    wartet = false;
    var r = spur.getBoundingClientRect();
    var h = window.innerHeight || document.documentElement.clientHeight;
    var weg = r.height - h;
    var p = weg > 0 ? Math.min(1, Math.max(0, -r.top / weg)) : 0;
    var x = p * (N - 1);
    var nah = Math.round(x), still = ruhig();
    for (var i = 0; i < N; i++) {
      var d = x - i, a = Math.abs(d), s = szenen[i];
      var op = still ? (i === nah ? 1 : 0) : Math.max(0, Math.min(1, 1.9 - a * 3.6));
      var sk = still ? 1 : Math.pow(1.7, (d < 0 ? -1 : 1) * Math.min(1.4, Math.max(0, a - 0.2)));
      s.style.opacity = op.toFixed(3);
      zeichnungen[i].style.transform = "scale(" + sk.toFixed(3) + ")";
      s.style.visibility = op > 0.01 ? "visible" : "hidden";
      s.setAttribute("aria-hidden", i === nah ? "false" : "true");
    }
    if (nah !== aktiv) {
      aktiv = nah;
      zahl.textContent = ZAHLEN[nah];
      schritt.textContent = (nah + 1) + " von " + N;
    }
  }
  function frage() { if (!wartet) { wartet = true; window.requestAnimationFrame(zeichne); } }
  wurzel.className += " js";
  window.addEventListener("scroll", frage, false);
  window.addEventListener("resize", frage, false);
  zeichne();
})();
