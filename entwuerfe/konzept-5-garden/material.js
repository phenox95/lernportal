/* Entwurf 5 „Garden“: Filter der Materialübersicht. Kein Build, nur Attribute lesen und Zeilen ein- oder ausblenden. */
(function () {
  "use strict";
  var liste = document.getElementById("material-liste");
  if (!liste) return;
  var zeilen = liste.getElementsByTagName("li");
  var felder = { fach: document.getElementById("f-fach"), klasse: document.getElementById("f-klasse"), art: document.getElementById("f-art") };
  var text = document.getElementById("f-text"), zahl = document.getElementById("f-zahl"), leer = document.getElementById("f-leer");
  function filtern() {
    var n = 0, w = text.value.toLowerCase().replace(/^\s+|\s+$/g, "");
    for (var i = 0; i < zeilen.length; i++) {
      var z = zeilen[i];
      var ok = (!felder.fach.value || z.getAttribute("data-fach") === felder.fach.value) &&
               (!felder.klasse.value || z.getAttribute("data-klasse") === felder.klasse.value) &&
               (!felder.art.value || z.getAttribute("data-art") === felder.art.value) &&
               (!w || z.getAttribute("data-text").indexOf(w) >= 0);
      z.hidden = !ok;
      if (ok) n++;
    }
    zahl.textContent = n + " von " + zeilen.length + " Seiten";
    leer.hidden = n > 0;
  }
  text.addEventListener("input", filtern);
  for (var k in felder) if (felder.hasOwnProperty(k)) felder[k].addEventListener("change", filtern);
  filtern();
})();
