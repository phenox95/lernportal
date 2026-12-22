/* Entwurf 5 „Garden“: Fakten-Check. Mythen antippen, Thema wählen, Meldungsbogen. Nichts wird gespeichert oder gesendet. */
(function () {
  "use strict";
  var wurzel = document.querySelector(".fakten");
  if (!wurzel) return;
  wurzel.className += " js";
  var karten = wurzel.querySelectorAll(".f-karte"), punkte = document.getElementById("f-punkte");
  var richtig = 0, getippt = 0, i;
  function zahl() { punkte.textContent = getippt ? "Richtig geraten: " + richtig + " von " + getippt : ""; }
  for (i = 0; i < karten.length; i++) {
    karten[i].className += " zu";
    karten[i].addEventListener("click", function (ev) {
      var b = ev.target;
      while (b && b !== this && !(b.getAttribute && b.getAttribute("data-tipp"))) b = b.parentNode;
      if (!b || b === this || this.className.indexOf("offen") >= 0) return;
      var ok = b.getAttribute("data-tipp") === this.getAttribute("data-stimmt");
      getippt++; if (ok) richtig++;
      this.className = this.className.replace(" zu", "") + " offen";
      this.querySelector(".f-richtig").textContent = ok ? " Richtig geraten." : " Nicht ganz.";
      var bs = this.querySelectorAll("[data-tipp]"), j;
      for (j = 0; j < bs.length; j++) { bs[j].disabled = true; bs[j].setAttribute("aria-pressed", bs[j] === b ? "true" : "false"); }
      zahl();
    });
  }
  var filter = wurzel.querySelectorAll(".f-thema"), hinweise = wurzel.querySelectorAll(".f-hinweis");
  if (window.gardenReihe) window.gardenReihe(document.getElementById("f-karten"), 3, "Aussagen");
  function thema(t) {
    var j, mehr = wurzel.querySelector("#f-karten + .reihe-mehr");
    document.getElementById("f-karten").classList.toggle("reihe-kurz", t === "alle" && !!mehr);
    if (mehr) mehr.hidden = t !== "alle";
    for (j = 0; j < filter.length; j++) filter[j].setAttribute("aria-pressed", filter[j].getAttribute("data-t") === t ? "true" : "false");
    for (j = 0; j < karten.length; j++) karten[j].hidden = !(t === "alle" || karten[j].getAttribute("data-t") === t);
    for (j = 0; j < hinweise.length; j++) hinweise[j].hidden = hinweise[j].getAttribute("data-t") !== t;
  }
  for (i = 0; i < filter.length; i++) filter[i].addEventListener("click", function () { thema(this.getAttribute("data-t")); });

  var FRAGEN = [["Wer schreibt?", "Ich finde einen Namen oder eine Organisation."], ["Wo steht es?", "Die Seite gehört zu einem Medium, einer Behörde oder einem Institut."],
    ["Gibt es Belege?", "Es gibt Zahlen oder einen Link zur Quelle."], ["Passt es zum Gesamtbild?", "Andere Quellen sagen etwas Ähnliches."],
    ["Wie ist der Ton?", "Der Text ist sachlich, ohne Panik und ohne Schuldzuweisungen."]];
  var wahl = document.getElementById("f-wahl"), bogen = document.getElementById("f-bogen");
  function auswerten() {
    var ja = bogen.querySelectorAll('input[value="ja"]:checked').length, nein = bogen.querySelectorAll('input[value="nein"]:checked').length;
    var gew = bogen.querySelectorAll("input:checked").length, box = bogen.querySelector(".f-ergebnis");
    if (gew < 5) { box.hidden = true; return; }
    box.hidden = false;
    box.innerHTML = "<p><b>" + ja + " von 5 Fragen mit „Ja“ beantwortet.</b></p><p>" + (ja === 5 ? "Viele gute Zeichen. Prüfe trotzdem noch eine zweite Quelle."
      : nein >= 3 ? "Mehrere Warnzeichen. Glaube nichts, bevor du es woanders geprüft hast." : "Einige Fragen sind offen. Suche nach mehr Informationen und vergleiche andere Quellen.") + "</p>";
  }
  wahl.addEventListener("change", function () {
    if (wahl.value === "") { bogen.hidden = true; bogen.innerHTML = ""; return; }
    var o = wahl.options[wahl.selectedIndex], h = "", j;
    h += '<p class="f-bogen-kopf">' + o.text.replace(/&/g, "&amp;").replace(/</g, "&lt;") + '</p><p><a href="' + o.getAttribute("data-link") + '" rel="noopener">Meldung öffnen (externe Seite)</a></p>';
    for (j = 0; j < FRAGEN.length; j++) {
      h += '<fieldset class="f-frage"><legend><b>' + (j + 1) + ". " + FRAGEN[j][0] + '</b><span class="klein neben">' + FRAGEN[j][1] + '</span></legend><div>';
      h += '<label><input type="radio" name="fb' + j + '" value="ja">Ja</label><label><input type="radio" name="fb' + j + '" value="nein">Nein</label><label><input type="radio" name="fb' + j + '" value="unklar">Weiß ich nicht</label></div></fieldset>';
    }
    h += '<div class="f-ergebnis" aria-live="polite" hidden></div>';
    bogen.innerHTML = h; bogen.hidden = false;
    var ins = bogen.querySelectorAll("input");
    for (j = 0; j < ins.length; j++) ins[j].addEventListener("change", auswerten);
  });
})();
/* Druckknöpfe (18./19.12.): zeigen beim Drucken nur das gewählte Blatt */
(function () {
  "use strict";
  var leisten = document.querySelectorAll(".f-druck-leiste");
  if (!leisten.length || !window.print) return;
  var html = document.documentElement;
  [].forEach.call(leisten, function (l) { l.hidden = false; });
  [].forEach.call(document.querySelectorAll("[data-drucken]"), function (b) {
    b.addEventListener("click", function () {
      html.setAttribute("data-druck", b.getAttribute("data-drucken"));
      window.print();
    });
  });
  window.addEventListener("afterprint", function () { html.removeAttribute("data-druck"); });
})();
