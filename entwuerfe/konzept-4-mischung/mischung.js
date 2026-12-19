/* Entwurf 4 „Mischung“: gemeinsames Skript (Prototyp)
   1. Lesemodus vor dem ersten Zeichnen setzen (Skript im <head>, ohne defer).
   2. Menü und Lesemodus-Feld auf- und zuklappen (Esc schließt).
   3. Fachseite: In der Maßstabsleiste die Stufe markieren, die gerade zu sehen ist.
   Speichert nur im Browser (localStorage), sendet nichts. Ohne JavaScript bleibt
   jede Seite vollständig lesbar; es fehlen nur Lesemodus und Markierung. */
(function () {
  "use strict";
  var KEY = "mischung.lesen";
  var OPTIONEN = {
    groesse: { titel: "Schriftgröße", werte: [["normal", "Normal"], ["gross", "Groß"], ["sehr-gross", "Sehr groß"]] },
    abstand: { titel: "Zeilenabstand", werte: [["normal", "Normal"], ["weit", "Weit"]] },
    schrift: { titel: "Schrift", werte: [["standard", "Standard"], ["andika", "Nur Andika"], ["atkinson", "Atkinson"]] },
    theme: { titel: "Darstellung", werte: [["papier", "Hell"], ["kontrast", "Hoher Kontrast"], ["dunkel", "Dunkel"]] },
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
  window.mischungRuhig = function () {
    return prefs.ruhe === "an" || (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  };

  function felder() {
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
      if (e.key !== "Escape" && e.key !== "Esc") return;
      Array.prototype.forEach.call(knoepfe, function (k) {
        if (k.getAttribute("aria-expanded") === "true") { k.click(); k.focus(); }
      });
    });
  }

  function lesemodus() {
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

  /* Fachseite: aktive Stufe in der Leiste. Ältere Browser ohne
     IntersectionObserver zeigen die Leiste ohne Markierung. */
  function leiste() {
    var links = document.querySelectorAll(".leiste a[href^='#']");
    if (!links.length || !("IntersectionObserver" in window)) return;
    var zuLink = {};
    Array.prototype.forEach.call(links, function (a) { zuLink[a.getAttribute("href").slice(1)] = a; });
    function setze(id) {
      Array.prototype.forEach.call(links, function (a) {
        var an = a === zuLink[id];
        a.parentNode.classList.toggle("aktiv", an);
        if (an) a.setAttribute("aria-current", "location"); else a.removeAttribute("aria-current");
      });
    }
    var beob = new IntersectionObserver(function (eintraege) {
      eintraege.forEach(function (e) { if (e.isIntersecting) setze(e.target.id); });
    }, { rootMargin: "-35% 0px -60% 0px" });
    Object.keys(zuLink).forEach(function (id) { var el = document.getElementById(id); if (el) beob.observe(el); });
  }

  function bauen() { felder(); lesemodus(); leiste(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", bauen);
  else bauen();
})();
