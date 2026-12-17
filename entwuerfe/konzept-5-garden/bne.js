/* Entwurf 5 „Garden“: Ziel-Kachel antippen zeigt Frage und Material des Ziels. Ohne JavaScript stehen alle Ziele untereinander. */
(function () {
  "use strict";
  var kacheln = document.querySelectorAll(".bne-kachel"), panels = document.querySelectorAll(".bne-panel");
  if (!kacheln.length) return;
  document.documentElement.className += " js-bne";
  function zeige(id, springen) {
    var i, treffer = null;
    for (i = 0; i < panels.length; i++) {
      var an = panels[i].id === id;
      panels[i].className = "bne-panel" + (an ? " offen" : "");
      if (an) treffer = panels[i];
    }
    for (i = 0; i < kacheln.length; i++) {
      if (kacheln[i].getAttribute("href") === "#" + id) kacheln[i].setAttribute("aria-current", "true");
      else kacheln[i].removeAttribute("aria-current");
    }
    if (treffer && springen) treffer.scrollIntoView(true);
  }
  for (var i = 0; i < kacheln.length; i++) {
    kacheln[i].addEventListener("click", function (ev) {
      ev.preventDefault();
      var id = this.getAttribute("href").slice(1);
      zeige(id, true);
      if (history.replaceState) history.replaceState(null, "", "#" + id);
    });
  }
  var start = location.hash.slice(1);
  zeige(document.getElementById(start) && /^ziel-/.test(start) ? start : "ziel-1", false);
})();
