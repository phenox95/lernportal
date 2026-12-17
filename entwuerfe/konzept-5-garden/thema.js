/* Entwurf 5 „Garden“: Themenseite Klimawandel (Prototyp)
   Umschalter „Früher“ / „Mehr Treibhausgase“ am Treibhausschema. Der Text wechselt mit,
   die Pfeile und Gasmoleküle ändern sich per CSS-Übergang (opacity, stroke-width).
   Ohne JavaScript steht der Text für beide Fälle auf der Seite (verborgenes bleibt lesbar durch „hidden“ nur mit Skript). */
(function () {
  "use strict";
  var wurzel = document.getElementById("treib");
  if (!wurzel) return;
  var svg = document.getElementById("treib-svg");
  var knoepfe = wurzel.querySelectorAll("[data-modus].phase");
  var texte = wurzel.querySelectorAll("p.modus-text");
  function setze(m) {
    svg.setAttribute("class", m === "mehr" ? "mehr-modus" : "wenig-modus");
    for (var i = 0; i < knoepfe.length; i++) {
      var an = knoepfe[i].getAttribute("data-modus") === m;
      knoepfe[i].className = "phase" + (an ? " aktiv" : "");
      knoepfe[i].setAttribute("aria-pressed", an ? "true" : "false");
    }
    for (var k = 0; k < texte.length; k++) texte[k].hidden = texte[k].getAttribute("data-modus") !== m;
  }
  for (var i = 0; i < knoepfe.length; i++) (function (b) { b.addEventListener("click", function () { setze(b.getAttribute("data-modus")); }); })(knoepfe[i]);
  setze("wenig");
})();
