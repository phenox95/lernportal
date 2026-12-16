/* Konzept 3 „Lernraum" – gemeinsames Skript der Prototypen.
   1. Lesemodus: Einstellungen vor dem ersten Zeichnen setzen (Skript im <head>, ohne defer).
   2. Menü und Lesemodus-Feld in der Kopfzeile auf- und zuklappen.
   Speichert nur im Browser (localStorage), überträgt nichts. Ohne JavaScript
   bleibt die Seite vollständig lesbar, nur der Lesemodus fehlt. */
(function () {
  "use strict";
  var KEY = "lernraum.lesen";
  var OPTIONEN = {
    groesse: { titel: "Schriftgröße", werte: [["normal", "Normal"], ["gross", "Groß"], ["sehr-gross", "Sehr groß"]] },
    abstand: { titel: "Zeilenabstand", werte: [["normal", "Normal"], ["weit", "Weit"]] },
    schrift: { titel: "Schrift", werte: [["standard", "Standard"], ["andika", "Nur Andika"], ["atkinson", "Atkinson"]] },
    kontrast: { titel: "Darstellung", werte: [["standard", "Papier"], ["hoch", "Hoher Kontrast"], ["dunkel", "Dunkel"]] },
    ruhe: { titel: "Bewegung", werte: [["aus", "Normal"], ["an", "Ohne Bewegung"]] }
  };
  function laden() {
    var p = {};
    try { p = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { p = {}; }
    Object.keys(OPTIONEN).forEach(function (k) {
      var ok = OPTIONEN[k].werte.some(function (w) { return w[0] === p[k]; });
      if (!ok) p[k] = OPTIONEN[k].werte[0][0];
    });
    return p;
  }
  function anwenden(p) {
    Object.keys(p).forEach(function (k) { document.documentElement.setAttribute("data-" + k, p[k]); });
  }
  var prefs = laden();
  anwenden(prefs);

  function bauen() {
    /* Knöpfe in der Kopfzeile: data-oeffnet="<id des Feldes>" */
    var knoepfe = document.querySelectorAll("[data-oeffnet]");
    Array.prototype.forEach.call(knoepfe, function (k) {
      var feld = document.getElementById(k.getAttribute("data-oeffnet"));
      if (!feld) return;
      k.hidden = false;
      k.setAttribute("aria-expanded", "false");
      k.setAttribute("aria-controls", feld.id);
      k.addEventListener("click", function () {
        var auf = k.getAttribute("aria-expanded") !== "true";
        Array.prototype.forEach.call(knoepfe, function (anderer) {
          if (anderer === k) return;
          anderer.setAttribute("aria-expanded", "false");
          var f = document.getElementById(anderer.getAttribute("data-oeffnet"));
          if (f) f.classList.remove("offen");
        });
        k.setAttribute("aria-expanded", auf ? "true" : "false");
        feld.classList.toggle("offen", auf);
        if (auf) { var erstes = feld.querySelector("a, input, button"); if (erstes) erstes.focus(); }
      });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      Array.prototype.forEach.call(knoepfe, function (k) {
        if (k.getAttribute("aria-expanded") === "true") { k.click(); k.focus(); }
      });
    });

    /* Lesemodus-Feld füllen */
    var ziel = document.getElementById("lesen-gruppen");
    if (!ziel) return;
    Object.keys(OPTIONEN).forEach(function (k) {
      var fs = document.createElement("fieldset");
      fs.className = "lesen-gruppe";
      var lg = document.createElement("legend");
      lg.textContent = OPTIONEN[k].titel;
      fs.appendChild(lg);
      var wahl = document.createElement("div");
      wahl.className = "wahl";
      OPTIONEN[k].werte.forEach(function (w) {
        var l = document.createElement("label");
        var i = document.createElement("input");
        i.type = "radio"; i.name = "lesen-" + k; i.value = w[0]; i.checked = prefs[k] === w[0];
        i.addEventListener("change", function () {
          prefs[k] = w[0]; anwenden(prefs);
          try { localStorage.setItem(KEY, JSON.stringify(prefs)); } catch (e) { /* ohne Speicher */ }
        });
        var s = document.createElement("span");
        s.textContent = w[1];
        l.appendChild(i); l.appendChild(s); wahl.appendChild(l);
      });
      fs.appendChild(wahl);
      ziel.appendChild(fs);
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", bauen);
  else bauen();
})();
