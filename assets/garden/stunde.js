/* Entwurf 5 „Garden“: Stundenseiten. Zeigt die Stunde aus der Adresse (stunde.html#b9-…) oder die Übersicht.
   Filter nach Fach, Klasse und Präsentation. QR-Code zum Teilen (qrcode.js, MIT, Kazuhiko Arase).
   Speichert nichts und sendet nichts. ES5 für alte Tafeln. */
(function () {
  "use strict";
  var uebersicht = document.getElementById("alle");
  if (!uebersicht) return;
  var stunden = document.querySelectorAll(".sd-stunde");
  /* Am Handy: zuerst Präsentation und Material, der Rest als Überschriften (garden.js) */
  if (window.gardenKlapp) {
    window.gardenKlapp(document.querySelectorAll(".sd-stunde .titel + .st-zwei > div:not(:first-child), .sd-stunde .st-zwei:not(:nth-child(2)) > div"), "h2");
    window.gardenLang(document.querySelectorAll(".sd-stunde .lead"));
  }
  var titel0 = document.title;
  var fachWort = { b: "bio", g: "geo" };

  function qr(ziel, adresse) {
    if (!ziel || ziel.getAttribute("data-fertig") === adresse || !window.qrcode) return;
    try {
      var q = window.qrcode(0, "M"); q.addData(adresse); q.make();
      ziel.innerHTML = '<div class="sd-qr">' + q.createSvgTag({ cellSize: 6, margin: 2, scalable: true }) + "</div>" +
        '<p class="klein sd-adresse"></p><p><button type="button" class="knopf">Adresse kopieren</button></p>';
      ziel.querySelector(".sd-adresse").textContent = adresse;
      var k = ziel.querySelector("button");
      k.addEventListener("click", function () {
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(adresse).then(function () { k.textContent = "Kopiert"; }, function () { k.textContent = "Bitte die Adresse oben abschreiben"; });
        else k.textContent = "Bitte die Adresse oben abschreiben";
      });
      var svg = ziel.querySelector("svg"); if (svg) { svg.setAttribute("role", "img"); svg.setAttribute("aria-label", "QR-Code zu dieser Stunde"); }
      ziel.setAttribute("data-fertig", adresse);
    } catch (x) { /* ohne Code bleibt der Hinweistext */ }
  }

  function zeigen() {
    var id = decodeURIComponent((location.hash || "").replace(/^#/, "")), treffer = null, i;
    for (i = 0; i < stunden.length; i++) {
      var ja = stunden[i].id === id;
      stunden[i].hidden = !ja;
      if (ja) treffer = stunden[i];
    }
    uebersicht.hidden = !!treffer;
    if (treffer) {
      document.title = treffer.querySelector("h1").textContent + ": Lernportal";
      document.documentElement.setAttribute("data-seitenfach", fachWort[treffer.getAttribute("data-fach")] || "");
      qr(treffer.querySelector("[data-teilen]"), location.href.split("?")[0]);
      window.scrollTo(0, 0);
      if (window.gardenMerken && document.readyState !== "loading") window.gardenMerken();
    } else {
      document.title = titel0;
      document.documentElement.removeAttribute("data-seitenfach");
    }
  }

  /* Filter der Übersicht */
  var filter = document.getElementById("sd-filter"), fach = document.getElementById("sd-fach"), klasse = document.getElementById("sd-klasse"),
      praes = document.getElementById("sd-praes"), zahl = document.getElementById("sd-zahl"), gruppen = document.querySelectorAll(".sd-gruppe");
  if (window.gardenKlapp) window.gardenKlapp(gruppen, "h3", ".sd-liste li");
  function filtern() {
    var f = fach.value, k = klasse.value, nurP = praes.getAttribute("aria-pressed") === "true", n = 0;
    for (var i = 0; i < gruppen.length; i++) {
      var g = gruppen[i], passt = (!f || g.getAttribute("data-fach") === f) && (!k || g.getAttribute("data-klasse") === k), sichtbar = 0;
      var zeilen = g.querySelectorAll("li");
      for (var j = 0; j < zeilen.length; j++) {
        var z = passt && (!nurP || zeilen[j].getAttribute("data-praes") === "ja");
        zeilen[j].hidden = !z; if (z) sichtbar++;
      }
      g.hidden = !sichtbar; n += sichtbar;
      if (window.gardenKlapp) window.gardenKlapp.zahl(g, sichtbar);
    }
    zahl.textContent = n === 1 ? "1 Stunde" : n + " Stunden";
    if (window.gardenKlapp) window.gardenKlapp.filter(gruppen, !!k);
  }
  if (filter) {
    filter.hidden = false;
    fach.addEventListener("change", filtern); klasse.addEventListener("change", filtern);
    praes.addEventListener("click", function () { praes.setAttribute("aria-pressed", praes.getAttribute("aria-pressed") === "true" ? "false" : "true"); filtern(); });
    var p = /[?&]fach=([bg])/.exec(location.search); if (p) fach.value = p[1];
    filtern();
  }

  window.addEventListener("hashchange", zeigen);
  zeigen();
})();
