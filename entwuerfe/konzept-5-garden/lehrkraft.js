/* Entwurf 5 „Garden“: Lehrkraft-Bereich. Do Now aus den geprüften Begriffen der Vorstunde, QR-Code für eine Adresse.
   Die Wahl der Vorstunde bleibt auf diesem Gerät. Sendet nichts. ES5 für alte Tafeln. */
(function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  var D = window.STUNDEN_BEGRIFFE || [], KEY = "garden-lehrkraft-dn";

  /* ---------- Do Now ---------- */
  var wahl = $("lk-dn-stunde"), feld = $("lk-dn");
  if (wahl && feld && D.length) {
    $("lk-dn-wahl").hidden = false;
    var gruppe = null, og = null;
    D.forEach(function (s, i) {
      var g = s.fach + ", Klasse " + s.klasse + ": " + s.reihe;
      if (g !== gruppe) { og = document.createElement("optgroup"); og.label = g; wahl.appendChild(og); gruppe = g; }
      var o = document.createElement("option"); o.value = String(i);
      o.textContent = (s.folge != null ? s.folge + " " : "") + s.titel; og.appendChild(o);
    });
    try { var alt = localStorage.getItem(KEY); if (alt && D[+alt]) wahl.value = alt; } catch (x) {}
    var zufall = Math.random;
    function mischen(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(zufall() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
    function esc(t) { var d = document.createElement("div"); d.textContent = t; return d.innerHTML; }
    function bauen() {
      var s = D[+wahl.value]; if (!s) return;
      try { localStorage.setItem(KEY, wahl.value); } catch (x) {}
      var p = mischen(s.paare);
      if (p.length < 3) { feld.innerHTML = '<p class="klein neben">Diese Stunde hat zu wenige geprüfte Begriffe für eine Do Now.</p>'; return; }
      var a = p[0], b = p[1], c = p[2];
      var opt = mischen([b, c, p[3] || a]);
      if (opt.indexOf(b) < 0) opt[0] = b;
      var buchst = ["A", "B", "C"];
      var richtigB = buchst[opt.indexOf(b)];
      var wahr = zufall() < 0.5, d = p[3] || a;
      var aussage = wahr ? c[1] : d[1];
      feld.innerHTML =
        '<p class="lk-dn-kopf"><b>Do Now</b> <span class="lk-dn-zeit">3 Min.</span> <span class="klein neben">Arbeite still und allein. Schreibe in dein Heft.</span></p>' +
        '<ol class="lk-dn-aufgaben">' +
        '<li><span class="lm-g-niveau" title="Niveau Mindest">●○○</span> <b>Erkläre</b> den Begriff <b>' + esc(a[0]) + '</b> in einem Satz.</li>' +
        '<li><span class="lm-g-niveau" title="Niveau Regel">●●○</span> <b>Ordne zu:</b> Welcher Begriff passt zu dieser Erklärung? „' + esc(b[1]) + '“' +
          '<span class="lk-dn-wahl">' + opt.map(function (o, i) { return "<span><b>" + buchst[i] + "</b> " + esc(o[0]) + "</span>"; }).join("") + '</span></li>' +
        '<li><span class="lm-g-niveau" title="Niveau Erweiterung">●●●</span> <b>Entscheide</b>, ob die Aussage stimmt, und <b>begründe</b>: „' + esc(c[0]) + ': ' + esc(aussage) + '“</li>' +
        '</ol>' +
        '<details class="lk-dn-abgleich"><summary>Abgleich zeigen</summary><ol>' +
        '<li>' + esc(a[0]) + ': ' + esc(a[1]) + '</li><li>' + richtigB + ' ' + esc(b[0]) + '</li>' +
        '<li>' + (wahr ? "Stimmt." : "Stimmt nicht. Die Erklärung gehört zu " + esc(d[0]) + ". " + esc(c[0]) + ": " + esc(c[1])) + '</li></ol></details>' +
        '<p class="klein neben">Aus der Stunde „' + esc(s.titel) + '“. Wer möchte, lässt sich die Aufgaben von einer Mitschülerin oder einem Mitschüler vorlesen.</p>';
    }
    wahl.addEventListener("change", bauen);
    $("lk-dn-neu").addEventListener("click", bauen);
    $("lk-dn-gross").addEventListener("click", function () {
      var an = this.getAttribute("aria-pressed") !== "true";
      this.setAttribute("aria-pressed", an ? "true" : "false");
      feld.className = "lk-dn" + (an ? " gross" : "");
      if (an && feld.scrollIntoView) feld.scrollIntoView();
    });
    bauen();
  }

  /* ---------- QR-Code ---------- */
  var ein = $("lk-qr-adresse"), ziel = $("lk-qr");
  if (ein && ziel) {
    var t = null;
    function zeichnen() {
      var a = ein.value.trim();
      if (!/^https?:\/\/\S+\.\S+/.test(a)) { ziel.innerHTML = a ? '<p class="klein neben">Die Adresse beginnt mit https:// und enthält einen Punkt.</p>' : ""; return; }
      if (!window.qrcode) return;
      try { var q = window.qrcode(0, "M"); q.addData(a); q.make(); ziel.innerHTML = '<div class="sd-qr">' + q.createSvgTag({ cellSize: 6, margin: 2, scalable: true }) + '</div>'; }
      catch (x) { ziel.innerHTML = '<p class="klein neben">Die Adresse ist zu lang für einen Code.</p>'; }
    }
    ein.addEventListener("input", function () { clearTimeout(t); t = setTimeout(zeichnen, 250); });
    ein.value = location.href.replace(/lehrkraft\.html.*$/, "stunde.html");
    window.addEventListener("load", zeichnen);
  }
})();
