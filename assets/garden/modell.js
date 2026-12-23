/* Modellseiten: Nummern im Bild antippen, Namen erscheinen (ES5) */
(function () {
  "use strict";
  var P = [].slice.call(document.querySelectorAll(".au-punkt"));
  P.forEach(function (b) { b.nr = b.textContent; });
  function schalte(b) {
    var an = b.getAttribute("aria-pressed") !== "true";
    b.setAttribute("aria-pressed", String(an));
    b.setAttribute("aria-label", an ? b.nr + " " + b.getAttribute("data-n") : "Nummer " + b.nr + ": Namen zeigen");
    document.getElementById("au-geprueft").textContent = P.filter(function (p) { return p.getAttribute("aria-pressed") === "true"; }).map(function (p) { return p.nr + " " + p.getAttribute("data-n"); }).join(", ");
  }
  /* Am Handy überdecken sich die Tippflächen. Darum zählt die Nummer, die dem Finger am nächsten ist. */
  function naechste(b, e) {
    if (!e.detail || b.offsetWidth > 60) return b;             /* Tastatur oder aufgeklapptes Namensschild */
    var best = b, d = Infinity;
    P.forEach(function (p) {
      if (!p.offsetWidth || p.offsetWidth > 60) return;
      var r = p.getBoundingClientRect(), x = r.left + r.width / 2 - e.clientX, y = r.top + r.height / 2 - e.clientY;
      if (x * x + y * y < d) { d = x * x + y * y; best = p; }
    });
    return best;
  }
  P.forEach(function (b) { b.addEventListener("click", function (e) { schalte(naechste(b, e)); }); });
})();
