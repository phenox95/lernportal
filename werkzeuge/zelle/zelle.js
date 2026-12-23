/* Die Zelle aufschneiden: Zellart wählen, Schnitt schieben, Modell und Mikroskopbild wechseln (ES5) */
(function () {
  "use strict";
  var ORT = "../../assets/garden/bilder/zelle/", TIEF = ["noch nicht aufgeschnitten", "Rand der Zelle", "vorderes Viertel", "kurz vor der Mitte", "Mitte", "hinter der Mitte", "hinteres Viertel"];
  function el(id) { return document.getElementById(id); }
  function alle(s) { return [].slice.call(document.querySelectorAll(s)); }
  var art = "tier", n = 4, geladen = {};
  var TEXT = {
    tier: ["Von außen siehst du nur die Zellmembran.", "Du siehst Zellplasma. Der Zellkern liegt tiefer.", "Mehr Zellplasma und Mitochondrien. Der Zellkern ist noch nicht zu sehen.", "Der Schnitt trifft den Zellkern.", "Der Zellkern ist fast in der Mitte getroffen. Darin liegt ein dunkles Kernkörperchen.", "Vom Zellkern ist nur noch ein kleineres Stück zu sehen.", "Der Schnitt liegt hinter dem Zellkern."],
    pflanze: ["Von außen siehst du nur die feste Zellwand.", "Du siehst Zellplasma und viele Chloroplasten. Die Vakuole liegt tiefer.", "Der Schnitt trifft die große Vakuole. Der Zellkern ist noch nicht zu sehen.", "Der Schnitt trifft den Zellkern. Er liegt am Rand neben der Vakuole.", "Zellkern, Vakuole und Chloroplasten sind gut zu sehen.", "Vom Zellkern ist nur noch ein kleines Stück zu sehen.", "Der Schnitt liegt hinter dem Zellkern."]
  };
  function hole(a) { if (geladen[a]) return; geladen[a] = 1; for (var i = 0; i < 7; i++) { new Image().src = ORT + a + "-" + i + ".webp"; if (i) new Image().src = ORT + "mikro-" + a + "-" + i + ".webp"; } }
  function zeichne() {
    var name = art === "tier" ? "Tierzelle" : "Pflanzenzelle";
    el("ze-modell").src = ORT + art + "-" + n + ".webp"; el("ze-modell").alt = "Modell der " + name + ", Schnitt: " + TIEF[n];
    el("ze-mikro").style.visibility = n ? "visible" : "hidden"; if (n) { el("ze-mikro").src = ORT + "mikro-" + art + "-" + n + ".webp"; el("ze-mikro").alt = "Dünner Schnitt durch die " + name + " an dieser Stelle, wie im Mikroskop"; }
    el("ze-leer").style.display = n ? "none" : "block";
    if (el("ze-text").textContent !== TEXT[art][n]) el("ze-text").textContent = TEXT[art][n]; el("ze-to").textContent = TIEF[n]; el("ze-t").value = n; el("ze-t").setAttribute("aria-valuetext", TIEF[n]);
  }
  function waehle(a) {
    art = a; alle(".au-punkt[aria-pressed=true]").forEach(function (b) { b.click(); });
    alle("[data-zelle]").forEach(function (e) { e.style.display = e.getAttribute("data-zelle") === a ? "" : "none"; });
    alle("input[name=ze-a],input[name=ze-b]").forEach(function (r) { r.checked = r.value === a; }); hole(a); zeichne();
  }
  alle("input[name=ze-a],input[name=ze-b]").forEach(function (r) { r.addEventListener("change", function () { if (r.checked) waehle(r.value); }); });
  ["input", "change"].forEach(function (e) { el("ze-t").addEventListener(e, function () { n = Math.round(+this.value); zeichne(); }); });
  waehle("tier");
})();
