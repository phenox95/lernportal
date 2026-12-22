/* Entwurf 5 „Garden“: Filter der Nachrichten nach Fach und Art der Quelle. Blendet Meldungen und leere Monate aus. */
(function () {
  "use strict";
  var liste = document.getElementById("n-liste");
  if (!liste) return;
  var fach = document.getElementById("n-fach"), art = document.getElementById("n-art"), zahl = document.getElementById("n-zahl");
  var meldungen = liste.querySelectorAll(".meldung"), monate = liste.querySelectorAll(".n-monat");
  if (window.gardenKlapp) {
    window.gardenKlapp(monate, ".n-monat-kopf", ".meldung");
    window.gardenKlapp.oeffnen(monate[0]);
    window.gardenMeldungen(meldungen);
  }
  function filtern() {
    var n = 0, i;
    for (i = 0; i < meldungen.length; i++) {
      var m = meldungen[i];
      var ok = (!fach.value || m.getAttribute("data-fach").indexOf(fach.value) >= 0) && (!art.value || m.getAttribute("data-art") === art.value);
      m.hidden = !ok;
      if (ok) n++;
    }
    for (i = 0; i < monate.length; i++) {
      var s = monate[i].querySelectorAll(".meldung"), v = 0;
      for (var j = 0; j < s.length; j++) if (!s[j].hidden) v++;
      monate[i].hidden = v === 0;
      if (window.gardenKlapp) window.gardenKlapp.zahl(monate[i], v);
    }
    zahl.textContent = n + " von " + meldungen.length + " Meldungen";
    if (window.gardenKlapp) window.gardenKlapp.filter(monate, !!(fach.value || art.value));
  }
  fach.addEventListener("change", filtern);
  art.addEventListener("change", filtern);
  filtern();
})();
