/* Begriffe: Suche, Fach, Klasse, Buchstabenleiste, Erklärungen verdecken. Ohne JavaScript ist alles sichtbar. */
(function () {
  "use strict";
  var reg = document.getElementById("bg-register");
  if (!reg) return;
  var eintraege = reg.querySelectorAll(".bg-eintrag"), gruppen = reg.querySelectorAll(".bg-gruppe");
  var suche = document.getElementById("bg-suche"), klasse = document.getElementById("bg-klasse");
  var fachKn = document.querySelectorAll(".bg-wahl [data-f]"), ueben = document.getElementById("bg-ueben");
  var treffer = document.getElementById("bg-treffer"), nichts = document.getElementById("bg-nichts"), tipp = document.getElementById("bg-ueben-tipp");
  var fach = "", texte = [];
  function norm(t) { return t.toLowerCase().replace(/ä/g, "a").replace(/ö/g, "o").replace(/ü/g, "u").replace(/ß/g, "ss"); }
  for (var i = 0; i < eintraege.length; i++) texte.push(norm(eintraege[i].querySelector(".bg-wort-knopf").textContent + " " + eintraege[i].querySelector(".bg-erkl").textContent));

  function filtern() {
    var q = norm(suche.value.trim()), k = klasse.value, n = 0;
    for (var i = 0; i < eintraege.length; i++) {
      var el = eintraege[i];
      var ok = (!fach || (" " + el.getAttribute("data-f") + " ").indexOf(" " + fach + " ") >= 0)
        && (!k || (" " + el.getAttribute("data-k") + " ").indexOf(" " + k + " ") >= 0)
        && (!q || texte[i].indexOf(q) >= 0);
      el.hidden = !ok; if (ok) n++;
    }
    for (i = 0; i < gruppen.length; i++) {
      var sichtbar = gruppen[i].querySelectorAll(".bg-eintrag:not([hidden])").length > 0;
      gruppen[i].hidden = !sichtbar;
      var a = document.querySelector('.bg-leiste a[data-bu="' + gruppen[i].id.slice(2) + '"]');
      if (a) { a.className = sichtbar ? "" : "leer"; if (sichtbar) a.removeAttribute("aria-disabled"); else a.setAttribute("aria-disabled", "true"); }
    }
    nichts.hidden = n > 0;
    treffer.textContent = n === eintraege.length ? "" : n + (n === 1 ? " Begriff" : " Begriffe") + " gefunden";
  }
  suche.addEventListener("input", filtern);
  klasse.addEventListener("change", filtern);
  for (i = 0; i < fachKn.length; i++) fachKn[i].addEventListener("click", function () {
    fach = this.getAttribute("data-f");
    for (var j = 0; j < fachKn.length; j++) fachKn[j].setAttribute("aria-pressed", fachKn[j] === this ? "true" : "false");
    filtern();
  });

  function setzeUeben(an) {
    ueben.setAttribute("aria-pressed", an ? "true" : "false");
    reg.className = "rahmen bg-register" + (an ? " bg-ueben-an" : "");
    tipp.hidden = !an;
    for (var i = 0; i < eintraege.length; i++) {
      eintraege[i].className = "bg-eintrag" + (an ? " zu" : "");
      eintraege[i].querySelector(".bg-wort-knopf").setAttribute("aria-expanded", an ? "false" : "true");
    }
  }
  ueben.addEventListener("click", function () { setzeUeben(ueben.getAttribute("aria-pressed") !== "true"); });
  reg.addEventListener("click", function (ev) {
    var b = ev.target.closest ? ev.target.closest(".bg-wort-knopf") : null;
    if (!b || ueben.getAttribute("aria-pressed") !== "true") return;
    var li = b.parentNode.parentNode, zu = li.className.indexOf("zu") >= 0;
    li.className = "bg-eintrag" + (zu ? "" : " zu");
    b.setAttribute("aria-expanded", zu ? "true" : "false");
  });
  filtern();
})();
