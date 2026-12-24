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
  /* Umschalten zwischen Film und Bild mit Nummern. Ohne Skript stehen beide untereinander. */
  [].forEach.call(document.querySelectorAll(".mb-umschalt"), function (u) {
    var K = [].slice.call(u.querySelectorAll("[data-zeigt]")), T = [].filter.call(u.parentNode.children, function (t) { return t.getAttribute("data-teil"); });
    function zeige(was) {
      K.forEach(function (k) { k.setAttribute("aria-pressed", String(k.getAttribute("data-zeigt") === was)); });
      T.forEach(function (t) { t.hidden = t.getAttribute("data-teil") !== was; var v = t.querySelector("video"); if (t.hidden && v) v.pause(); });
    }
    K.forEach(function (k) { k.addEventListener("click", function () { zeige(k.getAttribute("data-zeigt")); }); });
    u.hidden = false; zeige("film");
  });
})();
