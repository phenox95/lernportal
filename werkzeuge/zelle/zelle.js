/* Die Zelle aufschneiden: Zellart wählen, Schnitt schieben oder abspielen, Modell und Mikroskopbild wechseln (ES5) */
(function () {
  "use strict";
  var ORT = "../../assets/garden/bilder/zelle/", MAX = 24, MITTE = 14;
  function el(id) { return document.getElementById(id); }
  function alle(s) { return [].slice.call(document.querySelectorAll(s)); }
  var art = "tier", n = MITTE, geladen = {}, uhr = null;
  function tief(i) { return !i ? "noch nicht aufgeschnitten" : i === MITTE ? "Mitte" : i < 4 ? "ganz oben" : i < 9 ? "oberes Viertel" : i < MITTE ? "kurz über der Mitte" : i < 20 ? "unter der Mitte" : "unteres Viertel"; }
  /* Texte: ab welchem Schnitt sie gelten */
  var TEXT = {
    tier: [
      [0, "Von außen siehst du nur die Zellmembran. Sie hat viele Falten. Damit greift die Fresszelle Krankheitserreger."],
      [1, "Der Schnitt trifft nur Zellplasma und Falten der Zellmembran. Der Zellkern liegt tiefer."],
      [3, "Du siehst Zellplasma und die ersten Mitochondrien. Der Zellkern ist noch nicht zu sehen."],
      [6, "Jetzt sind viele Mitochondrien zu sehen. Der Zellkern liegt noch tiefer."],
      [8, "Der Schnitt trifft den Zellkern ganz oben. Es sieht aus, als wären es 2 Stücke."],
      [10, "Der Zellkern ist jetzt ein Stück. Mit jedem Schnitt wird er größer."],
      [14, "Der Zellkern ist gut getroffen. Er ist gebogen wie eine Bohne."],
      [18, "Im Zellkern liegen dunkle Flecken: die Kernkörperchen. Am Rand siehst du im Mikroskop schon die Nachbarzelle."],
      [22, "Die Zelle ist unten am breitesten. Dort klebte sie am Boden der Glasschale."]],
    pflanze: [
      [0, "Von außen siehst du nur die feste Zellwand. Das Grün der Chloroplasten schimmert durch."],
      [1, "Du siehst Zellplasma, viele Chloroplasten und Mitochondrien. Durch kleine Lücken schaust du in die Vakuole."],
      [3, "Die Vakuole wird größer. Links unten liegt der Zellkern, der Schnitt trifft ihn noch nicht."],
      [5, "Der Schnitt trifft die große Vakuole. Dünne Fäden aus Zellplasma laufen durch sie hindurch."],
      [9, "Der Schnitt trifft den Zellkern. Er liegt am Rand neben der Vakuole."],
      [12, "Im Zellkern liegt ein dunkler Fleck: das Kernkörperchen. Das Zellplasma ist nur eine dünne Schicht am Rand."],
      [16, "Der Schnitt trifft den Zellkern noch. Das Kernkörperchen ist nicht mehr zu sehen."],
      [22, "Der Schnitt trifft den Zellkern kaum noch. Unten liegen wieder mehr Chloroplasten."],
      [23, "Der Schnitt liegt unter dem Zellkern. Er trifft viele Chloroplasten am Boden der Zelle."]]
  };
  function text() { var x = ""; TEXT[art].forEach(function (z) { if (n >= z[0]) x = z[1]; }); return x; }
  function bild(b) { new Image().src = ORT + b + ".webp"; }
  /* Bilder nach und nach holen, zuerst die Schnitte neben der Mitte */
  function hole(a) {
    if (geladen[a]) return; geladen[a] = 1; var k = [], i, j = 0;
    for (i = 1; i <= MAX; i++) { if (MITTE - i >= 0) k.push(MITTE - i); if (MITTE + i <= MAX) k.push(MITTE + i); }
    (function weiter() { for (i = 0; i < 4 && j < k.length; i++, j++) { bild("schnitt-" + a + "-" + k[j]); if (k[j]) bild("grau-" + a + "-" + k[j]); } if (j < k.length) setTimeout(weiter, 250); })();
  }
  function zeichne() {
    var name = art === "tier" ? "Tierzelle" : "Pflanzenzelle", x = text();
    el("ze-modell").src = ORT + "schnitt-" + art + "-" + n + ".webp"; el("ze-modell").alt = "Modell der " + name + ", Schnitt: " + tief(n);
    el("ze-mikro").style.visibility = n ? "visible" : "hidden"; if (n) { el("ze-mikro").src = ORT + "grau-" + art + "-" + n + ".webp"; el("ze-mikro").alt = "Dünner Schnitt durch die " + name + " an dieser Stelle, wie im Elektronenmikroskop"; }
    alle(".ze-punkte").forEach(function (e) { e.style.display = n === MITTE && !uhr && e.getAttribute("data-zelle") === art ? "" : "none"; }); el("au-geprueft").style.visibility = n === MITTE ? "" : "hidden";
    el("ze-leer").style.display = n ? "none" : "block";
    if (el("ze-text").textContent !== x) el("ze-text").textContent = x; el("ze-to").textContent = n ? n + " von " + MAX + ", " + tief(n) : tief(n); el("ze-t").value = n; el("ze-t").setAttribute("aria-valuetext", el("ze-to").textContent);
  }
  function stopp() { clearInterval(uhr); uhr = null; el("ze-los").textContent = "Abspielen"; zeichne(); }
  el("ze-los").addEventListener("click", function () {
    if (uhr) { stopp(); return; }
    if (n >= MAX) n = 0; this.textContent = "Anhalten"; uhr = setInterval(function () { if (n >= MAX) { stopp(); return; } n++; zeichne(); }, 450); zeichne();
  });
  function waehle(a) {
    art = a; alle(".au-punkt[aria-pressed=true]").forEach(function (b) { b.click(); });
    alle("[data-zelle]").forEach(function (e) { e.style.display = e.getAttribute("data-zelle") === a ? "" : "none"; });
    alle("input[name=ze-a]").forEach(function (r) { r.checked = r.value === a; }); hole(a); zeichne();
  }
  alle("input[name=ze-a]").forEach(function (r) { r.addEventListener("change", function () { if (r.checked) waehle(r.value); }); });
  ["input", "change"].forEach(function (e) { el("ze-t").addEventListener(e, function () { n = Math.round(+this.value); if (uhr) stopp(); else zeichne(); }); });
  waehle("tier");
})();
