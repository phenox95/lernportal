/* Das Auge: Nummern im Modellbild und Strahlengang im Schnitt (ES5, für ältere Boards).
   Vereinfachtes Auge: Brechwert B = 1336 / 24 mm, Bildweite = 1336 / (B + Licht von nahen Dingen + Brille + Akkommodation). */
(function () {
  "use strict";
  function $(i) { return document.getElementById(i); }
  function zahl(x, n) { return x.toFixed(n).replace(".", ","); }

  [].forEach.call(document.querySelectorAll(".au-punkt"), function (b) {
    var nr = b.textContent;
    b.addEventListener("click", function () {
      var an = b.getAttribute("aria-pressed") !== "true";
      b.setAttribute("aria-pressed", String(an));
      b.setAttribute("aria-label", an ? nr + " " + b.getAttribute("data-n") : "Nummer " + nr + ": Namen zeigen");
      $("au-geprueft").textContent = [].map.call(document.querySelectorAll('.au-punkt[aria-pressed="true"]'), function (p) { return p.textContent + " " + p.getAttribute("data-n"); }).join(", ");
    });
  });

  /* Maße der Zeichnung: Mitte (910, 500), 330 px je Einheit */
  var B = 1336 / 24, MX = 910, MY = 500, K = 330, NETZ = MX + 1.036 * K, JE_MM = 50;
  var HX = 488, LX = MX - 0.635 * K, BRILLE = 240, NAH = 30;

  function rechne() {
    var lang = +$("au-lang").value, dpt = +$("au-dpt").value, nah = document.querySelector('[name="au-ziel"]:checked').value === "nah";
    var noetig = 1336 / lang, ein = B + (nah ? -1000 / 300 : 0) + dpt;
    var akk = Math.max(0, Math.min(8, noetig - ein));           /* die Linse kann nur stärker werden, nicht schwächer */
    var ganz = ein + akk, bild = 1336 / ganz, fehler = ganz - noetig;
    return { lang: lang, dpt: dpt, nah: nah, akk: akk, bild: bild, fehler: Math.abs(fehler) < 0.13 ? 0 : fehler };
  }

  function zeichne() {
    var r = rechne(), dx = (r.lang - 24) * JE_MM, netz = NETZ + dx, k = 1 + dx / (NETZ - MX);
    $("au-dehn").setAttribute("transform", "translate(470 0) scale(" + k + " 1) translate(-470 0)");
    var fx = r.fehler ? NETZ + (r.bild - 24) * JE_MM : netz;
    if (fx > netz) fx = netz;

    /* Höhen des Lichtbündels: vor dem Auge, an der Hornhaut, an der Linse */
    var hH = 74, hL = 52, hB = r.nah ? hH * (BRILLE - NAH) / (HX - NAH) : hH, h0 = r.nah ? 0 : hB;
    if (r.dpt) hB = (r.nah ? hB : hH) + r.dpt * 5;
    if (!r.nah) h0 = hB;
    var hN = hL * (fx - netz) / (fx - LX);                       /* über den Bündelpunkt hinaus laufen die Strahlen auseinander */
    var x0 = r.nah ? NAH : 0, o = [[x0, h0], [BRILLE, hB], [HX, hH], [LX, hL], [fx, 0], [netz, Math.abs(hN)]];
    if (!r.dpt) o.splice(1, 1);
    function weg(v) { return o.map(function (p, i) { return (i ? "L" : "M") + p[0].toFixed(1) + " " + (MY + v * (i === o.length - 1 ? -1 : 1) * p[1]).toFixed(1); }).join(""); }
    var oben = weg(-1), unten = weg(1), vor = o.slice(0, -1), nach = [o[o.length - 2], o[o.length - 1]];
    function flaeche(q) { return "M" + q.map(function (p) { return p[0] + " " + (MY - p[1]); }).concat(q.slice().reverse().map(function (p) { return p[0] + " " + (MY + p[1]); })).join("L") + "Z"; }
    $("au-licht").setAttribute("d", flaeche(vor) + flaeche(nach));
    $("au-rand").setAttribute("d", oben + unten);
    $("au-punkt").setAttribute("cx", fx); $("au-punkt").setAttribute("cy", MY);
    $("au-quelle").setAttribute("cx", NAH); $("au-quelle").setAttribute("cy", MY); $("au-quelle").style.display = r.nah ? "" : "none";
    $("au-t-punkt").setAttribute("x", Math.min(fx, NETZ - 40) - 40); $("au-t-punkt").setAttribute("y", MY - 84);
    $("au-t-von").textContent = r.nah ? "vom Buch" : "von der Tafel";

    /* Brillenglas: minus ist innen dünn, plus ist innen dick */
    var m = r.dpt < 0 ? 7 : 7 + r.dpt * 7, e = r.dpt < 0 ? 7 - r.dpt * 7 : 7, a = 200;
    $("au-glas").setAttribute("d", r.dpt ? "M" + (BRILLE - e) + " " + (MY - a) + "Q" + (BRILLE - 2 * m + e) + " " + MY + " " + (BRILLE - e) + " " + (MY + a) + "L" + (BRILLE + e) + " " + (MY + a) + "Q" + (BRILLE + 2 * m - e) + " " + MY + " " + (BRILLE + e) + " " + (MY - a) + "Z" : "");
    $("au-t-brille").style.display = r.dpt ? "" : "none";

    $("au-o1").textContent = zahl(r.lang, 1) + " mm" + (r.lang < 24.05 ? " (normal)" : "");
    $("au-o2").textContent = !r.dpt ? "keine" : (r.dpt < 0 ? "Zerstreuungslinse, −" : "Sammellinse, +") + zahl(Math.abs(r.dpt), 1) + " Dioptrien";
    var ding = r.nah ? "das Buch" : "die Tafel", s = $("au-schrift"), u = Math.abs(r.fehler) * 2.4;
    $("au-text").innerHTML = r.fehler ? "Der Bündelpunkt liegt <b>vor</b> der Netzhaut. Mia sieht " + ding + " <b>unscharf</b>." :
      "Der Bündelpunkt liegt <b>auf</b> der Netzhaut. Mia sieht " + ding + " <b>scharf</b>." + (r.akk > 0.3 ? " Dafür wölbt sich die Linse im Auge stärker." : "");
    s.style.webkitFilter = s.style.filter = u ? "blur(" + u.toFixed(1) + "px)" : "none";
    if (s.getAttribute("data-z") !== ding) { s.setAttribute("data-z", ding); s.innerHTML = r.nah ? "Das Auge ist etwa so groß<br>wie ein Tischtennisball." : "Hausaufgabe:<br>Buch S. 42, Nr. 3"; }
    $("au-sicht").className = "au-sicht" + (r.nah ? " nah" : "");
  }
  [].forEach.call(document.querySelectorAll("#au-lang,#au-dpt,[name=au-ziel]"), function (e) { e.addEventListener("input", zeichne); e.addEventListener("change", zeichne); });
  zeichne();
})();
