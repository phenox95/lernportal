/* Entwurf 5 „Garden“: Filter der Materialübersicht. Kein Build, nur Attribute lesen, Zeilen und leere Gruppen aus- oder einblenden. */
(function () {
  "use strict";
  var wurzel = document.getElementById("material-liste");
  if (!wurzel) return;
  var zeilen = wurzel.getElementsByTagName("li");
  var felder = wurzel.querySelectorAll(".mat-feld");
  var faecher = wurzel.querySelectorAll(".mat-fach");
  var f = { fach: document.getElementById("f-fach"), klasse: document.getElementById("f-klasse"), art: document.getElementById("f-art") };
  var text = document.getElementById("f-text"), zahl = document.getElementById("f-zahl"), leer = document.getElementById("f-leer");
  function filtern() {
    var n = 0, i, w = text.value.toLowerCase().replace(/^\s+|\s+$/g, "");
    for (i = 0; i < zeilen.length; i++) {
      var z = zeilen[i];
      var ok = (!f.fach.value || z.getAttribute("data-fach") === f.fach.value) &&
               (!f.klasse.value || z.getAttribute("data-klasse") === f.klasse.value) &&
               (!f.art.value || z.getAttribute("data-art") === f.art.value) &&
               (!w || z.getAttribute("data-text").indexOf(w) >= 0);
      z.hidden = !ok;
      if (ok) n++;
    }
    for (i = 0; i < felder.length; i++) {
      var sichtbar = 0, li = felder[i].getElementsByTagName("li");
      for (var j = 0; j < li.length; j++) if (!li[j].hidden) sichtbar++;
      felder[i].hidden = sichtbar === 0;
      felder[i].querySelector(".mat-zahl").textContent = sichtbar + (sichtbar === 1 ? " Seite" : " Seiten");
    }
    for (i = 0; i < faecher.length; i++) {
      var f2 = faecher[i].querySelectorAll(".mat-feld"), s2 = 0;
      for (var q = 0; q < f2.length; q++) if (!f2[q].hidden) s2++;
      faecher[i].hidden = s2 === 0;
    }
    zahl.textContent = n + " von " + zeilen.length + " Seiten";
    leer.hidden = n > 0;
  }
  text.addEventListener("input", filtern);
  for (var k in f) if (f.hasOwnProperty(k)) f[k].addEventListener("change", filtern);
  filtern();
})();
