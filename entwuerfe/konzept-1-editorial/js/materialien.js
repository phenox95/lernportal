/* Materialübersicht für Entwurf 1. Liest dieselbe projects.json wie das Portal.
   Liegt der Entwurf außerhalb des Repos (z. B. als Vorschau), nimmt er den Auszug
   in daten/. Bewusst ES5 für ältere Board-Browser (kein fetch, kein Pfeil). */
(function () {
  var LIVE = "https://phenox95.github.io/lernportal/";
  var FORMAT = { "Materialseite": "Stunde", "Interaktive Präsentation": "Präsentation", "Präsentation": "Präsentation",
    "Lernmodul": "Lernmodul", "Simulation": "Simulation", "Interaktive Übung": "Übung", "Interaktives Suchsel": "Suchsel",
    "Arbeitsblatt": "Arbeitsblatt", "Interaktive Anwendung": "Werkzeug" };
  var daten = [], themen = {}, filter = { fach: "", klasse: "", format: "" }, suchwort = "";
  var ergebnis = document.getElementById("ergebnis");
  var treffer = document.getElementById("treffer");
  var q = document.getElementById("q");

  function laden(wege, fertig) {
    var i = 0;
    function versuch() {
      if (i >= wege.length) { fertig(null); return; }
      var x = new XMLHttpRequest();
      x.open("GET", wege[i]);
      x.onload = function () {
        if (x.status >= 200 && x.status < 300) { try { fertig(JSON.parse(x.responseText)); return; } catch (e) { } }
        i++; versuch();
      };
      x.onerror = function () { i++; versuch(); };
      x.send();
    }
    versuch();
  }
  function esc(s) { return String(s || "").replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;" }[c]; }); }
  function klassen(grade) { var m = String(grade).match(/\d+/g); return m || []; }
  function kurz(beschr) {
    var t = String(beschr || "").split(" Stichwörter:")[0];
    return t.length > 170 ? t.slice(0, 167).replace(/\s\S*$/, "") + " …" : t;
  }
  function passt(x) {
    if (filter.fach && x.subject !== filter.fach) { return false; }
    if (filter.klasse && klassen(x.grade).indexOf(filter.klasse) < 0) { return false; }
    if (filter.format && FORMAT[x.type] !== filter.format) { return false; }
    if (suchwort) {
      var heu = (x.title + " " + (x.description || "") + " " + (x.reihe || "")).toLowerCase();
      var woerter = suchwort.toLowerCase().split(/\s+/);
      for (var i = 0; i < woerter.length; i++) { if (woerter[i] && heu.indexOf(woerter[i]) < 0) { return false; } }
    }
    return true;
  }
  function zeichnen() {
    var liste = [];
    for (var i = 0; i < daten.length; i++) { if (passt(daten[i])) { liste.push(daten[i]); } }
    treffer.textContent = liste.length === 1 ? "1 Material" : liste.length + " Materialien";
    if (!liste.length) {
      ergebnis.innerHTML = '<p class="keine-treffer">Nichts gefunden. Versuch ein anderes Wort oder setz einen Filter auf „Alle“.</p>';
      return;
    }
    // Gruppen: Fach, dann Themenfeld (Reihenfolge wie im Rahmenlehrplan)
    var gruppen = {}, schluessel = [];
    for (var j = 0; j < liste.length; j++) {
      var x = liste[j], k = x.subject + "|" + (x.themenfeld || "9.9");
      if (!gruppen[k]) { gruppen[k] = []; schluessel.push(k); }
      gruppen[k].push(x);
    }
    schluessel.sort();
    var html = "";
    for (var g = 0; g < schluessel.length; g++) {
      var teile = schluessel[g].split("|"), fach = teile[0], nr = teile[1];
      var tf = (themen[fach] || []).filter(function (t) { return t.nr === nr; })[0];
      var fachKey = fach === "Biologie" ? "bio" : "geo";
      html += '<section data-fach="' + fachKey + '"><div class="gruppe-kopf"><p class="kennung">' + esc(fach) + (tf ? ", Themenfeld " + esc(nr) : "") + '</p>' +
        '<h2>' + esc(tf ? tf.titel : "Weitere Materialien") + '</h2><p class="meta">' + gruppen[schluessel[g]].length + ' Materialien</p></div>';
      var eintraege = gruppen[schluessel[g]];
      for (var m = 0; m < eintraege.length; m++) {
        var e = eintraege[m];
        html += '<article class="mat"><p class="mat-meta"><span class="mat-format">' + esc(FORMAT[e.type] || e.type) + '</span> <span>' + esc(e.grade) + '</span>' +
          (e.dauer ? ' <span>' + esc(e.dauer) + '</span>' : '') + '</p>' +
          '<div class="mat-haupt"><h3><a href="' + LIVE + esc(e.path) + '">' + esc(e.title) + '</a></h3><p class="mat-text">' + esc(kurz(e.description)) + '</p></div>' +
          '<p class="mat-thema"><span class="mat-fach">' + esc(fach) + '</span>' + esc(e.reihe || (tf ? tf.kurz : "")) + '</p></article>';
      }
      html += "</section>";
    }
    ergebnis.innerHTML = html;
  }

  document.addEventListener("click", function (ev) {
    var b = ev.target.closest ? ev.target.closest("[data-filter]") : null;
    if (!b) { return; }
    var art = b.getAttribute("data-filter");
    filter[art] = b.getAttribute("data-wert");
    var alle = document.querySelectorAll('[data-filter="' + art + '"]');
    for (var i = 0; i < alle.length; i++) { alle[i].setAttribute("aria-pressed", alle[i] === b ? "true" : "false"); }
    zeichnen();
  });
  var warte;
  q.addEventListener("input", function () { clearTimeout(warte); warte = setTimeout(function () { suchwort = q.value.trim(); zeichnen(); }, 150); });
  var m = /[?&]q=([^&]*)/.exec(location.search);
  if (m) { q.value = decodeURIComponent(m[1].replace(/\+/g, " ")); suchwort = q.value; }

  laden(["../../themenfelder.json", "daten/themenfelder-auszug.json"], function (tf) {
    themen = tf || {};
    laden(["../../projects.json", "daten/projects-auszug.json"], function (p) {
      if (!p) { ergebnis.innerHTML = '<p>Die Liste konnte nicht geladen werden.</p>'; return; }
      for (var i = 0; i < p.length; i++) {
        if (p[i].sichtbar !== false && (p[i].subject === "Biologie" || p[i].subject === "Geografie")) { daten.push(p[i]); }
      }
      zeichnen();
    });
  });
})();
