/* Lesemodus und Menü für Entwurf 1 „Scientific Editorial“.
   Wird im <head> ohne defer geladen, damit die gespeicherten Einstellungen
   schon vor dem ersten Zeichnen gelten (kein Springen der Schrift).
   Gespeichert wird nur auf diesem Gerät (localStorage), nichts wird übertragen.
   Bewusst ES5 (var, function), damit ältere Board-Browser es ausführen. */
(function () {
  var KEY = "lp-entwurf1-lesen";
  var STANDARD = { groesse: "1", abstand: "normal", schrift: "andika", kontrast: "papier", ruhig: "aus" };
  var html = document.documentElement;
  var werte = {};

  function laden() {
    var gespeichert = {};
    try { gespeichert = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { gespeichert = {}; }
    for (var k in STANDARD) { werte[k] = gespeichert[k] || STANDARD[k]; }
  }
  function anwenden() {
    for (var k in werte) { html.setAttribute("data-" + k, werte[k]); }
  }
  function speichern() {
    try { localStorage.setItem(KEY, JSON.stringify(werte)); } catch (e) { /* privater Modus: nur für diese Seite */ }
  }
  laden();
  anwenden();

  function knoepfeAktualisieren() {
    var knoepfe = document.querySelectorAll("[data-einstellung]");
    for (var i = 0; i < knoepfe.length; i++) {
      var b = knoepfe[i];
      b.setAttribute("aria-pressed", werte[b.getAttribute("data-einstellung")] === b.getAttribute("data-wert") ? "true" : "false");
    }
  }

  function umschalten(knopf, ziel, fokusZiel) {
    var offen = knopf.getAttribute("aria-expanded") === "true";
    knopf.setAttribute("aria-expanded", offen ? "false" : "true");
    if (ziel.classList.contains("nav")) { ziel.classList.toggle("offen", !offen); }
    else { ziel.hidden = offen; }
    if (!offen && fokusZiel) { fokusZiel.focus(); }
  }

  document.addEventListener("DOMContentLoaded", function () {
    var menueKnopf = document.getElementById("menue-knopf");
    var nav = document.getElementById("nav");
    if (menueKnopf && nav) {
      menueKnopf.addEventListener("click", function () { umschalten(menueKnopf, nav); });
    }
    var lesenKnopf = document.getElementById("lesen-knopf");
    var lesen = document.getElementById("lesen");
    if (lesenKnopf && lesen) {
      lesenKnopf.addEventListener("click", function () { umschalten(lesenKnopf, lesen, lesen.querySelector("h2")); });
      document.addEventListener("keydown", function (e) {
        if ((e.key === "Escape" || e.keyCode === 27) && !lesen.hidden) {
          lesen.hidden = true; lesenKnopf.setAttribute("aria-expanded", "false"); lesenKnopf.focus();
        }
      });
    }
    document.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest("[data-einstellung]") : null;
      if (!b) { return; }
      werte[b.getAttribute("data-einstellung")] = b.getAttribute("data-wert");
      anwenden(); speichern(); knoepfeAktualisieren();
    });
    var zurueck = document.getElementById("lesen-zuruecksetzen");
    if (zurueck) {
      zurueck.addEventListener("click", function () {
        for (var k in STANDARD) { werte[k] = STANDARD[k]; }
        anwenden(); speichern(); knoepfeAktualisieren();
      });
    }
    knoepfeAktualisieren();
  });
})();
