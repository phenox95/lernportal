/* Modelle und Filme (modelle/): nach Fach wählen und suchen. Ohne JavaScript bleibt die ganze Liste sichtbar.
   Speichert und sendet nichts. ES5 für alte Tafeln. */
(function () {
  "use strict";
  var wahl = document.getElementById("mo-wahl"), q = document.getElementById("mo-q"), leer = document.getElementById("mo-leer");
  if (!wahl) return;
  var knoepfe = wahl.querySelectorAll("button"), gruppen = document.querySelectorAll(".mo-gruppe"), fach = "";

  function glatt(t) { t = String(t).toLowerCase(); return t.normalize ? t.normalize("NFD").replace(/[\u0300-\u036f]/g, "") : t; }
  function zeigen() {
    var worte = glatt(q.value).split(/\s+/), n = 0, i, j, k;
    for (i = 0; i < gruppen.length; i++) {
      var passt = !fach || gruppen[i].getAttribute("data-fach") === fach, li = gruppen[i].querySelectorAll("li"), da = 0;
      for (j = 0; j < li.length; j++) {
        var text = glatt(li[j].getAttribute("data-worte")), ja = passt;
        for (k = 0; k < worte.length; k++) if (worte[k] && text.indexOf(worte[k]) < 0) ja = false;
        li[j].hidden = !ja;
        if (ja) da++;
      }
      gruppen[i].hidden = !da;
      n += da;
    }
    for (i = 0; i < knoepfe.length; i++) knoepfe[i].setAttribute("aria-pressed", knoepfe[i].getAttribute("data-fach") === fach ? "true" : "false");
    leer.textContent = n ? "" : "Dazu gibt es noch nichts. Versuche ein anderes Wort.";
  }
  function ausAdresse() {
    var m = /^#(bio|geo)$/.exec(location.hash);
    fach = m ? m[1] : "";
    zeigen();
  }
  for (var i = 0; i < knoepfe.length; i++) knoepfe[i].addEventListener("click", function () { fach = this.getAttribute("data-fach"); zeigen(); });
  q.addEventListener("input", zeigen);
  window.addEventListener("hashchange", ausAdresse);
  wahl.hidden = false;
  ausAdresse();
})();
