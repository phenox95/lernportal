/* Begriffe: Suche, Fach, Klasse, Buchstabenleiste, Erklärungen verdecken. Ohne JavaScript ist alles sichtbar. */
(function () {
  "use strict";
  var reg = document.getElementById("bg-register");
  if (!reg) return;
  var eintraege = reg.querySelectorAll(".bg-eintrag"), gruppen = reg.querySelectorAll(".bg-gruppe");
  var suche = document.getElementById("bg-suche"), klasse = document.getElementById("bg-klasse");
  var fachKn = document.querySelectorAll(".bg-wahl [data-f]"), ueben = document.getElementById("bg-ueben");
  var treffer = document.getElementById("bg-treffer"), nichts = document.getElementById("bg-nichts"), tipp = document.getElementById("bg-ueben-tipp");
  var fach = "", texte = [], root = document.documentElement;
  root.className += " js-bg";
  var ansKn = document.querySelectorAll(".bg-ansicht [data-ansicht]");
  function thema() { return root.className.indexOf("bg-thema-an") >= 0; }
  function norm(t) { return t.toLowerCase().replace(/ä/g, "a").replace(/ö/g, "o").replace(/ü/g, "u").replace(/ß/g, "ss"); }
  for (var i = 0; i < eintraege.length; i++) texte.push(norm(eintraege[i].querySelector(".bg-wort-knopf").textContent + " " + eintraege[i].querySelector(".bg-erkl").textContent));

  function filtern() {
    var q = norm(suche.value.trim()), k = klasse.value, n = 0;
    for (var i = 0; i < eintraege.length; i++) {
      var el = eintraege[i];
      var ok = (!fach || (" " + el.getAttribute("data-f") + " ").indexOf(" " + fach + " ") >= 0)
        && (!k || (" " + el.getAttribute("data-k") + " ").indexOf(" " + k + " ") >= 0)
        && (!q || texte[i].indexOf(q) >= 0);
      el.hidden = !ok;
      if (ok && (el.parentNode.parentNode.parentNode.id === "bg-thema") === thema()) n++;
    }
    for (i = 0; i < gruppen.length; i++) {
      var sichtbar = gruppen[i].querySelectorAll(".bg-eintrag:not([hidden])").length > 0;
      gruppen[i].hidden = !sichtbar;
      var a = document.querySelector('.bg-leiste a[data-bu="' + gruppen[i].id.slice(2) + '"]');
      if (a) { a.className = sichtbar ? "" : "leer"; if (sichtbar) a.removeAttribute("aria-disabled"); else a.setAttribute("aria-disabled", "true"); }
    }
    nichts.hidden = n > 0;
    treffer.textContent = (!q && !k && !fach) ? "" : n + (n === 1 ? " Begriff" : " Begriffe") + " gefunden";
  }
  suche.addEventListener("input", filtern);
  klasse.addEventListener("change", filtern);
  for (i = 0; i < fachKn.length; i++) fachKn[i].addEventListener("click", function () {
    fach = this.getAttribute("data-f");
    for (var j = 0; j < fachKn.length; j++) fachKn[j].setAttribute("aria-pressed", fachKn[j] === this ? "true" : "false");
    filtern();
  });

  for (i = 0; i < ansKn.length; i++) ansKn[i].addEventListener("click", function () {
    var an = this.getAttribute("data-ansicht") === "thema";
    for (var j = 0; j < ansKn.length; j++) ansKn[j].setAttribute("aria-pressed", ansKn[j] === this ? "true" : "false");
    root.className = root.className.replace(/ ?bg-thema-an/g, "") + (an ? " bg-thema-an" : "");
    filtern();
  });

  function setzeUeben(an) {
    ueben.setAttribute("aria-pressed", an ? "true" : "false");
    reg.className = "rahmen bg-register" + (an ? " bg-ueben-an" : "");
    tipp.hidden = !an;
    for (var i = 0; i < eintraege.length; i++) {
      eintraege[i].className = "bg-eintrag" + (an ? " zu" : "");
      var wk = eintraege[i].querySelector(".bg-wort-knopf");
      if (an) { wk.setAttribute("aria-expanded", "false"); wk.removeAttribute("tabindex"); } else { wk.removeAttribute("aria-expanded"); wk.setAttribute("tabindex", "-1"); }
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

  /* ---------- Üben je Thema: Quiz (Erklärung, vier Begriffe) und Karteikarten ---------- */
  var ub = document.getElementById("bg-uebung"), uFeld = document.getElementById("bg-u-feld");
  var uTitel = document.getElementById("bg-u-titel"), uThema = document.getElementById("bg-u-thema");
  var ausloeser = null;
  function mischen(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function el(tag, klasse, text) { var k = document.createElement(tag); if (klasse) k.className = klasse; if (text !== undefined) k.textContent = text; return k; }
  function kn(klasse, text) { var b = el("button", klasse, text); b.type = "button"; return b; }
  function paareAus(gruppe) {
    var li = gruppe.querySelectorAll(".bg-eintrag"), out = [];
    for (var i = 0; i < li.length; i++) {
      var s = li[i].querySelector(".bg-silben");
      out.push({ w: li[i].querySelector(".bg-wort-knopf").textContent, e: li[i].querySelector(".bg-erkl").textContent, s: s ? s.textContent : "" });
    }
    return out;
  }
  function ende(text, neu) {
    uFeld.innerHTML = "";
    uFeld.appendChild(el("p", "bg-u-frage", text));
    var b = kn("knopf voll", "Noch einmal"); b.addEventListener("click", neu); uFeld.appendChild(b); b.focus();
  }
  function quiz(paare) {
    var fragen = mischen(paare.slice()).slice(0, Math.min(10, paare.length)), nr = 0, punkte = 0;
    function zeige() {
      if (nr >= fragen.length) { ende(punkte + " von " + fragen.length + " richtig. " + (punkte === fragen.length ? "Stark!" : "Übe die Begriffe, die du nicht wusstest, mit den Karteikarten."), function () { quiz(paare); }); return; }
      var f = fragen[nr], andere = mischen(paare.filter(function (p) { return p.w !== f.w; })).slice(0, 3), wahl = mischen(andere.concat([f]));
      uFeld.innerHTML = "";
      uFeld.appendChild(el("p", "bg-u-stand klein", "Frage " + (nr + 1) + " von " + fragen.length));
      uFeld.appendChild(el("p", "bg-u-stand klein", "Wähle den Begriff, der zur Erklärung passt.")); uFeld.appendChild(el("p", "bg-u-frage", f.e));
      var ul = el("ul", "bg-u-wahl"), rueck = el("p", "bg-u-rueck"), knoepfe = [];
      wahl.forEach(function (p) {
        var li = el("li"), b = kn("", p.w); knoepfe.push(b);
        b.addEventListener("click", function () {
          var ok = p.w === f.w; if (ok) punkte++;
          knoepfe.forEach(function (x) { x.disabled = true; if (x.textContent === f.w) x.className = "richtig"; else if (x === b) x.className = "falsch"; });
          rueck.textContent = ok ? "Richtig." : "Nicht ganz. Richtig ist: " + f.w + ".";
          var w = kn("knopf voll", nr + 1 < fragen.length ? "Nächste Frage" : "Ergebnis zeigen");
          w.addEventListener("click", function () { nr++; zeige(); }); uFeld.appendChild(w); w.focus();
        });
        li.appendChild(b); ul.appendChild(li);
      });
      uFeld.appendChild(ul); uFeld.appendChild(rueck);
      knoepfe[0].focus();
    }
    zeige();
  }
  function karten(paare) {
    var stapel = mischen(paare.slice()).slice(0, 12), gewusst = 0, gesamt = stapel.length;
    function zeige() {
      if (!stapel.length) { ende("Alle " + gesamt + " Karten geschafft. Mit „Noch einmal“ kommen neue Begriffe aus dem Thema.", function () { karten(paare); }); return; }
      var p = stapel[0];
      uFeld.innerHTML = "";
      uFeld.appendChild(el("p", "bg-u-stand klein", "Erkläre den Begriff in eigenen Worten. Decke dann auf. " + gewusst + " von " + gesamt + " gewusst."));
      var k = el("div", "bg-u-karte"); k.appendChild(el("p", "bg-u-wort", p.w)); if (p.s) k.appendChild(el("span", "bg-silben", p.s));
      uFeld.appendChild(k);
      var leiste = el("p", "bg-u-knoepfe"), auf = kn("knopf voll", "Aufdecken");
      auf.addEventListener("click", function () {
        k.appendChild(el("p", "bg-u-erkl", p.e)); leiste.innerHTML = "";
        var ja = kn("knopf voll", "Wusste ich"), nein = kn("knopf", "Noch üben");
        ja.addEventListener("click", function () { stapel.shift(); gewusst++; zeige(); });
        nein.addEventListener("click", function () { stapel.push(stapel.shift()); zeige(); });
        leiste.appendChild(ja); leiste.appendChild(nein); ja.focus();
      });
      leiste.appendChild(auf); uFeld.appendChild(leiste); auf.focus();
    }
    zeige();
  }
  document.getElementById("bg-thema").addEventListener("click", function (ev) {
    var b = ev.target.closest ? ev.target.closest("[data-ueben]") : null;
    if (!b) return;
    var g = document.getElementById(b.getAttribute("data-gruppe")), paare = paareAus(g);
    if (paare.length < 4) return;
    ausloeser = b;
    uThema.textContent = g.querySelector(".bg-tf-nr").textContent + ": " + g.querySelector(".bg-tf").textContent;
    uTitel.textContent = b.getAttribute("data-ueben") === "quiz" ? "Quiz" : "Karteikarten";
    ub.hidden = false;
    if (ub.scrollIntoView) ub.scrollIntoView();
    if (b.getAttribute("data-ueben") === "quiz") quiz(paare); else karten(paare);
  });
  document.getElementById("bg-u-schliessen").addEventListener("click", function () {
    ub.hidden = true; uFeld.innerHTML = "";
    if (ausloeser) { if (ausloeser.scrollIntoView) ausloeser.scrollIntoView(); ausloeser.focus(); }
  });
  filtern();
})();
