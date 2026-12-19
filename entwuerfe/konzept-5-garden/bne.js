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
  var knoepfe = document.querySelectorAll(".bne-wahl .f-thema"), fachwahl = "alle";
  function filtern() {
    var k, i;
    for (i = 0; i < knoepfe.length; i++) knoepfe[i].setAttribute("aria-pressed", knoepfe[i].getAttribute("data-f") === fachwahl ? "true" : "false");
    for (i = 0; i < kacheln.length; i++) {
      var n = fachwahl === "alle" ? Number(kacheln[i].getAttribute("data-bio")) + Number(kacheln[i].getAttribute("data-geo")) : Number(kacheln[i].getAttribute("data-" + fachwahl));
      kacheln[i].className = "bne-kachel" + (Number(kacheln[i].getAttribute("data-bio")) + Number(kacheln[i].getAttribute("data-geo")) === 0 ? " leer" : (n === 0 ? " ausgeblendet" : ""));
    }
    var fs = document.querySelectorAll(".bne-fach");
    for (i = 0; i < fs.length; i++) fs[i].hidden = !(fachwahl === "alle" || fs[i].getAttribute("data-fach") === fachwahl);
  }
  for (var q = 0; q < knoepfe.length; q++) knoepfe[q].addEventListener("click", function () { fachwahl = this.getAttribute("data-f"); filtern(); });
  var start = location.hash.slice(1);
  zeige(document.getElementById(start) && /^ziel-/.test(start) ? start : "ziel-1", false);
})();
