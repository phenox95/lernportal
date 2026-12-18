/* Hörprobe Vorlesen (Entwurf 5 Garden, ES5). Spielt vorab erzeugte MP3-Dateien ab und markiert
   das Wort, dessen Zeitmarke gerade erreicht ist. Die Gerätestimme läuft über speechSynthesis. */
(function () {
  "use strict";
  var woerter = document.querySelectorAll("#hp-text .gv-w");
  var knoepfe = document.querySelectorAll(".hp-knopf");
  var audio = null, zeiten = null, schleife = null, aktivK = null;

  function markiere(i) {
    for (var j = 0; j < woerter.length; j++) woerter[j].className = j === i ? "gv-w gv-jetzt" : "gv-w";
  }
  function stopp() {
    if (audio) { audio.pause(); audio = null; }
    if (window.speechSynthesis) window.speechSynthesis.cancel();
    if (schleife) { clearInterval(schleife); schleife = null; }
    if (aktivK) aktivK.setAttribute("aria-pressed", "false");
    aktivK = null;
    markiere(-1);
  }
  function datei(k) {
    var x = new XMLHttpRequest();
    x.open("GET", "bilder/vorlesen/probe-" + k + ".json");
    x.onload = function () {
      zeiten = JSON.parse(x.responseText).zeiten;
      audio = new Audio("bilder/vorlesen/probe-" + k + ".mp3");
      audio.onended = stopp;
      audio.play();
      schleife = setInterval(function () {
        if (!audio) return;
        var t = audio.currentTime, i = 0;
        while (i + 1 < zeiten.length && zeiten[i + 1] <= t) i++;
        markiere(i);
      }, 50);
    };
    x.send();
  }
  function geraet() {
    var s = window.speechSynthesis;
    if (!s) return;
    var text = "", starts = [];
    for (var j = 0; j < woerter.length; j++) { starts.push(text.length); text += woerter[j].textContent + " "; }
    var u = new window.SpeechSynthesisUtterance(text);
    u.lang = "de-DE";
    u.onboundary = function (ev) { var i = 0; while (i + 1 < starts.length && starts[i + 1] <= ev.charIndex) i++; markiere(i); };
    u.onend = stopp;
    s.speak(u);
  }
  Array.prototype.forEach.call(knoepfe, function (k) {
    k.addEventListener("click", function () {
      var war = aktivK === k;
      stopp();
      if (war) return;
      aktivK = k; k.setAttribute("aria-pressed", "true");
      var st = k.getAttribute("data-stimme");
      if (st === "geraet") geraet(); else datei(st);
    });
  });
})();
