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
  var feld = "", feldBox = document.getElementById("f-feld"), feldName = document.getElementById("f-feld-name"), feldWeg = document.getElementById("f-feld-weg");
  /* Am Handy sind die Themenfelder zuerst geschlossen (garden.js) */
  if (window.gardenKlapp) window.gardenKlapp(felder, ".mat-feld-kopf");
  if (window.gardenMeldungen) window.gardenMeldungen(document.querySelectorAll("#fach-aktuell-liste .meldung"));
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
      var gesperrt = feld && felder[i].getAttribute("data-feld") !== feld;
      var sichtbar = 0, li = felder[i].getElementsByTagName("li");
      for (var j = 0; j < li.length; j++) if (!li[j].hidden) sichtbar++;
      felder[i].hidden = sichtbar === 0 || gesperrt;
      felder[i].querySelector(".mat-zahl").textContent = sichtbar + (sichtbar === 1 ? " Seite" : " Seiten");
    }
    for (i = 0; i < faecher.length; i++) {
      var f2 = faecher[i].querySelectorAll(".mat-feld"), s2 = 0;
      for (var q = 0; q < f2.length; q++) if (!f2[q].hidden) s2++;
      faecher[i].hidden = s2 === 0;
    }
    var gezeigt = 0;
    for (i = 0; i < felder.length; i++) if (!felder[i].hidden) gezeigt += felder[i].getElementsByTagName("li").length - felder[i].querySelectorAll("li[hidden]").length;
    zahl.textContent = gezeigt + " von " + zeilen.length + " Seiten";
    leer.hidden = gezeigt > 0;
    feldBox.hidden = !feld;
    if (window.gardenKlapp) window.gardenKlapp.filter(felder, !!(feld || w || f.klasse.value || f.art.value));
  }
  text.addEventListener("input", filtern);
  for (var k in f) if (f.hasOwnProperty(k)) f[k].addEventListener("change", filtern);
  var kacheln = document.querySelectorAll(".kachel[data-feld], .zeile[data-feld]");
  function waehle(k) {
    feld = k.getAttribute("data-feld");
    var h3 = document.getElementById("feld-" + feld.replace(".", "-")).querySelector(".mat-feld-titel");
    feldName.textContent = h3.textContent.replace(/\s+/g, " ").replace(/^\s/, "") + ":";
    for (var q = 0; q < kacheln.length; q++) kacheln[q].className = kacheln[q].className.replace(/ aktiv\b/g, "") + (kacheln[q] === k ? " aktiv" : "");
    filtern();
  }
  for (var c = 0; c < kacheln.length; c++) (function (k) {
    k.addEventListener("click", function (ev) {
      ev.preventDefault();
      waehle(k);
      document.getElementById("liste").scrollIntoView();
    });
  })(kacheln[c]);
  feldWeg.addEventListener("click", function () {
    feld = "";
    for (var q = 0; q < kacheln.length; q++) kacheln[q].className = kacheln[q].className.replace(/ aktiv\b/g, "");
    filtern();
  });
  /* Adresse aus der Startseite: materialien.html?klasse=7, ?fach=Biologie, ?q=Vulkan */
  var such = location.search;
  function param(n) { var m = new RegExp("[?&]" + n + "=([^&]*)").exec(such); return m ? decodeURIComponent(m[1].replace(/\+/g, " ")) : ""; }
  if (param("klasse")) f.klasse.value = "Klasse " + param("klasse");
  if (param("fach")) f.fach.value = param("fach");
  if (param("q")) text.value = param("q");
  filtern();
})();
