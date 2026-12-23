/* Modellseiten: Nummern im Bild antippen, Namen erscheinen (ES5) */
(function () {
  "use strict";
  [].forEach.call(document.querySelectorAll(".au-punkt"), function (b) {
    var nr = b.textContent;
    b.addEventListener("click", function () {
      var an = b.getAttribute("aria-pressed") !== "true";
      b.setAttribute("aria-pressed", String(an));
      b.setAttribute("aria-label", an ? nr + " " + b.getAttribute("data-n") : "Nummer " + nr + ": Namen zeigen");
      document.getElementById("au-geprueft").textContent = [].map.call(document.querySelectorAll('.au-punkt[aria-pressed="true"]'), function (p) { return p.textContent + " " + p.getAttribute("data-n"); }).join(", ");
    });
  });
})();
